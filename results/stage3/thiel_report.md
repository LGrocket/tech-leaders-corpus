# Stage 3 report: Peter Thiel (`thiel`, gay, P2)

Status: done. **15 documents, 103,976 speaker tokens**: 64,522 from publisher transcripts (11 docs) and 39,454 from third-party transcripts (4 docs). verify: 0 errors. Verbatim: 90/90 (6 per document), also 90/90 with seed 7.

Within-speaker split (2007 outing): **dropped** by Lucas (CLAUDE.md §5), so no before/after counts are reported. For the record, the date I found before the change: the Valleywag post "Peter Thiel is totally gay, people" (Owen Thomas) ran on **2007-12-19**. Sources: Queer Majority essay "How Outing a Gay Billionaire Ignited Today's Culture Wars" ("on December 19, 2007, with the headline…"); NNDB; Ryan Holiday, *Conspiracy* (2018), per search snippet (7:05 p.m., 19 Dec 2007). Towleroad's 2007-12-21 post links valleywag.com/335894/peter-thiel-is-totally-gay-people. The original post (gawker.com/335894) is now 404 and web.archive.org is unreachable.

## Documents

`token_count` = spaCy tokens excluding whitespace/punctuation, Thiel's turns only.

| doc_id | date (basis) | venue / interviewer | quality | tokens |
|---|---|---|---|---:|
| thiel_charlierose_2005 | 2005-07-25 (broadcast date on episode page) | Charlie Rose (PBS) | published | 2,986 |
| thiel_stanfordlawyer_2011 | 2011-05-31 (page date, Spring 2011 issue) | Stanford Lawyer magazine, with Mark A. Lemley | published (**BORDERLINE**, edited print Q&A) | 3,262 |
| thiel_kristol_2014 | 2014-07-29 (taping date on page) | Conversations with Bill Kristol ep. 9 | published | 12,664 |
| thiel_charlierose_2014 | 2014-09-19 (broadcast date on episode page) | Charlie Rose (PBS) | published | 3,601 |
| thiel_cwt001 | 2015-04-06 (publication date; live event, recording not stated) | Conversations with Tyler ep. 1 (Tyler Cowen, live at Mason) | published | 9,191 |
| thiel_portal001 | 2019-07-17 (release date on wiki) | The Portal ep. 1 (Eric Weinstein) | auto (theportal.wiki) | 16,724 |
| thiel_hoover_2020 | 2020-01-17 (recording date, Hoover) | Uncommon Knowledge (Peter Robinson), Mont Pelerin Society meeting | published | 4,387 |
| thiel_hoover_2021 | 2021-12-07 (recording date, Hoover podcast feed) | Uncommon Knowledge (Robinson) | published | 5,114 |
| thiel_hoover_2022 | 2022-11-09 (publication date) | Uncommon Knowledge (Robinson), Fiesole | published | 5,450 |
| thiel_cwt210 | 2024-02-21 (recording date on page) | Conversations with Tyler ep. 210 (live in Miami) | published | 10,140 |
| thiel_hoover_2024a | 2024-10-08 (recording date on page) | Uncommon Knowledge (Robinson), part 1 | published | 4,276 |
| thiel_hoover_2024b | 2024-10-08 (recording date on page) | Uncommon Knowledge (Robinson), part 2 | published | 3,451 |
| thiel_sj_rubin | 2025-03-02 (premiere date in transcript intro) | The Rubin Report (Dave Rubin) | auto (singjupost) | 9,045 |
| thiel_sj_peterson | 2025-04-25 (episode date in transcript intro) | Jordan B. Peterson Podcast | auto (singjupost) | 7,504 |
| thiel_sj_douthat | 2025-06-26 (episode date in transcript intro) | Interesting Times with Ross Douthat (NYT) | auto (singjupost) | 6,181 |

- **Totals:** published 64,522 (11 docs); third-party 39,454 (4 docs); total 103,976.
- **Date range:** earliest 2005-07-25, latest 2025-06-26.
- **Spread:** 2005 (1), 2011 (1), 2014 (2), 2015 (1), 2019 (1), 2020–2022 (3), 2024 (3), 2025 (3). There are 9 interviewers.
- **Venue concentration:** Hoover/Robinson accounts for 5 docs and 22.7k tokens. Note that 2024a and 2024b are one session released in two parts.

## Checks

- `verify.py --shard thiel --verbatim 6`: 15 rows, 0 errors, 0 warnings, 90/90 passages. Log: `results/checks/verbatim_log_thiel.tsv`.
- **Diarization:** I read every document's label counts and its first and last 3 kept turns. Captured turn words / visible page words are 0.91–0.98 everywhere; the rest is page chrome and timestamps.
- **Leak test:** no interviewer label strings occur inside Thiel's text.
- **Problems found and fixed:**
  1. **Kristol:** section headings ("V: The Need for Growth") and the closing `[END]` would have been appended to Thiel turns, and Roman-numeral headings would have been read as labels by the generic parser. A plugin parser now skips all-bold heading paragraphs, the TOC and `[END]`.
  2. **theportal.wiki:** a stray editor marker "End" sat at the end of one Thiel paragraph. It is removed in code (1 occurrence, logged as `end_markers_removed`).
  3. **Stanford Lawyer:** the magazine end-mark `<strong>SL</strong>` was appended to the last answer. It is removed (logged).
  4. **Charlie Rose captioner mislabels:** one turn is labelled "Nafta In The U.S. Today:" (2005, a 10-word Rose question). Another is labelled "Ok:" (2014, 39 words, probably Thiel but unverifiable). Both are left as unmatched labels, so they are dropped rather than guessed.
  5. **Rubin date:** the singjupost parser's date regex reads only full month names. It missed "premiered on Mar 2, 2025" and fell back to the page date (2025-03-05). I set `date:` in the sources file, with the basis in `notes`.
- **Cold opens:** Hoover 2024a/b, Douthat and Peterson open with host monologues. No Thiel teaser clips were found, so no `start_regex` was needed.
- **Left verbatim:** publisher stage directions in CWT (`[laughter]` ×11, `[applause]`, `[laughs]`) and one `[break]` in Portal.

## New parsers (`scripts/site_parsers/thiel.py`)

- `thiel_hoover`: hoover.org uses three label styles across page generations: `>> Peter Robinson:` (2024), `<em>Peter Thiel:</em>` (2022) and plain `Peter Thiel:` (2020/21). Neither `labels` nor `singjupost` reads the non-bold, mixed-case forms.
- `thiel_charlierose`: charlierose.com loads its transcript as a fragment (`/video/transcripts/<id>`) in `<dd><a>Name:</a><span>…</span></dd>` form. The fragment is the stored raw file, the way the pilot stored Stripe's VTT.
- `thiel_kristol`: conversationswithbillkristol.org, labels in `<span class="colon">`, with headings and an end marker to skip.
- `thiel_portalwiki`: a wrapper around `p_singjupost` that removes the "End" marker.
- `thiel_stanfordlawyer`: bold question followed by `<br>` and the answer inside one `<p>`. Only the first Q and A carry name prefixes.
- **Shared-script issue (not edited):** the `singjupost`/`labels` date regex in `extract.py` only matches full month names ("March 2, 2025"), not abbreviations ("Mar 2, 2025"). I worked around it with `date:` in the sources file.

## Skipped sources and leads not taken

- **Duplicates:**
  - singjupost copies of Hoover "Apocalypse Now" I and II (the publisher's transcript is used).
  - Charlie Rose full-episode pages /videos/25269 and /videos/23840 (they contain the same Thiel segments as 10728 and 6318).
  - LessWrong partial copy of Portal ep. 1.
- **Too short:** Charlie Rose "Economy Update" panel, 2008-10-10 (/videos/11797, also 21516). It is labelled, but has only about 1.1k Thiel words.
- **Hoover pages with no transcript:** "Peter Thiel on 'The Straussian Moment'" and "Peter Thiel on markets, technology, and education" (video only). The Mont Pelerin episode-script PDF duplicates the HTML transcript.
- **PDF only (no PDF library in the venv, and verify.py reads raw as HTML):** Tim Ferriss Show ep. 28 transcript (tim.blog PDF, 2014), Bill Kristol PDF (the HTML version is used), CNET Q&A 2011 (Cato clips PDF, print Q&A).
- **Paywalled or login:** NYT's own Douthat transcript (third-party copy used instead), Big Think interview (login).
- **Not pursued:**
  - Joe Rogan #2190 (2024): only AI transcription sites (Happyscribe, Tapesearch login).
  - A GitHub repo "haeretici/peter-thiel-interviews-transcripts": not reachable from this session, provenance unknown, likely self-made AI transcripts.
  - Greylock/Reid Hoffman transcript: undated, garbled.
  - A singjupost "eschatology of capitalism" page: not checked; probably not a Thiel interview.
- **Excluded genre:** Hamilton College 2016 commencement (singjupost), Antichrist lectures, RNC 2016 speech.

## Shortfall and decisions for Lucas

1. **No shortfall on volume:** 104k, inside the 50–110k band.
2. **Thin 2006–2013 coverage.** There is one document per period: 2005 Charlie Rose (3.0k) and the 2011 Stanford Lawyer Q&A (3.3k). I searched for more (Hoover/UK archives, Charlie Rose guest list, Cato/CNET, Big Think, Stanford, Kristol) and found nothing else that is both labelled and at least 2k tokens and not paywalled, PDF-only or AI-transcribed. If era windows for P2 start late (Andreessen's podcast material is mostly 2014+), this hardly matters.
3. **DECIDE: Stanford Lawyer 2011.** It is an *edited print Q&A* of a conversation, not a verbatim transcript, and speakers are assigned by layout (bold = Lemley). Keep it, or drop it as closer to a written text? It is flagged `BORDERLINE` in `notes`.
4. **Hoover 2024a/b** are one recording split into two documents. If documents are used as bootstrap clusters, merge them.
5. **38% third-party:** Portal (fan wiki) and 3 singjupost transcripts, all 2019+. Pre-2019 material is all publisher text.
6. **Hoover/Robinson is 5 of 15 docs (22%).** The interviewer topic steer (end times, Antichrist, totalitarianism) will load `sacred_apocalyptic`. Report rates by venue as planned.

## Files

- Sources: `data/sources/thiel.yaml`
- Parsers: `scripts/site_parsers/thiel.py`
- Data: `data/raw/thiel/`, `data/turns/thiel/`, `data/text/thiel/`
- Manifest: `data/manifest/thiel.csv`
- Verbatim log: `results/checks/verbatim_log_thiel.tsv`
