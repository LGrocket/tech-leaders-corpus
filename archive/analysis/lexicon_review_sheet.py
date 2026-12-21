"""Build analysis/lexicons/lexicon_review_DRAFT.xlsx: one row per seed or candidate, for Lucas to prune.

Columns: field, word, source (seed | glove | corpus_w2v | both), similarity, corpus lemma frequency,
rate per 10k tokens per speaker, number of speakers using it, two short KWIC examples (+/-8 words),
and an empty KEEP column (Lucas fills: y / n / sense-only).
Counts are by spaCy lemma, so inflected seeds (kids, masses, dying, born) are counted under their lemma.
"""
import json
import random
from collections import Counter, defaultdict
from pathlib import Path

import spacy
import yaml
from openpyxl import Workbook
from openpyxl.comments import Comment
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / "analysis" / "cache"
LEX = ROOT / "analysis" / "lexicons" / "semantic_fields_DRAFT.yaml"
OUT = ROOT / "analysis" / "lexicons" / "lexicon_review_DRAFT.xlsx"
SPEAKERS = ["altman", "amodei", "thiel", "andreessen", "cook", "nadella", "rabois", "sacks", "hughes", "moskovitz"]
GROUP = {"altman": "gay", "thiel": "gay", "cook": "gay", "rabois": "gay", "hughes": "gay"}
CAND_PER_SOURCE = 25
FONT = "Arial"


def main():
    random.seed(1)
    nlp = spacy.load("en_core_web_sm", disable=["ner", "parser"])
    docs = [json.loads(l) for l in open(CACHE / "tokens.jsonl", encoding="utf-8")]
    sp_tokens = Counter()
    sp_lemma = defaultdict(Counter)
    occ = defaultdict(list)           # lemma -> [(doc_index, token_index)]
    for di, d in enumerate(docs):
        sp_tokens[d["speaker"]] += len(d["tokens"])
        for ti, t in enumerate(d["tokens"]):
            sp_lemma[d["speaker"]][t[1]] += 1
            occ[t[1]].append((di, ti))
    total = Counter()
    for c in sp_lemma.values():
        total.update(c)

    def lemma_of(w):
        return nlp(w)[0].lemma_.lower()

    def kwic(lem, n=2):
        hits = occ.get(lem, [])
        out = []
        for di, ti in random.sample(hits, min(n, len(hits))):
            toks = docs[di]["tokens"]
            left = " ".join(t[0] for t in toks[max(0, ti - 8):ti])
            right = " ".join(t[0] for t in toks[ti + 1:ti + 9])
            out.append(f"[{docs[di]['speaker']}] …{left} >>{toks[ti][0]}<< {right}…")
        return out + [""] * (n - len(out))

    lex = yaml.safe_load(LEX.read_text(encoding="utf-8"))
    rows = []
    for field, v in lex["fields"].items():
        seen = {}
        for w in v["seeds"]:
            lem = lemma_of(w)
            if lem in seen:
                seen[lem]["word"] += f" / {w}"
                continue
            seen[lem] = {"field": field, "word": w, "lemma": lem, "source": "seed", "sim": None}
        for src in ("glove", "corpus_w2v"):
            for c in v["candidates"][src][:CAND_PER_SOURCE]:
                if c["word"] in seen:
                    if seen[c["word"]]["source"] != "seed":
                        seen[c["word"]]["source"] = "both"
                    continue
                seen[c["word"]] = {"field": field, "word": c["word"], "lemma": c["word"], "source": src, "sim": c["sim"]}
        rows += list(seen.values())

    wb = Workbook()
    ws = wb.active
    ws.title = "Lexicon review"
    head = (["field", "word", "lemma counted", "source", "similarity", "corpus freq", "speakers using (of 10)"]
            + [f"{s} /10k" for s in SPEAKERS] + ["example 1", "example 2", "KEEP (y / n / sense)", "Lucas notes"])
    ws.append(head)
    for r in rows:
        lem = r["lemma"]
        rates = [round(sp_lemma[s][lem] / sp_tokens[s] * 1e4, 2) for s in SPEAKERS]
        ws.append([r["field"], r["word"], lem, r["source"], r["sim"], total[lem], sum(1 for x in rates if x > 0)]
                  + rates + kwic(lem) + ["", ""])
    bold = Font(name=FONT, bold=True)
    for row in ws.iter_rows():
        for c in row:
            c.font = Font(name=FONT, bold=c.row == 1)
            c.alignment = Alignment(vertical="top", wrap_text=c.column in (head.index("example 1") + 1, head.index("example 2") + 1))
    seed_fill = PatternFill("solid", fgColor="EEF3FA")
    keep_fill = PatternFill("solid", fgColor="FFFF00")
    k = head.index("KEEP (y / n / sense)") + 1
    for i in range(2, ws.max_row + 1):
        if ws.cell(i, 4).value == "seed":
            for j in range(1, 8):
                ws.cell(i, j).fill = seed_fill
        ws.cell(i, k).fill = keep_fill
    for j, h in enumerate(head, 1):
        ws.column_dimensions[get_column_letter(j)].width = 48 if h.startswith("example") else (11 if "/10k" in h else 16)
    for s in SPEAKERS:
        c = ws.cell(1, head.index(f"{s} /10k") + 1)
        c.comment = Comment(f"{GROUP.get(s, 'comparison')} group; {sp_tokens[s]:,} tokens", "coordinator")
    ws.freeze_panes = "C2"
    ws.auto_filter.ref = ws.dimensions
    ws.cell(1, k).comment = Comment("Fill in: y = keep, n = drop, sense = keep only in the figurative sense "
                                    "(needs KWIC hand-check before counting).", "coordinator")
    ws.cell(1, 1).font = bold

    lg = wb.create_sheet("Read me")
    for line in [
        "DRAFT lexicon for Lucas to prune. Nothing here is approved.",
        "One row per seed (shaded) or embedding candidate. Fill the yellow KEEP column: y / n / sense.",
        "Source: glove = pretrained general-English neighbours; corpus_w2v = word2vec on this corpus (noisy at ~0.7M tokens); "
        "both = surfaced by both.",
        "Rates are per 10k tokens of each speaker's own words (all dates, not era-windowed).",
        "Counts are by lemma: kids -> kid, masses -> mass, dying -> die, born -> bear (the last also catches 'bear' the verb).",
        "Examples are 2 random +/-8-word contexts from the corpus (private; do not share outside the project).",
    ]:
        lg.append([line])
        lg.cell(lg.max_row, 1).font = Font(name=FONT)
    lg.column_dimensions["A"].width = 140
    OUT.parent.mkdir(parents=True, exist_ok=True)
    wb.save(OUT)
    print(f"{len(rows)} rows -> {OUT}")


if __name__ == "__main__":
    main()
