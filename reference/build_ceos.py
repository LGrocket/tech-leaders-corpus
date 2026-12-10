"""CEO reference corpus from Economic Club of Washington transcripts (host David M. Rubenstein). EXPLORATORY, reference only.
Same interviewer for tech and non-tech CEOs (classification by hand in ceo_classes.py). Raw PDFs: reference/raw/ecw/*.pdf.gz;
text via pdftotext. Keeps only turns whose speaker label contains the guest's surname (drops Rubenstein, audience,
other speakers, and bracketed stage directions like [Laughter.]). Date = event date printed in the transcript header.
Verbatim check: 6 random 12-word windows per doc, searched in the whitespace-normalised pdftotext output
(with page-number lines and bracketed stage directions removed, the only edits the extraction makes).
Guest turns > 1200 words are prepared remarks and are dropped (corpus rule: no speeches); the Q&A is kept.
Outputs: reference/text/ceos/<slug>.txt, reference/ceos_manifest.csv, reference/checks/verbatim_ceos.tsv."""
import csv, datetime as dt, gzip, random, re, subprocess, sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from ceo_classes import ECW
ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "reference" / "raw" / "ecw"
TXT = ROOT / "reference" / "text" / "ceos"; TXT.mkdir(parents=True, exist_ok=True)
LABEL = re.compile(r"^((?:MR|MS|MRS|DR)\.\s+[A-Z][A-Z' .\-]+|[A-Z][A-Z'.\-]+(?:\s+[A-Z][A-Z'.\-]+){1,3}):\s*")
DATE = re.compile(r"(January|February|March|April|May|June|July|August|September|October|November|December)\s+(\d{1,2}),\s+(\d{4})")
norm = lambda s: re.sub(r"\s+", " ", s).strip()
index = {l.split("\t")[0]: l.rstrip("\n").split("\t") for l in open(RAW / "index.tsv")}

def pdf_text(slug):
    with tempfile.NamedTemporaryFile(suffix=".pdf") as t:
        t.write(gzip.decompress((RAW / f"{slug}.pdf.gz").read_bytes())); t.flush()
        return subprocess.run(["pdftotext", t.name, "-"], capture_output=True, text=True).stdout

rows, vlog = [], []
for slug, (cls, sur, co) in ECW.items():
    ix = index.get(slug)
    if not ix or ix[1] != "200":
        rows.append(dict(doc_id=f"ecw_{slug}", cls=cls, company=co, status=f"skip: {ix[1] if ix else 'not fetched'}")); continue
    raw = pdf_text(slug)
    m = DATE.search(raw[:3000])
    date = dt.datetime.strptime(" ".join(m.groups()), "%B %d %Y").strftime("%Y-%m-%d") if m else ""
    turns, cur = [], None
    for line in raw.splitlines():
        s = line.strip()
        if not s or s.isdigit():
            continue
        mm = LABEL.match(s)
        if mm:
            cur = [mm.group(1), [s[mm.end():]]]; turns.append(cur)
        elif cur:
            cur[1].append(s)
    labels = sorted({l for l, _ in turns})
    gl = [l for l in labels if sur in l]
    kept = [norm(re.sub(r"\[[^\]]{0,40}\]", " ", " ".join(ps))) for l, ps in turns if l in gl]
    text = "\n\n".join(k for k in kept if k)
    w = text.split()
    maxturn = max((len(k.split()) for k in kept), default=0)
    speech = [k for k in kept if len(k.split()) > 1200]          # prepared remarks: dropped (no speeches)
    kept = [k for k in kept if len(k.split()) <= 1200]
    text = "\n\n".join(k for k in kept if k); w = text.split()
    status = "skip: too short or no guest label" if len(w) < 1500 or not gl else "ok"
    rawn = norm(re.sub(r"\[[^\]]{0,40}\]", " ", "\n".join(l for l in raw.splitlines() if not l.strip().isdigit())))
    rnd = random.Random(slug); ok = 0
    if status == "ok":
        for _ in range(6):
            tw = rnd.choice([k.split() for k in kept if len(k.split()) >= 12])   # window inside one turn
            i = rnd.randrange(len(tw) - 11); p = " ".join(tw[i:i + 12]); f = p in rawn; ok += f
            vlog.append((f"ecw_{slug}", p, f))
        (TXT / f"ecw_{slug}.txt").write_text(text, encoding="utf-8")
    rows.append(dict(doc_id=f"ecw_{slug}", cls=cls, company=co, status=status, date=date, words=len(w), turns=len(kept), max_turn=maxturn, speech_words_dropped=sum(len(k.split()) for k in speech),
                     guest_labels=";".join(gl), other_labels=";".join(l for l in labels if l not in gl)[:200],
                     verbatim_ok=f"{ok}/6", url=ix[2], raw_sha256=ix[3], retrieved_at=ix[5]))
keys = ["doc_id", "cls", "company", "status", "date", "words", "turns", "max_turn", "speech_words_dropped", "guest_labels", "other_labels", "verbatim_ok",
        "url", "raw_sha256", "retrieved_at"]
with open(ROOT / "reference" / "ceos_manifest.csv", "w", newline="", encoding="utf-8") as f:
    wr = csv.DictWriter(f, fieldnames=keys, extrasaction="ignore", restval=""); wr.writeheader(); wr.writerows(rows)
with open(ROOT / "reference" / "checks" / "verbatim_ceos.tsv", "w", encoding="utf-8") as f:
    f.write("doc_id\tpassage\tfound\n"); [f.write(f"{d}\t{p}\t{k}\n") for d, p, k in vlog]
for c in ("tech", "nontech"):
    r = [x for x in rows if x["cls"] == c and x["status"] == "ok"]
    print(c, len(r), "docs", sum(x["words"] for x in r), "words")
print("verbatim", sum(k for *_, k in vlog), "/", len(vlog))
for x in rows:
    if x["status"] != "ok" or x.get("verbatim_ok") != "6/6":
        print("CHECK", x["doc_id"], x["status"], x.get("words"), x.get("verbatim_ok"), x.get("other_labels", "")[:100])
