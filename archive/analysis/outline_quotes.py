"""Candidate roster quotes for the paper outline (DRAFT, exploratory).

For each outline section, score every 12-40-word sentence in the roster texts (data/text/<slug>/*.txt) by hits
on that section's words or grammar, and write the top candidates per section to
analysis/annotation/outline_quote_candidates_DRAFT.csv. Lucas (and Claude, as a first pass) pick from these;
nothing here is a finding. Lexicons are reused from reference/leaders_vs_reference.py and
reference/format_matched.py; the machine-as-agent rule is the one in format_matched.parse_counts.
"""
import csv
import re
import sys
from collections import defaultdict
from pathlib import Path

import spacy

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "reference"))
sys.path.insert(0, str(ROOT / "analysis"))
import leaders_vs_reference as L  # noqa: E402
from agency_packet import MACHINE, WORK  # noqa: E402

S = L.SETS
FEMALE = {"woman", "women", "wife", "mother", "mom", "daughter", "sister", "girl", "girlfriend", "grandmother",
          "grandma", "aunt", "female", "lady", "she", "her", "hers", "herself"}
SENT_SPLIT = re.compile(r"(?<=[.!?])\s+|\n+")
OUT = ROOT / "analysis" / "annotation" / "outline_quote_candidates_DRAFT.csv"
TOP = 15

RX = {
    "I_hook": r"\bdemocra\w*|\bfreedom\b|\blibertarian\w*|\bpolitics\b|\bvoters?\b",
    "IV3_touch": r"\btouch\w*|\bcontrol\w*|\bcontact\b|\bfriction\b|\bcode is\b|\blaws? of\b",
    "V1_idea": r"\bgod\b|\binevitab\w*|\bsingularity\b|\bprogress\b|\bdestiny\b|\breligio\w*|\bantichrist\b|"
               r"\bapocalyp\w*|\bmessia\w*|\bsalvation\b|\bfaith\b",
    "V2_leader": r"\bfounders?\b|\banyone can\b|\bstart (?:a|your own) company\b|\bgenius\w*\b|\bhero\w*\b|"
                 r"\bgreat (?:man|men|people)\b|\bagency\b",
    "V5_death": r"\bimmortal\w*|\baging\b|\bageing\b|\blongevity\b|\bupload\w*|\bcryonic\w*|\blive forever\b|"
                r"\bdeath\b|\bdie\b|\bdying\b|\bmortality\b",
    "V3_inevitable": r"\binevitab\w*|\bit(?:'s| is) going to happen\b|\bwill happen\b|\bno stopping\b|\bunstoppable\b",
}


def lex_score(sent, words):
    return sum(1 for t in sent if t.lemma_.lower() in words or t.lower_ in words)


def main():
    nlp = spacy.load("en_core_web_sm", disable=["ner"])
    man = list(csv.DictReader(open(ROOT / "data" / "manifest.csv", encoding="utf-8")))
    cands = defaultdict(list)
    for r in man:
        text = (ROOT / "data" / "text" / r["speaker"] / f"{r['doc_id']}.txt").read_text(encoding="utf-8")
        sents = [s.strip() for s in SENT_SPLIT.split(text) if 12 <= len(s.split()) <= 40]
        meta = dict(doc_id=r["doc_id"], speaker=r["speaker"], venue=r["venue"], date=r["date"],
                    transcript_quality=r["transcript_quality"])
        for s, sp in zip(sents, nlp.pipe(sents, batch_size=128)):
            low = s.lower()
            sc = {
                "IV1_women": lex_score(sp, FEMALE),
                "IV2_emotion": lex_score(sp, S["emotion words"]),
                "IV2_body": lex_score(sp, S["body:limbs/torso"]),
                "IV4_future": sum(1 for t in sp if t.tag_ == "MD" and t.lower_ in ("will", "'ll", "’ll"))
                + len(re.findall(r"\bgoing to\b|\bin (?:ten|twenty|\d+) years\b|\bthe future\b", low)),
                "V3_machine": sum(1 for t in sp if t.dep_ == "nsubj" and t.lemma_.lower() in MACHINE
                                  and t.head.lemma_.lower() in WORK),
                "V3_hedge": lex_score(sp, S["hedges"]) if re.search(RX["V3_inevitable"], low) else 0,
                "V4_humanity": lex_score(sp, S["noun: human/humanity"]),
            }
            for k, rx in RX.items():
                if k != "V3_inevitable":
                    sc[k] = len(re.findall(rx, low))
            for k, v in sc.items():
                if v:
                    cands[k].append(dict(section=k, score=v, words=len(s.split()), sentence=s, **meta))
    rows = []
    for k, lst in sorted(cands.items()):
        lst.sort(key=lambda d: (-d["score"], d["transcript_quality"] != "published", d["words"]))
        per_spk = defaultdict(int)
        for d in lst:                       # spread across speakers: at most 3 per speaker per section
            if per_spk[d["speaker"]] < 3:
                rows.append(d)
                per_spk[d["speaker"]] += 1
            if sum(per_spk.values()) >= TOP:
                break
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(f"{len(rows)} candidates in {len(cands)} sections -> {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
