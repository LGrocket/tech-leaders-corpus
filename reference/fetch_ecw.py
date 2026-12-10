"""Fetch ECW event pages for classified guests, find the transcript PDF link, fetch it. Polite: 2.5 s per request.
Raw files gzipped in reference/raw/ecw/; index in reference/raw/ecw/index.tsv (slug, status, pdf_url, sha256, date, retrieved_at)."""
import datetime, gzip, hashlib, re, sys, time
from pathlib import Path
from urllib.parse import urljoin
import requests
sys.path.insert(0, str(Path(__file__).parent))
from ceo_classes import ECW
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "reference" / "raw" / "ecw"; OUT.mkdir(parents=True, exist_ok=True)
UA = {"User-Agent": "tech-leaders-corpus research bot (academic, non-commercial text analysis)"}
idx = OUT / "index.tsv"
done = {l.split("\t")[0] for l in open(idx)} if idx.exists() else set()
with open(idx, "a") as f:
    for slug in ECW:
        if slug in done:
            continue
        url = f"https://www.economicclub.org/events/{slug}"
        r = requests.get(url, headers=UA, timeout=60); time.sleep(2.5)
        now = f"{datetime.datetime.utcnow():%Y-%m-%dT%H:%M:%SZ}"
        if r.status_code != 200:
            f.write(f"{slug}\tpage{r.status_code}\t\t\t\t{now}\n"); f.flush(); continue
        gzip.open(OUT / f"{slug}.page.html.gz", "wb").write(r.content)
        pdfs = [urljoin(url, u) for u in re.findall(r'href="([^"]+\.pdf)"', r.text, re.I)]
        pdfs = [u for u in pdfs if "transcript" in u.lower()] or pdfs
        dates = re.findall(r'datetime="(\d{4}-\d\d-\d\d)', r.text)
        if not pdfs:
            f.write(f"{slug}\tnopdf\t\t\t{dates[0] if dates else ''}\t{now}\n"); f.flush(); continue
        p = requests.get(pdfs[0], headers=UA, timeout=120); time.sleep(2.5)
        sha = hashlib.sha256(p.content).hexdigest() if p.status_code == 200 else ""
        if p.status_code == 200:
            gzip.open(OUT / f"{slug}.pdf.gz", "wb").write(p.content)
        f.write(f"{slug}\t{p.status_code}\t{pdfs[0]}\t{sha}\t{dates[0] if dates else ''}\t{now}\n"); f.flush()
