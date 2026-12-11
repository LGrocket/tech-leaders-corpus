# Tech vs non-tech leaders, compared within one format (reference corpora; descriptive)

This uses reference corpora only. The roster is unchanged. Design: `TECH_VS_NONTECH_SCOPING.md`; decisions log, 2026-12-11.

## Groups

| show (format) | tech speakers / docs / tokens | non-tech speakers / docs / tokens |
|---|---|---|
| Tim Ferriss (podcast) | 54 / 62 / 942k | 38 / 44 / 574k |
| Decoder (podcast, Patel) | 37 / 41 / 303k | 24 / 25 / 180k |
| Conversations with Tyler (podcast) | 19 / 23 / 177k | 12 / 12 / 100k |
| Lex Fridman (podcast) | 8 / 9 / 141k | 5 / 5 / 107k |
| **Economic Club of Washington (stage, Rubenstein)** | 14 / 15 / 95k | 60 / 66 / 392k |

**Who counts as what**
- **Tech:** founders, CEOs, executives and investors in software, internet, computing, semiconductors, AI, crypto or fintech. This includes the roster episodes on these shows (Altman, Amodei, Andreessen, Thiel, Moskovitz, Nadella).
- **Non-tech:** business leaders only. The borderline cases count as non-tech.

**How the contrast is computed**
- The unit is the speaker, with a bootstrap over speakers inside each show (B = 2000).
- The pooled contrast is stratified by show: each show is weighted by the speaker count of its smaller group (Ferriss 38, Decoder 24, CWT 12, Lex 5). **Ferriss therefore carries about half the pooled weight.**
- Rates are per 10k tokens.
- "Replicates" means the pooled podcast contrast and the ECW stage contrast have the same sign.

**Caveats on the groups**
- Every Ferriss tech speaker was included, because the 1.5× cap was never reached.
- Lex has only 5 non-tech speakers.
- The existing CWT tech set has 7 speakers, because Lütke was skipped in the guests corpus. With the new CWT batch added, CWT tech totals 19.

## Findings that hold in both formats (both intervals exclude 0)

| measure | pooled podcast tech − non-tech [95% CI] | ECW stage tech − non-tech [95% CI] | shows with the same sign |
|---|---|---|---|
| **hedges** | **+18.0** [11.2, 24.7] | **+14.8** [2.3, 31.3] | 4/4 |
| **limbs/torso (body)** | **−2.3** [−4.4, −0.0] | **−7.4** [−11.6, −3.1] | 3/4 (Decoder reverses) |
| **emotion words** | **−3.8** [−6.8, −0.6] | **−4.7** [−8.2, −0.7] | 3/4 (CWT reverses) |

## Podcast interval excludes 0; ECW has the same sign but its interval includes 0

| measure | pooled podcast | ECW | shows with the same sign |
|---|---|---|---|
| human / humanity | +3.6 [2.1, 5.1] | +0.9 | 4/4 |
| machine as worker (clauses) | +1.4 [0.7, 2.0] | +0.4 | 4/4 |
| female referents | −13.3 [−21.1, −6.1] | −5.6 | 4/4 |
| money | −11.9 [−21.1, −3.7] | −1.2 | 4/4 |
| past share (%) | −7.3 [−10.0, −4.6] | −2.9 | 3/4 |
| totalisers | −3.8 [−6.7, −0.8] | −2.9 | 3/4 |

## Podcast only (ECW has the opposite sign): treat as format-dependent

| measure | pooled podcast | ECW |
|---|---|---|
| "I" | −46.7 [−76.5, −14.7] (driven by Ferriss, −90) | +4.0 |
| "people" | +12.1 [5.2, 18.5] | −4.4 |
| family | −9.7 [−14.8, −4.6] | +2.3 |

## Null in both formats
- **No difference:** certainty, skin, face, touch, death, others' minds, people as objects of management.
- **ECW only:** inner body, "we" (non-tech CEOs say "we" more on stage) and anxiety.

## Key findings: tech vs non-tech leaders (DRAFT)

Every comparison is between tech and non-tech business leaders interviewed by the same host on the same show. Each number is a rate per 10k words: tech vs non-tech. **×** is the ratio of the two, and the bracket is the 95% interval on the difference.

The quotes are illustrations, picked from sentences dense in each measure's words. They are not proof. None comes from the roster.

### 1. Tech leaders hedge much more, without being any less certain
**Hedges: 59.5 vs 41.6, ×1.43** [+11.2, +24.7]. **Certainty: 41.0 vs 42.4, ×0.97** (no difference).

*Significance:* **p < .001**, survives correction (Holm .002). d = 0.72 (medium–large). Also significant on stage (p = .01).

- This is the largest and most consistent difference in the comparison.
- Tech leaders qualify their claims: *maybe, perhaps, probably, sort of, kind of, I guess*. Yet they use emphatic markers (*obviously, clearly, fundamentally*) just as often as business leaders do.
- So tech speech isn't more tentative overall. It mixes conviction with qualification, the register of forecasting and of a hypothesis to be tested.
- Business leaders state things flatly.

> **Tech:** "You always had a sort of subset of the properties that you put into the system, but maybe if we combine them with these foundation models, perhaps we can overcome that limitation." (Demis Hassabis, Google DeepMind; *Lex Fridman Podcast* #475, 2025)
>
> **Non-tech:** "Ford is the most American company in terms of the quantity of vehicles we make in the US." (Jim Farley, Ford; *Decoder*, 2025)

### 2. Tech leaders make machines the ones doing the work
**Clauses with a machine as the subject of a work verb: 1.9 vs 0.5, ×3.5** [+0.7, +2.0].

*Significance:* **p < .001**, survives correction (Holm .01). d = 0.50 (medium).

- This is the largest relative effect, though on small counts. In tech speech, "AI", "the model" or "the system" is the grammatical subject that *writes, builds, solves, replaces*.
- Business leaders mention AI too. In their sentences, though, people tend to act and machines are the instruments.
- One consequence: in tech speech, agency moves from people to systems.

> **Tech:** "They don't have to create Python code, but it's important that AI creates Python code because humans can reason, change, and accept it." (Daniel Dines, UiPath; *Decoder*, 2025)
>
> **Non-tech:** "The operators will pre-program a sequence usually fed from a numerical simulation of expecting how the fusion system will perform." (David Kirtley, Helion Energy; *Lex Fridman Podcast*, 2025)

### 3. Tech leaders talk about "humanity" in the abstract
***human / humanity / mankind*: 6.8 vs 3.2, ×2.1** [+2.1, +5.1].

*Significance:* **p < .001**, survives correction (Holm .004). d = 0.59 (medium).

- Tech leaders speak at species level: the human, humanity, human potential. Often this is set against machines, so it goes with finding 2.
- Business leaders name particular groups instead: employees, customers, guests, family.

> **Tech:** "…humanity has never had a competitive intelligence, similar to itself, but not human." (Eric Schmidt, ex-Google; *The Tim Ferriss Show*, 2021)
>
> **Non-tech:** "You should have really happy employees, which I think then leads to a greater chance you're going to have really happy customers." (Danny Meyer, Union Square Hospitality; *The Tim Ferriss Show*, 2023)

### 4. Tech leaders refer to women about half as often
**Female referents (woman, wife, mother, daughter, sister, she/her…): 12.6 vs 26.0, ×0.49** [−21.1, −6.1].

*Significance:* **p < .001**, survives correction (Holm .006). d = −0.49 (medium).

- This is the largest absolute gap among the findings.
- In business leaders' talk, mothers, wives, daughters, employees and customers come up all the time, as people in their stories.
- Tech leaders' talk contains far fewer women of any kind.
- From reading the quotes, not from a measure: when women do appear in tech talk, they seem to be colleagues as often as family. This is worth coding by hand.

> **Tech:** "She's a founder and she asked me to be on her board." (Claire Hughes Johnson, ex-Stripe; *The Tim Ferriss Show*, 2024)
>
> **Non-tech:** "She took the place of a mom and dad both, she was just great." (John Paul DeJoria, Paul Mitchell / Patrón; *The Tim Ferriss Show*, 2020)

### 5. Tech leaders mention the body less
**Limbs and torso (arm, leg, foot, back, chest, neck…): 14.6 vs 16.9, ×0.86** [−4.4, −0.0]. **Inner body (blood, bone, muscle, breath…): ×0.62** (directional).

*Significance:* **not significant on the podcasts** (p = .07, d = −0.44). Significant on stage (p = .008). Treat this finding as suggestive.

- The difference is modest and points the same way on every show, but on the podcasts it does not reach significance.
- Business leaders tell stories in which bodies act: they kick, fall, get injured, get treated.
- From reading only, this needs checking: when tech leaders use body words, the words are often dead metaphors ("neck and neck", "good bones") rather than bodies.

> **Tech:** "So Coke and Pepsi were roughly neck and neck in terms of market share for decades." (Elad Gil, investor; *The Tim Ferriss Show*, 2026)
>
> **Non-tech:** "And when I kicked my leg up, I had practiced that move, I could kick my leg and hop right out." (Barbara Corcoran, Corcoran Group; *The Tim Ferriss Show*, 2024)

### 6. Tech leaders name fewer emotions
**Emotion words (love, fear, afraid, happy, angry, proud, hurt…): 14.3 vs 18.1, ×0.79** [−6.8, −0.6].

*Significance:* **p = .02**, survives the false-discovery-rate correction (q = .04) but not the stricter Holm correction. Independently significant on stage (p = .04). d = −0.34 (small–medium).

- Business leaders name more feelings, and more of them are about other people: fear, anger and pride between people.
- From reading only: tech leaders' emotion words lean toward liking things ("I love the product").

> **Tech:** "And I love it, I'm using it daily now, but I also love the Mac still." (Jason Fried, 37signals; *The Tim Ferriss Show*, 2026)
>
> **Non-tech:** "The waiters were scared of me and the cooks were scared of me." (Eric Ripert, Le Bernardin; *The Tim Ferriss Show*, 2018)

### 7. Tech leaders look to the past less
**Past share of tensed verbs: 23.4% vs 30.7%, ×0.76** [−10.0, −4.6 points]. **Future: ×1.10** (directional).

*Significance:* **p < .001**, survives correction (Holm .002). d = −0.70 (medium–large).

- Business leaders talk in narrative: origins, childhood, how the company was built.
- Tech leaders spend less of their speech in the past tense and lean toward prediction: *will*, *going to*, *in ten years*.

> **Tech:** "…pretty much every national security issue will be tainted or controlled by AI in the future." (Eric Schmidt; *The Tim Ferriss Show*, 2021)
>
> **Non-tech:** "And so it was very interesting because I grew up in a household that was already well to do and we had everything." (Ricardo Semler, Semco; *The Tim Ferriss Show*, 2018)

### 8. Tech leaders use fewer absolutes
**Totalisers (always, never, everything, nothing): 23.8 vs 27.6, ×0.86** [−6.7, −0.8].

*Significance:* **p = .01**, survives the false-discovery-rate correction (q = .03) but not Holm. d = −0.37 (small–medium).

- Business leaders speak in maxims: "it always…", "I never…", the lessons of experience.
- Tech leaders use fewer absolutes, and when they do, the absolutes are often hedged in the same breath. This matches finding 1.

> **Tech:** "Well, I've always sort of avoided it because it's always seemed like a deeply slippery thing." (Stephen Wolfram, Wolfram Research; *The Tim Ferriss Show*, 2022)
>
> **Non-tech:** "It always takes four times as long as you think it will, and it always costs more money." (James Dyson, Dyson; *The Tim Ferriss Show*, 2021)

### Taken together
Compared with business leaders in the same seat, tech leaders:
- qualify instead of asserting maxims (findings 1 and 8);
- put machines where people would be the actors (finding 2);
- speak of "humanity" rather than of particular women, bodies and feelings (findings 3–6);
- spend less time in the past (finding 7).

For the Theweleit reading, the missing body and the missing woman are features of tech speech as such, not of individual speakers or of sexuality.

**Not counted as findings:**
- "I", "people" and family: their direction depends on the interview format.
- Money: the gap comes from investors among the non-tech guests.

## Statistical significance

**Can we say these are significant? Yes, with a test that respects the design.**
- The unit is the speaker, not the word. Words from one person aren't independent, so word-level tests (chi-square, log-likelihood) would overstate significance enormously.
- **Permutation test.** Within each show, the tech and non-tech labels are shuffled across speakers 10,000 times. Each shuffle keeps the cell sizes and recomputes the pooled difference with the same show weights.
  - p is the share of shuffles that give a difference at least as large as the real one.
  - The test asks: if being in tech made no difference, how often would a random split of these same speakers look this different?
- **Multiple comparisons.** 24 measures were tested, so about one "p < .05" is expected by chance. Two corrections are reported:
  - Holm: strict; it controls the chance of *any* false positive.
  - Benjamini–Hochberg q: it controls the *share* of false positives among the findings.
- **Effect size: Cohen's d.** The difference in standard deviations of speakers within a show. Rough guide: 0.2 is small, 0.5 medium, 0.8 large.

| finding | d | p (permutation) | Holm p | BH q | verdict |
|---|---|---|---|---|---|
| 1 hedges | +0.72 | <.001 | .002 | .001 | **significant, survives both corrections** |
| 7 past share | −0.70 | <.001 | .002 | .001 | **significant, survives both** |
| 3 human / humanity | +0.59 | <.001 | .004 | .001 | **significant, survives both** |
| 2 machine as worker | +0.50 | <.001 | .011 | .002 | **significant, survives both** |
| 4 female referents | −0.49 | <.001 | .006 | .001 | **significant, survives both** |
| 8 totalisers | −0.37 | .014 | .21 | .033 | significant under FDR only |
| 6 emotion | −0.34 | .020 | .28 | .043 | significant under FDR only (also p = .04 on stage) |
| 5 limbs / torso | −0.44 | .067 | .86 | .13 | not significant on podcasts (p = .008 on stage) |
| certainty (null) | −0.12 | .52 | 1 | .56 | no difference |

**Reading the table**
- Five findings are solid by any standard: hedging, less past, "humanity", machines as workers and fewer women.
- Emotion and totalisers hold under the usual FDR standard but not the strictest one.
- The body finding is suggestive only: clear on stage, not significant on the podcasts.
- The 95% bootstrap intervals in the findings above are slightly more liberal than the permutation test, which is why body's interval just excluded 0.

**Caveats**
- Significance here means "unlikely to be a chance split of *these* speakers". It does not mean the speakers are a random sample of all tech leaders.
- Topic is not controlled. Tech leaders are asked about technology, which may account for some of the "machine" and "humanity" effects.

Data: `reference/outputs/format_matched/significance.csv`; code: `reference/format_matched_stats.py`.

## Where the roster falls (percentile among all speakers on the same show)

| speaker (show) | hedges | limbs | emotion | human | machine work | female |
|---|---|---|---|---|---|---|
| Thiel (CWT) | 100 | 13 | 3 | 63 | 50 | 50 |
| Altman (Lex) | 92 | 42 | 83 | 50 | 92 | 42 |
| Altman (CWT) | 53 | 17 | 77 | 93 | 87 | 33 |
| Amodei (Lex) | 67 | 8 | 17 | 100 | 100 | 0 |
| Andreessen (Ferriss) | 89 | 77 | 20 | 82 | 0 | 0 |
| Andreessen (CWT) | 67 | 77 | 50 | 90 | 47 | 23 |
| Moskovitz (Ferriss) | 85 | 70 | 51 | 95 | 99 | 45 |
| Nadella (Decoder) | 28 | 58 | 47 | 68 | 63 | 87 |

**How the roster compares with other tech leaders**
- Typical:
  - Amodei and Thiel are at the tech extreme on body and emotion.
  - Altman is unusually emotional for a tech leader.
- Atypical:
  - Andreessen is body-heavy.
  - Nadella is low on hedging and high on female referents; he is the most "non-tech-like" voice on the roster.

## Limits
- Descriptive only.
- Show composition differs (Ferriss draws life stories; Decoder asks about org structure), which is why the results are stratified.
- The non-tech groups mix CEOs and investors. Lex non-tech is n = 5.
- The lexicons are DRAFT and Lucas has not pruned them.
- Data: `reference/outputs/format_matched/` (contrasts.csv, cell_sizes.csv, roster_positions.csv, docs.csv).

## Appendix: speakers

**Notes**
- Industry labels are DRAFT, assigned by me from public roles.
- Speakers marked [roster] are from the main study.
- Tokens are the speaker's own words only.
- A few people appear both on a podcast and on the ECW stage (e.g. Bezos, Schmidt, Dell). They are listed separately, because each format is analysed separately.
- Some podcast speakers appear on more than one show (e.g. Hoffman, Dalio, Rubenstein). They are one row here but count once per show in the analysis. That is why the speaker counts here (108 tech, 77 non-tech) are below the per-show sums in the Groups table.

### Podcasts: tech (108 speakers, 1,562,277 tokens)

| speaker | industry | show(s) | docs | tokens |
|---|---|---|---|---|
| Adam Bry | drones / autonomy (Skydio) | Decoder | 1 | 9,524 |
| Allan Thygesen | software (DocuSign) | Decoder | 1 | 7,384 |
| altman | AI (OpenAI) [roster] | CWT/Lex | 4 | 41,945 |
| amodei | AI (Anthropic) [roster] | Lex | 1 | 24,622 |
| andreessen | venture capital (a16z) [roster] | CWT/Ferriss | 3 | 27,568 |
| Andrew Chen | venture capital (a16z) | Ferriss | 1 | 16,249 |
| Ania Smith | internet marketplace (Taskrabbit) | Decoder | 1 | 7,042 |
| Aravind Srinivas | AI (Perplexity) | Decoder/Lex | 2 | 28,091 |
| Astro Teller | R&D lab (Google X) | Ferriss | 1 | 1,652 |
| Balaji Srinivasan | crypto / venture investing | CWT/Ferriss | 3 | 73,670 |
| Ben Horowitz | venture capital (a16z) | Ferriss | 1 | 7,847 |
| Bill Gurley | venture capital (Benchmark) | Ferriss | 2 | 32,066 |
| Bo Shao | internet / venture investing | Ferriss | 1 | 12,059 |
| Brad Feld | venture capital (Foundry) | Ferriss | 1 | 21,758 |
| Brendan Foody | AI (Mercor) | CWT | 1 | 8,068 |
| Brian Armstrong | crypto (Coinbase) | CWT/Ferriss | 2 | 24,455 |
| Brian Chesky | internet (Airbnb) | Decoder | 3 | 31,134 |
| Caterina Fake | internet (Flickr) / VC | Ferriss | 1 | 9,790 |
| Chris Best | internet media (Substack) | Decoder | 1 | 7,519 |
| Chris Dixon | venture capital (a16z crypto) | CWT | 1 | 10,337 |
| Chris Sacca | venture capital (Lowercase) | Ferriss | 1 | 28,555 |
| Chuck Robbins | networking hardware (Cisco) | Decoder | 1 | 5,937 |
| Claire Hughes Johnson | fintech (Stripe) | Ferriss | 1 | 21,466 |
| Craig Newmark | internet (Craigslist) | CWT | 1 | 5,989 |
| Cristiano Amon | semiconductors (Qualcomm) | Decoder | 1 | 6,357 |
| Cyan Banister | venture investing | Ferriss | 1 | 26,923 |
| Daniel Dines | software / automation (UiPath) | Decoder | 1 | 4,925 |
| Daniel Ek | internet (Spotify) | Ferriss | 1 | 10,935 |
| Daniel Gross | AI / venture investing | CWT | 1 | 6,125 |
| David Baszucki | gaming platform (Roblox) | Ferriss | 1 | 10,757 |
| David Heinemeier Hansson | software (37signals) | Ferriss | 2 | 39,597 |
| Demis Hassabis | AI (Google DeepMind) | Lex | 1 | 15,993 |
| Drew Houston | software (Dropbox) | Ferriss | 1 | 13,894 |
| Elad Gil | venture investing | Ferriss | 1 | 14,842 |
| Eric Schmidt | internet (Google) | CWT/Ferriss | 3 | 29,851 |
| Eric Yuan | software (Zoom) | Decoder | 1 | 6,376 |
| Eugenia Kuyda | AI (Replika) | Decoder | 1 | 8,346 |
| Ev Williams | internet (Twitter / Medium) | Ferriss | 1 | 6,457 |
| Evan Smith | AI / supply-chain software (Altana) | Decoder | 1 | 6,652 |
| Glenn Fogel | internet travel (Booking) | Decoder | 1 | 9,772 |
| Harley Finkelstein | e-commerce software (Shopify) | Ferriss | 1 | 17,898 |
| Ivan Zhao | software (Notion) | Decoder | 1 | 5,764 |
| Jack Clark | AI (Anthropic) | CWT | 1 | 7,887 |
| Jason Calacanis | angel investing / internet media | Ferriss | 1 | 21,252 |
| Jason Citron | internet (Discord) | Decoder | 1 | 7,139 |
| Jason Fried | software (37signals) | Ferriss | 2 | 34,693 |
| Jay Graber | social media (Bluesky) | Decoder | 1 | 9,286 |
| Jeff Bezos | internet / e-commerce (Amazon) | Lex | 1 | 16,424 |
| Jensen Huang | semiconductors (Nvidia) | Lex | 1 | 17,833 |
| Jimmy Wales | internet (Wikipedia) | CWT/Ferriss | 2 | 25,107 |
| Joe Gebbia | internet (Airbnb) | Ferriss | 1 | 23,498 |
| John Doerr | venture capital (Kleiner Perkins) | Ferriss | 1 | 6,240 |
| John Hanke | gaming / AR (Niantic) | Decoder | 1 | 8,069 |
| Justin McLeod | internet dating (Hinge) | Decoder | 1 | 7,243 |
| Katie Haun | venture capital (crypto) | Ferriss | 1 | 16,594 |
| Kevin Ryan | internet (MongoDB, Gilt) / AlleyCorp | Ferriss | 1 | 9,762 |
| Kevin Systrom | internet (Instagram) | Ferriss | 1 | 10,984 |
| Luis von Ahn | edtech (Duolingo) | Ferriss | 1 | 16,731 |
| Marc Randolph | internet (Netflix) | Ferriss | 1 | 13,998 |
| Mark Zuckerberg | internet (Meta) | Ferriss/Lex | 2 | 22,654 |
| Matt Garman | cloud (AWS) | Decoder | 1 | 9,612 |
| Matt Mullenweg | software (Automattic / WordPress) | Ferriss | 3 | 34,941 |
| Matthew Prince | internet infrastructure (Cloudflare) | Decoder | 1 | 10,592 |
| Max Levchin | fintech (PayPal, Affirm) | Ferriss | 1 | 16,813 |
| Melanie Perkins | software (Canva) | Decoder | 1 | 7,251 |
| Michael Dell | computer hardware (Dell) | Ferriss | 1 | 4,809 |
| Michael Moritz | venture capital (Sequoia) | CWT | 1 | 5,308 |
| Michael Truell | AI coding (Cursor) | Decoder | 1 | 7,465 |
| Mike Cannon-Brookes | software (Atlassian) | Decoder | 1 | 10,654 |
| Mike Maples | venture capital (Floodgate) | Ferriss | 1 | 11,265 |
| Mike Novogratz | crypto (Galaxy Digital) | Ferriss | 1 | 11,857 |
| moskovitz | software (Asana) [roster] | Ferriss | 1 | 13,645 |
| Moxie Marlinspike | encrypted messaging (Signal) | CWT | 1 | 4,975 |
| Mustafa Suleyman | AI (Microsoft AI) | Decoder | 1 | 7,756 |
| nadella | software (Microsoft) [roster] | Decoder | 2 | 6,469 |
| Naval Ravikant | venture investing (AngelList) | Ferriss | 1 | 19,270 |
| Oliver Cameron | AI / self-driving (Odyssey) | Decoder | 1 | 6,037 |
| Oliver Kharraz | health-tech platform (Zocdoc) | Decoder | 1 | 6,827 |
| Pablos Holman | inventor / deep-tech VC | Ferriss | 1 | 18,741 |
| Patrick Collison | fintech (Stripe) | CWT | 1 | 3,134 |
| Paul Graham | startup accelerator (Y Combinator) | CWT | 1 | 7,607 |
| Pierpaolo Barbieri | fintech (Ualá) | CWT | 1 | 8,809 |
| Prashanth Chandrasekar | software (Stack Overflow) | Decoder | 1 | 7,489 |
| Rana el Kaliouby | AI (Affectiva) | Ferriss | 1 | 8,733 |
| Rania Succar | software (Intuit Mailchimp) | Decoder | 1 | 8,227 |
| Reed Hastings | internet (Netflix) | Ferriss | 1 | 6,211 |
| Reid Hoffman | internet (LinkedIn) / VC | CWT/Ferriss | 3 | 21,286 |
| Rene Haas | semiconductors (Arm) | Decoder | 1 | 6,710 |
| Rich Barton | internet (Zillow, Expedia) | Ferriss | 1 | 19,116 |
| Richard Robinson | AI legal software (Robin AI) | Decoder | 1 | 5,381 |
| Roelof Botha | venture capital (Sequoia) | Ferriss | 1 | 16,497 |
| Ruben Harris | edtech (Career Karma) | Decoder | 1 | 7,402 |
| Ryan Petersen | logistics software (Flexport) | Decoder | 1 | 9,526 |
| Sam Corcos | health-tech (Levels) | Ferriss | 1 | 22,836 |
| Sami Inkinen | internet (Trulia) / health-tech (Virta) | Ferriss | 1 | 15,775 |
| Sasan Goodarzi | software (Intuit) | Decoder | 1 | 6,317 |
| Scott Belsky | software (Adobe / Behance) | Ferriss | 1 | 14,814 |
| Stephen Wolfram | software (Wolfram Research) | Ferriss | 1 | 14,296 |
| Steve Jurvetson | venture capital (DFJ / Future Ventures) | Ferriss | 1 | 28,252 |
| Sundar Pichai | internet (Google) | Decoder/Lex | 3 | 18,970 |
| thiel | venture capital (Founders Fund) [roster] | CWT | 2 | 19,331 |
| Tim Cadogan | internet (GoFundMe) | Decoder | 1 | 8,133 |
| Tim O'Reilly | tech publishing (O'Reilly Media) | Ferriss | 1 | 18,401 |
| Tobi Lütke | e-commerce software (Shopify) | Ferriss | 1 | 12,659 |
| Tony Fadell | hardware (iPod, Nest) | Ferriss | 2 | 28,702 |
| Vitalik Buterin | crypto (Ethereum) | CWT | 1 | 7,040 |
| Vlad Tenev | fintech (Robinhood) | Decoder | 1 | 7,461 |
| Whitney Wolfe Herd | internet dating (Bumble) | Ferriss | 1 | 7,290 |

### Podcasts: non-tech (77 speakers, 960,710 tokens)

| speaker | industry | show(s) | docs | tokens |
|---|---|---|---|---|
| Alex Lintner | credit data (Experian) | Decoder | 1 | 7,735 |
| Almar Latour | news media (Dow Jones) | Decoder | 1 | 6,529 |
| Amy Lanzi | advertising (Digitas) | Decoder | 1 | 5,776 |
| Arianna Huffington | media / wellness (HuffPost, Thrive) | Ferriss | 1 | 7,674 |
| Aryeh Bourkoff | investment banking (LionTree) | Ferriss | 1 | 13,381 |
| Barbara Corcoran | real estate (Corcoran Group) | Ferriss | 1 | 12,468 |
| Bill Ackman | hedge fund (Pershing Square) | Lex | 1 | 31,833 |
| Bill Rasmussen | sports media (ESPN) | Ferriss | 2 | 15,234 |
| Blake Mycoskie | consumer goods (TOMS) | Ferriss | 3 | 27,970 |
| Blake Scholl | aerospace (Boom Supersonic) | CWT | 1 | 6,004 |
| Bob Iger | entertainment (Disney) | Ferriss | 1 | 8,891 |
| Bozoma Saint John | marketing | Ferriss | 1 | 11,114 |
| Brian Grazer | film production | Ferriss | 1 | 11,507 |
| Chase Koch | industrial conglomerate (Koch) | CWT | 1 | 8,480 |
| Chatri Sityodtong | sports media (ONE Championship) | Ferriss | 1 | 21,286 |
| Chip Conley | hospitality (Joie de Vivre) | Ferriss | 1 | 15,547 |
| Chip Wilson | apparel (Lululemon) | Ferriss | 1 | 13,135 |
| Chris Cocks | toys and games (Hasbro) | Decoder | 1 | 8,856 |
| Christian Meunier | autos (Jeep) | Decoder | 1 | 8,513 |
| Cindy Eckert | pharma (Sprout) | Ferriss | 1 | 13,780 |
| Cliff Asness | hedge fund (AQR) | CWT | 1 | 12,771 |
| Danny Meyer | restaurants (Union Square Hospitality) | Ferriss | 1 | 15,525 |
| David Kirtley | fusion energy (Helion) | Lex | 1 | 22,874 |
| David Maisel | film (Marvel Studios) | Ferriss | 1 | 19,576 |
| David Rubenstein | private equity (Carlyle) | CWT/Ferriss | 2 | 26,871 |
| Ed Thorp | hedge fund | Ferriss | 1 | 12,135 |
| Eric Ripert | restaurants (Le Bernardin) | Ferriss | 1 | 9,314 |
| Ethan Brown | food (Beyond Meat) | Decoder | 1 | 5,642 |
| Frank Blake | retail (Home Depot) | Ferriss | 1 | 11,247 |
| Gary Keller | real estate (Keller Williams) | Ferriss | 1 | 14,401 |
| Gaurav Kapadia | investment firm (XN) | CWT | 1 | 8,322 |
| Guy Laliberté | entertainment (Cirque du Soleil) | Ferriss | 1 | 19,146 |
| Howard Marks | investment firm (Oaktree) | Ferriss | 2 | 18,370 |
| Ivanka Trump | real estate / fashion | Lex | 1 | 19,838 |
| Jacqueline Novogratz | impact investing (Acumen) | Ferriss | 1 | 11,618 |
| James Dyson | appliances (Dyson) | Ferriss | 1 | 11,499 |
| Jennifer Hyman | fashion rental (Rent the Runway) | Decoder | 1 | 7,520 |
| Jeremy Andrus | consumer goods (Traeger) | Decoder | 1 | 7,979 |
| Jeremy Grantham | asset management (GMO) | CWT | 1 | 5,360 |
| Jim Farley | autos (Ford) | Decoder | 1 | 6,719 |
| Jim Rowan | autos (Volvo) | Decoder | 1 | 8,720 |
| John Arnold | energy trading / philanthropy | CWT | 1 | 8,543 |
| John Crowley | biotech (Amicus) | Ferriss | 1 | 16,232 |
| John Paul DeJoria | consumer goods (Paul Mitchell, Patrón) | Ferriss | 1 | 15,221 |
| Joshua Skenes | restaurants | Ferriss | 1 | 10,195 |
| Julie Rice | fitness (SoulCycle) | Ferriss | 1 | 13,936 |
| Kimbal Musk | restaurants / food | Lex | 1 | 14,146 |
| Lila Snyder | consumer audio (Bose) | Decoder | 1 | 7,188 |
| Liz Lambert | hotels | Ferriss | 1 | 13,119 |
| Marc Rowan | private equity (Apollo) | CWT | 1 | 8,105 |
| Mark Barrocas | appliances (SharkNinja) | Decoder | 1 | 9,663 |
| Mark Cuban | investor / pharmacy (Cost Plus Drugs) | Lex | 1 | 18,300 |
| Martine Rothblatt | biotech (United Therapeutics) | Ferriss | 1 | 12,241 |
| Matt Strauss | media (NBCUniversal) | Decoder | 1 | 8,101 |
| Mitch Glazier | music industry (RIAA) | Decoder | 1 | 7,629 |
| Neal Arthur | advertising (Wieden+Kennedy) | Decoder | 1 | 6,143 |
| Nick Kokonas | restaurants (Alinea Group) | Ferriss | 2 | 35,409 |
| Noam Dworman | comedy club (Comedy Cellar) | CWT | 1 | 8,764 |
| Noubar Afeyan | biotech (Flagship, Moderna) | CWT | 1 | 7,843 |
| Peter Mallouk | wealth management (Creative Planning) | Ferriss | 1 | 14,917 |
| Rahul Purini | media (Crunchyroll) | Decoder | 1 | 7,152 |
| Ray Dalio | hedge fund (Bridgewater) | CWT/Ferriss | 2 | 20,083 |
| Ricardo Semler | industrial manufacturing (Semco) | Ferriss | 1 | 17,017 |
| Rich Paul | sports agency (Klutch) | Ferriss | 1 | 7,879 |
| Richard Branson | conglomerate (Virgin) | Ferriss | 1 | 8,437 |
| Richard Koch | investing / consulting | Ferriss | 2 | 39,591 |
| RJ Scaringe | autos (Rivian) | Decoder | 1 | 8,958 |
| Roger Dahle | consumer goods (Weber) | Decoder | 1 | 8,111 |
| Roland Busch | industrial (Siemens) | Decoder | 1 | 7,244 |
| Roy Jakobs | health technology (Philips) | Decoder | 1 | 9,052 |
| Sam Reich | media (Dropout) | Decoder | 1 | 5,238 |
| Sam Zell | real estate (Equity Group) | Ferriss | 1 | 14,869 |
| Sean Fitzpatrick | legal information (LexisNexis) | Decoder | 1 | 5,216 |
| Shelli Taylor | cinemas (Alamo Drafthouse) | Decoder | 1 | 4,600 |
| Shep Gordon | talent management | Ferriss | 1 | 11,445 |
| Stephen Jennings | investing / city development (Renaissance, Tatu City) | CWT | 1 | 7,050 |
| Thomas Ingenlath | autos (Polestar) | Decoder | 2 | 11,913 |

### ECW stage: tech (14 speakers, 95,042 tokens)

| speaker | industry | show(s) | docs | tokens |
|---|---|---|---|---|
| Allaire (Circle) | fintech / crypto (Circle) | ECW | 1 | 6,152 |
| Ballmer (Microsoft) | software (Microsoft) | ECW | 1 | 6,030 |
| Benioff (Salesforce) | software (Salesforce) | ECW | 1 | 6,315 |
| Bezos (Amazon) | internet / e-commerce (Amazon) | ECW | 1 | 10,975 |
| Dell (Dell) | computer hardware (Dell) | ECW | 1 | 3,958 |
| Gates (Microsoft/Gates Fdn) | software / philanthropy (Microsoft/Gates Fdn) | ECW | 2 | 13,459 |
| Gelsinger (Intel) | semiconductors (Intel) | ECW | 1 | 7,521 |
| Khosrowshahi (Uber) | internet (ride-hailing) (Uber) | ECW | 1 | 6,526 |
| Lores (HP) | computer hardware (HP) | ECW | 1 | 5,145 |
| Mollenkopf (Qualcomm) | semiconductors (Qualcomm) | ECW | 1 | 5,594 |
| Otellini (Intel) | semiconductors (Intel) | ECW | 1 | 2,432 |
| Rometty (IBM) | computing (IBM) | ECW | 1 | 6,279 |
| Schmidt (Google) | internet (Google) | ECW | 1 | 8,243 |
| Tan (Y Combinator) | startup accelerator (Y Combinator) | ECW | 1 | 6,413 |

### ECW stage: non-tech (60 speakers, 391,968 tokens)

| speaker | industry | show(s) | docs | tokens |
|---|---|---|---|---|
| Akerson (GM) | autos (GM) | ECW | 1 | 5,968 |
| Anderson (Bayer) | pharma / agriculture (Bayer) | ECW | 1 | 4,546 |
| Barra (GM) | autos (GM) | ECW | 2 | 10,488 |
| Bastian (Delta) | airline (Delta) | ECW | 2 | 15,479 |
| Bewkes (Time Warner) | media (Time Warner) | ECW | 1 | 5,899 |
| Blankfein (Goldman Sachs) | banking (Goldman Sachs) | ECW | 1 | 5,862 |
| Brewer (Walgreens) | pharmacy retail (Walgreens) | ECW | 1 | 5,188 |
| Buffett (Berkshire) | conglomerate (Berkshire) | ECW | 1 | 5,809 |
| Bush (Northrop Grumman) | defense (Northrop Grumman) | ECW | 1 | 5,089 |
| Capuano (Marriott) | hotels (Marriott) | ECW | 1 | 5,368 |
| Chenault (American Express) | financial services (American Express) | ECW | 1 | 5,056 |
| Clouse (Campbell) | food (Campbell) | ECW | 1 | 7,068 |
| Corbat (Citigroup) | banking (Citigroup) | ECW | 1 | 4,147 |
| Cordani (Cigna) | health insurance (Cigna) | ECW | 1 | 7,481 |
| Crane (Exelon) | utilities (Exelon) | ECW | 1 | 4,098 |
| Culp (GE) | industrial (GE) | ECW | 1 | 4,809 |
| Dimon (JPMorgan) | banking (JPMorgan) | ECW | 1 | 9,333 |
| Duato (J&J) | pharma / consumer health (J&J) | ECW | 1 | 5,269 |
| Dudley (BP) | oil and gas (BP) | ECW | 1 | 3,807 |
| Fink (BlackRock) | asset management (BlackRock) | ECW | 1 | 5,957 |
| Ford (Ford) | autos (Ford) | ECW | 1 | 5,368 |
| Fraser (Citigroup) | banking (Citigroup) | ECW | 1 | 6,454 |
| Frazier (Merck) | pharma (Merck) | ECW | 1 | 5,864 |
| Friedman (Nasdaq) | exchange (Nasdaq) | ECW | 2 | 10,810 |
| Gilbert (Quicken Loans) | mortgage lending (Quicken Loans) | ECW | 1 | 7,708 |
| Gorman (Morgan Stanley) | banking (Morgan Stanley) | ECW | 1 | 6,177 |
| Gorsky (J&J) | pharma / consumer health (J&J) | ECW | 1 | 6,638 |
| Greenberg (Chubb) | insurance (Chubb) | ECW | 1 | 3,605 |
| Hayes (JetBlue) | airline (JetBlue) | ECW | 1 | 4,773 |
| Hayes (Raytheon) | defense (Raytheon) | ECW | 1 | 7,026 |
| Hewson (Lockheed Martin) | defense (Lockheed Martin) | ECW | 1 | 6,028 |
| Hobson (Ariel) | asset management (Ariel) | ECW | 1 | 7,509 |
| Hollub (Occidental) | oil and gas (Occidental) | ECW | 1 | 7,725 |
| Immelt (GE) | industrial (GE) | ECW | 2 | 9,380 |
| Joyner (CVS) | pharmacy / health (CVS) | ECW | 1 | 5,502 |
| Kirby (United) | airline (United) | ECW | 1 | 7,702 |
| Kullman (DuPont) | chemicals (DuPont) | ECW | 1 | 5,646 |
| Looney (BP) | oil and gas (BP) | ECW | 1 | 5,860 |
| Marriott (Marriott) | hotels (Marriott) | ECW | 1 | 4,933 |
| Mcnerney (Boeing) | aerospace (Boeing) | ECW | 1 | 4,976 |
| Merlo (CVS) | pharmacy / health (CVS) | ECW | 1 | 5,566 |
| Moonves (CBS) | media (CBS) | ECW | 1 | 5,736 |
| Moynihan (Bank of America) | banking (Bank of America) | ECW | 2 | 16,967 |
| Muilenburg (Boeing) | aerospace (Boeing) | ECW | 1 | 6,859 |
| Munoz (United) | airline (United) | ECW | 1 | 7,850 |
| Novakovic (General Dynamics) | defense (General Dynamics) | ECW | 1 | 3,637 |
| Oberhelman (Caterpillar) | industrial machinery (Caterpillar) | ECW | 1 | 4,726 |
| Plank (Under Armour) | apparel (Under Armour) | ECW | 1 | 7,360 |
| Ricks (Eli Lilly) | pharma (Eli Lilly) | ECW | 1 | 6,853 |
| Roman (3M) | industrial (3M) | ECW | 1 | 6,649 |
| Rowan (Apollo) | private equity (Apollo) | ECW | 1 | 5,804 |
| Scharf (Wells Fargo) | banking (Wells Fargo) | ECW | 1 | 8,449 |
| Schwarzman (Blackstone) | private equity (Blackstone) | ECW | 1 | 7,822 |
| Smith (FedEx) | logistics (FedEx) | ECW | 1 | 3,950 |
| Solomon (Goldman Sachs) | banking (Goldman Sachs) | ECW | 1 | 7,306 |
| Subramaniam (FedEx) | logistics (FedEx) | ECW | 1 | 6,859 |
| Tillerson (ExxonMobil) | oil and gas (ExxonMobil) | ECW | 2 | 8,292 |
| Vince (BNY) | banking (BNY) | ECW | 1 | 5,276 |
| Warden (Northrop Grumman) | defense (Northrop Grumman) | ECW | 1 | 4,538 |
| Watson (Chevron) | oil and gas (Chevron) | ECW | 1 | 5,064 |

