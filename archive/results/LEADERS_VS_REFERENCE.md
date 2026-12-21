# Leaders vs other interviewees: EXPLORATORY

Scripts: `reference/leaders_vs_reference.py` `reference/hands_strict.py` and `reference/ceo_compare.py`. Tables are in `reference/outputs/lvr_*.csv` and `hands_strict.txt`.

> **Update (CEO comparison, §3):** against other CEOs, most of the "leader-specific" findings in §1–2 turn out to be
> **executive register**, not something about these ten. The skinless body, low "they", few deaths, *embrace* with no
> person as its object: all of these hold for CEOs generally, tech and non-tech alike. What survives against every CEO
> corpus: **certainty markers** and, less firmly, negation. Read §1–2 with §3 in mind.

**Corpora.** The 10 leaders (104 docs, 672k words) are compared with four reference corpora:
- **tt**: same-show guests who talk about tech/science (13 episodes)
- **nt**: same-show guests on other topics (50 episodes)
- **NPR** and **CNN**: interviewee turns, 2014–2020

**Method.** Rates are per 10k tokens. Each reference corpus gets a 95% bootstrap CI over its documents. "k/10 below" counts how many of the 10 leaders sit individually below that CI.

**How to read it.** **tt is the key comparison.** It holds the same shows and the same tech subject matter, so a gap that survives against tt is not just "talking about AI".

## 1. Touch vs hands vs skin/body

| per 10k | leaders | tt | nt | NPR | CNN | leaders below tt / nt |
|---|---|---|---|---|---|---|
| touch verbs (touch/hold/grab/hug/kiss/squeeze…) | 1.4 | 1.3 | 1.9 | 3.0 | 2.4 | 3 / 3 |
| hands, strict (idioms out) | 0.57 | 0.43 | 1.64 | 1.09 | 1.91 | n/a (2 leaders at 0) |
| possessive hands ("my/their hands") | 0.24 | 0.20 | 0.76 | 1.01 | 0.88 | n/a |
| skin/flesh/finger/palm/fist | 0.2 | 0.8 | 1.1 | 1.2 | 0.8 | **9 / 9** |
| face/eyes/mouth/lips | 1.9 | 4.1 | 5.5 | 4.8 | 5.6 | **7 / 9** |
| inner body (blood/bone/muscle/breath/tears) | 0.6 | 0.9 | 3.6 | 2.6 | 2.7 | 3 / 9 |
| taste/smell | 0.2 | 0.9 | 0.5 | 0.6 | 0.3 | **8 / 8** |
| "body/bodies" | 0.7 | 1.9 | 1.5 | 1.4 | 1.4 | 5 / 7 |
| brain | 0.9 | 2.5 | 3.1 | 0.6 | 0.4 | 7 / 8 |
| death words | 2.1 | 3.4 | 11.4 | 7.2 | 8.0 | 6 / 10 |

The body measures fall into three layers.

1. **The verb of touch is intact.** Leaders say *touch/hold/grab* about as often as anyone. What changes is the object: things, products and topics rather than people.
   - From `TOUCH_REFERENCE.md`: *embrace* takes a person as its object 0 of 23 times for the leaders, against 21 of 94 in the reference corpora (p = 0.012).
   - 40% of leader *touch* is "touch on / touch base".
2. **The hand is scarce, but in the same way it is in all tech talk.**
   - The strict count removes "on one hand", "in the hands of", "all-hands", "raise your hand" and verb uses of *hand*. It leaves the leaders at 0.57, close to the tech guests (0.43) and about a third of everyone else.
   - Thiel and Nadella have zero literal hands.
   - The earlier looser count, which made hands look ordinary, was inflated by idioms.
   - Conclusion: the missing hand is a genre or topic effect shared with the tech guests, not something specific to these leaders.
3. **The receiving surfaces of the body are missing beyond what tech talk explains.**
   - Skin, fingers, face, mouth, and taste/smell all fall below even the tech guests, and nearly every leader does so individually (7–9 of 10).
   - These are the parts of the body that are touched, looked at or taken in, as opposed to the hand that acts.
   - The inner body (blood, breath, tears) and death are low against general speech but close to the tech guests, so they are only partly leader-specific.

So the **gap** is this. Touch survives as an operation, a verb applied to things. The surface where one is touched (skin, face, mouth) is the part that is gone. That is the cleanest version of the "displacement of touch" lead. The one-sentence version is: *touch without skin*.

Caveats:
- Counts are small (skin/finger totals are about 13 tokens for the leaders).
- Interviewer topic steering is not controlled beyond the tt comparison.

## 2. Other leader-vs-interviewee differences

### Survive against the tech guests (leader-specific, ≥7/10 leaders consistent)

| per 10k | leaders | tt | nt | NPR | CNN | leaders above tt |
|---|---|---|---|---|---|---|
| **I** | 300 | 188 | 245 | 256 | 256 | 8/10 |
| **they** (lower) | 97 | 160 | 159 | 161 | 129 | 7/10 below |
| **people** | 59 | 33 | 49 | 51 | 47 | 7/10 |
| **think** | 109 | 65 | | | | 8/10 |
| **certainty** (*clearly, obviously, definitely, absolutely…*) | 46 | 28 | 39 | 40 | 40 | 8/10 |
| **human/humanity** (lower) | 9.7 | 22 | 9.0 | 2.9 | 2.2 | 9/10 below |

- **The "I/they" pattern is not a gay/comparison difference.** It separates the leaders from every other kind of interviewee, tech guests included. The leaders speak as "I" and about "people", and seldom about a specific "they".
- **"people" replaces "they".** In-group and out-group become an aggregate mass. This connects directly to the mass/crowd field, with Theweleit's masses as an undifferentiated "people".
- **"I think" plus certainty markers.** Opinions are framed as personal and then made emphatic. Hedges are no higher than among the tech guests (83 vs 82.5), so this is not caution.
- **"human/humanity" is lower than among the tech guests.** "Humanity" is AI-researcher vocabulary. The leaders say "people" instead.
- **Keyness against tt.** The words that rise for 8–10 of 10 leaders are *business, company, product, market, founder, team, startup, investor, valley, always, everybody, great, new*. Leader talk is firm talk, and the abstract-technical words fall: *AI, training, system, algorithm, math*. Two quantifier-like words stand out, *always* (10/10) and *everybody* (8/10). They fit the certainty finding: totalising quantifiers.

### Shared with tech talk (lower than general speech, but tech guests are just as low)

- **he/she and named others.** Leaders 31, tt 18, general speech 113–143. Others appear as categories, not as individuals.
- **Family words.** Leaders 7.8, tt 3.3, general 21–32.
- **Emotion words.** Leaders 10, tt 5, general 15–18. The leaders actually use more emotion words than the tech guests.
- **Past tense.** Leaders 20%, tt 15%, general 24–28%. Tech talk is future-facing, and the leaders sit between the two.
- **Empath categories.** Water, ocean, beach, swimming, sailing, animal, plant and military are all low, against both tech and nontech guests. The water and animal gap is worth noting next to Theweleit's floods. The leaders do not use the elemental vocabulary of flow, as nouns at least, even compared with scientists.

### Leaders above general speech but not above the tech guests

- Hedges (83 vs 35–59 in general speech).
- Future markers.
- Scale/growth.
- Numbers.
- **Money** (32 vs 11–16) is above *both* guest corpora for 4 leaders vs tt and 10 vs nt. It is the investors and CEOs who drive it.

## Pushback / limits

- The reference guests are a mix of scientists, historians and writers, not executives. "Leader-specific" may partly mean **executive or investor talk**: business, product and money words, "I think", certainty. A corpus of non-gay, non-tech executives (for example, CEO interviews from the same shows) would separate *leader* from *executive*. I have not built one.
- Gay/comparison plays no role here. None of these differences split by group in the earlier analyses: the 5/5-pair tests were for "people", and the "I" pattern was mixed.
- These results are descriptive and exploratory. They are meant to direct the close reading (KWIC for skin/face absences, *embrace* objects, "people" vs "they").

## 3. Against CEOs: tech/AI vs non-tech (added 2026-12-10)

New reference corpora (CEO turns only; nobody from the roster; Musk excluded):
- **ECW**: Economic Club of Washington on-stage interviews, all with the same interviewer (David Rubenstein), with published transcripts (PDF).
  - **Tech CEOs**: 15 events, 93k words (Bezos, Gates ×2, Ballmer, Schmidt, Dell, Rometty, Otellini, Gelsinger, Benioff, Mollenkopf, Khosrowshahi, Lores, Tan, Allaire).
  - **Non-tech CEOs**: 66 events, 381k words (Dimon, Barra, Buffett, Fink, Fraser, Solomon, Bastian and others).
  - Dates run from 2009 to 2026. Prepared speeches inside events were dropped and only the Q&A kept.
  - Verbatim check: 486/486.
- **Tech/AI-CEO podcasts**: the same shows as the leaders.
  - 12 episodes, 136k words, 9 CEOs: Zuckerberg ×3, Hassabis ×2, Collison ×2, Bezos, Pichai, Srinivas, Huang, Armstrong.
  - Only the CEO's own turns are kept.
- Classification is by hand, in `reference/ceo_classes.py` and `reference/build_guests.py`.
- Table: `reference/outputs/ceo_compare.tsv`.

| per 10k | leaders | tech-CEO pod | tech CEO (ECW) | non-tech CEO (ECW) | leaders below/above: pod / ECW-tech / ECW-nontech |
|---|---|---|---|---|---|
| skin/flesh/finger/palm | 0.2 | 0.6 | 0.1 | 0.2 | 4/0 · 0/1 · 5/1 |
| face/eyes/mouth | 1.9 | 2.4 | 2.0 | 2.5 | 1/1 · 0/1 · 6/1 |
| taste/smell | 0.2 | 0.4 | 0.3 | 0.3 | 0/0 · 0/2 · 4/2 |
| inner body | 0.6 | 0.4 | 0.4 | 1.4 | 3/4 · 0/3 · 7/1 |
| limbs/torso | 11.1 | 10.7 | 10.4 | 17.7 | 1/4 · 0/3 · **10/0** |
| hands (strict) | 0.57 | 1.18 | 0.54 | 1.05 | |
| touch verbs | 1.4 | 1.1 | 0.9 | 1.7 | 2/5 · 0/5 · 3/2 |
| death words | 2.1 | 1.6 | 2.2 | 1.6 | 0/4 · 3/1 · 3/4 |
| **certainty** | **46.3** | 37.1 | 32.2 | 33.6 | 2/6 · 1/**8** · 2/**8** |
| negation | 103 | 81 | 73 | 79 | 0/4 · 0/8 · 2/8 |
| hedges | 83.5 | 69.7 | 50.9 | 36.2 | 2/1 · 0/6 · 0/10 |
| I | 300 | 245 | 342 | 323 | 1/7 · 3/0 · 4/1 |
| we | 189 | 195 | 251 | 320 | 5/3 · 6/1 · 9/0 |
| they | 97 | 93 | 100 | 102 | 3/4 · 3/3 · 4/4 |
| people | 59 | 50 | 40 | 43 | 2/2 · 2/7 · 2/7 |
| human/humanity | 9.7 | 11.7 | 2.7 | 1.7 | 6/1 · 1/7 · 0/7 |
| family words | 7.8 | 4.4 | 27.6 | 20.9 | 2/5 · 9/0 · 10/0 |
| money | 31.6 | 16.9 | 45.8 | 51.7 | 0/5 · 6/1 · 7/1 |
| past share % | 19.7 | 16.2 | 25.4 | 27.0 | 0/7 · 8/0 · 9/0 |

### What changes

1. **"Touch without skin" belongs to CEOs in general.**
   - Every CEO corpus is as skinless, faceless, tasteless and deathless as the leaders.
   - At ECW, skin/fingers run 0.1–0.2 per 10k for both tech and non-tech CEOs.
   - Across 11 CEO uses of *embrace*, the objects are tools, technologies, "the fact that"; never a person.
   - So the displacement of touch is a feature of the executive's public speech, not of these ten, and not of any subgroup among them.
   - For the paper this may be the better claim: it is a Theweleitian point about an armoured *role*, and it rests on a reference population of about 100 CEOs.
   - The one industry gradient: non-tech CEOs talk more of limbs and the inner body (17.7 vs 10.4; 1.4 vs 0.4). The leaders sit with the tech CEOs, below the non-tech CEOs on limbs 10/10.
2. **Low "they" is role, not person.** Every CEO corpus is at about 100, against about 160 in general speech. CEOs speak as "we" (the firm) and "I". The leaders are actually below the non-tech CEOs on "we" (9/10).
3. **"I" is venue-dependent.** Rubenstein's biographical questions push ECW CEOs higher than the leaders. On the same podcasts, the leaders say "I" more than the tech CEOs (7/10).
4. **"people" and "human/humanity" are tech-podcast/AI discourse.**
   - The leaders exceed the ECW CEOs on both (7/10).
   - They do not exceed the tech CEOs on the same shows (2/10 and 1/10).
5. **What survives everywhere: certainty, then negation.**
   - Leaders: 46 per 10k (CI 43–50). Tech-CEO pod: 37. ECW: 32–34.
   - 8/10 leaders are above both ECW CIs; 6/10 are above the tech-CEO-pod CI.
   - Paired with heavy hedging (a podcast trait), this gives an emphatic-and-qualified style: *clearly, obviously, absolutely* next to *sort of, I think*.
   - This is the most robust leader-specific finding so far, and worth a KWIC packet.
6. **Venue dwarfs industry.**
   - Tech and non-tech CEOs under the same interviewer barely differ: only fewer "we", fewer limbs, more future markers among the tech CEOs.
   - On-stage ECW vs podcast moves many measures by a factor of 2–6: money, numbers, family, he/she, past tense.
   - The family-word and past-tense gaps in §2 are therefore mostly interviewer/venue effects. Rubenstein asks about parents and careers.

### Limits

- ECW events are on-stage, in front of an audience, mostly before 2020, with one interviewer's style.
- The tech-CEO podcast set is 9 people.
- Gates appears twice; Tan (YC) and Allaire (Circle) are borderline "CEO" choices.
- The classification is mine, and Lucas should check it.
- Rates are pooled; the per-CEO spread is not yet tested.

## 4. Investor baseline and era check (added 2026-12-10)

### Investor corpus

These are investors (not on the roster) on the same shows, keeping only the investor's own turns: 10 episodes, 110k words, verbatim 60/60.
- **VC/angel:** Hoffman, Srinivasan, Graham, Moritz and Gross (CWT); Friedman (Dwarkesh).
- **Fund:** Dalio, Rubenstein and Asness (CWT); Ackman (Lex).
- **Excluded as borderline:** Saylor, Aschenbrenner, Hobart.
- Configuration: `reference/build_guests.py` (`INVESTOR`).

This is the role-matched baseline for the roster's four investors (Thiel, Andreessen, Rabois, Sacks). The tech-CEO podcast set is the baseline for the six operators (Altman, Amodei, Cook, Nadella, Hughes, Moskovitz).

| per 10k | investors [95% CI] | tech-CEO pod [CI] | roster investors: Thiel / Andreessen / Rabois / Sacks | roster operators: Altman / Amodei / Cook / Nadella / Hughes / Moskovitz |
|---|---|---|---|---|
| certainty | 36.5 [29.7–49.1] | 37.1 [32.1–43.0] | **65.5** / 48.2 / **54.2** / 44.4 | **48.0** / 28.7 / **54.2** / 40.3 / 25.3 / 39.6 |
| hedges | 75.2 [62–91] | 69.7 [51–92] | **154.7** / 70.4 / 75.4 / 58.2 | 91.3 / 75.5 / 51.9 / 51.2 / 55.9 / 66.5 |
| I | 321.7 [290–372] | 245.3 [207–283] | *223.7* / *201.8* / 309.0 / *270.0* | **393.6** / **294.0** / **342.3** / **311.6** / **329.8** / **344.2** |
| they | 149.3 [127–163] | 93.4 [81–107] | *74.8* / 129.9 / *105.8* / 164.0 | 71.9 / 97.7 / 115.4 / 64.0 / 92.1 / 132.9 |
| money | 65.8 [36–88] | 16.9 [10–24] | *19.0* / 58.3 / 47.4 / 37.9 | 18.9 / 24.7 / 17.9 / 21.4 / 74.7 / 19.1 |
| skin/finger | 0.2 | 0.6 | 0.1 / 0.3 / 0.0 / 0.8 | all 0.0–0.3 |

**Bold** marks a speaker above the role-matched CI; *italic* marks a speaker below it.

**What this changes:**
1. **Certainty is a trait of four speakers, not of the group.**
   - Against the role-matched baseline, Thiel, Rabois, Cook and Altman are above it.
   - Andreessen, Sacks, Nadella and Moskovitz are inside it; Amodei and Hughes are below it.
   - It is still the strongest signal we have, but only at the level of the individual speaker.
2. **"I" reverses by role.**
   - The operators say "I" more than the tech CEOs on the same shows (all six are above).
   - Thiel, Andreessen and Sacks say "I" less than other investors.
   - The earlier finding that the leaders say "I" more belongs to the operators.
3. **Low "they" is a CEO trait, and among the investors it holds only for Thiel and Rabois.**
   - Investors in general use "they" as often as ordinary speech does (149 per 10k).
   - Thiel (75) and Rabois (106) are below the investor CI.
4. **The missing skin holds for investors as well:** 0.2 per 10k. Every role is affected: CEO, investor, tech or not.
5. **Thiel barely talks about money** (19 per 10k, against 66 for investors), and hedges twice as much as anyone. His profile is the most distinctive of the ten.

### Era check (`reference/era_check.py` → `reference/outputs/era_check.tsv`)

**ECW is not skewed by its age.**
- Restricting ECW to events from 2014 onward (64 docs) or 2018 onward (44 docs) changes almost nothing: certainty is 32–34 in every subset, hedges 35–51, "they" 85–102.
- The leader-consistency counts are the same.
- Restricting the leaders to their in-window documents (93 of 104) also leaves every measure within ±1.

**Net position after all baselines:**
- Most group-level "leader" features are register effects: executive, podcast, tech.
- What remains is a handful of individual signatures, above all Thiel's, then Rabois, Cook and Altman.
- None of it splits along the gay/comparison line.

## Correction (2026-12-10): the "limbs/torso" measure

About 90% of the limbs/torso count is the lemma *back*, mostly the adverb ("go back"). Without *back*, the rates per 10k are:

| group | limbs per 10k |
|---|---|
| leaders | 1.0 |
| tech CEOs on podcasts | 1.3 |
| ECW tech CEOs | 0.9 |
| investors | 1.1 |
| tech-topic guests | 0.8 |
| ECW non-tech CEOs | 2.5 |
| non-tech guests, NPR, CNN | 3.5–4.0 |

So the claims made with this measure (§1 and §3) hold in direction, but rest on far fewer real body words. The inner body (blood, bone, breath, tears) shows the same pattern:

| group | inner body per 10k |
|---|---|
| leaders | 0.6 |
| tech CEOs and investors | 0.4–0.5 |
| ECW non-tech CEOs | 1.4 |
| general speech | 2.6–3.6 |

**Revised reading of the body gap.** There are two layers:
1. **The surface body** (skin, fingers, face, taste) is rare in every executive and investor corpus, tech or not. It is a feature of the role.
2. **The deep body** (limbs, blood, bone, breath, tears) shows a gradient: general speech > non-tech CEOs > tech CEOs ≈ investors ≈ tech-topic guests ≈ the leaders.

The leaders are never below their tech/finance peers.
