"""Stage 4.2: expand the DRAFT seed lexicons with nearest-neighbour candidates.

Two embedding sources, listed separately so Lucas can see where a candidate came from:
  - glove: pretrained GloVe (wiki+gigaword, 100d) - general-English neighbours
  - corpus: word2vec trained on this corpus' lemmas - corpus-specific usage (noisy: ~0.7M tokens)
A candidate is listed only if its lemma occurs >= MIN_FREQ times in the corpus and is not already a seed.
Candidates are ranked by mean cosine similarity to the field's seeds (centroid), then individual seeds.

Output: analysis/lexicons/semantic_fields_DRAFT.yaml (seeds untouched; candidates under `candidates:`).
Nothing here is final: Lucas prunes.
"""
import json
from collections import Counter
from pathlib import Path

import numpy as np
import yaml
from gensim.models import KeyedVectors, Word2Vec

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / "analysis" / "cache"
OUT = ROOT / "analysis" / "lexicons" / "semantic_fields_DRAFT.yaml"
MIN_FREQ = 5
TOPN = 40          # candidates kept per field per source
FUNCTION_POS = {"DET", "PRON", "AUX", "ADP", "CCONJ", "SCONJ", "PART", "NUM", "INTJ", "PROPN", "X", "SYM"}

SEEDS = yaml.safe_load("""
flood_dissolution: [flood, wave, tide, tsunami, deluge, flow, stream, torrent, liquid, melt, dissolve, drown, swamp, overwhelm, explosion, explode, chaos, collapse]
armor_containment: [hard, harden, steel, iron, armor, shield, wall, fortress, discipline, control, contain, containment, guardrail, alignment, boundary, defend, defense, secure, build, builder]
mass_crowd: [mass, masses, mob, crowd, herd, normie, populist, public, rabble, horde, swarm]
body_mortality: [body, flesh, blood, biology, death, die, dying, mortal, immortality, aging, disease, cure, longevity]
reproductive_futurism: [child, children, kid, kids, baby, future, generation, generations, legacy, descendant, birth, born, create, creation, raise, parent, father, mother]
women_figured: [woman, women, wife, mother, sister, girl, girlfriend, daughter, female, feminine]
sacred_apocalyptic: [god, gods, divine, salvation, apocalypse, antichrist, armageddon, heaven, utopia, abundance, transcend, eschatology]
# --- DRAFT fields proposed from Lucas's paper notes (2026-12-09), seeds chosen by the coordinator; Lucas to approve ---
automation_dead_labor: [automate, automation, replace, labor, labour, worker, workforce, job, agent, datacenter, robot, machine, autonomous, headcount]
singularity_transcendence: [singularity, superintelligence, agi, upload, merge, simulation, digital, posthuman, transhuman, immortal, uploading, consciousness]
intersubjectivity_other: [relationship, intimacy, connection, loneliness, lonely, empathy, other, stranger, friendship, friend, love, conversation, together, community]
self_control_affect: [impulse, emotion, emotional, desire, pleasure, anxiety, fear, shame, feel, feeling, vulnerable, vulnerability, restraint, discipline]
sex_sexuality: [sex, sexual, sexuality, gay, straight, dating, date, marriage, married, husband, romance, romantic, porn, erotic]
""")


def load_docs():
    return [json.loads(l) for l in open(CACHE / "tokens.jsonl", encoding="utf-8")]


def main():
    docs = load_docs()
    lemma_freq, lemma_pos = Counter(), {}
    sents = []
    for d in docs:
        lem = [t[1] for t in d["tokens"] if t[3]]
        lemma_freq.update(lem)
        for t in d["tokens"]:
            lemma_pos.setdefault(t[1], Counter())[t[2]] += 1
        sents += [lem[i:i + 200] for i in range(0, len(lem), 200)]
    content = {w for w, c in lemma_freq.items()
               if c >= MIN_FREQ and len(w) > 2 and lemma_pos[w].most_common(1)[0][0] not in FUNCTION_POS}

    glove = KeyedVectors.load_word2vec_format(str(CACHE / "glove100.gz"), binary=False)
    w2v = Word2Vec(sents, vector_size=100, window=5, min_count=MIN_FREQ, sg=1, epochs=30, seed=1, workers=1).wv

    def neighbours(kv, seeds):
        s = [w for w in seeds if w in kv.key_to_index]
        if not s:
            return [], []
        cen = np.mean([kv.get_vector(w, norm=True) for w in s], axis=0)
        cen /= np.linalg.norm(cen)
        cand = [w for w in content if w in kv.key_to_index and w not in seeds]
        M = np.stack([kv.get_vector(w, norm=True) for w in cand])
        sims = M @ cen
        order = np.argsort(-sims)[:TOPN]
        return [{"word": cand[i], "sim": round(float(sims[i]), 3), "corpus_freq": lemma_freq[cand[i]]}
                for i in order], [w for w in seeds if w not in kv.key_to_index]

    out = {"_status": "DRAFT - candidates for Lucas to prune; nothing here is approved",
           "_method": __doc__.strip(),
           "fields": {}}
    for field, seeds in SEEDS.items():
        seed_lemmas = sorted({w for w in seeds})
        g, g_missing = neighbours(glove, seed_lemmas)
        c, c_missing = neighbours(w2v, seed_lemmas)
        out["fields"][field] = {
            "seeds": seeds,
            "seed_corpus_freq": {w: lemma_freq.get(w, 0) for w in seeds},
            "candidates": {"glove": g, "corpus_w2v": c},
            "notes": f"seeds absent from corpus w2v vocab (freq<{MIN_FREQ}): {c_missing}" if c_missing else "",
        }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("# DRAFT - semantic fields lexicon. Lucas prunes; do not treat as final.\n"
                   + yaml.safe_dump(out, sort_keys=False, allow_unicode=True, width=110), encoding="utf-8")
    print(f"-> {OUT}")


if __name__ == "__main__":
    main()
