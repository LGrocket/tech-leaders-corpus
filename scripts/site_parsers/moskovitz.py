"""Site parsers for the moskovitz speaker agent (see README.md in this folder)."""
import re

from extract import el_text, norm, add_turn, meta, parse_date, ParseError

# ---------------------------------------------------------------- ericriesshow.com
# Transcript paragraphs: <p>Name (hh:mm:ss):<br/>text</p>; a paragraph with only "(hh:mm:ss):" continues the
# previous speaker. The transcriber also inserts inline "[hh:mm:ss]" markers mid-sentence; these are not speech,
# so the paragraph is split at each marker (pieces stay verbatim substrings of the raw page).
RIES_LAB = re.compile(r"^([A-Z][A-Za-z .\-’']{1,40}?)?\s*\((\d{1,2}:\d{2}:\d{2})\):\s*")
INLINE_TS = re.compile(r"\s*\[\d{1,2}:\d{2}:\d{2}\]\s*")


def p_ericries(soup, src):
    ps = [p for p in soup.find_all("p") if RIES_LAB.match(el_text(p))]
    if not ps:
        raise ParseError("no '(hh:mm:ss):' paragraphs")
    parent = ps[0].parent
    turns, cur, n_inline = [], None, 0
    for p in parent.find_all("p", recursive=False):
        t = el_text(p)
        m = RIES_LAB.match(t)
        if m:
            if m.group(1):
                cur = m.group(1).strip()
            t = t[m.end():]
        if cur is None or not t:
            continue
        pieces = [x for x in INLINE_TS.split(t) if x.strip()]
        n_inline += len(INLINE_TS.findall(t))
        for x in pieces:
            add_turn(turns, cur, norm(x))
    dropped = 0
    if src.get("start_regex"):  # cold-open teaser clips before the host's intro duplicate later passages
        start_re = re.compile(src["start_regex"])
        k = next((i for i, t in enumerate(turns) if start_re.search(" ".join(t["paras"]))), None)
        if k is None:
            raise ParseError("start marker not found")
        dropped, turns = k, turns[k:]
    title = norm(meta(soup, "og:title") or soup.title.get_text())
    d = soup.select_one(".content-publish-date")
    date = parse_date(norm(d.get_text())) if d else None
    return {"title": title, "date": date, "turns": turns, "method": "bs4:ericries_name_timestamp_labels",
            "dropped_cold_open_segments": dropped,
            "date_note": "date = ericriesshow.com episode publication date (recording date not stated)",
            "note": f"inline [hh:mm:ss] markers removed by splitting paragraphs ({n_inline})"}


# ---------------------------------------------------------------- stratechery.com interviews
# Interviewer (Ben Thompson) paragraphs are entirely bold with no label; guest paragraphs open with
# <strong>DM:</strong> (first one: <strong>Dustin Moskovitz:</strong>); plain paragraphs continue the current turn.
STRAT_LAB = re.compile(r"^(Dustin Moskovitz|DM)\s*:\s*")


def p_stratechery(soup, src):
    body = soup.select_one("div.entry-content")
    if body is None:
        raise ParseError("no div.entry-content")
    start_re = re.compile(src.get("start_regex") or r"welcome to Stratechery")
    end_re = re.compile(r"^This Daily Update Interview is also available as a podcast")
    turns, cur, started, odd = [], None, False, []
    for p in body.find_all("p"):
        t = el_text(p)
        if not t:
            continue
        if not started:
            if start_re.search(t):
                started = True
            else:
                continue
        if end_re.search(t):
            break
        strong = p.find("strong")
        m = STRAT_LAB.match(t)
        if m and strong is not None and el_text(strong).rstrip(": ").strip() == m.group(1):
            cur, t = m.group(1), norm(t[m.end():])
        elif strong is not None and el_text(strong) == t:
            cur = "Ben Thompson"
        elif cur == "Ben Thompson":
            odd.append(t[:60])
        add_turn(turns, cur, t)
    if not turns:
        raise ParseError("no turns")
    title = norm(meta(soup, "og:title") or soup.title.get_text())
    pt = meta(soup, "article:published_time")
    return {"title": title, "date": pt[:10] if pt else None, "turns": turns, "method": "bs4:stratechery_bold_questions",
            "date_note": "date = stratechery.com publication date (recording date not stated)",
            "note": (f"plain paragraphs after interviewer turn: {odd}" if odd else None)}


PARSERS = {"moskovitz_ericries": p_ericries, "moskovitz_stratechery": p_stratechery}
