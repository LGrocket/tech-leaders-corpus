# Stage 3 report: Keith Rabois (`rabois`, gay, P4)

Status: done. 8 documents, **52,362 speaker tokens**, all from transcripts the publisher put out itself (`published`). None are third-party. This is just over the 50k floor, but **there is nothing published after May 2024** (see the shortfall section).

## Documents

| doc_id | date (basis) | venue / interviewer | quality | tokens |
|---|---|---|---|---:|
| rabois_saastr_teams_2017 | 2017-01-10 (saastr.com publication date; event may be earlier) | SaaStr on-stage, Jason Lemkin | published | 5,095 |
| rabois_saastr_teams_lobo | 2019-06-23 (publication date; recorded earlier: host calls him "GP at Khosla", which puts it before Feb 2019) | SaaStr on-stage, Lloyed Lobo | published | 4,020 |
| rabois_floodgate_patternbreakers | 2020-02-03 (episode date on the Floodgate listing, E18; the show's Substack copy is dated 2020-05-09) | Starting Greatness / Pattern Breakers, Mike Maples | published | 4,595 |
| rabois_nfx_contrarians | 2020-06-30 (episode publication date per podcast directories; the page is undated) | NFX Podcast, James Currier | published | 9,726 |
| rabois_saastr_decacorns_2020 | 2020-07-15 (publication date; recorded during the pandemic, probably weeks earlier) | SaaStr video, Jason Lemkin | published | 7,592 |
| rabois_operators_ep14 | 2020-11-09 (Substack publication date) | Operators ep. 14, Delian Asparouhov | published | 10,967 |
| rabois_bengreenfield | 2021-08-05 (episode publication date) | Ben Greenfield Fitness podcast | published | 5,783 |
| rabois_foundersjournal_2024 | 2024-05-21 (publication date, page JSON-LD) | Founder's Journal, Alex Lieberman (Morning Brew) | published | 4,584 |

**Totals:** published 52,362 tokens (8 documents); third-party 0. **Earliest:** 2017-01-10. **Latest:** 2024-05-21.
By year: 2017 (1), 2019 (1), 2020 (4, 32.9k tokens), 2021 (1), 2024 (1). More than half the tokens come from 2020.
The within-speaker split no longer applies (CLAUDE.md §5).

## Checks

- `verify.py --shard rabois --verbatim 6`: 8 rows checked, **0 errors and 0 warnings**. Verbatim: **48/48** passages found (`results/checks/verbatim_log_rabois.tsv`).
- Diarization: `diarize.py --check rabois` was read for every document, including the first and last 3 kept turns and the label counts. I also printed every turn for Operators and Founder's Journal to check that interviewer paragraphs without a label don't continue into Rabois's turns. Problems found and fixed:
  1. **Cold-open teasers.** Floodgate opens with a Rabois clip ("When you learn that there's going to be a bit of ups and downs…") that is not repeated verbatim later. Ben Greenfield opens with two Rabois clips (one was caught by the teaser rule, the other wasn't). Both documents now have a `start_regex` (2 and 4 segments dropped).
  2. **Labels the shared `labels` parser can't see.** NFX, Floodgate and SaaStr 2020 use plain, non-bold, mixed-case labels (`Keith Rabois:`), often as a paragraph of their own. The shared parser accepts only bold or ALL-CAPS labels, so it would have found none. I wrote a plugin (below) that takes an explicit list of speaker names for each source.
  3. **Timestamps.** Operators has `Keith Rabois: [00:06:58] …` at the start of turns. A leading `[hh:mm:ss]` is now stripped.
  4. **Label variants.** SaaStr 2017 uses both `Keith Rabois` and `Keith`. Founder's Journal uses both `Keith Rabois` (once) and `Keith`. SaaStr 2020 has the publisher's typo `Jasom Lemkin`. All variants are listed in `speakers`/`target`.
  5. **Leak test.** I listed every paragraph of more than 12 words ending in "?" inside kept turns (13). All of them are Rabois's own rhetorical questions.
  6. **Footers.** Text before the first label (show notes, intro chrome) is ignored. The last kept turns all end on his sign-off ("Thank you. Pleasure." etc.). Outros and sponsor reads fall in the hosts' turns and are dropped.
- **Left as published:** transcriber annotations inside the text: `[inaudible]` / `[inaudible 00:03:40]` (NFX has about 25; it is the roughest transcript), `[crosstalk 00:57:31]` (SaaStr 2020), and `[01:00:16] _____` (Ben Greenfield). Removing them mid-paragraph would break the verbatim check. **They should be filtered at the tokenisation stage of the analysis.**
- Coverage: the share of words captured in labelled turns is high everywhere. For example, Operators has 13,038 words in turns against roughly 13.2k words on the page; the rest is page chrome.

## New parser

`scripts/site_parsers/rabois.py` → `rabois_named_labels`. A paragraph opens a turn only if it starts with a name from the source's `speakers` whitelist plus a colon, whether or not it is bold. Paragraphs without a label continue the current turn. Text before the first label is skipped. It also handles a leading `[hh:mm:ss]` timestamp, `start_regex` and an optional `end_regex`, and takes the date from `article:published_time` or `<time datetime>` (every source here sets `date:` explicitly anyway). It is a candidate for promotion into `extract.py`, because plain mixed-case labels are common.

**Shared-script quirk (not blocking).** A `ParseError` raised in a plugin is not caught by `extract.py main()`, which prints a traceback instead of `PARSE ERROR`. `extract.py` runs as `__main__`, and plugins import `extract` as a separate module, so the two `ParseError` classes differ. The fix is to catch `Exception` there, or to load the plugins against `sys.modules['__main__']`.

## Skipped sources

| source | reason |
|---|---|
| Lenny's Podcast "Hard truths about building in the AI era" (2026-04-12) | Transcript is behind the **paid** paywall. podscripts.co's copy has no speaker labels. personal-learnings.pages.dev appears to mirror the paid transcript, so it was not used. |
| Invest Like the Best EP.115 (joincolossus.com) | Transcripts need a login. |
| OFF RCRD with Cory Levy (Medium, Sept 2017) | **403** from medium.com. |
| 20VC: Rabois & Mike Shebat (Dec 2023) | The publisher's transcript is a **PDF** on 20vc.substack.com. `verify.py` reads raw files only as HTML/VTT, so a PDF can't pass the verbatim check. Not collected. **Coordinator: add PDF support to verify/extract?** It would also be 3-speaker, with Harry Stebbings labelled "Scarlett 2i2 USB-1". |
| 20VC other episodes (Opendoor memo 2021, buy-low 2022, rejoining Khosla 2024, Glyman) | No publisher transcript. ulisten.ai (third-party) answered **429** twice, so I stopped. |
| SaaStr "Podcasts for the Week with Keith Rabois and Jason Lemkin" | **Duplicate** of the 2020 Decacorns conversation (about 80% 8-gram overlap). |
| a16z "Israel, OpenAI, Opendoor, and DOGE" (2025), Logan Bartlett EP 62/13, Uncapped (Jack Altman 2025), Village Global/Venture Stories (2018–19), World of DaaS, LaBossiere (2025), TWiST 904/905, Cloudflare TV (2020) | Episode pages only, with no transcript in the HTML. Cloudflare TV's "Transcript (beta)" is rendered by JavaScript. |
| Recode Decode (2019), Pomp #648/#1250 | Transcripts on tapesearch need a login or are paywalled. |
| All-In (Dec 2024, Rabois as guest) via happyscribe/ulisten | Third-party, and speaker attribution is unreliable on a 5-voice show. Left to the Sacks agent's All-In policy, and not taken. |
| "Series A with Keith Rabois" (SiriusXM, 12mv2.com transcript) | Rabois is the **host**, not the interviewee. |
| Stanford CS183B "How to Operate" (2014) | Lecture (excluded genre). |
| khoslaventures.com posts | JavaScript-rendered; only show-notes stubs. |
| singjupost.com | No Rabois transcripts. |

## Shortfall and decisions for Lucas

1. **Era gap (most important).** The latest document is May 2024, and 2020 dominates. Rabois's most-heard recent interviews (Lenny 2026, a16z 2025, Uncapped 2025, Invest Like the Best, 20VC 2024, All-In 2024) have no publisher transcript that can be fetched, or are paywalled. If the P4 era window starts in about 2023 (Sacks/All-In era), **only 1 Rabois document (4.6k tokens) falls inside it**. Options:
   - (a) a P4 window starting 2017 or 2020;
   - (b) accept PDF transcripts (20VC/Shebat 2023, which needs a verify/extract change by the coordinator);
   - (c) run the P4 contrast on the full date range, with the caveat.
2. **Total 52k** is just over the floor, and comes entirely from publisher transcripts. No third-party padding was available: singjupost has nothing, and ulisten rate-limited us.
3. The NFX transcript is noisy (many `[inaudible]`). It is kept as `published`, since it comes from the show itself.
4. Ben Greenfield is a health/fitness interview (body, sleep, HRV). That is topically unusual for this corpus and relevant to the `body_mortality` field, so it should be flagged in any venue-covariate analysis.

## Files

- `data/sources/rabois.yaml`
- `data/raw/rabois/`, `data/turns/rabois/`, `data/text/rabois/`
- `data/manifest/rabois.csv`
- `scripts/site_parsers/rabois.py`
- `results/checks/verbatim_log_rabois.tsv`
- Diarization check output: `/tmp/claude-0/s/582637162321/scratchpad/rabois/check.txt`
