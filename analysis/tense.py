"""EXPLORATORY: temporal orientation per document (spaCy tags).
past = VBD share of finite verbs (VBD+VBP+VBZ+MD); future = will/'ll/shall (MD) + 'going to' + VB, per 10k tokens.
Writes analysis/outputs/tense_by_doc.csv."""
import csv
from pathlib import Path
import spacy
ROOT = Path(__file__).resolve().parents[1]
nlp = spacy.load("en_core_web_sm", disable=["ner", "parser"])
rows = []
for r in csv.DictReader(open(ROOT / "data" / "manifest.csv", encoding="utf-8")):
    txt = (ROOT / "data" / "text" / r["speaker"] / f"{r['doc_id']}.txt").read_text(encoding="utf-8")
    n = past = pres = fut = 0
    for doc in nlp.pipe(txt.split("\n\n"), batch_size=64):
        toks = [t for t in doc if not (t.is_space or t.is_punct)]
        n += len(toks)
        for i, t in enumerate(toks):
            if t.tag_ == "VBD":
                past += 1
            elif t.tag_ in ("VBP", "VBZ"):
                pres += 1
            if t.tag_ == "MD" and t.lower_ in ("will", "'ll", "’ll", "shall", "wo"):
                fut += 1
            if t.lower_ in ("going", "gon") and i + 2 < len(toks) and toks[i + 1].lower_ in ("to", "na") and toks[i + 2].tag_ == "VB":
                fut += 1
    rows.append({"doc_id": r["doc_id"], "speaker": r["speaker"], "group": r["group"], "pair": r["pair_id"],
                 "date": r["date"], "venue": r["venue"], "tokens": n,
                 "past_share": round(past / max(1, past + pres), 4), "future_per10k": round(fut / n * 1e4, 2)})
out = ROOT / "analysis" / "outputs" / "tense_by_doc.csv"
with open(out, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
print(len(rows))
