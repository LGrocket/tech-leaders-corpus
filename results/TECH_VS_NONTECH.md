# Tech vs non-tech leaders, compared within one format (reference corpora; descriptive)

This uses reference corpora only. The roster is unchanged. Design: `TECH_VS_NONTECH_SCOPING.md`; decisions log, 2026-12-11.

## Groups

| show (format) | tech speakers / docs / tokens | non-tech speakers / docs / tokens |
|---|---|---|
| Tim Ferriss (podcast) | 54 / 62 / 942k | 38 / 44 / 574k |
| Decoder (podcast, Patel) | 37 / 41 / 303k | 24 / 25 / 180k |
| Conversations with Tyler (podcast) | 19 / 23 / 177k | 12 / 12 / 100k |
| Lex Fridman (podcast) | 8 / 9 / 141k | 5 / 5 / 107k |
| **Economic Club of Washington (stage, Rubenstein)** | 14 / 15 / 95k | 60 / 66 / 392k |

**Who counts as what**
- **Tech:** founders, CEOs, executives and investors in software, internet, computing, semiconductors, AI, crypto or fintech. This includes the roster episodes on these shows (Altman, Amodei, Andreessen, Thiel, Moskovitz, Nadella).
- **Non-tech:** business leaders only. The borderline cases count as non-tech.

**How the contrast is computed**
- The unit is the speaker, with a bootstrap over speakers inside each show (B = 2000).
- The pooled contrast is stratified by show: each show is weighted by the speaker count of its smaller group (Ferriss 38, Decoder 24, CWT 12, Lex 5). **Ferriss therefore carries about half the pooled weight.**
- Rates are per 10k tokens.
- "Replicates" means the pooled podcast contrast and the ECW stage contrast have the same sign.

**Caveats on the groups**
- Every Ferriss tech speaker was included, because the 1.5× cap was never reached.
- Lex has only 5 non-tech speakers.
- The existing CWT tech set has 7 speakers, because Lütke was skipped in the guests corpus. With the new CWT batch added, CWT tech totals 19.

## Findings that hold in both formats (both intervals exclude 0)

| measure | pooled podcast tech − non-tech [95% CI] | ECW stage tech − non-tech [95% CI] | shows with the same sign |
|---|---|---|---|
| **hedges** | **+18.0** [11.2, 24.7] | **+14.8** [2.3, 31.3] | 4/4 |
| **limbs/torso (body)** | **−2.3** [−4.4, −0.0] | **−7.4** [−11.6, −3.1] | 3/4 (Decoder reverses) |
| **emotion words** | **−3.8** [−6.8, −0.6] | **−4.7** [−8.2, −0.7] | 3/4 (CWT reverses) |

## Podcast interval excludes 0; ECW has the same sign but its interval includes 0

| measure | pooled podcast | ECW | shows with the same sign |
|---|---|---|---|
| human / humanity | +3.6 [2.1, 5.1] | +0.9 | 4/4 |
| machine as worker (clauses) | +1.4 [0.7, 2.0] | +0.4 | 4/4 |
| female referents | −13.3 [−21.1, −6.1] | −5.6 | 4/4 |
| money | −11.9 [−21.1, −3.7] | −1.2 | 4/4 |
| past share (%) | −7.3 [−10.0, −4.6] | −2.9 | 3/4 |
| totalisers | −3.8 [−6.7, −0.8] | −2.9 | 3/4 |

## Podcast only (ECW has the opposite sign): treat as format-dependent

| measure | pooled podcast | ECW |
|---|---|---|
| "I" | −46.7 [−76.5, −14.7] (driven by Ferriss, −90) | +4.0 |
| "people" | +12.1 [5.2, 18.5] | −4.4 |
| family | −9.7 [−14.8, −4.6] | +2.3 |

## Null in both formats
- **No difference:** certainty, skin, face, touch, death, others' minds, people as objects of management.
- **ECW only:** inner body, "we" (non-tech CEOs say "we" more on stage) and anxiety.

## Key findings: tech vs non-tech leaders (DRAFT)

Every comparison is between tech and non-tech business leaders interviewed by the same host on the same show. Each number is a rate per 10k words: tech vs non-tech. **×** is the ratio of the two, and the bracket is the 95% interval on the difference.

The quotes are illustrations, picked from sentences dense in each measure's words. They are not proof. None comes from the roster.

### 1. Tech leaders hedge much more, without being any less certain
**Hedges: 59.5 vs 41.6, ×1.43** [+11.2, +24.7]. **Certainty: 41.0 vs 42.4, ×0.97** (no difference).

- This is the largest and most consistent difference in the comparison.
- Tech leaders qualify their claims: *maybe, perhaps, probably, sort of, kind of, I guess*. Yet they use emphatic markers (*obviously, clearly, fundamentally*) just as often as business leaders do.
- So tech speech isn't more tentative overall. It mixes conviction with qualification, the register of forecasting and of a hypothesis to be tested.
- Business leaders state things flatly.

> **Tech:** "You always had a sort of subset of the properties that you put into the system, but maybe if we combine them with these foundation models, perhaps we can overcome that limitation." (Demis Hassabis, Google DeepMind; *Lex Fridman Podcast* #475, 2025)
>
> **Non-tech:** "Ford is the most American company in terms of the quantity of vehicles we make in the US." (Jim Farley, Ford; *Decoder*, 2025)

### 2. Tech leaders make machines the ones doing the work
**Clauses with a machine as the subject of a work verb: 1.9 vs 0.5, ×3.5** [+0.7, +2.0].

- This is the largest relative effect, though on small counts. In tech speech, "AI", "the model" or "the system" is the grammatical subject that *writes, builds, solves, replaces*.
- Business leaders mention AI too. In their sentences, though, people tend to act and machines are the instruments.
- One consequence: in tech speech, agency moves from people to systems.

> **Tech:** "They don't have to create Python code, but it's important that AI creates Python code because humans can reason, change, and accept it." (Daniel Dines, UiPath; *Decoder*, 2025)
>
> **Non-tech:** "The operators will pre-program a sequence usually fed from a numerical simulation of expecting how the fusion system will perform." (David Kirtley, Helion Energy; *Lex Fridman Podcast*, 2025)

### 3. Tech leaders talk about "humanity" in the abstract
***human / humanity / mankind*: 6.8 vs 3.2, ×2.1** [+2.1, +5.1].

- Tech leaders speak at species level: the human, humanity, human potential. Often this is set against machines, so it goes with finding 2.
- Business leaders name particular groups instead: employees, customers, guests, family.

> **Tech:** "…humanity has never had a competitive intelligence, similar to itself, but not human." (Eric Schmidt, ex-Google; *The Tim Ferriss Show*, 2021)
>
> **Non-tech:** "You should have really happy employees, which I think then leads to a greater chance you're going to have really happy customers." (Danny Meyer, Union Square Hospitality; *The Tim Ferriss Show*, 2023)

### 4. Tech leaders refer to women about half as often
**Female referents (woman, wife, mother, daughter, sister, she/her…): 12.6 vs 26.0, ×0.49** [−21.1, −6.1].

- This is the largest absolute gap among the findings.
- In business leaders' talk, mothers, wives, daughters, employees and customers come up all the time, as people in their stories.
- Tech leaders' talk contains far fewer women of any kind.
- From reading the quotes, not from a measure: when women do appear in tech talk, they seem to be colleagues as often as family. This is worth coding by hand.

> **Tech:** "She's a founder and she asked me to be on her board." (Claire Hughes Johnson, ex-Stripe; *The Tim Ferriss Show*, 2024)
>
> **Non-tech:** "She took the place of a mom and dad both, she was just great." (John Paul DeJoria, Paul Mitchell / Patrón; *The Tim Ferriss Show*, 2020)

### 5. Tech leaders mention the body less
**Limbs and torso (arm, leg, foot, back, chest, neck…): 14.6 vs 16.9, ×0.86** [−4.4, −0.0]. **Inner body (blood, bone, muscle, breath…): ×0.62** (directional).

- The difference is modest but consistent.
- Business leaders tell stories in which bodies act: they kick, fall, get injured, get treated.
- From reading only, this needs checking: when tech leaders use body words, the words are often dead metaphors ("neck and neck", "good bones") rather than bodies.

> **Tech:** "So Coke and Pepsi were roughly neck and neck in terms of market share for decades." (Elad Gil, investor; *The Tim Ferriss Show*, 2026)
>
> **Non-tech:** "And when I kicked my leg up, I had practiced that move, I could kick my leg and hop right out." (Barbara Corcoran, Corcoran Group; *The Tim Ferriss Show*, 2024)

### 6. Tech leaders name fewer emotions
**Emotion words (love, fear, afraid, happy, angry, proud, hurt…): 14.3 vs 18.1, ×0.79** [−6.8, −0.6].

- Business leaders name more feelings, and more of them are about other people: fear, anger and pride between people.
- From reading only: tech leaders' emotion words lean toward liking things ("I love the product").

> **Tech:** "And I love it, I'm using it daily now, but I also love the Mac still." (Jason Fried, 37signals; *The Tim Ferriss Show*, 2026)
>
> **Non-tech:** "The waiters were scared of me and the cooks were scared of me." (Eric Ripert, Le Bernardin; *The Tim Ferriss Show*, 2018)

### 7. Tech leaders look to the past less
**Past share of tensed verbs: 23.4% vs 30.7%, ×0.76** [−10.0, −4.6 points]. **Future: ×1.10** (directional).

- Business leaders talk in narrative: origins, childhood, how the company was built.
- Tech leaders spend less of their speech in the past tense and lean toward prediction: *will*, *going to*, *in ten years*.

> **Tech:** "…pretty much every national security issue will be tainted or controlled by AI in the future." (Eric Schmidt; *The Tim Ferriss Show*, 2021)
>
> **Non-tech:** "And so it was very interesting because I grew up in a household that was already well to do and we had everything." (Ricardo Semler, Semco; *The Tim Ferriss Show*, 2018)

### 8. Tech leaders use fewer absolutes
**Totalisers (always, never, everything, nothing): 23.8 vs 27.6, ×0.86** [−6.7, −0.8].

- Business leaders speak in maxims: "it always…", "I never…", the lessons of experience.
- Tech leaders use fewer absolutes, and when they do, the absolutes are often hedged in the same breath. This matches finding 1.

> **Tech:** "Well, I've always sort of avoided it because it's always seemed like a deeply slippery thing." (Stephen Wolfram, Wolfram Research; *The Tim Ferriss Show*, 2022)
>
> **Non-tech:** "It always takes four times as long as you think it will, and it always costs more money." (James Dyson, Dyson; *The Tim Ferriss Show*, 2021)

### Taken together
Compared with business leaders in the same seat, tech leaders:
- qualify instead of asserting maxims (findings 1 and 8);
- put machines where people would be the actors (finding 2);
- speak of "humanity" rather than of particular women, bodies and feelings (findings 3–6);
- spend less time in the past (finding 7).

For the Theweleit reading, the missing body and the missing woman are features of tech speech as such, not of individual speakers or of sexuality.

**Not counted as findings:**
- "I", "people" and family: their direction depends on the interview format.
- Money: the gap comes from investors among the non-tech guests.

## Where the roster falls (percentile among all speakers on the same show)

| speaker (show) | hedges | limbs | emotion | human | machine work | female |
|---|---|---|---|---|---|---|
| Thiel (CWT) | 100 | 13 | 3 | 63 | 50 | 50 |
| Altman (Lex) | 92 | 42 | 83 | 50 | 92 | 42 |
| Altman (CWT) | 53 | 17 | 77 | 93 | 87 | 33 |
| Amodei (Lex) | 67 | 8 | 17 | 100 | 100 | 0 |
| Andreessen (Ferriss) | 89 | 77 | 20 | 82 | 0 | 0 |
| Andreessen (CWT) | 67 | 77 | 50 | 90 | 47 | 23 |
| Moskovitz (Ferriss) | 85 | 70 | 51 | 95 | 99 | 45 |
| Nadella (Decoder) | 28 | 58 | 47 | 68 | 63 | 87 |

**How the roster compares with other tech leaders**
- Typical:
  - Amodei and Thiel are at the tech extreme on body and emotion.
  - Altman is unusually emotional for a tech leader.
- Atypical:
  - Andreessen is body-heavy.
  - Nadella is low on hedging and high on female referents; he is the most "non-tech-like" voice on the roster.

## Limits
- Descriptive only.
- Show composition differs (Ferriss draws life stories; Decoder asks about org structure), which is why the results are stratified.
- The non-tech groups mix CEOs and investors. Lex non-tech is n = 5.
- The lexicons are DRAFT and Lucas has not pruned them.
- Data: `reference/outputs/format_matched/` (contrasts.csv, cell_sizes.csv, roster_positions.csv, docs.csv).
