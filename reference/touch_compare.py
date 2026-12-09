"""Touch and its displacements: the 10 tech leaders vs reference corpora (EXPLORATORY).

Corpora (identical measurement on each):
  tech_leaders       data/text (all 104 documents, all dates)
  guests_nontech     same shows (Lex Fridman, Conversations with Tyler, Dwarkesh), guests who are not tech leaders,
                     non-tech episodes (reference/build_guests.py)
  guests_techtopic   same shows, non-executive guests on AI/tech episodes (researchers, forecasters, a journalist)
  npr / cnn          MediaSum interviewee turns, 2014-2020 (reference/build_mediasum.py)
Measures:
  rate per 10k tokens of each touch family (same lemma sets as analysis/touch_packet.py), 95% CI from a bootstrap
  over documents (1,000 resamples);
  'embrace': what is embraced (object class: person / technology-or-change / other);
  'touch' (verb): who touches (subject class: technology / person / other) and whom (person / other);
  'feel': share that is 'feel like/that' (epistemic) vs other.
Only paragraphs containing a candidate word are parsed (fast prefilter); tokens are counted with spaCy's
English tokenizer excluding punctuation/whitespace, as in the main corpus.
Outputs: reference/outputs/touch_compare_rates.csv, touch_compare_objects.csv, touch_compare_examples.tsv,
         results/TOUCH_REFERENCE.md
"""
import csv
import json
import random
import re
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
import spacy

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "reference" / "outputs"
FAM = {
    "embrace": {"embrace"},
    "touch": {"touch", "touchpoint", "touchscreen", "untouchable", "touchy"},
    "friction": {"friction", "frictionless", "seamless", "seamlessly", "smooth", "smoothly", "grind", "sticky", "stickiness"},
    "grip_grasp": {"grasp", "grab", "grip", "clutch", "cling", "squeeze", "hug", "kiss", "caress", "stroke", "rub", "pat",
                   "poke", "tickle", "fondle"},
    "person_contact_verbs": {"hug", "kiss", "caress", "fondle", "cuddle", "hold hands"},
    "skin_hand": {"skin", "flesh", "fingertip", "finger", "palm", "fist", "tactile", "haptic"},
    "handle_hold": {"handle", "hold"},
    "press_push": {"press", "push"},
    "contact": {"contact", "intimate", "intimacy", "closeness", "proximity", "warmth", "tender", "gentle"},
    "feel": {"feel"},
}
PREFILTER = re.compile(r"embrac|touch|friction|seamless|smooth|grind|sticky|grasp|grab|grip|clutch|cling|squeez|hug|kiss|"
                       r"caress|strok|rub|pat|poke|tickl|fondl|cuddl|skin|flesh|finger|palm|fist|tactile|haptic|handl|"
                       r"hold|held|press|push|contact|intima|closeness|proximity|warmth|tender|gentle|feel|felt", re.I)
PERSON_NOUNS = {"people", "person", "human", "humans", "man", "woman", "men", "women", "child", "children", "kid", "kids",
                "baby", "family", "families", "friend", "friends", "wife", "husband", "mother", "father", "mom", "dad",
                "son", "daughter", "brother", "sister", "parent", "parents", "partner", "boyfriend", "girlfriend",
                "neighbor", "neighbors", "stranger", "strangers", "patient", "patients", "student", "students",
                "worker", "workers", "employee", "employees", "customer", "customers", "user", "users", "audience",
                "community", "communities", "refugee", "refugees", "immigrant", "immigrants", "victim", "victims",
                "everyone", "everybody", "somebody", "someone", "anyone", "anybody", "individual", "individuals",
                "citizen", "citizens", "voter", "voters", "fan", "fans", "team", "player", "players", "colleague", "colleagues"}
PERSON_PRON = {"him", "her", "me", "us", "you", "them", "each", "one", "myself", "himself", "herself", "yourself",
               "ourselves", "themselves", "he", "she", "i", "we", "they"}
TECH = {"technology", "technologies", "ai", "tool", "tools", "software", "internet", "web", "app", "apps", "product",
        "products", "platform", "platforms", "device", "devices", "phone", "phones", "iphone", "computer", "computers",
        "model", "models", "system", "systems", "machine", "machines", "robot", "robots", "automation", "innovation",
        "digital", "online", "data", "network", "networks", "chatgpt", "gpt", "crypto", "bitcoin", "blockchain",
        "algorithm", "algorithms", "screen", "screens", "electricity", "nuclear", "fission", "engineering",
        "change", "changes", "future", "progress", "idea", "ideas", "disruption", "transformation", "market",
        "markets", "capitalism", "globalization", "trade", "moment", "opportunity", "risk", "uncertainty", "challenge",
        "challenges", "it", "this", "that"}


def classify(tok):
    """person / tech_or_change / other for a noun-phrase head token."""
    if tok is None:
        return "none"
    L, low = tok.lemma_.lower(), tok.lower_
    if tok.ent_type_ == "PERSON" or low in PERSON_PRON or L in PERSON_NOUNS or low in PERSON_NOUNS:
        return "person"
    if low in TECH or L in TECH or tok.ent_type_ in ("PRODUCT", "ORG"):
        return "tech_or_change"
    return "other"


def corpora():
    import yaml  # noqa: F401
    docs = defaultdict(list)
    for r in csv.DictReader(open(ROOT / "data" / "manifest.csv", encoding="utf-8")):
        docs["tech_leaders"].append((r["doc_id"], (ROOT / "data" / "text" / r["speaker"] / f"{r['doc_id']}.txt").read_text(encoding="utf-8")))
    gm = ROOT / "reference" / "guests_manifest.csv"
    for r in csv.DictReader(open(gm, encoding="utf-8")):
        if r["status"] == "ok":
            docs[f"guests_{r['stratum']}"].append((r["doc_id"], (ROOT / "reference" / "text" / "guests" / f"{r['doc_id']}.txt").read_text(encoding="utf-8")))
    for l in open(ROOT / "reference" / "cache" / "mediasum_guests.jsonl", encoding="utf-8"):
        d = json.loads(l)
        docs[d["source"].lower()].append((d["doc_id"], d["text"]))
    return docs


def main():
    random.seed(9)
    OUT.mkdir(parents=True, exist_ok=True)
    nlp = spacy.load("en_core_web_sm")
    tokzr = spacy.blank("en").tokenizer
    per_doc = {}                       # corpus -> list of (tokens, Counter(families))
    objs = defaultdict(lambda: defaultdict(Counter))   # corpus -> measure -> class counter
    examples = []
    for corpus, docs in corpora().items():
        rows = []
        for doc_id, text in docs:
            paras = [p for p in text.split("\n\n") if p.strip()]
            ntok = sum(1 for p in paras for t in tokzr(p) if not (t.is_space or t.is_punct))
            fam = Counter()
            cand = [p for p in paras if PREFILTER.search(p)]
            for d in nlp.pipe(cand, batch_size=64):
                for t in d:
                    L = t.lemma_.lower()
                    for f, S in FAM.items():
                        if L in S or t.lower_ in S:
                            fam[f] += 1
                    if L == "embrace" and t.pos_ == "VERB":
                        o = next((c for c in t.children if c.dep_ == "dobj"), None)
                        cls = classify(o)
                        objs[corpus]["embrace_object"][cls] += 1
                        examples.append((corpus, "embrace", cls, doc_id, t.sent.text.strip()[:220]))
                    if L == "touch" and t.pos_ == "VERB":
                        s = next((c for c in t.children if c.dep_ in ("nsubj",)), None)
                        o = next((c for c in t.children if c.dep_ == "dobj"), None)
                        is_topic = any(c.dep_ == "prt" and c.lower_ in ("on", "upon") for c in t.children) or \
                            (t.i + 1 < len(d) and d[t.i + 1].lower_ in ("on", "upon", "base"))
                        if is_topic:
                            objs[corpus]["touch_kind"]["touch on/base (topic)"] += 1
                        else:
                            objs[corpus]["touch_kind"]["touch (other)"] += 1
                            objs[corpus]["touch_subject"][classify(s)] += 1
                            objs[corpus]["touch_object"][classify(o)] += 1
                            examples.append((corpus, "touch", f"{classify(s)}->{classify(o)}", doc_id, t.sent.text.strip()[:220]))
                    if L == "feel" and t.pos_ in ("VERB", "AUX"):
                        nxt = d[t.i + 1].lower_ if t.i + 1 < len(d) else ""
                        objs[corpus]["feel_kind"]["feel like/that (epistemic)" if nxt in ("like", "that") else "feel (other)"] += 1
            rows.append((ntok, fam))
        per_doc[corpus] = rows
        print(corpus, len(rows), sum(r[0] for r in rows))

    out_rows = []
    for corpus, rows in per_doc.items():
        toks = np.array([r[0] for r in rows], dtype=float)
        for f in FAM:
            hits = np.array([r[1][f] for r in rows], dtype=float)
            rate = hits.sum() / toks.sum() * 1e4
            bs = []
            for _ in range(1000):
                idx = np.random.randint(0, len(rows), len(rows))
                bs.append(hits[idx].sum() / toks[idx].sum() * 1e4)
            out_rows.append(dict(corpus=corpus, family=f, docs=len(rows), tokens=int(toks.sum()), hits=int(hits.sum()),
                                 per10k=round(rate, 3), ci_low=round(float(np.percentile(bs, 2.5)), 3),
                                 ci_high=round(float(np.percentile(bs, 97.5)), 3)))
    with open(OUT / "touch_compare_rates.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(out_rows[0].keys()))
        w.writeheader()
        w.writerows(out_rows)
    orows = [dict(corpus=c, measure=m, cls=k, n=v) for c, ms in objs.items() for m, cnt in ms.items() for k, v in cnt.items()]
    with open(OUT / "touch_compare_objects.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["corpus", "measure", "cls", "n"])
        w.writeheader()
        w.writerows(orows)
    with open(OUT / "touch_compare_examples.tsv", "w", encoding="utf-8") as f:
        f.write("corpus\tword\tclass\tdoc_id\tsentence\n")
        for e in examples:
            f.write("\t".join(x.replace("\t", " ").replace("\n", " ") for x in e) + "\n")
    json.dump({"rates": out_rows, "objects": orows}, open(OUT / "touch_compare.json", "w"))
    print("done")


if __name__ == "__main__":
    main()
