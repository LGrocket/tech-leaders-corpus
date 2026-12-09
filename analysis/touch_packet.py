"""Close-reading packet (DRAFT): touch and its derivatives, all 10 speakers.

Families (lemma-based; spaCy en_core_web_sm):
  embrace         embrace
  touch           touch, touched, touching, touchpoint, touchscreen, untouchable
  friction        friction, frictionless, seamless(ly), smooth(ly) [figurative check left to Lucas], grind, sticky
  grip_grasp      grasp, grab, grip, clutch, cling, squeeze, hug, kiss, caress, stroke, rub, pat, poke, tickle, fondle
  skin_hand       skin, flesh, fingertip, finger, palm, fist, tactile, haptic (+ 'hands-on', 'hand in hand', 'firsthand')
  handle_hold     handle, hold (sampled: mostly dead metaphor)
  press_push      press, push (machine or human agent pressing/pushing)
  contact         contact, intimate, intimacy, closeness, proximity, warmth, tender, gentle
  feel            feel (sampled: 'I feel like' epistemic vs affective)
Every hit is written to analysis/annotation/touch_packet_DRAFT.csv with empty LUCAS columns.
results/TOUCH_PACKET.md prints every hit for the small families and a stratified sample for the large ones.
For each hit the grammatical agent (subject) and patient (object) are given where the parser finds them.
"""
import csv
import random
import re
from collections import Counter, defaultdict
from pathlib import Path

import spacy

ROOT = Path(__file__).resolve().parents[1]
FAM = {
    "embrace": {"embrace"},
    "touch": {"touch", "touchpoint", "touchscreen", "untouchable", "touchy"},
    "friction": {"friction", "frictionless", "seamless", "seamlessly", "smooth", "smoothly", "grind", "sticky", "stickiness"},
    "grip_grasp": {"grasp", "grab", "grip", "clutch", "cling", "squeeze", "hug", "kiss", "caress", "stroke", "rub", "pat",
                   "poke", "tickle", "fondle"},
    "skin_hand": {"skin", "flesh", "fingertip", "finger", "palm", "fist", "tactile", "haptic"},
    "handle_hold": {"handle", "hold"},
    "press_push": {"press", "push"},
    "contact": {"contact", "intimate", "intimacy", "closeness", "proximity", "warmth", "tender", "gentle"},
    "feel": {"feel"},
}
PHRASES = {"skin_hand": [r"\bhands[- ]on\b", r"\bhand in hand\b", r"\bfirst[- ]?hand\b", r"\bskin in the game\b"]}
SAMPLE_LARGE = {"handle_hold": 4, "press_push": 3, "feel": 4}   # per speaker, for the .md only
PRINT_ALL_MAX = 60


def agent_patient(tok):
    head = tok if tok.pos_ == "VERB" else (tok.head if tok.dep_ in ("dobj", "nsubj", "pobj") else None)
    subj = obj = ""
    if tok.pos_ == "VERB":
        for c in tok.children:
            if c.dep_ in ("nsubj", "nsubjpass"):
                subj = " ".join(x.text for x in c.subtree)[:40] + (" [pass]" if c.dep_ == "nsubjpass" else "")
            if c.dep_ in ("dobj",):
                obj = " ".join(x.text for x in c.subtree)[:50]
            if c.dep_ == "prep":
                for p in c.children:
                    if p.dep_ == "pobj" and not obj:
                        obj = f"{c.text} " + " ".join(x.text for x in p.subtree)[:45]
    return subj, obj


def main():
    random.seed(8)
    nlp = spacy.load("en_core_web_sm", disable=["ner"])
    man = list(csv.DictReader(open(ROOT / "data" / "manifest.csv", encoding="utf-8")))
    hits = []
    for r in man:
        txt = (ROOT / "data" / "text" / r["speaker"] / f"{r['doc_id']}.txt").read_text(encoding="utf-8")
        for doc in nlp.pipe(txt.split("\n\n"), batch_size=64):
            for sent in doc.sents:
                done = set()
                for t in sent:
                    L = t.lemma_.lower()
                    fam = next((f for f, S in FAM.items() if L in S or t.lower_ in S), None)
                    if not fam:
                        continue
                    subj, obj = agent_patient(t)
                    s = sent.text.strip().replace("\n", " ")
                    if len(s.split()) > 80:
                        i = t.i - sent.start
                        w = s.split()
                        s = "… " + " ".join(w[max(0, i - 35):i + 40]) + " …"
                    sub = ""
                    if fam == "feel":
                        nxt = doc[t.i + 1].lower_ if t.i + 1 < len(doc) else ""
                        sub = "feel_like(epistemic?)" if nxt in ("like", "that") else "feel_other"
                    hits.append(dict(family=fam, subtype=sub, word=t.text, speaker=r["speaker"], group=r["group"],
                                     date=r["date"], venue=r["venue"], doc_id=r["doc_id"], agent=subj, patient=obj,
                                     sentence=s, LUCAS_code="", LUCAS_note=""))
                    done.add(t.i)
                low = sent.text.lower()
                for fam, pats in PHRASES.items():
                    for p in pats:
                        for m in re.finditer(p, low):
                            hits.append(dict(family=fam, subtype="idiom", word=m.group(0), speaker=r["speaker"],
                                             group=r["group"], date=r["date"], venue=r["venue"], doc_id=r["doc_id"],
                                             agent="", patient="", sentence=sent.text.strip()[:500],
                                             LUCAS_code="", LUCAS_note=""))
    out = ROOT / "analysis" / "annotation" / "touch_packet_DRAFT.csv"
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(hits[0].keys()))
        w.writeheader()
        w.writerows(hits)

    by = defaultdict(list)
    for h in hits:
        by[h["family"]].append(h)
    md = ["# Touch and its derivatives: close-reading packet (DRAFT)", "",
          "Built by `analysis/touch_packet.py`. All hits, with empty `LUCAS_code` / `LUCAS_note` columns, are in "
          "`analysis/annotation/touch_packet_DRAFT.csv`. *Agent* and *patient* come from the automatic parse "
          "(subject → object), so check them.", "",
          "Suggested codes: `L` literal touch · `T` technology touches people · `E` people embrace technology/change · "
          "`P` person–person contact · `F` friction to remove · `M` machine touches (presses/handles) · "
          "`S` sensory→epistemic (feel = know) · `D` dead metaphor, not worth reading · `x` misparse.", "",
          "## Counts", "", "| family | hits | by speaker |", "|---|---|---|"]
    for fam in FAM:
        c = Counter(h["speaker"] for h in by[fam])
        md.append(f"| {fam} | {len(by[fam])} | " + ", ".join(f"{s} {n}" for s, n in c.most_common()) + " |")
    md.append("")
    for fam in FAM:
        pool = by[fam]
        if not pool:
            continue
        md += [f"## {fam} ({len(pool)} hits)", ""]
        if fam in SAMPLE_LARGE or len(pool) > PRINT_ALL_MAX:
            k = SAMPLE_LARGE.get(fam, 4)
            sp = defaultdict(list)
            for h in pool:
                sp[h["speaker"]].append(h)
            if fam == "feel":
                st = Counter(h["subtype"] for h in pool)
                md.append(f"Subtypes: {dict(st)}. Sample of {k} per speaker; the rest are in the CSV.")
            else:
                md.append(f"Sample of up to {k} per speaker; the rest are in the CSV.")
            md.append("")
            pick = [h for s in sorted(sp) for h in random.sample(sp[s], min(k, len(sp[s])))]
        else:
            pick = sorted(pool, key=lambda h: (h["speaker"], h["date"]))
        for h in pick:
            ap = f" — agent: *{h['agent'] or '?'}*; object: *{h['patient'] or '?'}*" if (h["agent"] or h["patient"]) else ""
            md.append(f"- **{h['speaker']}** ({h['date'][:4]}, {h['venue'][:38]}) `{h['word']}`{ap}  \n  {h['sentence']}")
        md.append("")
    (ROOT / "results" / "TOUCH_PACKET.md").write_text("\n".join(md), encoding="utf-8")
    print(len(hits), {f: len(v) for f, v in by.items()})


if __name__ == "__main__":
    main()
