"""Close-reading packet (DRAFT): Peter Thiel, with Sam Altman alongside for comparison. EXPLORATORY.

Parts:
  A. Profile: Thiel and Altman against the other 8 leaders and the role-matched baselines (from reference caches).
  B. Similarity: which leader is each speaker's nearest neighbour?
       (1) style profile: z-scored rates on the measures of reference/leaders_vs_reference.py, Pearson r
       (2) vocabulary: cosine of tf-idf-weighted lemma frequencies (alphabetic lemmas, freq >= 5 overall)
     plus words over-represented in BOTH Thiel and Altman relative to the other 8 (weighted log-odds, each vs rest).
  C. Theme families (regex over the speaker texts), rates per 10k and every hit for Thiel and Altman:
       sacred_apocalyptic, death_longevity, stagnation_future, mass_scapegoat, sex_body, women (from female packet)
  D. Thiel's *always*: frames, classified by the words around it (self-habit / existential 'there's always' /
     constancy 'has always been' / evaluative 'it's always hard' / other), with a sample of each.
  E. Certainty + hedge in one sentence (from analysis/annotation/certainty_packet_DRAFT.csv), sampled.
Outputs: analysis/annotation/thiel_packet_DRAFT.csv (every C hit), results/THIEL_PACKET.md
"""
import csv
import math
import pickle
import random
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "reference"))
from leaders_vs_reference import SETS, measure  # noqa: E402

rng = random.Random(21)
FAM = {
    "sacred_apocalyptic": r"\b(antichrists?|katechon|armageddon|apocalyp\w*|god|gods|biblical|bible|christian\w*|devil|satan\w*|"
                          r"heaven|hell|salvation|eschatolog\w*|messiah\w*|theolog\w*|religio\w*|sacred|divine|jesus|christ)\b",
    "death_longevity": r"\b(death|deaths|die|dies|died|dying|dead|mortal\w*|immortal\w*|life extension|aging|ageing|longevity|"
                       r"cryonic\w*|lifespan|cure (for )?(cancer|aging|death))\b",
    "stagnation_future": r"\b(stagnat\w*|utopia\w*|dystopia\w*|science fiction|indefinite\w*|definite (optimism|pessimism|plan\w*)|"
                         r"nothing (is )?happening|progress)\b",
    "mass_scapegoat": r"\b(mobs?|crowds?|mimetic\w*|scapegoat\w*|girard\w*|herd\w*|conformi\w*|totalitarian\w*|one-world|"
                      r"witch\w*|violence|violent)\b",
    "sex_body": r"\b(sex|sexual\w*|gay|homosexual\w*|bodies|body|flesh|desire\w*|erotic\w*|celibac\w*|marriage)\b",
}
FRE = {k: re.compile(v, re.I) for k, v in FAM.items()}
HEDGE_RE = re.compile(r"\b(maybe|perhaps|probably|possibly|somewhat|sort of|kind of|i think|i guess|i suspect|might|"
                      r"seems?|arguably|roughly|fairly|i don'?t know|i'?m not sure)\b", re.I)


def load():
    man = list(csv.DictReader(open(ROOT / "data" / "manifest.csv", encoding="utf-8")))
    docs = defaultdict(list)
    for r in man:
        t = (ROOT / "data" / "text" / r["speaker"] / f"{r['doc_id']}.txt").read_text(encoding="utf-8")
        docs[r["speaker"]].append((r, t))
    return docs


def sentences(t):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+|\n+", t) if s.strip()]


def cut(s, n=55):
    w = s.split()
    return " ".join(w[:n]) + (" …" if len(w) > n else "")


def profile_similarity():
    D = pickle.load(open(ROOT / "reference" / "cache" / "lvr_counts.pkl", "rb"))
    sp = defaultdict(list)
    for d in D:
        if d["corpus"] == "tech_leaders":
            sp[d["speaker"]].append(d)
    names = [n for n in SETS if not n.startswith("body:limbs")]  # limbs measure is ~90% adverb 'back'
    S = sorted(sp)
    X = np.array([[sum(measure(d, n) for d in sp[s]) / sum(d["n"] for d in sp[s]) * 1e4 for n in names] for s in S])
    Z = (X - X.mean(0)) / np.where(X.std(0) > 0, X.std(0), 1)
    R = np.corrcoef(Z)
    # vocabulary
    lem = {s: sum((d["lem"] for d in sp[s]), Counter()) for s in S}
    tot = sum(lem.values(), Counter())
    vocab = [w for w, c in tot.items() if c >= 5 and len(w) > 1]
    df = {w: sum(1 for s in S if lem[s][w]) for w in vocab}
    V = np.array([[lem[s][w] / sum(lem[s].values()) * math.log(len(S) / df[w] + 1) for w in vocab] for s in S])
    V = V / np.linalg.norm(V, axis=1, keepdims=True)
    C = V @ V.T
    # shared over-represented words (each vs the other 8)
    def zvs(s, rest):
        ref = sum((lem[r] for r in rest), Counter())
        N1, N2 = sum(lem[s].values()), sum(ref.values())
        out = {}
        for w in vocab:
            a = 0.01 * (lem[s][w] + ref[w]) + 0.01
            y1, y2 = lem[s][w], ref[w]
            d = math.log((y1 + a) / (N1 - y1 + a)) - math.log((y2 + a) / (N2 - y2 + a))
            out[w] = d / math.sqrt(1 / (y1 + a) + 1 / (y2 + a))
        return out
    others = [s for s in S if s not in ("thiel", "altman")]
    zt, za = zvs("thiel", others), zvs("altman", others)
    shared = sorted([w for w in vocab if zt[w] > 2 and za[w] > 2 and lem["thiel"][w] >= 8 and lem["altman"][w] >= 8],
                    key=lambda w: -min(zt[w], za[w]))
    # extremes shared: measures where both are in the top 3 or bottom 3 of 10
    rank = X.argsort(0).argsort(0)
    ti, ai = S.index("thiel"), S.index("altman")
    both_hi = [names[j] for j in range(len(names)) if rank[ti, j] >= 7 and rank[ai, j] >= 7]
    both_lo = [names[j] for j in range(len(names)) if rank[ti, j] <= 2 and rank[ai, j] <= 2]
    opposite = [(names[j], X[ti, j], X[ai, j]) for j in range(len(names))
                if (rank[ti, j] >= 7 and rank[ai, j] <= 2) or (rank[ti, j] <= 2 and rank[ai, j] >= 7)]
    return S, R, C, shared, both_hi, both_lo, opposite, X, names, zt, za


def always_frames(texts):
    fr = Counter()
    ex = defaultdict(list)
    for r, t in texts:
        for s in sentences(t):
            for m in re.finditer(r"\balways\b", s, re.I):
                pre = s[:m.start()].lower().split()[-3:]
                post = s[m.end():].lower().split()[:3]
                p1 = pre[-1] if pre else ""
                if p1 in ("i", "i'm", "i’m", "i've", "i’ve", "i'd", "i’d") or (len(pre) > 1 and pre[-2] == "i"):
                    k = "self-habit (I always…)"
                elif re.match(r"(there'?s|there’s|there|it'?s|it’s)$", p1) and post[:1] and post[0] in ("a", "an", "the", "this", "some", "been"):
                    k = "existential (there's always a…)"
                elif p1 in ("has", "have", "had", "'ve", "’ve") or (post[:1] == ["been"]):
                    k = "constancy (has always been…)"
                elif re.match(r"(it'?s|it’s|that'?s|that’s|is|was)$", p1) and post[:1] and post[0] in (
                        "hard", "easy", "tempting", "difficult", "nuanced", "dangerous", "good", "bad", "tricky", "worth", "very", "quite", "going"):
                    k = "evaluative (it's always hard to…)"
                else:
                    k = "other"
                fr[k] += 1
                ex[k].append((r, s))
    return fr, ex


def main():
    docs = load()
    ntok = {s: sum(len(t.split()) for _, t in v) for s, v in docs.items()}
    # ---- C: theme families
    hits = []
    for s, v in docs.items():
        for r, t in v:
            for sent in sentences(t):
                for k, rx in FRE.items():
                    for m in rx.finditer(sent):
                        hits.append(dict(speaker=s, family=k, match=m.group(0).lower(), date=r["date"], venue=r["venue"],
                                         doc_id=r["doc_id"], sentence=sent[:600], LUCAS_code="", LUCAS_note=""))
    fam_rate = {k: {s: sum(h["family"] == k and h["speaker"] == s for h in hits) / ntok[s] * 1e4 for s in docs} for k in FAM}
    with open(ROOT / "analysis" / "annotation" / "thiel_packet_DRAFT.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(hits[0]))
        w.writeheader()
        w.writerows([h for h in hits if h["speaker"] in ("thiel", "altman")])
    fem = [r for r in csv.DictReader(open(ROOT / "analysis" / "annotation" / "female_packet_DRAFT.csv", encoding="utf-8"))]
    cert = [r for r in csv.DictReader(open(ROOT / "analysis" / "annotation" / "certainty_packet_DRAFT.csv", encoding="utf-8"))]

    S, R, C, shared, both_hi, both_lo, opposite, X, names, zt, za = profile_similarity()
    fr_t, ex_t = always_frames(docs["thiel"])
    fr_a, ex_a = always_frames(docs["altman"])

    md = ["# Peter Thiel: close-reading packet, with Sam Altman alongside (DRAFT)", "",
          "Built by `analysis/thiel_packet.py`. Every theme hit for Thiel and Altman (with an empty `LUCAS_code` / "
          "`LUCAS_note` column) is in `analysis/annotation/thiel_packet_DRAFT.csv`.",
          f"Corpus: Thiel {ntok['thiel']:,} words in {len(docs['thiel'])} interviews; "
          f"Altman {ntok['altman']:,} words in {len(docs['altman'])}.",
          "Everything here is exploratory. Its job is to point to passages.", "",
          "## A. Thiel's profile (per 10k words; role-matched baseline = 10 same-show investors)", "",
          "- **Certainty:** 65.5, against 36.5 for investors [CI 29.7–49.1]. The highest of the ten.",
          "- **Hedges:** 154.7, against 75.2. Twice anyone else.",
          "- **Certainty and hedge in the same sentence:** 33% of his certainty markers, the most of the ten.",
          "- **Totalisers** (*always/never/everything/nothing*): 51 (*always* 342 times), against 19–22 for every CEO/investor baseline.",
          "- **Pronouns:** \"I\" 224 and \"they\" 75, both below investors (322, 149). \"people\" 68.",
          "- **Money:** 19, against 66 for investors.",
          "- **Women:** almost all political antagonists (see §C, women).", "",
          "## B. Is Thiel like Altman?", "",
          "### Nearest neighbours among the ten", "",
          "| speaker | closest in style profile (r) | closest in vocabulary (cosine) |", "|---|---|---|"]
    for s in ("thiel", "altman"):
        i = S.index(s)
        o = [j for j in np.argsort(-R[i]) if j != i][:3]
        c = [j for j in np.argsort(-C[i]) if j != i][:3]
        md.append(f"| {s} | " + ", ".join(f"{S[j]} {R[i, j]:.2f}" for j in o) + " | " +
                  ", ".join(f"{S[j]} {C[i, j]:.2f}" for j in c) + " |")
    ti, ai = S.index("thiel"), S.index("altman")
    md += ["", f"Thiel–Altman: style r = {R[ti, ai]:.2f}, vocabulary cosine = {C[ti, ai]:.2f}. "
           f"Thiel's style r with the other 8 ranges {min(R[ti, j] for j in range(len(S)) if j not in (ti,)):.2f} to "
           f"{max(R[ti, j] for j in range(len(S)) if j != ti):.2f}.", "",
           "**Both in the top 3 of 10:** " + (", ".join(both_hi) or "none") + ".",
           "**Both in the bottom 3:** " + (", ".join(both_lo) or "none") + ".",
           "**Opposite extremes** (Thiel vs Altman): " + ("; ".join(f"{n} ({a:.1f} vs {b:.1f})" for n, a, b in opposite) or "none") + ".", "",
           "**Words over-represented in both** (each against the other 8 leaders; z > 2 for both, ≥ 8 uses each): " +
           ", ".join(f"*{w}* ({zt[w]:.1f}/{za[w]:.1f})" for w in shared[:40]) + ".", "",
           "### Theme families (per 10k words)", "", "| family | thiel | altman | other 8 (range) |", "|---|---|---|---|"]
    for k in FAM:
        o = [fam_rate[k][s] for s in docs if s not in ("thiel", "altman")]
        md.append(f"| {k} | {fam_rate[k]['thiel']:.1f} | {fam_rate[k]['altman']:.1f} | {min(o):.1f}–{max(o):.1f} |")
    md += ["", "### *always* frames", "", "| frame | thiel | altman |", "|---|---|---|"]
    for k in sorted(set(fr_t) | set(fr_a), key=lambda k: -fr_t[k]):
        md.append(f"| {k} | {fr_t[k]} ({fr_t[k] / ntok['thiel'] * 1e4:.1f}/10k) | {fr_a[k]} ({fr_a[k] / ntok['altman'] * 1e4:.1f}/10k) |")
    md += ["", "## C. Theme passages", "",
           "Thiel: up to 14 per family, spread across interviews. Altman: up to 6. Sentences are cut at 55 words.", ""]
    for k in FAM:
        md.append(f"### {k}")
        for s, n in (("thiel", 14), ("altman", 6)):
            pool = [h for h in hits if h["speaker"] == s and h["family"] == k]
            seen, pick = set(), []
            rng.shuffle(pool)
            for h in sorted(pool, key=lambda h: h["doc_id"] in seen):
                if len(pick) >= n:
                    break
                if h["sentence"] in [p["sentence"] for p in pick]:
                    continue
                pick.append(h)
                seen.add(h["doc_id"])
            md.append(f"**{s}** ({len(pool)} hits; matches: " +
                      ", ".join(f"{m} {c}" for m, c in Counter(h['match'] for h in pool).most_common(8)) + ")")
            for h in sorted(pick, key=lambda h: h["date"]):
                sent = re.sub(rf"\b({re.escape(h['match'])})\b", r"**\1**", cut(h["sentence"]), count=1, flags=re.I)
                md.append(f"- ({h['date'][:4]}, {h['venue'][:38]}) {sent}")
            md.append("")
    md.append("### women (from `female_packet_DRAFT.csv`: Thiel all named or generic women; Altman all)")
    for s in ("thiel", "altman"):
        F = [r for r in fem if r["speaker"] == s and r["sentence"]]
        uniq = list(dict.fromkeys(r["sentence"] for r in F))
        md.append(f"**{s}** ({len(F)} female referents, {len(uniq)} sentences)")
        md += [f"- {cut(x, 45)}" for x in uniq[:30]]
        md.append("")
    md += ["## D. Thiel's *always*: a sample per frame", ""]
    for k in sorted(ex_t, key=lambda k: -fr_t[k]):
        md.append(f"**{k}** ({fr_t[k]})")
        smp = rng.sample(ex_t[k], min(6, len(ex_t[k])))
        md += [f"- ({r['date'][:4]}) " + re.sub(r"\b(always)\b", r"**\1**", cut(s_, 45), count=1, flags=re.I) for r, s_ in smp]
        md.append("")
    md += ["## E. Certainty and hedge in one sentence", ""]
    for s, n in (("thiel", 16), ("altman", 8)):
        P = [r for r in cert if r["speaker"] == s and r["hedged"] == "True" and r["response_token"] == "False"
             and r["cls"] in ("epistemic", "intensifier", "totalizer")]
        uniq = list({r["sentence"]: r for r in P}.values())
        md.append(f"**{s}** ({len(P)} hedged certainty markers)")
        for r in rng.sample(uniq, min(n, len(uniq))):
            sent = re.sub(rf"\b({re.escape(r['marker'])})\b", r"**\1**", cut(r["sentence"], 50), count=1, flags=re.I)
            sent = HEDGE_RE.sub(lambda m: f"_{m.group(0)}_", sent)
            md.append(f"- ({r['date'][:4]}) {sent}")
        md.append("")
    md += ["Suggested codes for the CSV: `A` apocalyptic/eschatological · `M` mortality as a problem to solve · "
           "`S` stagnation/no future · `G` Girardian mob/scapegoat · `W` woman as threat (red) · `W+` woman idealised (white) · "
           "`B` body · `X` sex/sexuality · `D` dead or topical use, not worth reading."]
    (ROOT / "results" / "THIEL_PACKET.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("hits", len(hits))
    print("thiel nn", [(S[j], round(R[ti, j], 2)) for j in np.argsort(-R[ti])][:4])
    print("altman nn", [(S[j], round(R[ai, j], 2)) for j in np.argsort(-R[ai])][:4])
    print("vocab thiel", [(S[j], round(C[ti, j], 3)) for j in np.argsort(-C[ti])][:4])
    print("vocab altman", [(S[j], round(C[ai, j], 3)) for j in np.argsort(-C[ai])][:4])
    print("both hi", both_hi, "both lo", both_lo, "opp", opposite)
    print("shared", shared[:40])
    for k in FAM:
        print(k, {s: round(v, 1) for s, v in fam_rate[k].items()})
    print(fr_t, fr_a)


if __name__ == "__main__":
    main()
