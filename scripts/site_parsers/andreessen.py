"""Site parsers for the andreessen agent (Stage 3).

andreessen_charlierose: charlierose.com transcript endpoint (/video/transcripts/<id>, the publisher's caption-derived
    transcript loaded by the video page). Markup: <dl><dt>mm:ss</dt><dd><a>Name:</a><span>caption</span>...</dd>.
    Real speakers are 'Charlie Rose' and guests whose label links to /guests/<id>. The caption conversion also
    produced debris labels made of title-cased caption text ('Ok:', 'Aol Shareholder:', 'Ibm During The Summer:').
    The text under a debris label belongs to an unknown speaker (in context it is sometimes the host, sometimes
    the guest), so it is attributed to 'UNATTRIBUTED (caption label debris)' and never kept. Likewise text after
    an inline '>>' caption speaker-change marker inside an entry. A debris label that
    ends with a real speaker's name ('I. Marc Andreessen:') is attributed to that speaker.
andreessen_plain: plain-text labels ('Marc: ...', '>> Marc Andreessen: ...') given by `label_regex` (named group
    `name`) in the sources file; only <p> that share a parent with labelled <p> are read; unlabelled <p> continue
    the turn; paragraphs before the first label (page intro) are dropped. Optional `drop_text`: exact passages
    removed from turns (read-aloud written text); the speaker's own words around them stay, as separate paragraphs.
"""
import re

from extract import el_text, norm, add_turn, meta, ParseError

DEBRIS = "UNATTRIBUTED (caption label debris)"


def p_charlierose(soup, src):
    dds = soup.find_all("dd")
    if not dds:
        raise ParseError("no <dd> transcript entries")
    real = {"Charlie Rose"}
    for dd in dds:
        a = dd.find("a")
        if a is not None and a.get("href", "").startswith("/guests/"):
            real.add(norm(a.get_text()).rstrip(":").strip())
    turns, n_debris = [], 0
    for dd in dds:
        a = dd.find("a")
        name = norm(a.get_text()).rstrip(":").strip() if a else ""
        if name not in real:
            hit = next((r for r in real if name.endswith(r)), None)
            if hit:
                name = hit
            else:
                name, n_debris = DEBRIS, n_debris + 1
        text = norm(" ".join(el_text(s) for s in dd.find_all("span")))
        if ">>" in text:  # inline caption speaker change of unknown identity: rest of the entry is unattributed
            head, tail = text.split(">>", 1)
            add_turn(turns, name, norm(head))
            name, text, n_debris = DEBRIS, norm(tail), n_debris + 1
        add_turn(turns, name, text)
    return {"title": src.get("title") or "Charlie Rose transcript", "date": src.get("date"), "turns": turns,
            "method": "bs4:charlierose_dl_transcript",
            "note": f"{n_debris} caption-debris label segments unattributed and dropped" if n_debris else None}


def p_plain(soup, src):
    lab_re = re.compile(src["label_regex"])
    ps = [p for p in soup.find_all("p") if el_text(p)]
    lab = [p for p in ps if lab_re.match(el_text(p))]
    if not lab:
        raise ParseError("no labelled paragraphs")
    parents = {id(p.parent) for p in lab}
    turns, cur = [], None
    for p in ps:
        if id(p.parent) not in parents:
            continue
        t = el_text(p)
        m = lab_re.match(t)
        if m:
            cur, t = m.group("name").strip(), t[m.end():]
        if cur is not None:
            add_turn(turns, cur, norm(t))
    n_dropped = 0
    for drop in src.get("drop_text") or []:  # exact passages not in the speaker's own words (e.g. read-aloud text)
        hit = False
        for tr in turns:
            new = []
            for para in tr["paras"]:
                if drop in para:
                    hit = True
                    new += [x for x in (norm(y) for y in para.split(drop)) if x]  # remainders become own paragraphs
                else:
                    new.append(para)
            tr["paras"] = new
        if not hit:
            raise ParseError(f"drop_text not found: {drop[:40]}")
        n_dropped += 1
    turns = [tr for tr in turns if tr["paras"]]
    title = norm(meta(soup, "og:title") or soup.title.get_text())
    pt = meta(soup, "article:published_time")
    tm = soup.find("time")
    date = (pt or (tm.get("datetime") if tm and tm.get("datetime") else "") or "")[:10] or None
    return {"title": title, "date": date, "turns": turns, "method": "bs4:plain_text_labels",
            "drop_text_removed": n_dropped,
            "date_note": "date = page publication date" if date else "no date found"}


PARSERS = {"andreessen_charlierose": p_charlierose, "andreessen_plain": p_plain}
