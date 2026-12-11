"""REFERENCE corpus: tech vs non-tech business leaders on the same long-form shows (not part of the roster).

Design (results/TECH_VS_NONTECH_SCOPING.md; decisions log 2026-12-11): within-show comparison of tech leaders
(founder/CEO/exec/investor in software, internet, computing, semis, AI, crypto, fintech) vs non-tech business
leaders, on Ferriss, Decoder, Conversations with Tyler and Lex Fridman.

    python reference/build_leaders.py pool            # write candidate table with the seeded tech sample
    python reference/build_leaders.py build SHOW      # fetch + parse + verify one show (Ferriss|Decoder|CWT|Lex)

Same pipeline as build_guests.py: polite fetch (scripts/fetch.get: robots, >=2 s per host), gzipped raw + sha256,
existing site parsers, guest turns only, cold-open teaser filter, 6-passage verbatim check per document.
Outputs: reference/raw/leaders/*.html.gz, reference/text/leaders/*.txt, reference/leaders_manifest.csv,
         reference/checks/verbatim_leaders.tsv, reference/checks/boundaries_leaders.txt
"""
import csv
import datetime as dt
import gzip
import hashlib
import json
import random
import re
import sys
import unicodedata
from pathlib import Path

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import extract  # noqa: E402
from diarize import drop_teasers  # noqa: E402
from fetch import get  # noqa: E402
from verify import verbatim_check  # noqa: E402

RAW = ROOT / "reference" / "raw" / "leaders"
TXT = ROOT / "reference" / "text" / "leaders"
CAND = ROOT / "analysis" / "annotation" / "tech_vs_nontech_candidates_DRAFT.csv"
POOL_RAW = ROOT / "reference" / "tech_pool_raw.json"
MANIFEST = ROOT / "reference" / "leaders_manifest.csv"
VLOG = ROOT / "reference" / "checks" / "verbatim_leaders.tsv"
BOUND = ROOT / "reference" / "checks" / "boundaries_leaders.txt"

# tech pool entries removed by hand: compilations / multi-guest episodes
POOL_DROP = ("investing-wisdom-from", "random-show-threesome")
# excluded after reading the page: two guests whose answers cannot be separated (bold = host only)
EXCLUDE = {"lead_decoder_gm-ceo-mary-barra-sterling-anderson-cadillac-iq-ev-autonomy-interview":
           "two guests (Barra + Sterling Anderson); turns not separable",
           "lead_decoder_meta-ceo-mark-zuckerberg-ar-glasses-orion-ray-bans-ai-decoder-interview":
           "guest-hosted recap: Alex Heath narration mixed into plain paragraphs"}
# already collected in reference/guests (reused, not refetched); show -> speakers
EXISTING = {
    "CWT": {"nontech": ["Ray Dalio", "David Rubenstein", "Cliff Asness"],
            "tech": ["Patrick Collison", "Brian Armstrong", "Tobi Lütke", "Reid Hoffman", "Balaji Srinivasan",
                     "Paul Graham", "Michael Moritz", "Daniel Gross"]},
    "Lex": {"nontech": ["Bill Ackman"],
            "tech": ["Mark Zuckerberg", "Jeff Bezos", "Sundar Pichai", "Demis Hassabis", "Aravind Srinivas",
                     "Jensen Huang"]},
}
PARSER = {
    "CWT": {"parser": "cwt"},
    "Lex": {"parser": "lex"},
    "Ferriss": {"parser": "labels", "selector": "div.entry-content"},
    "Decoder": {"parser": "nadella_boldqa", "para_selector": "p.duet--article--standard-paragraph",
                "stop_regex": r"^Questions or comments", "skip_regex": r"^Listen to Decoder",
                "host": "Nilay Patel", "guest": "Guest"},
}
FIELDS = ["doc_id", "show", "speaker", "cls", "role", "flag", "sampled", "url"]
MFIELDS = ["doc_id", "show", "speaker", "cls", "role", "sampled", "status", "title", "date", "guest_labels", "words",
           "teaser_paras_dropped", "verbatim_ok", "url", "raw_sha256", "retrieved_at"]


def fold(s: str) -> str:
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()


def doc_id_for(show: str, url: str) -> str:
    tail = [p for p in url.rstrip("/").split("/") if p][-1]
    tail = re.sub(r"[^a-z0-9-]", "", tail.lower())[:80]
    return f"lead_{show.lower()}_{tail}"


def pool():
    rows = [r for r in csv.DictReader(open(CAND, encoding="utf-8")) if r["cls"] == "nontech"]
    for r in rows:
        r["doc_id"] = doc_id_for(r["show"], r["url"])
        r["sampled"] = "existing" if r["flag"] == "already collected" else "all"
    tech = [dict(show=s, speaker=n, url=u, cls="tech", role="", flag="") for s, n, u in json.load(open(POOL_RAW))
            if not any(d in u for d in POOL_DROP)]
    rng = random.Random(42)
    for show in ("Ferriss", "Decoder", "CWT", "Lex"):
        n_non = len({r["speaker"] for r in rows if r["show"] == show})
        have = len(EXISTING.get(show, {}).get("tech", []))
        cap = max(0, int(1.5 * n_non) - have)
        spk = sorted({t["speaker"] for t in tech if t["show"] == show})
        pick = set(spk) if len(spk) <= cap else set(rng.sample(spk, cap))
        for t in tech:
            if t["show"] == show:
                t["doc_id"] = doc_id_for(show, t["url"])
                t["sampled"] = "yes" if t["speaker"] in pick else "no"
        print(f"{show}: non-tech speakers {n_non}, existing tech {have}, cap {cap}, pool {len(spk)}, sampled {len(pick)}")
    with open(CAND, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows + tech)


def load_manifest():
    if not MANIFEST.exists():
        return {}
    return {r["doc_id"]: r for r in csv.DictReader(open(MANIFEST, encoding="utf-8"))}


ALIASES = {"David Heinemeier Hansson": ["dhh"]}
# The shared label parser (extract.LABEL_SJ2) only accepts ASCII letters, so accented labels ("Guy Laliberté:")
# are missed. For this reference build only, use the same pattern with Unicode letters (roster untouched).
LABEL_UNI = re.compile(r"^([A-Z][^\W\d_]*(?:[ .\-’']+[^\W\d_]+){0,5}\.?)\s*(?:\([\d:.\s–\-]+\))?\s*:\s*")


def guest_turns_of(show, res, speaker):
    turns = res["turns"]
    if show == "Decoder":
        return [t for t in turns if t["speaker"] == "Guest"]
    keys = {fold(x) for x in speaker.replace("-", " ").split() if len(x) > 2} | set(ALIASES.get(speaker, []))
    sur = fold(speaker.split()[-1])
    out = [t for t in turns if sur in fold(t["speaker"]) or any(a == fold(t["speaker"]) for a in ALIASES.get(speaker, []))]
    if not out:  # e.g. label is first name only
        out = [t for t in turns if any(k in fold(t["speaker"]) for k in keys)]
    return out


def build(show):
    RAW.mkdir(parents=True, exist_ok=True)
    TXT.mkdir(parents=True, exist_ok=True)
    cands = [r for r in csv.DictReader(open(CAND, encoding="utf-8"))
             if r["show"] == show and r["sampled"] in ("all", "yes")]
    if show == "Ferriss":
        extract.LABEL_SJ2 = LABEL_UNI
    man = load_manifest()
    rng = random.Random(42)
    vlog, bounds = [], []
    for c in cands:
        did, url = c["doc_id"], c["url"]
        row = {k: c.get(k, "") for k in ("doc_id", "show", "speaker", "cls", "role", "sampled", "url")}
        rp = RAW / f"{did}.html.gz"
        try:
            if rp.exists():
                raw, retrieved = gzip.decompress(rp.read_bytes()), man.get(did, {}).get("retrieved_at", "cached")
            else:
                raw = get(url).content
                rp.write_bytes(gzip.compress(raw))
                retrieved = dt.datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ")
            soup = BeautifulSoup(raw, "lxml")
            src = dict(PARSER[show])
            if show == "Decoder":
                src["guest"] = "Guest"
            res = extract.PARSERS[src["parser"]](soup, src)
        except Exception as e:  # noqa: BLE001
            msg = f"{type(e).__name__} {e}"
            print(f"SKIP {did}: {msg}")
            man[did] = row | {"status": f"skip: {msg}"[:160]}
            if re.search(r"\b(429|403)\b", msg):
                print(f"BLOCKER: {show} returned {msg[:60]}; stopping this show's batch")
                break
            continue
        if did in EXCLUDE:
            print(f"SKIP {did}: {EXCLUDE[did]}")
            (TXT / f"{did}.txt").unlink(missing_ok=True)
            man[did] = row | {"status": f"skip: {EXCLUDE[did]}", "raw_sha256": hashlib.sha256(raw).hexdigest(),
                              "retrieved_at": retrieved}
            continue
        gt = guest_turns_of(show, res, c["speaker"])
        gt, n_teaser = drop_teasers(gt)
        text = "\n\n".join("\n".join(t["paras"]) for t in gt)
        ntok = len(text.split())
        labels = {t["speaker"] for t in res["turns"]}
        if len(labels) < 2 or ntok < 1500:
            print(f"SKIP {did}: labels={sorted(labels)[:6]} tokens={ntok}")
            man[did] = row | {"status": f"skip: no diarization or too short ({ntok} words)", "raw_sha256":
                              hashlib.sha256(raw).hexdigest(), "retrieved_at": retrieved}
            continue
        (TXT / f"{did}.txt").write_text(text, encoding="utf-8")
        v = verbatim_check({"doc_id": did}, raw, text, 6, rng)
        vlog += v
        ok = sum(x[2] for x in v)
        flat = [(t["speaker"], p) for t in gt for p in t["paras"]]
        bounds.append(f"=== {did} ({c['speaker']}, {ntok} words, labels {sorted(labels)[:8]})\n"
                      + "\n".join(f"  FIRST [{s}] {p[:220]}" for s, p in flat[:3]) + "\n"
                      + "\n".join(f"  LAST  [{s}] {p[:220]}" for s, p in flat[-3:]))
        man[did] = row | dict(status="ok" if ok == 6 else f"verbatim {ok}/6", title=res.get("title", ""),
                              date=res.get("date", ""), guest_labels="; ".join(sorted({t["speaker"] for t in gt})),
                              words=ntok, teaser_paras_dropped=n_teaser, verbatim_ok=f"{ok}/6",
                              raw_sha256=hashlib.sha256(raw).hexdigest(), retrieved_at=retrieved)
        print(f"ok {did} {ntok}w verbatim {ok}/6 guest={man[did]['guest_labels'][:50]}")
    with open(MANIFEST, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=MFIELDS, extrasaction="ignore")
        w.writeheader()
        w.writerows(sorted(man.values(), key=lambda r: r["doc_id"]))
    old_v = [l for l in open(VLOG, encoding="utf-8")][1:] if VLOG.exists() else []
    done = {d for d, _, _ in vlog}
    with open(VLOG, "w", encoding="utf-8") as f:
        f.write("doc_id\tpassage\tfound\n")
        f.writelines(l for l in old_v if l.split("\t")[0] not in done)
        f.writelines(f"{d}\t{p}\t{ok}\n" for d, p, ok in vlog)
    old_b = re.split(r"\n\n(?==== )", BOUND.read_text(encoding="utf-8")) if BOUND.exists() else []
    keep = [b for b in old_b if b.startswith("=== ") and b[4:].split(" ")[0] not in done]
    BOUND.write_text("\n\n".join(keep + bounds), encoding="utf-8")
    print("verbatim", sum(x[2] for x in vlog), "/", len(vlog))


if __name__ == "__main__":
    if sys.argv[1] == "pool":
        pool()
    else:
        build(sys.argv[2])
