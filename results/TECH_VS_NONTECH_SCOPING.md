# Tech vs non-tech leaders within one format: supply scoping (DRAFT, 2026-12-11)

Plan step 1 (read-only scoping). Nothing has been added to the corpus yet. Candidate pages were fetched once into a scratch folder to estimate length. Robots.txt was respected, with 2 s between requests.

Rule: "non-tech leader" means a **business leader** (founder, CEO, executive or investor) outside software/internet/computing/semis/AI/crypto/fintech. No politicians or officials.

## Same three shows

| Show | Non-tech business leaders with published transcripts | Est. words (whole page incl. host) | Notes |
|---|---|---|---|
| Conversations with Tyler | Chase Koch (Koch Industries), Marc Rowan (Apollo), Jeremy Grantham (GMO), John Arnold (energy trader / Arnold Ventures), Noubar Afeyan (Flagship / Moderna), Gaurav Kapadia (XN), Stephen Jennings (Renaissance Capital / Tatu City), Noam Dworman (Comedy Cellar; small business, flag) | 7–11k each, ~77k | New |
| Conversations with Tyler | Ray Dalio, David Rubenstein, Cliff Asness | already in `reference/` (investor stratum) | Reclassify as non-tech |
| Lex Fridman | Bill Ackman | already in `reference/` | Reclassify as non-tech |
| Lex Fridman | Kimbal Musk (restaurants/food; much Tesla/SpaceX talk, flag) | ~18k | New |
| Lex Fridman: **ambiguous** | Mark Cuban (tech origins; now drugs/sports), Ivanka Trump (real estate/fashion, but a political figure), David Kirtley (Helion fusion: energy or deep tech?) | 24–29k each | Lucas to decide |
| Lex Fridman: **excluded** | Jared Kushner (episode is Middle East politics); Schwarzman, Bourla, Dalio (Lex), Tull, Wade (no transcript, 404) | n/a | n/a |
| Conversations with Tyler: **excluded** | Vaughn Smith (episode is about his polyglotism, not business) | n/a | n/a |
| Conversations with Tyler: ambiguous | Blake Scholl (Boom Supersonic: aerospace or tech?) | ~7k | Lucas to decide |
| Dwarkesh | none | n/a | Dwarkesh hosts almost no non-tech business leaders |

**Clean total:** 13 speakers, about 100k guest words. **With the ambiguous cases:** 17 speakers, about 160k. Both are below the target (≥15 speakers, ≥250k words).

**Two problems beyond size:**
1. **Finance-heavy.** 9 of the 13 are financiers. "Tech vs non-tech" would partly become "tech vs finance".
2. **Host imbalance.** Most non-tech leaders are on CWT, while the tech side is spread across Lex, Dwarkesh and CWT.

## The fix inside these shows: CWT alone as a within-show comparison
CWT has about 22 tech business leaders against 11 non-tech ones, with one host and one format. Tech side: Altman ×2, Thiel ×2, Andreessen ×2 (roster); Collison, Armstrong, Lütke, Hoffman ×2, Graham, Moritz, Srinivasan, Gross, Schmidt, Baszucki, Dixon, Jack Clark, Foody, Newmark, Wales, Buterin, Barbieri, Marlinspike. This is the cleanest comparison available: Cowen holds interviewer, show and format constant.

## Extension: matched shows (scoped 2026-12-11)

Lucas, 2026-12-11: all borderline cases count as **non-tech** (Cuban, Ivanka Trump, Kirtley, Scholl, Kimbal Musk, Dworman).

Candidate list (non-tech side, with URLs): `analysis/annotation/tech_vs_nontech_candidates_DRAFT.csv` (89 episodes, about 79 distinct speakers).

| Show | Non-tech business leaders | Tech leaders available | Transcript / turns | Guest words per episode | Roster on show |
|---|---|---|---|---|---|
| **The Tim Ferriss Show** | 38 speakers / 44 episodes (Iger, Blake, Meyer, Dalio, Marks, Zell, Branson, Wilson, Laliberté, Corcoran…) | about 45 (Houston, Hastings, Systrom, Chesky, Gurley, Doerr, Levchin, Lütke, Zuckerberg…) | Full transcripts on tim.blog with name labels ("Tim Ferriss:" / guest); roster parser exists | about 10–14k | Andreessen, Moskovitz |
| **Decoder (The Verge)** | 26 speakers / 28 episodes (Farley ×2, Barra, Källenius, Busch, media heads (NBCU, Dow Jones), Hasbro, SharkNinja…) | 60+ CEOs (Pichai, Zuckerberg, Chesky, Lisa Su, Garman…) | Free full transcripts; host turns in bold, so turns can be recovered (roster `boldqa` parser) | about 6–8k | Nadella ×2 |
| Conversations with Tyler | 12 (above) | about 22 | Labelled; parser exists | about 6.5k | Altman, Thiel, Andreessen |
| Lex Fridman | 5 (above) | about 25 | Labelled; parser exists | 12–25k | Altman, Amodei, Andreessen |
| Freakonomics Radio / People I (Mostly) Admire | not scoped | n/a | **Blocked**: HTTP 429 twice; stopped, not worked around | n/a | Nadella ×2 |
| Uncommon Knowledge | not scoped | n/a | Guests are mostly scholars and politicians, so likely few business leaders | n/a | Thiel ×6, Andreessen |

**Supply is now ample:** about 79 non-tech business leaders against well over 100 tech leaders, across four shows. It is also more balanced by industry: autos, media, consumer goods, hospitality and retail, not just finance.

**A useful property of Decoder:** Patel steers every guest toward the same questions (org chart, decisions, AI, platforms). Non-tech CEOs end up talking about tech topics, which helps separate how tech leaders speak from what they talk about.

**Cross-format bonus:** Mary Barra is on both Decoder and the Economic Club stage.

## Proposed design (for approval)
- **Strata:** Ferriss, Decoder, CWT, Lex. A show counts only if it has both kinds of guest, so Dwarkesh drops out.
- **Contrasts:** tech vs non-tech leaders within each show, pooled with show as the stratum. Bootstrap over speakers.
- **Sampling:** take all non-tech candidates. Per show, sample tech leaders at random (fixed seed) up to about 1.5× the non-tech count, plus every roster episode on that show.
- **Replication:** the Economic Club stage events (one interviewer).
- **Roster speakers in the primary comparison:** Altman, Amodei, Thiel, Andreessen, Nadella, Moskovitz. Still out: Cook, Rabois, Sacks, Hughes.
- **Rules:** the same build rules as before. Published transcripts only, polite fetching, verbatim check of 6 passages per document, and first/last-turn diarization checks.
