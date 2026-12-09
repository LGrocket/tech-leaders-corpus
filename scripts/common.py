"""Shared helpers: paths, manifest I/O, token counting."""
from __future__ import annotations

import csv
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
RAW = DATA / "raw"
TEXT = DATA / "text"
MANIFEST_DIR = DATA / "manifest"
MANIFEST = DATA / "manifest.csv"

COLUMNS = [
    "doc_id", "speaker", "group", "pair_id", "stratum", "genre", "title", "venue",
    "date", "url", "retrieved_at", "raw_sha256", "extraction_method",
    "speaker_turns_only", "transcript_quality", "ghostwriting_risk", "token_count", "notes",
]

SPEAKERS = {
    # slug: (full name, group, pair_id)
    "altman": ("Sam Altman", "gay", "P1"),
    "amodei": ("Dario Amodei", "comparison", "P1"),
    "thiel": ("Peter Thiel", "gay", "P2"),
    "andreessen": ("Marc Andreessen", "comparison", "P2"),
    "cook": ("Tim Cook", "gay", "P3"),
    "nadella": ("Satya Nadella", "comparison", "P3"),
    "rabois": ("Keith Rabois", "gay", "P4"),
    "sacks": ("David Sacks", "comparison", "P4"),
    "hughes": ("Chris Hughes", "gay", "P5"),
    "moskovitz": ("Dustin Moskovitz", "comparison", "P5"),
    "musk": ("Elon Musk", "case_study", ""),
}


def sha256(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def raw_path(slug: str, doc_id: str) -> Path:
    return RAW / slug / f"{doc_id}.html.gz"


def text_path(slug: str, doc_id: str) -> Path:
    return TEXT / slug / f"{doc_id}.txt"


def shard_path(slug: str) -> Path:
    return MANIFEST_DIR / f"{slug}.csv"


def read_rows(path: Path) -> list[dict]:
    if not path.exists():
        return []
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def write_rows(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    rows = sorted(rows, key=lambda r: (r["speaker"], r["date"], r["doc_id"]))
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLUMNS, extrasaction="raise")
        w.writeheader()
        for r in rows:
            w.writerow({c: r.get(c, "") for c in COLUMNS})


def upsert_row(slug: str, row: dict) -> None:
    """Insert or update (by doc_id) a row in the speaker's manifest shard."""
    path = shard_path(slug)
    rows = read_rows(path)
    for r in rows:
        if r["doc_id"] == row["doc_id"]:
            r.update({k: v for k, v in row.items() if v is not None})
            break
    else:
        rows.append({c: row.get(c, "") for c in COLUMNS})
    write_rows(path, rows)


_tok = None


def count_tokens(text: str) -> int:
    """Token count = spaCy English tokenizer tokens, excluding whitespace and pure punctuation.

    This is the definition used for `token_count` everywhere (manifest, verify, reports).
    """
    global _tok
    if _tok is None:
        import spacy
        _tok = spacy.blank("en").tokenizer
        # long transcripts
    n = 0
    # tokenise paragraph by paragraph to keep memory small
    for para in text.split("\n"):
        if not para.strip():
            continue
        for t in _tok(para):
            if not (t.is_space or t.is_punct):
                n += 1
    return n
