# Stage 3 agent brief (read fully before starting)

You are one of eight parallel collection agents for a private research corpus. Read `/home/user/CLAUDE.md` first: its §5 decisions log overrides anything earlier in it. **Update 2026-12-09: there are no within-speaker splits (Cook 2014 / Thiel 2007 are dropped); ignore any instruction about before/after counts or outing dates.** Then look at the pilot as a worked example:
- `data/sources/altman.yaml`, `data/sources/amodei.yaml` (source-list format)
- `results/PILOT_REPORT.md` (incl. both addenda)
- `results/checks/diarization_checks.md`

## Scope: what you may write
ONLY these paths for your speaker `<slug>`:
`data/sources/<slug>.yaml`, `data/raw/<slug>/`, `data/turns/<slug>/`, `data/text/<slug>/`, `data/manifest/<slug>.csv`,
`scripts/site_parsers/<slug>.py` (your own parser plugins, optional), `results/stage3/<slug>_report.md`, `results/checks/verbatim_log_<slug>.tsv`, and scratch files under `/tmp/claude-0/s/582637162321/scratchpad/<slug>/`.

Do NOT: run any git command; edit shared scripts (`scripts/common.py, fetch.py, extract.py, diarize.py, verify.py, merge_manifest.py, fetch_sources.py`); write `data/manifest.csv`; touch other speakers' files. If a shared script has a bug that blocks you, work around it in your plugin if you can and describe the bug in your report.

## What to collect: interviews only
- Long-form spoken interviews and podcasts in which your speaker is a main interviewee (on-stage conversations and fireside chats count; multi-guest panels only if turns are labelled per speaker). Roughly ≥ 2,000 of his own tokens per document.
- Excluded: written texts of any kind, scripted speeches/keynotes/commencement addresses, testimony (congressional, UN, court), earnings calls, investor roadshows, corporate PR, tweets.
- Transcript source order: (1) published by the show/event → `transcript_quality: published`; (2) third-party transcript sites with speaker labels (e.g. singjupost.com) → `transcript_quality: auto` (the `singjupost` parser adds the THIRD-PARTY note; for other third-party sites add `notes: 'THIRD-PARTY transcript (<site>), accuracy unverified'`). If the publisher's transcript exists, don't also take a third-party copy of the same conversation. Never include the same conversation twice.
- **Never**: download or transcribe audio/video (no YouTube, no yt-dlp, no Whisper); get around paywalls, logins, CAPTCHAs or 403s; use web.archive.org (it is unreachable from here anyway); use the output of WebFetch or any summarising tool as corpus text. Use WebSearch/WebFetch only to FIND sources. Corpus text must come from raw files fetched with `scripts/fetch_sources.py` and extracted in code.
- Target: 50–100k of the speaker's own tokens. Stop adding at ~110k. Prefer spread across venues/interviewers and across years over many episodes of one show. Record any shortfall; do not pad.
- Dates: use the recording/event date when the source states it, else the publication date; say which in `notes` (the `singjupost`/`labels` parsers do this automatically). A `date:` in the sources file overrides the page; cite the basis in `notes`.

## Workflow
Run everything from `/home/user` with `.venv/bin/python`.
1. Find candidates (WebSearch; check show sites, e.g. lexfridman.com/<name>-transcript, conversationswithtyler.com, dwarkesh.com, hoover.org Uncommon Knowledge, singjupost.com search `https://singjupost.com/?s=First+Last`).
2. Add entries to `data/sources/<slug>.yaml` (same format as the pilot files: doc_id `<slug>_<short_name>`, url, stratum: core, genre: podcast|interview, venue, parser, target: [aliases], transcript_quality, optional start_regex / selector / date / notes).
   - `target` lists every label form the transcript uses for your speaker (e.g. `[Peter Thiel, PETER THIEL, THIEL, Thiel]`). Matching is exact (case/whitespace-insensitive), so check the label counts in the check output.
3. Fetch: `.venv/bin/python scripts/fetch_sources.py <slug>` (polite: robots.txt, per-host delay shared across agents; a robots refusal or 403 means skip the source and note it).
4. Inspect the raw markup in code (raw is gzip at `data/raw/<slug>/<doc_id>.html.gz`) and pick a parser:
   - existing: `lex` (lexfridman.com), `cwt` (conversationswithtyler.com), `substack_transcript` (Substack, e.g. dwarkesh.com), `ted`, `yc`, `vtt` (WebVTT caption files a publisher links; `voice_map` for `<v N>` tags), `singjupost`, and **`labels`** = generic labelled transcript inside a CSS `selector` (labels = bold name or ALL-CAPS name, optional `(hh:mm:ss – hh:mm:ss)`, colon; unlabelled paragraphs continue the turn; `start_regex` drops cold-open turns before the first match).
   - new site: write `scripts/site_parsers/<slug>.py` with `PARSERS = {"<slug>_<site>": fn}` (see `scripts/site_parsers/README.md`; copy the patterns in `scripts/extract.py`).
5. Extract + diarize: `.venv/bin/python scripts/extract.py <slug>` (all) or `... <slug> <doc_id>`.
6. Check: `.venv/bin/python scripts/diarize.py --check <slug>` and READ every document's label counts and first/last 3 kept turns. Look for: cold-open teasers (set `start_regex`), interviewer text leaking into your speaker's turns, your speaker's text under an unmatched label, footers/ads/"related posts" appended to the last turn, timestamps or label debris inside text. Compare page words vs words captured in turns (the pilot found pages where only a fraction was captured because label formats varied).
7. Verify: `.venv/bin/python scripts/verify.py --shard <slug> --verbatim 6` must report 0 errors. A verbatim failure means the extraction changed the text: fix the parser, don't loosen the check.
8. Fix and repeat until clean.

## Report (required): `results/stage3/<slug>_report.md`
- Table: doc_id, date (+ basis), venue/interviewer, transcript_quality, speaker tokens.
- Totals: published vs third-party tokens; earliest and latest dates (needed for era windows).
- Checks: verify result, verbatim count, diarization problems found and how you fixed them.
- New parsers you wrote and why; any shared-script bugs.
- Skipped sources with reasons (paywall, 403, robots, no labels, duplicate, excluded genre).
- Shortfall and anything Lucas must decide (flag clearly).
Your final message to the coordinator: a 10-line summary (totals, shortfall, decisions needed, path to report).
