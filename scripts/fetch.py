"""Polite fetcher: robots.txt, >=2 s per-host delay, descriptive UA, raw storage + sha256.

Usage (CLI):
    python scripts/fetch.py SLUG DOC_ID URL [--stratum core --genre podcast --title ... --venue ... --date YYYY-MM-DD]

As a library: fetch(slug, doc_id, url, **manifest_fields) -> bytes
The raw response body is stored verbatim (gzip) at data/raw/<slug>/<doc_id>.html.gz and a manifest row
is upserted with url, retrieved_at and raw_sha256 (sha256 of the *uncompressed* bytes).
"""
from __future__ import annotations

import argparse
import fcntl
import gzip
import json
import sys
import time
import urllib.robotparser
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse

import requests

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, SPEAKERS, raw_path, sha256, upsert_row  # noqa: E402

USER_AGENT = (
    "NSSR-TextCorpusResearch/0.1 (academic non-consumptive text analysis; "
    "polite crawler, 1 request / >=2 s per host)"
)
MIN_DELAY = 2.5  # seconds between requests to the same host (rule: >= 2 s)
STATE = ROOT / ".fetch_state.json"  # last-request time per host, shared across processes
LOCK = ROOT / ".fetch_state.lock"

_session = requests.Session()
_session.headers.update({"User-Agent": USER_AGENT, "Accept-Language": "en"})
_robots: dict[str, urllib.robotparser.RobotFileParser | None] = {}


class RobotsDisallowed(Exception):
    pass


def _wait_for_host(host: str) -> None:
    """Block until MIN_DELAY has elapsed since the last request to host (cross-process safe)."""
    LOCK.touch(exist_ok=True)
    with LOCK.open("r+") as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)
        try:
            state = json.loads(STATE.read_text()) if STATE.exists() else {}
        except json.JSONDecodeError:
            state = {}
        wait = state.get(host, 0) + MIN_DELAY - time.time()
        if wait > 0:
            time.sleep(wait)
        state[host] = time.time()
        STATE.write_text(json.dumps(state))
        fcntl.flock(lk, fcntl.LOCK_UN)


def _robots_ok(url: str) -> bool:
    p = urlparse(url)
    base = f"{p.scheme}://{p.netloc}"
    if base not in _robots:
        rp = urllib.robotparser.RobotFileParser()
        try:
            _wait_for_host(p.netloc)
            r = _session.get(base + "/robots.txt", timeout=30)
            if r.status_code >= 400:
                rp = None  # no robots.txt => allowed
            else:
                rp.parse(r.text.splitlines())
        except requests.RequestException:
            rp = None
        _robots[base] = rp
    rp = _robots[base]
    return True if rp is None else rp.can_fetch(USER_AGENT, url)


def get(url: str, check_robots: bool = True, **kw) -> requests.Response:
    """Polite GET without storing anything (used for discovery: index pages, sitemaps, feeds)."""
    if check_robots and not _robots_ok(url):
        raise RobotsDisallowed(url)
    for attempt in range(4):  # retry transient connection failures only (not HTTP errors)
        _wait_for_host(urlparse(url).netloc)
        try:
            r = _session.get(url, timeout=60, **kw)
            break
        except (requests.ConnectionError, requests.Timeout):
            if attempt == 3:
                raise
            time.sleep(5 * 2 ** attempt)
    r.raise_for_status()
    return r


def fetch(slug: str, doc_id: str, url: str, refetch: bool = False, **fields) -> bytes:
    """Download url, store raw gzip, upsert manifest row. Returns raw bytes."""
    assert slug in SPEAKERS, slug
    out = raw_path(slug, doc_id)
    if out.exists() and not refetch:
        return gzip.decompress(out.read_bytes())
    r = get(url)
    body = r.content
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(gzip.compress(body, mtime=0))
    name, group, pair = SPEAKERS[slug]
    row = {
        "doc_id": doc_id, "speaker": slug, "group": group, "pair_id": pair, "url": url,
        "retrieved_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "raw_sha256": sha256(body),
    }
    row.update({k: v for k, v in fields.items() if v is not None})
    upsert_row(slug, row)
    return body


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("slug"); ap.add_argument("doc_id"); ap.add_argument("url")
    for f in ["stratum", "genre", "title", "venue", "date", "transcript_quality",
              "ghostwriting_risk", "notes"]:
        ap.add_argument(f"--{f}")
    ap.add_argument("--refetch", action="store_true")
    a = vars(ap.parse_args())
    body = fetch(a.pop("slug"), a.pop("doc_id"), a.pop("url"), refetch=a.pop("refetch"), **a)
    print(f"{len(body)} bytes, sha256 {sha256(body)}")


if __name__ == "__main__":
    main()
