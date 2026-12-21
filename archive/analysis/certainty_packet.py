"""Close-reading packet (DRAFT): certainty markers, all 10 speakers, set against CEO reference corpora.

Why: certainty is the one leader-vs-reference difference that survives every CEO comparison
(results/LEADERS_VS_REFERENCE.md §3). This packet shows what the certainty is *about*.

Marker classes (same 14 words as reference/leaders_vs_reference.py 'certainty', plus multiword phrases):
  epistemic    absolutely, definitely, obviously, clearly, certainly, surely, undoubtedly
               + phrases: of course, no doubt, for sure, without question, i'm sure, i'm confident, i'm convinced,
                 100 percent / a hundred percent
  intensifier  totally, literally, fundamentally
  totalizer    always, never, everything, nothing
Per hit (spaCy en_core_web_sm parse):
  response_token  the sentence is <= 5 words and is mostly the marker ("Absolutely." / "Yeah, totally.")
  hedged          a hedge in the same sentence (maybe, perhaps, probably, sort of, kind of, i think, i guess, might, ...)
  future          will / 'll / going to / gonna in the same sentence
  head, subject   the verb the marker attaches to, and that verb's subject
  in_window       the document is inside its pair's approved era window
Outputs:
  analysis/annotation/certainty_packet_DRAFT.csv  every hit, ±40-word KWIC, empty LUCAS_code / LUCAS_note
  analysis/outputs/certainty_by_speaker.csv       rates per 10k by class, response-token and hedged shares
  analysis/outputs/certainty_reference.csv        the same shares for the CEO reference corpora (regex, no parse)
  results/CERTAINTY_PACKET.md                     tables + stratified sample for reading
"""
import csv
import random
import re
from collections import Counter, defaultdict
from pathlib import Path

import spacy
import yaml

ROOT = Path(__file__).resolve().parents[1]
CLASSES = {
    "epistemic": {"absolutely", "definitely", "obviously", "clearly", "certainly", "surely", "undoubtedly"},
    "intensifier": {"totally", "literally", "fundamentally"},
    "totalizer": {"always", "never", "everything", "nothing"},
}
WORD2CLASS = {w: c for c, S in CLASSES.items() for w in S}
PHRASES = [r"\bof course\b", r"\bno doubt\b", r"\bfor sure\b", r"\bwithout (a )?question\b",
           r"\bi'?m (very |quite |pretty |absolutely |totally )?(sure|confident|convinced)\b",
           r"\b(a )?(100|hundred) (percent|%)\b"]
PHRASE_RE = re.compile("|".join(PHRASES), re.I)
HEDGE_RE = re.compile(r"\b(maybe|perhaps|probably|possibly|somewhat|sort of|kind of|i think|i guess|i suspect|might|"
                      r"seems?|arguably|roughly|fairly|i don'?t know|i'?m not sure)\b", re.I)
FUT_RE = re.compile(r"\b(will|won'?t|'ll|going to|gonna)\b", re.I)
REF = {"guests_techceo": "reference/guests_manifest.csv", "ceo_tech_ecw": "reference/ceos_manifest.csv",
       "ceo_nontech_ecw": "reference/ceos_manifest.csv"}


def windows():
    w = yaml.safe_load(open(ROOT / "analysis" / "era_windows.yaml"))
    return {k: v["start"] for k, v in w.items()}


def kwic(words, i, n=40):
    return " ".join(words[max(0, i - n):i]) + " [[" + words[i] + "]] " + " ".join(words[i + 1:i + 1 + n])


def head_subject(tok):
    h = tok.head if tok.dep_ in ("advmod", "npadvmod", "nsubj", "dobj", "pobj", "attr") else tok
    while h.pos_ not in ("VERB", "AUX") and h.head.i != h.i:   # spaCy Token objects are not identical: compare indices
        h = h.head
    subj = next((" ".join(x.text for x in c.subtree)[:30] for c in h.children if c.dep_ in ("nsubj", "nsubjpass", "expl")), "")
    return h.lemma_.lower(), subj


def is_response(sent_words, n_markers):
    return len(sent_words) <= 5 and n_markers >= 1 and all(
        w.strip(".,!?").lower() in WORD2CLASS or w.strip(".,!?").lower() in
        {"yeah", "yes", "oh", "no", "i", "mean", "and", "but", "so", "well", "right", "sure", "of", "course", "not",
         "100", "percent", "for", "a"} for w in sent_words)


def sentences_regex(text):
    return [s for s in re.split(r"(?<=[.!?])\s+|\n+", text) if s.strip()]


def shares_regex(text):
    """Cheap per-text counts for the reference corpora: markers, response tokens, hedged markers."""
    c = Counter()
    for s in sentences_regex(text):
        ws = s.split()
        found = [w.strip(".,!?;:\"'”“").lower() for w in ws if w.strip(".,!?;:\"'”“").lower() in WORD2CLASS]
        for f in found:
            c["markers"] += 1
            c[WORD2CLASS[f]] += 1
        if found:
            c["response"] += is_response(ws, len(found)) * len(found)
            c["hedged"] += bool(HEDGE_RE.search(s)) * len(found)
            c["future"] += bool(FUT_RE.search(s)) * len(found)
        c["phrases"] += len(PHRASE_RE.findall(s))
    c["tokens"] = len(text.split())
    return c


def main():
    random.seed(11)
    nlp = spacy.load("en_core_web_sm", disable=["ner"])
    win = windows()
    man = list(csv.DictReader(open(ROOT / "data" / "manifest.csv", encoding="utf-8")))
    hits, ntok = [], Counter()
    for r in man:
        txt = (ROOT / "data" / "text" / r["speaker"] / f"{r['doc_id']}.txt").read_text(encoding="utf-8")
        ntok[r["speaker"]] += len(txt.split())
        inw = r["date"] >= str(win[r["pair_id"]])
        MRK = re.compile(r"\b(" + "|".join(WORD2CLASS) + r")\b|" + PHRASE_RE.pattern, re.I)
        paras = [p for p in txt.split("\n\n") if MRK.search(p)]   # parse only paragraphs with a marker
        for doc in nlp.pipe(paras, batch_size=64):
            for sent in doc.sents:
                sw = sent.text.split()
                stext = sent.text.strip().replace("\n", " ")
                toks = [t for t in sent if t.lower_ in WORD2CLASS]
                spans = [(m.start(), m.group(0)) for m in PHRASE_RE.finditer(stext)]
                if not toks and not spans:
                    continue
                resp = is_response(sw, len(toks))
                hedged = bool(HEDGE_RE.search(stext))
                fut = bool(FUT_RE.search(stext))
                words = [t.text for t in doc]
                base = dict(speaker=r["speaker"], group=r["group"], pair=r["pair_id"], date=r["date"], venue=r["venue"],
                            doc_id=r["doc_id"], in_window=inw, response_token=resp, hedged=hedged, future=fut)
                for t in toks:
                    h, s = head_subject(t)
                    hits.append(dict(cls=WORD2CLASS[t.lower_], marker=t.lower_, **base, head=h, subject=s,
                                     sentence=stext[:400], kwic=kwic(words, t.i), LUCAS_code="", LUCAS_note=""))
                for _, ph in spans:
                    hits.append(dict(cls="phrase", marker=ph.lower(), **base, head="", subject="",
                                     sentence=stext[:400], kwic=stext[:500], LUCAS_code="", LUCAS_note=""))
    out = ROOT / "analysis" / "annotation" / "certainty_packet_DRAFT.csv"
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(hits[0].keys()))
        w.writeheader()
        w.writerows(hits)

    # ---- per-speaker table ----
    spk = sorted(ntok, key=lambda s: [m["speaker"] for m in man].index(s))
    rows = []
    for s in spk:
        H = [h for h in hits if h["speaker"] == s and h["cls"] != "phrase"]
        row = dict(speaker=s, group=next(m["group"] for m in man if m["speaker"] == s), tokens=ntok[s],
                   per10k=round(len(H) / ntok[s] * 1e4, 1))
        for c in CLASSES:
            row[c] = round(sum(h["cls"] == c for h in H) / ntok[s] * 1e4, 1)
        row["phrases"] = round(sum(h["speaker"] == s and h["cls"] == "phrase" for h in hits) / ntok[s] * 1e4, 1)
        row["response_share"] = round(sum(h["response_token"] for h in H) / max(1, len(H)), 3)
        row["hedged_share"] = round(sum(h["hedged"] for h in H) / max(1, len(H)), 3)
        row["future_share"] = round(sum(h["future"] for h in H) / max(1, len(H)), 3)
        row["top_markers"] = ", ".join(f"{m} {n}" for m, n in Counter(h["marker"] for h in H).most_common(4))
        rows.append(row)
    with open(ROOT / "analysis" / "outputs" / "certainty_by_speaker.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    # ---- reference shares (regex, same rules) + leaders by the same regex for a like-for-like comparison ----
    ref = {}
    lead = Counter()
    for r in man:
        lead.update(shares_regex((ROOT / "data" / "text" / r["speaker"] / f"{r['doc_id']}.txt").read_text(encoding="utf-8")))
    ref["tech_leaders"] = lead
    for c, mf in REF.items():
        tot = Counter()
        for r in csv.DictReader(open(ROOT / mf, encoding="utf-8")):
            if r["status"] != "ok":
                continue
            if c == "guests_techceo" and r.get("stratum") != "techceo":
                continue
            if c.startswith("ceo_") and f"ceo_{r['cls']}_ecw" != c:
                continue
            p = ROOT / "reference" / "text" / ("guests" if c == "guests_techceo" else "ceos") / f"{r['doc_id']}.txt"
            tot.update(shares_regex(p.read_text(encoding="utf-8")))
        ref[c] = tot
    refrows = []
    for c, t in ref.items():
        refrows.append(dict(corpus=c, tokens=t["tokens"], markers_per10k=round(t["markers"] / t["tokens"] * 1e4, 1),
                            **{k: round(t[k] / t["tokens"] * 1e4, 1) for k in CLASSES},
                            phrases_per10k=round(t["phrases"] / t["tokens"] * 1e4, 1),
                            response_share=round(t["response"] / t["markers"], 3),
                            hedged_share=round(t["hedged"] / t["markers"], 3),
                            future_share=round(t["future"] / t["markers"], 3),
                            non_response_per10k=round((t["markers"] - t["response"]) / t["tokens"] * 1e4, 1)))
    with open(ROOT / "analysis" / "outputs" / "certainty_reference.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(refrows[0].keys()))
        w.writeheader()
        w.writerows(refrows)

    # ---- head verbs / subjects per class ----
    heads = {c: Counter(h["head"] for h in hits if h["cls"] == c and not h["response_token"]) for c in CLASSES}
    subjs = {c: Counter(h["subject"].lower() for h in hits if h["cls"] == c and not h["response_token"] and h["subject"])
             for c in CLASSES}
    always_ngr = defaultdict(Counter)
    for h in hits:
        if h["marker"] in ("always", "never"):
            k = h["kwic"]
            pre = k.split("[[")[0].split()[-2:]
            post = k.split("]]")[1].split()[:2]
            always_ngr[h["speaker"]][" ".join(pre[-1:] + [h["marker"]] + post[:2]).lower()] += 1

    # ---- markdown ----
    md = ["# Certainty markers: close-reading packet (DRAFT)", "",
          "Built by `analysis/certainty_packet.py`. Every hit (with a ±40-word KWIC and empty `LUCAS_code` / "
          "`LUCAS_note` columns) is in `analysis/annotation/certainty_packet_DRAFT.csv`. *Head* and *subject* come "
          "from the automatic parse; check them.", "",
          "**Why this packet.** Certainty markers are the one leader-vs-reference difference that held against "
          "every CEO corpus (`results/LEADERS_VS_REFERENCE.md` §3). The question for close reading is what "
          "the certainty is attached to.", "",
          "**Suggested codes:**",
          "- `F`: forecast / the future (\"it will obviously happen\")",
          "- `T`: technology's capability or destiny",
          "- `W`: world, history or civilisation claims (\"the world has always…\")",
          "- `O`: judging others (people, institutions, rivals)",
          "- `S`: the self (own record, motives, decisions)",
          "- `V`: moral/value claims",
          "- `R`: response token or agreement with the interviewer",
          "- `D`: dead intensifier, nothing to read",
          "- `x`: misparse", "",
          "## 1. What drives the gap (per 10k tokens; same 14 words; regex count, same rules for every corpus)", "",
          "| corpus | tokens | all markers | epistemic | intensifier | totalizer | phrases | response-token share | "
          "hedged share | future share | markers excluding response tokens |",
          "|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in refrows:
        md.append(f"| {r['corpus']} | {r['tokens']:,} | {r['markers_per10k']} | {r['epistemic']} | {r['intensifier']} | "
                  f"{r['totalizer']} | {r['phrases_per10k']} | {r['response_share']:.0%} | {r['hedged_share']:.0%} | "
                  f"{r['future_share']:.0%} | {r['non_response_per10k']} |")
    md += ["", "*Response-token share* is the share of markers that stand alone as an answer (\"Absolutely.\"). "
           "*Hedged share* is the share of markers that sit in a sentence that also contains a hedge.", "",
           "## 2. By speaker (parsed)", "",
           "| speaker | group | tokens | per 10k | epistemic | intensifier | totalizer | phrases | response | hedged | "
           "future | top markers |", "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        md.append(f"| {r['speaker']} | {r['group']} | {r['tokens']:,} | {r['per10k']} | {r['epistemic']} | "
                  f"{r['intensifier']} | {r['totalizer']} | {r['phrases']} | {r['response_share']:.0%} | "
                  f"{r['hedged_share']:.0%} | {r['future_share']:.0%} | {r['top_markers']} |")
    md += ["", "## 3. What the markers attach to (non-response hits; parser heads and subjects)", ""]
    for c in CLASSES:
        md.append(f"- **{c}**: heads: " + ", ".join(f"{k} {v}" for k, v in heads[c].most_common(12)) +
                  ". Subjects: " + ", ".join(f"*{k}* {v}" for k, v in subjs[c].most_common(10)) + ".")
    md += ["", "### *always* / *never* frames (word before + marker + two after; top 6 per speaker)", ""]
    for s in spk:
        md.append(f"- **{s}**: " + "; ".join(f"\"{k}\" {v}" for k, v in always_ngr[s].most_common(6)))
    md += ["", "## 4. Reading sample (stratified, non-response hits; in-window documents first)", "",
           "Per speaker: 3 epistemic, 2 intensifier, 3 totalizer, 1 phrase, and up to 2 *hedged* epistemic hits "
           "(certainty and hedge in the same sentence). The sentence is cut at 60 words.", ""]
    for s in spk:
        md.append(f"### {s}")
        pool = [h for h in hits if h["speaker"] == s and not h["response_token"]]
        pick = []
        for c, k in (("epistemic", 3), ("intensifier", 2), ("totalizer", 3), ("phrase", 1)):
            cand = [h for h in pool if h["cls"] == c]
            cand.sort(key=lambda h: (not h["in_window"], random.random()))
            pick += [(c, h) for h in cand[:k]]
        hed = [h for h in pool if h["cls"] == "epistemic" and h["hedged"] and h not in [p for _, p in pick]]
        random.shuffle(hed)
        pick += [("epistemic+hedge", h) for h in hed[:2]]
        for lab, h in pick:
            sw = h["sentence"].split()
            sent = " ".join(sw[:60]) + (" …" if len(sw) > 60 else "")
            sent = re.sub(rf"\b({re.escape(h['marker'])})\b", r"**\1**", sent, count=1, flags=re.I)
            md.append(f"- `{lab}` ({h['date'][:4]}, {h['venue'][:40]}): head *{h['head'] or '–'}*, "
                      f"subject *{h['subject'] or '–'}*  \n  {sent}")
        md.append("")
    (ROOT / "results" / "CERTAINTY_PACKET.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(len(hits), "hits")
    for r in refrows:
        print(r)
    for r in rows:
        print(r)


if __name__ == "__main__":
    main()
