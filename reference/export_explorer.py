"""Export aggregate data for the interactive tech vs non-tech explorer (no corpus text).

Writes reference/outputs/format_matched/explorer/{findings,speakers,byshow}.json
(one JSON array, one record per line). Stats for the 24 registered measures are read
from contrasts.csv / significance.csv; 'emphatic' (certainty words minus totalisers) is
computed here with the same speaker-level bootstrap and within-show permutation.
"""
import csv, json, sys
from collections import defaultdict, Counter
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).parent))
import format_matched as FM
import format_matched_stats as FS
import leaders_vs_reference as L

OUT = FM.OUT / "explorer"
EMPH = L.SETS["certainty"] - FM.TOTAL
W = {"Ferriss": 38, "Decoder": 24, "CWT": 12, "Lex": 5}
SHOWS = list(W)
ROSTER_NAME = {"altman": "Sam Altman", "amodei": "Dario Amodei", "andreessen": "Marc Andreessen",
               "moskovitz": "Dustin Moskovitz", "nadella": "Satya Nadella", "thiel": "Peter Thiel"}
M = [  # measure, finding, part, label, unit, examples
    ("hedges", 1, "main", "Hedges", "per 10k words", "maybe, perhaps, probably, sort of, kind of, I guess"),
    ("totalisers", 1, "1b", "Absolutes", "per 10k words", "always, never, everything, nothing"),
    ("emphatic", 1, "context", "Emphatic adverbs", "per 10k words", "obviously, definitely, clearly, fundamentally, literally"),
    ("certainty", 1, "context", "Certainty (absolutes + emphatics)", "per 10k words", "both lists combined"),
    ("machine_work", 2, "main", "Machine as subject of a work verb", "per 10k words", "AI writes, the model builds, the system solves"),
    ("human", 3, "main", "Human / humanity", "per 10k words", "human, humanity, humankind, mankind"),
    ("female", 4, "main", "Female referents", "per 10k words", "woman, wife, mother, daughter, sister, she, her"),
    ("limbs_torso", 5, "main", "Limbs and torso", "per 10k words", "arm, leg, foot, back, chest, neck"),
    ("inner_body", 5, "context", "Inner body", "per 10k words", "blood, bone, muscle, breath, sweat"),
    ("emotion", 6, "main", "Emotion words", "per 10k words", "love, fear, afraid, happy, angry, proud, hurt"),
    ("past_share", 7, "main", "Past share of tensed verbs", "% of tensed verbs", "was, had, did, went, grew"),
    ("future", 7, "context", "Future-tense forms", "per 10k words", "will, going to"),
]


def rates(mat, m):
    if m == "emphatic":
        return mat["emphatic"] / mat["n"] * 1e4
    return FM.rates(mat, m)


def tier(p, holm, q):
    if p is None:
        return "null"
    if holm is not None and holm < .05:
        return "both"
    if q is not None and q < .05:
        return "fdr"
    if holm is None and p < .05:
        return "uncorrected"
    return "ns"


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    table = FM.docs_table()
    docs_all = [d for d in L.load_corpora() if (d[0], d[2]) in table]
    want = set(table)
    counts = {(r["corpus"], r["doc_id"]): r for r in L.count_docs() if (r["corpus"], r["doc_id"]) in want}
    pcache = FM.parse_counts(docs_all)
    cells = defaultdict(list)
    for key, meta in table.items():
        if key not in counts:
            continue
        c = FM.doc_counts(counts[key], pcache.get(key, Counter()))
        c["emphatic"] = sum(counts[key]["lem"].get(w, 0) for w in EMPH)
        c["docs"] = 1
        cells[(meta["show"], meta["cls"])].append((meta["speaker"], c))
    mats = {k: FM.speaker_matrix(v) for k, v in cells.items()}
    roster = {meta["speaker"] for meta in table.values() if meta["roster"]}
    industry = {}
    with open(FM.OUT / "speakers.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            industry[r["speaker"]] = r["industry"]

    # speakers (one row per speaker x show; the unit of analysis)
    sp = []
    for (show, cls), (names, mat) in sorted(mats.items()):
        rr = {m: rates(mat, m) for m, *_ in M}
        for i, s in enumerate(names):
            row = dict(key=f"{s}|{show}", speaker=s, name=ROSTER_NAME.get(s, s), group=cls, show=show,
                       industry=industry.get(s, "").replace(" [roster]", ""), roster=s in roster,
                       docs=int(mat["docs"][i]), tokens=int(mat["n"][i]))
            for m, *_ in M:
                v = rr[m][i]
                row[m] = None if np.isnan(v) else round(float(v), 3)
            sp.append(row)

    con = {r["measure"]: r for r in csv.DictReader(open(FM.OUT / "contrasts.csv", encoding="utf-8"))}
    sig = {r["measure"]: r for r in csv.DictReader(open(FM.OUT / "significance.csv", encoding="utf-8"))}
    rng = np.random.default_rng(5)
    fnd, bys = [], []
    for m, num, part, label, unit, ex in M:
        per = {}
        for s in SHOWS + ["ECW"]:
            rt, rn = rates(mats[(s, "tech")][1], m), rates(mats[(s, "nontech")][1], m)
            per[s] = (rt[~np.isnan(rt)], rn[~np.isnan(rn)])
        S = sum(W.values())
        tech = sum(W[s] * per[s][0].mean() for s in SHOWS) / S
        non = sum(W[s] * per[s][1].mean() for s in SHOWS) / S
        if m in con:
            c, g = con[m], sig[m]
            diff, lo, hi = float(c["pooled_diff"]), float(c["pooled_lo"]), float(c["pooled_hi"])
            d, p, holm, q = float(g["cohens_d"]), float(g["p_perm"]), float(g["p_holm"]), float(g["q_bh"])
            show_ci = {s: (float(c[f"{s}_diff"]), float(c[f"{s}_lo"]), float(c[f"{s}_hi"])) for s in SHOWS + ["ECW"]}
        else:  # emphatic: same procedures as format_matched(.stats)
            B, NP = 2000, 10000
            bp, perm, show_ci = np.zeros(B), np.zeros(NP), {}
            for s in SHOWS + ["ECW"]:
                rt, rn = per[s]
                bd = rt[rng.integers(0, len(rt), (B, len(rt)))].mean(1) - rn[rng.integers(0, len(rn), (B, len(rn)))].mean(1)
                lo_s, hi_s = np.percentile(bd, [2.5, 97.5])
                show_ci[s] = (rt.mean() - rn.mean(), lo_s, hi_s)
                if s in W:
                    bp += W[s] * bd
                    a = np.concatenate([rt, rn]); sh = a[np.argsort(rng.random((NP, len(a))), 1)]
                    perm += W[s] * (sh[:, :len(rt)].mean(1) - sh[:, len(rt):].mean(1))
            diff = sum(W[s] * show_ci[s][0] for s in SHOWS) / S
            lo, hi = np.percentile(bp / S, [2.5, 97.5])
            p = float(((np.abs(perm / S) >= abs(diff)).sum() + 1) / (NP + 1))
            sds = {s: np.sqrt(((len(a) - 1) * a.var(ddof=1) + (len(b) - 1) * b.var(ddof=1)) / (len(a) + len(b) - 2)) for s, (a, b) in per.items()}
            d = sum(W[s] * show_ci[s][0] / sds[s] for s in SHOWS) / S
            holm = q = None
        fnd.append(dict(measure=m, finding=num, part=part, label=label, unit=unit, examples=ex,
                        tech=round(tech, 2), nontech=round(non, 2), ratio=round(tech / non, 3),
                        ratio_lo=round((non + lo) / non, 3), ratio_hi=round((non + hi) / non, 3),
                        diff=round(diff, 2), diff_lo=round(float(lo), 2), diff_hi=round(float(hi), 2),
                        d=round(float(d), 2), p=round(p, 4), p_holm=holm, q_bh=q,
                        tier="null" if m == "certainty" else tier(p, holm, q),
                        n_tech=sum(len(per[s][0]) for s in SHOWS), n_nontech=sum(len(per[s][1]) for s in SHOWS)))
        for s in SHOWS + ["Pooled", "ECW"]:
            if s == "Pooled":
                t_, n_, (df, l_, h_) = tech, non, (diff, lo, hi)
            else:
                t_, n_ = per[s][0].mean(), per[s][1].mean(); df, l_, h_ = show_ci[s]
            bys.append(dict(key=f"{m}|{s}", measure=m, show=s, tech=round(float(t_), 2), nontech=round(float(n_), 2),
                            ratio=round(float(t_ / n_), 3) if n_ else None, diff=round(float(df), 2),
                            diff_lo=round(float(l_), 2), diff_hi=round(float(h_), 2),
                            n_tech=len(per[s][0]) if s in per else None, n_nontech=len(per[s][1]) if s in per else None))
    for name, rows in (("findings", fnd), ("speakers", sp), ("byshow", bys)):
        with open(OUT / f"{name}.json", "w", encoding="utf-8") as f:
            f.write("[\n" + ",\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n]\n")
        print(name, len(rows))
    for r in fnd:
        print(r["measure"], r["tech"], r["nontech"], r["ratio"], r["ratio_lo"], r["ratio_hi"], r["d"], r["p"], r["tier"])


if __name__ == "__main__":
    main()
