# Stage 3 report: Dustin Moskovitz (`moskovitz`, comparison, P5)

**Status:** done. There is a **shortfall**: 5 documents and **37,619 tokens**, against the 50k floor. Every document has a transcript published by its show or outlet. There are no third-party transcripts, because none exist for him (singjupost.com has nothing).

## Documents

| doc_id | date (basis) | venue / interviewer | transcript_quality | speaker tokens |
|---|---|---|---|---:|
| moskovitz_lacy_startups | 2012-05-01 (**approximate**; see below) | Sarah Lacy interview (Startups.com library, launchrock.com copy) | published | 4,830 |
| moskovitz_saastr2017 | 2017-02-07 (event: SaaStr Annual 2017, 7–9 Feb; session day not stated, so the first day is used) | SaaStr Annual 2017, on stage with Alex Konrad (Forbes) | published | 3,345 |
| moskovitz_ferriss686 | 2023-08-10 (publication date on tim.blog; recording date not stated) | The Tim Ferriss Show #686 | published | 13,645 |
| moskovitz_ericries | 2024-06-20 (episode publication date; recording date not stated) | The Eric Ries Show | published | 8,256 |
| moskovitz_stratechery2025 | 2025-10-20 (publication date) | Stratechery Interview (Ben Thompson) | published | 7,543 |

**Totals**
- Published: 37,619 tokens in 5 documents.
- Third-party: 0.
- Earliest date: 2012-05-01 (approximate). Latest date: 2025-10-20.
- 2023 onward: 3 documents, 29,444 tokens. This is relevant for the P5 era window.
- Split dates do not apply: within-speaker splits are dropped project-wide.

**Lacy date.** The page was published 2018-11-19. Its intro says the conversation took place "just before Facebook's IPO" (18 May 2012). He also says Zuckerberg and Priscilla Chan "are going to get married now"; they married on 19 May 2012. So the conversation is from the first half of 2012, probably spring. The day is not known, and 2012-05-01 is a placeholder recorded in `notes`. **Lucas: accept this approximate date, or leave the date blank?**

## Checks
- `verify.py --shard moskovitz --verbatim 6`: **5 rows, 0 errors, 0 warnings. Verbatim 30/30.** Log: `results/checks/verbatim_log_moskovitz.tsv`.
- I read the diarization check (`diarize.py --check moskovitz`) for all 5 documents, including the label counts and the first and last 3 kept turns. Problems found and fixed:
  1. **Eric Ries cold open.** Three teaser clips came before the host's intro. One was a re-transcribed duplicate of a later passage ("up and comers" vs "up-and-comers"), which the generic teaser filter missed. Fixed with `start_regex: Welcome to the Eric Ries Show`.
  2. **Eric Ries inline timestamps.** The transcriber puts `[hh:mm:ss]` markers mid-sentence (142 of them). My parser splits the paragraph at each marker instead of deleting it. That keeps every piece a verbatim substring of the raw page and stops 15-word verbatim passages from spanning a deletion. Continuation paragraphs labelled only `(hh:mm:ss):` are attributed to the previous speaker.
  3. **Stratechery.** Ben Thompson's questions are unlabelled bold paragraphs. Moskovitz's answers open with `DM:` (the first one with `Dustin Moskovitz:`), and plain paragraphs continue his answer. The generic `labels` parser would have merged the questions into his turns, so I wrote a dedicated parser. It also reports any plain paragraph that follows a question; there were none. Kept text stops before the "This Daily Update Interview is also available as a podcast" footer.
  4. **Tim Ferriss preamble.** A copyright/usage notice ("WHAT IS NOT ALLOWED: …") appears before the transcript and has an all-caps pseudo-label. `start_regex` begins the kept text at Tim's first line. The comment section is outside `div.entry-content` and is not captured.
  5. **Lacy "DL:" label.** One answer is labelled `DL:`, a transcriber typo. It sits between two Sarah Lacy questions and answers her ("Why do I feel like those are two different questions?"), so it is attributed to Moskovitz (`target` includes `DL`; noted).
  6. **Lacy leak check.** Lacy's questions are italic. No italic-only paragraph appears inside a Moskovitz turn. A comment-spam paragraph on the page is outside the selector.
- **Leak test.** I read every question sentence in the kept text. All of them are his own rhetorical or reported questions, or questions he puts to the interviewer (e.g. "Was TechCrunch even around in 2004?"). There are no interviewer vocatives ("Dustin, …") in kept text.
- **Coverage, kept words vs all labelled turn words.**
  - Ferriss: 13.0k of 19.3k.
  - Ries: 7.9k of 12.6k.
  - Stratechery: 7.2k of 10.3k.
  - SaaStr: 3.2k of 4.7k.
  - Nothing appears under an unmatched label except the interviewers, the announcer, and the SaaStr intro label "Alex Konrad".
- **SaaStr.** Stage directions ("[laughs]", "[applause]") are kept as published, as in the pilot.

## Parsers
`scripts/site_parsers/moskovitz.py`:
- `moskovitz_ericries` (ericriesshow.com): the label is `Name (hh:mm:ss):<br/>` with no bold, which `labels` doesn't recognise. It also handles inline timestamps and supports `start_regex`.
- `moskovitz_stratechery` (stratechery.com interviews): questions are unlabelled bold paragraphs. The coordinator could promote it for other Stratechery interviews (e.g. Nadella), but the guest label (`DM`) is matched by a speaker-specific regex and would need generalising.

The generic `labels` parser was used for tim.blog (`div.entry-content`), saastr.com (`div.entry-content`), and launchrock.com (`div.bs-m7hpiw`).

**Shared-script issue (minor, cosmetic).** When the `labels` parser falls back to the page publication date, its `date_note` says "singjupost page publication date", even on non-singjupost sites. I avoided this by setting explicit `date:` values with their basis in `notes`.

## Skipped sources
- **Colossus / Invest Like the Best, "Founder's Field Guide" ep. 19:** the publisher's transcript is behind a login. The happyscribe.com auto-transcript returns **403**.
- **startups.com/library/founder-stories/dustin-moskovitz:** returned **HTTP 429**. I used the identical Lacy interview from the launchrock.com copy of the same Startups.com library. The startups.com "founder-interviews" page is the same conversation, so it is a duplicate and was not taken.
- **news.theleanstartup.com/p/dustin-moskovitz-episode and ltse.com podcast page:** the same Eric Ries episode (duplicates).
- **LTSE "Work Innovation Summit" fireside chat with Eric Ries:** the page is only a description, with no transcript.
- **TechCrunch Disrupt SF 2011 and TechCrunch video interviews:** written summaries or video only.
- **Startup Grind 2016 (Katie Benner):** audio only, no transcript.
- **Asana earnings calls and investor-day transcripts (investors.asana.com):** excluded genre.
- **Stanford "How to Start a Startup" lecture 1 (2014):** excluded as a lecture. The only transcripts are YouTube-caption scrapes (tubescript, sozai), and web.archive.org is unreachable.
- **Medium/blog posts and Asana blog posts:** written texts, excluded.
- **Not found** (checked show sites or search): 80,000 Hours, Conversations with Tyler, Dwarkesh, Lenny's Podcast, Big Technology, Decoder, EA Global interview transcripts, singjupost.com.

**Copyright notes.** tim.blog states that the transcript may not be copied for commercial use. Our use is private and non-consumptive. The Stratechery page is a subscriber "Daily Update Interview", but the full text is served on the public URL without a login. There was no paywall, so nothing was circumvented.

## Shortfall and decisions for Lucas
1. **Shortfall: 37.6k tokens vs the 50k floor.** Moskovitz gives few long interviews, and those he gives rarely have published transcripts. I have not padded the corpus with excluded genres. The only remaining route found is the Colossus transcript, which needs a login. I did not attempt it.
2. **Era balance for P5.** 78% of his tokens (29.4k) are from 2023–2025, and 8.2k are from 2012–2017. Era-window overlap with Hughes depends on Hughes's span.
3. **Lacy date** is approximate (2012-05-01); see above.
4. **SaaStr date** is approximate by up to 2 days (the conference ran 7–9 Feb 2017).
5. **Stratechery** is text-first but is also released as a podcast, and Thompson notes it is "lightly edited for content and clarity". Coded `genre: interview`, `published`.
