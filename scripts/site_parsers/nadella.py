"""Site parsers contributed by the nadella agent (Stage 3).

nadella_boldqa      : edited print/web Q&A transcripts where the interviewer's questions are set in bold
                      and the guest's answers are plain paragraphs, with no speaker labels
                      (theverge.com Decoder transcripts; Business Insider interviews syndicated on Yahoo).
nadella_freakonomics: freakonomics.com episode transcripts: interview tape sits in <blockquote><p><em>
                      NAME: text</em></p>; narration outside blockquotes is the host's voice-over and is
                      skipped. Labels are "DUBNER:", "NADELLA:", "Satya NADELLA:" (first name in mixed case).
nadella_ted         : ted.com podcast transcripts whose speaker label is "[hh:mm:ss] Name:" and whose text
                      contains inline "[hh:mm:ss]" timestamps. A label without a name ("[00:00:54]:")
                      continues the current speaker. Inline timestamps are not speech: the paragraph is
                      split at each one (pieces stay verbatim substrings of the raw page).
"""
from __future__ import annotations

import re

from extract import ParseError, add_turn, el_text, meta, norm, parse_date  # noqa: F401


def _bold_share(p) -> float:
    full = re.sub(r"\s", "", el_text(p))
    if not full:
        return 0.0
    bold = "".join(re.sub(r"\s", "", el_text(b)) for b in p.find_all(["strong", "b"])
                   if not b.find_parent(["strong", "b"]))
    return len(bold) / len(full)


def p_boldqa(soup, src):
    """Bold paragraph = interviewer (src['host']); plain paragraph = guest (src['guest']).
    src keys: para_selector (CSS for transcript paragraphs), start_regex (first transcript paragraph;
    default: first bold paragraph), stop_regex (first paragraph after the transcript), skip_regex
    (in-transcript promos / pull quotes to drop)."""
    ps = [p for p in soup.select(src["para_selector"]) if el_text(p)]
    if not ps:
        raise ParseError("no paragraphs for para_selector")
    start_re = re.compile(src["start_regex"]) if src.get("start_regex") else None
    stop_re = re.compile(src["stop_regex"]) if src.get("stop_regex") else None
    skip_re = re.compile(src["skip_regex"]) if src.get("skip_regex") else None
    host, guest = src.get("host", "Interviewer"), src.get("guest", "Guest")
    turns, started, skipped, pre = [], False, 0, 0
    for p in ps:
        t = el_text(p)
        is_q = _bold_share(p) >= 0.8
        if not started:
            if (start_re.search(t) if start_re else is_q):
                started = True
            else:
                pre += 1
                continue
        if stop_re and stop_re.search(t):
            break
        if skip_re and skip_re.search(t):
            skipped += 1
            continue
        add_turn(turns, host if is_q else guest, t)
    if not turns:
        raise ParseError("no transcript turns")
    title = norm(meta(soup, "og:title") or soup.title.get_text())
    pt = meta(soup, "article:published_time", "parsely-pub-date", "date")
    if not pt:
        tm = soup.find("time", attrs={"datetime": True})
        pt = tm["datetime"] if tm else None
    return {"title": title, "date": pt[:10] if pt else None, "turns": turns, "method": "bs4:bold_question_qa",
            "dropped_cold_open_segments": pre, "skipped_promos": skipped,
            "date_note": "date = page publication date" if pt else "no date found"}


LABEL_FK = re.compile(r"^((?:[A-Z][a-z]+\s+)?[A-Z][A-Z.\-’']{1,30}):\s*")


def p_freakonomics(soup, src):
    ps = [p for p in soup.select("blockquote p") if el_text(p)]
    turns, cur = [], None
    for p in ps:
        t = el_text(p)
        m = LABEL_FK.match(t)
        if m:
            cur, t = norm(m.group(1)), norm(t[m.end():])
        if cur is None:
            continue
        add_turn(turns, cur, t)
    if not turns:
        raise ParseError("no labelled blockquote paragraphs")
    title = norm(meta(soup, "og:title") or soup.title.get_text())
    pt = meta(soup, "article:published_time")
    return {"title": title, "date": pt[:10] if pt else None, "turns": turns, "method": "bs4:freakonomics_blockquote_labels",
            "date_note": "date = page publication date" if pt else "no date found"}


LABEL_TEDX = re.compile(r"^\[(\d{1,2}:\d{2}:\d{2})\]\s*([A-Z][\w .’'\-]{0,40}?)?\s*:\s*")
INLINE_TS = re.compile(r"\s*\[(?:\d{1,2}:\d{2}:\d{2}|Theme Music)\]\s*")  # timestamps and music cues are not speech


def p_ted_inline(soup, src):
    ps = [p for p in soup.select(src.get("selector", "div.text-left p")) if el_text(p)]
    turns, cur, n_split = [], None, 0
    for p in ps:
        t = el_text(p)
        m = LABEL_TEDX.match(t)
        if m:
            if m.group(2):
                cur = m.group(2).strip()
            t = t[m.end():]
        if cur is None:
            continue
        pieces = [x for x in INLINE_TS.split(t) if x.strip()]
        n_split += max(0, len(pieces) - 1)
        for x in pieces:
            add_turn(turns, cur, norm(x))
    if not turns:
        raise ParseError("no labelled paragraphs")
    title = norm(meta(soup, "og:title") or soup.title.get_text())
    date = None
    m = re.search(r"(January|February|March|April|May|June|July|August|September|October|November|December) \d{1,2}, \d{4}",
                  " ".join(el_text(p) for p in soup.find_all("p")[:5]))
    if m:
        date = parse_date(m.group(0))
    return {"title": title, "date": date, "turns": turns, "method": "bs4:ted_inline_timestamps_split",
            "inline_timestamp_splits": n_split, "date_note": "date = episode date shown on transcript page"}


def p_boldname(soup, src):
    """Substack posts without a 'Transcript' heading (blog.eladgil.com): inside src['selector'], after the
    paragraph matching src['start_regex'], a <p> consisting only of a bold speaker name (optional colon) opens
    a turn; following <p>/<li>/<blockquote> continue it. Stops at src['stop_regex'] if given."""
    body = soup.select_one(src["selector"])
    if body is None:
        raise ParseError("selector not found")
    els = [e for e in body.find_all(["p", "li", "blockquote"]) if not e.find_parent(["li", "blockquote"])]
    start_re = re.compile(src["start_regex"])
    stop_re = re.compile(src["stop_regex"]) if src.get("stop_regex") else None
    k = next((i for i, e in enumerate(els) if start_re.search(el_text(e))), None)
    if k is None:
        raise ParseError("start marker not found")
    turns, cur = [], None
    for e in els[k + 1:]:
        t = el_text(e)
        if not t:
            continue
        if stop_re and stop_re.search(t):
            break
        b = e.find(["strong", "b"]) if e.name == "p" else None
        if b is not None and el_text(b).rstrip(":").strip() == t.rstrip(":").strip() and len(t) < 40:
            cur = t.rstrip(":").strip()
            continue
        if cur is not None:
            add_turn(turns, cur, t)
    if not turns:
        raise ParseError("no turns")
    title = norm(meta(soup, "og:title") or soup.title.get_text())
    pt = None
    import json
    ld = soup.find("script", type="application/ld+json")
    if ld:
        try:
            pt = json.loads(ld.string).get("datePublished")
        except (ValueError, AttributeError):
            pt = None
    return {"title": title, "date": pt[:10] if pt else None, "turns": turns, "method": "bs4:bold_name_paragraph",
            "date_note": "date = page publication date" if pt else "no date found"}


PARSERS = {"nadella_boldname": p_boldname, "nadella_boldqa": p_boldqa, "nadella_freakonomics": p_freakonomics, "nadella_ted": p_ted_inline}
