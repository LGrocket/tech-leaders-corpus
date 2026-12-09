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
    return keep, data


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
    for k in ("dropped_cold_open_segments", "chapter_headings_skipped"):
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
