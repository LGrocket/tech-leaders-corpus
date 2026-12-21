"""EXPLORATORY, corpus-wide (all 10 speakers pooled): themes from Lucas's paper notes.

1. Agency transfer ("live labor replaced by dead labor"): with spaCy dependencies, which verbs take machine
   subjects (AI, model, agent...) versus human subjects (people, workers...), and which verbs act on humans.
2. How the machine is figured: copular "AI is (a/like) X" predicates, appositions and "digital/virtual X" compounds.
3. Similes: what follows "like a/an" across the corpus.
4. Collocates (PMI, window +/-5 lemmas, co-occurrence >= 4) for theme nodes.
5. KWIC exports for death/immortality, abundance/post-scarcity/distribution, replacement, merging/uploading,
   other people/relationships, control of the self.
6. Per-speaker rates for the DRAFT paper-derived fields.
Outputs: analysis/outputs/themes/*.csv, analysis/outputs/kwic/themes/*.tsv, analysis/cache/themes.json
"""
import csv
import json
import math
import random
from collections import Counter, defaultdict
from pathlib import Path

import spacy
import yaml

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "analysis" / "outputs" / "themes"
KW = ROOT / "analysis" / "outputs" / "kwic" / "themes"
CACHE = ROOT / "analysis" / "cache"

MACHINE = {"ai", "model", "agent", "system", "machine", "robot", "computer", "algorithm", "superintelligence", "agi",
           "gpt", "chatgpt", "claude", "copilot", "intelligence", "llm", "bot", "chatbot", "software", "network"}
HUMAN = {"people", "person", "human", "humanity", "worker", "employee", "kid", "child", "user", "customer", "man",
         "woman", "individual", "student", "everybody", "everyone", "society", "citizen", "labor", "doctor", "teacher"}
NODES = ["human", "people", "ai", "agent", "job", "work", "labor", "worker", "death", "die", "body", "abundance",
         "control", "future", "love", "relationship", "intelligence", "genius", "replace", "automate", "god",
         "life", "lonely", "friend", "datacenter", "compute", "merge", "child", "kid", "woman"]
KWIC_SETS = {
    "death_immortality": {"death", "die", "dead", "dying", "mortality", "immortality", "immortal", "extinction",
                          "kill", "aging", "longevity", "funeral", "grave"},
    "abundance_distribution": {"abundance", "scarcity", "ubi", "redistribute", "redistribution", "distribute",
                               "inequality", "post-scarcity", "wealth"},
    "replacement": {"replace", "replacement", "automate", "automation", "displace", "obsolete", "headcount"},
    "merge_upload": {"merge", "upload", "uploading", "singularity", "transcend", "consciousness", "simulation", "brain"},
    "others_relations": {"lonely", "loneliness", "relationship", "intimacy", "friendship", "empathy", "companion",
                         "girlfriend", "boyfriend", "therapist"},
    "self_control": {"impulse", "emotion", "emotional", "anxiety", "shame", "discipline", "restraint", "vulnerable",
                     "fear", "desire", "pleasure"},
    "genius_datacenter": {"genius", "geniuses", "datacenter", "coworker", "colleague", "employee", "intern"},
}


def lemma(t):
    return t.lemma_.lower()


def main():
    random.seed(11)
    OUT.mkdir(parents=True, exist_ok=True)
    KW.mkdir(parents=True, exist_ok=True)
    nlp = spacy.load("en_core_web_sm", disable=["ner"])
    nlp.max_length = 2_000_000
    man = list(csv.DictReader(open(ROOT / "data" / "manifest.csv", encoding="utf-8")))
    subj_verbs = {"machine": Counter(), "human": Counter()}
    obj_of_verbs_human = Counter()
    obj_of_verbs_machine = Counter()
    copula = Counter()
    copula_ex = defaultdict(list)
    simile = Counter()
    simile_ex = defaultdict(list)
    compounds = Counter()
    lem_seq = []                    # (speaker, doc_id, [lemmas], [words])
    kwic_hits = defaultdict(list)
    for r in man:
        txt = (ROOT / "data" / "text" / r["speaker"] / f"{r['doc_id']}.txt").read_text(encoding="utf-8")
        lems, words = [], []
        for doc in nlp.pipe(txt.split("\n\n"), batch_size=64):
            for t in doc:
                if t.is_space or t.is_punct:
                    continue
                lems.append(lemma(t)), words.append(t.text)
                L = lemma(t)
                if t.dep_ in ("nsubj", "nsubjpass") and t.head.pos_ in ("VERB", "AUX"):
                    v = lemma(t.head) + ("[pass]" if t.dep_ == "nsubjpass" else "")
                    if L in MACHINE:
                        subj_verbs["machine"][v] += 1
                    elif L in HUMAN:
                        subj_verbs["human"][v] += 1
                if t.dep_ in ("dobj", "pobj") and t.head.pos_ == "VERB":
                    if L in HUMAN:
                        obj_of_verbs_human[lemma(t.head)] += 1
                    elif L in MACHINE:
                        obj_of_verbs_machine[lemma(t.head)] += 1
                if t.dep_ == "nsubj" and L in MACHINE and t.head.lemma_ == "be":
                    for c in t.head.children:
                        if c.dep_ == "attr" and c.pos_ == "NOUN":
                            key = " ".join(x.lemma_.lower() for x in c.subtree if x.dep_ in ("amod", "compound")) + " " + lemma(c)
                            copula[key.strip()] += 1
                            if len(copula_ex[key.strip()]) < 3:
                                copula_ex[key.strip()].append((r["speaker"], " ".join(x.text for x in t.head.subtree)[:160]))
                        if c.dep_ == "prep" and c.lower_ == "like":
                            for p in c.children:
                                if p.dep_ == "pobj":
                                    copula["like " + lemma(p)] += 1
                if t.lower_ == "like" and t.dep_ == "prep" and t.i + 2 < len(doc) and doc[t.i + 1].lower_ in ("a", "an"):
                    obj = [c for c in t.children if c.dep_ == "pobj"]
                    if obj:
                        key = " ".join(x.lemma_.lower() for x in obj[0].subtree if x.dep_ in ("amod", "compound")) + " " + lemma(obj[0])
                        key = key.strip()
                        simile[key] += 1
                        if len(simile_ex[key]) < 2:
                            simile_ex[key].append((r["speaker"], doc[max(0, t.i - 10):t.i + 8].text))
                if t.dep_ in ("amod", "compound") and t.lower_ in ("digital", "virtual", "artificial", "synthetic") and t.head.pos_ == "NOUN":
                    compounds[f"{t.lower_} {lemma(t.head)}"] += 1
        lem_seq.append((r["speaker"], r["doc_id"], lems, words))
        for name, S in KWIC_SETS.items():
            for i, L in enumerate(lems):
                if L in S or words[i].lower() in S:
                    kwic_hits[name].append((r["speaker"], r["doc_id"], r["date"], " ".join(words[max(0, i - 40):i]),
                                            words[i], " ".join(words[i + 1:i + 41])))

    # ---- verb distinctiveness: machine vs human subjects (log-odds, uniform prior 0.5) ----
    def lo(a, b, k=0.5):
        na, nb = sum(a.values()), sum(b.values())
        rows = []
        for v in set(a) | set(b):
            if a[v] + b[v] < 5:
                continue
            d = math.log((a[v] + k) / (na - a[v] + k)) - math.log((b[v] + k) / (nb - b[v] + k))
            z = d / math.sqrt(1 / (a[v] + k) + 1 / (b[v] + k))
            rows.append({"verb": v, "with_machine_subj": a[v], "with_human_subj": b[v], "log_odds": round(d, 3), "z": round(z, 2)})
        return sorted(rows, key=lambda r: -r["z"])
    verbs = lo(subj_verbs["machine"], subj_verbs["human"])
    objs = lo(obj_of_verbs_machine, obj_of_verbs_human)

    # ---- collocates (PMI, +/-5, cofreq >= 4) ----
    uni = Counter()
    co = defaultdict(Counter)
    N = 0
    for _, _, lems, _ in lem_seq:
        uni.update(lems)
        N += len(lems)
        for i, L in enumerate(lems):
            if L in NODES:
                for j in range(max(0, i - 5), min(len(lems), i + 6)):
                    if j != i:
                        co[L][lems[j]] += 1
    stop = spacy.lang.en.stop_words.STOP_WORDS
    coll = []
    for n in NODES:
        for w, c in co[n].items():
            if c >= 4 and w not in stop and w.isalpha() and w != n:
                pmi = math.log2(c * N / (uni[n] * uni[w] * 10))
                coll.append({"node": n, "collocate": w, "cofreq": c, "pmi": round(pmi, 2), "node_freq": uni[n]})
    coll.sort(key=lambda r: (r["node"], -r["pmi"]))

    def wcsv(name, rows):
        if not rows:
            return
        with open(OUT / name, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
            w.writeheader()
            w.writerows(rows)
    wcsv("verbs_machine_vs_human_subject.csv", verbs)
    wcsv("verbs_acting_on_machine_vs_human.csv", objs)
    wcsv("collocates_pmi.csv", coll)
    wcsv("machine_copula_predicates.csv", [{"predicate": k, "n": v, "examples": " || ".join(f"[{s}] {e}" for s, e in copula_ex.get(k, []))}
                                           for k, v in copula.most_common() if v >= 2])
    wcsv("similes_like_a.csv", [{"vehicle": k, "n": v, "examples": " || ".join(f"[{s}] {e}" for s, e in simile_ex.get(k, []))}
                                for k, v in simile.most_common() if v >= 2])
    wcsv("digital_virtual_compounds.csv", [{"compound": k, "n": v} for k, v in compounds.most_common() if v >= 2])
    for name, hits in kwic_hits.items():
        by = defaultdict(list)
        for h in hits:
            by[h[0]].append(h)
        with open(KW / f"{name}.tsv", "w", encoding="utf-8") as f:
            f.write("speaker\tdoc_id\tdate\tleft\tkey\tright\n")
            for s in sorted(by):
                for h in random.sample(by[s], min(len(by[s]), 15)):
                    f.write("\t".join(h) + "\n")
    # per-speaker counts for each KWIC set
    sp_tok = Counter()
    for s, _, lems, _ in lem_seq:
        sp_tok[s] += len(lems)
    rates = []
    for name, hits in kwic_hits.items():
        c = Counter(h[0] for h in hits)
        rates.append({"set": name, "total": len(hits), **{s: round(c[s] / sp_tok[s] * 1e4, 2) for s in sorted(sp_tok)}})
    wcsv("theme_rates_per10k.csv", rates)
    json.dump({"verbs": verbs[:60] + verbs[-60:], "objs": objs[:40] + objs[-40:], "copula": copula.most_common(80),
               "simile": simile.most_common(120), "compounds": compounds.most_common(40),
               "rates": rates}, open(CACHE / "themes.json", "w"))
    print("done", N)


if __name__ == "__main__":
    main()
