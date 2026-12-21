# Pilot report: P1 (Altman / Amodei)

Status: **Stage 2 complete. Waiting for Lucas's go-ahead before Stage 3.** Nothing in Stages 3–4 has been started.

## 1. What was collected

`token_count` = spaCy English tokenizer tokens, excluding whitespace and punctuation (≈ words).

| speaker | stratum | docs | tokens | span | genres |
|---|---|---:|---:|---|---|
| Altman | core | 7 | 53,115 | 2018-02 → 2026-04 | 4 podcast, 3 interview (on-stage) |
| Altman | secondary | 124 | 108,406 | 2013-03 → 2026-04 | 120 blog, 3 essay, 1 letter |
| Amodei | core | 3 | 57,359 | 2023-08 → 2026-02 | 3 podcast |
| Amodei | secondary | 7 | 65,821 | 2024-10 → 2026-11 | 7 essay |

Both speakers clear the 50k core floor, with little to spare.

**Altman core:** Lex Fridman #419 (12.2k), Conversations with Tyler ep. 61 (9.8k) and ep. 259 (6.7k), YC's uncut Masters of Scale interview with Reid Hoffman (7.7k), Stripe Sessions 2023 (5.5k) and 2026 (6.3k), and ReThinking with Adam Grant (4.8k).
**Altman secondary:** every post on blog.samaltman.com (121), plus the Startup Playbook, Moore's Law for Everything, and The Intelligence Age.
**Amodei core:** Dwarkesh Patel 2023 (16.2k) and 2026 (16.5k), and Lex Fridman #452 (24.6k, Amodei's turns only; Askell and Olah are dropped).
**Amodei secondary:** all seven essays and posts on darioamodei.com.

## 2. Checks

- **verify.py:** 141 rows, 0 errors, 0 warnings. Every raw file is present and its sha256 matches, every text file is non-empty, and every recounted `token_count` matches.
- **Verbatim:** 3 random 15-word passages per document, 423 of 423 found verbatim in the visible text of the raw file. Log: `results/checks/verbatim_log.tsv`. The comparison ignores whitespace, because tag boundaries add or remove spaces, but every other character must match in order.
  - **Negative control:** I changed one word in each of 60 sampled passages, and the check rejected all 60. So it is not trivially passing.
- **Diarization:** `results/checks/diarization_checks.md` shows label counts and the first and last 3 kept turns for all 10 transcripts. I read every boundary by hand. Three problems were found and fixed:
  1. **Cold opens.** Lex and TED open with teaser clips of the guest that are repeated later in the episode, and in TED they are interleaved with the host's intro. Keeping them would double-count passages (TED: "smartest thing on planet earth" appeared twice). Kept text now starts at the host's real intro or first question. The number of dropped segments is logged.
  2. **Footer leak.** A "Photo Credit: …" footer on CWT #259 was being appended to Altman's last turn. It is now filtered.
  3. **Continuation segments.** Lex marks a continuation with an empty speaker name: 235 of 781 segments in #452. These are attributed to the previous speaker. Spot-checked, including the hand-off from Amodei to Askell.
  - **Leak test:** I listed every question-like sentence inside Altman's caption-derived turns (13). All are his own rhetorical or clarifying questions; no interviewer text leaked.

## 3. Parser notes, per site

| site | format | notes |
|---|---|---|
| lexfridman.com | `div.ts-segment` with name, timestamp, text | Clean. An empty name means the same speaker continues. Transcripts exist only for later episodes: **#367 (2023) has none**. |
| conversationswithtyler.com | `<p><strong>NAME:</strong>` plus unlabelled continuation paragraphs | The `<time datetime>` attribute is a template default (2018-07-07); the visible date is used instead. Footer is filtered. |
| ted.com podcasts | `[hh:mm:ss] Name:` lines | The teaser is interleaved with the intro, so a per-document start marker is set in the sources file. |
| dwarkesh.com (Substack) | Bold speaker-only paragraph opens a turn | The format changed between 2023 (`Name (hh:mm:ss - hh:mm:ss):`) and 2026 (bare name plus h3 chapter titles). One rule covers both. |
| ycombinator.com blog | `<span class=bt-listen>Name [mm:ss] –</span>` | Clean. |
| stripe.com/sessions | The transcript is a **WebVTT caption file**, not HTML | 2023 file: human captions with `>> NAME:` labels. **2026 file: anonymous voice tags `<v 0>`/`<v 1>`**. I mapped 1 = Altman (voice 0 opens the event as host; voice 1 replies "It's a busy week, but I'm happy to be here"). **Please confirm.** The raw file stored is the VTT. Dates come from the page's video `uploadDate`, which may lag the event by a few days. |
| blog.samaltman.com (Posthaven) | `div.posthaven-post-body` | A bug that gave every post the title "Sam Altman" is fixed. Dates come from Unix time, converted in US-Pacific. |
| darioamodei.com | `<article>` blocks | **Dates are shown to the month only.** The day comes from a `datetime` attribute and is unverified; a note is on each row. |
| playbook / moores / ia.samaltman.com | Plain pages | Trafilatura failed on the playbook, so it uses a CSS-selector parser. The playbook is undated; I dated it 2015-11-05 from its Hacker News thread (item 10514729). |

**Blocked or unreachable.** None of these were worked around.
- cnbc.com (Altman transcript, 2026) and gatesnotes.com (Unconfuse Me, 2024) both return **403**.
- every.to's Altman transcript is behind a paywall or rendered by JavaScript.
- NYT and WSJ op-eds and the Ezra Klein transcripts are paywalled.
- **web.archive.org fails every time through this environment's proxy** ("tunnel closed mid-exchange"; archive.org's availability API works). That blocked Altman's 2014 Stanford "How to Start a Startup" lecture transcripts, because startupclass.samaltman.com is dead.

## 4. Shortfalls and gaps

- **Altman core is 53k, just over the floor.** Lex #367 exists only as YouTube auto-captions. Hard Fork, Ezra Klein, and Bloomberg are paywalled. Many recent interviews (OpenAI Podcast, Huge Conversations, Jack Altman, Theo Von) have only third-party transcripts (singjupost.com and similar sites). Those are usually AI-generated from YouTube audio and of unknown accuracy. **I excluded third-party transcripts by default. Do you want them in, flagged `transcript_quality=auto`?**
- **Amodei core rests on 3 documents.** His other interviews are mostly video-only (Kantrowitz, Economist, In Good Company, Noah Smith) or paywalled (Ezra Klein). His NYT and WSJ op-eds are paywalled.
- **Corporate statements are not collected.** Amodei's statements on anthropic.com are corporate communication, which is an excluded genre.

## 5. Decisions for Lucas (flagged, not acted on)

1. **Borderline blog posts.** Seven Altman posts are product, company, or recruiting announcements on his personal blog (GPT-4o, Sora 2, Sora update #1, DALL·E 2, Helion, Helion Needs You, Join the YC Software Team). They are in the corpus with a `BORDERLINE` note. Keep or drop? The 2017 YC Annual Letter is coded `letter`, `ghostwriting_risk=high`, per the rule.
2. **Stripe 2026 voice mapping** (section 3).
3. **Third-party transcripts** (section 4).
4. **Musk's group label.** The manifest enum allows only `gay|comparison`. For the separate case study I propose `case_study`, and `verify.py` accepts it. OK?

## 6. Pushback on the design, now that I've seen the data

1. **Venue and topic confound in core.** Amodei's core is three AI-risk podcasts with two hosts who steer toward catastrophe, biology, and the long future. Altman's core is spread across startup, business, and on-stage formats. Field rates for `body_mortality`, `sacred_apocalyptic`, and `flood_dissolution` will partly measure *what the interviewers asked*.
   - **Suggestion:** record `interviewer` as a variable, and where possible use shared venues (Lex has both). In the analysis, report rates per document, or with venue as a covariate, alongside the pooled rate.
2. **Era confound in secondary.** About 80% of Altman's blog dates from 2013–2017, when he was writing startup advice as YC president. All of Amodei's essays date from 2024–2026, written as an AI-lab CEO. A gay/comparison contrast on secondary would mostly be a contrast between 2014 startup advice and 2025 AI essays.
   - **Suggestion:** an era-matched window for P1's secondary contrast (e.g. 2022 onward: about 13 Altman posts and essays), with the full set as a robustness check.
3. **Bootstrapping over documents won't work here.** With 3 core documents for Amodei, and single documents of about 25k tokens, a bootstrap over documents within a speaker gives intervals that are either degenerate or very wide.
   - **Suggestion:** a block bootstrap over fixed-size chunks (e.g. 1,000 tokens) within each speaker and stratum, keeping documents as clusters where n ≥ 8.
4. **Publication date vs recording date.** This doesn't matter for P1, but for the Cook 2014 and Thiel 2007 splits a podcast published after the split may have been recorded before it. CWT ep. 61, for example, was recorded 28 Jan 2019 and published 27 Feb 2019.
   - **Suggestion:** `date` = recording date when the source states it, otherwise the publication date, with `notes` saying which. Alternatively, add a `date_basis` column, but the manifest schema is yours to change, so I haven't.
5. **Uneven turn lengths.** Interview turns include many one-word turns ("Yeah.", "Thank you."). That is fine for rates, but KWIC and the annotation sample should sample from turns of at least ~40 tokens.

## 7. Estimate for the full roster

The pilot took one session: 9 parsers, 141 documents, and about 285k tokens. Fetching is cheap (about 2.5 s per page per host). The cost is in *finding* publisher transcripts and writing a parser for each new site. Expected difficulty per speaker:

| speaker | outlook |
|---|---|
| Thiel | Medium–hard. Essays are reachable (Cato Unbound, First Things). Pre-2007 long-form spoken material with transcripts is scarce, so **the before side of the 2007 split will likely be secondary-only and thin**. The web.archive.org block hurts here. |
| Andreessen | Easy. pmarchive, a16z essays, and Lex transcripts. |
| Cook | Hard for pre-2014 core: mostly video or conference write-ups. Commencement speeches are easy. **Expect a pre-2014 core shortfall.** |
| Nadella | Medium. Dwarkesh, Stratechery is paywalled, and his LinkedIn posts may need login, which I will not do. |
| Rabois | Medium–hard. Many podcasts, few labelled transcripts. **Likely core shortfall.** |
| Sacks | Hard for core. All-In has no official diarized transcripts. Essays are fine. **Likely core shortfall.** |
| Hughes | Hard. Few long podcasts with transcripts. Some essays are paywalled (NYT). **Likely shortfall.** |
| Moskovitz | Medium. Medium and blog posts are fine; core is thin. Lecture 2 of the 2014 Stanford class would help if the archive were reachable. |

**Estimate:** with eight agents in parallel, about 3–5 hours of wall-clock time for Stage 3, plus about 1–2 hours of coordinator review (diarization boundaries, parser fixes, merge, verify). Realistically 4 or 5 of the 8 speakers will finish below 50k core tokens without third-party transcripts, which makes decision 3 above the most consequential one.

**Helpful before fan-out:** let this environment reach web.archive.org, or accept that dead pages are out of scope.

## 8. Files

- `scripts/` holds fetch, extract, diarize, merge_manifest, verify, and the shared `common.py`.
- `data/sources/{altman,amodei}.yaml` holds the per-document metadata, parser, speaker aliases, and start markers. It is the single source of truth.
- `data/turns/` holds full labelled transcripts before diarization, for audit.
- `results/checks/` holds the verbatim log and the diarization check log.

---

## Addendum (2026-12-09): Lucas's decisions applied

| # | Decision | Done |
|---|---|---|
| 1 | Include third-party transcripts, flagged | 18 singjupost.com transcripts added (14 Altman, 4 Amodei) as `transcript_quality=auto`, each noted "THIRD-PARTY transcript, accuracy unverified". |
| 2 | Drop the borderline announcement posts | The 7 posts were removed (raw, text, manifest). They are still listed under `dropped:` in `data/sources/altman.yaml`, with the reason. |
| 3 | Stripe 2026 voice mapping | Recorded as confirmed in the source notes. |
| 4 | Musk | Not in the study: `CLAUDE.md` makes him an optional extra after all five pairs, and nothing was collected. `case_study` is removed from the code; groups stay `gay\|comparison`. |
| — | Same-era comparison | `analysis/era_windows_DRAFT.yaml` sets P1 = 2023-01-01 onward, when Amodei's long-form material begins. The full corpus becomes a robustness check. |

**Third-party transcripts: selection and handling**
- **Excluded:** the UN Security Council hearing (testimony), the AWS keynote and the Jamie Dimon IPO roadshow (corporate marketing), pages where the target doesn't speak, and singjupost's copy of Dwarkesh (we have the publisher's).
- **Robots:** singjupost's robots.txt blocks AI-*training* crawlers and allows all other agents except on admin paths. Our research User-Agent is allowed.
- **"Show more" toggle:** each page splits the transcript into a hidden block that is served to every visitor, so it is not a paywall. It often splits a paragraph in half, so the halves are rejoined in code; the raw file is untouched.
- **Label variants:** bold names, plain all-caps names, `NAME (hh:mm:ss – hh:mm:ss):`, italic cold opens, and one garbled "Sure AUDIENCE:", which is split out so the audience question isn't attributed to Altman. Leading timestamps are stripped.
- **Teasers:** a paragraph is dropped if at least half its words are in sentences that recur later in the same text. Sentences of at least 6 words are compared, ignoring case and whitespace. This caught one teaser. The Garry Tan cold-open montage mostly doesn't recur verbatim (1 of 4 sentences) and is kept.
- **Dates:** the event date stated in the transcript intro (10 documents). Otherwise the page's publication date, noted as possibly later than the event (6). Lex #367 uses lexfridman.com's episode date. **Check:** the DealBook page is titled "Summit 2025" but dated Nov 2026.
- **Lex #367** comes from the third-party transcript, which fills the gap noted in section 4.

**Defect found and fixed: duplicated footnotes on darioamodei.com.** Re-sampling with a larger sample and a new seed caught it. Each footnote marker carries a hidden tooltip containing the full footnote text, and that text was being spliced mid-sentence *and* duplicated, since it also appears in the footnote list. Removing it took about 5,900 tokens out of 7 essays. The verbatim check now applies the same two documented removals, hidden tooltips and footnote markers, to its reference text. The lesson: 3 passages per document is too few. **I'll use 6 per document from now on**, for the fan-out too.

**Checks after these changes**
- verify: 152 rows, 0 errors.
- Verbatim: 912/912 passages (6 per document, seed 7) and 456/456 (3 per document, default seed).
- Diarization: all 28 transcripts re-read (`results/checks/diarization_checks.md`).

**Totals (tokens)**

| | Altman, all dates | Altman, 2023+ | Amodei, all dates | Amodei, 2023+ |
|---|---:|---:|---:|---:|
| core, published | 53,115 (7) | 35,566 (5) | 57,359 (3) | 57,359 (3) |
| core, third-party | 92,062 (14) | 83,703 (13) | 31,004 (4) | 31,004 (4) |
| secondary | 105,885 (117) | **8,305 (8)** | 59,885 (7) | 59,885 (7) |

**New shortfall from era matching.** Within the window, Altman's secondary is about 8k tokens against Amodei's 60k. Since 2023 Altman publishes long-form writing either on openai.com (corporate, excluded) or in paywalled op-eds (Washington Post), and his blog has gone quiet. This is structural, so I haven't padded it. Options:
- (a) report the P1 secondary contrast as underpowered;
- (b) allow openai.com posts signed by Altman, coded `letter` / `ghostwriting_risk=high`;
- (c) run the P1 secondary contrast on the full date range, with the era caveat.

---

## Addendum 2 (2026-12-09): interviews only

Lucas restricted the study to spoken interviews. All written texts were removed from the working corpus: 117 Altman blog posts, essays and letters, and 7 Amodei essays. They are listed under `dropped:` in the sources files and recoverable from commit `34ce061`. `CLAUDE.md` is updated: the genre rule, the single `core` stratum, the transcript-source order, era matching, 6-passage verbatim checks, interview-only fan-out leads, the block bootstrap, and a decisions log (§5). `verify.py` now rejects any genre other than podcast or interview.

**P1 corpus now:** 28 documents. verify: 0 errors. Verbatim: 168/168 (6 per document).

| | all dates | 2023+ (era window) |
|---|---:|---:|
| Altman | 145,177 tokens, 21 docs (53k published + 92k third-party) | 119,269, 18 docs |
| Amodei | 88,363 tokens, 7 docs (57k published + 31k third-party) | 88,363, 7 docs |

The written-text shortfall from Addendum 1 no longer applies.
