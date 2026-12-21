"""Narcissism markers: psychoanalytic and empirical predictions tested on the interview corpus (DRAFT, exploratory).

Plan: /root/.claude/plans (approved 2026-12-11); summary in results/NARCISSISM_TESTS.md.
Lexicons: analysis/lexicons/narcissism_DRAFT.yaml (Lucas prunes; GloVe candidates listed, not counted).

Every marker goes through four axes:
  A  role       all 10 leaders pooled vs reference corpora (same-show tech CEOs / investors / tech-topic / non-tech
                guests, ECW tech and non-tech CEOs, NPR, CNN)
  B  group      gay vs comparison within the 5 matched pairs (era-window primary, all dates as robustness);
                exact sign-flip test over 2^5 label swaps (min p = .0625): descriptive
  C  individual each leader vs his role baseline (investors -> same-show investors; others -> same-show tech CEOs)
  D  industry   ECW tech vs non-tech CEOs (one interviewer, same stage)
Rates are per 10k tokens; ratio measures are percentages of their own denominator. Intervals: 1,000 bootstrap
resamples of documents. Parse-based markers (mental-state subjects, agentive world-change, twin names) and the
exchange-based markers (shift/support, corrections) are computed for leaders, same-show guests and ECW only.

Outputs: analysis/outputs/narcissism/*.csv, analysis/annotation/narcissism_packet_DRAFT.csv,
         analysis/outputs/narcissism/precision_sample.csv (for the hand check), tables.json
"""
import csv
import json
import random
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
import spacy
import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "reference"))
sys.path.insert(0, str(ROOT / "analysis"))
import leaders_vs_reference as L  # noqa: E402
from thiel_packet import FAM  # noqa: E402

OUT = ROOT / "analysis" / "outputs" / "narcissism"
OUT.mkdir(parents=True, exist_ok=True)
ANN = ROOT / "analysis" / "annotation"
LEX = yaml.safe_load(open(ROOT / "analysis" / "lexicons" / "narcissism_DRAFT.yaml"))
LEM = {k: set(v) for k, v in LEX["lemma"].items()}
RX = {k: re.compile("|".join(f"(?:{p})" for p in v)) for k, v in LEX["regex"].items()}
DEATH_RE = re.compile(FAM["death_longevity"], re.I)
SENT_SPLIT = re.compile(r"(?<=[.!?])\s+|\n+")
FIRST_SG = {"i", "me", "my", "mine", "myself"}
FIRST_PL = {"we", "us", "our", "ours", "ourselves"}
YOU = re.compile(r"\byou(?:r|rs|rself|rselves)?\b")
PERSON_NOUNS = {"people", "person", "guy", "guys", "man", "men", "woman", "women", "kid", "kids", "child", "children",
                "employee", "employees", "user", "users", "customer", "customers", "founder", "founders", "investor",
                "investors", "friend", "friends", "parent", "parents", "folks", "everyone", "everybody", "somebody",
                "someone", "nobody", "colleague", "colleagues", "engineer", "engineers", "worker", "workers"}
COMPANY_WORDS = {"company", "openai", "anthropic", "apple", "microsoft", "facebook", "paypal", "palantir", "team",
                 "firm", "fund", "asana", "we", "i"}
REF_ORDER = ["guests_techceo", "guests_investor", "ceo_tech_ecw", "guests_techtopic", "ceo_nontech_ecw",
             "guests_nontech", "npr", "cnn"]
REF_LABEL = {"guests_techceo": "Same-show tech CEOs", "guests_investor": "Same-show investors",
             "ceo_tech_ecw": "ECW tech CEOs", "guests_techtopic": "Same-show tech-topic guests",
             "ceo_nontech_ecw": "ECW non-tech CEOs", "guests_nontech": "Same-show non-tech guests",
             "npr": "NPR interviewees", "cnn": "CNN interviewees"}
INVESTORS = {"thiel", "andreessen", "rabois", "sacks"}
PAIRS = {"P1": ("altman", "amodei"), "P2": ("thiel", "andreessen"), "P3": ("cook", "nadella"),
         "P4": ("rabois", "sacks"), "P5": ("hughes", "moskovitz")}
SIGNS = [[1 if (k >> i) & 1 else -1 for i in range(5)] for k in range(32)]
PARSED = {"tech_leaders", "guests_techceo", "guests_investor", "guests_techtopic", "guests_nontech", "ceo_tech_ecw",
          "ceo_nontech_ecw"}
rng = random.Random(11)

# measure registry: key -> (label, marker #, numerator, denominator, scale, kind)
#   denominator "n" = tokens (rate per 10k); otherwise a count key (percentage)
M = {
    "visual_strict": ("visual words, discourse uses removed", "1", "visual_strict", "n", 1e4),
    "touch": ("touch verbs", "1", "touch", "n", 1e4),
    "visual_share": ("visual share of visual+touch", "1", "visual_strict", "vis_touch", 100),
    "specular": ("specular words (image, reputation, attention…)", "1", "specular", "n", 1e4),
    "mirroring": ("self as object of others' perception", "2", "mirroring", "n", 1e4),
    "twinship": ("twinship / sameness constructions", "3", "twinship", "n", 1e4),
    "dyad": ("dyad phrases (we both, the two of us)", "3", "dyad", "n", 1e4),
    "extreme_pos": ("extreme praise (genius, legendary…)", "4", "extreme_pos", "n", 1e4),
    "extreme_neg": ("extreme blame (idiot, evil…)", "4", "extreme_neg", "n", 1e4),
    "extremity_share": ("extreme share of all evaluations", "4", "extreme", "eval_all", 100),
    "world_change": ("world-change phrases", "5", "world_change", "n", 1e4),
    "world_change_self": ("world-change with self/own firm as agent", "5", "world_change_self", "n", 1e4),
    "uniqueness": ("uniqueness claims (only we, nobody else…)", "5", "uniqueness", "n", 1e4),
    "vindication": ("vindication (I was right…)", "5", "vindication", "n", 1e4),
    "admission": ("admission (I was wrong, my mistake…)", "9", "admission", "n", 1e4),
    "vindication_share": ("vindication share of vindication+admission", "5/9", "vindication", "vind_adm", 100),
    "dependence": ("dependence, luck, gratitude", "6", "dependence", "n", 1e4),
    "envy_contempt": ("envy, contempt, rivalry", "7", "envy_contempt", "n", 1e4),
    "mental_third_share": ("others' inner states: 3rd-person share of mental-state subjects", "8", "mental_third",
                           "mental_13", 100),
    "shame": ("shame, embarrassment, guilt", "9", "shame", "n", 1e4),
    "death_longevity": ("death, ageing, longevity", "9", "death_longevity", "n", 1e4),
    "shift_share": ("answers opening with a shift to self", "10", "shift", "n_ex", 100),
    "support_share": ("answers opening on the question's topic", "10", "support", "n_ex", 100),
    "correction_share": ("answers opening by correcting the interviewer", "10", "correction", "n_ex", 100),
    "perceptual": ("perceptual words (LIWC-style)", "11", "perceptual", "n", 1e4),
    "you_generic": ("generic 'you'", "12", "you_generic", "n", 1e4),
    "you_addressed": ("'you' addressed to the interviewer", "12", "you_addressed", "n", 1e4),
    "swear": ("swear words", "12", "swear", "n", 1e4),
    "sports": ("sports words", "12", "sports", "n", 1e4),
    "anxiety": ("anxiety words", "12", "anxiety", "n", 1e4),
    "tentative": ("tentative words (hedges)", "12", "tentative", "n", 1e4),
    "i_ratio": ("I / (I + we)  (CEO narcissism index)", "13", "i_sg", "i_we", 100),
    "impersonal_pron": ("impersonal pronouns", "14", "impersonal_pron", "n", 1e4),
    "pron_total": ("all pronouns", "14", "pron_total", "n", 1e4),
    "certainty": ("certainty markers", "14", "certainty", "n", 1e4),
    "i_negemo_share": ("'I' sentences with negative emotion/rumination", "15", "i_negemo", "i_sents", 100),
    "i_achieve_share": ("'I' sentences with achievement words", "15", "i_achieve", "i_sents", 100),
    "word_length": ("mean word length (letters x100)", "16", "letters", "alpha", 100),
    "ttr_1000": ("type-token ratio per 1,000-token window (x100)", "16", "ttr_sum", "ttr_windows", 100),
    "informal": ("informal markers (gonna, yeah, like…)", "16", "informal", "n", 1e4),
    "boasting": ("boasting (we built, we were the first…)", "17", "boasting", "n", 1e4),
}


def lemsum(d, S):
    return sum(d["lem"].get(w, 0) for w in S)


def manifest():
    return {r["doc_id"]: r for r in csv.DictReader(open(ROOT / "data" / "manifest.csv", encoding="utf-8"))}


def windows():
    return {k: v["start"] for k, v in yaml.safe_load(open(ROOT / "analysis" / "era_windows.yaml")).items()}


# ------------------------------------------------------------------ per-document counts
def text_counts(text):
    t = text.replace("’", "'").replace("‘", "'")
    tl = t.lower()
    c = Counter()
    for k in ("mirroring", "twinship", "dyad", "world_change", "uniqueness", "vindication", "admission", "boasting",
              "informal", "discourse_visual"):
        c[k] = len(RX[k].findall(tl))
    c["death_longevity"] = len(DEATH_RE.findall(tl))
    # "you" split, sentence by sentence
    for s in SENT_SPLIT.split(tl):
        n_you = len(YOU.findall(s))
        if not n_you:
            continue
        disc = len(RX["you_discourse"].findall(s))
        rest = max(0, n_you - disc)
        if RX["you_addressed"].search(s) or s.rstrip().endswith("?"):
            c["you_addressed"] += rest
        else:
            c["you_generic"] += rest
        c["you_discourse"] += disc
    # "I" sentences (15)
    for s in SENT_SPLIT.split(tl):
        ws = re.findall(r"[a-z']+", s)
        if not ws or not (set(ws) & FIRST_SG):
            continue
        c["i_sents"] += 1
        stems = set(ws)
        c["i_negemo"] += bool(stems & _NEG_FORMS)
        c["i_achieve"] += bool(stems & _ACH_FORMS)
    # simplicity (16)
    toks = re.findall(r"[a-z]+", tl)
    c["letters"] = sum(len(w) for w in toks)
    c["alpha"] = len(toks)
    for i in range(0, len(toks) - 999, 1000):
        c["ttr_sum"] += len(set(toks[i:i + 1000])) / 1000
        c["ttr_windows"] += 1
    return c


_NEG_FORMS = {"worry", "worried", "worries", "worrying", "afraid", "sad", "sadness", "regret", "regrets", "regretted",
              "anxious", "anxiety", "hurt", "hurts", "lonely", "loneliness", "ashamed", "guilt", "guilty", "doubt",
              "doubts", "doubted", "struggle", "struggled", "struggling", "stress", "stressed", "stressful",
              "depressed", "depression", "fail", "failed", "failure", "failures", "mistake", "mistakes", "scared",
              "fear", "fears", "pain", "painful", "cry", "cried", "crying"}
_ACH_FORMS = {"built", "build", "building", "created", "create", "founded", "found", "win", "won", "winning", "best",
              "first", "success", "successful", "achieve", "achieved", "achievement", "proud", "beat", "led", "lead",
              "invented", "launched", "pioneered"}


def lemma_counts(d):
    c = Counter()
    disc = 0  # filled from text counts
    for k in ("touch", "specular", "perceptual", "dependence", "envy_contempt", "shame", "anxiety", "sports", "swear",
              "extreme_pos", "extreme_neg", "mild_eval", "impersonal_pron"):
        c[k] = lemsum(d, LEM[k])
    c["visual_raw"] = lemsum(d, LEM["visual"])
    c["tentative"] = L.measure(d, "hedges")
    c["certainty"] = L.measure(d, "certainty")
    c["i_sg"] = L.measure(d, "pron: I")
    c["we"] = L.measure(d, "pron: we")
    c["pron_total"] = sum(L.measure(d, k) for k in ("pron: I", "pron: we", "pron: you", "pron: they", "pron: he/she")) \
        + c["impersonal_pron"]
    return c, disc


# ------------------------------------------------------------------ parse-based markers
MENTAL_RE = re.compile(r"\b(feel|feels|felt|feeling|want|wants|wanted|wanting|fear|fears|feared|hope|hopes|hoped|"
                       r"worry|worries|worried|wish|wishes|wished|care|cares|cared|love|loves|loved|hate|hates|hated|"
                       r"enjoy|enjoys|enjoyed|suffer|suffers|suffered|desire|desires|resent|resents|envy|envies|"
                       r"miss|misses|missed|regret|regrets|regretted)\b", re.I)


def subj_person(verb):
    subj = [c for c in verb.children if c.dep_ in ("nsubj", "nsubjpass")]
    if not subj:
        return None
    s = subj[0]
    w = s.lower_
    if w in ("i", "we"):
        return "first"
    if w == "you":
        return "second"
    if w in ("he", "she", "they") or s.ent_type_ == "PERSON" or s.lemma_.lower() in PERSON_NOUNS:
        return "third"
    return None


def parse_markers(text, nlp, keep):
    """Mental-state subjects (8), agent of world-change (5), names in twinship sentences (3)."""
    t = text.replace("’", "'")
    c = Counter()
    sents_m = [s for s in SENT_SPLIT.split(t) if MENTAL_RE.search(s) and len(s.split()) <= 80]
    sents_w = [s for s in SENT_SPLIT.split(t) if RX["world_change"].search(s.lower()) and len(s.split()) <= 120]
    sents_t = [s for s in SENT_SPLIT.split(t) if RX["twinship"].search(s.lower()) and len(s.split()) <= 120]
    for sp in nlp.pipe(sents_m, batch_size=64):
        for tok in sp:
            if tok.pos_ in ("VERB", "AUX") and tok.lemma_.lower() in LEM["mental_states"]:
                p = subj_person(tok)
                if p:
                    c[f"mental_{p}"] += 1
    for s, sp in zip(sents_w, nlp.pipe(sents_w, batch_size=32)):
        for tok in sp:
            if tok.lemma_.lower() in {"change", "transform", "save", "shape", "reshape", "reinvent", "revolutionize"} \
                    and tok.pos_ == "VERB":
                subj = [x for x in tok.children if x.dep_ in ("nsubj", "nsubjpass")]
                if not subj:  # infinitival: climb to the controlling verb's subject
                    h = tok.head
                    subj = [x for x in h.children if x.dep_ == "nsubj"] if h.i != tok.i else []
                if subj and subj[0].lower_ in COMPANY_WORDS | {"my", "our"}:
                    c["world_change_self"] += 1
                keep["world"].append(s)
                break
    for s, sp in zip(sents_t, nlp.pipe(sents_t, batch_size=32)):
        keep["twin_names"].extend(e.text for e in sp.ents if e.label_ == "PERSON")
    return c


# ------------------------------------------------------------------ exchanges (10)
def exchange_counts():
    import theweleit_tests as T
    from spacy.lang.en.stop_words import STOP_WORDS
    ex = T.leader_exchanges() + T.guest_exchanges() + T.ecw_exchanges()
    per = defaultdict(Counter)
    samples = defaultdict(list)
    for e in ex:
        if "?" not in " ".join(e["q"].split()[-40:]):   # v2: only real questions (drops backchannel "Yeah.")
            continue
        qw = [w for w in T.words(" ".join(e["q"].split()[-40:])) if len(w) >= 4 and w not in STOP_WORDS]
        qstem = {w[:5] for w in qw}
        a = " ".join(e["a"].split()).replace("’", "'")
        first = re.split(r"(?<=[.!?])\s+", " ".join(a.split()[:60]))[0]
        fw = T.words(first)
        if not fw or not qstem:
            continue
        overlap = any(w[:5] in qstem for w in fw if len(w) >= 4 and w not in STOP_WORDS)
        selfref = bool(set(fw) & FIRST_SG)
        key = (e["corpus"], e["doc_id"])
        per[key]["n_ex"] += 1
        kind = "support" if overlap else ("shift" if selfref else "other")
        per[key][kind] += 1
        if RX["correction_open"].search(first.lower()):
            per[key]["correction"] += 1
            kind = kind + "+correction"
        if e["corpus"] == "tech_leaders":
            samples[kind.split("+")[0]].append((e["speaker"], e["doc_id"], " ".join(e["q"].split()[-40:]), first))
            if "+correction" in kind:
                samples["correction"].append((e["speaker"], e["doc_id"], " ".join(e["q"].split()[-40:]), first))
    return per, samples


# ------------------------------------------------------------------ statistics
def pooled(docs, key):
    lab, _, num, den, scale = M[key]
    h = np.array([d["c"][num] for d in docs], float)
    t = np.array([d["n"] if den == "n" else d["c"][den] for d in docs], float)
    ok = t > 0
    h, t = h[ok], t[ok]
    if t.sum() == 0:
        return dict(rate=np.nan, lo=np.nan, hi=np.nan, docs=0, hits=0)
    est = h.sum() / t.sum() * scale
    if len(h) < 2:
        return dict(rate=est, lo=est, hi=est, docs=int(len(h)), hits=float(h.sum()))
    idx = np.random.default_rng(3).integers(0, len(h), (1000, len(h)))
    b = h[idx].sum(1) / np.maximum(t[idx].sum(1), 1e-9) * scale
    return dict(rate=est, lo=float(np.percentile(b, 2.5)), hi=float(np.percentile(b, 97.5)), docs=int(len(h)),
                hits=float(h.sum()))


def signflip_p(ds):
    obs = abs(np.mean(ds))
    return sum(abs(np.mean([s * x for s, x in zip(sg, ds)])) >= obs - 1e-12 for sg in SIGNS) / 32


def kwic(text, m, n=40):
    left = text[:m.start()].split()[-n:]
    right = text[m.end():].split()[:n]
    return " ".join(left) + " [[" + text[m.start():m.end()] + "]] " + " ".join(right)


# ------------------------------------------------------------------ main
def main():
    man = manifest()
    win = windows()
    recs = {(r["corpus"], r["doc_id"]): r for r in L.count_docs()}
    corpora = L.load_corpora()
    nlp = spacy.load("en_core_web_sm")
    keep = defaultdict(list)
    docs = []
    packet_src = []
    for corpus, spk, doc_id, text in corpora:
        r = recs.get((corpus, doc_id))
        if not r or r["n"] == 0:
            continue
        c, _ = lemma_counts(r)
        c.update(text_counts(text))
        c["visual_strict"] = max(0, c["visual_raw"] - c["discourse_visual"])
        c["vis_touch"] = c["visual_strict"] + c["touch"]
        c["extreme"] = c["extreme_pos"] + c["extreme_neg"]
        c["eval_all"] = c["extreme"] + c["mild_eval"]
        c["vind_adm"] = c["vindication"] + c["admission"]
        c["i_we"] = c["i_sg"] + c["we"]
        if corpus in PARSED:
            k2 = defaultdict(list)
            c.update(parse_markers(text, nlp, k2))
            c["mental_13"] = c["mental_first"] + c["mental_third"]
            for s in k2["world"]:
                keep["world"].append((corpus, spk, doc_id, s))
            for nm in k2["twin_names"]:
                keep["twin_names"].append((corpus, spk, doc_id, nm))
        unit = (man[doc_id]["speaker"] if corpus == "tech_leaders" else corpus)
        date = man[doc_id]["date"] if corpus == "tech_leaders" else ""
        d = dict(corpus=corpus, unit=unit, doc_id=doc_id, n=r["n"], c=c, date=date,
                 group=man[doc_id]["group"] if corpus == "tech_leaders" else "reference",
                 pair=man[doc_id]["pair_id"] if corpus == "tech_leaders" else "",
                 venue=man[doc_id]["venue"] if corpus == "tech_leaders" else corpus)
        docs.append(d)
        if corpus in ("tech_leaders",) or corpus.startswith("guests_") or corpus.startswith("ceo_"):
            packet_src.append((corpus, unit, doc_id, text))
    print("docs counted:", len(docs))

    per_ex, ex_samples = exchange_counts()
    for d in docs:
        d["c"].update(per_ex.get((d["corpus"], d["doc_id"]), Counter()))

    leaders = [d for d in docs if d["corpus"] == "tech_leaders"]
    by_corpus = defaultdict(list)
    for d in docs:
        by_corpus[d["corpus"]].append(d)
    in_win = [d for d in leaders if d["date"] >= win[d["pair"]]]

    rows_a, rows_b, rows_c, rows_d, rows_venue = [], [], [], [], []
    for key in M:
        lab, num, *_ = M[key]
        # A: role
        a = dict(measure=key, label=lab, marker=num, unit="All 10 leaders", **pooled(leaders, key))
        rows_a.append(a)
        refstats = {}
        for c in REF_ORDER:
            s = pooled(by_corpus[c], key)
            refstats[c] = s
            rows_a.append(dict(measure=key, label=lab, marker=num, unit=REF_LABEL[c], **s))
        # C: individual vs role baseline
        for spk in L.LEADERS:
            s = pooled([d for d in leaders if d["unit"] == spk], key)
            base = "guests_investor" if spk in INVESTORS else "guests_techceo"
            b = refstats[base]
            pos = "above" if s["lo"] > b["hi"] else ("below" if s["hi"] < b["lo"] else "inside")
            be = refstats["ceo_tech_ecw"]
            pos_e = "above" if s["lo"] > be["hi"] else ("below" if s["hi"] < be["lo"] else "inside")
            rows_c.append(dict(measure=key, label=lab, marker=num, speaker=spk, group=leaders and next(
                d["group"] for d in leaders if d["unit"] == spk), baseline=REF_LABEL[base], vs_role=pos,
                vs_ecw_tech=pos_e, **{k: v for k, v in s.items()}, base_rate=b["rate"], base_lo=b["lo"],
                base_hi=b["hi"]))
        # B: group
        for scope, pool in (("era window", in_win), ("all dates", leaders)):
            ds, rates = [], {}
            for p, (g, cmp_) in PAIRS.items():
                rg = pooled([d for d in pool if d["unit"] == g], key)["rate"]
                rc = pooled([d for d in pool if d["unit"] == cmp_], key)["rate"]
                rates[p] = (rg, rc)
                ds.append(rg - rc)
            ok = [x for x in ds if not np.isnan(x)]
            gp = pooled([d for d in pool if d["group"] == "gay"], key)
            cp = pooled([d for d in pool if d["group"] == "comparison"], key)
            rows_b.append(dict(measure=key, label=lab, marker=num, scope=scope,
                               pairs_gay_higher=f"{sum(x > 0 for x in ok)}/{len(ok)}",
                               mean_diff=float(np.mean(ok)) if ok else np.nan,
                               signflip_p=signflip_p(ok) if len(ok) == 5 else np.nan,
                               gay_rate=gp["rate"], gay_lo=gp["lo"], gay_hi=gp["hi"],
                               comp_rate=cp["rate"], comp_lo=cp["lo"], comp_hi=cp["hi"],
                               **{f"{p}_gay": round(v[0], 2) for p, v in rates.items()},
                               **{f"{p}_comp": round(v[1], 2) for p, v in rates.items()}))
        # D: industry
        rows_d.append(dict(measure=key, label=lab, marker=num, tech=refstats["ceo_tech_ecw"]["rate"],
                           tech_lo=refstats["ceo_tech_ecw"]["lo"], tech_hi=refstats["ceo_tech_ecw"]["hi"],
                           nontech=refstats["ceo_nontech_ecw"]["rate"], nontech_lo=refstats["ceo_nontech_ecw"]["lo"],
                           nontech_hi=refstats["ceo_nontech_ecw"]["hi"]))
        # venue confound: leaders' rate by venue family
        fam = defaultdict(list)
        for d in leaders:
            v = d["venue"].lower()
            f = next((n for n, rx in [("Lex Fridman", "lex fridman"), ("Conversations with Tyler", "conversations with tyler"),
                                       ("Dwarkesh", "dwarkesh"), ("Uncommon Knowledge", "uncommon knowledge"),
                                       ("Charlie Rose", "charlie rose"), ("All-In", "all-in")] if rx in v), "other")
            fam[f].append(d)
        for f, ds_ in fam.items():
            rows_venue.append(dict(measure=key, venue=f, **pooled(ds_, key)))

    def write(name, rows):
        if not rows:
            return
        cols = list(dict.fromkeys(k for r in rows for k in r))
        with open(OUT / name, "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=cols)
            w.writeheader()
            for r in rows:
                w.writerow({k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items()})

    write("axis_A_role.csv", rows_a)
    write("axis_B_group.csv", rows_b)
    write("axis_C_individual.csv", rows_c)
    write("axis_D_industry.csv", rows_d)
    write("venue_confound.csv", rows_venue)

    # 13: does the CEO narcissism index line up with the other markers? (Spearman over docs >= 2,000 tokens)
    from scipy.stats import spearmanr
    big = [d for d in docs if d["corpus"] in PARSED and d["n"] >= 2000]

    def val(d, key):
        _, _, num, den, scale = M[key]
        t = d["n"] if den == "n" else d["c"][den]
        return d["c"][num] / t * scale if t else np.nan
    corr = []
    for key in M:
        if key == "i_ratio":
            continue
        x = np.array([val(d, "i_ratio") for d in big])
        y = np.array([val(d, key) for d in big])
        ok = ~(np.isnan(x) | np.isnan(y))
        if ok.sum() > 20:
            rho, p = spearmanr(x[ok], y[ok])
            corr.append(dict(measure=key, label=M[key][0], rho_with_i_ratio=float(rho), p=float(p), n_docs=int(ok.sum())))
    write("i_ratio_correlations.csv", corr)

    # 16: transcript-quality confound for simplicity measures
    tq = []
    for q in ("published", "auto"):
        sub = [d for d in leaders if man[d["doc_id"]]["transcript_quality"] == q]
        for key in ("word_length", "ttr_1000", "informal", "swear"):
            tq.append(dict(quality=q, measure=key, **pooled(sub, key)))
    write("transcript_quality_confound.csv", tq)

    # twin names
    names = Counter(nm for c, s, d, nm in keep["twin_names"] if c == "tech_leaders")
    by_spk = defaultdict(Counter)
    for c, s, d, nm in keep["twin_names"]:
        if c == "tech_leaders":
            by_spk[man[d]["speaker"]][nm] += 1
    write("twinship_names.csv", [dict(speaker=s, name=n, count=k) for s, cn in by_spk.items() for n, k in cn.most_common()])

    # ------------------------------------------------------------------ KWIC packet + precision sample
    PACK = ["mirroring", "twinship", "dyad", "world_change", "uniqueness", "vindication", "admission", "boasting",
            "correction_open"]
    LEMRX = {"extreme_pos": LEM["extreme_pos"], "extreme_neg": LEM["extreme_neg"], "dependence": LEM["dependence"],
             "envy_contempt": LEM["envy_contempt"], "shame": LEM["shame"], "specular": LEM["specular"]}
    pk = []
    for corpus, unit, doc_id, text in packet_src:
        if corpus != "tech_leaders":
            continue
        tn = text.replace("’", "'")
        for k in PACK[:-1]:
            for m in RX[k].finditer(tn.lower()):
                pk.append(dict(marker=k, speaker=unit, doc_id=doc_id, kwic=kwic(tn, m)))
        for k, S in LEMRX.items():
            rx = re.compile(r"\b(" + "|".join(sorted(S, key=len, reverse=True)) + r")\w*\b", re.I)
            for m in rx.finditer(tn):
                pk.append(dict(marker=k, speaker=unit, doc_id=doc_id, kwic=kwic(tn, m)))
        for snt in SENT_SPLIT.split(tn):
            sl = snt.lower()
            if YOU.search(sl) and not RX["you_discourse"].fullmatch(sl.strip(" ,.")):
                cls = "you_addressed" if (RX["you_addressed"].search(sl) or sl.rstrip().endswith("?")) else "you_generic"
                pk.append(dict(marker=cls, speaker=unit, doc_id=doc_id, kwic=snt[:400]))
        for m in re.finditer(r"\b(see|saw|seen|look|looked|looking|watch|watched)\b", tn, re.I):
            pk.append(dict(marker="visual_any", speaker=unit, doc_id=doc_id, kwic=kwic(tn, m, 20)))
    for kind, lst in ex_samples.items():
        for spk, did, q, a in lst:
            pk.append(dict(marker=f"exchange_{kind}", speaker=spk, doc_id=did, kwic=f"Q: …{q} || A: {a}"))
    byk = defaultdict(list)
    for r in pk:
        byk[r["marker"]].append(r)
    packet, prec = [], []
    for k, lst in byk.items():
        # stratify across speakers: round-robin
        bysp = defaultdict(list)
        for r in lst:
            bysp[r["speaker"]].append(r)
        for v in bysp.values():
            rng.shuffle(v)
        order = []
        while any(bysp.values()) and len(order) < 25:
            for s in sorted(bysp):
                if bysp[s] and len(order) < 25:
                    order.append(bysp[s].pop())
        packet += [dict(**r, hits_total=len(lst), LUCAS_code="", LUCAS_note="", llm_preannotation="") for r in order]
        smp = rng.sample(lst, min(30, len(lst)))
        prec += [dict(**r, ok="") for r in smp]
    write("precision_sample.csv", prec)
    with open(ANN / "narcissism_packet_DRAFT.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=["marker", "speaker", "doc_id", "kwic", "hits_total", "LUCAS_code",
                                           "LUCAS_note", "llm_preannotation"])
        w.writeheader()
        w.writerows(packet)
    json.dump(dict(n_docs=len(docs), n_leader_docs=len(leaders), n_in_window=len(in_win),
                   world_change_examples=[s for c, sp, d, s in keep["world"] if c == "tech_leaders"][:40],
                   twin_names_top=names.most_common(30)),
              open(OUT / "tables.json", "w"), indent=1, ensure_ascii=False)
    print("packet rows:", len(packet), "| precision rows:", len(prec))


if __name__ == "__main__":
    main()
