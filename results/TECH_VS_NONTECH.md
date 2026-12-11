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
1. **The tech register hedges more and is not more certain.** Hedging is the most robust difference: it holds in every show and in both formats. Certainty does not differ.
   - This changes the earlier point that "certainty plus hedging is the leaders' signature." The certainty half belongs to individuals (Thiel, Altman), not to tech.
   - The hedging half looks like a feature of tech culture: the epistemic idiom of engineering and forecasting.
2. **Less body, less emotion, less family and fewer women; more "human" and more machines.** Tech leaders talk about humanity in the abstract and give machines agency. Non-tech leaders talk about bodies, feelings, family and women, and about money and the past.
   - These are the earlier roster findings ("missing body", "machines work, people want"). Here they show up as a **tech vs business** difference inside a matched format, not as a gay vs comparison difference.
3. **"I" and "people" depend on format.** They differ on podcasts, where Ferriss's life-story format draws out non-tech autobiography, but not on stage. Don't build on them.
4. **Money is lower for tech, which is counterintuitive.** It is driven by CWT and Lex, where the non-tech guests are investors and financiers (Dalio, Asness, Ackman, Cuban). At ECW, where both groups are CEOs, the gap disappears. This is a composition effect.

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
