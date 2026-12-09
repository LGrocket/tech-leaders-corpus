# Tech Leaders Corpus: Project Instructions

You are building and analysing a research corpus for Lucas Gutterman's final paper (MA in Philosophy, The New School for Social Research, psychoanalytic studies). The paper gives a social-psychoanalytic account of how gay male tech leaders speak, in the style of Klaus Theweleit's *Male Fantasies*. This repo is its digital-humanities component: a matched corpus of the speakers' own long-form words, and measurements of the imagery Theweleit studied.

Work in stages. **Stop and report after the pilot (Stage 2) before starting anything else.**

---

## 0. Ground rules (always apply)

1. **This repo is private and must stay private.** The texts are copyrighted and are kept only for non-consumptive text analysis. Never make the repo public, never publish corpus text anywhere, and never paste long passages into issues or PRs.
2. **Corpus text must be verbatim.** Download the original page with `curl`/`requests`, keep the raw HTML, and extract the text in code (trafilatura, BeautifulSoup). Never use the output of a summarising web tool (WebFetch or similar) as corpus text; use those tools only to *find* sources. Every document must trace back to a stored raw file and its sha256.
3. **Only the target speaker's own words.** In interviews and podcasts, keep only the target speaker's turns and drop interviewer and other guests' turns. If a transcript has no speaker labels, flag it `speaker_turns_only=false` and leave it out of the analysis set until it's resolved.
4. **Do not add, remove, or swap speakers.** The roster below is fixed. Every speaker in the gay group is publicly out. Never infer anyone's sexuality.
5. **Excluded genres:** congressional and other legal testimony, tweets and X posts, books (unless Lucas supplies the text himself), and press releases or corporate PR.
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

**Elon Musk** is an optional, separate case study. Collect his long-form interviews and essays only after all five pairs are done, and keep him out of the pairwise analyses.

### Within-speaker contrasts

- **Tim Cook:** before vs. after 30 Oct 2014, the date of his Bloomberg Businessweek coming-out essay.
- **Peter Thiel:** before vs. after Gawker outed him in Dec 2007. Check the exact date and record your source.

Accurate document dates are essential for these two speakers.

### Strata

- **`core`:** long-form spoken interviews and podcasts, keeping only the speaker's own turns. Prefer transcripts published by the show (Lex Fridman, Dwarkesh Patel, Stratechery, Conversations with Tyler, Hoover's Uncommon Knowledge, and so on). Auto-generated YouTube captions are a last resort: flag them `transcript_quality=auto`.
- **`secondary`:** essays, blog posts, authored op-eds, and speeches or commencement addresses the speaker delivered. Mark `ghostwriting_risk` as `high` for corporate letters and as `medium` for speeches.

**Target:** 50–100k tokens per speaker in `core`, and as much `secondary` as exists. Record any shortfall instead of padding with weaker genres.

---

## 2. Repo layout

```
CLAUDE.md
README.md                  # short description + copyright/privacy note
data/
  raw/<speaker_slug>/<doc_id>.html.gz
  text/<speaker_slug>/<doc_id>.txt        # speaker's words only, UTF-8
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

Speaker slugs: `altman, amodei, thiel, andreessen, cook, nadella, rabois, sacks, hughes, moskovitz, musk`.

### Manifest columns

`doc_id, speaker, group (gay|comparison), pair_id, stratum (core|secondary), genre (podcast|interview|essay|blog|oped|speech|letter), title, venue, date (YYYY-MM-DD), url, retrieved_at, raw_sha256, extraction_method, speaker_turns_only (bool), transcript_quality (published|auto|n/a), ghostwriting_risk (low|medium|high), token_count, notes`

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
- **Verbatim check:** for each document, pick 3 random passages from the extracted text, confirm they appear word for word in the raw HTML, and log the results.
- **Diarization check:** for each podcast, print the first and last 3 kept turns, then confirm that no interviewer text leaked in and no speaker text was dropped.
- Write `results/PILOT_REPORT.md` covering:
  - documents and tokens per speaker and stratum
  - verbatim and diarization check results
  - parser problems per site
  - any shortfalls
  - a time and effort estimate for the full roster
  
  Commit, then **stop and wait for Lucas's go-ahead.**

### Stage 3: Fan-out (once Lucas approves)
- Start one background subagent per remaining speaker, all running in parallel. Each agent writes **only** to its own `data/*/<slug>/` folders and `data/manifest/<slug>.csv`, and runs the same verbatim and diarization checks. Repo-wide files are written only by you, the coordinator.
- Starting leads (verify each; do not assume these URLs are right):
  - **Thiel:** speeches and essays (e.g. "The Education of a Libertarian," Cato Unbound, 2009; First Things essays; his 2016 RNC speech); long interviews with published transcripts (e.g. Ross Douthat's NYT podcast, Uncommon Knowledge). Cover both sides of the 2007 split.
  - **Andreessen:** a16z essays ("Why AI Will Save the World," "The Techno-Optimist Manifesto," "It's Time to Build"); pmarchive.com; long podcasts (e.g. Lex Fridman).
  - **Cook:** the 2014 Bloomberg essay; commencement speeches (e.g. MIT 2017, Duke 2018, Stanford 2019, Tulane 2019); long interviews. Cover both sides of the 2014 split.
  - **Nadella:** long interviews (e.g. Dwarkesh Patel); essays and LinkedIn long-form posts he wrote under his own name.
  - **Rabois and Sacks:** long podcasts with labelled transcripts; for Sacks, All-In episodes with diarized transcripts only, plus his essays.
  - **Hughes and Moskovitz:** essays and op-eds (skip any that are paywalled); Moskovitz's Medium and blog posts; long interviews.
- When all agents finish: merge the manifests, run `verify.py`, write a per-speaker coverage table, and commit.

### Stage 4: Analysis
1. **Preprocessing:** use spaCy to tokenize and lemmatize, and keep the stopwords.
2. **Semantic fields:** Draft `analysis/lexicons/semantic_fields_DRAFT.yaml` from the seeds below. Expand each field with nearest neighbours from embeddings (pretrained GloVe/fastText, or gensim trained on the corpus) and list the candidates separately. **Lucas prunes the list. Do not finalise it yourself.**
3. **Measures, once Lucas approves the lexicon:**
   - Field rate per 10k tokens for each speaker and stratum, with 95% confidence intervals from bootstrapping over documents within each speaker.
   - Group contrasts using weighted log-odds with an informative Dirichlet prior (Monroe, Colaresi & Quinn 2008), run on core and secondary separately and never pooled across strata.
   - Pairwise contrasts within each matched pair.
   - Within-speaker contrasts for Cook (2014) and Thiel (2007).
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
