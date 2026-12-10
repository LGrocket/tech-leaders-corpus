"""Build the data for the exploratory cluster views (DRAFT).

Writes analysis/outputs/viz/viz_data.json: numbers and labels only, no corpus text.
  docs      per-document rates (per 10k tokens) + metadata, for the document map
  proj      2-D projections: PCA on style rates, t-SNE on style rates, t-SNE on tf-idf vocabulary
  loadings  top PCA loadings per axis (to read the PCA axes)
  heat      speaker/corpus x measure rates, z-scores, cluster orders
  bands     per-measure rate + 95% bootstrap CI (over documents) for leaders and reference corpora

Map points: leaders (104), same-show guests (85) and ECW CEOs (81), each with >= 1,500 tokens.
NPR/CNN interviewee turns are too short to be points (median ~300 tokens); they appear only as baselines.
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.cluster.hierarchy import leaves_list, linkage
from sklearn.decomposition import PCA, TruncatedSVD
from sklearn.feature_extraction.text import TfidfTransformer
from sklearn.manifold import TSNE

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "reference"))
import leaders_vs_reference as L  # noqa: E402

sys.path.insert(0, str(ROOT / "analysis"))
from thiel_packet import FAM  # noqa: E402

OUT = ROOT / "analysis" / "outputs" / "viz"
OUT.mkdir(parents=True, exist_ok=True)

LIMBS_NO_BACK = L.SETS["body:limbs/torso"] - {"back"}
MEASURES = {  # key: (label, family, function of cached doc record)
    "i": ("“I”", "pronouns", lambda d: L.measure(d, "pron: I")),
    "we": ("“we”", "pronouns", lambda d: L.measure(d, "pron: we")),
    "you": ("“you”", "pronouns", lambda d: L.measure(d, "pron: you")),
    "they": ("“they”", "pronouns", lambda d: L.measure(d, "pron: they")),
    "heshe": ("“he/she”", "pronouns", lambda d: L.measure(d, "pron: he/she")),
    "people": ("“people”", "pronouns", lambda d: L.measure(d, "noun: people")),
    "hedges": ("hedges", "stance", lambda d: L.measure(d, "hedges")),
    "certainty": ("certainty markers", "stance", lambda d: L.measure(d, "certainty")),
    "negation": ("negation", "stance", lambda d: L.measure(d, "negation")),
    "emotion": ("emotion words", "affect", lambda d: L.measure(d, "emotion words")),
    "kin": ("family words", "affect", lambda d: L.measure(d, "kin: family words")),
    "death": ("death words", "affect", lambda d: L.measure(d, "death words")),
    "body_surface": ("surface body (skin, face, taste)", "body", lambda d: L.measure(d, "body:skin/flesh/finger/palm")
                     + L.measure(d, "body:face/eyes/mouth") + L.measure(d, "senses: taste/smell")),
    "body_deep": ("deep body (limbs w/o “back”, blood, bone, breath)", "body",
                  lambda d: sum(d["lem"].get(w, 0) for w in LIMBS_NO_BACK)
                  + L.measure(d, "body:inner (blood/bone/muscle/breath/sweat)")),
    "hands": ("hands (literal)", "body", lambda d: d["hands"]),
    "touch": ("touch verbs", "body", lambda d: L.measure(d, "touch verbs (touch/hold/grab/hug/kiss/squeeze/hug…)")),
    "money": ("money", "world", lambda d: L.measure(d, "money")),
    "numbers": ("numbers/quantities", "world", lambda d: L.measure(d, "numbers/quantities")),
    "scale": ("scale/growth", "world", lambda d: L.measure(d, "scale/growth")),
    "future": ("future words", "world", lambda d: L.measure(d, "future/time-ahead words")),
}
THEMES = {"sacred": ("sacred/apocalyptic", "sacred_apocalyptic"), "mass": ("mob/scapegoat", "mass_scapegoat"),
          "stagnation": ("stagnation/progress", "stagnation_future")}
FLOOD_RE = re.compile(r"\b(flood\w*|waves?|tides?|tsunamis?|deluge\w*|torrent\w*|flow\w*|surg\w*|swamp\w*|drown\w*)\b", re.I)
FAMILY_ORDER = ["pronouns", "stance", "affect", "body", "world", "themes"]

LEADER_ROLE = {"altman": "AI-lab CEO", "amodei": "AI-lab CEO", "cook": "operator CEO", "nadella": "operator CEO",
               "thiel": "investor", "andreessen": "investor", "rabois": "investor", "sacks": "investor",
               "hughes": "cofounder → politics/philanthropy", "moskovitz": "cofounder → politics/philanthropy"}
REF_LABEL = {"guests_nontech": "Same-show guests: non-tech", "guests_techtopic": "Same-show guests: tech-topic",
             "guests_techceo": "Same-show guests: tech CEOs", "guests_investor": "Same-show guests: investors",
             "ceo_tech_ecw": "ECW: tech CEOs", "ceo_nontech_ecw": "ECW: non-tech CEOs",
             "npr": "NPR interviewees", "cnn": "CNN interviewees"}
REF_ROLE = {"guests_nontech": "reference: non-tech guest", "guests_techtopic": "reference: tech-topic guest",
            "guests_techceo": "reference: tech CEO", "guests_investor": "reference: investor",
            "ceo_tech_ecw": "reference: tech CEO", "ceo_nontech_ecw": "reference: non-tech CEO"}
SHOW_RULES = [("Lex Fridman", r"lex fridman|^lex_"), ("Conversations with Tyler", r"conversations with tyler|^cwt_"),
              ("Dwarkesh", r"dwarkesh"), ("Uncommon Knowledge", r"uncommon knowledge"), ("Charlie Rose", r"charlie rose"),
              ("All-In", r"all-in"), ("SaaStr", r"saastr"), ("Economic Club of Washington", r"^ecw_")]
STAGE = r"stripe|ted2025|conference|summit|forum|fireside|dreamforce|council on|saastr|city arts|upfront|award|worth/|talks at google|live|town hall|g20"
BROADCAST = r"charlie rose|cbs|cnn|pbs|npr|msnbc|amanpour|firing line|hewitt"


def year_of(v):
    m = re.match(r"(\d{4})", str(v))
    return int(m.group(1)) if m else None


def show_of(key):
    for name, rx in SHOW_RULES:
        if re.search(rx, key, re.I):
            return name
    return "other"


def setting_of(venue):
    if re.search(BROADCAST, venue, re.I):
        return "broadcast"
    if re.search(STAGE, venue, re.I):
        return "on stage"
    return "podcast/studio"


def texts():
    return {(c, doc_id): t for c, _, doc_id, t in L.load_corpora()}


def main():
    recs = L.count_docs()
    tx = texts()
    man = pd.read_csv(ROOT / "data" / "manifest.csv").set_index("doc_id")
    gman = pd.read_csv(ROOT / "reference" / "guests_manifest.csv").set_index("doc_id")
    cman = pd.read_csv(ROOT / "reference" / "ceos_manifest.csv").set_index("doc_id")

    rows, lem_rows = [], []
    for r in recs:
        c, n = r["corpus"], r["n"]
        if n == 0:
            continue
        row = dict(corpus=c, doc_id=r["doc_id"], n=n)
        for k, (_, _, f) in MEASURES.items():
            row[k] = f(r)
        t = tx.get((c, r["doc_id"]), "")
        for k, (_, fam) in THEMES.items():
            row[k] = len(re.findall(FAM[fam], t, re.I))
        row["flood"] = len(FLOOD_RE.findall(t))
        rows.append(row)
        if c not in ("npr", "cnn") and n >= 1500:
            lem_rows.append((r["doc_id"], r["lem"]))
    df = pd.DataFrame(rows)
    keys = list(MEASURES) + list(THEMES) + ["flood"]
    labels = {k: v[0] for k, v in MEASURES.items()} | {k: v[0] for k, v in THEMES.items()} | {"flood": "flood/wave/flow words"}
    fams = {k: v[1] for k, v in MEASURES.items()} | {k: "themes" for k in list(THEMES) + ["flood"]}

    # ---------- document map ----------
    pts = df[(~df.corpus.isin(["npr", "cnn"])) & (df.n >= 1500)].copy()
    meta = []
    for _, p in pts.iterrows():
        if p.corpus == "tech_leaders":
            m = man.loc[p.doc_id]
            meta.append(dict(speaker=m.speaker, group=m.group, pair=m.pair_id, role=LEADER_ROLE[m.speaker],
                             show=show_of(m.venue), setting=setting_of(m.venue), year=year_of(m.date),
                             quality=m.transcript_quality, source="leader", title=m.venue))
        elif p.corpus.startswith("guests_"):
            g = gman.loc[p.doc_id]
            meta.append(dict(speaker=str(g.guest_labels).split(";")[0], group="reference", pair="", role=REF_ROLE[p.corpus],
                             show=show_of(p.doc_id), setting="podcast/studio", year=year_of(g.date),
                             quality="published", source=REF_LABEL[p.corpus], title=str(g.title)[:90]))
        else:
            g = cman.loc[p.doc_id]
            meta.append(dict(speaker=str(g.guest_labels).split(";")[0].title(), group="reference", pair="",
                             role=REF_ROLE[p.corpus], show="Economic Club of Washington", setting="on stage",
                             year=year_of(g.date), quality="published", source=REF_LABEL[p.corpus],
                             title=f"ECW, {g.company}"))
    meta = pd.DataFrame(meta, index=pts.index)
    R = pts[keys].div(pts.n, axis=0) * 1e4
    X = np.log1p(R.values)
    X = (X - X.mean(0)) / X.std(0)
    pca = PCA(n_components=2, random_state=0).fit(X)
    P = pca.transform(X)
    T = TSNE(n_components=2, perplexity=25, random_state=0, init="pca").fit_transform(X)
    # vocabulary: tf-idf over lemmas in >= 5 docs, excluding proper-noun-ish speaker/company names via doc-freq cap
    lem_map = dict(lem_rows)
    order = [lem_map[d] for d in pts.doc_id]
    dfreq = Counter(w for c in order for w in c)
    vocab = [w for w, f in dfreq.items() if 5 <= f <= 0.95 * len(order) and len(w) > 2]
    vi = {w: i for i, w in enumerate(vocab)}
    M = np.zeros((len(order), len(vocab)))
    for i, c in enumerate(order):
        for w, v in c.items():
            if w in vi:
                M[i, vi[w]] = v
    Tf = TfidfTransformer(sublinear_tf=True).fit_transform(M)
    Z = TruncatedSVD(n_components=50, random_state=0).fit_transform(Tf)
    V = TSNE(n_components=2, perplexity=25, random_state=0, init="pca", metric="cosine").fit_transform(Z)

    docs = []
    for j, (idx, p) in enumerate(pts.iterrows()):
        d = dict(id=p.doc_id, n=int(p.n), **meta.loc[idx].to_dict())
        d["year"] = None if pd.isna(d["year"]) else int(d["year"])
        d["rates"] = {k: round(float(R.loc[idx, k]), 2) for k in keys}
        d["pca"] = [round(float(P[j, 0]), 3), round(float(P[j, 1]), 3)]
        d["tsne_style"] = [round(float(T[j, 0]), 2), round(float(T[j, 1]), 2)]
        d["tsne_vocab"] = [round(float(V[j, 0]), 2), round(float(V[j, 1]), 2)]
        docs.append(d)
    loadings = []
    for a in range(2):
        comp = pca.components_[a]
        o = np.argsort(comp)
        loadings.append(dict(var=round(float(pca.explained_variance_ratio_[a]), 3),
                             neg=[[labels[keys[i]], round(float(comp[i]), 2)] for i in o[:4]],
                             pos=[[labels[keys[i]], round(float(comp[i]), 2)] for i in o[::-1][:4]]))

    # ---------- heatmap + bands ----------
    rng = np.random.default_rng(7)

    def rate_ci(sub, k):
        h, t = sub[k].values.astype(float), sub.n.values.astype(float)
        est = h.sum() / t.sum() * 1e4
        if len(sub) < 2:
            return est, est, est
        idx = rng.integers(0, len(sub), (1000, len(sub)))
        b = h[idx].sum(1) / t[idx].sum(1) * 1e4
        return est, float(np.percentile(b, 2.5)), float(np.percentile(b, 97.5))

    lead = df[df.corpus == "tech_leaders"].copy()
    lead["speaker"] = lead.doc_id.map(man.speaker)
    units = [(s, lead[lead.speaker == s], "leader") for s in L.LEADERS]
    units += [(REF_LABEL[c], df[df.corpus == c], "reference") for c in REF_LABEL]
    units += [("All 10 leaders (pooled)", lead, "pooled")]
    bands = {}
    heat_rates = {}
    for name, sub, kind in units:
        heat_rates[name] = {}
        for k in keys:
            est, lo, hi = rate_ci(sub, k)
            bands.setdefault(k, []).append(dict(unit=name, kind=kind, rate=round(est, 2), lo=round(lo, 2), hi=round(hi, 2),
                                                docs=int(len(sub)), tokens=int(sub.n.sum()),
                                                group=(man[man.speaker == name].group.iloc[0] if kind == "leader" else kind),
                                                role=LEADER_ROLE.get(name, REF_ROLE.get(next((c for c, l in REF_LABEL.items() if l == name), ""), kind))))
            heat_rates[name][k] = est
    H = pd.DataFrame(heat_rates).T[keys]
    heat = {}
    for scope, names in [("leaders", L.LEADERS), ("all", L.LEADERS + list(REF_LABEL.values()))]:
        h = H.loc[names]
        z = (np.log1p(h) - np.log1p(h).mean()) / np.log1p(h).std().replace(0, 1)
        row_order = [names[i] for i in leaves_list(linkage(z.values, "average", metric="euclidean"))]
        col_order = [keys[i] for i in leaves_list(linkage(z.values.T, "average", metric="correlation"))]
        heat[scope] = dict(rows=row_order, cols_clustered=col_order,
                           z={n: {k: round(float(z.loc[n, k]), 2) for k in keys} for n in names},
                           rate={n: {k: round(float(h.loc[n, k]), 2) for k in keys} for n in names})

    out = dict(
        note="DRAFT, exploratory. Rates per 10k tokens. Numbers and labels only; no corpus text.",
        measures=[dict(key=k, label=labels[k], family=fams[k]) for k in keys],
        family_order=FAMILY_ORDER,
        docs=docs, loadings=loadings, heat=heat, bands=bands,
        speakers=[dict(slug=s, group=man[man.speaker == s].group.iloc[0], pair=man[man.speaker == s].pair_id.iloc[0],
                       role=LEADER_ROLE[s]) for s in L.LEADERS],
        counts=dict(map_points=len(docs), leaders=int((meta.source == "leader").sum()),
                    npr_docs=int((df.corpus == "npr").sum()), cnn_docs=int((df.corpus == "cnn").sum())),
    )
    (OUT / "viz_data.json").write_text(json.dumps(out, ensure_ascii=False, allow_nan=False), encoding="utf-8")
    write_row_files(out)
    print("points", len(docs), "| PCA var", [l["var"] for l in loadings])
    for l in loadings:
        print(" -", [x[0] for x in l["neg"]], "<->", [x[0] for x in l["pos"]])
    print("heat leaders order:", heat["leaders"]["rows"])
    print("heat all order:", heat["all"]["rows"])


def write_row_files(out):
    """Flat row files for the dashboard page: {rows, meta}, meta carrying this script."""
    code = Path(__file__).read_text(encoding="utf-8")
    meta = [dict(label="viz_data.py", value=code, type="code", lang="python"),
            dict(label="Inputs", value="reference/cache/lvr_counts.pkl (per-doc lemma counts), corpus texts for theme regexes, "
                                       "data/manifest.csv, reference/guests_manifest.csv, reference/ceos_manifest.csv")]
    lab = {m["key"]: m for m in out["measures"]}
    docs = []
    for d in out["docs"]:
        r = {k: d[k] for k in ("id", "speaker", "group", "pair", "role", "show", "setting", "year", "quality", "source", "title", "n")}
        r.update(pca_x=d["pca"][0], pca_y=d["pca"][1], tsne_style_x=d["tsne_style"][0], tsne_style_y=d["tsne_style"][1],
                 tsne_vocab_x=d["tsne_vocab"][0], tsne_vocab_y=d["tsne_vocab"][1])
        r.update(d["rates"])
        docs.append(r)
    heat = []
    for scope, h in out["heat"].items():
        for i, unit in enumerate(h["rows"]):
            for k in lab:
                heat.append(dict(scope=scope, unit=unit, row_order=i, measure=k, label=lab[k]["label"], family=lab[k]["family"],
                                 col_order=h["cols_clustered"].index(k), fam_order=list(lab).index(k),
                                 rate=h["rate"][unit][k], z=h["z"][unit][k]))
    bands = []
    for k, rows in out["bands"].items():
        for b in rows:
            bands.append(dict(measure=k, label=lab[k]["label"], family=lab[k]["family"], **b))
    load = []
    for a, l in enumerate(out["loadings"]):
        for side in ("neg", "pos"):
            for rank, (name, v) in enumerate(l[side]):
                load.append(dict(axis=f"PC{a + 1}", var_explained=l["var"], side=side, rank=rank, measure=name, loading=v))
    for name, rows in [("docs", docs), ("heat", heat), ("bands", bands), ("loadings", load)]:
        (OUT / f"{name}.json").write_text(json.dumps(dict(rows=rows, meta=meta), ensure_ascii=False, allow_nan=False), encoding="utf-8")


if __name__ == "__main__":
    main()
