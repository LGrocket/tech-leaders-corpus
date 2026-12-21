"""Three Theweleit-oriented tests (EXPLORATORY; codes and readings are DRAFT for Lucas).

1. DEFLECTION. When the interviewer's turn raises an intimate topic (body, death, family, sex/love, emotion),
   does the answer take it up, or move to abstraction (company, technology, world, future)?
   Unit = exchange: interviewer turn -> the next turn by the target speaker. The question category is read from
   the LAST 40 WORDS of the interviewer turn (long preambles otherwise trigger it); metaphors ("dead end") still do.
   Measures per exchange (first 150 words of the answer):
     uptake      the answer uses a word of the same category
     self_uptake a sentence of the answer has a first-person singular pronoun AND a category word
     abstraction share of answer tokens in ABSTRACT (company, technology, AI, world, future, ...)
   Baseline = the speaker's answers to CONTROL questions (business, history/books) in the same corpus.
   Corpora: leaders (all docs with labelled turns; also the same-show subset), same-show guests
   (nontech, techtopic, techceo) and ECW CEOs (interviewer Rubenstein).
2. FLOOD AGENCY. Every flood/wave/flow word: what flows (tech, money, people, information, ...)
   and the stance of the clause (participating: ride/catch/lead/drive... vs threatened: drown/overwhelm/hit...).
3. FEMALE REFERENTS. Every female referent (she/her, woman/women, kin, ...): kind of mention
   (pronoun / generic women / own kin / others' kin / role), grammatical role (subject vs object/possessor),
   and the verbs women are subjects of; male referents parsed the same way for the comparison.
Outputs: analysis/outputs/theweleit/*.csv, analysis/annotation/{deflection,flood,female}_packet_DRAFT.csv,
results/THEWELEIT_TESTS.md
"""
import csv
import gzip
import json
import random
import re
import subprocess
import sys
import tempfile
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
import spacy
import yaml
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "reference"))
import extract  # noqa: E402
from ceo_classes import ECW  # noqa: E402

OUT = ROOT / "analysis" / "outputs" / "theweleit"
OUT.mkdir(parents=True, exist_ok=True)
ANN = ROOT / "analysis" / "annotation"
rng = random.Random(5)

# ------------------------------------------------------------------ lexicons
CAT = {
    "body": {"body", "bodies", "physical", "physically", "health", "healthy", "sick", "illness", "pain", "sleep",
             "exercise", "eat", "eating", "food", "skin", "blood", "aging", "fitness", "diet", "disease", "cancer"},
    "death": {"death", "die", "dies", "died", "dying", "dead", "mortality", "mortal", "funeral", "grief", "grieve",
              "afterlife", "immortality", "immortal", "kill", "killed"},
    "family": {"mother", "father", "mom", "dad", "mum", "parent", "parents", "wife", "husband", "son", "daughter",
               "child", "children", "kid", "kids", "family", "brother", "sister", "grandmother", "grandfather",
               "baby", "babies", "marriage", "married", "childhood"},
    "sex_love": {"sex", "sexual", "sexuality", "love", "loved", "romance", "romantic", "dating", "date", "gay",
                 "desire", "intimacy", "intimate", "lover", "boyfriend", "girlfriend"},
    "emotion": {"feel", "feeling", "feelings", "afraid", "fear", "fears", "scared", "anxious", "anxiety", "lonely",
                "loneliness", "happy", "happiness", "sad", "sadness", "cry", "cried", "angry", "anger", "emotion",
                "emotional", "emotions", "hurt", "joy", "suffer", "suffering", "depressed", "depression", "shame"},
}
CONTROL = {
    "business": {"company", "companies", "business", "startup", "startups", "product", "products", "market",
                 "markets", "revenue", "competitor", "competitors", "ceo", "investors", "customers"},
    "history_books": {"history", "historical", "book", "books", "novel", "read", "reading", "author", "century"},
}
ABSTRACT = {"company", "companies", "technology", "technologies", "tech", "ai", "world", "society", "future",
            "product", "products", "business", "market", "markets", "model", "models", "system", "systems",
            "humanity", "civilization", "industry", "platform", "economy", "innovation", "progress", "scale",
            "mission", "organization", "team", "strategy", "software", "internet", "data", "compute"}
FIRST = {"i", "me", "my", "myself", "i'm", "i've", "i'd", "i'll", "mine"}
HOSTS = {"lex fridman", "lex", "tyler cowen", "cowen", "dwarkesh patel", "dwarkesh", "dwarkesh patel:"}
SAME_SHOW_HOSTS = HOSTS
WRE = re.compile(r"[a-z]+(?:'[a-z]+)?")


def words(s):
    return WRE.findall(s.lower().replace("’", "'"))


def norm_label(s):
    return " ".join(s.lower().split()).rstrip(":")


# ------------------------------------------------------------------ exchange loaders
def leader_exchanges():
    man = {r["doc_id"]: r for r in csv.DictReader(open(ROOT / "data" / "manifest.csv", encoding="utf-8"))}
    out = []
    for yf in sorted((ROOT / "data" / "sources").glob("*.yaml")):
        y = yaml.safe_load(open(yf))
        slug = yf.stem
        for src in y.get("docs", []):
            did = src.get("doc_id")
            tp = ROOT / "data" / "turns" / slug / f"{did}.json"
            if did not in man or not tp.exists():
                continue
            targets = {norm_label(t) for t in src.get("target", [])}
            turns = json.loads(tp.read_text())["turns"]
            out += pair_turns(turns, lambda l: norm_label(l) in targets, corpus="tech_leaders", speaker=slug,
                              doc_id=did, venue=man[did]["venue"])
    return out


def pair_turns(turns, is_target, corpus, speaker, doc_id, venue=""):
    """Interviewer turn = the non-target turn immediately before a target turn."""
    ex = []
    for a, b in zip(turns, turns[1:]):
        if is_target(a["speaker"]) or not is_target(b["speaker"]):
            continue
        q = " ".join(a["paras"])
        ans = " ".join(b["paras"])
        ex.append(dict(corpus=corpus, speaker=speaker, doc_id=doc_id, venue=venue, asker=a["speaker"],
                       same_show=norm_label(a["speaker"]) in SAME_SHOW_HOSTS, q=q, a=ans))
    return ex


def guest_exchanges():
    out = []
    PARSER = {"lex": "lex", "cwt": "cwt", "dwarkesh": "substack_transcript"}
    for r in csv.DictReader(open(ROOT / "reference" / "guests_manifest.csv", encoding="utf-8")):
        if r["status"] != "ok":
            continue
        show = r["show"]
        raw = gzip.decompress((ROOT / "reference" / "raw" / "guests" / f"{r['doc_id']}.html.gz").read_bytes())
        res = extract.PARSERS[PARSER[show]](BeautifulSoup(raw, "lxml"), {"parser": PARSER[show]})
        slug = r["doc_id"].split("_", 1)[1]
        if r["stratum"] == "techceo":
            sur = [x for x in slug.split("-") if not x.isdigit()][-1]
            tgt = lambda l, sur=sur: sur in l.lower()  # noqa: E731
        else:
            tgt = lambda l: norm_label(l) not in HOSTS  # noqa: E731
        out += pair_turns(res["turns"], tgt, corpus=f"guests_{r['stratum']}", speaker=r["doc_id"], doc_id=r["doc_id"],
                          venue=show)
    return out


LABEL = re.compile(r"^((?:MR|MS|MRS|DR)\.\s+[A-Z][A-Z' .\-]+|[A-Z][A-Z'.\-]+(?:\s+[A-Z][A-Z'.\-]+){1,3}):\s*")


def ecw_exchanges():
    """Same turn rules as reference/build_ceos.py (guest = label with the surname; speeches > 1200 words dropped)."""
    out = []
    for r in csv.DictReader(open(ROOT / "reference" / "ceos_manifest.csv", encoding="utf-8")):
        if r["status"] != "ok":
            continue
        slug = r["doc_id"][4:]
        cls, sur, _ = ECW[slug]
        with tempfile.NamedTemporaryFile(suffix=".pdf") as t:
            t.write(gzip.decompress((ROOT / "reference" / "raw" / "ecw" / f"{slug}.pdf.gz").read_bytes()))
            t.flush()
            raw = subprocess.run(["pdftotext", t.name, "-"], capture_output=True, text=True).stdout
        turns, cur = [], None
        for line in raw.splitlines():
            s = line.strip()
            if not s or s.isdigit():
                continue
            m = LABEL.match(s)
            if m:
                cur = {"speaker": m.group(1), "paras": [s[m.end():]]}
                turns.append(cur)
            elif cur:
                cur["paras"].append(s)
        for t in turns:
            t["paras"] = [re.sub(r"\[[^\]]{0,40}\]", " ", " ".join(t["paras"]))]
        turns = [t for t in turns if not (sur in t["speaker"] and len(t["paras"][0].split()) > 1200)]
        out += pair_turns(turns, lambda l, sur=sur: sur in l, corpus=f"ceo_{cls}_ecw", speaker=r["doc_id"],
                          doc_id=r["doc_id"], venue="ECW")
    return out


# ------------------------------------------------------------------ 1. deflection
def score(ex):
    qw = words(" ".join(ex["q"].split()[-40:]))   # the question itself: last 40 words of the interviewer turn
    aw = words(ex["a"])[:150]
    ex["q_cats"] = [c for c, S in {**CAT, **CONTROL}.items() if any(w in S for w in qw)]
    ex["a_words"] = len(words(ex["a"]))
    sents = re.split(r"(?<=[.!?])\s+", " ".join(ex["a"].split()[:170]))
    for c, S in {**CAT, **CONTROL}.items():
        ex[f"up_{c}"] = any(w in S for w in aw)
        ex[f"self_{c}"] = any(any(w in S for w in words(s)) and any(w in FIRST for w in words(s)) for s in sents)
    ex["abstraction"] = sum(w in ABSTRACT for w in aw) / max(1, len(aw))
    return ex


def boot_ci(vals, k=2000):
    v = np.array(vals, float)
    if len(v) == 0:
        return (np.nan, np.nan, np.nan)
    idx = np.random.default_rng(1).integers(0, len(v), (k, len(v)))
    m = v[idx].mean(1)
    return float(v.mean()), float(np.percentile(m, 2.5)), float(np.percentile(m, 97.5))


def deflection(EX):
    groups = {"leaders (all venues)": [e for e in EX if e["corpus"] == "tech_leaders"],
              "leaders (Lex/CWT/Dwarkesh hosts)": [e for e in EX if e["corpus"] == "tech_leaders" and e["same_show"]],
              "tech-CEO podcast guests": [e for e in EX if e["corpus"] == "guests_techceo"],
              "tech-topic guests": [e for e in EX if e["corpus"] == "guests_techtopic"],
              "non-tech guests": [e for e in EX if e["corpus"] == "guests_nontech"],
              "ECW tech CEOs": [e for e in EX if e["corpus"] == "ceo_tech_ecw"],
              "ECW non-tech CEOs": [e for e in EX if e["corpus"] == "ceo_nontech_ecw"]}
    rows = []
    for g, E in groups.items():
        ctrl = [e for e in E if set(e["q_cats"]) & set(CONTROL) and not set(e["q_cats"]) & set(CAT)]
        ctrl_abs = boot_ci([e["abstraction"] for e in ctrl])
        for c in list(CAT) + list(CONTROL):
            Q = [e for e in E if c in e["q_cats"]]
            up = boot_ci([e[f"up_{c}"] for e in Q])
            su = boot_ci([e[f"self_{c}"] for e in Q])
            ab = boot_ci([e["abstraction"] for e in Q])
            rows.append(dict(group=g, category=c, n_questions=len(Q), uptake=round(up[0], 3),
                             uptake_ci=f"{up[1]:.2f}–{up[2]:.2f}", self_uptake=round(su[0], 3),
                             abstraction=round(ab[0], 3), abstraction_ci=f"{ab[1]:.3f}–{ab[2]:.3f}",
                             abstraction_after_control=round(ctrl_abs[0], 3),
                             answer_words_median=int(np.median([e["a_words"] for e in Q])) if Q else 0))
    with open(OUT / "deflection_summary.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    # per leader: intimate (all CAT pooled) uptake vs pooled reference
    lead = [e for e in EX if e["corpus"] == "tech_leaders"]
    ref_int = [e for e in EX if e["corpus"].startswith(("guests_", "ceo_")) and set(e["q_cats"]) & set(CAT)]
    def up_any(e):
        return any(e[f"up_{c}"] for c in e["q_cats"] if c in CAT)
    def self_any(e):
        return any(e[f"self_{c}"] for c in e["q_cats"] if c in CAT)
    ref_by = {k: [e for e in ref_int if e["corpus"] == k] for k in
              ("guests_techceo", "guests_techtopic", "guests_nontech", "ceo_tech_ecw", "ceo_nontech_ecw")}
    sp_rows = []
    for s in sorted({e["speaker"] for e in lead}):
        E = [e for e in lead if e["speaker"] == s and set(e["q_cats"]) & set(CAT)]
        C = [e for e in lead if e["speaker"] == s and set(e["q_cats"]) & set(CONTROL) and not set(e["q_cats"]) & set(CAT)]
        sp_rows.append(dict(speaker=s, n_intimate_q=len(E), uptake=round(np.mean([up_any(e) for e in E]), 3) if E else "",
                            self_uptake=round(np.mean([self_any(e) for e in E]), 3) if E else "",
                            abstraction_intimate=round(np.mean([e["abstraction"] for e in E]), 3) if E else "",
                            abstraction_control=round(np.mean([e["abstraction"] for e in C]), 3) if C else ""))
    ref_rows = []
    for k, E in ref_by.items():
        u, s_ = boot_ci([up_any(e) for e in E]), boot_ci([self_any(e) for e in E])
        ref_rows.append(dict(corpus=k, n_intimate_q=len(E), uptake=round(u[0], 3), uptake_ci=f"{u[1]:.2f}–{u[2]:.2f}",
                             self_uptake=round(s_[0], 3), self_ci=f"{s_[1]:.2f}–{s_[2]:.2f}"))
    with open(OUT / "deflection_by_leader.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(sp_rows[0]))
        w.writeheader()
        w.writerows(sp_rows)
    # packet: every leader exchange with an intimate question
    pk = []
    for e in lead:
        cats = [c for c in e["q_cats"] if c in CAT]
        if not cats:
            continue
        pk.append(dict(speaker=e["speaker"], doc_id=e["doc_id"], venue=e["venue"], asker=e["asker"],
                       categories=";".join(cats), uptake=any(e[f"up_{c}"] for c in cats),
                       self_uptake=any(e[f"self_{c}"] for c in cats), abstraction=round(e["abstraction"], 3),
                       question_tail=" ".join(e["q"].split()[-60:]), answer_head=" ".join(e["a"].split()[:120]),
                       LUCAS_code="", LUCAS_note=""))
    with open(ANN / "deflection_packet_DRAFT.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(pk[0]))
        w.writeheader()
        w.writerows(pk)
    return rows, sp_rows, ref_rows, pk


# ------------------------------------------------------------------ 2 + 3: parsed sentence tests
FLOOD = {"flood", "wave", "tide", "tsunami", "deluge", "torrent", "flow", "stream", "surge", "swamp", "drown",
         "overwhelm", "avalanche", "inundate", "explosion", "explode", "onslaught"}
FLOOD_RE = re.compile(r"\b(flood\w*|waves?|tides?|tsunamis?|deluge\w*|torrent\w*|flow\w*|stream\w*|surg\w*|swamp\w*|"
                      r"drown\w*|overwhelm\w*|avalanche\w*|inundat\w*|explo(?:sion|sions|de|des|ded|ding)|onslaught\w*)\b", re.I)
CONTENT = {
    "tech": {"ai", "technology", "technologies", "tech", "innovation", "startup", "startups", "software", "internet",
             "computing", "compute", "model", "models", "crypto", "mobile", "cloud", "automation", "robot", "robots",
             "digital", "app", "apps", "intelligence", "agi", "chip", "chips", "computer", "computers", "web", "device"},
    "money": {"money", "capital", "cash", "investment", "investments", "dollar", "dollars", "funding", "liquidity",
              "wealth", "revenue", "credit", "deal", "deals", "ipo", "ipos", "valuation", "investor", "investors", "fund"},
    "people": {"people", "immigrant", "immigrants", "migrant", "migrants", "refugee", "refugees", "user", "users",
               "crowd", "masses", "mass", "workers", "protest", "protests", "populism", "populist", "voters",
               "talent", "engineers", "founders", "employees", "customers", "applicants", "students"},
    "info": {"information", "data", "content", "news", "email", "emails", "misinformation", "noise", "ideas", "idea",
             "requests", "questions", "messages", "papers"},
    "emotion": {"emotion", "emotions", "fear", "anger", "joy", "grief", "anxiety", "love", "excitement", "enthusiasm",
                "panic", "hysteria", "outrage", "hope"},
}
PARTICIPATE = {"ride", "catch", "surf", "harness", "lead", "create", "start", "drive", "join", "build", "unleash",
               "enable", "trigger", "spark", "fuel", "power", "accelerate", "benefit", "bet", "invest", "capture"}
THREAT = {"drown", "overwhelm", "hit", "swamp", "wipe", "crash", "wash", "survive", "inundate", "flood", "destroy",
          "sweep", "engulf", "bury", "threaten", "fear", "suffer", "resist", "stop", "withstand", "weather"}

FEM = {"she", "her", "hers", "herself", "woman", "women", "girl", "girls", "lady", "ladies", "female", "females",
       "mother", "mom", "mum", "wife", "daughter", "daughters", "sister", "sisters", "grandmother", "grandma",
       "girlfriend", "aunt", "niece", "queen", "actress", "wives", "mothers", "moms"}
MASC = {"he", "him", "his", "himself", "man", "men", "boy", "boys", "guy", "guys", "male", "males", "father", "dad",
        "husband", "son", "sons", "brother", "brothers", "grandfather", "grandpa", "boyfriend", "uncle", "nephew",
        "king", "fathers", "dads"}
KIN = {"mother", "mom", "mum", "wife", "daughter", "daughters", "sister", "sisters", "grandmother", "grandma",
       "girlfriend", "aunt", "niece", "wives", "mothers", "moms", "father", "dad", "husband", "son", "sons", "brother",
       "brothers", "grandfather", "grandpa", "boyfriend", "uncle", "nephew", "fathers", "dads"}
GENERIC = {"woman", "women", "female", "females", "girls", "ladies", "man", "men", "male", "males", "boys", "guys"}
PRON = {"she", "her", "hers", "herself", "he", "him", "his", "himself"}
GEND_RE = re.compile(r"\b(" + "|".join(sorted(FEM | MASC, key=len, reverse=True)) + r")\b", re.I)


def load_texts():
    sys.path.insert(0, str(ROOT / "reference"))
    from leaders_vs_reference import load_corpora
    keep = {"tech_leaders", "guests_techceo", "guests_techtopic", "guests_nontech", "ceo_tech_ecw", "ceo_nontech_ecw"}
    return [d for d in load_corpora() if d[0] in keep]


def sents_matching(text, rx):
    for s in re.split(r"(?<=[.!?])\s+|\n+", text):
        if rx.search(s) and len(s.split()) <= 120:
            yield s


def classify_content(toks):
    ws = {t.lower_ for t in toks}
    for k, S in CONTENT.items():
        if ws & S:
            return k
    return "other"


def flood_and_female(docs, nlp):
    flood_hits, gend_hits, ntok = [], [], Counter()
    for corpus, spk, did, text in docs:
        ntok[corpus] += len(text.split())
        fs = list(sents_matching(text, FLOOD_RE))
        gs = list(sents_matching(text, GEND_RE)) if corpus != "tech_leaders" or True else []
        for sent in nlp.pipe(fs, batch_size=64):
            for t in sent:
                if t.lemma_.lower() not in FLOOD or t.lower_.startswith("streaming"):
                    continue
                if t.lemma_.lower() == "wave" and t.pos_ == "VERB":
                    continue  # waving hands, waving goodbye
                if t.lemma_.lower() == "flow" and any(c.lower_ == "cash" for c in t.children):
                    sub = "cash flow"
                else:
                    sub = ""
                # what flows: 'wave of X', compound modifiers, subject of the flood verb, object of drown/overwhelm
                scope = []
                for c in t.children:
                    if c.dep_ == "prep" and c.lower_ in ("of", "in"):
                        scope += [x for p in c.children for x in p.subtree]
                    if c.dep_ in ("compound", "amod", "nsubj", "dobj", "nsubjpass"):
                        scope += list(c.subtree)
                if t.pos_ == "NOUN":
                    scope += [t.head] + [x for x in t.head.children if x.dep_ in ("nsubj", "dobj")]
                content = "money" if sub else classify_content(scope or list(sent))
                gov = t.head.lemma_.lower() if t.dep_ in ("dobj", "pobj", "nsubj", "nsubjpass") else t.lemma_.lower()
                gov2 = t.head.head.lemma_.lower() if t.dep_ == "pobj" else ""
                verbs = {gov, gov2, t.lemma_.lower()}
                stance = ("threat" if verbs & THREAT or t.lemma_.lower() in ("drown", "overwhelm", "swamp", "inundate",
                                                                             "onslaught", "deluge", "tsunami")
                          else "participate" if verbs & PARTICIPATE else "neutral")
                flood_hits.append(dict(corpus=corpus, speaker=spk if corpus == "tech_leaders" else corpus, doc_id=did,
                                       word=t.text, lemma=t.lemma_.lower(), content=content, stance=stance,
                                       governor=gov, sentence=sent.text.strip()[:400], LUCAS_code="", LUCAS_note=""))
        for sent in nlp.pipe(gs, batch_size=64):
            for t in sent:
                lw = t.lower_
                if lw not in FEM and lw not in MASC:
                    continue
                if lw == "her" and t.dep_ == "poss" or lw in ("his",):
                    role = "possessor"
                elif t.dep_ in ("nsubj", "nsubjpass"):
                    role = "subject"
                elif t.dep_ in ("dobj", "pobj", "iobj", "dative"):
                    role = "object"
                else:
                    role = "other"
                prev = sent[t.i - 1].lower_ if t.i > 0 else ""
                kind = ("pronoun" if lw in PRON else "generic" if lw in GENERIC else
                        "own_kin" if lw in KIN and prev in ("my", "our") else "kin" if lw in KIN else "role")
                verb = t.head.lemma_.lower() if role == "subject" else ""
                gend_hits.append(dict(corpus=corpus, speaker=spk if corpus == "tech_leaders" else corpus, doc_id=did,
                                      gender="F" if lw in FEM else "M", word=lw, kind=kind, role=role, verb=verb,
                                      sentence=sent.text.strip()[:400] if lw in FEM else ""))
    return flood_hits, gend_hits, ntok


# ------------------------------------------------------------------ main
def pct(x):
    return f"{x:.0%}"


def main():
    print("exchanges...", flush=True)
    EX = [score(e) for e in leader_exchanges() + guest_exchanges() + ecw_exchanges()]
    drows, dsp, dref, dpk = deflection(EX)
    (OUT / "deflection_ref.json").write_text(json.dumps(dref, indent=1))
    print("deflection done", len(EX), flush=True)
    if "--deflection-only" in sys.argv:
        return

    nlp = spacy.load("en_core_web_sm", disable=["ner"])
    docs = load_texts()
    fh, gh, ntok = flood_and_female(docs, nlp)
    print("parse done", len(fh), len(gh), flush=True)
    with open(ANN / "flood_packet_DRAFT.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(fh[0]))
        w.writeheader()
        w.writerows([h for h in fh if h["corpus"] == "tech_leaders"])
    with open(ANN / "female_packet_DRAFT.csv", "w", newline="", encoding="utf-8") as f:
        L = [dict(h, LUCAS_code="", LUCAS_note="") for h in gh if h["corpus"] == "tech_leaders" and h["gender"] == "F"]
        w = csv.DictWriter(f, fieldnames=list(L[0]))
        w.writeheader()
        w.writerows(L)

    CORP = ["tech_leaders", "guests_techceo", "guests_techtopic", "guests_nontech", "ceo_tech_ecw", "ceo_nontech_ecw"]
    flood_tab, gend_tab = [], []
    for c in CORP:
        H = [h for h in fh if h["corpus"] == c and h["lemma"] not in ("flow", "stream") or
             (h["corpus"] == c and h["lemma"] in ("flow", "stream") and h["content"] != "other")]
        n = len(H)
        flood_tab.append(dict(corpus=c, tokens=ntok[c], hits=n, per10k=round(n / ntok[c] * 1e4, 2),
                              **{f"content_{k}": round(sum(h["content"] == k for h in H) / max(1, n), 3)
                                 for k in list(CONTENT) + ["other"]},
                              threat=round(sum(h["stance"] == "threat" for h in H) / max(1, n), 3),
                              participate=round(sum(h["stance"] == "participate" for h in H) / max(1, n), 3)))
        G = [h for h in gh if h["corpus"] == c]
        F = [h for h in G if h["gender"] == "F"]
        M = [h for h in G if h["gender"] == "M"]
        gend_tab.append(dict(corpus=c, female=len(F), male=len(M), female_share=round(len(F) / max(1, len(G)), 3),
                             female_per10k=round(len(F) / ntok[c] * 1e4, 1),
                             **{f"F_{k}": round(sum(h["kind"] == k for h in F) / max(1, len(F)), 3)
                                for k in ("pronoun", "generic", "own_kin", "kin", "role")},
                             F_subject=round(sum(h["role"] == "subject" for h in F) / max(1, len(F)), 3),
                             M_subject=round(sum(h["role"] == "subject" for h in M) / max(1, len(M)), 3),
                             F_object=round(sum(h["role"] == "object" for h in F) / max(1, len(F)), 3),
                             M_object=round(sum(h["role"] == "object" for h in M) / max(1, len(M)), 3),
                             F_verbs=", ".join(f"{v} {k}" for v, k in Counter(h["verb"] for h in F if h["verb"]).most_common(10)),
                             M_verbs=", ".join(f"{v} {k}" for v, k in Counter(h["verb"] for h in M if h["verb"]).most_common(10))))
    for name, tab in (("flood_by_corpus", flood_tab), ("female_by_corpus", gend_tab)):
        with open(OUT / f"{name}.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(tab[0]))
            w.writeheader()
            w.writerows(tab)
    # per leader female figures
    lead_f = []
    for s in sorted({h["speaker"] for h in gh if h["corpus"] == "tech_leaders"}):
        G = [h for h in gh if h["corpus"] == "tech_leaders" and h["speaker"] == s]
        F = [h for h in G if h["gender"] == "F"]
        M = [h for h in G if h["gender"] == "M"]
        lead_f.append(dict(speaker=s, female=len(F), female_share=round(len(F) / max(1, len(G)), 3),
                           F_subject=round(sum(h["role"] == "subject" for h in F) / max(1, len(F)), 3),
                           M_subject=round(sum(h["role"] == "subject" for h in M) / max(1, len(M)), 3),
                           F_own_kin=sum(h["kind"] == "own_kin" for h in F), F_generic=sum(h["kind"] == "generic" for h in F),
                           top_F_words=", ".join(f"{w} {k}" for w, k in Counter(h["word"] for h in F).most_common(5))))
    with open(OUT / "female_by_leader.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(lead_f[0]))
        w.writeheader()
        w.writerows(lead_f)
    lead_fl = []
    for s in sorted({h["speaker"] for h in fh if h["corpus"] == "tech_leaders"}):
        H = [h for h in fh if h["corpus"] == "tech_leaders" and h["speaker"] == s]
        lead_fl.append(dict(speaker=s, hits=len(H), **{k: sum(h["content"] == k for h in H) for k in list(CONTENT) + ["other"]},
                            threat=sum(h["stance"] == "threat" for h in H),
                            participate=sum(h["stance"] == "participate" for h in H)))
    pickle_path = OUT / "theweleit_tables.json"
    pickle_path.write_text(json.dumps(dict(deflection=drows, defl_leader=dsp, defl_ref=dref, flood=flood_tab,
                                           flood_leader=lead_fl, female=gend_tab, female_leader=lead_f), indent=1))
    print("tables written", flush=True)


if __name__ == "__main__":
    main()
