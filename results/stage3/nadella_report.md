# Stage 3 report: Satya Nadella (`nadella`, comparison, P3)

## Documents

`tokens` = Nadella's own tokens (spaCy, as in the manifest).

| doc_id | date (basis) | venue / interviewer | quality | tokens |
|---|---|---|---|---:|
| nadella_ms_govcloud2014 | 2014-12-09 (news.microsoft.com publication date; event date not stated) | One Government Cloud fireside chat (Curt Kolcun), on stage | published | 4,942 |
| nadella_freakonomics2017 | 2017-09-01 (page says "recorded in September, 2017"; day unknown, set to 1st; page published 2018-03-11) | Freakonomics Radio (Stephen Dubner), full interview | published | 4,009 |
| nadella_decoder2021 | 2021-06-25 (page publication; recorded on Windows 11 launch day) | Decoder (Nilay Patel), The Verge | published | 3,658 |
| nadella_tedworklife2022 | 2022-05-24 (episode date on page) | WorkLife / ReThinking (Adam Grant), TED | published | 3,594 |
| nadella_decoder2023 | 2023-02-08 (page publication; recorded the day of the Bing launch) | Decoder (Nilay Patel), The Verge | published | 2,811 |
| nadella_freakonomics2023 | 2023-06-22 (page publication) | Freakonomics Radio (Stephen Dubner), narrated episode | published | 3,072 |
| nadella_axelspringer2023 | 2023-10-22 (page publication) | Axel Springer Award conversation, Berlin (Mathias Döpfner); Business Insider transcript via Yahoo | published | 5,839 |
| nadella_eladgil2023 | 2023-11-08 (page publication) | Fireside chat hosted by Stripe (Elad Gil) | published | 4,644 |
| nadella_dwarkesh2025 | 2025-02-19 (page publication) | Dwarkesh Podcast (Dwarkesh Patel) | published | 8,955 |
| nadella_dwarkesh2025b | 2025-11-12 (page publication) | Dwarkesh Podcast (Dwarkesh + Dylan Patel; Scott Guthrie also speaks) | published | 10,276 |
| nadella_possible2026 | 2026-06-05 (page publication) | Possible (Reid Hoffman) | published | 7,755 |
| nadella_sj_dealbook2026 | 2026-11-20 (singjupost page date; event date not stated) | DealBook Summit 2026 (Andrew Ross Sorkin) | auto (singjupost) | 3,921 |

## Totals

- **12 documents, 63,476 tokens**: published 59,555 (11 docs), third-party 3,921 (1 doc).
- **Earliest date: 2014-12-09** (the GovCloud fireside chat, ten months into his CEO tenure). Latest: 2026-11-20.
- From 2023-01-01: 47,273 tokens in 8 docs. Before 2023: 16,203 tokens in 4 docs.
- **Thin years.** One document from 2015 to 2020 (Freakonomics 2017) and none from 2024. See the shortfall section.
- Within-speaker split: not applicable to Nadella, and dropped project-wide in any case (coordinator note).

## Checks

- `verify.py --shard nadella --verbatim 6`: 12 rows, **0 errors, 0 warnings**, 72/72 passages verbatim (default seed). I re-ran with `--seed 7` and also got 72/72. The log at `results/checks/verbatim_log_nadella.tsv` is from the default-seed run.
- **Diarization.** I read the label counts and the first and last 3 kept turns for all 12 documents, and also inspected the full turn lists at both ends. Problems found and fixed:
  1. **Possible 2026: cold-open teaser.** Four Nadella paragraphs came before Reid Hoffman's intro, and only 1 was caught by the repeat-teaser filter. I set `start_regex: special episode of Possible`. The Reid/Aria credits at the end go to non-target labels and are dropped.
  2. **Elad Gil 2023: footer leak.** "MY BOOK … High Growth Handbook" was being appended to Nadella's last turn, and the "Other posts" headings were becoming bogus labels. I added `stop_regex: '^MY BOOK'`.
  3. **TED WorkLife 2022: debris.** Inline `[hh:mm:ss]` timestamps and a `[Theme Music]` cue appeared inside paragraphs. The paragraph is now split at each one, so every piece is still a verbatim substring of the raw file, and nothing is rewritten. A bare `[00:00:54]:` label continues the current speaker, which here is Adam Grant's question. A short post-credits exchange of 2 Nadella lines is real speech and doesn't recur, so it is kept.
  4. **Freakonomics: narration.** In the narrated 2023 episode, Dubner's voice-over sits in unlabelled paragraphs between tape excerpts. The generic `labels` parser would have attached that narration to Nadella's turns. The new parser reads only `<blockquote>` tape. Clips of Jeffrey Sonnenfeld are labelled and dropped. The mixed-case label "Satya NADELLA:" is matched explicitly.
  5. **Verge and Business Insider Q&As have no speaker labels.** Questions are bold and answers are plain. I checked every paragraph with partial bold: exactly 1 (the Surface Duo question, 99% bold, correctly classed as interviewer). The intro narration before the first question is dropped (9, 4 and 6 paragraphs). The "Listen to Decoder" promo and pull quotes are excluded. Nothing follows the final answer in either Verge piece.
- Dwarkesh 2025b has three non-target speakers (Dwarkesh Patel, Dylan Patel and Scott Guthrie), all labelled and all dropped.

## New parsers (`scripts/site_parsers/nadella.py`)

- `nadella_boldqa`: edited Q&A with bold questions and plain answers and no labels (theverge.com Decoder, Business Insider on Yahoo). It is configured per source with `para_selector`, `start_regex`, `stop_regex`, `skip_regex`, `host` and `guest`. A paragraph is the interviewer's if at least 80% of its characters are bold.
- `nadella_freakonomics`: reads only `blockquote p` and handles mixed-case labels.
- `nadella_ted`: handles ted.com transcripts with inline timestamps, as described above. The shared `ted` parser keeps the timestamps inside the text.
- `nadella_boldname`: for Substack posts with no "Transcript" heading (blog.eladgil.com). The shared `substack_transcript` parser requires an h1–h3 "Transcript" heading; this one uses a `start_regex` paragraph and an optional `stop_regex` instead.

**Shared-script issues (not edited):**
- `verify.py` cannot verify JSON or PDF raw files. Escaped quotes (`\"`) in JSON would fail verbatim, and PDFs aren't parsed. This blocked two Microsoft-published *Tools and Weapons with Brad Smith* episodes with Nadella (2022-11-30, ~4.6k words, and 2025-05-16, ~3.9k words). Their transcripts exist only as an HTML string inside the JSON from api.simplecast.com, which is what the episode page's JavaScript loads. If `raw_visible_text` JSON-decoded `.json` raw files, both could be added, which would help the thin years.
- The `labels`/`singjupost` date fallback put the raw Unix timestamp `1418135679` into the date for news.microsoft.com, from `<time datetime>`. I overrode it in the sources file.

## Skipped sources

| source | reason |
|---|---|
| CNBC transcripts (2014 Fortt, 2016 ×3, 2018, 2023, 2024) | 403 |
| WEF Davos 2023 and 2024 podcast transcripts | 403 |
| GeekWire Q&As (2017, 2019), Marketplace 2017, Masters of Scale 2021 | 403 |
| Stratechery (2019, 2024, 2026) | paywall |
| Pragmatic Engineer 2026 | paywall (preview only) |
| Tools and Weapons (2022, 2025) | JSON-only transcript; fails the verbatim check (see above) |
| Economic Club of Washington 2017; New Delhi fireside chat 2025 (Microsoft) | PDF only; the pipeline can't parse or verify PDFs |
| Latent Space × No Priors live at Build 2026 (latent.space) | Publisher's AI transcript with visible diarization errors (Nadella's replies merged into Sarah Guo's turns, e.g. "congratulations on an amazing build. No, thank you so much…"). Skipped to avoid misattribution. Could be added (~4k tokens) if Lucas accepts that. |
| Microsoft Copilot 50th-anniversary conversation (singjupost) | too short (~1.2k words for all speakers) |
| Chicago Booth, Fortune 2020, Stanford GSB 2019, Wharton, NPR 2017, Goldman Sachs | under 2k Nadella tokens, or a write-up rather than a full transcript |
| news.microsoft.com speeches (Build, Ignite, Inspire, WPC …) | keynotes (excluded genre) |
| BG2 (2024, 2025), All-In Davos 2025, 20VC, Bloomberg | only AI/third-party transcripts on aggregator sites (happyscribe, podshrink, fireflies, lawwu), with no reliable speaker labels; singjupost doesn't have them |
| Decoder: freakonomics.com/podcast/satya-nadella (2017 episode) | redirects to the full-interview Extra (no duplicate taken) |

## Shortfall, and decisions for Lucas

1. **Target met: 63.5k tokens**, 94% from publisher transcripts. No padding.
2. **Era spread is uneven.** 2014: 1 doc. 2015–2020: 1 doc (2017). 2021–2022: 2 docs. 2023 onward: 8 docs, 47k tokens. Nadella's long-form material, like Cook's, is mostly video or 403/paywalled before about 2021. For the P3 era window, **Nadella's earliest document is 2014-12-09**, but the material is dense only from 2021. If Cook's in-window material starts earlier, P3 contrasts will set Nadella's AI-era talk against Cook's earlier talk.
3. **Possible fix for the thin years:** let `verify.py` handle JSON raw files (coordinator), which would add Tools and Weapons 2022 and 2025 (~7–8k tokens).
4. **Date precision.** Freakonomics 2017 carries the recording month only, set to the 1st. The DealBook 2026 date is singjupost's page date; the event date is unconfirmed.
5. **Topic confound.** Five of the twelve documents (Dwarkesh ×2, Decoder 2023, Possible, DealBook) are AI-platform interviews. Venue and interviewer are recorded in `venue`.
