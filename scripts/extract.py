"""HTML -> structured text, with site-specific parsers.

Dialogue parsers return labelled turns, written to data/turns/<slug>/<doc_id>.json; diarize.py then keeps
the target speaker's turns and writes data/text/<slug>/<doc_id>.txt.
Prose parsers (essays, blog posts) write data/text/<slug>/<doc_id>.txt directly.

Text is never paraphrased: each paragraph is the DOM text of one element, with whitespace collapsed
(runs of whitespace incl. NBSP -> one space) and footnote-reference markers removed.

Usage: python scripts/extract.py SLUG [DOC_ID ...]   (reads data/sources/<slug>.yaml)
"""
from __future__ import annotations

import gzip
import json
import re
import sys
from datetime import datetime
from pathlib import Path

import yaml
from bs4 import BeautifulSoup, NavigableString, Tag

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import DATA, count_tokens, raw_path, text_path, upsert_row  # noqa: E402

TURNS = DATA / "turns"
SOURCES = DATA / "sources"
WS = re.compile(r"\s+")


class ParseError(Exception):
    pass


# ---------------------------------------------------------------- helpers

def norm(s: str) -> str:
    return WS.sub(" ", s.replace(" ", " ")).strip()


def el_text(el: Tag) -> str:
    """Visible text of an element; <br> becomes a space, footnote <sup> markers dropped."""
    el = BeautifulSoup(str(el), "lxml")  # work on a copy
    for br in el.find_all("br"):
        br.replace_with(" ")
    for tip in el.find_all(attrs={"aria-hidden": "true"}):
        tip.decompose()  # hidden tooltips (e.g. footnote pop-ups duplicating the footnote list)
    for sup in el.find_all("sup"):
        if sup.decomposed:
            continue
        is_ref = (str(sup.get("id", "")).startswith("fnref") or sup.find("a", attrs={"data-footnote-ref": True})
                  or re.fullmatch(r"\[?\d{1,3}\]?", sup.get_text(strip=True) or "x"))
        if is_ref:
            sup.decompose()
    for a in el.find_all("a", class_=re.compile("footnote-anchor")):
        a.decompose()
    return norm(el.get_text())


def parse_date(s: str) -> str:
    s = s.strip()
    for fmt in ("%Y-%m-%d", "%B %d, %Y", "%b %d, %Y", "%d %B %Y", "%B %d %Y"):
        try:
            return datetime.strptime(s, fmt).strftime("%Y-%m-%d")
        except ValueError:
            pass
    m = re.match(r"(\d{4}-\d{2}-\d{2})", s)
    if m:
        return m.group(1)
    raise ParseError(f"unparseable date {s!r}")


def meta(soup, *names) -> str | None:
    for n in names:
        m = soup.find("meta", property=n) or soup.find("meta", attrs={"name": n})
        if m and m.get("content"):
            return m["content"]
    return None


def add_turn(turns, speaker, para):
    if not para:
        return
    if turns and turns[-1]["speaker"] == speaker:
        turns[-1]["paras"].append(para)
    else:
        turns.append({"speaker": speaker, "paras": [para]})


# ---------------------------------------------------------------- dialogue parsers

def p_lex(soup, src):
    """lexfridman.com transcripts: div.ts-segment > span.ts-name / span.ts-text.
    An empty ts-name continues the previous speaker. Cold-open clips before the host's intro are dropped
    (they duplicate later passages); the intro segment is assigned to the host."""
    segs = soup.select("div.ts-segment")
    if not segs:
        raise ParseError("no .ts-segment")
    start_re = re.compile(src.get("start_regex") or r"The following is a conversation with")
    start = next((i for i, s in enumerate(segs) if start_re.search(s.select_one(".ts-text").get_text())), None)
    if start is None:
        raise ParseError("start marker not found")
    turns, cur = [], src.get("host", "Lex Fridman")
    for s in segs[start:]:
        name = norm(s.select_one(".ts-name").get_text())
        if name:
            cur = name
        add_turn(turns, cur, el_text(s.select_one(".ts-text")))
    title = norm(meta(soup, "og:title") or soup.title.get_text())
    date = parse_date(soup.find("time", class_="entry-date")["datetime"][:10])
    return {"title": title, "date": date, "turns": turns, "method": "bs4:lex_ts_segment",
            "dropped_cold_open_segments": start}


LABEL_CWT = re.compile(r"^([A-Z][A-Z .\-’']{1,40}?)\s*:\s*")


def p_cwt(soup, src):
    """conversationswithtyler.com: <p><strong>NAME:</strong> text</p>, unlabelled <p> continue the turn.
    Only paragraphs that share a container with labelled paragraphs are read (avoids page chrome)."""
    ps = soup.find_all("p")
    lab = [p for p in ps if p.find("strong") and LABEL_CWT.match(el_text(p))
           and el_text(p.find("strong")).rstrip(": ").strip() == LABEL_CWT.match(el_text(p)).group(1).strip()]
    if not lab:
        raise ParseError("no labelled paragraphs")
    parents = {id(p.parent) for p in lab}
    lab_ids = {id(p) for p in lab}
    turns, cur, started = [], None, False
    for p in ps:
        if id(p.parent) not in parents:
            continue
        t = el_text(p)
        if re.match(r"(?i)photo credit", t):  # page footer inside the transcript container
            continue
        m = LABEL_CWT.match(t)
        if id(p) in lab_ids:
            cur, started = m.group(1).strip(), True
            t = t[m.end():]
        if started:
            add_turn(turns, cur, t)
    title = norm(meta(soup, "og:title") or soup.title.get_text())
    tm = soup.find("time", class_="meta")
    date = parse_date(tm.get_text())  # the datetime attribute is a template default; use visible date
    return {"title": title, "date": date, "turns": turns, "method": "bs4:cwt_strong_labels"}


TS_LEAD = re.compile(r"^\(\d{1,2}:\d{2}(?::\d{2})?\s*[–-]\s*\d{1,2}:\d{2}(?::\d{2})?\)\s*:?\s*")
LABEL_SJ2 = re.compile(r"^([A-Z][A-Za-z .\-’']{1,40}?)\s*(?:\([\d:.\s–\-]+\))?\s*:\s*")
MONTHS = r"(?:January|February|March|April|May|June|July|August|September|October|November|December)"


def p_singjupost(soup, src):
    """singjupost.com (third-party transcripts): inside div.entry-content, <p><strong>Name:</strong> text</p>;
    unlabelled <p> continue the turn.
    Section headings added by the transcriber are skipped. Date: the event date stated in the intro ('premiered on', 'recorded',
    'aired', ...) if present, else the page's publication date (noted)."""
    # The page splits the transcript with a "show more" toggle (<div class=content-hidden style=display:none>,
    # served to every visitor - not a paywall), often mid-paragraph. Re-join the two halves before parsing.
    html_str = re.sub(r'</div>\s*<div id="show-more-\d+" class="content-hidden"[^>]*>', "", str(soup))
    soup = BeautifulSoup(html_str, "lxml")
    sel = src.get("selector", "div.entry-content")
    body = soup.select_one(sel)
    if body is None:
        raise ParseError(f"no {sel}")
    ps = [e for e in body.find_all("p") if el_text(e)]

    def label_of(e, t):
        m = LABEL_SJ2.match(t)
        if not m:
            return None
        name = m.group(1).strip()
        strong = e.find(["strong", "b"])
        bold_name = strong is not None and el_text(strong).rstrip(": ").strip() == name
        if (name.upper() == name and any(c.isalpha() for c in name)) or bold_name:
            return name, m.end()
        return None

    labels = {}
    for e in ps:
        t = el_text(e)
        lab = label_of(e, t)
        if lab:
            labels[lab[0]] = labels.get(lab[0], 0) + 1
    known = [l for l, n in labels.items() if n >= 2]
    embedded = re.compile(r"^(.{1,25}?)\s+(" + "|".join(map(re.escape, known)) + r")\s*:\s+") if known else None
    turns, cur, intro, n_embedded = [], None, [], 0
    for e in ps:
        t = el_text(e)
        lab = label_of(e, t)
        if lab:
            cur, t = lab[0], norm(t[lab[1]:])
        elif cur is not None and embedded and embedded.match(t):
            m = embedded.match(t)  # garbled label inside a paragraph, e.g. "Sure AUDIENCE: ..."
            add_turn(turns, cur, m.group(1))
            cur, t, n_embedded = m.group(2), norm(t[m.end():]), n_embedded + 1
        elif cur is None:
            intro.append(t)
            continue
        add_turn(turns, cur, TS_LEAD.sub("", t))  # leading "(00:01:06 – 00:01:58)" is not speech
    start_re = re.compile(src["start_regex"]) if src.get("start_regex") else None
    dropped = 0
    if start_re:
        k = next((i for i, t in enumerate(turns) if start_re.search(" ".join(t["paras"]))), None)
        if k is None:
            raise ParseError("start marker not found")
        dropped, turns = k, turns[k:]
    if not turns:
        raise ParseError("no labelled paragraphs")
    title = norm(meta(soup, "og:title") or soup.title.get_text())
    date, basis = None, None
    m = re.search(rf"{MONTHS} \d{{1,2}}, \d{{4}}", " ".join(el_text(e) for e in ps[:3]))
    if m:
        date, basis = parse_date(m.group(0)), f"date = event date stated in transcript intro ('{m.group(0)}')"
    else:
        tm = (soup.find("time", class_=re.compile("published|entry-date")) or soup.find("time"))
        pt = meta(soup, "article:published_time") or (tm.get("datetime") if tm else None)
        if pt:
            site = "singjupost" if src["parser"] == "singjupost" else "source"
            date, basis = pt[:10], f"date = {site} page publication date (event date not stated; event may be earlier)"
    return {"title": title, "date": date, "turns": turns, "method": "bs4:singjupost_labels",
            "dropped_cold_open_segments": dropped, "embedded_labels_split": n_embedded,
            "note": ("THIRD-PARTY transcript (singjupost.com), accuracy unverified" if src["parser"] == "singjupost"
                     else None),
            "date_note": basis or "no date found"}


LABEL_TED = re.compile(r"^\[(\d{1,2}:\d{2}:\d{2})\]\s*([A-Z][\w .’'\-]{1,40}?):\s*")


def p_ted(soup, src):
    """ted.com podcast transcripts: <p>[hh:mm:ss] Name: text</p>, unlabelled <p> continue the turn."""
    ps = soup.find_all("p")
    lab = [p for p in ps if LABEL_TED.match(el_text(p))]
    if not lab:
        raise ParseError("no labelled paragraphs")
    parents = {id(p.parent) for p in lab}
    start_re = re.compile(src["start_regex"]) if src.get("start_regex") else None
    turns, cur, started, dropped = [], None, False, 0
    for p in ps:
        if id(p.parent) not in parents:
            continue
        t = el_text(p)
        m = LABEL_TED.match(t)
        if m:
            cur = m.group(2).strip()
            t = t[m.end():]
            if not started and (start_re is None or start_re.search(t)):
                started = True
        if started:
            add_turn(turns, cur, t)
        elif m:
            dropped += 1
    if not started:
        raise ParseError("start marker not found")
    title = norm(meta(soup, "og:title") or soup.title.get_text())
    date = None
    m = re.search(r"(January|February|March|April|May|June|July|August|September|October|November|December) \d{1,2}, \d{4}",
                  " ".join(el_text(p) for p in ps[:5]))
    if m:
        date = parse_date(m.group(0))
    return {"title": title, "date": date, "turns": turns, "method": "bs4:ted_bracket_labels",
            "dropped_cold_open_segments": dropped}


TS_ONLY = re.compile(r"^\(?\d{1,2}:\d{2}(:\d{2})?( - \d{1,2}:\d{2}(:\d{2})?)?\)?:?$")


def p_substack_transcript(soup, src):
    """Substack (dwarkesh.com) transcripts: after the 'Transcript' heading, a <p> consisting only of a bold
    speaker name (optionally followed by a timestamp span) opens a turn; following <p>/<blockquote>/<li>
    continue it. h3/h4 chapter headings are skipped."""
    body = soup.select_one("div.available-content")
    if body is None:
        raise ParseError("no div.available-content (paywalled or changed layout)")
    els = body.find_all(["p", "h1", "h2", "h3", "h4", "blockquote", "li", "pre"])
    start = next((i for i, e in enumerate(els) if e.name in ("h1", "h2", "h3") and el_text(e).lower() == "transcript"), None)
    if start is None:
        raise ParseError("no Transcript heading")
    turns, cur, n_heads = [], None, 0
    for e in els[start + 1:]:
        if e.name in ("h1", "h2", "h3", "h4"):
            n_heads += 1
            continue
        # skip elements nested inside another collected element (li in blockquote, p in li ...)
        if e.find_parent(["blockquote", "li"]) and e.find_parent(["blockquote", "li"]) in els:
            continue
        t = el_text(e)
        strong = e.find(["strong", "b"]) if e.name == "p" else None
        if strong:
            name = el_text(strong)
            rest = norm(t[len(name):]) if t.startswith(name) else None
            if name and rest is not None and (rest == "" or TS_ONLY.match(rest)) and len(name) < 40:
                cur = name
                continue
        if cur is None:
            continue
        add_turn(turns, cur, t)
    title = norm(meta(soup, "og:title"))
    times = [t.get("datetime") for t in soup.find_all("time") if t.get("datetime")]
    ld = soup.find("script", type="application/ld+json")
    date = None
    if ld:
        try:
            date = json.loads(ld.string).get("datePublished", "")[:10] or None
        except (json.JSONDecodeError, AttributeError):
            pass
    date = date or (times[0][:10] if times else None)
    return {"title": title, "date": date, "turns": turns, "method": "bs4:substack_bold_speaker",
            "chapter_headings_skipped": n_heads}


# ---------------------------------------------------------------- prose parsers

BLOCKS = ["p", "h1", "h2", "h3", "h4", "h5", "li", "blockquote", "pre"]


def block_paras(container: Tag) -> list[str]:
    """Leaf-ish block elements in document order (an element containing another collected block is skipped
    in favour of its children, so nothing is counted twice)."""
    out = []
    for e in container.find_all(BLOCKS):
        if e.find(BLOCKS):
            # container block (e.g. li holding p's): take only its own direct text if any
            own = norm("".join(c for c in e.find_all(string=True, recursive=False) if isinstance(c, NavigableString)))
            if own:
                out.append(own)
            continue
        t = el_text(e)
        if t:
            out.append(t)
    return out


def p_posthaven(soup, src):
    body = soup.select_one("div.posthaven-post-body")
    if body is None:
        raise ParseError("no posthaven-post-body")
    for g in body.select(".posthaven-gallery, figure, script, style"):
        g.decompose()
    paras = block_paras(body)
    # posthaven often puts text directly in the body div separated by <br>: fall back to whole text
    if not paras or sum(map(len, paras)) < 0.8 * len(norm(body.get_text())):
        paras = [norm(x) for x in re.split(r"\n\s*\n", body.get_text("\n")) if norm(x)]
        method = "bs4:posthaven_fulltext"
    else:
        method = "bs4:posthaven_blocks"
    title = norm(meta(soup, "og:title") or soup.select_one(".post-title").get_text())
    date = None
    tm = soup.find("time") or soup.select_one(".posthaven-formatted-date")
    if tm:
        date = (tm.get("datetime") or "")[:10] or None
        if not date and tm.get("data-unix-time"):
            from zoneinfo import ZoneInfo  # posthaven stores unix time; author is US-Pacific based
            date = datetime.fromtimestamp(int(tm["data-unix-time"]), ZoneInfo("America/Los_Angeles")).strftime("%Y-%m-%d")
    return {"title": title, "date": date, "paras": paras, "method": method}


def p_darioamodei(soup, src):
    body = (soup.select_one("article") or soup.select_one("main"))
    if body is None:
        raise ParseError("no article/main")
    for g in body.select("script, style, nav, figure, header .date"):
        g.decompose()
    paras = block_paras(body)
    title = norm(meta(soup, "og:title") or soup.title.get_text())
    date = None
    tm = body.find("time") or soup.find("time")
    note = None
    if tm:
        date = parse_date(tm.get("datetime") or tm.get_text())
        if re.fullmatch(r"[A-Z][a-z]+ \d{4}", norm(tm.get_text())):
            note = f"date precision: month only (page shows '{norm(tm.get_text())}'; day taken from the datetime attribute, unverified)"
    return {"title": title, "date": date, "paras": paras, "method": "bs4:darioamodei_blocks", "note": note}


def p_selector(soup, src):
    """Generic: block elements inside the CSS selector given as `selector` in the sources file."""
    body = soup.select_one(src["selector"])
    if body is None:
        raise ParseError(f"selector {src['selector']!r} not found")
    for g in body.select("script, style, nav, figure"):
        g.decompose()
    title = norm(meta(soup, "og:title") or (soup.title.get_text() if soup.title else ""))
    return {"title": title, "date": None, "paras": block_paras(body), "method": f"bs4:selector({src['selector']})"}


def p_trafilatura(soup, src, raw: bytes = b""):
    import trafilatura
    txt = trafilatura.extract(raw.decode("utf-8", "replace"), favor_precision=True, include_comments=False,
                              include_tables=False, deduplicate=False)
    if not txt:
        raise ParseError("trafilatura returned nothing")
    md = trafilatura.extract_metadata(raw.decode("utf-8", "replace"))
    return {"title": md.title if md else "", "date": md.date if md else None,
            "paras": [norm(x) for x in txt.split("\n") if norm(x)], "method": "trafilatura"}


LABEL_YC = re.compile(r"^(.{2,40}?)\s*\[\d{1,2}:\d{2}(?::\d{2})?\]\s*[–-]\s*$")


def p_yc(soup, src):
    """ycombinator.com blog transcripts: <p><span class="bt-listen">Name [mm:ss] –</span> text</p>;
    unlabelled <p> in the same container continue the turn."""
    body = soup.select_one("article div.prose") or soup.select_one("article")
    turns, cur = [], None
    for p in body.find_all("p"):
        sp = p.find("span", class_="bt-listen")
        t = el_text(p)
        if sp is not None:
            m = LABEL_YC.match(el_text(sp))
            if m:
                cur = m.group(1).strip()
                t = norm(t[len(el_text(sp)):]) if t.startswith(el_text(sp)) else t
        if cur is not None:
            add_turn(turns, cur, t)
    if not turns:
        raise ParseError("no labelled paragraphs")
    title = norm(meta(soup, "og:title") or soup.find("h1").get_text())
    m = re.search(r"(January|February|March|April|May|June|July|August|September|October|November|December) \d{1,2}, \d{4}",
                  soup.find("article").get_text(" "))
    return {"title": title, "date": parse_date(m.group(0)) if m else None, "turns": turns, "method": "bs4:yc_span_labels"}


def vtt_cues(raw: bytes) -> list[str]:
    """Cue payload texts of a WebVTT file, in order (timing lines, cue numbers and header removed).
    Inline tags are kept here so that <v> voice spans can be read; entities are left for the caller."""
    txt = raw.decode("utf-8-sig").replace("\r\n", "\n")
    cues = []
    for block in re.split(r"\n\s*\n", txt):
        lines = [l for l in block.split("\n") if l.strip()]
        lines = [l for l in lines if l.strip() != "WEBVTT" and not re.fullmatch(r"\d+", l.strip())
                 and "-->" not in l and not l.startswith(("NOTE", "STYLE", "Kind:", "Language:"))]
        if lines:
            cues.append(" ".join(lines))
    return cues


def p_vtt(soup, src, raw):
    """WebVTT captions. Two label styles: '>> NAME:' inline (human captions) and <v ID> voice spans
    (IDs mapped to names by the `voice_map` in the sources file). Cues without a label continue the
    current turn. Bracketed/parenthesised sound cues such as '(Music playing)' are dropped."""
    import html as _html
    vmap = {str(k): v for k, v in (src.get("voice_map") or {}).items()}
    stream = []  # (label or None, text)
    for c in vtt_cues(raw):
        for m in re.finditer(r"<v(?:\.[\w.]+)?\s+([^>]+)>(.*?)(?:</v>|$)|([^<]+)", c):
            if m.group(1) is not None:
                stream.append((vmap.get(m.group(1).strip(), "VOICE " + m.group(1).strip()), m.group(2)))
            elif m.group(3) and m.group(3).strip():
                stream.append((None, m.group(3)))
    turns, cur = [], None
    for lab, t in stream:
        t = _html.unescape(re.sub(r"<[^>]+>", "", t))
        parts = re.split(r">>\s*([A-Z][A-Z .'\-]{1,40}):", t)  # '>> NAME:' labels inside the text
        if lab:
            cur = lab
        for i, seg in enumerate(parts):
            if i % 2 == 1:
                cur = seg.strip()
                continue
            seg = norm(re.sub(r"^\s*[\(\[][^\)\]]*[\)\]]\s*$", "", seg))
            if seg and cur:
                if turns and turns[-1]["speaker"] == cur:
                    turns[-1]["paras"][-1] += " " + seg  # captions: one paragraph per turn
                else:
                    turns.append({"speaker": cur, "paras": [seg]})
    if not turns:
        raise ParseError("no labelled cues")
    return {"title": src.get("title", ""), "date": src.get("date"), "turns": turns, "method": "vtt_labels"}


PARSERS = {
    "lex": p_lex, "cwt": p_cwt, "ted": p_ted, "substack_transcript": p_substack_transcript,
    "posthaven": p_posthaven, "singjupost": p_singjupost,
    # generic labelled transcript: same logic as singjupost inside the CSS `selector` given in the sources file
    # (labels = bold name or ALL-CAPS name, optional (timestamp), colon; unlabelled paragraphs continue the turn)
    "labels": p_singjupost, "yc": p_yc, "vtt": p_vtt, "darioamodei": p_darioamodei, "trafilatura": p_trafilatura, "selector": p_selector,
}


# Site-specific parsers contributed per speaker live in scripts/site_parsers/<slug>.py, each defining
# PARSERS = {"<slug>_<site>": fn}. fn(soup, src) returns the same dict shape as the parsers above
# (use helpers from this module: el_text, norm, add_turn, meta, parse_date, ParseError, block_paras).
def _load_plugins():
    # plugins do `from extract import ...`; make that the same module when run as a script
    sys.modules.setdefault("extract", sys.modules[__name__])
    import importlib.util
    d = Path(__file__).resolve().parent / "site_parsers"
    for f in sorted(d.glob("*.py")) if d.exists() else []:
        spec = importlib.util.spec_from_file_location(f"site_parsers.{f.stem}", f)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        for k, v in getattr(mod, "PARSERS", {}).items():
            if k in PARSERS:
                raise RuntimeError(f"parser name clash: {k} ({f})")
            PARSERS[k] = v


_load_plugins()


# ---------------------------------------------------------------- driver

def load_sources(slug: str) -> list[dict]:
    return yaml.safe_load((SOURCES / f"{slug}.yaml").read_text())["docs"]


def extract_doc(slug: str, src: dict) -> dict:
    raw = gzip.decompress(raw_path(slug, src["doc_id"]).read_bytes())
    soup = BeautifulSoup(raw, "lxml")
    fn = PARSERS[src["parser"]]
    res = fn(soup, src, raw) if fn in (p_trafilatura, p_vtt) else fn(soup, src)
    date = src.get("date") or res.get("date")  # a date in the sources file overrides the page
    row = {"doc_id": src["doc_id"], "title": src.get("title") or res["title"], "date": date or "",
           "extraction_method": res["method"], "url": src["url"]}
    # the sources file is the single source of truth for descriptive metadata
    for k in ("stratum", "genre", "venue", "transcript_quality", "ghostwriting_risk"):
        if src.get(k):
            row[k] = src[k]
    if not src.get("ghostwriting_risk") and src.get("stratum") == "core":
        row["ghostwriting_risk"] = "low"  # unscripted spoken turns
    notes = [n for n in (src.get("notes"), res.get("note"), None if src.get("date") else res.get("date_note")) if n]
    if notes:
        row["notes"] = " | ".join(notes)
    if "turns" in res:
        out = TURNS / slug / f"{src['doc_id']}.json"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps({k: v for k, v in res.items()}, ensure_ascii=False, indent=1))
        upsert_row(slug, row)
        import diarize
        diarize.diarize_doc(slug, src)
    else:
        txt = "\n\n".join(res["paras"]).strip() + "\n"
        p = text_path(slug, src["doc_id"])
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(txt, encoding="utf-8")
        row.update(speaker_turns_only="true", transcript_quality="n/a", token_count=str(count_tokens(txt)))
        upsert_row(slug, row)
    return row


def main():
    slug, ids = sys.argv[1], set(sys.argv[2:])
    for src in load_sources(slug):
        if ids and src["doc_id"] not in ids:
            continue
        if not raw_path(slug, src["doc_id"]).exists():
            print("MISSING RAW", src["doc_id"]); continue
        try:
            r = extract_doc(slug, src)
            print("ok", src["doc_id"], r.get("date"), r["extraction_method"])
        except ParseError as e:
            print("PARSE ERROR", src["doc_id"], e)


if __name__ == "__main__":
    main()
