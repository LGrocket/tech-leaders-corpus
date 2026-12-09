# Stage 3 report: Tim Cook (`cook`, gay, P3)

Status: collection finished. **Shortfall: 40,011 speaker tokens across 9 documents, against the 50k floor.**
The within-speaker 2014 split was dropped (CLAUDE.md §5, coordinator message), so no before/after counts are given. Dates were still set carefully, because they feed the P3 era window.

## Documents

`tokens` = Cook's own tokens (spaCy, excluding punctuation), from `data/manifest/cook.csv`.

| doc_id | date (basis) | venue / interviewer | quality | tokens |
|---|---|---|---|---:|
| cook_fortune_goldman2012 | 2012-02-14 (event date) | Goldman Sachs Technology & Internet Conference, on-stage Q&A; transcript by Fortune (P. Elmer-DeWitt) | auto (third-party) | 4,746 |
| cook_sj_charlierose2014 | 2014-09-12 (air date of part 1, stated on page) | Charlie Rose, PBS (two-part interview, 12 and 15 Sept 2014) | auto (singjupost) | 6,953 |
| cook_sj_charlierose2015 | 2015-12-20 (60 Minutes air date; recording date not stated) | Charlie Rose, CBS 60 Minutes (extended interview) | auto (singjupost) | 5,400 |
| cook_sj_fortune_china2017 | 2017-12-06 (event date, stated) | Fortune Global Forum Guangzhou, Adam Lashinsky, on stage | auto (singjupost) | 2,831 |
| cook_msnbc_revolution2018 | 2018-03-28 (taping date; aired 6 Apr 2018) | MSNBC/Recode town hall "Revolution", Chris Hayes and Kara Swisher, Chicago | published | 4,783 |
| cook_npr2018 | 2018-06-04 (interview day, stated) | NPR Morning Edition, Steve Inskeep | published (NPR text via member station KPCW) | 3,932 |
| cook_cbs2019 | 2019-06-03 (interview day, after WWDC keynote) | CBS Evening News, Norah O'Donnell (extended transcript) | published | 1,749 |
| cook_outside2020 | 2020-12-09 (episode publication; recorded about Oct 2020) | Outside Podcast, Michael Roberts | published | 5,744 |
| cook_dualipa2023 | 2023-11-17 (episode release date) | Dua Lipa: At Your Service (BBC/Service95) | auto (newsletter transcript, aletteraday.substack.com) | 3,873 |

**Totals:** 40,011 tokens in 9 documents, of which 16,208 are published (4 docs) and 23,803 third-party (5 docs). **Earliest 2012-02-14, latest 2023-11-17.** By era: 2012 4.7k, 2014 7.0k, 2015 5.4k, 2017 2.8k, 2018 8.7k, 2019 1.7k, 2020 5.7k, 2023 3.9k. Nothing from 2024–2026. The interviewers are all different except Charlie Rose (two docs) and Fortune (two docs, different reporters).

## Checks
- `verify.py --shard cook --verbatim 6`: 9 rows, 0 errors, 0 warnings. **Verbatim: 54/54** (`results/checks/verbatim_log_cook.tsv`).
- `diarize.py --check cook`: I read the label counts and the first and last 3 kept turns of every document. I also scanned for interviewer-like questions (longer than 60 characters, ending in "?") inside Cook's turns: all were Cook's own rhetorical questions. Problems found and how I fixed them:
  1. **MSNBC cold open and teasers.** The broadcast opens with an announcer montage of Cook soundbites, and before each commercial break there is a "still ahead" clip that repeats later answers. `start_regex` drops the cold open (10 segments). Everything inside `((BEGIN VIDEOCLIP))` … `((END VIDEOCLIP))`/`((COMMERCIAL))` is labelled `CLIP:<name>` and dropped. That covers 3 teaser bites by Cook and a Steve Jobs archive clip. Stage directions such as `(APPLAUSE)` lines are skipped. The "MS NOW" footer is cut.
  2. **NPR.** Questions are unlabelled bold paragraphs, and only the first answer carries the label "Apple CEO Tim Cook:". In `bold_q` mode a bold paragraph counts as the interviewer and the plain paragraphs that follow count as Cook. The label text is stripped and the "Copyright NPR" footer is cut.
  3. **CBS.** Several turns sit inside one `<p>`, separated by `<br>`. The parser splits a paragraph at a `<br>` that is followed by a bold label.
  4. **Outside.** The labels include "Michael Roberts (Host)" and "Roberts (narrating)", which the generic `labels` regex does not accept, so the narration would have leaked into Cook's turns. The plugin regex accepts parentheticals. One typo in the transcript, "Cook. Uh. / It's a pond.", sits inside a Roberts turn and is lost (4 words).
  5. **Dua Lipa.** The newsletter's "Thank you for reading A Letter a Day…" footer was being appended to Cook's last turn. `stop_regex` now cuts it.
  6. **Charlie Rose composite (see decision 1).** The cut is made by `start_regex`/`end_regex` on the singjupost turns.
- Fortune GS 2012 has no question text. The questions were replaced by 12 bold topic headings, which are dropped, so every body paragraph is Cook's.

## New parsers (`scripts/site_parsers/cook.py`)
- `cook_labels`: a generic labelled-transcript parser. It handles parenthetical and comma-suffixed labels ("TIM COOK, CEO, APPLE"), `<br>`-separated turns, TV-script clip and commercial segments, stage directions, `bold_q` (bold question paragraphs), `start_regex`/`end_regex`/`stop_regex`, and `narration_regex` for TV voice-over. Used for MSNBC, NPR, CBS, Outside and Dua Lipa.
- `cook_sj_range`: the shared `singjupost` parser plus a start/end cut, so that one composite page can be split into two dated documents.
- `cook_fortune_gs`: the Fortune 2012 layout (bold headings followed by answers).
- No shared-script bugs were found. One limitation: the shared `labels`/`singjupost` label regex accepts only numeric parentheticals, so labels like "Roberts (narrating)" fall through as continuations of the previous speaker. That is worth promoting into `extract.py`.

## Skipped sources
- **time.com** TIME interview with Nancy Gibbs and Lev Grossman, 10 Mar 2016. A full publisher transcript, about 6–7k Cook tokens. The site answers **406 to the project crawler User-Agent** but serves a browser UA. I treated that as a refusal and did not work around it. It is listed under `dropped:`.
- **cnbc.com: 403.** This blocks the Jim Cramer transcripts (2017, Jan 2019, Sept 2025), Becky Quick at Berkshire Hathaway 2019, and the CNBC post-earnings interview 2017. I did not use a scraped copy of the 2019 Becky Quick transcript on hotnewsinworld.com: it reproduces CNBC's text, which CNBC refuses to serve us, and the site is an ad-scraper. Yahoo Finance's syndicated copy of the 2017 Cramer transcript returns 404.
- **Paywalled or 403:** Bloomberg Businessweek complete interviews (Sept 2013, Sept 2014; MacDailyNews has only an excerpt), Washington Post 2016 (about 10k words; connection refused through the proxy), Fast Company 2015/2016/2018 (403, needs JavaScript), and Kara Swisher's *Sway* 2021 on NYT (loopinsight.com has excerpts only).
- **npr.org** is unreachable through the proxy. NPR's own transcript was taken from member station KPCW, which carries NPR's syndicated copy (noted in the source).
- **Not verbatim or not a transcript:** MacRumors and 9to5Mac live-blogs (D10 2012, Goldman Sachs 2013, BoxWorks 2015), Macworld's "D10 in his own words" (an edited roundup), the D11 2013 interview (video only), and the ABC World News interviews of 2014 and 2016 (video only; the article quotes only fragments). Also Axios on HBO 2018 (no transcript), TechCrunch's VICE News Tonight 2018 (excerpts), the David Rubenstein Show 2018 (video), GMA 2026 (article), and CBS Sunday Morning 2020 (article).
- **Unlabelled automatic transcripts:** Table Manners 2025 on podscripts.co, and the Fireside Tapes fireside.fm SRT files, which are garbled ASR.
- **Too short (under 2k Cook tokens):** NBC Rock Center 2012 (extracted, 809 tokens, then removed and listed under `dropped:`). Also the Fortune Feb 2016 Q&A and the MIT Technology Review 2017 edited Q&A (each about 1.2k words).
- **Excluded genre:** keynotes (WWDC and events on singjupost), earnings calls (singjupost, Six Colors), the 2020 antitrust hearing (Rev), the MIT 2017 commencement, and the Trump manufacturing announcement.

## Decisions for Lucas
1. **Charlie Rose composite page (about 12.4k tokens, 31% of Cook's corpus).** singjupost published, under "September 12, 2014" and with a 2026 retrospective framing, a page that splices the **2014 PBS interview** together with a later interview. I split it by content. The first doc runs up to the Bono/U2 section and covers the Watch launch, Beats, IBM, Snowden and the U2 album, which places it in Sept 2014. The second doc starts at "What is it about Apple?" and covers his coming out (after Oct 2014), "1.5 million apps", the Angela Ahrendts hire, car-project hiring and encryption. I matched it to **Charlie Rose's 60 Minutes interview aired 20 Dec 2015**. The boundary and the 2015 attribution are my inference, not stated on the page. Accept the split, or drop the second part?
2. **Goldman Sachs 2012** is an investor-conference fireside Q&A, and the transcript is Fortune's edited version with the questions removed. The coordinator listed GS chats as leads, but the genre sits close to "investor roadshows / earnings calls". Keep it (4.7k tokens, one of only two pre-2014 sources) or drop it?
3. **TIME 2016 (406 to our User-Agent):** allow a fetch with a browser-like UA, or leave it out? It would add about 6–7k published tokens.
4. **Shortfall:** 40k against the 50k floor, and nothing after 2023. Cook rarely gives long interviews, and most of the long ones are video-only or sit on CNBC/Bloomberg/NYT/WaPo, which are blocked or paywalled. Without decision 3 I see no further reachable source.
5. **P3 era window:** Cook's material is spread from 2012 to 2023, with most of it in 2014–2020. If Nadella's corpus starts around 2014 or later, the 2012 GS document falls outside the window anyway.
