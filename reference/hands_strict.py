"""Stricter 'hands' measure (EXPLORATORY): regex count of hand/hands minus a broad idiom list, plus possessive
hands (my/your/his/her/their/our hands) as the most body-literal subset. Rates per 10k whitespace tokens."""
import re, sys
from collections import defaultdict
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from leaders_vs_reference import load_corpora, LEADERS
IDIOM = re.compile(r"\b(on (the )?(one|other) hand|hand in hand|first[- ]?hand|hands?[- ]on|all[- ]hands|"
                   r"hand(ed|s|ing)? (it |them |this |that )?(over|off|out|down|back)|on hand|at hand|upper hand|out of hand|"
                   r"show of hands|in (good|the|our|their|your|his|her|my) hands of|(in|into|out of) the hands|lend a hand|"
                   r"hands down|heavy[- ]hand(ed)?|second[- ]?hand|free hand|hand[- ]?(picked|written|waving|wave|held|made|crafted)|"
                   r"by hand|raise[sd]? (your|their|my|his|her|our)? ?hands?|sleight of hand|tip (my|our|their) hand|"
                   r"(can|could|should|will|to|just|would) hand)\b", re.I)
HAND = re.compile(r"\bhands?\b", re.I)
POSS = re.compile(r"\b(my|your|his|her|their|our) (own )?(two )?hands?\b", re.I)
agg = defaultdict(lambda: [0, 0, 0])
for corpus, spk, _, text in load_corpora():
    key = spk if corpus == "tech_leaders" else corpus
    n = len(text.split())
    idiom_spans = [m.span() for m in IDIOM.finditer(text)]
    inside = lambda p: any(a <= p < b for a, b in idiom_spans)
    lit = sum(1 for m in HAND.finditer(text) if not inside(m.start()))
    poss = sum(1 for m in POSS.finditer(text) if not inside(m.start()))
    for k in (key, "ALL_LEADERS" if corpus == "tech_leaders" else None):
        if k:
            a = agg[k]; a[0] += n; a[1] += lit; a[2] += poss
print(f"{'corpus':18s} {'tokens':>9s} hands/10k possessive/10k")
for k, (n, lit, poss) in sorted(agg.items(), key=lambda x: (x[0] in LEADERS, x[0])):
    print(f"{k:18s} {n:9d} {1e4*lit/n:8.2f} {1e4*poss/n:8.2f}")
