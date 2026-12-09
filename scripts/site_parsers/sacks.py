"""Site parsers for the sacks speaker agent (see README.md in this folder).

sacks_named_labels: generic labelled transcript where labels are not reliably bold/ALL-CAPS:
  - allintranscripts.substack.com: <p><em>Sacks:</em> text</p>
  - hughhewitt.com: <p>HH: text</p> / <p>DS: text</p>
  - sonix.ai resources: <p><strong>Kara Nortman: </strong>text</p>
  - nfx.com: <p><strong>Pete Flint (00:51):</strong></p> followed by unlabelled text paragraphs
  - eriktorenberg.substack.com: <p><strong>David Sacks</strong>: text</p>
  - singjupost.com (All-In): <p><strong>DAVID SACKS:</strong> [00:04:33] text</p>; "VIDEO CLIP BEGINS/ENDS"
    are listed as pseudo-speakers so that played clips are not attributed to the previous speaker
A paragraph opens a turn only if it starts with one of the names in the source's `speakers` list (exact,
case-sensitive), an optional "(mm:ss)" / "(hh:mm:ss)" timestamp, and a colon. Unlabelled paragraphs continue
the current turn; paragraphs before the first label (page chrome, show notes) are ignored.
`end_regex` (optional): stop reading at the first paragraph matching it (footers such as Hewitt's
"End of interview." or Sonix's "The above video transcript ... was transcribed by ...").
`start_regex` (optional): drop turns before the first turn whose text matches it.
A leading "[hh:mm:ss]" / "(hh:mm:ss)" timestamp at the start of a paragraph or turn is removed.
A known speaker label embedded after sentence-final punctuation inside a paragraph ("... foreign… HH: That's
incorrect") is split out as a new turn (counted as embedded_labels_split).
`reassign` (optional): list of {regex, speaker}; a paragraph matching regex is attributed to `speaker`
(and following unlabelled paragraphs continue it). Used for documented mislabels in machine-diarized
transcripts, e.g. a host's question addressed to Sacks that the transcript labels "Sacks:".
Source keys: selector (CSS, default "body"), speakers, start_regex, end_regex, reassign, date.
"""
import re

from extract import el_text, norm, add_turn, meta, parse_date, ParseError

TS = re.compile(r"^[\[(]\d{1,2}:\d{2}(?::\d{2})?[\])]\s*")  # leading "[00:04:33]" is not speech


def p_named_labels(soup, src):
    speakers = src.get("speakers") or []
    if not speakers:
        raise ParseError("no `speakers` list in source")
    lab = re.compile(r"^(" + "|".join(re.escape(s) for s in sorted(speakers, key=len, reverse=True))
                     + r")\s*(?:\(\d{1,2}:\d{2}(?::\d{2})?\))?\s*:\s*")
    body = soup.select_one(src.get("selector", "body"))
    if body is None:
        raise ParseError(f"no {src.get('selector')}")
    end_re = re.compile(src["end_regex"]) if src.get("end_regex") else None
    turns, cur, ended = [], None, False
    inline = re.compile(r"(?<=[.?!…—\-])\s+(" + "|".join(re.escape(x) for x in speakers) + r"):\s+")
    reassign = [(re.compile(r["regex"]), r["speaker"]) for r in src.get("reassign") or []]
    n_inline = n_reassigned = 0
    for e in body.find_all("p"):
        t = el_text(e)
        if not t:
            continue
        if end_re and cur is not None and end_re.search(t):
            ended = True
            break
        m = lab.match(t)
        if m:
            cur, t = m.group(1), t[m.end():]
        elif cur is None:
            continue
        # a label run into the previous sentence ("... foreign… HH: That's actually incorrect") opens a new turn
        for k, seg in enumerate(inline.split(t)):
            if k % 2 == 1:
                cur, n_inline = seg, n_inline + 1
                continue
            seg = TS.sub("", seg.strip()).strip()
            for rx, who in reassign:
                if seg and rx.search(seg):
                    cur, n_reassigned = who, n_reassigned + 1
            add_turn(turns, cur, seg)
    if end_re and not ended:
        raise ParseError("end marker not found")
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
    return {"title": title, "date": date, "turns": turns, "method": "bs4:sacks_named_labels",
            "dropped_cold_open_segments": dropped, "embedded_labels_split": n_inline,
            "paras_reassigned": n_reassigned, "date_note": basis or "no date found"}


PARSERS = {"sacks_named_labels": p_named_labels}
