"""Close-reading packet (DRAFT) for the agency pattern in results/THEMES_FROM_NOTES.md section 1.

Collects whole sentences in which
  A. a MACHINE noun is the grammatical subject of a mind/agency verb (think, want, learn, decide, teach, behave...)
  B. a MACHINE noun is the subject of a work verb (write, generate, do, help, build, replace...)
  C. a HUMAN noun is the object of a managerial verb (tell, convince, force, replace, empower, hire...)
  D. a HUMAN noun is the subject of a desire/affect verb (want, feel, love, care, worry, deserve...)
and per-speaker rates so the gay/comparison question can be checked pair by pair.

Outputs (private, contain short corpus excerpts):
  analysis/annotation/agency_packet_DRAFT.csv   every hit, with an empty code column for Lucas
  results/AGENCY_PACKET.md                       stratified reading sample + per-speaker table
"""
import csv
import math
import random
from collections import Counter, defaultdict
from pathlib import Path

import spacy

ROOT = Path(__file__).resolve().parents[1]
MACHINE = {"ai", "model", "agent", "system", "machine", "robot", "computer", "algorithm", "superintelligence", "agi",
           "gpt", "chatgpt", "claude", "copilot", "intelligence", "llm", "bot", "chatbot", "network"}
HUMAN = {"people", "person", "human", "humanity", "worker", "employee", "kid", "child", "user", "customer", "man",
         "woman", "individual", "student", "everybody", "everyone", "society", "citizen", "doctor", "teacher", "team"}
MIND = {"think", "want", "know", "understand", "learn", "decide", "believe", "feel", "care", "choose", "figure",
        "realize", "plan", "teach", "behave", "lie", "deceive", "refuse", "reason", "remember", "notice", "try",
        "need", "like", "love", "hate", "fear", "worry", "see", "imagine", "dream"}
WORK = {"write", "generate", "do", "help", "build", "replace", "produce", "create", "code", "work", "run", "make",
        "solve", "discover", "design", "automate", "perform", "handle", "manage", "serve", "answer", "invent"}
MANAGE = {"tell", "teach", "hire", "encourage", "treat", "enable", "force", "convince", "replace", "recruit", "empower",
          "attract", "protect", "coach", "lift", "train", "manage", "motivate", "persuade", "fire", "push", "serve",
          "educate", "inspire", "nudge", "control", "displace", "retrain", "reskill", "organize", "lead", "pay"}
AFFECT = {"want", "feel", "love", "care", "worry", "deserve", "fear", "hate", "like", "enjoy", "laugh", "hope",
          "need", "desire", "suffer", "trust", "believe", "buy", "pay", "spend", "use"}
PAIRS = {"P1": ("altman", "amodei"), "P2": ("thiel", "andreessen"), "P3": ("cook", "nadella"),
         "P4": ("rabois", "sacks"), "P5": ("hughes", "moskovitz")}


def main():
    random.seed(5)
    nlp = spacy.load("en_core_web_sm", disable=["ner"])
    man = list(csv.DictReader(open(ROOT / "data" / "manifest.csv", encoding="utf-8")))
    hits = []
    tokens = Counter()
    for r in man:
        txt = (ROOT / "data" / "text" / r["speaker"] / f"{r['doc_id']}.txt").read_text(encoding="utf-8")
        for doc in nlp.pipe(txt.split("\n\n"), batch_size=64):
            tokens[r["speaker"]] += sum(1 for t in doc if not (t.is_space or t.is_punct))
            for t in doc:
                L, v = t.lemma_.lower(), t.head
                V = v.lemma_.lower()
                if v.pos_ not in ("VERB", "AUX"):
                    continue
                cat = None
                if t.dep_ == "nsubj" and L in MACHINE:
                    cat = "A_machine_mind" if V in MIND else ("B_machine_work" if V in WORK else None)
                elif t.dep_ in ("dobj",) and L in HUMAN and V in MANAGE:
                    cat = "C_human_managed"
                elif t.dep_ == "nsubj" and L in HUMAN and V in AFFECT:
                    cat = "D_human_affect"
                if not cat:
                    continue
                sent = t.sent.text.strip().replace("\n", " ")
                if len(sent.split()) > 70:
                    i = t.i - t.sent.start
                    w = sent.split()
                    sent = "… " + " ".join(w[max(0, i - 30):i + 35]) + " …"
                hits.append({"category": cat, "speaker": r["speaker"], "group": r["group"], "pair": r["pair_id"],
                             "doc_id": r["doc_id"], "date": r["date"], "venue": r["venue"],
                             "noun": t.text, "verb": V, "sentence": sent,
                             "LUCAS_code": "", "LUCAS_note": ""})
    out = ROOT / "analysis" / "annotation" / "agency_packet_DRAFT.csv"
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(hits[0].keys()))
        w.writeheader()
        w.writerows(hits)

    # ---- per-speaker rates and pair comparison ----
    cnt = defaultdict(Counter)
    for h in hits:
        cnt[h["speaker"]][h["category"]] += 1
    cats = ["A_machine_mind", "B_machine_work", "C_human_managed", "D_human_affect"]
    lines = ["# Agency close-reading packet (DRAFT, exploratory)", "",
             "Source code: `analysis/agency_packet.py`. All hits (with empty `LUCAS_code` / `LUCAS_note` columns) are in "
             "`analysis/annotation/agency_packet_DRAFT.csv`. The parse is automatic (spaCy `en_core_web_sm`), so some hits are misparsed; "
             "code those as `x`.", "",
             "Categories:",
             "- **A machine_mind**: a machine noun (AI, model, agent, system…) is the subject of a mind/agency verb (think, want, learn, decide, teach, behave…)",
             "- **B machine_work**: a machine noun is the subject of a work verb (write, generate, do, help, build, replace…)",
             "- **C human_managed**: a human noun (people, workers, users, kids…) is the direct object of a managerial verb (tell, convince, force, replace, empower, hire…)",
             "- **D human_affect**: a human noun is the subject of a desire/affect/consumption verb (want, feel, love, care, buy, use…)", "",
             "## Per speaker (rate per 10k tokens; raw count in brackets)", "",
             "| speaker | group | " + " | ".join(cats) + " | A share of machine-subject hits |",
             "|---|---|" + "---|" * (len(cats) + 1)]
    share = {}
    for s in [x for p in PAIRS.values() for x in p]:
        c = cnt[s]
        share[s] = c["A_machine_mind"] / max(1, c["A_machine_mind"] + c["B_machine_work"])
        grp = "gay" if s in [p[0] for p in PAIRS.values()] else "comparison"
        lines.append(f"| {s} | {grp} | " + " | ".join(f"{c[k] / tokens[s] * 1e4:.2f} ({c[k]})" for k in cats)
                     + f" | {share[s]:.2f} |")
    lines += ["", "## Pair by pair (gay minus comparison, per 10k)", "",
              "| measure | " + " | ".join(PAIRS) + " | pairs where gay > comparison |", "|---|" + "---|" * 6]
    for k in cats:
        diffs = [cnt[g][k] / tokens[g] * 1e4 - cnt[c][k] / tokens[c] * 1e4 for g, c in PAIRS.values()]
        lines.append(f"| {k} | " + " | ".join(f"{d:+.2f}" for d in diffs) + f" | {sum(d > 0 for d in diffs)}/5 |")
    diffs = [share[g] - share[c] for g, c in PAIRS.values()]
    lines.append("| A share | " + " | ".join(f"{d:+.2f}" for d in diffs) + f" | {sum(d > 0 for d in diffs)}/5 |")
    lines += ["", "Note: this is all dates (not era-windowed). Machine talk depends heavily on topic: the AI-lab CEOs "
              "(Altman, Amodei, Nadella) produce most of A and B.", ""]

    # ---- reading sample: per category, up to 3 per speaker, verbs spread ----
    for k in cats:
        lines += [f"## {k}: reading sample", ""]
        pool = [h for h in hits if h["category"] == k]
        vc = Counter(h["verb"] for h in pool)
        lines.append("Top verbs: " + ", ".join(f"{v} ({n})" for v, n in vc.most_common(15)) + "")
        lines.append("")
        by = defaultdict(list)
        for h in pool:
            by[h["speaker"]].append(h)
        for s in sorted(by):
            pick, seen = [], set()
            for h in random.sample(by[s], len(by[s])):
                if h["verb"] in seen and len(by[s]) > 6:
                    continue
                seen.add(h["verb"])
                pick.append(h)
                if len(pick) == 3:
                    break
            for h in pick:
                lines.append(f"- **{s}** ({h['date'][:4]}, {h['venue'][:40]}) *{h['noun']} → {h['verb']}*: {h['sentence']}")
        lines.append("")
    (ROOT / "results" / "AGENCY_PACKET.md").write_text("\n".join(lines), encoding="utf-8")
    print(len(hits), Counter(h["category"] for h in hits))


if __name__ == "__main__":
    main()
