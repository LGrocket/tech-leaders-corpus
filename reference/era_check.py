"""Era check (EXPLORATORY): does the ECW CEO corpus's age skew the leaders-vs-CEO comparison?
Recomputes every measure of reference/leaders_vs_reference.py for ECW subsets (all / event date >= 2014 / >= 2018),
for the leaders (all / in-window only) and for the same-show investors and tech CEOs, from the cached per-document
counts (reference/cache/lvr_counts.pkl). Rates per 10k with 95% bootstrap CIs over documents; 'below/above' = number
of the 10 leaders whose own rate lies below / above that corpus's CI.
Output: reference/outputs/era_check.tsv"""
import csv
import pickle
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).parent))
from leaders_vs_reference import SETS, measure  # noqa: E402

D = pickle.load(open(ROOT / "reference" / "cache" / "lvr_counts.pkl", "rb"))
ecw_date = {r["doc_id"]: r["date"] for r in csv.DictReader(open(ROOT / "reference" / "ceos_manifest.csv")) if r["status"] == "ok"}
man = {r["doc_id"]: r for r in csv.DictReader(open(ROOT / "data" / "manifest.csv"))}
win = {k: str(v["start"]) for k, v in yaml.safe_load(open(ROOT / "analysis" / "era_windows.yaml")).items()}

groups = defaultdict(list)
for d in D:
    c = d["corpus"]
    if c == "tech_leaders":
        groups["leaders_all"].append(d)
        r = man[d["doc_id"]]
        if r["date"] >= win[r["pair_id"]]:
            groups["leaders_inwindow"].append(d)
    elif c in ("ceo_tech_ecw", "ceo_nontech_ecw"):
        dt = ecw_date.get(d["doc_id"], "")
        for lab, cut in (("all", ""), ("2014+", "2014"), ("2018+", "2018")):
            if dt >= cut and (cut == "" or dt):
                groups[f"{c}_{lab}"].append(d)
    elif c in ("guests_investor", "guests_techceo"):
        groups[c].append(d)

def fn_for(name):
    if name == "tense: past share x100":
        return (lambda d: d["past"]), (lambda d: d["past"] + d["pres"]), 100
    if name == "tense: future per10k":
        return (lambda d: d["fut"]), (lambda d: d["n"]), 1e4
    return (lambda d: measure(d, name)), (lambda d: d["n"]), 1e4

def stat(docs, f, t, sc):
    h = np.array([f(d) for d in docs], float); n = np.array([t(d) for d in docs], float)
    idx = np.random.default_rng(3).integers(0, len(h), (1000, len(h)))
    b = h[idx].sum(1) / np.maximum(1, n[idx].sum(1)) * sc
    return h.sum() / n.sum() * sc, np.percentile(b, 2.5), np.percentile(b, 97.5)

order = ["leaders_all", "leaders_inwindow", "guests_investor", "guests_techceo", "ceo_tech_ecw_all", "ceo_tech_ecw_2014+",
         "ceo_tech_ecw_2018+", "ceo_nontech_ecw_all", "ceo_nontech_ecw_2014+", "ceo_nontech_ecw_2018+"]
names = list(SETS) + ["tense: past share x100", "tense: future per10k"]
lines = ["measure\t" + "\t".join(order) + "\tbelow/above: investor | ECW-tech all,2018+ | ECW-nontech all,2018+"]
for name in names:
    f, t, sc = fn_for(name)
    st = {g: stat(groups[g], f, t, sc) for g in order}
    sp = defaultdict(list)
    for d in groups["leaders_all"]:
        sp[d["speaker"]].append(d)
    rates = [sum(f(d) for d in ds) / max(1, sum(t(d) for d in ds)) * sc for ds in sp.values()]
    ba = lambda g: f"{sum(r < st[g][1] for r in rates)}/{sum(r > st[g][2] for r in rates)}"  # noqa: E731
    lines.append(name + "\t" + "\t".join(f"{st[g][0]:.1f}" for g in order) + "\t" +
                 f"{ba('guests_investor')} | {ba('ceo_tech_ecw_all')},{ba('ceo_tech_ecw_2018+')} | "
                 f"{ba('ceo_nontech_ecw_all')},{ba('ceo_nontech_ecw_2018+')}")
n_line = "n_docs\t" + "\t".join(str(len(groups[g])) for g in order)
(ROOT / "reference" / "outputs" / "era_check.tsv").write_text("\n".join([lines[0], n_line] + lines[1:]) + "\n")
print("\n".join([lines[0], n_line] + lines[1:]))
