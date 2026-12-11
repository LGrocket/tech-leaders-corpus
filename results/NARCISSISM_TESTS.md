# Narcissism markers: results (DRAFT, exploratory)

Script: `analysis/narcissism_tests.py`. Lexicon: `analysis/lexicons/narcissism_DRAFT.yaml` (v2; **DRAFT, for Lucas to prune**). GloVe candidates: `analysis/lexicons/narcissism_candidates_DRAFT.yaml`. Tables: `analysis/outputs/narcissism/`. Close-reading packet: `analysis/annotation/narcissism_packet_DRAFT.csv` (433 rows, ~25 per marker, round-robin by speaker; `llm_preannotation` column hidden).

## 0. Two caveats first

1. **Freud's link.** "On Narcissism" (1914) ties homosexual object choice to narcissistic object choice. Running a narcissism contrast between gay and comparison speakers risks building that equation into the design. Axis B below is therefore written up as a **test of Freud's claim** in this sample of ten men, not as a premise. It is never a claim about gay men in general. The second group is "comparison", not "straight" or "control".
2. **Dictionary markers are weak.** "I"-talk does not track grandiose narcissism (Carey et al. 2015, r = .01, n ≈ 4,800). Even the best LIWC-style profiles have |r| < .10 (Holtzman et al. 2019) and do no better than chance out of sample (Cutler et al. 2021). None of the numbers below *score* anyone as narcissistic. They describe where these markers cluster, so that we know which passages to read.

## 1. Theory → measure (markers 1–17)

| # | Source | Prediction | Measure |
|---|---|---|---|
| 1 | Lacan, Freud (scopophilia) | looking over touching | visual words without discourse uses ("look,", "you see"); touch verbs; visual share; specular words |
| 2 | Kohut, mirroring | self as the object of others' gaze | "people think I…", "seen as", "misunderstood"… |
| 3 | Kohut, twinship | doubles | "people like me", "kindred", "alter ego"; *dyad* ("we both", "the two of us") kept separate |
| 4 | Kernberg, splitting | extreme evaluations | genius/legendary vs idiot/evil; extreme share of all evaluative words |
| 5 | Kohut, Freud ("His Majesty the Baby") | omnipotence, uniqueness | world-change phrases (with self/firm as agent from a parse); "only we", "nobody else"; vindication |
| 6 | Grunberger, Lasch | disavowed dependence | rely, mentor, grateful, owe, lucky… |
| 7 | Kernberg, Girard | envy and contempt | envy, resent, contempt, mock, rival… |
| 8 | Kernberg | others' inner lives absent | third-person share of mental-state subjects (parse) |
| 9 | Lasch, Green | death and ageing; defended shame | death_longevity; shame words; admission ("I was wrong") vs vindication |
| 10 | Vangelisti et al. 1990, Derber | turning the question to oneself | first answer sentence: shift (first person, no topic overlap) / support (topic overlap) / correction |
| 11 | Holtzman 2019 | *fewer* perceptual words | LIWC-style see/hear/feel family |
| 12 | Holtzman 2019 | more "you", swearing, sports; less anxiety, hedging | generic vs addressed "you"; swear; sports; anxiety; tentative |
| 13 | Chatterjee & Hambrick 2007 | CEO index | I/(I+we) |
| 14 | Akstinaite et al. 2020/22 | hubris | impersonal and total pronouns; certainty vs tentative |
| 15 | Holtzman 2024; Tackman 2019 | vulnerable vs grandiose | share of "I" sentences with negative emotion/rumination vs with achievement words |
| 16 | Ahmadian et al. 2017; Lammers & Pape | simplicity, informality | word length; TTR per 1,000-word window; gonna/yeah/like |
| 17 | Vangelisti 1990 | boasting | "we built", "we were the first", "the best"… |

## 2. Prior empirical findings

Checked against abstracts only. Full texts of Akstinaite 2020 and Cragun 2020 have **not** been read yet. Don't cite their effect sizes from this table.

| Study | Finding | Bearing |
|---|---|---|
| Raskin & Shaw 1988 (n=48) | NPI ↔ more "I" | Classic result; did not replicate |
| Carey et al. 2015, *JPSP* 109(3) | "I" ↔ narcissism r = .01 [−.02, .04] | "I" is not a marker |
| Holtzman et al. 2019, *JLSP* 38 (n=4,941) | Grandiose: more sports, "you", swearing; less anxiety, tentative, **perceptual** words; all \|r\|<.10 | Predicts the opposite of Lacanian "more looking" |
| Holtzman et al. 2024, *J Pers* | "I" ↔ vulnerable narcissism (≈.12), neuroticism | "I" plus negative emotion = vulnerable side |
| Tackman et al. 2019, *JPSP* 116(5) | "I" ↔ negative emotionality (≈.10) | Same |
| Kacewicz et al. 2014, *JLSP* 33(2) | Higher status → less "I", more "we"/"you" | Status confound; compare with status peers |
| Chatterjee & Hambrick 2007; Capalbo et al. 2018 | I/(I+we) as a CEO narcissism index | Validity is moderate at best (2020 validation; Cragun et al. 2020: 23/42 studies use it) |
| Akstinaite et al. 2020 *JBE* 167; 2022 *BJM* | Hubris: more "we" relative to "I", more impersonal/total pronouns; certainty vs tentative mixed; ~60–65% accuracy | Spoken-CEO replication target |
| Ahmadian, Azarshahi & Paulhus 2017 | Grandiosity ↔ informal, simple, "I" | Simplicity measures |
| Lammers & Pape | Narcissism ↔ lower complexity in earnings-call Q&A | Same |
| Cutler et al. 2021, *JLSP* | LIWC no better than chance out of sample | Descriptive use only |
| Vangelisti, Knapp & Daly 1990; Derber 1979 | Boasting, shift responses; context decides what counts as self-focus | Interviews invite self-focus, so a same-show baseline is essential |

## 3. Precision (hand check of up to 30 random hits per marker; `precision_sample.csv`)

v1 → v2 fixes: dependence dropped *depend\** and *Fortune*; boasting dropped *started/grew*; vindication dropped "knew it" and bare "everyone said"; correction limited to explicit disagreement; twinship split from dyad; specular dropped *reflection/visibility/applause*; uniqueness blocks "not only / if only".

| Marker (v2) | Precision | Verdict |
|---|---|---|
| correction | 3/3 genuine | OK but too rare to use |
| vindication | ~5/6 ("We called it" = naming) | OK, rare |
| twinship | ~7/8 (mostly Andreessen "people like me") | OK, rare |
| you_generic | high; errors: reported speech, "he crushed your questions" | OK |
| boasting | ~7/12 | **Borderline**: needs a parse |
| dependence | improved; "rely on the iPhone", "good luck" remain | **Borderline** |
| extreme_pos / extreme_neg | many hits are about things, not persons ("country of geniuses") | **Below 70% for persons**: read as evaluative intensity, not splitting |
| shift_share | mixed; many hedged or indirect answers counted as shifts | **Low**: needs hand coding |
| you_addressed | mixed; generic "you" in questions counted | **Low** |
| visual_strict, touch, perceptual, anxiety, tentative, certainty | lemma families checked in earlier packets | OK |

Treat everything marked Borderline or Low as a pointer to the packet, not as a result.

## 4. Findings

Rates are per 10k tokens (shares in %) with document-bootstrap 95% intervals. Full numbers are in the CSVs.

### Axis A: role (all 10 leaders vs references)

| Marker | Leaders | Same-show tech CEOs | Same-show investors | ECW tech | NPR / CNN | Reading |
|---|---|---|---|---|---|---|
| visual_strict | 36.5 | 35.1 | 40.4 | 36.0 | 49 / 50 | **Less looking, not more.** At the level of elite peers |
| touch | 2.8 | 2.2 | 2.6 | 2.5 | 6.0 / 6.0 | Less touch, but **role-wide** (as with the missing surface body) |
| perceptual | 55 | 57 | 57 | 51 | 79 / 76 | Fewer perceptual words, role-wide (Holtzman's direction, but shared by every elite group) |
| specular | 3.6 | 4.9 | 8.5 | 3.9 | 5.3 / 4.1 | Lowest of all groups: **against the mirror prediction** |
| certainty | 46.3 | 37.1 | 36.5 | 32.2 | 40 / 40 | Above all role baselines (known; Thiel, Altman, Cook, Rabois) |
| tentative | 83.5 | 69.7 | 75.2 | 50.9 | 47 / 35 | Also high: an epistemic-talk register, *not* the grandiose profile |
| anxiety | 7.4 | 3.4 | 4.6 | 1.5 | 6.5 / 6.7 | Above role baselines: **against the grandiose profile** (Altman, Amodei, Thiel; AI-risk talk) |
| shift_share | 22.2 | 17.1 | 18.9 | 19.3 | n/a | Above baselines, but driven by Altman alone and low precision |
| mental_third_share | 23.0 | 22.9 | 35.8 | 18.6 | n/a | Fewer others' inner states than investors and non-tech guests (38); same as tech CEOs |
| death_longevity | 1.7 | 1.7 | 2.3 | 1.5 | 4.6 / 5.0 | Role-wide absence (non-tech guests 7.0) |
| i_ratio | 61.4 | 55.8 | 74.2 | 57.7 | 60 / 54 | Not distinctive |
| sports / swear | 1.6 / 0.5 | 1.9 / 0.2 | 3.1 / 1.0 | 3.3 / 0.0 | 9.7 / 0.2 | Holtzman's grandiose markers are **not** elevated |
| boasting | 1.7 | 2.3 | 1.7 | 2.3 | 1.1 / 1.0 | Peer level |
| dependence | 2.0 | 2.0 | 3.8 | 2.9 | 2.4 / 2.2 | Peer level (one exception: Thiel, below) |

**Summary.** "Less touch" holds, but it belongs to the role, not to these ten: every elite talk group shows it. "More looking" fails twice: the leaders use fewer visual and perceptual words than general speech, and the fewest specular words of any group. The empirical grandiose profile (more sports, swearing and "you"; less anxiety and hedging) is **reversed** in this group: there is more anxiety and more hedging. The one distinctive feature remains certainty, and it comes together with heavy hedging.

### Axis B: gay vs comparison, within pairs (test of Freud's link)

Sign-flip test over 5 pairs; the smallest possible p is .0625. Era-window results are shown; full-date results agree unless noted.

| Marker | Pairs with gay speaker higher | Gay / comp pooled | Pole of the lean |
|---|---|---|---|
| support_share (answers on topic) | **5/5** (p=.0625) | 41.3 / 35.4 | **less** narcissistic |
| world_change | **5/5** (p=.0625) | 0.58 / 0.04 | more. But it rests on 20 vs 2 hits (Cook 5, Rabois 6, Altman 6), so it is a lead to read, not a pattern |
| admission ("I was wrong") | 4/5 | 0.23 / 0.04 | less (tiny counts) |
| dependence, gratitude, luck | 4/5 | 2.6 / 1.1 | less (Thiel is the exception) |
| boasting | 1/5 | 1.3 / 2.4 | less |
| extremity_share | 1/5 | 4.4 / 9.2 | less (Amodei, Andreessen carry it) |
| certainty | 4/5 | 52 / 39 | ambiguous (hubris) |
| tentative | 4/5 | 102 / 67 | ambiguous (anti-grandiose) |
| i_negemo_share | 4/5 | 3.2 / 2.5 | vulnerable side |
| shift_share | 4/5 | 24 / 20 | more (low precision) |
| uniqueness | 4/5 era, 3/5 all | 0.64 / 0.45 | more (rare) |
| twinship | 0/5 | 0.03 / 0.17 | less (rare; Andreessen) |
| visual_strict / touch / specular / mirroring | 1/5, 3/5, 2/5, 1/5 | n/a | no pattern |

**Summary.** Nothing here supports Freud's equation in this sample. On the markers with the best face validity for narcissistic relating (answering the question asked, admitting error, crediting others and luck, boasting, extreme evaluation), the gay speakers lean toward the **less** narcissistic pole, though only support_share is 5/5. The leans toward the narcissistic pole (world-change, uniqueness, shift) rest on a handful of hits or on low-precision markers. Specular and twinship (Freud's and Kohut's own terms, and the closest to the "what he himself is" claim) show no gay-side excess. Twinship leans the other way. Five pairs cannot carry more weight than this, and this is not a claim about gay men in general.

### Axis C: who carries what (vs own role baseline: investors for Thiel, Andreessen, Rabois, Sacks; same-show tech CEOs for the others)

- **Altman** is above baseline on certainty, anxiety, I-ratio, I + negative emotion, mirroring ("people think I…"), shift answers and extreme blame. Read with Holtzman 2024 and Tackman 2019, that is closer to the **vulnerable** profile than the grandiose one. Packet rows tagged `mirroring` and `shift` are the place to check.
- **Amodei**: above on visual words, anxiety, extreme evaluation of both kinds, mirroring and I + negative emotion; below on certainty. Much of the extremity is about things ("country of geniuses").
- **Thiel**: highest certainty *and* highest tentative rate in the corpus; high anxiety and impersonal pronouns; low I-ratio, specular words, perceptual/visual words and boasting. **Dependence: 1 hit in ~100k tokens**, the one clear individual instance of the Grunberger/Lasch "disavowed dependence" pattern. It fits the eschatology and impersonal register of `THIEL_PACKET.md`. It belongs to one speaker, not to a group.
- **Andreessen**: extreme praise (genius, legend, visionary: 39 hits, the most in the corpus), extremity share, informality, most of the twinship hits ("people like me"); low I-ratio and specular. This is the closest thing in the corpus to Kernberg-style idealisation, and it is in the comparison group.
- **Cook**: certainty, visual and perceptual words; low boasting and achievement-in-"I" sentences.
- **Rabois**: informal; above on achievement-in-"I"; low envy/contempt.
- **Sacks**: informal; *above* on others' inner states.
- **Hughes**: high I-ratio and touch; low certainty and extremity.
- **Moskovitz**: I + negative emotion.

### Axis D: industry (ECW tech vs non-tech CEOs, one interviewer)

Tech CEOs lean toward less touch (2.5 vs 4.0), fewer specular words (3.9 vs 6.7), more extreme praise (1.4 vs 0.6), more hedging (51 vs 36), a higher I-ratio (58 vs 50), less anxiety, fewer sports words, and a smaller share of mental states attributed to others (18.6% vs 26.3%). Several intervals overlap, so these are leans. The touch and others'-minds gaps are the same direction as axis A, which supports reading them as **tech-executive register** rather than as something specific to the ten.

## 5. Confounds

- **Venue** drives the epistemic markers more than speaker group does. Certainty runs from 32 (Dwarkesh) to 65 (Uncommon Knowledge); tentative from 44 (All-In) to 129 (Uncommon Knowledge); informality from 16 (CWT) to 48 (Uncommon Knowledge). Thiel's and Andreessen's Hoover appearances weigh on P2.
- **I-ratio is not a trait index here.** Across 268 documents of ≥ 2,000 tokens, I/(I+we) correlates positively with nearly everything: extreme evaluation (ρ ≈ .25), shame (.22), death (.26), tentative (.28), certainty (.23) and I + negative emotion (.19), and negatively with word length (−.22). That looks like a personal, conversational register (and document genre) factor, not convergent validity for the Chatterjee–Hambrick index.
- **Transcript quality.** Auto transcripts show shorter words (407 vs 414), lower TTR (33.8 vs 34.8) and more informal markers (38 vs 31) than published ones. The simplicity and informality measures (#16) are partly transcription artifacts. Don't read them as speaker traits.
- **Status** (Kacewicz 2014): all comparisons on axes A, C and D use status peers wherever possible. NPR and CNN are the exception, and they serve only as general-speech anchors.

## 6. What this means for the paper (my read)

- **Lacan vs the data.** The scopic-drive prediction ("more looking") fails. The touch deficit is real but belongs to the role, not to individual psyches. If the paper wants the "looking, not touching" argument, it has to be made about the *genre* of elite tech talk (abstraction, no bodies, no others' minds), not about particular speakers. That is consistent with what we found for the body.
- **The group axis argues against Freud 1914** in this sample. The best-measured relational markers lean the other way. That is a usable result for a paper in psychoanalytic studies: the corpus gives no support to the classic equation.
- **Close-reading leads:** Andreessen's idealising vocabulary and "people like me" (Kernberg and Kohut's twinship, in the comparison group); Thiel's near-total absence of dependence and gratitude (Grunberger/Lasch); Altman's mirroring and negative-emotion "I" (the vulnerable profile); and the 20 world-change hits (Cook's "change the world", Rabois, Altman), to see whether they are omnipotent or corporate-boilerplate.
- **Pushback on measurement:** shift/support, addressed "you" and person-directed extremity need hand coding before they carry any argument. I'd drop i_ratio from the paper except as a foil to the CEO-narcissism literature.

## 7. Open items

- Lucas: prune `narcissism_DRAFT.yaml` and its candidates; hand-code `narcissism_packet_DRAFT.csv` (unhide `llm_preannotation` only after coding).
- Me: read the full texts of Akstinaite 2020 and Cragun 2020 before citing their effect sizes; parse-based person-target filter for extreme evaluation; optionally add these measures to the cluster explorer.
