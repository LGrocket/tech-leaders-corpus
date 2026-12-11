"""Tech vs non-tech business leaders, compared WITHIN one format (EXPLORATORY).

Podcast side: show-stratified (Ferriss, Decoder, Conversations with Tyler, Lex Fridman). For each show:
tech-leader mean rate minus non-tech-leader mean rate, with the SPEAKER as unit (a speaker's documents pooled).
Pooled estimate: shows weighted by the smaller cell's speaker count. Stage side (replication): Economic Club of
Washington tech vs non-tech CEOs (one interviewer). 95% intervals: bootstrap over speakers within each cell.

Inputs: reference/leaders_manifest.csv (+ reference/text/leaders), same-show guests already in reference/guests,
roster episodes on these shows (data/), ECW CEOs. Per-document lemma counts come from the shared cache
(leaders_vs_reference.count_docs); parse-based counts are cached in reference/cache/fm_parse.pkl.
Outputs: reference/outputs/format_matched/*.csv
"""
import csv
import pickle
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
import spacy

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "reference"))
sys.path.insert(0, str(ROOT / "analysis"))
import leaders_vs_reference as L  # noqa: E402
import narcissism_tests as N  # noqa: E402
from agency_packet import HUMAN, MACHINE, MANAGE, WORK  # noqa: E402
from ceo_classes import ECW  # noqa: E402

OUT = ROOT / "reference" / "outputs" / "format_matched"
PCACHE = ROOT / "reference" / "cache" / "fm_parse.pkl"
SHOWS = ["Ferriss", "Decoder", "CWT", "Lex"]

# same-show guests already collected (reference/guests): doc_id -> (show, cls, speaker)
GUESTS = {
    "cwt_ray-dalio": ("CWT", "nontech", "Ray Dalio"), "cwt_david-rubenstein": ("CWT", "nontech", "David Rubenstein"),
    "cwt_cliff-asness": ("CWT", "nontech", "Cliff Asness"), "lex_bill-ackman": ("Lex", "nontech", "Bill Ackman"),
    "cwt_patrick-collison": ("CWT", "tech", "Patrick Collison"), "cwt_brian-armstrong": ("CWT", "tech", "Brian Armstrong"),
    "cwt_reid-hoffman": ("CWT", "tech", "Reid Hoffman"), "cwt_balaji-srinivasan": ("CWT", "tech", "Balaji Srinivasan"),
    "cwt_paul-graham": ("CWT", "tech", "Paul Graham"), "cwt_michael-moritz": ("CWT", "tech", "Michael Moritz"),
    "cwt_daniel-gross": ("CWT", "tech", "Daniel Gross"),
    "lex_mark-zuckerberg-3": ("Lex", "tech", "Mark Zuckerberg"), "lex_jeff-bezos": ("Lex", "tech", "Jeff Bezos"),
    "lex_sundar-pichai": ("Lex", "tech", "Sundar Pichai"), "lex_demis-hassabis-2": ("Lex", "tech", "Demis Hassabis"),
    "lex_aravind-srinivas": ("Lex", "tech", "Aravind Srinivas"), "lex_jensen-huang": ("Lex", "tech", "Jensen Huang"),
}
# roster episodes on these shows (tech side; the roster speakers are tech leaders)
ROSTER = {
    "andreessen_ferriss163": "Ferriss", "moskovitz_ferriss686": "Ferriss",
    "nadella_decoder2021": "Decoder", "nadella_decoder2023": "Decoder",
    "altman_cwt061": "CWT", "altman_cwt259": "CWT", "andreessen_cwt152": "CWT", "andreessen_cwt206": "CWT",
    "thiel_cwt001": "CWT", "thiel_cwt210": "CWT",
    "altman_sj_lex367_thirdparty": "Lex", "altman_lex419": "Lex", "amodei_lex452": "Lex",
}

FEMALE = {"woman", "women", "wife", "mother", "mom", "daughter", "sister", "girl", "girlfriend", "grandmother",
          "grandma", "aunt", "female", "lady", "she", "her", "hers", "herself"}
TOTAL = {"always", "never", "everything", "nothing"}
ANX = N.LEM["anxiety"]

# measure -> (label, family, kind). kind "rate" = per 10k tokens; "share" = numerator/denominator %
MEASURES = {
    "limbs_torso": ("limbs/torso words", "body", "rate"),
    "inner_body": ("inner body (blood, bone, muscle, breath…)", "body", "rate"),
    "skin": ("skin/flesh/finger/palm", "body", "rate"),
    "face": ("face/eyes/mouth", "body", "rate"),
    "touch": ("touch verbs", "body", "rate"),
    "hedges": ("hedges", "stance", "rate"),
    "certainty": ("certainty markers", "stance", "rate"),
    "totalisers": ("totalisers (always/never/everything/nothing)", "stance", "rate"),
    "i": ("I", "pronouns", "rate"),
    "we": ("we", "pronouns", "rate"),
    "they": ("they", "pronouns", "rate"),
    "people": ("people", "pronouns", "rate"),
    "others_minds": ("others' inner states (3rd-person share of mental-state subjects)", "others", "share"),
    "human": ("human/humanity", "lexical", "rate"),
    "family": ("family words", "lexical", "rate"),
    "female": ("female referents (incl. she/her)", "lexical", "rate"),
    "money": ("money words", "lexical", "rate"),
    "death": ("death words", "lexical", "rate"),
    "emotion": ("emotion words", "lexical", "rate"),
    "anxiety": ("anxiety words", "lexical", "rate"),
    "past_share": ("past-tense share of finite verbs", "tense", "share"),
    "future": ("future markers", "tense", "rate"),
    "machine_work": ("machine as subject of a work verb", "agency", "rate"),
    "people_managed": ("people as object of a managerial verb", "agency", "rate"),
}


def ecw_speaker(doc_id):
    slug = doc_id.removeprefix("ecw_")
    cls, sur, co = ECW.get(slug, ("", slug, ""))
    return f"{sur.title()} ({co})"


def docs_table():
    """(corpus, doc_id) -> dict(show, cls, speaker, roster)"""
    t = {}
    for r in csv.DictReader(open(ROOT / "reference" / "leaders_manifest.csv", encoding="utf-8")):
        if r["status"] == "ok":
            t[("leaders_ref", r["doc_id"])] = dict(show=r["show"], cls=r["cls"], speaker=r["speaker"], roster="")
    gstat = {r["doc_id"]: r for r in csv.DictReader(open(ROOT / "reference" / "guests_manifest.csv", encoding="utf-8"))}
    for d, (show, cls, spk) in GUESTS.items():
        if gstat.get(d, {}).get("status") == "ok":
            t[(f"guests_{gstat[d]['stratum']}", d)] = dict(show=show, cls=cls, speaker=spk, roster="")
    for d, show in ROSTER.items():
        t[("tech_leaders", d)] = dict(show=show, cls="tech", speaker=d.split("_")[0], roster=d.split("_")[0])
    for r in csv.DictReader(open(ROOT / "reference" / "ceos_manifest.csv", encoding="utf-8")):
        if r["status"] == "ok":
            t[(f"ceo_{r['cls']}_ecw", r["doc_id"])] = dict(show="ECW", cls=r["cls"], speaker=ecw_speaker(r["doc_id"]),
                                                          roster="")
    return t


def parse_counts(docs):
    """Parse only trigger sentences: mental-state subjects, machine-subject work verbs, managed people."""
    cache = pickle.load(open(PCACHE, "rb")) if PCACHE.exists() else {}
    todo = [d for d in docs if (d[0], d[2]) not in cache]
    if todo:
        nlp = spacy.load("en_core_web_sm", disable=["ner"])
        trig = re.compile(r"\b(" + "|".join(sorted(MACHINE | HUMAN | {m + "s" for m in MACHINE | HUMAN})) + r")\b", re.I)
        for i, (corpus, spk, doc_id, text) in enumerate(todo):
            c = Counter()
            t = text.replace("’", "'")
            sents = [s for s in N.SENT_SPLIT.split(t) if len(s.split()) <= 80]
            sm = [s for s in sents if N.MENTAL_RE.search(s)]
            for sp in nlp.pipe(sm, batch_size=64):
                for tok in sp:
                    if tok.pos_ in ("VERB", "AUX") and tok.lemma_.lower() in N.LEM["mental_states"]:
                        p = N.subj_person(tok)
                        if p:
                            c[f"mental_{p}"] += 1
            sa = [s for s in sents if trig.search(s)]
            for sp in nlp.pipe(sa, batch_size=64):
                for tok in sp:
                    lem = tok.lemma_.lower()
                    if tok.dep_ in ("nsubj",) and lem in MACHINE and tok.head.lemma_.lower() in WORK:
                        c["machine_work"] += 1
                    if tok.dep_ in ("dobj",) and lem in HUMAN and tok.head.lemma_.lower() in MANAGE:
                        c["people_managed"] += 1
            cache[(corpus, doc_id)] = c
            if i % 40 == 39:
                pickle.dump(cache, open(PCACHE, "wb"))
                print(f"  parsed {i + 1}/{len(todo)}")
        pickle.dump(cache, open(PCACHE, "wb"))
    return cache


def doc_counts(d, pc):
    lem, low = d["lem"], d["low"]
    S = L.SETS
    c = dict(
        n=d["n"],
        limbs_torso=L.measure(d, "body:limbs/torso"),
        inner_body=L.measure(d, "body:inner (blood/bone/muscle/breath/sweat)"),
        skin=L.measure(d, "body:skin/flesh/finger/palm"),
        face=L.measure(d, "body:face/eyes/mouth"),
        touch=L.measure(d, "touch verbs (touch/hold/grab/hug/kiss/squeeze/hug…)"),
        hedges=L.measure(d, "hedges"), certainty=L.measure(d, "certainty"),
        totalisers=sum(lem.get(w, 0) for w in TOTAL),
        i=L.measure(d, "pron: I"), we=L.measure(d, "pron: we"), they=L.measure(d, "pron: they"),
        people=L.measure(d, "noun: people"), human=L.measure(d, "noun: human/humanity"),
        family=L.measure(d, "kin: family words"), money=L.measure(d, "money"), death=L.measure(d, "death words"),
        emotion=L.measure(d, "emotion words"),
        female=sum(lem.get(w, 0) for w in FEMALE if w not in ("she", "her", "hers", "herself"))
        + sum(low.get(w, 0) for w in ("she", "her", "hers", "herself")),
        anxiety=sum(lem.get(w, 0) for w in ANX),
        past=d["past"], finite=d["past"] + d["pres"], future=d["fut"],
        mental_third=pc.get("mental_third", 0), mental_13=pc.get("mental_third", 0) + pc.get("mental_first", 0),
        machine_work=pc.get("machine_work", 0), people_managed=pc.get("people_managed", 0),
    )
    del S
    return c


NUMDEN = {"others_minds": ("mental_third", "mental_13", 100), "past_share": ("past", "finite", 100)}


def speaker_matrix(rows):
    """rows: list of (speaker, counts) -> (speakers, numerators dict of arrays, denominators)."""
    agg = defaultdict(Counter)
    for spk, c in rows:
        agg[spk].update(c)
    spk = sorted(agg)
    return spk, {k: np.array([agg[s][k] for s in spk], float) for k in agg[spk[0]]} if spk else {}


def rates(mat, m):
    if m in NUMDEN:
        a, b, sc = NUMDEN[m]
        num, den = mat[a], mat[b]
    else:
        num, den, sc = mat[m], mat["n"], 1e4
    with np.errstate(invalid="ignore", divide="ignore"):
        r = num / den * sc
    return r


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    table = docs_table()
    docs_all = [d for d in L.load_corpora() if (d[0], d[2]) in table]
    want = set(table)
    have = {(d[0], d[2]) for d in docs_all}
    missing = want - have
    if missing:
        print("WARNING missing docs:", sorted(missing)[:10])
    counts = {(r["corpus"], r["doc_id"]): r for r in L.count_docs() if (r["corpus"], r["doc_id"]) in want}
    pcache = parse_counts(docs_all)
    cells = defaultdict(list)  # (show, cls) -> [(speaker, counts)]
    per_doc = []
    for key, meta in table.items():
        if key not in counts:
            continue
        c = doc_counts(counts[key], pcache.get(key, Counter()))
        cells[(meta["show"], meta["cls"])].append((meta["speaker"], c))
        per_doc.append(dict(corpus=key[0], doc_id=key[1], **meta, tokens=c["n"]))
    with open(OUT / "docs.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(per_doc[0]))
        w.writeheader()
        w.writerows(sorted(per_doc, key=lambda r: (r["show"], r["cls"], r["speaker"])))
    mats = {k: speaker_matrix(v) for k, v in cells.items()}
    sizes = [dict(show=s, cls=c, speakers=len(mats[(s, c)][0]), docs=len(cells[(s, c)]),
                  tokens=int(mats[(s, c)][1]["n"].sum())) for s in SHOWS + ["ECW"] for c in ("tech", "nontech")
             if (s, c) in mats]
    with open(OUT / "cell_sizes.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(sizes[0]))
        w.writeheader()
        w.writerows(sizes)
    for s in sizes:
        print(s)

    rng = np.random.default_rng(7)
    B = 2000
    res = []
    for m, (label, fam, kind) in MEASURES.items():
        row = dict(measure=m, label=label, family=fam)
        boots_pooled = np.zeros(B)
        wsum = 0.0
        show_signs = []
        for s in SHOWS + ["ECW"]:
            if (s, "tech") not in mats or (s, "nontech") not in mats:
                continue
            rt = rates(mats[(s, "tech")][1], m)
            rn = rates(mats[(s, "nontech")][1], m)
            rt, rn = rt[~np.isnan(rt)], rn[~np.isnan(rn)]
            if len(rt) < 2 or len(rn) < 2:
                continue
            diff = rt.mean() - rn.mean()
            bt = rt[rng.integers(0, len(rt), (B, len(rt)))].mean(1)
            bn = rn[rng.integers(0, len(rn), (B, len(rn)))].mean(1)
            bd = bt - bn
            row[f"{s}_tech"] = round(rt.mean(), 2)
            row[f"{s}_nontech"] = round(rn.mean(), 2)
            row[f"{s}_diff"] = round(diff, 2)
            row[f"{s}_lo"], row[f"{s}_hi"] = (round(float(x), 2) for x in np.percentile(bd, [2.5, 97.5]))
            if s != "ECW":
                wgt = min(len(rt), len(rn))
                boots_pooled += wgt * bd
                wsum += wgt
                row.setdefault("pooled_diff", 0.0)
                row["pooled_diff"] += wgt * diff
                show_signs.append(np.sign(diff))
        if wsum:
            row["pooled_diff"] = round(row["pooled_diff"] / wsum, 2)
            lo, hi = np.percentile(boots_pooled / wsum, [2.5, 97.5])
            row["pooled_lo"], row["pooled_hi"] = round(float(lo), 2), round(float(hi), 2)
            row["shows_same_sign"] = f"{sum(1 for x in show_signs if x == np.sign(row['pooled_diff']))}/{len(show_signs)}"
            pooled_sig = lo > 0 or hi < 0
            ecw = row.get("ECW_diff")
            ecw_sig = "ECW_lo" in row and (row["ECW_lo"] > 0 or row["ECW_hi"] < 0)
            same = ecw is not None and np.sign(ecw) == np.sign(row["pooled_diff"])
            row["replicates"] = ("both formats (both intervals exclude 0)" if pooled_sig and same and ecw_sig else
                                 "podcast interval excludes 0; ECW same sign" if pooled_sig and same else
                                 "podcast only (ECW opposite sign)" if pooled_sig else
                                 "ECW only" if ecw_sig else "no")
        res.append(row)
    keys = ["measure", "label", "family", "pooled_diff", "pooled_lo", "pooled_hi", "shows_same_sign", "replicates"]
    keys += [f"{s}_{x}" for s in SHOWS + ["ECW"] for x in ("tech", "nontech", "diff", "lo", "hi")]
    with open(OUT / "contrasts.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=keys, extrasaction="ignore")
        w.writeheader()
        w.writerows(res)

    # roster speakers: where do they fall among tech and non-tech speakers on the same show?
    rr = []
    for s in SHOWS:
        if (s, "tech") not in cells:
            continue
        roster_spk = {meta["speaker"] for k, meta in table.items() if meta["roster"] and meta["show"] == s}
        spk_t, mt = mats[(s, "tech")]
        spk_n, mn = mats.get((s, "nontech"), ([], {}))
        for m in MEASURES:
            rt = rates(mt, m)
            rn = rates(mn, m) if spk_n else np.array([])
            for i, sp in enumerate(spk_t):
                if sp in roster_spk:
                    others = np.concatenate([np.delete(rt, i), rn])
                    others = others[~np.isnan(others)]
                    rr.append(dict(show=s, speaker=sp, measure=m, rate=round(float(rt[i]), 2),
                                   tech_mean_others=round(float(np.nanmean(np.delete(rt, i))), 2),
                                   nontech_mean=round(float(np.nanmean(rn)), 2) if len(rn) else "",
                                   pct_rank_all=round(float((others < rt[i]).mean() * 100), 0) if len(others) else ""))
    with open(OUT / "roster_positions.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rr[0]))
        w.writeheader()
        w.writerows(rr)
    # sensitivity: drop roster docs from the tech side
    print("done:", len(res), "measures")


if __name__ == "__main__":
    main()
