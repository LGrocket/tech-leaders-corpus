"""REFERENCE corpus 1: other guests on the same long-form shows (not part of the study roster).

Same pipeline as the main corpus: polite fetch (scripts/fetch.get), gzipped raw + sha256, the existing site
parsers (lex, cwt, substack_transcript), host turns dropped, the cold-open teaser filter, and a 6-passage
verbatim check per document against the raw page.
Strata: `nontech` = guests who are not tech founders/executives/investors and whose episode is not about AI/tech;
        `techtopic` = non-executive guests whose episode is mainly about AI (researchers, forecasters, a journalist).
Outputs: reference/raw/guests/*.html.gz, reference/text/guests/*.txt, reference/guests_manifest.csv,
         reference/checks/verbatim_guests.tsv
"""
import csv
import datetime as dt
import gzip
import hashlib
import random
import sys
from pathlib import Path

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import extract  # noqa: E402
from diarize import drop_teasers  # noqa: E402
from fetch import get  # noqa: E402
from verify import verbatim_check  # noqa: E402


RAW = ROOT / "reference" / "raw" / "guests"
TXT = ROOT / "reference" / "text" / "guests"
HOSTS = {"lex fridman", "lex", "tyler cowen", "cowen", "dwarkesh patel", "dwarkesh", "dwarkesh patel:"}

NONTECH = {
    "lex": ["adam-frank", "andrew-callaghan", "annie-jacobsen", "anthony-kaldellis", "bassem-youssef", "charan-ranganath",
            "dave-hone", "ed-barnhart", "edward-gibson", "gary-gallagher", "gregory-aldrete", "irving-finkel",
            "jack-weatherford", "james-holland", "janna-levin", "jennifer-burns", "jordan-jonas", "julia-shaw",
            "keyu-jin", "lisa-randall", "nick-lane", "norman-ohler", "paul-rosolie-2", "rick-beato", "serhii-plokhy",
            "tal-wilkenfeld", "teddy-atlas", "sean-carroll-3", "james-sexton", "greg-lukianoff", "walter-isaacson",
            "yuval-noah-harari", "rick-spence", "jeffrey-wasserstrom"],
    "cwt": ["roman-mars", "liaquat-ahamed", "luis-garicano", "gita-gopinath", "annie-lowrey", "jared-diamond",
            "richard-hanania"],
    "dwarkesh": ["david-reich-2", "ada-palmer-2", "adam-brown-gr", "nick-lane", "stephen-kotkin", "kyle-harper",
                 "joseph-henrich", "george-church", "ken-rogoff", "arthur-kroeber", "victor-shih", "lewis-bollard"],
}
TECHTOPIC = {
    "lex": ["daniel-kokotajlo", "roman-yampolskiy", "joscha-bach-3", "terence-tao", "deepseek-dylan-patel-nathan-lambert",
            "michael-levin-2"],
    "cwt": ["kevin-roose", "terence-tao"],
    "dwarkesh": ["daniel-kokotajlo-ege-erdil", "paul-christiano-2", "ajeya-cotra", "ryan-greenblatt", "michael-nielsen"],
}
TECHCEO = {  # tech/AI company CEOs (not on the roster; Musk excluded) on the same shows; reference only
    "lex": ["mark-zuckerberg-3", "jeff-bezos", "sundar-pichai", "demis-hassabis-2", "aravind-srinivas", "jensen-huang"],
    "cwt": ["patrick-collison", "brian-armstrong", "tobi-lutke"],
    "dwarkesh": ["mark-zuckerberg", "mark-zuckerberg-2", "demis-hassabis", "patrick-collison"],
}
INVESTOR = {  # VC/angel and fund investors (not on the roster) on the same shows; reference only (2026-12-10)
    # VC/angel: Hoffman, Srinivasan, Graham, Moritz, Gross (CWT), Friedman (Dwarkesh); fund: Dalio, Rubenstein, Asness (CWT), Ackman (Lex)
    "lex": ["bill-ackman"],
    "cwt": ["reid-hoffman", "balaji-srinivasan", "paul-graham", "michael-moritz", "daniel-gross", "ray-dalio",
            "david-rubenstein", "cliff-asness"],
    "dwarkesh": ["nat-friedman"],
}
URL = {"lex": "https://lexfridman.com/{}-transcript", "cwt": "https://conversationswithtyler.com/episodes/{}/",
       "dwarkesh": "https://www.dwarkesh.com/p/{}"}
PARSER = {"lex": "lex", "cwt": "cwt", "dwarkesh": "substack_transcript"}


def main():
    RAW.mkdir(parents=True, exist_ok=True)
    TXT.mkdir(parents=True, exist_ok=True)
    (ROOT / "reference" / "checks").mkdir(parents=True, exist_ok=True)
    rng = random.Random(42)
    rows, vlog = [], []
    for stratum, shows in (("nontech", NONTECH), ("techtopic", TECHTOPIC), ("techceo", TECHCEO), ("investor", INVESTOR)):
        for show, slugs in shows.items():
            for slug in slugs:
                doc_id = f"{show}_{slug}"
                url = URL[show].format(slug)
                rp = RAW / f"{doc_id}.html.gz"
                try:
                    if rp.exists():
                        raw = gzip.decompress(rp.read_bytes())
                        retrieved = "cached"
                    else:
                        raw = get(url).content
                        rp.write_bytes(gzip.compress(raw))
                        retrieved = dt.datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ")
                    soup = BeautifulSoup(raw, "lxml")
                    res = extract.PARSERS[PARSER[show]](soup, {"parser": PARSER[show]})
                except Exception as e:  # noqa: BLE001
                    print(f"SKIP {doc_id}: {type(e).__name__} {e}")
                    rows.append(dict(doc_id=doc_id, show=show, stratum=stratum, url=url, status=f"skip: {e}"[:120]))
                    continue
                labels = {t["speaker"] for t in res["turns"]}
                guest_turns = [t for t in res["turns"] if t["speaker"].strip().lower().rstrip(":") not in HOSTS]
                if stratum in ("techceo", "investor"):  # keep the guest's own turns only (drop clips, audience, co-guests)
                    sur = [x for x in slug.split("-") if not x.isdigit()][-1]
                    guest_turns = [t for t in guest_turns if sur in t["speaker"].lower()]
                guest_turns, n_teaser = drop_teasers(guest_turns)
                text = "\n\n".join("\n".join(t["paras"]) for t in guest_turns)
                ntok = len(text.split())
                if len(labels) < 2 or ntok < 1500:
                    print(f"SKIP {doc_id}: labels={labels} tokens={ntok}")
                    rows.append(dict(doc_id=doc_id, show=show, stratum=stratum, url=url, status="skip: no diarization or too short"))
                    continue
                (TXT / f"{doc_id}.txt").write_text(text, encoding="utf-8")
                v = verbatim_check({"doc_id": doc_id}, raw, text, 6, rng)
                vlog += v
                rows.append(dict(doc_id=doc_id, show=show, stratum=stratum, url=url, status="ok", title=res.get("title", ""),
                                 date=res.get("date", ""), guest_labels="; ".join(sorted({t["speaker"] for t in guest_turns})),
                                 host_labels_dropped="; ".join(sorted(l for l in labels if l.strip().lower() in HOSTS)),
                                 words=ntok, teaser_paras_dropped=n_teaser, verbatim_ok=f"{sum(x[2] for x in v)}/6",
                                 raw_sha256=hashlib.sha256(raw).hexdigest(), retrieved_at=retrieved))
                print(f"ok {doc_id} {ntok} words, verbatim {sum(x[2] for x in v)}/6, guests={rows[-1]['guest_labels'][:60]}")
    keys = sorted({k for r in rows for k in r}, key=lambda k: list(rows[0]).index(k) if k in rows[0] else 99)
    keys = ["doc_id", "show", "stratum", "status", "title", "date", "guest_labels", "host_labels_dropped", "words",
            "teaser_paras_dropped", "verbatim_ok", "url", "raw_sha256", "retrieved_at"]
    with open(ROOT / "reference" / "guests_manifest.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=keys, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    with open(ROOT / "reference" / "checks" / "verbatim_guests.tsv", "w", encoding="utf-8") as f:
        f.write("doc_id\tpassage\tfound\n")
        for d, p, ok in vlog:
            f.write(f"{d}\t{p}\t{ok}\n")
    print("verbatim", sum(x[2] for x in vlog), "/", len(vlog))


if __name__ == "__main__":
    main()
