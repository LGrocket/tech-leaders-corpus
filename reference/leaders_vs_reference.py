"""Leaders vs reference interviewees: body/touch detail + a broad search for other differences (EXPLORATORY).

Corpora: tech_leaders (10 speakers, 104 docs), guests_techtopic, guests_nontech, guests_techceo (same shows), npr, cnn
(MediaSum), ceo_tech_ecw / ceo_nontech_ecw (Economic Club of Washington, one interviewer).
Per document, with spaCy (tagger/lemmatizer; no parser) we count:
  - lemma unigrams (alphabetic)                    -> keyness vs each reference corpus
  - tense: past share of finite verbs; future markers ('will'/'ll'/'going to' + VB)
  - pronoun groups (I, we, you, they, people)
  - hedges, certainty markers, negation
  - body vocabulary: hands (with idioms removed), skin/flesh, face/eyes/mouth, limbs, inner body (blood/bone/
    muscle/breath), heart (literal or emotional), body/bodies, brain; plus touch verbs
  - Empath's 194 lexical categories
Each measure is reported per corpus with a 95% bootstrap CI over documents, and for the leaders also per speaker:
the count of the 10 leaders whose own rate lies below / above the reference corpus's CI is the consistency check
(guards against one-speaker artifacts).
Outputs (when run as a script): reference/outputs/lvr_*.csv. The final analysis uses only its loader, word lists
and counts (load_corpora, SETS, count_docs, measure); its earlier report and outputs are in git history (commit ed1525e).
"""
import csv
import json
import math
import pickle
import re
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
import spacy

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "reference" / "outputs"
CACHE = ROOT / "reference" / "cache" / "lvr_counts.pkl"
LEADERS = ["altman", "amodei", "thiel", "andreessen", "cook", "nadella", "rabois", "sacks", "hughes", "moskovitz"]
REFS = ["guests_techtopic", "guests_nontech", "npr", "cnn", "guests_techceo", "ceo_tech_ecw", "ceo_nontech_ecw",
        "guests_investor"]
HAND_IDIOMS = re.compile(r"\b(on the (one|other) hand|hand in hand|first[- ]?hand|hands[- ]on|hand(ed|s|ing)? (it )?(over|off|out)|"
                         r"on hand|at hand|upper hand|out of hand|show of hands|in good hands|lend a hand|hands down|"
                         r"heavy[- ]handed|second[- ]?hand|free hand|hand[- ]picked|hand[- ]written|by hand)\b", re.I)
SETS = {
    "body:hands(literal-ish)": None,     # computed: lemma hand minus idioms
    "body:skin/flesh/finger/palm": {"skin", "flesh", "finger", "fingertip", "palm", "fist", "knuckle", "thumb"},
    "body:face/eyes/mouth": {"face", "eye", "mouth", "lip", "tongue", "nose", "ear", "cheek", "forehead", "teeth", "tooth", "jaw"},
    "body:limbs/torso": {"arm", "leg", "foot", "feet", "knee", "shoulder", "chest", "belly", "stomach", "neck", "throat",
                         "hip", "back", "spine", "lap", "breast"},
    "body:inner (blood/bone/muscle/breath/sweat)": {"blood", "bone", "muscle", "breath", "breathe", "sweat", "nerve",
                                                     "vein", "organ", "womb", "gut", "lung", "tear"},
    "body:heart": {"heart"},
    "body:body/bodies": {"body"},
    "body:brain": {"brain"},
    "touch verbs (touch/hold/grab/hug/kiss/squeeze/hug…)": {"touch", "grab", "grasp", "grip", "squeeze", "hug", "kiss",
                                                            "caress", "stroke", "rub", "pat", "cuddle", "embrace"},
    "senses: see/look/watch": {"see", "look", "watch"},
    "senses: hear/listen": {"hear", "listen", "sound"},
    "senses: taste/smell": {"taste", "smell", "flavor", "scent"},
    "hedges": {"maybe", "perhaps", "somewhat", "probably", "possibly", "sort", "kind", "guess", "might", "seem", "arguably",
               "roughly", "fairly"},
    "certainty": {"absolutely", "definitely", "obviously", "clearly", "certainly", "totally", "undoubtedly", "surely",
                  "literally", "fundamentally", "always", "never", "everything", "nothing"},
    "negation": {"not", "n't", "never", "no", "nothing", "nobody", "none", "neither", "nor"},
    "pron: I": {"i", "me", "my", "mine", "myself"},
    "pron: we": {"we", "us", "our", "ours", "ourselves"},
    "pron: you": {"you", "your", "yours", "yourself", "yourselves"},
    "pron: they": {"they", "them", "their", "theirs", "themselves"},
    "pron: he/she": {"he", "him", "his", "she", "her", "hers", "himself", "herself"},
    "noun: people": {"people"},
    "noun: human/humanity": {"human", "humanity", "humankind", "mankind"},
    "kin: family words": {"mother", "father", "mom", "dad", "wife", "husband", "son", "daughter", "brother", "sister",
                          "grandmother", "grandfather", "grandma", "grandpa", "family", "kid", "child", "baby", "parent", "aunt", "uncle"},
    "emotion words": {"love", "hate", "fear", "afraid", "sad", "happy", "angry", "anger", "joy", "grief", "cry", "laugh",
                      "lonely", "ashamed", "shame", "proud", "pride", "anxious", "anxiety", "scared", "hurt", "pain"},
    "death words": {"death", "die", "dead", "dying", "kill", "funeral", "grave", "mortality"},
    "numbers/quantities": {"percent", "million", "billion", "trillion", "thousand", "hundred", "number", "rate", "%"},
    "money": {"money", "dollar", "revenue", "profit", "capital", "invest", "investment", "investor", "price", "cost", "market"},
    "scale/growth": {"scale", "grow", "growth", "exponential", "massive", "huge", "enormous", "big", "bigger", "biggest"},
    "future/time-ahead words": {"future", "tomorrow", "eventually", "someday", "decade", "next"},
}


def load_corpora():
    docs = []
    for r in csv.DictReader(open(ROOT / "data" / "manifest.csv", encoding="utf-8")):
        docs.append(("tech_leaders", r["speaker"], r["doc_id"],
                     (ROOT / "data" / "text" / r["speaker"] / f"{r['doc_id']}.txt").read_text(encoding="utf-8")))
    for r in csv.DictReader(open(ROOT / "reference" / "guests_manifest.csv", encoding="utf-8")):
        if r["status"] == "ok":
            docs.append((f"guests_{r['stratum']}", r["doc_id"], r["doc_id"],
                         (ROOT / "reference" / "text" / "guests" / f"{r['doc_id']}.txt").read_text(encoding="utf-8")))
    for r in csv.DictReader(open(ROOT / "reference" / "ceos_manifest.csv", encoding="utf-8")):
        if r["status"] == "ok":
            docs.append((f"ceo_{r['cls']}_ecw", r["doc_id"], r["doc_id"],
                         (ROOT / "reference" / "text" / "ceos" / f"{r['doc_id']}.txt").read_text(encoding="utf-8")))
    lm = ROOT / "reference" / "leaders_manifest.csv"   # tech vs non-tech leaders on the same shows (2026-12-11)
    if lm.exists():
        for r in csv.DictReader(open(lm, encoding="utf-8")):
            if r["status"] == "ok":
                docs.append(("leaders_ref", r["speaker"], r["doc_id"],
                             (ROOT / "reference" / "text" / "leaders" / f"{r['doc_id']}.txt").read_text(encoding="utf-8")))
    for l in open(ROOT / "reference" / "cache" / "mediasum_guests.jsonl", encoding="utf-8"):
        d = json.loads(l)
        docs.append((d["source"].lower(), d["doc_id"], d["doc_id"], d["text"]))
    return docs


def count_docs():
    cached = pickle.load(open(CACHE, "rb")) if CACHE.exists() else []
    docs_all = load_corpora()
    want = {(d[0], d[2]) for d in docs_all}
    have = {(r["corpus"], r["doc_id"]) for r in cached}
    if want <= have:
        return [r for r in cached if (r["corpus"], r["doc_id"]) in want]
    from empath import Empath
    emp = Empath()
    nlp = spacy.load("en_core_web_sm", disable=["parser", "ner"])
    nlp.max_length = 3_000_000
    res = [r for r in cached if (r["corpus"], r["doc_id"]) in want]   # incremental: count only new docs
    docs = [d for d in docs_all if (d[0], d[2]) not in have]
    texts = (d[3] for d in docs)
    for (corpus, spk, doc_id, text), sp in zip(docs, nlp.pipe(texts, batch_size=8, n_process=3)):
        toks = [t for t in sp if not (t.is_space or t.is_punct)]
        lem = Counter(t.lemma_.lower() for t in toks if t.is_alpha)
        low = Counter(t.lower_ for t in toks)
        tags = Counter(t.tag_ for t in toks)
        fut = sum(1 for t in toks if t.tag_ == "MD" and t.lower_ in ("will", "'ll", "’ll", "shall", "wo"))
        fut += len(re.findall(r"\bgoing to [a-z]+|\bgonna [a-z]+", text.lower()))
        hands = lem["hand"] - len(HAND_IDIOMS.findall(text))
        e = {k: v for k, v in emp.analyze(" ".join(t.lower_ for t in toks if t.is_alpha), normalize=False).items() if v}
        res.append(dict(corpus=corpus, speaker=spk, doc_id=doc_id, n=len(toks), lem=lem, low=low,
                        past=tags["VBD"], pres=tags["VBP"] + tags["VBZ"], fut=fut, hands=max(0, hands), empath=e))
    pickle.dump(res, open(CACHE, "wb"))
    return res


def measure(d, name):
    if name == "body:hands(literal-ish)":
        return d["hands"]
    S = SETS[name]
    return sum(d["lem"].get(w, 0) for w in S if w.isalpha()) + (d["low"].get("n't", 0) if name == "negation" else 0) \
        if not name.startswith("pron") else sum(d["low"].get(w, 0) for w in S)


def boot(hits, toks, k=1000, rng=np.random.default_rng(3)):
    idx = rng.integers(0, len(hits), (k, len(hits)))
    r = hits[idx].sum(1) / toks[idx].sum(1) * 1e4
    return float(np.percentile(r, 2.5)), float(np.percentile(r, 97.5))


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    data = count_docs()
    by = defaultdict(list)
    for d in data:
        by[d["corpus"]].append(d)
    lead_sp = defaultdict(list)
    for d in by["tech_leaders"]:
        lead_sp[d["speaker"]].append(d)

    def corpus_stats(fn, docs):
        h = np.array([fn(d) for d in docs], float)
        t = np.array([d["n"] for d in docs], float)
        lo, hi = boot(h, t)
        return h.sum() / t.sum() * 1e4, lo, hi

    names = list(SETS) + ["tense: past share x100", "tense: future per10k"]
    rows = []
    for name in names:
        if name == "tense: past share x100":
            def fn(d): return d["past"]
            tok = lambda d: d["past"] + d["pres"]  # noqa: E731
            scale = 100
        elif name == "tense: future per10k":
            def fn(d): return d["fut"]
            tok, scale = (lambda d: d["n"]), 1e4
        else:
            def fn(d, name=name): return measure(d, name)
            tok, scale = (lambda d: d["n"]), 1e4
        row = {"measure": name}
        cis = {}
        for c in ["tech_leaders"] + REFS:
            h = np.array([fn(d) for d in by[c]], float)
            t = np.array([tok(d) for d in by[c]], float)
            rng = np.random.default_rng(3)
            idx = rng.integers(0, len(h), (1000, len(h)))
            bs = h[idx].sum(1) / np.maximum(1, t[idx].sum(1)) * scale
            val = h.sum() / t.sum() * scale
            cis[c] = (val, float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5)))
            row[c] = f"{val:.2f} [{cis[c][1]:.2f}–{cis[c][2]:.2f}]"
        sp_rates = {s: sum(fn(d) for d in ds) / max(1, sum(tok(d) for d in ds)) * scale for s, ds in lead_sp.items()}
        for c in REFS:
            row[f"leaders_below_{c}"] = sum(v < cis[c][1] for v in sp_rates.values())
            row[f"leaders_above_{c}"] = sum(v > cis[c][2] for v in sp_rates.values())
        row["leader_range"] = f"{min(sp_rates.values()):.2f}–{max(sp_rates.values()):.2f}"
        row["_cis"] = cis
        row["_sp"] = sp_rates
        rows.append(row)
    with open(OUT / "lvr_measures.csv", "w", newline="", encoding="utf-8") as f:
        keys = [k for k in rows[0] if not k.startswith("_")]
        w = csv.DictWriter(f, fieldnames=keys, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)

    # ---- Empath ----
    emp_rows = []
    cats = sorted({k for d in data for k in d["empath"]})
    for cat in cats:
        def fn(d, cat=cat): return d["empath"].get(cat, 0)
        r = {"category": cat}
        cis = {}
        for c in ["tech_leaders"] + REFS:
            h = np.array([fn(d) for d in by[c]], float)
            t = np.array([d["n"] for d in by[c]], float)
            lo, hi = boot(h, t)
            cis[c] = (h.sum() / t.sum() * 1e4, lo, hi)
            r[c] = round(cis[c][0], 2)
        sp = {s: sum(fn(d) for d in ds) / sum(d["n"] for d in ds) * 1e4 for s, ds in lead_sp.items()}
        refmax = max(cis[c][2] for c in ("guests_techtopic", "guests_nontech"))
        refmin = min(cis[c][1] for c in ("guests_techtopic", "guests_nontech"))
        r["leaders_below_both_guest_CIs"] = sum(v < refmin for v in sp.values())
        r["leaders_above_both_guest_CIs"] = sum(v > refmax for v in sp.values())
        r["ratio_vs_techtopic"] = round((cis["tech_leaders"][0] + 0.5) / (cis["guests_techtopic"][0] + 0.5), 2)
        r["ratio_vs_nontech"] = round((cis["tech_leaders"][0] + 0.5) / (cis["guests_nontech"][0] + 0.5), 2)
        emp_rows.append(r)
    emp_rows.sort(key=lambda r: r["ratio_vs_techtopic"])
    with open(OUT / "lvr_empath.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(emp_rows[0].keys()))
        w.writeheader()
        w.writerows(emp_rows)

    # ---- keyness: leaders vs each reference; leader-consistency ----
    lead_tot = Counter()
    for d in by["tech_leaders"]:
        lead_tot.update(d["lem"])
    N_l = sum(lead_tot.values())
    sp_cnt = {s: Counter() for s in lead_sp}
    sp_n = {s: 0 for s in lead_sp}
    for s, ds in lead_sp.items():
        for d in ds:
            sp_cnt[s].update(d["lem"])
            sp_n[s] += sum(d["lem"].values())
    key_out = {}
    for c in REFS:
        ref = Counter()
        for d in by[c]:
            ref.update(d["lem"])
        N_r = sum(ref.values())
        bg = lead_tot + ref
        N_b = N_l + N_r
        a0 = 100_000
        res = []
        for w_, f in bg.items():
            if f < 30 or len(w_) < 2:
                continue
            a = a0 * f / N_b
            y1, y2 = lead_tot[w_], ref[w_]
            dlt = math.log((y1 + a) / (N_l + a0 - y1 - a)) - math.log((y2 + a) / (N_r + a0 - y2 - a))
            z = dlt / math.sqrt(1 / (y1 + a) + 1 / (y2 + a))
            refrate = y2 / N_r
            n_above = sum(sp_cnt[s][w_] / sp_n[s] > refrate for s in sp_cnt)
            res.append(dict(term=w_, z=round(z, 2), leaders_per10k=round(y1 / N_l * 1e4, 2),
                            ref_per10k=round(refrate * 1e4, 2), leaders_above_ref=n_above))
        res.sort(key=lambda r: -r["z"])
        key_out[c] = res
        with open(OUT / f"lvr_keyness_{c}.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(res[0].keys()))
            w.writeheader()
            w.writerows(res)
    pickle.dump({"rows": rows, "emp": emp_rows, "key": key_out}, open(ROOT / "reference" / "cache" / "lvr_results.pkl", "wb"))
    print("done", {c: len(v) for c, v in by.items()})


if __name__ == "__main__":
    main()
