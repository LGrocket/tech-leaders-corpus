"""Summary table: leaders vs CEO reference corpora (reads reference/cache/lvr_results.pkl). EXPLORATORY.
Writes reference/outputs/ceo_compare.tsv."""
import pickle
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
R = pickle.load(open(ROOT / "reference" / "cache" / "lvr_results.pkl", "rb"))
COLS = ["tech_leaders", "guests_techceo", "ceo_tech_ecw", "ceo_nontech_ecw", "guests_techtopic", "guests_nontech"]
SHORT = ["leaders", "techCEO_pod", "techCEO_ECW", "nontechCEO_ECW", "tt_guests", "nt_guests"]
CMP = ["guests_techceo", "ceo_tech_ecw", "ceo_nontech_ecw"]
lines = ["measure\t" + "\t".join(SHORT) + "\t" + "\t".join(f"below/above {c}" for c in CMP)]
for r in R["rows"]:
    c = r["_cis"]
    v = [f"{c[k][0]:.1f}" for k in COLS]
    ba = [f"{r[f'leaders_below_{k}']}/{r[f'leaders_above_{k}']}" for k in CMP]
    lines.append(r["measure"] + "\t" + "\t".join(v) + "\t" + "\t".join(ba))
(ROOT / "reference" / "outputs" / "ceo_compare.tsv").write_text("\n".join(lines) + "\n", encoding="utf-8")
print("\n".join(lines))
