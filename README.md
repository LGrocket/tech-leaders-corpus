# Tech leaders corpus (private)

Digital-humanities component of Lucas Gutterman's MA paper (NSSR, psychoanalytic studies): a matched corpus
of the long-form spoken interviews of five gay and five comparison tech leaders, used to measure the imagery studied in
Klaus Theweleit's *Male Fantasies*. See `CLAUDE.md` for the design.

**Copyright / privacy.** The texts in `data/` are copyrighted and are held only for non-consumptive text
analysis. This repository must stay private. Do not publish corpus text or paste long passages anywhere.

## Pipeline
```
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt && .venv/bin/python -m spacy download en_core_web_sm
python scripts/fetch.py ...            # or: sources listed in data/sources/<slug>.yaml
python scripts/extract.py <slug>       # raw -> turns/text (site-specific parsers)
python scripts/diarize.py <slug>       # keep target speaker turns (called by extract for transcripts)
python scripts/diarize.py --check <slug>
python scripts/merge_manifest.py
python scripts/verify.py --verbatim 6
python scripts/coverage.py             # results/coverage.xlsx + coverage.md (per-speaker and per-source table)
```
- `data/sources/<slug>.yaml`: per-speaker source list (url, metadata, parser, speaker aliases) - the single source of truth for metadata.
- `data/raw/<slug>/<doc_id>.html.gz`: raw response bytes, gzipped (for caption sources this is a WebVTT file).
- `data/turns/<slug>/<doc_id>.json`: all labelled turns of a transcript before diarization (for audit).
- `data/text/<slug>/<doc_id>.txt`: the speaker's words only.
- `token_count` = spaCy English tokenizer tokens, excluding whitespace and punctuation.
