# Further leads (EXPLORATORY, 2026-12-09)

These are leads for close reading, not findings. Counts are small, and with 5 pairs the smallest possible two-sided sign-test p is 0.0625. The code for §1 is `analysis/tense.py` (output `analysis/outputs/tense_by_doc.csv`); §2 and §3 were ad hoc counts over `analysis/cache/tokens.jsonl`.

## 1. Temporality: the gay speakers talk more in the past and less in the future
I tagged tense with spaCy, then weighted each speaker's documents by token count.

**Share of finite verbs in the past tense (gay vs comparison):**
- Altman .20 vs Amodei .15
- Thiel .21 vs Andreessen .19
- Cook .19 vs Nadella .16
- Rabois .28 vs Sacks .22
- Hughes .24 vs Moskovitz .18

That is **5 of 5 pairs**, both in-window and over all dates.

**Future markers per 10k tokens ("will", "'ll", "going to" + verb):**
- Thiel 46 vs Andreessen 69
- Cook 45 vs Nadella 101
- Rabois 55 vs Sacks 74
- Hughes 43 vs Moskovitz 71
- Altman 118 vs Amodei 83 (the exception)

That is 4 of 5 pairs.

**Venue control is mixed.** This matters because interviewers who ask biographical questions pull answers into the past tense.
- Same venue, pattern holds: SaaStr (Rabois .21 vs Moskovitz .14) and NFX (Rabois .26 vs Sacks .19).
- Same venue, pattern does not hold:
  - Conversations with Tyler: Thiel .21 vs Andreessen .22.
  - Uncommon Knowledge: Thiel .17 vs Andreessen .24.
  - Lex Fridman: Altman is higher than Amodei on both past and future.

**Theoretical hook:** Lee Edelman, *No Future: Queer Theory and the Death Drive* (2004). It argues that "reproductive futurism" is the ideological horizon and queerness its death-drive negation. Your seed lexicon already has a `reproductive_futurism` field. A queer-theoretical reading would predict exactly a weaker future orientation, but this could just as easily be genre (memoir and biography interviews) or role. **Altman, the most future-oriented speaker in the corpus, is the counter-case worth reading.**

## 2. Touch and its derivatives: technology touches people; people embrace technology, never each other
Literal touch is almost absent: "skin" 4, "fingertip" 1, "palm" 1 across about 700k tokens. What remains are displacements.

- **"Embrace" (about 29 uses):** not once is a person embraced. The objects are *AI, AI tools, this technology, change, the idea, the challenges, the roller coaster ride, this moment, freedom* (Altman, Hughes, Rabois, Nadella, Moskovitz, Sacks, Cook). The one bodily figure of union in the corpus is reserved for adopting technology and change.
- **"Touch" (about 37 uses):**
  - Mostly conversational: "touch on [a topic]".
  - Where it is physical-figurative, *technology is the toucher*. Cook says software "touches everything we do… touches us all every minute", and Altman says AI should be the thing that "touches all of our lives".
  - Human-to-human touch: "kept in touch with him" (Nadella), "touched me in a personal way" (Moskovitz), and Altman's "touched" in the sense of "moved".
- **"Friction":** contact and resistance named as the thing to remove. Altman wants to "take friction out of economic transactions"; Moskovitz's app is designed to be "as frictionless… as possible"; Rabois warns about putting "friction in front of a lot of normal people"; Amodei talks about "overcoming frictions" when slotting AI into companies.
- **"Press":** the machine presses keys and buttons (Amodei on computer-use agents).
- **"Feel" as epistemic hedge:** "I feel like" is 128 uses, Altman 54 of them. Feeling stands in for knowing, a sensorium turned into stance.

**Reading lead:** touch survives as (a) the technology's contact with us, (b) our embrace of technology, and (c) friction to be eliminated. Contact between persons is close to absent. This fits your notes on fantasies of no intersubjective encounter, and Benjamin. **No group difference:** each touch set is 2–3 of 5 pairs.

## 3. Stance intensity: more hedging *and* more certainty from the gay speaker (4 of 5 pairs each)
- **Hedges** (maybe, perhaps, somewhat, probably, kind of): Thiel 161 vs Andreessen 74 per 10k; Altman 99 vs Amodei 76.
- **Certainty markers** (absolutely, definitely, obviously, fundamentally, always, never): higher in 4 of 5 pairs. Hughes is the exception in both.
- **Negation:** 4 of 5 (Cook 207 vs Nadella 91).
- **"I":** 4 of 5.
- **"They":** 1 of 5; the comparison speakers say "they" more.

**Lead:** this is more marked modality, i.e. a more visible management of one's own position, rather than more or less confidence. It goes with the earlier "people vs they/human" contrast. It is weak evidence and partly individual style (Thiel, Cook).

## 4. Checked and found nothing
- **War and military metaphor:** 2 of 5 pairs. Sacks dominates (41 per 10k, from All-In geopolitics).
- **Body-as-organization metaphors** (DNA, muscle, immune, virus): too rare to measure (≤ 4 per 10k).
