"""Integrity checks on data/manifest.csv (run merge_manifest.py first).

For every row:
  * raw file exists and sha256(uncompressed raw) == raw_sha256
  * enumerated columns hold allowed values; date is YYYY-MM-DD
  * if speaker_turns_only == true: text file exists, is non-empty, token_count matches a recount
  * if speaker_turns_only == false: row is flagged as excluded from analysis (no text expected)

--verbatim N  : additionally sample N random passages (15 words, inside one paragraph) per document and
                confirm each occurs verbatim in the raw file's visible text. Comparison removes whitespace
                on both sides (tag boundaries create/remove spaces) but every other character must match
                in order. Results are logged to results/checks/verbatim_log.tsv.
"""
from __future__ import annotations

import argparse
import gzip
import html
import random
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import MANIFEST, ROOT, shard_path, count_tokens, raw_path, read_rows, sha256, text_path  # noqa: E402

ENUMS = {
    "group": {"gay", "comparison"},
    "stratum": {"core"},  # interviews only (CLAUDE.md §5)
    "genre": {"podcast", "interview"},
    "speaker_turns_only": {"true", "false"},
    "transcript_quality": {"published", "auto", "n/a"},
    "ghostwriting_risk": {"low", "medium", "high"},
}
WS = re.compile(r"\s+")


def raw_visible_text(raw: bytes) -> str:
    head = raw[:20].lstrip(b"\xef\xbb\xbf").strip()
    if head.startswith(b"WEBVTT"):
        lines = [l for l in raw.decode("utf-8-sig").splitlines()
                 if "-->" not in l and not re.fullmatch(r"\s*\d*\s*", l) and l.strip() != "WEBVTT"]
        return html.unescape(re.sub(r"<[^>]+>", "", " ".join(lines)))
    from bs4 import BeautifulSoup
    soup = BeautifulSoup(raw, "lxml")
    # Mirror extract.py's two documented non-content removals: hidden tooltips and footnote-reference
    # markers (their text is kept once, in the footnote list). Nothing else is normalised.
    for t in soup.find_all(attrs={"aria-hidden": "true"}):
        t.decompose()
    for sup in soup.find_all("sup"):
        if not sup.decomposed and (str(sup.get("id", "")).startswith("fnref")
                                   or sup.find("a", attrs={"data-footnote-ref": True})):
            sup.decompose()
    return soup.get_text(" ")


def squash(s: str) -> str:
    return WS.sub("", s.replace(" ", " "))


def verbatim_check(row, raw: bytes, text: str, n: int, rng: random.Random):
    vis = squash(raw_visible_text(raw))
    paras = [p.split() for p in text.split("\n") if len(p.split()) >= 15]
    out = []
    if not paras:
        paras = [text.split()]
    for _ in range(n):
        words = rng.choice(paras)
        k = min(15, len(words))
        i = rng.randrange(0, len(words) - k + 1)
        passage = " ".join(words[i:i + k])
        out.append((row["doc_id"], passage, squash(passage) in vis))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--verbatim", type=int, default=0)
    ap.add_argument("--seed", type=int, default=20261209)
    ap.add_argument("--speaker")
    ap.add_argument("--shard", help="check data/manifest/<slug>.csv instead of the merged manifest")
    a = ap.parse_args()
    rows = read_rows(shard_path(a.shard)) if a.shard else read_rows(MANIFEST)
    if a.speaker:
        rows = [r for r in rows if r["speaker"] == a.speaker]
    errors, warnings, vlog = [], [], []
    rng = random.Random(a.seed)
    for r in rows:
        d, s = r["doc_id"], r["speaker"]
        rp = raw_path(s, d)
        if not rp.exists():
            errors.append(f"{d}: raw missing"); continue
        raw = gzip.decompress(rp.read_bytes())
        if sha256(raw) != r["raw_sha256"]:
            errors.append(f"{d}: sha256 mismatch")
        for col, allowed in ENUMS.items():
            if r[col] not in allowed:
                errors.append(f"{d}: {col}={r[col]!r} not in {sorted(allowed)}")
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", r["date"] or ""):
            errors.append(f"{d}: bad/missing date {r['date']!r}")
        for col in ("title", "venue", "url", "extraction_method"):
            if not r[col]:
                warnings.append(f"{d}: empty {col}")
        tp = text_path(s, d)
        if r["speaker_turns_only"] == "true":
            if not tp.exists():
                errors.append(f"{d}: text missing"); continue
            text = tp.read_text(encoding="utf-8")
            if not text.strip():
                errors.append(f"{d}: text empty"); continue
            n = count_tokens(text)
            if str(n) != r["token_count"]:
                errors.append(f"{d}: token_count {r['token_count']} != recount {n}")
            if a.verbatim:
                vlog += verbatim_check(r, raw, text, a.verbatim, rng)
        else:
            warnings.append(f"{d}: speaker_turns_only=false -> excluded from analysis set")
    if a.verbatim:
        out = ROOT / "results" / "checks" / (f"verbatim_log_{a.shard}.tsv" if a.shard else "verbatim_log.tsv")
        out.parent.mkdir(parents=True, exist_ok=True)
        with out.open("w", encoding="utf-8") as f:
            f.write("doc_id\tok\tpassage\n")
            for d, p, ok in vlog:
                f.write(f"{d}\t{ok}\t{p}\n")
        bad = [x for x in vlog if not x[2]]
        print(f"verbatim: {len(vlog) - len(bad)}/{len(vlog)} passages found in raw ({out})")
        for d, p, _ in bad:
            errors.append(f"{d}: verbatim FAIL: {p}")
    for w in warnings:
        print("WARN ", w)
    for e in errors:
        print("ERROR", e)
    print(f"{len(rows)} rows checked: {len(errors)} errors, {len(warnings)} warnings")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
