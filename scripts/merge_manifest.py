"""Merge data/manifest/<slug>.csv shards into data/manifest.csv (coordinator only)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import MANIFEST, MANIFEST_DIR, read_rows, write_rows  # noqa: E402


def main():
    # --only a,b,c merges just the listed (coordinator-reviewed) shards.
    only = None
    if "--only" in sys.argv:
        only = set(sys.argv[sys.argv.index("--only") + 1].split(","))
    rows, seen = [], set()
    for shard in sorted(MANIFEST_DIR.glob("*.csv")):
        if only is not None and shard.stem not in only:
            continue
        for r in read_rows(shard):
            if r["doc_id"] in seen:
                sys.exit(f"duplicate doc_id {r['doc_id']} in {shard}")
            seen.add(r["doc_id"])
            rows.append(r)
    write_rows(MANIFEST, rows)
    print(f"{len(rows)} rows -> {MANIFEST}")


if __name__ == "__main__":
    main()
