"""EXPLORATORY bottom-up contrasts: gay vs comparison, matched pair by matched pair.

Question (Lucas, 2026-12-09): which words, phrases, sentiments, metaphors or images differ between the two
groups, i.e. is there a discourse that sets the gay tech leaders apart from the others?

Design (unit = speaker; 5 matched pairs):
  * Primary: in-window documents only (analysis/era_windows.yaml). Robustness: all dates.
  * For each pair and each term: weighted log-odds ratio with an informative Dirichlet prior
    (Monroe, Colaresi & Quinn 2008). Prior = whole-corpus term frequencies scaled to PRIOR_MASS tokens.
    delta > 0 means the gay member of the pair uses the term more.
  * Across pairs: n_pos = number of pairs (of 5) where the gay speaker uses it more; Stouffer z = sum(z)/sqrt(5);
    exact sign-flip test on mean delta (all 2^5 = 32 within-pair label swaps).
    NOTE: with 5 pairs the smallest possible two-sided p is 2/32 = 0.0625, so no single term can be
    "significant" at .05. 5/5 consistency plus a large Stouffer z is the strongest evidence this design allows.
  * Concentration guard: share of the pair-leading speakers' hits that comes from their single biggest document.
Features: lemma unigrams; surface bigrams/trigrams; Empath categories (194 general-purpose lexical categories);
VADER sentiment per paragraph; the PROVISIONAL Theweleit seed fields (not yet pruned by Lucas).
"""
import csv
import itertools
import json
import math
import random
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
import yaml

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / "analysis" / "cache"
OUTD = ROOT / "analysis" / "outputs"
KWICD = OUTD / "kwic" / "contrast"
PAIRS = {"P1": ("altman", "amodei"), "P2": ("thiel", "andreessen"), "P3": ("cook", "nadella"),
         "P4": ("rabois", "sacks"), "P5": ("hughes", "moskovitz")}
PRIOR_MASS = 100_000
SIGNS = list(itertools.product([1, -1], repeat=5))


def load(in_window_only):
    man = {r["doc_id"]: r for r in csv.DictReader(open(ROOT / "data" / "manifest.csv", encoding="utf-8"))}
    win = yaml.safe_load(open(ROOT / "analysis" / "era_windows.yaml"))
    docs = []
    for l in open(CACHE / "tokens.jsonl", encoding="utf-8"):
        d = json.loads(l)
        m = man[d["doc_id"]]
        d.update(date=m["date"], pair=m["pair_id"], group=m["group"], venue=m["venue"], quality=m["transcript_quality"])
        if in_window_only and d["date"] < str(win[d["pair"]]["start"]):
            continue
        docs.append(d)
    return docs


def feats_unigram(d):
    return [t[1] for t in d["tokens"] if t[3]]


def feats_ngram(d):
    w = [t[0] for t in d["tokens"] if t[3]]
    return [" ".join(w[i:i + 2]) for i in range(len(w) - 1)] + [" ".join(w[i:i + 3]) for i in range(len(w) - 2)]


def count(docs, featfn):
    sp, spdoc = defaultdict(Counter), defaultdict(lambda: defaultdict(Counter))
    for d in docs:
        c = Counter(featfn(d))
        sp[d["speaker"]].update(c)
        for k, v in c.items():
            spdoc[d["speaker"]][k][d["doc_id"]] = v
    return sp, spdoc


def logodds(yg, ng, yc, nc, a, a0):
    d = math.log((yg + a) / (ng + a0 - yg - a)) - math.log((yc + a) / (nc + a0 - yc - a))
    return d, d / math.sqrt(1 / (yg + a) + 1 / (yc + a))


def signflip_p(deltas):
    obs = abs(np.mean(deltas))
    return sum(abs(np.mean([s * x for s, x in zip(sg, deltas)])) >= obs - 1e-12 for sg in SIGNS) / len(SIGNS)


def contrast(sp, spdoc, totals, min_freq, background):
    bg_n = sum(background.values())
    rows = []
    allc = Counter()
    for c in sp.values():
        allc.update(c)
    for term, f in allc.items():
        if f < min_freq:
            continue
        a = PRIOR_MASS * background.get(term, f) / bg_n
        a = max(a, 0.01)
        ds, zs = [], []
        for p, (g, c) in PAIRS.items():
            d, z = logodds(sp[g][term], totals[g], sp[c][term], totals[c], a, PRIOR_MASS)
            ds.append(d), zs.append(z)
        npos = sum(x > 0 for x in ds)
        lead = [PAIRS[p][0] if x > 0 else PAIRS[p][1] for p, x in zip(PAIRS, ds)]
        hits = [sp[s][term] for s in lead]
        top_doc = [max(spdoc[s][term].values()) if spdoc[s][term] else 0 for s in lead]
        row = {"term": term, "freq": f, "n_pos_gay_more": npos, "stouffer_z": sum(zs) / math.sqrt(5),
               "mean_delta": float(np.mean(ds)), "signflip_p": signflip_p(ds),
               "max_single_doc_share_lead": round(max(t / h for t, h in zip(top_doc, hits) if h) if any(hits) else 0, 2)}
        for (p, (g, c)), d in zip(PAIRS.items(), ds):
            row[f"{p}_delta"] = round(d, 3)
        for s in [x for pr in PAIRS.values() for x in pr]:
            row[f"{s}_per10k"] = round(sp[s][term] / totals[s] * 1e4, 2)
        rows.append(row)
    rows.sort(key=lambda r: -r["stouffer_z"])
    return rows


def write_csv(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        for r in rows:
            w.writerow({k: (round(v, 4) if isinstance(v, float) else v) for k, v in r.items()})


def consistent(rows, side, k=5, min_spk=None, maxshare=0.6, n=40):
    out = []
    for r in rows:
        npos = r["n_pos_gay_more"]
        if (side == "gay" and npos >= k) or (side == "comparison" and npos <= 5 - k):
            if r["max_single_doc_share_lead"] <= maxshare:
                out.append(r)
    out.sort(key=lambda r: -abs(r["stouffer_z"]))
    return out[:n]


# ---------- category-level measures (Empath, fields, sentiment) ----------
def category_table(docs, cat_counts_fn, names):
    totals, sp = Counter(), defaultdict(Counter)
    for d in docs:
        totals[d["speaker"]] += len(d["tokens"])
        sp[d["speaker"]].update(cat_counts_fn(d))
    rows = []
    for cat in names:
        rates = {s: sp[s][cat] / totals[s] * 1e4 for s in totals}
        ds = []
        for g, c in PAIRS.values():
            ds.append(math.log((rates[g] + 0.5) / (rates[c] + 0.5)))   # log rate ratio, +0.5/10k smoothing
        row = {"category": cat, "n_pos_gay_more": sum(x > 0 for x in ds), "mean_log_ratio": float(np.mean(ds)),
               "signflip_p": signflip_p(ds),
               "gay_mean_per10k": float(np.mean([rates[g] for g, _ in PAIRS.values()])),
               "comp_mean_per10k": float(np.mean([rates[c] for _, c in PAIRS.values()]))}
        for (p, _), x in zip(PAIRS.items(), ds):
            row[f"{p}_log_ratio"] = round(x, 3)
        for s in [x for pr in PAIRS.values() for x in pr]:
            row[f"{s}_per10k"] = round(rates[s], 2)
        rows.append(row)
    rows.sort(key=lambda r: -r["mean_log_ratio"])
    return rows


def empath_rows(docs):
    from empath import Empath
    lex = Empath()
    cache = {}

    def fn(d):
        if d["doc_id"] not in cache:
            words = [t[0] for t in d["tokens"] if t[3]]
            cache[d["doc_id"]] = Counter({k: v for k, v in lex.analyze(" ".join(words), normalize=False).items() if v})
        return cache[d["doc_id"]]
    return category_table(docs, fn, sorted(lex.cats))


PROVISIONAL_SENSE_ONLY = {"build", "builder", "hard", "create", "creation", "public", "raise", "alignment",
                          "control", "secure", "flow", "stream", "future", "generation", "wave"}


def field_rows(docs):
    lex = yaml.safe_load(open(ROOT / "analysis" / "lexicons" / "semantic_fields_DRAFT.yaml", encoding="utf-8"))
    import spacy
    nlp = spacy.blank("en")
    from spacy.lang.en import English  # noqa: F401
    lem = spacy.load("en_core_web_sm", disable=["ner", "parser"])
    fields = {}
    for f, v in lex["fields"].items():
        seeds = {lem(w)[0].lemma_.lower() for w in v["seeds"]} - PROVISIONAL_SENSE_ONLY
        fields[f] = seeds

    def fn(d):
        c = Counter()
        for t in d["tokens"]:
            for f, s in fields.items():
                if t[1] in s:
                    c[f] += 1
        return c
    return category_table(docs, fn, list(fields)), fields


def sentiment_rows(docs):
    from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
    sia = SentimentIntensityAnalyzer()
    paras = defaultdict(list)
    for d in docs:
        txt = (ROOT / "data" / "text" / d["speaker"] / f"{d['doc_id']}.txt").read_text(encoding="utf-8")
        for p in txt.split("\n\n"):
            if len(p.split()) >= 15:
                paras[d["speaker"]].append(sia.polarity_scores(p))
    rows = []
    for p, (g, c) in PAIRS.items():
        for s, grp in ((g, "gay"), (c, "comparison")):
            sc = paras[s]
            rows.append({"pair": p, "speaker": s, "group": grp, "paragraphs": len(sc),
                         "mean_compound": round(float(np.mean([x["compound"] for x in sc])), 3),
                         "share_negative_paras": round(float(np.mean([x["compound"] <= -0.05 for x in sc])), 3),
                         "mean_pos": round(float(np.mean([x["pos"] for x in sc])), 3),
                         "mean_neg": round(float(np.mean([x["neg"] for x in sc])), 3)})
    return rows


def kwic(docs, terms, unigram, per_term=24, width=40):
    random.seed(7)
    KWICD.mkdir(parents=True, exist_ok=True)
    for term in terms:
        hits = []
        n = len(term.split())
        for d in docs:
            toks = d["tokens"]
            words = [t[0] for t in toks]
            for i in range(len(toks) - n + 1):
                ok = (toks[i][1] == term) if unigram else (" ".join(words[i:i + n]) == term)
                if ok:
                    hits.append((d["speaker"], d["group"], d["doc_id"], d["date"],
                                 " ".join(words[max(0, i - width):i]), " ".join(words[i:i + n]),
                                 " ".join(words[i + n:i + n + width])))
        by_sp = defaultdict(list)
        for h in hits:
            by_sp[h[0]].append(h)
        pick = []
        for s in by_sp:
            pick += random.sample(by_sp[s], min(len(by_sp[s]), max(2, per_term // max(1, len(by_sp)))))
        with open(KWICD / f"{term.replace(' ', '_')}.tsv", "w", encoding="utf-8") as f:
            f.write("speaker\tgroup\tdoc_id\tdate\tleft\tkey\tright\n")
            for h in sorted(pick):
                f.write("\t".join(h) + "\n")


def main():
    out = {}
    for label, inwin in (("window", True), ("alldates", False)):
        docs = load(inwin)
        totals = Counter()
        for d in docs:
            totals[d["speaker"]] += len(d["tokens"])
        bg_docs = load(False)
        bg_u = Counter(x for d in bg_docs for x in feats_unigram(d))
        bg_n = Counter(x for d in bg_docs for x in feats_ngram(d))
        sp, spd = count(docs, feats_unigram)
        uni = contrast(sp, spd, totals, 15, bg_u)
        sp, spd = count(docs, feats_ngram)
        ngr = contrast(sp, spd, totals, 12, bg_n)
        write_csv(OUTD / f"contrast_unigram_{label}.csv", uni)
        write_csv(OUTD / f"contrast_ngram_{label}.csv", ngr)
        emp = empath_rows(docs)
        write_csv(OUTD / f"contrast_empath_{label}.csv", emp)
        fld, fields = field_rows(docs)
        write_csv(OUTD / f"contrast_fields_PROVISIONAL_{label}.csv", fld)
        sen = sentiment_rows(docs)
        write_csv(OUTD / f"sentiment_{label}.csv", sen)
        out[label] = dict(docs=docs, totals=totals, uni=uni, ngr=ngr, emp=emp, fld=fld, sen=sen)
        print(label, dict(totals))
    w = out["window"]
    top_terms = [r["term"] for side in ("gay", "comparison") for r in consistent(w["uni"], side, n=15)]
    kwic(w["docs"], top_terms, unigram=True)
    top_ng = [r["term"] for side in ("gay", "comparison") for r in consistent(w["ngr"], side, n=10)]
    kwic(w["docs"], top_ng, unigram=False)
    json.dump({k: {"uni": v["uni"], "ngr": v["ngr"], "emp": v["emp"], "fld": v["fld"], "sen": v["sen"],
                   "totals": v["totals"]} for k, v in out.items()},
              open(CACHE / "contrast_results.json", "w"))


if __name__ == "__main__":
    main()
