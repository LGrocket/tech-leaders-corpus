"""Keep only the target speaker's turns, using the transcript's own speaker labels.

Reads data/turns/<slug>/<doc_id>.json (written by extract.py), keeps turns whose label matches one of the
source's `target` aliases (case- and whitespace-insensitive, exact match: no fuzzy matching), and writes
data/text/<slug>/<doc_id>.txt with one kept turn per block (blank line between turns, newline between
paragraphs of a turn). If the transcript has no usable labels, writes nothing and flags the manifest row
speaker_turns_only=false.

Usage:
    python scripts/diarize.py SLUG [DOC_ID ...]          # (re)diarize
    python scripts/diarize.py --check SLUG [DOC_ID ...]  # print label counts + first/last 3 kept turns
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import DATA, count_tokens, text_path, upsert_row  # noqa: E402

TURNS = DATA / "turns"


def _key(s: str) -> str:
    return " ".join(s.lower().split())


def kept_turns(slug: str, src: dict) -> tuple[list[dict], dict]:
    data = json.loads((TURNS / slug / f"{src['doc_id']}.json").read_text())
    targets = {_key(t) for t in src.get("target", [])}
    if not targets:
        raise ValueError(f"{src['doc_id']}: no target aliases in sources file")
    keep = [t for t in data["turns"] if _key(t["speaker"]) in targets]
    keep, data["teaser_paras_dropped"] = drop_teasers(keep)
    return keep, data


def drop_teasers(turns: list[dict]) -> tuple[list[dict], int]:
    """Cold-open teasers repeat passages that occur later in the conversation, often cut mid-sentence.
    A kept paragraph is dropped as a teaser if at least half of its words belong to sentences
    (>= 6 words) that occur verbatim (whitespace- and case-normalised) in the LATER kept text."""
    flat = [(i, j, " ".join(p.split()).lower()) for i, t in enumerate(turns) for j, p in enumerate(t["paras"])]
    later = [""] * (len(flat) + 1)
    for a in range(len(flat) - 1, -1, -1):
        later[a] = flat[a][2] + " \n " + later[a + 1]
    drop = set()
    for a, (i, j, p) in enumerate(flat):
        n = len(p.split())
        if n < 10:
            continue
        sents = [x.strip() for x in re.split(r"(?<=[.?!…])\s+", p) if len(x.split()) >= 6]
        hit = sum(len(x.split()) for x in sents if x in later[a + 1])
        if hit / n >= 0.5:
            drop.add((i, j))
    out = []
    for i, t in enumerate(turns):
        paras = [p for j, p in enumerate(t["paras"]) if (i, j) not in drop]
        if paras:
            out.append({**t, "paras": paras})
    return out, len(drop)


def diarize_doc(slug: str, src: dict) -> dict:
    keep, data = kept_turns(slug, src)
    labels = Counter(t["speaker"] for t in data["turns"])
    row = {"doc_id": src["doc_id"]}
    if len(labels) < 2 or not keep:
        p = text_path(slug, src["doc_id"])
        if p.exists():
            p.unlink()
        row.update(speaker_turns_only="false", token_count="0",
                   notes=(src.get("notes", "") + " | diarization failed: labels=" + str(dict(labels))).strip(" |"))
        upsert_row(slug, row)
        return row
    txt = "\n\n".join("\n".join(t["paras"]) for t in keep).strip() + "\n"
    p = text_path(slug, src["doc_id"])
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(txt, encoding="utf-8")
    row.update(speaker_turns_only="true", transcript_quality=src.get("transcript_quality", "published"),
               token_count=str(count_tokens(txt)))
    upsert_row(slug, row)
    return row


def check(slug: str, src: dict, n: int = 3, width: int = 220) -> str:
    keep, data = kept_turns(slug, src)
    labels = Counter(t["speaker"] for t in data["turns"])
    targets = {_key(t) for t in src["target"]}
    lines = [f"### {src['doc_id']}",
             f"labels (turns): {dict(labels)}",
             f"kept turns: {len(keep)} / {len(data['turns'])}; unmatched labels dropped: "
             f"{sorted(l for l in labels if _key(l) not in targets)}"]
    for k in ("dropped_cold_open_segments", "chapter_headings_skipped", "embedded_labels_split", "teaser_paras_dropped"):
        if k in data:
            lines.append(f"{k}: {data[k]}")

    def show(t):
        s = " ".join(t["paras"])
        return f"- [{t['speaker']}] {s[:width]}{'…' if len(s) > width else ''}"
    lines.append("first kept turns:")
    lines += [show(t) for t in keep[:n]]
    lines.append("last kept turns:")
    lines += [show(t) for t in keep[-n:]]
    return "\n".join(lines)


def main():
    args = sys.argv[1:]
    do_check = args and args[0] == "--check"
    if do_check:
        args = args[1:]
    slug, ids = args[0], set(args[1:])
    from extract import load_sources
    for src in load_sources(slug):
        if "target" not in src or (ids and src["doc_id"] not in ids):
            continue
        if not (TURNS / slug / f"{src['doc_id']}.json").exists():
            continue
        if do_check:
            print(check(slug, src) + "\n")
        else:
            print(diarize_doc(slug, src))


if __name__ == "__main__":
    main()
