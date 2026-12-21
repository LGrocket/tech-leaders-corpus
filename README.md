## Pipeline

### Setup
```
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt && .venv/bin/python -m spacy download en_core_web_sm
```
You also need `pdftotext` (poppler-utils) for the ECW transcripts. `reference/leaders_vs_reference.py` also loads a MediaSum file, `reference/cache/mediasum_guests.jsonl`. Build it with `reference/build_mediasum.py` after downloading the Hugging Face dataset `ccdv/mediasum` into `reference/cache/mediasum/`.

### Collection: roster corpus (`data/`)
```
python scripts/fetch_sources.py <slug>   # fetch every source in data/sources/<slug>.yaml (robots.txt, >=2 s per host)
python scripts/extract.py <slug>         # raw -> turns/text (site-specific parsers in scripts/site_parsers/)
python scripts/diarize.py --check <slug> # print first/last kept turns for a boundary check
python scripts/merge_manifest.py         # data/manifest/<slug>.csv -> data/manifest.csv
python scripts/verify.py --verbatim 6    # files, hashes, token counts; 6 random passages per doc checked against raw
python scripts/coverage.py               # results/coverage.md + coverage.xlsx
```
- `data/sources/<slug>.yaml`: per-speaker source list (url, metadata, parser, speaker aliases). This is the single source of truth for metadata.
- `data/raw/<slug>/<doc_id>.html.gz`: raw response bytes, gzipped (for caption sources this is a WebVTT file).
- `data/turns/<slug>/<doc_id>.json`: all labelled turns before diarization (for audit).
- `data/text/<slug>/<doc_id>.txt`: the speaker's words only.
- `token_count` = spaCy English tokens, excluding whitespace and punctuation.

### Collection: comparison corpora (`reference/`)
```
python reference/build_leaders.py pool           # candidate tech / non-tech leaders per show
python reference/build_leaders.py build <SHOW>   # Ferriss | Decoder | CWT | Lex: fetch, parse, verify
python reference/build_guests.py                 # other same-show guests
python reference/fetch_ecw.py && python reference/build_ceos.py   # Economic Club of Washington CEOs
```
Verbatim and boundary checks are written to `reference/checks/`.

### Analysis and outputs
```
python reference/format_matched.py        # show-stratified tech vs non-tech rates -> reference/outputs/format_matched/
python reference/format_matched_stats.py  # permutation tests, Holm / BH, speaker list
python reference/export_explorer.py       # explorer data (aggregates only)
python reference/export_xlsx.py           # results/TECH_VS_NONTECH_data.xlsx
python scripts/build_pages.py             # docs/ (the public explorer)
```

`archive/` holds earlier exploratory work that the final comparison superseded; see `archive/README.md`.
