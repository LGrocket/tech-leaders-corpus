# Tech vs non-tech leaders: project instructions

This repo is the digital-humanities component of Lucas Gutterman's MA paper (Philosophy, The New School for Social Research). It compares how **tech** and **non-tech business leaders** talk in long-form spoken interviews, with each comparison made within one format: the same host on the same show.

**Status (2026-12-21): complete.**
- Report: `results/TECH_VS_NONTECH.md`
- Excel export: `results/TECH_VS_NONTECH_data.xlsx`
- Public explorer: https://lgrocket.github.io/tech-leaders-corpus/docs/

Earlier exploratory work was superseded and moved to `archive/`, with its own README. That covers the original matched-pair design and its reports, packets and lexicons. The pre-archive state is git tag `roster-design-2026-12-21`. Don't extend the archived work unless Lucas asks.

---

## 0. Ground rules

1. **The repo is public** (Lucas, 2026-12-21). The transcripts in `data/` and `reference/` are copyrighted and kept only for non-consumptive text analysis.
   - Don't put corpus text anywhere new (issues, PRs, artifacts, pages) without Lucas's OK.
   - Never paste long passages anywhere. Keep quotes to a sentence.
2. **Corpus text must be verbatim.**
   - Download the original page with `curl` or `requests`, keep the raw file and extract the text in code.
   - Every document traces back to a stored raw file and its sha256.
   - Never use a summarising web tool's output as corpus text.
3. **Only the speaker's own words.** Keep the interviewee's turns and drop the host's and other guests'. A transcript without speaker labels stays out of the analysis.
4. **Interviews only.** The corpus is long-form spoken interviews and podcasts, including on-stage interviews and fireside chats. It excludes:
   - written texts;
   - scripted speeches and keynotes;
   - testimony;
   - posts;
   - earnings calls;
   - corporate PR.
5. **No self-made transcriptions.** Use only existing text transcripts. Never download or transcribe audio.
6. **Be a polite scraper.**
   - Respect robots.txt.
   - Wait at least 2 seconds between requests to the same host.
   - Send a descriptive User-Agent.
   - Skip paywalled content.
7. **Never infer or state anyone's sexuality**, or any other private characteristic, beyond what the person has said publicly.
8. **Lucas makes the interpretive calls.** Mark drafts `DRAFT`. Commit with clear messages and push after each commit.

## 1. Design (final)

- **Groups.** Tech leaders are founders, CEOs, executives and investors in software, internet, computing, semiconductors, AI, crypto and fintech. Non-tech leaders are business leaders in every other industry. Borderline cases count as non-tech: Cuban, Ivanka Trump, Kirtley, Scholl, Kimbal Musk and Dworman. Classification lives in `reference/leaders_manifest.csv` (`cls`) and `reference/ceo_classes.py`.
- **Main comparison.** Four podcasts: *The Tim Ferriss Show*, *Decoder*, *Conversations with Tyler* and *Lex Fridman*.
  - The speaker is the unit: each speaker's documents are pooled.
  - Each show gives a tech mean minus a non-tech mean.
  - The shows are pooled, weighted by the smaller cell.
  - 95% intervals come from a speaker bootstrap within each cell.
  - p-values come from within-show label permutation, with Holm and Benjamini–Hochberg corrections across the 24 measures.
- **Replication.** Economic Club of Washington stage interviews, all by the same interviewer (David Rubenstein).
- **Roster.** Ten tech leaders collected for the original study, in `data/`, keyed by speaker slug. Their episodes on the four shows enter the tech side; six of them appear in the explorer as named reference points.
- **Framing.** The results are descriptive and exploratory. Report effect sizes and intervals, and keep quotes short.

## 2. Repo layout

```
data/            roster corpus: raw/<slug>/*.html.gz, text/<slug>/*.txt, turns/, sources/<slug>.yaml,
                 manifest/<slug>.csv shards, manifest.csv (merged)
scripts/         collection pipeline: fetch.py, fetch_sources.py, extract.py (+ site_parsers/), diarize.py,
                 merge_manifest.py, verify.py, coverage.py, common.py; build_pages.py (public explorer)
reference/       comparison corpora and the final analysis
  build_leaders.py, build_guests.py, fetch_ecw.py + build_ceos.py, build_mediasum.py   corpus builders
  *_manifest.csv, raw/, text/, checks/                                                 corpora and their checks
  leaders_vs_reference.py (loader, word lists, counts), fm_lexicon.py                  shared measures
  format_matched.py -> format_matched_stats.py -> export_explorer.py, export_xlsx.py   analysis and exports
  outputs/format_matched/                                                              result tables + explorer data
results/         TECH_VS_NONTECH.md (report), TECH_VS_NONTECH_data.xlsx, TECH_VS_NONTECH_SCOPING.md (design),
                 coverage.md/.xlsx (roster corpus), checks/ (verbatim and diarization logs)
docs/            GitHub Pages site (built by scripts/build_pages.py; do not edit by hand)
archive/         superseded exploratory work (see archive/README.md)
```

Manifest columns: `doc_id, speaker, stratum (core), genre (podcast|interview), title, venue, date (YYYY-MM-DD), url, retrieved_at, raw_sha256, extraction_method, speaker_turns_only, transcript_quality (published|auto|n/a), ghostwriting_risk, token_count, notes`.

Dates: use the recording or event date when the source states it, otherwise the publication date, and say which in `notes`.

## 3. Decisions log (Lucas)

These decisions govern the data and the final analysis. The full original log is in `archive/CLAUDE_original.md`.

| date | decision |
|---|---|
| 2026-12-09 | Third-party transcripts allowed, flagged `transcript_quality=auto` ("THIRD-PARTY transcript, accuracy unverified"). |
| 2026-12-09 | Interviews only; no self-made transcriptions. |
| 2026-12-09 | Roster corpus closed at 104 documents; per-speaker shortfalls accepted (see `results/coverage.md`). |
| 2026-12-10 | Economic Club of Washington tech vs non-tech CEOs added (one interviewer). |
| 2026-12-11 | Tech vs non-tech leaders compared within one format (show-stratified podcasts; ECW stage as replication). Non-tech = business leaders only; borderline cases count as non-tech. |
| 2026-12-21 | Repo made public. |
| 2026-12-21 | Explorer published on GitHub Pages from `docs/`, with its 12 one-sentence example quotes. |
| 2026-12-21 | Project reduced to the final tech vs non-tech comparison; the earlier matched-pair design and its exploratory work moved to `archive/`; `group` and `pair_id` dropped from the manifest. |
