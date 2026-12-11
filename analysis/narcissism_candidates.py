"""GloVe nearest-neighbour candidates for the DRAFT narcissism lemma lists (Lucas prunes; none are counted).

Writes analysis/lexicons/narcissism_candidates_DRAFT.yaml. Same method as analysis/expand_lexicon.py (GloVe source
only): candidates are content lemmas with corpus frequency >= 5, ranked by cosine to the list's centroid.
"""
from collections import Counter
from pathlib import Path

import numpy as np
import yaml
from gensim.models import KeyedVectors

import expand_lexicon as E

ROOT = Path(__file__).resolve().parents[1]
LEX = yaml.safe_load(open(ROOT / "analysis" / "lexicons" / "narcissism_DRAFT.yaml"))
OUT = ROOT / "analysis" / "lexicons" / "narcissism_candidates_DRAFT.yaml"


def main():
    freq, pos = Counter(), {}
    for d in E.load_docs():
        for t in d["tokens"]:
            if t[3]:
                freq[t[1]] += 1
            pos.setdefault(t[1], Counter())[t[2]] += 1
    content = {w for w, c in freq.items() if c >= E.MIN_FREQ and len(w) > 2
               and pos[w].most_common(1)[0][0] not in E.FUNCTION_POS}
    kv = KeyedVectors.load_word2vec_format(str(E.CACHE / "glove100.gz"), binary=False)
    out = {"_status": "DRAFT - GloVe candidates for Lucas to prune; not used in any count", "lists": {}}
    for name, seeds in LEX["lemma"].items():
        s = [w for w in seeds if w in kv.key_to_index]
        cen = np.mean([kv.get_vector(w, norm=True) for w in s], axis=0)
        cen /= np.linalg.norm(cen)
        cand = [w for w in content if w in kv.key_to_index and w not in seeds]
        sims = np.stack([kv.get_vector(w, norm=True) for w in cand]) @ cen
        out["lists"][name] = [{"word": cand[i], "sim": round(float(sims[i]), 3), "corpus_freq": freq[cand[i]]}
                              for i in np.argsort(-sims)[:25]]
    OUT.write_text("# DRAFT - narcissism lexicon candidates. Lucas prunes.\n"
                   + yaml.safe_dump(out, sort_keys=False, allow_unicode=True, width=110), encoding="utf-8")
    print("->", OUT)


if __name__ == "__main__":
    main()
