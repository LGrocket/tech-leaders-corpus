"""Stage 4.1 preprocessing: spaCy tokenize + lemmatize every manifest document (stopwords kept).

Writes analysis/cache/tokens.jsonl (gitignored: derived from copyrighted text), one line per doc:
  {"doc_id", "speaker", "tokens": [[lower, lemma, pos, is_alpha], ...]}
Punctuation and whitespace tokens are dropped, matching common.count_tokens.
"""
import csv
import json
import sys
from pathlib import Path

import spacy

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from common import MANIFEST, text_path  # noqa: E402

OUT = ROOT / "analysis" / "cache" / "tokens.jsonl"


def main():
    nlp = spacy.load("en_core_web_sm", disable=["ner", "parser"])
    nlp.max_length = 2_000_000
    rows = list(csv.DictReader(open(MANIFEST, encoding="utf-8")))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    n = 0
    with open(OUT, "w", encoding="utf-8") as f:
        for r in rows:
            text = text_path(r["speaker"], r["doc_id"]).read_text(encoding="utf-8")
            toks = []
            for para in text.split("\n\n"):
                for t in nlp(para):
                    if t.is_space or t.is_punct:
                        continue
                    toks.append([t.lower_, t.lemma_.lower(), t.pos_, t.is_alpha])
            n += len(toks)
            f.write(json.dumps({"doc_id": r["doc_id"], "speaker": r["speaker"], "tokens": toks}) + "\n")
    print(f"{len(rows)} docs, {n} tokens -> {OUT}")


if __name__ == "__main__":
    main()
