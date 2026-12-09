"""Site parsers for the rabois speaker agent (see README.md in this folder).

rabois_named_labels: generic labelled transcript where labels are NOT reliably bold/ALL-CAPS (plain
"Keith Rabois:" paragraphs on podcast.nfx.com, greatness.floodgate.com, saastr.com; bold "Keith:" on
bengreenfieldlife.com; bold "Keith Rabois: [00:06:58]" on delian.substack.com).
A paragraph opens a turn only if it starts with one of the speaker names listed in the source's
`speakers` (exact, case-sensitive) followed by optional spaces and a colon. This explicit whitelist avoids
treating any "Word:" sentence start as a label. Unlabelled paragraphs continue the current turn.
Paragraphs before the first label (page chrome, show notes) are ignored; `end_regex` (optional) stops
reading at the first paragraph matching it (footers, "related posts"); `start_regex` (optional) drops
turns before the first turn whose text matches it (cold-open teasers).
A leading "[hh:mm:ss]" or "(hh:mm:ss)" timestamp at the start of a paragraph is removed (not speech).
Source keys: selector (CSS, default "body"), speakers (list), start_regex, end_regex, date.
"""
import re

from extract import el_text, norm, add_turn, meta, parse_date, ParseError

TS = re.compile(r"^[\[(]\d{1,2}:\d{2}(?::\d{2})?[\])]\s*")


def p_named_labels(soup, src):
    speakers = src.get("speakers") or []
    if not speakers:
        raise ParseError("no `speakers` list in source")
    lab = re.compile(r"^(" + "|".join(re.escape(s) for s in sorted(speakers, key=len, reverse=True)) + r")\s*:\s*")
    body = soup.select_one(src.get("selector", "body"))
    if body is None:
        raise ParseError(f"no {src.get('selector')}")
    end_re = re.compile(src["end_regex"]) if src.get("end_regex") else None
    turns, cur = [], None
    for e in body.find_all("p"):
        t = el_text(e)
        if not t:
            continue
        if end_re and cur is not None and end_re.search(t):
            break
        m = lab.match(t)
        if m:
            cur, t = m.group(1), t[m.end():]
        elif cur is None:
            continue
        add_turn(turns, cur, TS.sub("", t).strip())
    dropped = 0
    if src.get("start_regex"):
        sr = re.compile(src["start_regex"])
        k = next((i for i, x in enumerate(turns) if sr.search(" ".join(x["paras"]))), None)
        if k is None:
            raise ParseError("start marker not found")
        dropped, turns = k, turns[k:]
    if not turns:
        raise ParseError("no labelled paragraphs")
    title = norm(meta(soup, "og:title") or soup.title.get_text())
    date, basis = None, None
    pt = meta(soup, "article:published_time")
    if not pt:
        tm = soup.find("time", attrs={"datetime": True})
        pt = tm["datetime"] if tm else None
    if pt:
        date, basis = parse_date(pt[:10]), "date = page publication date"
    return {"title": title, "date": date, "turns": turns, "method": "bs4:rabois_named_labels",
            "dropped_cold_open_segments": dropped, "date_note": basis or "no date found"}


PARSERS = {"rabois_named_labels": p_named_labels}
