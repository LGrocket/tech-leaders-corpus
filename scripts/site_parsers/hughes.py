"""Site parsers for the Chris Hughes collection (speaker slug `hughes`).

hughes_recode_vox  Recode Decode transcripts on vox.com (2018-era format): the host's (Kara Swisher's) paragraphs
                   are set entirely in bold; the guest's paragraphs are plain. Only the first turn of each speaker
                   carries a bold "Name:" label. A fully bold paragraph is attributed to the host (`host`, default
                   "Kara Swisher"); a plain paragraph to the guest (`guest`, default "Chris Hughes"). A paragraph that
                   opens with a bold "Name:" label is attributed to that name. Reading starts at the first paragraph
                   that opens with the host label and stops at the "This article originally appeared on" footer.

hughes_br_labels   Transcripts where turns are separated by <br> inside a few large <p> elements (worth.com,
                   transcripts.cnn.com). Inside the CSS `selector`, each <p> is split at <br> into lines; a line
                   opening with a label (bold name, or ALL-CAPS name; CNN's "NAME, TITLE:" form and a leading
                   "[hh:mm:ss]" time stamp allowed) starts a turn; unlabelled lines continue it. Stage directions
                   that fill a whole line, e.g. "(COMMERCIAL BREAK)", are skipped. `start_regex` drops turns before
                   the first match; `stop_regex` ends reading at the first matching line.
"""
from __future__ import annotations

import re

from bs4 import BeautifulSoup, NavigableString, Tag

from extract import ParseError, add_turn, el_text, meta, norm, parse_date


def _bold_text(p: Tag) -> str:
    return "".join(b.get_text() for b in p.find_all(["strong", "b"]))


def _plain_text(p: Tag) -> str:
    """Text of p outside <strong>/<b>."""
    c = BeautifulSoup(str(p), "lxml")
    for b in c.find_all(["strong", "b"]):
        b.decompose()
    return norm(c.get_text())


LABEL_RD = re.compile(r"^([A-Z][A-Za-z .\-’']{1,40}?):\s*")


def p_recode_vox(soup, src):
    host, guest = src.get("host", "Kara Swisher"), src.get("guest", "Chris Hughes")
    ps = [p for p in soup.find_all("p") if "duet--article--standard-paragraph" in " ".join(p.get("class", []))]
    if not ps:
        raise ParseError("no article paragraphs")
    start = next((i for i, p in enumerate(ps) if el_text(p).startswith(host + ":")
                  and _bold_text(p).strip().startswith(host + ":")), None)
    if start is None:
        raise ParseError("host label not found")
    turns, n_labelled = [], 0
    for p in ps[start:]:
        t = el_text(p)
        if not t:
            continue
        if t.startswith("This article originally appeared on"):
            break
        m = LABEL_RD.match(t)
        bold = norm(_bold_text(p))
        if m and re.sub(r"\s+:", ":", bold).startswith(m.group(1).strip() + ":"):
            spk, t, n_labelled = m.group(1).strip(), norm(t[m.end():]), n_labelled + 1
        elif not _plain_text(p):
            spk = host  # wholly bold paragraph = host
        else:
            spk = guest
        add_turn(turns, spk, t)
    if not turns:
        raise ParseError("no turns")
    title = norm(meta(soup, "og:title") or soup.title.get_text())
    pt = meta(soup, "article:published_time", "parsely-pub-date")
    date = pt[:10] if pt else None
    return {"title": title, "date": date, "turns": turns, "method": "bs4:recode_vox_bold_host",
            "explicit_labels": n_labelled,
            "date_note": "date = vox.com transcript publication date (episode released earlier; see notes)"}


LABEL_BR = re.compile(r"^(?:\[\d{1,2}:\d{2}(?::\d{2})?\]\s*)?([A-Z][A-Za-z .\-’']{1,40}?)(,[^:]{1,60})?\s*:\s*")


INLINE_CAPS = re.compile(r"(?<=[.?!\"”'—-])\s+(?=[A-Z][A-Z.\-']+(?: [A-Z][A-Z.\-']+){0,3}(?:,[^:]{1,60})?:\s)")


def _lines(p: Tag) -> list[tuple[str, str]]:
    """Split p at <br> into (text, bold_text) lines."""
    out, cur, bold = [], [], []
    for node in p.descendants:
        if isinstance(node, Tag) and node.name == "br":
            out.append((norm("".join(cur)), norm("".join(bold))))
            cur, bold = [], []
        elif isinstance(node, NavigableString):
            s = str(node)
            cur.append(s)
            if node.find_parent(["strong", "b"]) is not None and node.find_parent("p") is p:
                bold.append(s)
    out.append((norm("".join(cur)), norm("".join(bold))))
    return [(t, b) for t, b in out if t]


def p_br_labels(soup, src):
    sel = src.get("selector")
    body = soup.select_one(sel)
    if body is None:
        raise ParseError(f"no {sel}")
    ps = body.find_all("p") if body.name != "p" else [body]
    if src.get("p_selector"):
        ps = body.select(src["p_selector"])
    start_re = re.compile(src["start_regex"]) if src.get("start_regex") else None
    stop_re = re.compile(src["stop_regex"]) if src.get("stop_regex") else None
    turns, cur, skipped, stopped, n_inline = [], None, 0, False, 0
    for p in ps:
        lines = _lines(p)
        if src.get("inline_caps_labels"):
            # CNN rush transcripts sometimes run the next speaker's "NAME:" into the same line
            split = []
            for t, bold in lines:
                parts = INLINE_CAPS.split(t)
                n_inline += len(parts) - 1
                split += [(x, bold if i == 0 else "") for i, x in enumerate(parts)]
            lines = split
        for t, bold in lines:
            if stop_re and stop_re.search(t):
                stopped = True
                break
            m = LABEL_BR.match(t)
            if m:
                name = m.group(1).strip()
                is_label = name.upper() == name or bold.rstrip(": ").strip().startswith(name)
                if is_label:
                    cur, t = name, norm(t[m.end():])
            if re.fullmatch(r"\([A-Z][A-Z ,.\-']+\)", t):
                skipped += 1  # stage direction, e.g. (COMMERCIAL BREAK)
                continue
            if cur is None:
                continue
            add_turn(turns, cur, t)
        if stopped:
            break
    dropped = 0
    if start_re:
        k = next((i for i, t in enumerate(turns) if start_re.search(" ".join(t["paras"]))), None)
        if k is None:
            raise ParseError("start marker not found")
        dropped, turns = k, turns[k:]
    if not turns:
        raise ParseError("no labelled lines")
    title = norm(meta(soup, "og:title") or soup.title.get_text())
    return {"title": title, "date": None, "turns": turns, "method": f"bs4:br_split_labels({sel})",
            "dropped_cold_open_segments": dropped, "stage_directions_skipped": skipped,
            "embedded_labels_split": n_inline}


PARSERS = {"hughes_recode_vox": p_recode_vox, "hughes_br_labels": p_br_labels}
