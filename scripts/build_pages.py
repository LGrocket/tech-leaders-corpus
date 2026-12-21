#!/usr/bin/env python3
"""Build the public GitHub Pages copy of the tech vs non-tech explorer.

Reads the explorer as it runs inside Claude (reference/outputs/format_matched/explorer/)
and writes a standalone site to docs/ that needs no Claude account:
  - docs/index.html : the page, with Claude's artifact runtime replaced by a small shim
                      (data inlined, d3 vendored, design tokens set in CSS)
  - docs/d3.min.js  : d3 v7 (ISC licence)
  - docs/*.json     : the three aggregate data files, for download
  - docs/.nojekyll

Usage: python scripts/build_pages.py [--d3 PATH_TO_d3.min.js]
"""
import argparse
import json
import shutil
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "reference/outputs/format_matched/explorer"
OUT = ROOT / "docs"
SOURCES = ["findings", "speakers", "byshow"]
D3_URL = "https://cdn.jsdelivr.net/npm/d3@7.9.0/dist/d3.min.js"

# Design tokens the artifact runtime normally provides (New School look: red, black, white).
TOKENS = """
:root{--color-fg:#191919;--color-fg-muted:#5f5f5f;--color-bg:#ffffff;--color-panel:#ffffff;
--color-border-line:#e4e4e4;--cds-chart-grid:#ececec;--cds-chart-axis:#bdbdbd;--cds-chart-reference:#8a8a8a;
--cds-text-secondary:#5f5f5f;--cds-surface-popover:#ffffff;--cds-shadow-popover:0 4px 16px rgba(0,0,0,.12);
--cds-border:#d9d9d9;--cds-radius:6px;--cds-pad-sm:8px;--cds-pad-md:12px;--cds-pad-lg:20px;
--cds-gap-xs:4px;--cds-gap-sm:8px;--cds-gap-md:12px;--cds-gap-lg:20px;--cds-gap-xl:28px;
--cds-font-size-caption:12.5px;--cds-font-size-heading:18px;--cds-font-weight-medium:600;
--font-anthropic-serif:Georgia,'Times New Roman',serif;
--font-anthropic-sans:'Helvetica Neue',Helvetica,Arial,system-ui,sans-serif}
html{background:var(--color-bg)}
body{margin:0;font-family:var(--font-anthropic-sans);color:var(--color-fg);background:var(--color-bg);line-height:1.45}
#dash-root{max-width:1120px;margin:0 auto;padding:40px 24px 64px}
.dash-select{font:inherit;padding:6px 10px;border:1px solid var(--cds-border);border-radius:var(--cds-radius);background:#fff;color:var(--color-fg);max-width:100%}
.dash-skeleton{min-height:1em}
.site-foot{max-width:1120px;margin:0 auto;padding:0 24px 40px;font-size:12.5px;color:var(--color-fg-muted)}
.site-foot a{color:inherit}
"""

SHIM = """
(function(){
const D = window.__DATA__;
const draws = {}, calcs = {}, ons = [];
function data(id){
  if (calcs[id]) { const c = calcs[id];
    if (!('v' in c)) { try { c.v = {status:'ok', data:c.fn(...c.inputs.map((i) => data(i).data))}; } catch (e) { console.error(e); c.v = {status:'error', data:[]}; } }
    return c.v; }
  return D[id] ? {status:'ok', data:D[id]} : {status:'missing', data:[]};
}
function run(n){ for (const e of document.querySelectorAll('[data-draw="' + n + '"]')) { if (n !== 'v' && e.closest('[hidden]')) continue; if (draws[n]) draws[n](e); } }
window.dash = {
  colors: ['#e82e21', '#1f1f1f'],
  data, params(){ return {}; },
  calc(id, o){ calcs[id] = o; },
  onData(f){ ons.push(f); },
  setLink(s){ history.replaceState(null, '', '#' + s); },
  draw(n, f){ if (f) { draws[n] = f; return; } run(n); }
};
window.addEventListener('DOMContentLoaded', () => { for (const f of ons) f(); for (const n in draws) run(n); });
})();
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--d3", help="local d3.min.js (else downloaded)")
    a = ap.parse_args()

    html = (SRC / "index.html").read_text(encoding="utf-8")
    head, rest = html.split("<script>", 1)
    page_js = rest.rsplit("</script>", 1)[0]
    # head = meta tags + page <style> + page body markup
    body = "\n".join(l for l in head.splitlines() if not l.startswith("<meta name=\"dash-"))
    data = {s: json.loads((SRC / f"{s}.json").read_text(encoding="utf-8")) for s in SOURCES}
    title = "Discourse analysis of tech and non-tech leaders on podcasts"

    OUT.mkdir(exist_ok=True)
    doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="Interactive explorer: how tech and non-tech business leaders talk on the same podcasts (aggregate rates per 10k words).">
<style>{TOKENS}</style>
</head>
<body>
<div id="dash-root">
{body}
</div>
<footer class="site-foot">Exploratory, descriptive statistics from a research corpus of interview transcripts (rates per 10,000 words). Data files: <a href="findings.json">findings.json</a>, <a href="speakers.json">speakers.json</a>, <a href="byshow.json">byshow.json</a>.</footer>
<script src="d3.min.js"></script>
<script>window.__DATA__ = {json.dumps(data, separators=(",", ":"))};</script>
<script>{SHIM}</script>
<script>{page_js}</script>
</body>
</html>
"""
    (OUT / "index.html").write_text(doc, encoding="utf-8")
    for s in SOURCES:
        shutil.copyfile(SRC / f"{s}.json", OUT / f"{s}.json")
    if a.d3:
        shutil.copyfile(a.d3, OUT / "d3.min.js")
    elif not (OUT / "d3.min.js").exists():
        urllib.request.urlretrieve(D3_URL, OUT / "d3.min.js")
    (OUT / ".nojekyll").write_text("")
    print("wrote", OUT, sorted(p.name for p in OUT.iterdir()))


if __name__ == "__main__":
    main()
