"""Site parsers for the Thiel shard (stage 3).

thiel_hoover       hoover.org Uncommon Knowledge transcripts. Three label styles occur across page generations:
                   '>> Peter Robinson: ...' (plain text, 2024), '<em>Peter Thiel:</em> ...' (2022) and plain
                   'Peter Thiel: ...' (2020/2021). A label is 'Name:' at the start of a <p> where Name is 1-4
                   capitalised words and occurs as a label at least twice on the page. Only <p> that share a parent
                   with labelled paragraphs are read (avoids page chrome); reading starts at the first label.
thiel_charlierose  charlierose.com transcript fragments (https://charlierose.com/video/transcripts/<id>):
                   <dd><a>Name:</a><span>caption line</span>...</dd>, one <dd> per turn.
                   Captioner sometimes puts a caption phrase in the label slot (e.g. 'Ok:', 'Nafta In The U.S. Today:');
                   those are kept as their own (unmatched) labels, i.e. dropped from the speaker text.
thiel_kristol      conversationswithbillkristol.org: <p><span class="colon">NAME:</span> text</p>; unlabelled <p> continue
                   the turn. Section headings (<p> whose whole text is bold), the TOC and the closing '[END]' are skipped.
"""
from __future__ import annotations

import re
from collections import Counter

from bs4 import BeautifulSoup

from extract import ParseError, add_turn, el_text, meta, norm

LABEL_HOOVER = re.compile(r"^(?:>>\s*)?([A-Z][A-Za-z.'’\-]+(?: [A-Z][A-Za-z.'’\-]+){0,3})\s*:\s*")


def _title(soup, src):
    if src.get("title"):
        return src["title"]
    t = meta(soup, "og:title") or (soup.title.get_text() if soup.title else "")
    return norm(t)


def p_hoover(soup, src):
    ps = [p for p in soup.find_all("p") if el_text(p)]
    cnt = Counter(m.group(1) for p in ps if (m := LABEL_HOOVER.match(el_text(p))))
    known = {n for n, c in cnt.items() if c >= 2}
    if not known:
        raise ParseError("no labels")
    lab = [p for p in ps if (m := LABEL_HOOVER.match(el_text(p))) and m.group(1) in known]
    parents = {id(p.parent) for p in lab}
    turns, cur = [], None
    for p in ps:
        if id(p.parent) not in parents:
            continue
        t = el_text(p)
        m = LABEL_HOOVER.match(t)
        if m and m.group(1) in known:
            cur, t = m.group(1), norm(t[m.end():])
        if cur is None:
            continue
        add_turn(turns, cur, t)
    if not turns:
        raise ParseError("no turns")
    return {"title": _title(soup, src), "date": None, "turns": turns, "method": "bs4:hoover_labels",
            "date_note": "date from sources file"}


def p_charlierose(soup, src):
    dds = soup.find_all("dd")
    if not dds:
        raise ParseError("no <dd> turns")
    turns = []
    for dd in dds:
        a = dd.find("a")
        if a is None:
            raise ParseError("dd without label")
        name = norm(a.get_text()).rstrip(":").strip()
        body = BeautifulSoup(str(dd), "lxml")
        body.find("a").decompose()
        t = el_text(body)
        if t:
            turns.append({"speaker": name, "paras": [t]})
    return {"title": src.get("title", ""), "date": None, "turns": turns, "method": "bs4:charlierose_dd",
            "date_note": "date from sources file"}


def p_kristol(soup, src):
    body = soup.find("article")
    if body is None:
        raise ParseError("no article")
    turns, cur, skipped = [], None, 0
    for p in body.find_all("p"):
        t = el_text(p)
        if not t:
            continue
        lab = p.find("span", class_="colon")
        if lab is not None and t.startswith(el_text(lab)):
            cur = el_text(lab).rstrip(":").strip()
            t = norm(t[len(el_text(lab)):])
        else:
            bold = " ".join(el_text(b) for b in p.find_all(["strong", "b"]))
            if norm(bold) == t or t == "[END]":  # section heading / TOC / end marker
                skipped += 1
                continue
        if cur is None:
            continue
        add_turn(turns, cur, t)
    if not turns:
        raise ParseError("no turns")
    return {"title": _title(soup, src), "date": None, "turns": turns, "method": "bs4:kristol_colon_span",
            "headings_skipped": skipped, "date_note": "date from sources file"}


def p_portalwiki(soup, src):
    """theportal.wiki (fan wiki, third-party): generic bold-label transcript (extract.p_singjupost logic inside
    div.mw-parser-output), plus removal of a stray editor marker 'End' left at the end of one paragraph
    (a line containing only 'End' inside the <p>; not speech)."""
    from extract import p_singjupost
    res = p_singjupost(soup, src)
    n = 0
    for t in res["turns"]:
        for i, p in enumerate(t["paras"]):
            if p.endswith(" End"):
                t["paras"][i], n = p[:-4], n + 1
    res["method"] = "bs4:portalwiki_labels"
    res["end_markers_removed"] = n
    return res


def p_stanfordlawyer(soup, src):
    """law.stanford.edu Stanford Lawyer print Q&A: the interviewer's questions are <strong> at the start of a <p>
    (only the first carries a 'Lemley:' prefix), followed by <br/> and the answer (first one prefixed 'Thiel:').
    Paragraphs without a leading <strong> continue the answer. Reading starts at the first 'Lemley:' paragraph,
    within that paragraph's parent container."""
    from bs4 import Tag
    first = next((p for p in soup.find_all("p") if el_text(p).startswith("Lemley:")), None)
    if first is None:
        raise ParseError("no 'Lemley:' paragraph")
    ps = first.parent.find_all("p")
    ps = ps[ps.index(first):]
    q, a = src.get("interviewer", "Mark Lemley"), src.get("guest", "Peter Thiel")
    turns, end_marks = [], 0
    for p in ps:
        for b in p.find_all(["strong", "b"]):
            if el_text(b) == "SL" and b.next_sibling is None:  # magazine end-of-article mark
                b.decompose()
                end_marks += 1
        if not el_text(p):
            continue
        lead = [c for c in p.contents if not (isinstance(c, str) and not c.strip())]
        qparts = []
        while lead and isinstance(lead[0], Tag) and lead[0].name in ("strong", "b"):
            qparts.append(lead.pop(0))
        qt = norm(" ".join(el_text(x) for x in qparts))
        rest = BeautifulSoup("".join(str(x) for x in lead), "lxml")
        at = el_text(rest)
        if qt:
            add_turn(turns, q, re.sub(r"^Lemley:\s*", "", qt))
        if at:
            add_turn(turns, a, re.sub(r"^Thiel:\s*", "", at))
    if not turns:
        raise ParseError("no turns")
    return {"title": _title(soup, src), "date": None, "turns": turns, "method": "bs4:stanfordlawyer_bold_questions",
            "end_marks_removed": end_marks, "date_note": "date from sources file"}


PARSERS = {"thiel_stanfordlawyer": p_stanfordlawyer, "thiel_portalwiki": p_portalwiki, "thiel_hoover": p_hoover, "thiel_charlierose": p_charlierose, "thiel_kristol": p_kristol}
