# Touch and its displacements: tech leaders vs contemporary interview English (EXPLORATORY, 2026-12-09)

**Question (Lucas):** are the displacements of touch peculiar to these leaders, or are they just how people talk in interviews now?

## Corpora (all are interviewees' own turns only)
| corpus | what | docs | tokens |
|---|---|---:|---:|
| tech_leaders | the 10 study speakers, all dates | 104 | 699k |
| guests_techtopic | same shows (Lex Fridman, Conversations with Tyler, Dwarkesh); **non-executive** guests on AI and tech episodes (Kokotajlo, Yampolskiy, Bach, Tao, Patel/Lambert, Levin, Roose, Christiano, Cotra, Greenblatt, Nielsen…), 2023–26 | 13 | 263k |
| guests_nontech | same shows; historians, scientists, writers, musicians, athletes, a divorce lawyer…, non-tech episodes, 2023–26 | 50 | 1.0M |
| npr | MediaSum NPR interviews, 2014–20, guests only | 495 | 133k |
| cnn | MediaSum CNN transcripts, 2014–20, non-staff speakers (includes some clips of politicians speaking) | 5,390 | 2.0M |

**Build and checks:**
- **Guest corpus** (`reference/build_guests.py`): built with the same fetcher and parsers as the main corpus. Host turns are dropped and the cold-open teaser filter is applied. The verbatim check passed **378/378**. Three Dwarkesh pages were skipped because they had no usable speaker labels. Manifest: `reference/guests_manifest.csv`.
- **MediaSum** (`reference/build_mediasum.py`): Zhu et al. 2021, Hugging Face `ccdv/mediasum`, test and validation splits. Hashes are in `reference/mediasum_meta.json`.

**Measures** (`reference/touch_compare.py`): identical on every corpus.
- Each touch family is counted as a rate per 10k tokens, with a 95% CI from a bootstrap over documents.
- **embrace:** what is embraced (the parsed direct object).
- **touch:** who touches whom (the parsed subject and object).

Outputs are in `reference/outputs/`.

## Results

### 1. Embrace: the leaders never embrace a person; reference speakers do about one time in five
| corpus | embrace objects that are persons | that are technology, change, an idea or "it/this" |
|---|---:|---:|
| tech_leaders | **0 of 23 (0%)** | **19 of 23 (83%)** |
| same-show guests, non-tech | 19% | 27% |
| NPR | 22% | 22% |
| CNN | 18% | 32% |

- **Persons:** tech leaders 0/23 vs the reference corpora pooled 21/94. Fisher exact p = 0.012.
- **Technology or change:** p < 0.001.

The reference corpora embrace people: "he grabs her, embraces her" (a reunion), "the comedians embraced me like I was family", "embraces the people that lost their loved ones". They also embrace politicians ("embrace Trump"). The leaders embrace *AI tools, this technology, change, the idea, the moment*.

**Caveats:**
- The rate of "embrace" itself is ordinary (0.36 per 10k vs 0.27–0.75); only its objects differ.
- The tech-topic guests barely use the word (1 hit), so I can't check whether simply talking about technology produces this.
- "it/this/that" objects are counted as technology/change. I checked the leaders' cases (they refer to technology or change), but not every reference case.

### 2. The literal body is close to absent from the leaders' speech
Rates per 10k tokens, with 95% CIs:

| family | tech leaders | tech-topic guests | non-tech guests | NPR | CNN |
|---|---|---|---|---|---|
| skin, hand, finger, palm, fist | **0.17** [0.09–0.28] | 0.68 [0.28–1.06] | 1.02 [0.59–1.54] | 1.13 [0.38–2.21] | 0.76 [0.58–1.00] |
| hug, kiss, caress, cuddle | **0.06** [0.01–0.12] | 0.30 [0.07–0.69] | 0.14 [0.05–0.24] | 0.38 [0.08–0.75] | 0.28 [0.19–0.37] |
| grasp, grab, grip, squeeze… | **0.56** [0.37–0.78] | 1.10 [0.62–1.68] | 1.18 [0.83–1.57] | 1.28 [0.69–2.02] | 1.20 [1.02–1.39] |
| contact, intimacy, closeness, warmth, tender, gentle | **0.33** [0.14–0.60] | 0.11 [0.00–0.28] | 0.86 [0.53–1.23] | 0.98 [0.51–1.48] | 2.06 [1.74–2.38] |
| handle, hold | 1.89 [1.52–2.31] | 1.71 [1.14–2.42] | 2.70 [2.11–3.32] | 3.47 [2.33–4.69] | 4.47 [4.11–4.83] |

- **Hands and skin:** the leaders mention them **4–6 times less** than every reference corpus, including other guests talking about AI on the same shows (0.17 vs 0.68; the CIs don't overlap).
- **Grasping and gripping:** about half the reference rate.
- **Contact and intimacy:** low, but the tech-topic guests are just as low (0.11). That part looks like a feature of *tech talk*, not of the leaders.

### 3. Friction is tech talk, not the leaders specifically
- The tech leaders (0.63) and the tech-topic guests (0.65) use "friction" and "seamless" at the same rate.
- That is higher than non-tech guests (0.39), NPR (0.15) and CNN (0.28).
- "Friction" as something to remove is the idiom of the field, which the leaders share with its commentators.

### 4. Touch and feel
- **"Touch" as topic-talk** ("touch on", "touch base") is 40% of the leaders' uses of "touch", against 8–14% elsewhere. In everyone else's speech, "touch" mostly touches something.
- **Technology as the toucher:** 5 of the leaders' 15 non-topic uses of "touch" (33%) have technology as subject, vs 10–17% elsewhere. The counts are too small to test.
- **"Feel" rate:** ordinary (10.2 per 10k, within the reference range of 5–11).
- **The epistemic share** ("feel like"/"feel that", 42%) is the same as the tech-topic guests' (42%) and a little above the others (32–40%).

## Reading lead for the paper
Against contemporary interview English, including other guests on the same shows talking about the same technology, the leaders' speech is marked by **subtraction**:
- the hand, the skin and the hug drop to a fraction of ordinary rates;
- the one embrace that survives is directed at technology and change, **never at a person**, where ordinary speakers embrace people about a fifth of the time.

What is *added* ("friction" to remove, contact-and-intimacy language suppressed) is shared with tech discourse generally. The displacement of touch is therefore partly the field's idiom and partly the leaders' own:
- **The field's idiom:** friction, low intimacy vocabulary.
- **The leaders' own:** no human embrace, almost no hands or skin.

**Limits:**
- MediaSum stops in 2020 and CNN includes some speech clips.
- The guests are intellectual elites, not "ordinary speakers".
- The counts for embrace and touch are small; the hands/skin contrast is the most robust result.
- These are lexical counts, so read the examples before relying on them: `reference/outputs/touch_compare_examples.tsv` and `results/TOUCH_PACKET.md`.
