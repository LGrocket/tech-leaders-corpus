"""Coverage table: every speaker, every source, with dates, venues and tokens; totals per speaker.

Reads data/manifest.csv (run merge_manifest.py first) and writes
  results/coverage.xlsx  - sheet "Speakers": per-speaker totals (live formulas over "Sources"); sheet "Sources": one row per document
  results/coverage.md    - the same tables in Markdown (readable on GitHub)
Usage: python scripts/coverage.py
"""
from __future__ import annotations

import sys
from collections import defaultdict
from datetime import date
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import MANIFEST, ROOT, SPEAKERS, read_rows  # noqa: E402

TARGET = 50_000
FONT = "Arial"
HEAD = PatternFill("solid", start_color="1F3864")
THIN = Border(bottom=Side(style="thin", color="BFBFBF"))


def d(s: str):
    return date.fromisoformat(s) if s else None


def style_header(ws, row, ncol):
    for c in range(1, ncol + 1):
        cell = ws.cell(row=row, column=c)
        cell.font = Font(name=FONT, bold=True, color="FFFFFF")
        cell.fill = HEAD
        cell.alignment = Alignment(vertical="center", wrap_text=True)


def main():
    rows = [r for r in read_rows(MANIFEST) if r["speaker_turns_only"] == "true"]
    order = list(SPEAKERS)  # alphabetical by slug
    rows.sort(key=lambda r: (order.index(r["speaker"]), r["date"], r["doc_id"]))

    wb = Workbook()
    ws = wb.active
    ws.title = "Speakers"
    src = wb.create_sheet("Sources")

    # ---------------- Sources
    cols = ["Speaker", "Date", "Venue / interviewer", "Title", "Transcript", "Tokens",
            "Genre", "Date basis / notes", "URL", "doc_id"]
    widths = [18, 11, 40, 50, 12, 9, 9, 60, 45, 34]
    for i, (h, w) in enumerate(zip(cols, widths), 1):
        src.cell(row=1, column=i, value=h)
        src.column_dimensions[get_column_letter(i)].width = w
    style_header(src, 1, len(cols))
    for k, r in enumerate(rows, 2):
        name = SPEAKERS[r["speaker"]]
        tq = "published" if r["transcript_quality"] == "published" else "third-party/auto"
        vals = [name, d(r["date"]), r["venue"], r["title"], tq, int(r["token_count"]),
                r["genre"], r["notes"], r["url"], r["doc_id"]]
        for c, v in enumerate(vals, 1):
            cell = src.cell(row=k, column=c, value=v)
            cell.font = Font(name=FONT)
        src.cell(row=k, column=2).number_format = "yyyy-mm-dd"
        src.cell(row=k, column=6).number_format = "#,##0"
    last = max(len(rows) + 1, 2)
    src.freeze_panes = "A2"
    src.auto_filter.ref = f"A1:{get_column_letter(len(cols))}{last}"

    S = f"Sources!$A$2:$A${last}"
    T = f"Sources!$F$2:$F${last}"
    Q = f"Sources!$E$2:$E${last}"
    D = f"Sources!$B$2:$B${last}"

    # ---------------- Speakers
    ws["A1"] = "Corpus coverage: interviews only (speaker's own turns)"
    ws["A1"].font = Font(name=FONT, bold=True, size=13)
    ws["A2"] = f"Generated from data/manifest.csv by scripts/coverage.py. Tokens = spaCy tokens excl. punctuation. Target per speaker: {TARGET:,}."
    ws["A2"].font = Font(name=FONT, italic=True, color="595959")
    hdr = ["Speaker", "Interviews", "Total tokens", "Published-transcript tokens",
           "Third-party tokens", "Third-party share", "Earliest", "Latest", "vs 50k target"]
    hr = 4
    for i, h in enumerate(hdr, 1):
        ws.cell(row=hr, column=i, value=h)
    style_header(ws, hr, len(hdr))
    for i, w in enumerate([20, 11, 13, 15, 13, 11, 12, 12, 16], 1):
        ws.column_dimensions[get_column_letter(i)].width = w
    r0 = hr + 1
    for k, slug in enumerate(order):
        rr = r0 + k
        name = SPEAKERS[slug]
        ws.cell(row=rr, column=1, value=name)
        ws.cell(row=rr, column=2, value=f"=COUNTIF({S},A{rr})")
        ws.cell(row=rr, column=3, value=f"=SUMIF({S},A{rr},{T})")
        ws.cell(row=rr, column=4, value=f'=SUMIFS({T},{S},A{rr},{Q},"published")')
        ws.cell(row=rr, column=5, value=f"=C{rr}-D{rr}")
        ws.cell(row=rr, column=6, value=f'=IF(C{rr}=0,"",E{rr}/C{rr})')
        ws.cell(row=rr, column=7, value=f'=IF(B{rr}=0,"",_xlfn.MINIFS({D},{S},A{rr}))')
        ws.cell(row=rr, column=8, value=f'=IF(B{rr}=0,"",_xlfn.MAXIFS({D},{S},A{rr}))')
        ws.cell(row=rr, column=9, value=f'=IF(B{rr}=0,"not yet collected",IF(C{rr}>={TARGET},"met","short by "&TEXT({TARGET}-C{rr},"#,##0")))')
        for c in range(1, len(hdr) + 1):
            cell = ws.cell(row=rr, column=c)
            cell.font = Font(name=FONT)
            cell.border = THIN
        for c in (3, 4, 5):
            ws.cell(row=rr, column=c).number_format = "#,##0"
        ws.cell(row=rr, column=6).number_format = "0%"
        ws.cell(row=rr, column=7).number_format = "yyyy-mm-dd"
        ws.cell(row=rr, column=8).number_format = "yyyy-mm-dd"
    rt = r0 + len(order)
    ws.cell(row=rt, column=1, value="All speakers")
    for c, f in [(2, f"=SUM(B{r0}:B{rt-1})"), (3, f"=SUM(C{r0}:C{rt-1})"), (4, f"=SUM(D{r0}:D{rt-1})"),
                 (5, f"=SUM(E{r0}:E{rt-1})"), (6, f'=IF(C{rt}=0,"",E{rt}/C{rt})')]:
        ws.cell(row=rt, column=c, value=f)
    for c in range(1, len(hdr) + 1):
        ws.cell(row=rt, column=c).font = Font(name=FONT, bold=True)
    for c in (3, 4, 5):
        ws.cell(row=rt, column=c).number_format = "#,##0"
    ws.cell(row=rt, column=6).number_format = "0%"

    ws.freeze_panes = f"A{hr+1}"
    out = ROOT / "results" / "coverage.xlsx"
    wb.save(out)

    # ---------------- Markdown mirror (values computed in Python)
    tot = defaultdict(lambda: {"n": 0, "tok": 0, "pub": 0, "dates": []})
    for r in rows:
        t = tot[r["speaker"]]
        t["n"] += 1
        t["tok"] += int(r["token_count"])
        t["pub"] += int(r["token_count"]) if r["transcript_quality"] == "published" else 0
        t["dates"].append(r["date"])
    md = ["# Corpus coverage (interviews only)", "",
          "Generated by `scripts/coverage.py` from `data/manifest.csv`. Spreadsheet version: `results/coverage.xlsx`.", "",
          "| Speaker | Interviews | Total tokens | Published | Third-party | Earliest | Latest | vs 50k |",
          "|---|---:|---:|---:|---:|---|---|---|"]
    for slug in order:
        name = SPEAKERS[slug]
        t = tot.get(slug)
        if not t or not t["n"]:
            md.append(f"| {name} | 0 | 0 | 0 | 0 |  |  | not yet collected |")
            continue
        gap = "met" if t["tok"] >= TARGET else f"short by {TARGET - t['tok']:,}"
        md.append(f"| {name} | {t['n']} | {t['tok']:,} | {t['pub']:,} | {t['tok'] - t['pub']:,} | "
                  f"{min(t['dates'])} | {max(t['dates'])} | {gap} |")
    alln = sum(t["n"] for t in tot.values())
    allt = sum(t["tok"] for t in tot.values())
    md += [f"| **All** | **{alln}** | **{allt:,}** |  |  |  |  |  |", ""]
    for slug in order:
        sel = [r for r in rows if r["speaker"] == slug]
        if not sel:
            continue
        md += [f"## {SPEAKERS[slug]}", "", "| Date | Venue / interviewer | Transcript | Tokens |", "|---|---|---|---:|"]
        for r in sel:
            tq = "published" if r["transcript_quality"] == "published" else "third-party"
            md.append(f"| {r['date']} | {r['venue']} | {tq} | {int(r['token_count']):,} |")
        md.append(f"| | **Total ({len(sel)} interviews)** | | **{sum(int(r['token_count']) for r in sel):,}** |")
        md.append("")
    (ROOT / "results" / "coverage.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"{len(rows)} sources -> {out} and results/coverage.md")


if __name__ == "__main__":
    main()
