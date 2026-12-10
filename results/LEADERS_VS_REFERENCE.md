# Leaders vs other interviewees: EXPLORATORY

Scripts: `reference/leaders_vs_reference.py` and `reference/hands_strict.py`. Tables are in `reference/outputs/lvr_*.csv` and `hands_strict.txt`.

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
