# Tech Leaders Corpus: Project Instructions

You are building and analysing a research corpus for Lucas Gutterman's final paper (MA in Philosophy, The New School for Social Research, psychoanalytic studies). The paper gives a social-psychoanalytic account of how gay male tech leaders speak, in the style of Klaus Theweleit's *Male Fantasies*. This repo is its digital-humanities component: a matched corpus of the speakers' own long-form **spoken interviews**, and measurements of the imagery Theweleit studied.

Work in stages. **Stop and report after the pilot (Stage 2) before starting anything else.**

> **Status (2026-12-09):** Stages 1–2 are done (see `results/PILOT_REPORT.md`). Lucas's decisions after the pilot are recorded in §5 and **override anything earlier in this file that conflicts with them**. Stage 3 starts only on Lucas's explicit go-ahead.

---

## 0. Ground rules (always apply)

1. **This repo was private; Lucas made it public on 2026-12-21 (see §5), overriding this rule. Do not re-privatize it.** The rest of this rule still applies: The texts are copyrighted and are kept only for non-consumptive text analysis. Never make the repo public, never publish corpus text anywhere, and never paste long passages into issues or PRs.
2. **Corpus text must be verbatim.** Download the original page with `curl`/`requests`, keep the raw HTML, and extract the text in code (trafilatura, BeautifulSoup). Never use the output of a summarising web tool (WebFetch or similar) as corpus text; use those tools only to *find* sources. Every document must trace back to a stored raw file and its sha256.
3. **Only the target speaker's own words.** In interviews and podcasts, keep only the target speaker's turns and drop interviewer and other guests' turns. If a transcript has no speaker labels, flag it `speaker_turns_only=false` and leave it out of the analysis set until it's resolved.
4. **Do not add, remove, or swap speakers.** The roster below is fixed. Every speaker in the gay group is publicly out. Never infer anyone's sexuality.
5. **Interviews only.** The corpus holds only long-form spoken interviews and podcasts (including on-stage interviews and fireside chats). **Excluded:** all written texts (essays, blog posts, op-eds, letters, books), scripted speeches and keynotes (including commencement addresses), congressional, UN and other testimony, tweets and X posts, earnings calls, investor roadshows, and press releases or corporate PR.
6. **Be a polite scraper.** Respect robots.txt, wait at least 2 seconds between requests to the same host, and send a descriptive User-Agent. Skip paywalled content and do not try to get around a paywall.
7. **Commit often.** Commit after each source batch and each speaker, with clear messages. Gzip raw HTML (`.html.gz`).
8. **The human makes the interpretive calls.** You draft lexicons, codebooks and annotation samples; Lucas approves them. Mark drafts clearly as `DRAFT`.

---

## 1. Design

### Matched pairs

| pair_id | Gay | Comparison | Matched on |
|---|---|---|---|
| P1 | Sam Altman | Dario Amodei | Frontier-AI lab CEO, same cohort |
| P2 | Peter Thiel | Marc Andreessen | VC and public ideologue, essayist |
| P3 | Tim Cook | Satya Nadella | Big-tech operator CEO who succeeded a founder |
| P4 | Keith Rabois | David Sacks | PayPal-mafia VC, heavy podcast presence |
| P5 | Chris Hughes | Dustin Moskovitz | Facebook cofounders who moved into politics/philanthropy |

Use the label `comparison` for the second group, never `control`.

~~**Elon Musk** as an optional case study~~: not part of the study unless Lucas adds him later (see §5).

### Dates

No within-speaker contrasts: Lucas reads homosexuality as a lifelong sexual orientation, not a public social state, so coming-out/outing dates play no role in the design (§5).

Accurate document dates still matter for era matching. Use the **recording/event date** when the source states it, otherwise the publication date, and say which in `notes`.

### Era matching

Between-speaker contrasts compare material from the same era. Each pair gets a window (from the later of the two speakers' first substantial interview material to the present), drafted in `analysis/era_windows.yaml` for Lucas to approve. Primary contrasts use only in-window documents; the full date range is a robustness check.

### Corpus: interviews only

One stratum, `core`: long-form spoken interviews and podcasts, keeping only the speaker's own turns. (The `stratum` column stays in the manifest and is always `core`; `secondary` is no longer collected. The pilot's written texts were removed and are listed under `dropped:` in the sources files.)

Transcript sources, in order of preference:
1. **Published by the show or event** (Lex Fridman, Dwarkesh Patel, Conversations with Tyler, Hoover's Uncommon Knowledge, a publisher's caption file, and so on): `transcript_quality=published`.
2. **Third-party transcript sites** (e.g. singjupost.com) with speaker labels: allowed, flagged `transcript_quality=auto`, with a note "THIRD-PARTY transcript, accuracy unverified". Skip a third-party copy when the publisher's own transcript exists.
3. **Auto-generated YouTube captions:** last resort, `transcript_quality=auto`, and only if speaker turns can be recovered.

**Target:** 50–100k tokens per speaker. Record any shortfall instead of padding with excluded genres.

---

## 2. Repo layout

```
CLAUDE.md
README.md                  # short description + copyright/privacy note
data/
  raw/<speaker_slug>/<doc_id>.html.gz
  text/<speaker_slug>/<doc_id>.txt        # speaker's words only, UTF-8
  sources/<speaker_slug>.yaml              # per-speaker source list: url, metadata, parser, speaker aliases (single source of truth)
  turns/<speaker_slug>/<doc_id>.json      # all labelled turns before diarization (audit)
  manifest/<speaker_slug>.csv             # one shard per speaker (parallel-safe)
  manifest.csv                            # merged, built by scripts/merge_manifest.py
scripts/
  fetch.py  extract.py  diarize.py  merge_manifest.py  verify.py
analysis/
  lexicons/semantic_fields_DRAFT.yaml
  notebooks/
  outputs/            # tables, figures, KWIC exports
  annotation/         # samples for Lucas to hand-code
results/
  PILOT_REPORT.md
  REPORT.md
```

Speaker slugs: `altman, amodei, thiel, andreessen, cook, nadella, rabois, sacks, hughes, moskovitz`.

### Manifest columns

`doc_id, speaker, group (gay|comparison), pair_id, stratum (core), genre (podcast|interview), title, venue, date (YYYY-MM-DD), url, retrieved_at, raw_sha256, extraction_method, speaker_turns_only (bool), transcript_quality (published|auto|n/a), ghostwriting_risk (low|medium|high), token_count, notes`

---

## 3. Stages

### Stage 1: Setup
- Create a Python environment and `requirements.txt` with requests, trafilatura, beautifulsoup4, pandas, spacy (`en_core_web_sm`), scikit-learn, gensim, matplotlib, and pyyaml.
- Write `scripts/fetch.py`, which handles politeness, raw storage, the hash, and adding a manifest row.
- Write `scripts/extract.py`, which turns HTML into text using a site-specific parser where needed.
- Write `scripts/diarize.py`, which keeps the target speaker's turns based on the transcript's speaker labels.
- Write `scripts/verify.py`, which checks that every row in `manifest.csv` has its raw and text files, that the hash matches, that `token_count` is correct, and that no text file is empty.
- Check that outside sites are reachable, for example `curl -sI https://blog.samaltman.com`. If network access is blocked, stop and tell Lucas to set the environment's network access to Full, or to allowlist the source domains.

### Stage 2: Pilot (P1: Altman and Amodei) → STOP AND REPORT
- Collect both strata for Altman and Amodei. Starting leads, to be verified:
  - Altman: blog.samaltman.com (all posts); Lex Fridman transcripts (e.g. lexfridman.com/sam-altman-2-transcript/); other long podcasts with published transcripts.
  - Amodei: essays on darioamodei.com ("Machines of Loving Grace" and others); Dwarkesh Patel's interview (dwarkesh.com/p/dario-amodei); his Lex Fridman transcript.
- **Verbatim check:** for each document, pick 6 random passages from the extracted text (`verify.py --verbatim 6`), confirm they appear word for word in the raw file, and log the results. (3 per document missed a defect in the pilot.)
- **Diarization check:** for each podcast, print the first and last 3 kept turns, then confirm that no interviewer text leaked in and no speaker text was dropped.
- Write `results/PILOT_REPORT.md` covering:
  - documents and tokens per speaker and stratum
  - verbatim and diarization check results
  - parser problems per site
  - any shortfalls
  - a time and effort estimate for the full roster
  
  Commit, then **stop and wait for Lucas's go-ahead.**

### Stage 3: Fan-out (once Lucas approves)
- Start one background subagent per remaining speaker, all running in parallel. Each agent writes **only** to its own `data/*/<slug>/` folders, `data/sources/<slug>.yaml` and `data/manifest/<slug>.csv`, and runs the same verbatim (6 per document) and diarization checks, reading every first/last-turn boundary. An agent that needs a new site parser reports it to the coordinator rather than editing shared scripts. Repo-wide files are written only by you, the coordinator.
- Starting leads, interviews only (verify each; do not assume these URLs are right):
  - **Thiel:** long interviews with transcripts (e.g. Hoover's Uncommon Knowledge, Conversations with Tyler; Ross Douthat's NYT podcast is paywalled, so look for other copies). Spread across years.
  - **Andreessen:** long podcasts (e.g. Lex Fridman, Conversations with Tyler, a16z podcast transcripts).
  - **Cook:** long interviews and on-stage conversations, spread across years (e.g. AllThingsD/D conference transcripts).
  - **Nadella:** long interviews (e.g. Dwarkesh Patel, Conversations with Tyler).
  - **Rabois and Sacks:** long podcasts with labelled transcripts; for Sacks, All-In episodes with diarized transcripts only.
  - **Hughes and Moskovitz:** long interviews and podcasts.
- When all agents finish: merge the manifests, run `verify.py`, write a per-speaker coverage table, and commit.

### Stage 4: Analysis
1. **Preprocessing:** use spaCy to tokenize and lemmatize, and keep the stopwords.
2. **Semantic fields:** Draft `analysis/lexicons/semantic_fields_DRAFT.yaml` from the seeds below. Expand each field with nearest neighbours from embeddings (pretrained GloVe/fastText, or gensim trained on the corpus) and list the candidates separately. **Lucas prunes the list. Do not finalise it yourself.**
3. **Measures, once Lucas approves the lexicon:**
   - Field rate per 10k tokens for each speaker, with 95% confidence intervals from a block bootstrap over ~1,000-token chunks within each speaker (keeping documents as clusters where a speaker has ≥ 8 documents). Also report rates by venue/interviewer, since interviewers steer topics.
   - Group contrasts using weighted log-odds with an informative Dirichlet prior (Monroe, Colaresi & Quinn 2008), on in-window documents (see Era matching), with the full date range as a robustness check.
   - Pairwise contrasts within each matched pair.
   - Collocates (PMI, window ±5) and nearest-neighbour words for: women, woman, mother, wife, girl, body, blood, death, child/children, kids, future, birth, god, mass/masses, crowd.
   - KWIC concordances (±40 words) for the top hits in each field and speaker, exported to `analysis/outputs/kwic/` for close reading.
4. **Annotation sample:** export 200 stratified passages to `analysis/annotation/sample_for_lucas.csv` for hand-coding of metaphor and field. LLM pre-annotation goes in a separate column that is hidden by default. Report Cohen's kappa only after Lucas has coded the sample.
5. **Statistical framing:** the unit of analysis is the speaker, with only 5 vs. 5. Report effect sizes and intervals, and treat results as descriptive and exploratory. Never write a claim about gay men in general. The quantitative results exist to direct the close reading.
6. Write `results/REPORT.md` with a methods section Lucas can adapt (sources, sizes, procedures, limitations), the main tables and figures, and the strongest KWIC excerpts for each field. Keep quotes short.

### Seed lexicons (DRAFT, for expansion and pruning)

```yaml
flood_dissolution: [flood, wave, tide, tsunami, deluge, flow, stream, torrent, liquid, melt, dissolve, drown, swamp, overwhelm, explosion, explode, chaos, collapse]
armor_containment: [hard, harden, steel, iron, armor, shield, wall, fortress, discipline, control, contain, containment, guardrail, alignment, boundary, defend, defense, secure, build, builder]
mass_crowd: [mass, masses, mob, crowd, herd, normie, populist, public, rabble, horde, swarm]
body_mortality: [body, flesh, blood, biology, death, die, dying, mortal, immortality, aging, disease, cure, longevity]
reproductive_futurism: [child, children, kid, kids, baby, future, generation, generations, legacy, descendant, birth, born, create, creation, raise, parent, father, mother]
women_figured: [woman, women, wife, mother, sister, girl, girlfriend, daughter, female, feminine]
sacred_apocalyptic: [god, gods, divine, salvation, apocalypse, antichrist, armageddon, heaven, utopia, abundance, transcend, eschatology]
```

---

## 4. Reporting style
- Keep progress notes in commit messages and the `results/*.md` files.
- Raise blockers (network, paywalls, missing diarization, thin coverage) as soon as you hit them instead of working around them silently.
- Lucas wants direct, peer-level pushback. If a design choice above looks wrong once you see the data, say so in the report.

---

## 5. Decisions log (Lucas)

| date | decision |
|---|---|
| 2026-12-09 | Third-party transcripts allowed, flagged `transcript_quality=auto`. |
| 2026-12-09 | Altman blog posts that were product/company/recruiting announcements dropped (moot after "interviews only"). |
| 2026-12-09 | Stripe Sessions 2026 voice map (voice 1 = Altman) confirmed. |
| 2026-12-09 | Musk is not part of the study unless Lucas adds him later. |
| 2026-12-09 | Between-speaker contrasts compare material from the same era (era window per pair). |
| 2026-12-09 | **Interviews only.** No written texts or speeches are collected or analysed. |
| 2026-12-09 | Storage: private repo github.com/LGrocket/tech-leaders-corpus. Push after every commit; never make it public. |
| 2026-12-09 | No self-made transcriptions: do not download or transcribe YouTube/podcast audio. Use only existing text transcripts (publisher or third-party). |
| 2026-12-09 | **No within-speaker splits** (Cook 2014, Thiel 2007 dropped): homosexuality is read as a lifelong sexual orientation rather than a public social state. |
| 2026-12-09 | Moskovitz: Lacy interview dated 2012-05-01 (placeholder, pre-IPO May 2012) accepted; SaaStr 2017 dated to first conference day accepted; 37.6k-token shortfall accepted (Colossus transcript is login-gated, not pursued). |
| 2026-12-09 | P4 era window starts 2017-01-01 (Rabois has little transcribed material after 2023). |
| 2026-12-09 | Andreessen: Lex #458 kept out (reserve, venue comparison only); Charlie Rose caption transcripts kept; Uncommon Knowledge dated 2025-01-09; read-aloud Techno-Optimist Manifesto passage removed. |
| 2026-12-09 | Cook: Charlie Rose composite page split kept (2015 attribution inferred); Goldman Sachs 2012 Q&A dropped (investor genre); shortfall accepted. Hughes: short CNN doc kept; shortfall accepted (Columbia oral history 403, not worked around). Thiel: Stanford Lawyer 2011 dropped (edited print Q&A). Nadella: Tools and Weapons and Latent Space/No Priors skipped. TIME 2016 (Cook) not fetched (crawler refused). |
| 2026-12-09 | Sacks: shortfall accepted; allintranscripts (AWS Transcribe + GPT) All-In docs kept as `auto`, with a robustness rerun excluding them; Torenberg 2024 dropped (host-edited); P4 rates reported by venue and role (co-host vs interviewee). |
| 2026-12-09 | Era windows approved: P1 2023, P2 2014, P3 2014, P4 2017, P5 2018 (all open-ended); see `analysis/era_windows.yaml`. Stage 3 collection closed (104 docs). |
| 2026-12-09 | Reference corpora (not part of the roster; for comparison only) built in `reference/`: same-show guests (Lex, CWT, Dwarkesh; 63 episodes) and MediaSum NPR/CNN interviewee turns 2014–2020. |
| 2026-12-10 | Investor reference corpus (10 same-show investors) and ECW era check added. |
| 2026-12-10 | CEO reference corpora added in `reference/` (comparison only): Economic Club of Washington tech vs non-tech CEOs (one interviewer) and tech/AI-CEO episodes from Lex/CWT/Dwarkesh. |
| 2026-12-11 | Tech vs non-tech leaders compared within one format (show-stratified podcasts; ECW stage as replication). Non-tech = business leaders only; borderline cases (Cuban, Ivanka Trump, Kirtley, Scholl, Kimbal Musk, Dworman) count as non-tech. Reference corpora only; the roster is unchanged. |
| 2026-12-21 | Repo made public by Lucas (overrides ground rule 0.1). |
| 2026-12-21 | Tech vs non-tech explorer published on GitHub Pages from `docs/` (built by `scripts/build_pages.py`), including its 12 one-sentence example quotes. |
