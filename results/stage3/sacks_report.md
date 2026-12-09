# Stage 3 report: David Sacks (`sacks`, comparison, P4)

Status: done, with a **shortfall: 44,174 tokens against the 50k floor**. 10 documents, all `core`. verify: 0 errors. Verbatim: 60/60.

## 1. Documents

`token_count` = Sacks's own tokens (spaCy, no punctuation or whitespace).

| doc_id | date (basis) | venue / interviewer | transcript_quality | tokens |
|---|---|---|---|---:|
| sacks_upfront_2019 | 2019-03-06 (sonix.ai publication date; the event was late Feb or early Mar 2019) | Upfront Summit 2019, on stage with Kara Nortman | auto (sonix.ai) | 3,674 |
| sacks_nfx_2020 | 2020-04-09 (nfx.com publication date; recorded during the COVID lockdown) | NFX Podcast, with Pete Flint | published | 5,684 |
| sacks_allin_e110 | 2023-01-08 (Substack publication date; the episode aired about a day earlier) | All-In E110, co-host | auto (allintranscripts.substack.com) | 3,101 |
| sacks_allin_e111 | 2023-01-14 (same basis) | All-In E111, co-host | auto (same) | 4,159 |
| sacks_allin_e112 | 2023-01-20 (same basis) | All-In E112, co-host | auto (same) | 3,487 |
| sacks_hewitt_2023 | 2023-08-17 (hughhewitt.com publication date) | Hugh Hewitt Show (Ukraine, national security) | published | 7,812 |
| sacks_allin_trump_2024 | 2024-06-20 (episode date per the Roll Call Factbase listing) | All-In, "In conversation with President Trump" (co-host and questioner) | auto (allintranscripts.substack.com) | 2,516 |
| sacks_torenberg_2024 | 2024-12-11 (Substack publication date; recorded "well before the election", probably Upstream E4, Apr 2023) | Erik Torenberg (Upstream/Turpentine), **edited** transcript | published | 4,291 |
| sacks_hewitt_2025 | 2025-12-16 (publication date; the page says "Tuesday", and 16 Dec 2025 was a Tuesday) | Hugh Hewitt Show, as White House AI & crypto czar | published | 3,437 |
| sacks_allin_jensen_out | 2026-11-14 (singjupost publication date; the episode may be a day or two earlier) | All-In ("Jensen OUT as Nvidia CEO"), co-host | auto (singjupost.com) | 6,013 |

## 2. Totals

- **Total: 44,174 tokens in 10 documents.** That is about 5.8k short of the 50k floor.
- **By source:** publisher transcripts 21,224 tokens (4 documents), third-party 22,950 tokens (6 documents).
- **All-In share:** 19,276 tokens in 5 documents, which is **43.6%**. That is under the cap of roughly half.
- **Date range:** earliest 2019-03-06, latest 2026-11-14. Every document is inside the P4 window (2017-01-01 onward).
- **Spread by period:**

  | period | tokens | docs | what |
  |---|---:|---:|---|
  | before 2023 | 9,358 | 2 | 2019 Upfront, 2020 NFX |
  | 2023 | 18,559 | 4 | three All-In episodes from Jan 2023, Hewitt in Aug 2023 |
  | 2024 | 6,807 | 2 | |
  | 2025–26 | 9,450 | 2 | |

  The coordinator asked for a good share before 2023. That is only partly met (21%, or 45% if the January 2023 All-In episodes are counted as late-2022 material). See section 6.
- **Thiel/Cook date split:** not applicable to Sacks. Within-speaker splits have also been dropped project-wide.

## 3. Checks

- **verify.py** (`--shard sacks --verbatim 6`): 10 rows, 0 errors, 0 warnings.
  - Verbatim passed 60/60 with the default seed and 60/60 with `--seed 7`. The log `results/checks/verbatim_log_sacks.tsv` holds the seed-7 run.
- **Diarization:** I read the label counts and the first and last 3 kept turns of every document (output in `/tmp/claude-0/s/582637162321/scratchpad/sacks/diarize_check.txt`). I also compared each page's word count with the words captured in turns: 93–99% for every document, with the remainder being page chrome and show notes. I fixed these problems:
  1. **Timestamps (singjupost All-In).** Turns there begin `[00:04:33]`. The shared `singjupost` parser strips only `(hh:mm – hh:mm)`, so these brackets ended up in the kept text. I switched this document to my plugin, which strips a leading `[hh:mm:ss]`.
     - Played clips (`VIDEO CLIP BEGINS`/`ENDS`, and a Dario Amodei clip) are labelled separately and dropped.
  2. **Footer leaks.**
     - Hewitt: "End of interview." was being appended to Sacks's last turn in 2023.
     - Sonix: the "The above video transcript … transcribed by Sonix" blurb was being appended to his last turn.
     - Both are now cut with `end_regex`. The parser raises an error if the marker is missing.
  3. **Inline label (Hewitt 2023).** One paragraph contains "…when the foreign… HH: That's actually incorrect, David." The host's interruption was inside a DS turn. Labels that follow sentence-final punctuation are now split into a new turn (1 split).
  4. **Mislabel in the machine-diarized All-In E112.** A host's question, "Sacks, Ipu, can you please explain to me why Alec Baldwin…", is labelled `Sacks:`. It is reassigned by an explicit, documented `reassign` rule in the sources file, so it is no longer kept. I searched all kept text for other turns addressing Sacks by name and found none.
- **Other Davids:** the targets are exact (`Sacks`, `DAVID SACKS`, `David Sacks`, `DS`). Bare "David" is never used. On allintranscripts, Friedberg is labelled `Friedberg`.

## 4. New parser

`scripts/site_parsers/sacks.py` → `sacks_named_labels`. It is a whitelist-label parser: a paragraph opens a turn only if it starts with a name in the source's `speakers` list, an optional `(mm:ss)`, and a colon. It also supports:
- an optional leading-timestamp strip;
- `end_regex` and `start_regex`;
- inline-label splitting;
- an explicit `reassign` list.

**Why it was needed:**
- The shared `labels`/`singjupost` logic accepts only bold or ALL-CAPS labels. allintranscripts uses `<em>Sacks:</em>`, and Hewitt uses plain `HH:`/`DS:`.
- NFX puts the label `David Sacks (01:43):` in its own paragraph.
- singjupost's `[hh:mm:ss]` timestamps are not stripped by the shared parser.

**Shared-script bug (not edited):** in `extract.py`, `p_singjupost`'s `TS_LEAD` handles only `(hh:mm:ss – hh:mm:ss)`. Newer singjupost pages use a single leading `[hh:mm:ss]`, which then ends up in the corpus text. Other agents using `singjupost` on newer pages should check for this. A one-line fix to `TS_LEAD` would cover it.

## 5. Skipped sources

| source | reason |
|---|---|
| allin.com | No transcripts. It is a podcastai.com portal with no episode or transcript routes. |
| All-In RSS (libsyn) | No `podcast:transcript` tags. |
| ulisten.ai (many All-In transcripts, 2020–2026) | Vercel bot challenge ("Security Checkpoint"). Not circumvented. |
| podcasts.happyscribe.com / happyscribe.com | Cloudflare challenge. Not circumvented. |
| podscripts.co | Transcripts have no speaker labels. |
| speakai.co | Transcript is loaded by JavaScript; not in the HTML. |
| spoken.md (20VC 2020, All-In) | Paywall. Only a preview is free; the full text needs credits. |
| audioscrape.com | Partial page; bulk text is "licensed", per robots.txt. |
| newsfilter.io | Summaries only; transcripts need a login. |
| colossus.com (Invest Like the Best, 2021) | Login wall. |
| ceointerviews.ai (Megyn Kelly 2022, Robert Wright Nonzero 2022) | 403 Cloudflare. |
| rollcall.com Factbase (Trump on All-In) | JavaScript-rendered. The allintranscripts copy was used instead; it is the same conversation, taken once. |
| thefp.com (Honestly, 2022) | No transcript on the page. |
| saastr.com Podcast #349 | Excluded genre: an excerpt of a stage talk, monologue only. |
| npr.org transcript | 403. |
| jsis.washington.edu "David Sacks Interview" | A different David Sacks (the CFR Taiwan scholar). |
| singjupost All-In guest episodes where Sacks barely speaks (Ackman 199 words, Jensen Huang 761, Isaacman 9) | Below the ~2k-token threshold. |
| G20 Innovation panel with Musk (1.3k words) | Below the threshold; also a panel. |
| allintranscripts "Vivek speaking with Elon and David" (X Space, 2023; Sacks about 2.1k words as moderator) | Not taken. He is the moderator, not the interviewee; the format is a campaign event. Available if wanted (label `David`; no other David in it). |
| Bloomberg, CNBC, Dasha Burns/Politico, Rubin Report, Megyn Kelly, Tucker Carlson, Charlie Kirk, Bitcoin 2025 fireside | Audio or video only. No labelled text transcript found. |
| Lex Fridman, Conversations with Tyler, Joe Rogan, Ross Douthat | No Sacks episode with a transcript found (Douthat is paywalled anyway). |

## 6. Shortfall and decisions for Lucas (flagged)

1. **Shortfall: 44.2k tokens (floor 50k).** The main constraint is that All-In, his largest body of speech, has almost no accessible *diarized* text.
   - singjupost covers few weekly episodes with Sacks (he was largely absent from Jan 2025 to Mar 2026 while czar).
   - The big archives (ulisten.ai, HappyScribe) sit behind bot challenges.
   - Many of his other appearances exist only as video.
   - Options:
     - (a) accept 44k;
     - (b) allow the X-Space moderator document (+~2k);
     - (c) have someone obtain ulisten.ai/HappyScribe pages manually or by agreement. Lucas's call, since that touches the "no getting around challenges" rule.
2. **Quality of the allintranscripts texts (4 documents, 13.3k tokens).** The site says they were "generated by AWS Transcribe + GPT-3/GPT-4o and might be inaccurate". The wording may have been cleaned by an LLM rather than being verbatim speech, and one mislabel was found and fixed. They are flagged `auto` with that note. **Keep or drop?** Dropping them takes the total to 30.9k.
3. **Edited transcript.** `sacks_torenberg_2024` is the host's *edited* version of the conversation. It is flagged in notes. Keep?
4. **Before-2023 share is thin** (9.4k tokens in 2 documents, about 21%), against the coordinator's request for a good share before 2023. Sacks's 2017–2022 long-form material with labelled text is mostly All-In (blocked, see 1) or video. If the January 2023 All-In episodes count as late-2022 material, the share is 45%.
5. **Venue and role confound.** Half of the corpus has him as a *co-host* (All-In) and the rest as an interviewee. In the Trump episode he is mainly the questioner. Rates for P4 should be reported by venue or role.

## 7. Files

- `data/sources/sacks.yaml`
- `data/raw/sacks/`, `data/turns/sacks/`, `data/text/sacks/`
- `data/manifest/sacks.csv`
- `scripts/site_parsers/sacks.py`
- `results/checks/verbatim_log_sacks.tsv`
