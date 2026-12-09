"""Fetch every source listed in data/sources/<slug>.yaml that has no raw file yet (politely; see fetch.py).
Usage: python scripts/fetch_sources.py SLUG [DOC_ID ...]"""
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fetch import fetch  # noqa: E402

slug, ids = sys.argv[1], set(sys.argv[2:])
for d in yaml.safe_load((Path(__file__).resolve().parent.parent / "data/sources" / f"{slug}.yaml").read_text())["docs"]:
    if ids and d["doc_id"] not in ids:
        continue
    f = {k: d.get(k) for k in ["stratum", "genre", "venue", "transcript_quality", "ghostwriting_risk", "notes"]}
    try:
        fetch(slug, d["doc_id"], d["url"], **f)
        print("ok", d["doc_id"], flush=True)
    except Exception as e:  # report and continue
        print("ERR", d["doc_id"], type(e).__name__, e, flush=True)
