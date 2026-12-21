# Exploratory contrasts: gay vs comparison (DRAFT, 2026-12-09)

**Status:** exploratory and bottom-up. The Theweleit lexicon is still unapproved, so its results below are labelled PROVISIONAL. Everything here is descriptive and points toward close reading. It supports no claim about gay men in general.

**Question (Lucas):** which words, phrases, sentiments, metaphors or images differ between the two groups? Is there a discourse that sets the gay tech leaders apart from the others?

## Method in brief
- **Scope:** 104 interviews. Primary contrasts use in-window documents (P1 2023+, P2 2014+, P3 2014+, P4 2017+, P5 2018+); all dates is the robustness check.
- **Pairs:** for each matched pair, a weighted log-odds with an informative Dirichlet prior (Monroe et al. 2008). The prior is whole-corpus frequencies scaled to 100k tokens.
- **Across pairs:**
  - the number of pairs (of 5) where the gay speaker uses the term more;
  - a Stouffer z;
  - an exact sign-flip test, which cannot go below p = 0.0625 two-sided with 5 pairs.
- **Features:**
  - lemma unigrams, plus bigrams and trigrams;
  - Empath, a general-purpose word-category lexicon with 194 categories;
  - VADER sentiment, a standard positive/negative word-score tool, per paragraph;
  - the PROVISIONAL Theweleit fields, with the polysemous seeds removed.
- **Split test.** Is the gay/comparison split more lexically distinctive than any other way of dividing the 5 pairs? There are 16 possible splits. For each one, I count the terms whose direction is the same in all 5 pairs.

Outputs are in `analysis/outputs/contrast_*.csv`, `sentiment_*.csv` and `kwic/contrast/*.tsv`; the code is `analysis/contrast.py`.

## Headline: no group-defining lexicon at the level of words
The gay/comparison split is **not** more distinctive than an arbitrary one. By number of terms with a fully consistent direction, it ranks:
- unigrams: 4th of 16 in-window, 2nd of 16 over all dates;
- n-grams: 3rd of 16 in-window, 5th of 16 over all dates.

Splits that mix gay and comparison speakers produce as many or more consistent terms. Variation in these interviews is dominated by individuals, topics and venues (AI-lab talk, All-In banter, Thiel's theology), not by group.

## What is consistent across all 5 pairs (in-window; leads for close reading)
- **"people" is the strongest single term** (5/5 pairs, z = 9.3). Rates per 10k:

  | Pair | Gay | Comparison |
  |---|---:|---:|
  | P1 | Altman 87 | Amodei 39 |
  | P2 | Thiel 68 | Andreessen 61 |
  | P3 | Cook 75 | Nadella 25 |
  | P4 | Rabois 63 | Sacks 29 |
  | P5 | Hughes 49 | Moskovitz 47 |

  Related terms point the same way: "other people" (5/5), "your life" (5/5), "everybody" and "person" (4/5). The comparison speakers instead say more "they" (4/5, z = −6.1) and "human" (4/5, z = −4.5).
  - *Reading lead:* the gay speakers figure others as "people", a collective addressed or managed. This bears on both your intersubjectivity theme and Theweleit's mass. The KWIC file is `kwic/contrast/people.tsv`.
- **Register.**
  - Gay speakers use more past-tense narration ("it was", "there was", "would have") and more hedging ("somewhat", "suppose", "reasonable", "supposed to").
  - Comparison speakers use a more casual and technical register ("by the way", "a bunch of", "I just", "scaling laws", "compute", "cloud").
  - The technical part is plausibly topic (Amodei, Nadella and Sacks on AI policy), not group.
- **Empath:** "royalty" and "divine" are 5/5 in the gay direction, but this is an **artifact**. "Royalty" is mostly *wealth, treasury, privilege*, and "divine" is mostly *believe, true*. These two should not be read.

## PROVISIONAL Theweleit fields (unpruned seeds; low counts)
| field | pairs gay > comp | mean log rate ratio | comment |
|---|---|---|---|
| sacred_apocalyptic | 4/5 | +0.41 | Almost entirely Thiel ("antichrist" 55, "armageddon" 33, "god" 69); Cook < Nadella |
| reproductive_futurism | 3/5 | +0.45 | Driven by P1 and P5 |
| armor_containment | **0/5** | −0.38 (p = 0.06, the floor) | The *comparison* speakers use more armor words in every pair. Counts are small (7–31 hits per speaker), mostly "defend", "defense", "wall", "guardrail", "boundary", i.e. AI-safety and security policy talk |
| flood, mass, body, women | 2–3/5 | ≈ 0 | No signal |

## Sentiment (VADER, per paragraph)
There is no consistent direction: the gay speaker is more positive in 2 pairs and less positive in 3. Thiel is the most negative speaker (33% of paragraphs negative), while Rabois is more positive than Sacks.

## Sex and sexuality
These interviews almost never touch sex. Across the whole corpus there are 13 uses of "sex" and 6 of "gay". Hughes mentions his husband and marriage, and Andreessen and Thiel have a few mentions. "Thiel and Altman on sex" will therefore not come from this corpus. For that question, sex has to be read as figured: in automation, merging, uploading, bodies and control. That is the paper's own move.

## Pushback (for Lucas)
1. **The paper's thesis and this design pull in different directions.** Your notes argue that techno-fascist fantasy is *not merely* repressed homosexuality, but a death-drive and anti-intersubjective fantasy shared by the movement. One of its central images, "a country of geniuses in a datacenter", is Amodei's, a comparison-group speaker. The weak gay/comparison split is therefore evidence *for* your argument: the fantasies cross the orientation line. I'd frame the quantitative section that way, rather than hunting for a gay-specific lexicon.
2. **Paper-derived DRAFT fields added** for you to prune in `lexicon_review_DRAFT.xlsx`, which is now 746 rows:
   - automation_dead_labor
   - singularity_transcendence
   - intersubjectivity_other
   - self_control_affect
   - sex_sexuality

   Some are thin: "upload" has 5 hits, "immortal" 3 and "intimacy" 0.
3. **"people" vs "they"/"human"** is the one robust lexical contrast. It needs close reading before any interpretation.
4. **The EA fiction in your notes** (HPMOR, Yudkowsky) is written fiction by authors outside the roster, so it is out of scope for this corpus. It would need to be a separate, clearly marked comparison text.
