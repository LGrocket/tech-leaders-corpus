"""Significance tests and speaker list for the format-matched tech vs non-tech comparison.

Permutation test: within each show, tech/non-tech labels are shuffled across speakers
(speaker = unit; cell sizes kept), and the show-stratified pooled difference is recomputed
(same weights as format_matched.py). Two-sided p = share of permutations with |diff| >= observed.
Multiple comparisons across the 24 measures: Holm (family-wise) and Benjamini-Hochberg (FDR).
ECW is tested the same way, separately.
"""
import csv, sys
from collections import defaultdict, Counter
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).parent))
import format_matched as FM
import leaders_vs_reference as L

OUT = FM.OUT
NPERM = 10000

INDUSTRY = {
 # ---- tech ----
 "Adam Bry": "drones / autonomy (Skydio)", "Allan Thygesen": "software (DocuSign)", "Andrew Chen": "venture capital (a16z)",
 "Ania Smith": "internet marketplace (Taskrabbit)", "Aravind Srinivas": "AI (Perplexity)", "Astro Teller": "R&D lab (Google X)",
 "Balaji Srinivasan": "crypto / venture investing", "Ben Horowitz": "venture capital (a16z)", "Bill Gurley": "venture capital (Benchmark)",
 "Bo Shao": "internet / venture investing", "Brad Feld": "venture capital (Foundry)", "Brendan Foody": "AI (Mercor)",
 "Brian Armstrong": "crypto (Coinbase)", "Brian Chesky": "internet (Airbnb)", "Caterina Fake": "internet (Flickr) / VC",
 "Chris Best": "internet media (Substack)", "Chris Dixon": "venture capital (a16z crypto)", "Chris Sacca": "venture capital (Lowercase)",
 "Chuck Robbins": "networking hardware (Cisco)", "Claire Hughes Johnson": "fintech (Stripe)", "Craig Newmark": "internet (Craigslist)",
 "Cristiano Amon": "semiconductors (Qualcomm)", "Cyan Banister": "venture investing", "Daniel Dines": "software / automation (UiPath)",
 "Daniel Ek": "internet (Spotify)", "Daniel Gross": "AI / venture investing", "David Baszucki": "gaming platform (Roblox)",
 "David Heinemeier Hansson": "software (37signals)", "Demis Hassabis": "AI (Google DeepMind)", "Drew Houston": "software (Dropbox)",
 "Elad Gil": "venture investing", "Eric Schmidt": "internet (Google)", "Eric Yuan": "software (Zoom)", "Eugenia Kuyda": "AI (Replika)",
 "Ev Williams": "internet (Twitter / Medium)", "Evan Smith": "AI / supply-chain software (Altana)", "Glenn Fogel": "internet travel (Booking)",
 "Harley Finkelstein": "e-commerce software (Shopify)", "Ivan Zhao": "software (Notion)", "Jack Clark": "AI (Anthropic)",
 "Jason Calacanis": "angel investing / internet media", "Jason Citron": "internet (Discord)", "Jason Fried": "software (37signals)",
 "Jay Graber": "social media (Bluesky)", "Jeff Bezos": "internet / e-commerce (Amazon)", "Jensen Huang": "semiconductors (Nvidia)",
 "Jimmy Wales": "internet (Wikipedia)", "Joe Gebbia": "internet (Airbnb)", "John Doerr": "venture capital (Kleiner Perkins)",
 "John Hanke": "gaming / AR (Niantic)", "Justin McLeod": "internet dating (Hinge)", "Katie Haun": "venture capital (crypto)",
 "Kevin Ryan": "internet (MongoDB, Gilt) / AlleyCorp", "Kevin Systrom": "internet (Instagram)", "Luis von Ahn": "edtech (Duolingo)",
 "Marc Randolph": "internet (Netflix)", "Mark Zuckerberg": "internet (Meta)", "Matt Garman": "cloud (AWS)",
 "Matt Mullenweg": "software (Automattic / WordPress)", "Matthew Prince": "internet infrastructure (Cloudflare)",
 "Max Levchin": "fintech (PayPal, Affirm)", "Melanie Perkins": "software (Canva)", "Michael Dell": "computer hardware (Dell)",
 "Michael Moritz": "venture capital (Sequoia)", "Michael Truell": "AI coding (Cursor)", "Mike Cannon-Brookes": "software (Atlassian)",
 "Mike Maples": "venture capital (Floodgate)", "Mike Novogratz": "crypto (Galaxy Digital)", "Moxie Marlinspike": "encrypted messaging (Signal)",
 "Mustafa Suleyman": "AI (Microsoft AI)", "Naval Ravikant": "venture investing (AngelList)", "Oliver Cameron": "AI / self-driving (Odyssey)",
 "Oliver Kharraz": "health-tech platform (Zocdoc)", "Pablos Holman": "inventor / deep-tech VC", "Patrick Collison": "fintech (Stripe)",
 "Paul Graham": "startup accelerator (Y Combinator)", "Pierpaolo Barbieri": "fintech (Ualá)", "Prashanth Chandrasekar": "software (Stack Overflow)",
 "Rana el Kaliouby": "AI (Affectiva)", "Rania Succar": "software (Intuit Mailchimp)", "Reed Hastings": "internet (Netflix)",
 "Reid Hoffman": "internet (LinkedIn) / VC", "Rene Haas": "semiconductors (Arm)", "Rich Barton": "internet (Zillow, Expedia)",
 "Richard Robinson": "AI legal software (Robin AI)", "Roelof Botha": "venture capital (Sequoia)", "Ruben Harris": "edtech (Career Karma)",
 "Ryan Petersen": "logistics software (Flexport)", "Sam Corcos": "health-tech (Levels)", "Sami Inkinen": "internet (Trulia) / health-tech (Virta)",
 "Sasan Goodarzi": "software (Intuit)", "Scott Belsky": "software (Adobe / Behance)", "Stephen Wolfram": "software (Wolfram Research)",
 "Steve Jurvetson": "venture capital (DFJ / Future Ventures)", "Sundar Pichai": "internet (Google)", "Tim Cadogan": "internet (GoFundMe)",
 "Tim O'Reilly": "tech publishing (O'Reilly Media)", "Tobi Lütke": "e-commerce software (Shopify)", "Tony Fadell": "hardware (iPod, Nest)",
 "Vitalik Buterin": "crypto (Ethereum)", "Vlad Tenev": "fintech (Robinhood)", "Whitney Wolfe Herd": "internet dating (Bumble)",
 "altman": "AI (OpenAI) [roster]", "amodei": "AI (Anthropic) [roster]", "andreessen": "venture capital (a16z) [roster]",
 "moskovitz": "software (Asana) [roster]", "nadella": "software (Microsoft) [roster]", "thiel": "venture capital (Founders Fund) [roster]",
 # ---- non-tech (podcasts) ----
 "Alex Lintner": "credit data (Experian)", "Almar Latour": "news media (Dow Jones)", "Amy Lanzi": "advertising (Digitas)",
 "Arianna Huffington": "media / wellness (HuffPost, Thrive)", "Aryeh Bourkoff": "investment banking (LionTree)",
 "Barbara Corcoran": "real estate (Corcoran Group)", "Bill Ackman": "hedge fund (Pershing Square)", "Bill Rasmussen": "sports media (ESPN)",
 "Blake Mycoskie": "consumer goods (TOMS)", "Blake Scholl": "aerospace (Boom Supersonic)", "Bob Iger": "entertainment (Disney)",
 "Bozoma Saint John": "marketing", "Brian Grazer": "film production", "Chase Koch": "industrial conglomerate (Koch)",
 "Chatri Sityodtong": "sports media (ONE Championship)", "Chip Conley": "hospitality (Joie de Vivre)", "Chip Wilson": "apparel (Lululemon)",
 "Chris Cocks": "toys and games (Hasbro)", "Christian Meunier": "autos (Jeep)", "Cindy Eckert": "pharma (Sprout)",
 "Cliff Asness": "hedge fund (AQR)", "Danny Meyer": "restaurants (Union Square Hospitality)", "David Kirtley": "fusion energy (Helion)",
 "David Maisel": "film (Marvel Studios)", "David Rubenstein": "private equity (Carlyle)", "Ed Thorp": "hedge fund",
 "Eric Ripert": "restaurants (Le Bernardin)", "Ethan Brown": "food (Beyond Meat)", "Frank Blake": "retail (Home Depot)",
 "Gary Keller": "real estate (Keller Williams)", "Gaurav Kapadia": "investment firm (XN)", "Guy Laliberté": "entertainment (Cirque du Soleil)",
 "Howard Marks": "investment firm (Oaktree)", "Ivanka Trump": "real estate / fashion", "Jacqueline Novogratz": "impact investing (Acumen)",
 "James Dyson": "appliances (Dyson)", "Jennifer Hyman": "fashion rental (Rent the Runway)", "Jeremy Andrus": "consumer goods (Traeger)",
 "Jeremy Grantham": "asset management (GMO)", "Jim Farley": "autos (Ford)", "Jim Rowan": "autos (Volvo)",
 "John Arnold": "energy trading / philanthropy", "John Crowley": "biotech (Amicus)", "John Paul DeJoria": "consumer goods (Paul Mitchell, Patrón)",
 "Joshua Skenes": "restaurants", "Julie Rice": "fitness (SoulCycle)", "Kimbal Musk": "restaurants / food",
 "Lila Snyder": "consumer audio (Bose)", "Liz Lambert": "hotels", "Marc Rowan": "private equity (Apollo)",
 "Mark Barrocas": "appliances (SharkNinja)", "Mark Cuban": "investor / pharmacy (Cost Plus Drugs)", "Martine Rothblatt": "biotech (United Therapeutics)",
 "Matt Strauss": "media (NBCUniversal)", "Mitch Glazier": "music industry (RIAA)", "Neal Arthur": "advertising (Wieden+Kennedy)",
 "Nick Kokonas": "restaurants (Alinea Group)", "Noam Dworman": "comedy club (Comedy Cellar)", "Noubar Afeyan": "biotech (Flagship, Moderna)",
 "Peter Mallouk": "wealth management (Creative Planning)", "RJ Scaringe": "autos (Rivian)", "Rahul Purini": "media (Crunchyroll)",
 "Ray Dalio": "hedge fund (Bridgewater)", "Ricardo Semler": "industrial manufacturing (Semco)", "Rich Paul": "sports agency (Klutch)",
 "Richard Branson": "conglomerate (Virgin)", "Richard Koch": "investing / consulting", "Roger Dahle": "consumer goods (Weber)",
 "Roland Busch": "industrial (Siemens)", "Roy Jakobs": "health technology (Philips)", "Sam Reich": "media (Dropout)",
 "Sam Zell": "real estate (Equity Group)", "Sean Fitzpatrick": "legal information (LexisNexis)", "Shelli Taylor": "cinemas (Alamo Drafthouse)",
 "Shep Gordon": "talent management", "Stephen Jennings": "investing / city development (Renaissance, Tatu City)",
 "Thomas Ingenlath": "autos (Polestar)",
}
ECW_IND = {"GM": "autos", "Circle": "fintech / crypto", "Bayer": "pharma / agriculture", "Microsoft": "software", "Delta": "airline",
 "Salesforce": "software", "Time Warner": "media", "Amazon": "internet / e-commerce", "Goldman Sachs": "banking", "Walgreens": "pharmacy retail",
 "Berkshire": "conglomerate", "Northrop Grumman": "defense", "Marriott": "hotels", "American Express": "financial services",
 "Campbell": "food", "Citigroup": "banking", "Cigna": "health insurance", "Exelon": "utilities", "GE": "industrial", "Dell": "computer hardware",
 "JPMorgan": "banking", "J&J": "pharma / consumer health", "BP": "oil and gas", "BlackRock": "asset management", "Ford": "autos",
 "Merck": "pharma", "Nasdaq": "exchange", "Microsoft/Gates Fdn": "software / philanthropy", "Intel": "semiconductors",
 "Quicken Loans": "mortgage lending", "Morgan Stanley": "banking", "Chubb": "insurance", "JetBlue": "airline", "Raytheon": "defense",
 "Lockheed Martin": "defense", "Ariel": "asset management", "Occidental": "oil and gas", "CVS": "pharmacy / health",
 "Uber": "internet (ride-hailing)", "United": "airline", "DuPont": "chemicals", "HP": "computer hardware", "Boeing": "aerospace",
 "Qualcomm": "semiconductors", "CBS": "media", "Bank of America": "banking", "General Dynamics": "defense", "Caterpillar": "industrial machinery",
 "Under Armour": "apparel", "Eli Lilly": "pharma", "3M": "industrial", "IBM": "computing", "Apollo": "private equity",
 "Wells Fargo": "banking", "Google": "internet", "Blackstone": "private equity", "FedEx": "logistics", "Y Combinator": "startup accelerator",
 "ExxonMobil": "oil and gas", "BNY": "banking", "Chevron": "oil and gas"}


def industry(spk):
    if spk in INDUSTRY:
        return INDUSTRY[spk]
    if "(" in spk:
        co = spk[spk.index("(") + 1:-1]
        return f"{ECW_IND.get(co, '?')} ({co})"
    return "?"


def holm(ps):
    order = np.argsort(ps); m = len(ps); adj = np.empty(m); run = 0
    for k, i in enumerate(order):
        run = max(run, (m - k) * ps[i]); adj[i] = min(1, run)
    return adj


def bh(ps):
    order = np.argsort(ps)[::-1]; m = len(ps); adj = np.empty(m); run = 1
    for k, i in enumerate(order):
        rank = m - k; run = min(run, ps[i] * m / rank); adj[i] = run
    return adj


def main():
    table = FM.docs_table()
    docs_all = [d for d in L.load_corpora() if (d[0], d[2]) in table]
    want = set(table)
    counts = {(r["corpus"], r["doc_id"]): r for r in L.count_docs() if (r["corpus"], r["doc_id"]) in want}
    pcache = FM.parse_counts(docs_all)
    cells = defaultdict(list)
    for key, meta in table.items():
        if key in counts:
            cells[(meta["show"], meta["cls"])].append((meta["speaker"], FM.doc_counts(counts[key], pcache.get(key, Counter()))))
    mats = {k: FM.speaker_matrix(v) for k, v in cells.items()}

    # speaker list
    spk_rows = defaultdict(lambda: dict(shows=set(), docs=0, tokens=0))
    for (show, cls), rows in cells.items():
        for spk, c in rows:
            r = spk_rows[(spk, cls)]
            r["shows"].add(show); r["docs"] += 1; r["tokens"] += int(c["n"])
    sl = [dict(speaker=s, group=c, industry=industry(s), shows="/".join(sorted(v["shows"])), docs=v["docs"], tokens=v["tokens"])
          for (s, c), v in spk_rows.items()]
    sl.sort(key=lambda r: (r["group"] != "tech", "ECW" in r["shows"] and r["shows"] == "ECW", r["speaker"].lower()))
    with open(OUT / "speakers.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(sl[0])); w.writeheader(); w.writerows(sl)
    print("unmapped industries:", [r["speaker"] for r in sl if r["industry"].startswith("?")])

    rng = np.random.default_rng(11)
    res = []
    for m in FM.MEASURES:
        strata = []
        for s in FM.SHOWS + ["ECW"]:
            rt = FM.rates(mats[(s, "tech")][1], m); rn = FM.rates(mats[(s, "nontech")][1], m)
            rt, rn = rt[~np.isnan(rt)], rn[~np.isnan(rn)]
            strata.append((s, rt, rn, min(len(rt), len(rn))))
        pod = [x for x in strata if x[0] != "ECW"]
        wsum = sum(x[3] for x in pod)
        obs = sum(x[3] * (x[1].mean() - x[2].mean()) for x in pod) / wsum
        perm = np.zeros(NPERM)
        for s, rt, rn, wgt in pod:
            allv = np.concatenate([rt, rn]); nt = len(rt)
            idx = np.argsort(rng.random((NPERM, len(allv))), axis=1)
            sh = allv[idx]
            perm += wgt * (sh[:, :nt].mean(1) - sh[:, nt:].mean(1))
        perm /= wsum
        p = (1 + (np.abs(perm) >= abs(obs) - 1e-12).sum()) / (NPERM + 1)
        s, rt, rn, _ = strata[-1]
        allv = np.concatenate([rt, rn]); nt = len(rt); eobs = rt.mean() - rn.mean()
        sh = allv[np.argsort(rng.random((NPERM, len(allv))), axis=1)]
        ep = (1 + (np.abs(sh[:, :nt].mean(1) - sh[:, nt:].mean(1)) >= abs(eobs) - 1e-12).sum()) / (NPERM + 1)
        # standardized effect (pooled within-show SD)
        sds = [np.sqrt(((len(a) - 1) * a.var(ddof=1) + (len(b) - 1) * b.var(ddof=1)) / (len(a) + len(b) - 2)) for _, a, b, _ in pod]
        d = sum(x[3] * (x[1].mean() - x[2].mean()) / sd for x, sd in zip(pod, sds)) / wsum
        res.append(dict(measure=m, pooled_diff=round(obs, 2), cohens_d=round(d, 2), p_perm=p, ecw_diff=round(eobs, 2), ecw_p_perm=ep))
    ps = np.array([r["p_perm"] for r in res])
    for r, h, b in zip(res, holm(ps), bh(ps)):
        r["p_holm"], r["q_bh"] = round(float(h), 4), round(float(b), 4)
        r["p_perm"] = round(r["p_perm"], 4); r["ecw_p_perm"] = round(r["ecw_p_perm"], 4)
    with open(OUT / "significance.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(res[0])); w.writeheader(); w.writerows(res)
    for r in res:
        print(r)


if __name__ == "__main__":
    main()
