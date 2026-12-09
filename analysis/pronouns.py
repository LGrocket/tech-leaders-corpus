"""EXPLORATORY: 'I more, they less' in detail.

Per speaker (in-window documents): rates of I/me/my, we/us/our, you, they/them/their, people.
What 'I' does: verbs whose subject is 'I', as a share of each speaker's I-clauses; compared pair by pair.
What 'they' does: the same for 'they'.
Who 'they' is: a heuristic antecedent, the nearest preceding plural noun (NNS/NNPS) in the same or the previous
sentence (about 60-70% plausible on spot checks; treat as rough), grouped into classes.
Outputs: analysis/outputs/pronouns/*.csv and results/PRONOUNS.md
"""
import csv
import itertools
import math
import random
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
import spacy
import yaml

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "analysis" / "outputs" / "pronouns"
PAIRS = {"P1": ("altman", "amodei"), "P2": ("thiel", "andreessen"), "P3": ("cook", "nadella"),
         "P4": ("rabois", "sacks"), "P5": ("hughes", "moskovitz")}
PRON = {"I": {"i", "me", "my", "mine", "myself"}, "we": {"we", "us", "our", "ours", "ourselves"},
        "you": {"you", "your", "yours", "yourself", "yourselves"}, "they": {"they", "them", "their", "theirs", "themselves"},
        "people": {"people"}}
REF_CLASS = {
    "people/humans": {"people", "person", "human", "humans", "kids", "children", "men", "women", "folks", "individuals",
                      "students", "parents", "users", "customers", "consumers", "workers", "employees", "americans",
                      "voters", "citizens", "guys", "friends", "families", "doctors", "teachers"},
    "firms/elites": {"companies", "founders", "investors", "startups", "vcs", "ceos", "executives", "managers", "firms",
                     "businesses", "banks", "engineers", "entrepreneurs", "leaders", "partners", "competitors",
                     "incumbents", "teams", "labs", "boards", "funds", "venture", "capitalists", "billionaires"},
    "state/politics": {"governments", "politicians", "democrats", "republicans", "regulators", "countries", "nations",
                       "states", "agencies", "elites", "liberals", "conservatives", "progressives", "officials",
                       "congress", "lawmakers", "courts", "universities", "media", "journalists", "reporters"},
    "machines/products": {"models", "agents", "systems", "machines", "robots", "computers", "chips", "gpus", "products",
                          "apps", "tools", "algorithms", "networks", "platforms", "devices", "phones"},
}
SIGNS = list(itertools.product([1, -1], repeat=5))


def flip_p(ds):
    o = abs(np.mean(ds))
    return sum(abs(np.mean([s * x for s, x in zip(sg, ds)])) >= o - 1e-12 for sg in SIGNS) / 32


def main():
    random.seed(4)
    OUT.mkdir(parents=True, exist_ok=True)
    nlp = spacy.load("en_core_web_sm", disable=["ner"])
    win = yaml.safe_load(open(ROOT / "analysis" / "era_windows.yaml"))
    man = list(csv.DictReader(open(ROOT / "data" / "manifest.csv", encoding="utf-8")))
    tok = Counter()
    pron = defaultdict(Counter)
    verbs = {"I": defaultdict(Counter), "they": defaultdict(Counter)}
    ref = defaultdict(Counter)
    ref_ex = defaultdict(list)
    ex = {"I": defaultdict(list), "they": defaultdict(list)}
    for r in man:
        if r["date"] < str(win[r["pair_id"]]["start"]):
            continue
        s = r["speaker"]
        txt = (ROOT / "data" / "text" / s / f"{r['doc_id']}.txt").read_text(encoding="utf-8")
        for doc in nlp.pipe(txt.split("\n\n"), batch_size=64):
            sents = list(doc.sents)
            for si, sent in enumerate(sents):
                for t in sent:
                    if t.is_space or t.is_punct:
                        continue
                    tok[s] += 1
                    lw = t.lower_
                    for k, S in PRON.items():
                        if lw in S:
                            pron[s][k] += 1
                    if t.dep_ == "nsubj" and lw in ("i", "they") and t.head.pos_ in ("VERB", "AUX"):
                        key = "I" if lw == "i" else "they"
                        v = t.head.lemma_.lower()
                        verbs[key][s][v] += 1
                        if len(ex[key][(s, v)]) < 2:
                            ex[key][(s, v)].append(sent.text.strip()[:220])
                    if lw in ("they", "them"):
                        cand = [x for x in list(sents[si - 1] if si else []) + list(sent) if x.i < t.i and x.tag_ in ("NNS", "NNPS")]
                        if cand:
                            a = cand[-1].lower_
                            cls = next((c for c, S in REF_CLASS.items() if a in S), "other")
                            ref[s][cls] += 1
                            if len(ref_ex[(s, cls)]) < 2 and cls != "other":
                                ref_ex[(s, cls)].append(f"[{a}] " + sent.text.strip()[:200])
                        else:
                            ref[s]["no antecedent in reach"] += 1
    sp = [x for p in PAIRS.values() for x in p]
    md = ["# 'I' more, 'they' less: detail (EXPLORATORY)", "",
          "In-window documents. Built by `analysis/pronouns.py`; tables in `analysis/outputs/pronouns/`.", "",
          "## Rates per 10k tokens", "", "| pronoun | " + " | ".join(f"{g} / {c}" for g, c in PAIRS.values())
          + " | pairs gay > comp | sign-flip p |", "|---|" + "---|" * 7]
    for k in PRON:
        ds = [math.log((pron[g][k] / tok[g]) / (pron[c][k] / tok[c])) for g, c in PAIRS.values()]
        md.append(f"| {k} | " + " | ".join(f"{pron[g][k] / tok[g] * 1e4:.0f} / {pron[c][k] / tok[c] * 1e4:.0f}" for g, c in PAIRS.values())
                  + f" | {sum(d > 0 for d in ds)}/5 | {flip_p(ds):.3f} |")
    md += ["", "Ratio I : they (higher = more self, fewer third parties):", "",
           "| " + " | ".join(sp) + " |", "|" + "---|" * len(sp),
           "| " + " | ".join(f"{pron[s]['I'] / max(1, pron[s]['they']):.1f}" for s in sp) + " |", ""]

    for key in ("I", "they"):
        allv = Counter()
        for s in sp:
            allv.update(verbs[key][s])
        common = [v for v, n in allv.most_common(80) if n >= 15]
        rows = []
        for v in common:
            sh = {s: verbs[key][s][v] / max(1, sum(verbs[key][s].values())) for s in sp}
            ds = [math.log((sh[g] + 0.002) / (sh[c] + 0.002)) for g, c in PAIRS.values()]
            rows.append(dict(verb=v, total=allv[v], pairs_gay_more=sum(d > 0 for d in ds), mean_log_ratio=round(float(np.mean(ds)), 3),
                             p=flip_p(ds), **{s: round(sh[s] * 100, 1) for s in sp}))
        rows.sort(key=lambda r: -r["mean_log_ratio"])
        with open(OUT / f"{key}_verbs.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
            w.writeheader()
            w.writerows(rows)
        md += [f"## What '{key}' does: verbs as % of each speaker's '{key}'-subject clauses", "",
               "Ordered by how much more the gay member of each pair uses the verb (mean log ratio). Showing verbs consistent in ≥4/5 pairs.", "",
               "| verb | pairs gay > comp | " + " | ".join(sp) + " |", "|---|---|" + "---|" * len(sp)]
        for r in rows:
            if r["pairs_gay_more"] >= 4 or r["pairs_gay_more"] <= 1:
                md.append(f"| {r['verb']} | {r['pairs_gay_more']}/5 | " + " | ".join(f"{r[s]}" for s in sp) + " |")
        md.append("")
        md.append(f"Examples ('{key}' + verb, one per speaker for the most consistent verbs):")
        md.append("")
        for r in [x for x in rows if x["pairs_gay_more"] in (0, 5)][:6]:
            for s in sp:
                e = ex[key].get((s, r["verb"]))
                if e:
                    md.append(f"- *{key} {r['verb']}* **{s}**: {e[0]}")
                    break
        md.append("")
    md += ["## Who 'they' is (rough heuristic antecedent)", "",
           "| speaker | " + " | ".join(list(REF_CLASS) + ["other", "no antecedent in reach"]) + " |",
           "|---|" + "---|" * (len(REF_CLASS) + 2)]
    for s in sp:
        n = sum(ref[s].values())
        md.append(f"| {s} | " + " | ".join(f"{ref[s][c] / n * 100:.0f}%" for c in list(REF_CLASS) + ["other", "no antecedent in reach"]) + " |")
    md += ["", "Examples:", ""]
    for s in sp:
        for c in REF_CLASS:
            for e in ref_ex.get((s, c), [])[:1]:
                md.append(f"- **{s}** ({c}): {e}")
    (ROOT / "results" / "PRONOUNS.md").write_text("\n".join(md), encoding="utf-8")
    print("ok")


if __name__ == "__main__":
    main()
