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

## Reading (DRAFT)
**How to read the numbers.** Every comparison is tech vs non-tech leaders interviewed by the same host on the same show. Format is held fixed and plays no part in the findings. A finding is kept only if it points the same way on the podcasts and on the ECW stage.
- Each finding gives the tech and non-tech rates per 10k words, pooled over the podcasts.
- **×** is the tech/non-tech ratio. [ ] is the 95% interval on the difference.
- ECW is the second-format check.

1. **Tech leaders hedge more, and are not more certain.**
   - Hedges: 59.5 vs 41.6, **×1.43** [+11.2, +24.7]; ECW ×1.41.
   - Certainty: 41.0 vs 42.4, ×0.97, null; ECW ×0.92, null.
   - This is the largest and most consistent difference: all four shows and the stage agree. Tech speech qualifies its claims but does not assert more.
2. **Tech leaders give machines agency.**
   - Clauses with a machine as the subject of a work verb: 1.9 vs 0.5, **×3.5** [+0.7, +2.0]; ECW ×2.5.
   - In relative terms this is the biggest effect, though the counts are small.
3. **Tech leaders speak of "humanity" in the abstract.**
   - *human/humanity*: 6.8 vs 3.2, **×2.1** [+2.1, +5.1]; ECW ×1.5.
4. **Tech leaders refer to women about half as often.**
   - Female referents (woman, wife, mother, daughter…): 12.6 vs 26.0, **×0.49** [−21.1, −6.1]; ECW ×0.72.
5. **Less body.**
   - Limbs and torso: 14.6 vs 16.9, **×0.86** [−4.4, −0.0]; ECW ×0.59 [interval excludes 0].
   - Inner body: ×0.62 on podcasts, interval includes 0; ×0.34 at ECW.
   - The effect is modest on podcasts and large on stage.
6. **Less emotion.**
   - Emotion words: 14.3 vs 18.1, **×0.79** [−6.8, −0.6]; ECW ×0.63 [interval excludes 0].
7. **Less past, slightly more future.**
   - Past share of tensed verbs: 23.4% vs 30.7%, **×0.76** [−10.0, −4.6 points]; ECW ×0.89.
   - Future: ×1.10 on podcasts, interval includes 0; ×1.21 at ECW.
8. **Fewer totalisers** (all, every, never, always…).
   - 23.8 vs 27.6, **×0.86** [−6.7, −0.8]; ECW ×0.86.

**Taken together.** Compared with business leaders in the same seat, tech leaders:
- hedge more without being more certain;
- give agency to machines;
- speak of "humanity" rather than of women, bodies and feelings;
- face forward in time.

**Excluded as inconsistent across the two formats:** "I", "people" and family. Their sign flips between podcast and stage, so they cannot be called tech effects.

**Excluded as a composition effect:** money (×0.72 on podcasts, ×0.98 at ECW). The gap comes from the non-tech guests on CWT and Lex who are investors (Dalio, Asness, Ackman, Cuban), not from tech itself.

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
