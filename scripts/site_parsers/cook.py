"""Site parsers for the Tim Cook (cook) shard.

cook_labels      generic labelled transcript (narration_regex: paragraph = reporter voice-over, e.g. "TRACK 3")
                 generic labelled transcript (bold or ALL-CAPS "NAME:" labels, incl. "Name (Host):",
                 "TIM COOK, CEO, APPLE:"); several turns inside one <p> split at <br> (CBS);
                 TV-script handling: ((BEGIN VIDEOCLIP)) ... ((END VIDEOCLIP))/((COMMERCIAL)) segments are
                 clip soundbites/teasers (speakers prefixed "CLIP:" so diarize drops them); stand-alone stage
                 directions "(APPLAUSE)", "[advertisement]" are skipped. Options: selector, start_regex,
                 end_regex (turn containing the match and all later turns are dropped), stop_regex (paragraph
                 at which parsing stops: footers), bold_q (fully bold paragraph = interviewer question,
                 unlabelled plain paragraph after it = target[0]).
cook_sj_range    singjupost parser + start_regex/end_regex cut (for a composite page split into two documents).
cook_fortune_gs  fortune.com 2012 Goldman Sachs "edited transcript": bold topic headings (stand-ins for the
                 questions) + Cook's answers.
"""
from __future__ import annotations

import re

from bs4 import BeautifulSoup

from extract import ParseError, add_turn, el_text, meta, norm, p_singjupost, parse_date

LABEL = re.compile(r"^([A-Z][A-Za-z.’'\- ]{0,40}?(?:\s*\([A-Za-z ]{1,20}\))?(?:,\s*[A-Z][A-Z ,]{1,30}?)?)\s*:\s*")
STAGE = re.compile(r"^(?:\(+[^()]*\)+|\[[^\[\]]*\]|#\s*#\s*#|-{3,}|EPISODE BEGINS)$", re.I)
CLIP_BEGIN = re.compile(r"^\(+\s*BEGIN VIDEO ?CLIP\s*\)+$", re.I)
CLIP_END = re.compile(r"^(?:\(+\s*(?:END VIDEO ?CLIP|COMMERCIAL(?: BREAK)?)\s*\)+|#\s*#\s*#)$", re.I)


def _segments(p):
    """Text segments of a <p>: split at <br> only where the next segment starts with a bold label."""
    html = str(p)
    parts = re.split(r"(?:<br\s*/?>\s*(?:&nbsp;|\xa0|\s)*)+(?=<(?:strong|b)>)", html)
    if len(parts) == 1:
        return [(p, el_text(p))]
    out = []
    for part in parts:
        frag = BeautifulSoup(part, "lxml")
        out.append((frag, el_text(frag)))
    return out


def _label(el, t):
    m = LABEL.match(t)
    if not m:
        return None
    name = norm(m.group(1))
    if not any(c.isalpha() for c in name):
        return None
    bold = el.find(["strong", "b"])
    bold_name = bold is not None and el_text(bold).rstrip(": ").strip() == name
    base = re.sub(r"\s*\(.*?\)|,.*$", "", name)
    if base.upper() == base or bold_name:
        return name, m.end()
    return None


def _cut(turns, src):
    start_re = re.compile(src["start_regex"]) if src.get("start_regex") else None
    end_re = re.compile(src["end_regex"]) if src.get("end_regex") else None
    dropped = 0
    if start_re:
        k = next((i for i, t in enumerate(turns) if start_re.search(" ".join(t["paras"]))), None)
        if k is None:
            raise ParseError("start marker not found")
        dropped, turns = k, turns[k:]
    if end_re:
        k = next((i for i, t in enumerate(turns) if end_re.search(" ".join(t["paras"]))), None)
        if k is None:
            raise ParseError("end marker not found")
        turns = turns[:k]
    return turns, dropped


def p_cook_labels(soup, src):
    sel = src.get("selector")
    if sel:
        body = soup.select_one(sel)
        if body is None:
            raise ParseError(f"no {sel}")
        ps = body.find_all("p")
    else:  # container holding most labelled paragraphs
        ps = soup.find_all("p")
        counts = {}
        for p in ps:
            if _label(p, el_text(p)):
                counts[id(p.parent)] = counts.get(id(p.parent), 0) + 1
        if not counts:
            raise ParseError("no labelled paragraphs")
        best = max(counts, key=counts.get)
        ps = [p for p in ps if id(p.parent) == best]
    stop_re = re.compile(src["stop_regex"]) if src.get("stop_regex") else None
    narr_re = re.compile(src["narration_regex"]) if src.get("narration_regex") else None
    bold_q = src.get("bold_q", False)
    default = src["target"][0]
    turns, cur, in_clip, n_stage, n_clip = [], None, False, 0, 0
    for p in ps:
        for el, t in _segments(p):
            if not t:
                continue
            if stop_re and stop_re.search(t):
                break
            if CLIP_BEGIN.match(t):
                in_clip, cur = True, None
                n_clip += 1
                continue
            if CLIP_END.match(t):
                in_clip, cur = False, None
                continue
            if STAGE.match(t):
                n_stage += 1
                continue
            if narr_re and narr_re.search(t):  # TV voice-over ("TRACK 3 ...") = reporter narration
                cur = "NARRATION"
                m = re.match(r"^TRACK\s*\d*\s*:?\s*", t)
                t = t[m.end():] if m else t
                add_turn(turns, cur, t)
                continue
            lab = _label(el, t)
            if bold_q:
                strong = "".join(el_text(b) for b in el.find_all(["strong", "b"]))
                if norm(strong) == t:  # whole paragraph bold = question
                    if lab:
                        t = norm(t[lab[1]:])
                    add_turn(turns, "INTERVIEWER", t)
                    cur = default
                    continue
            if not lab and bold_q:  # mixed-case unbold label such as "Apple CEO Tim Cook:" (NPR)
                m = re.match(r"^(" + "|".join(map(re.escape, src["target"])) + r")\s*:\s*", t)
                lab = (m.group(1), m.end()) if m else None
            if lab:
                cur, t = lab[0], norm(t[lab[1]:])
            elif cur is None:
                if bold_q and turns:
                    cur = default
                else:
                    continue  # intro / unattributed text
            add_turn(turns, ("CLIP:" + cur) if in_clip else cur, t)
        else:
            continue
        break
    turns, dropped = _cut(turns, src)
    if not turns:
        raise ParseError("no turns")
    title = norm(meta(soup, "og:title") or soup.title.get_text())
    date = src.get("date")
    if not date:
        pt = meta(soup, "article:published_time", "datePublished", "date")
        date = pt[:10] if pt else None
    return {"title": title, "date": date, "turns": turns, "method": "bs4:cook_labels",
            "dropped_cold_open_segments": dropped, "stage_directions_skipped": n_stage, "video_clips": n_clip,
            "date_note": "date from sources file" if src.get("date") else "date = page publication date"}


def p_cook_sj_range(soup, src):
    sub = dict(src)
    sub.pop("start_regex", None)
    r = p_singjupost(soup, {**sub, "parser": "singjupost"})
    turns, dropped = _cut(r["turns"], src)
    r["turns"], r["dropped_cold_open_segments"] = turns, dropped
    r["method"] = "bs4:singjupost_labels+range"
    r["note"] = "THIRD-PARTY transcript (singjupost.com), accuracy unverified"
    return r


def p_cook_fortune_gs(soup, src):
    body = soup.select_one("div.paywall")
    if body is None:
        raise ParseError("no div.paywall")
    turns, started, n_head = [], False, 0
    for p in body.find_all("p"):
        t = el_text(p)
        if not t:
            continue
        strong = norm("".join(el_text(b) for b in p.find_all(["strong", "b"])))
        if strong and strong == t:
            started = True
            n_head += 1
            add_turn(turns, "HEADING", t)
            continue
        if started:
            add_turn(turns, "Tim Cook", t)
    if not turns:
        raise ParseError("no text")
    title = norm(meta(soup, "og:title") or soup.title.get_text())
    return {"title": title, "date": src.get("date"), "turns": turns, "method": "bs4:fortune_headings_answers",
            "headings": n_head, "date_note": "date from sources file"}


PARSERS = {"cook_labels": p_cook_labels, "cook_sj_range": p_cook_sj_range, "cook_fortune_gs": p_cook_fortune_gs}
