# Three Theweleit tests: deflection, flood agency, female referents (EXPLORATORY)

Script: `analysis/theweleit_tests.py`. Tables are in `analysis/outputs/theweleit/`. Reading packets with empty LUCAS columns:
- `analysis/annotation/deflection_packet_DRAFT.csv`: every leader exchange where the question touches body, death, family, sex/love or emotion.
- `analysis/annotation/flood_packet_DRAFT.csv`: every flood/wave/flow word.
- `analysis/annotation/female_packet_DRAFT.csv`: every female referent.

**Baselines:**
- same-show guests (tech-CEO, tech-topic and non-tech)
- Economic Club of Washington (ECW) CEOs (interviewer Rubenstein)

**Headline: none of the three separates the leaders from comparable speakers, and none splits gay from comparison.** The packets are worth reading for their content. As measurements, all three mostly show venue effects.

## 1. Deflection: do they take up intimate questions?

**Unit.** One exchange: an interviewer turn followed by the speaker's answer. The question's topic is read from the last 40 words of the interviewer turn.

**Measures.**
- *Uptake*: the first 150 words of the answer use a word from the question's category.
- *Self-uptake*: one sentence holds both "I/me/my" and a category word.

Pooled intimate questions (body, death, family, sex/love, emotion):

| corpus | intimate questions | uptake | self-uptake |
|---|---|---|---|
| leaders (per speaker range) | 18–165 | 0.12 (Thiel) – 0.44 (Rabois) | 0.06 (Sacks) – 0.37 (Rabois) |
| tech-CEO podcast guests | 110 | 0.14 [0.07–0.20] | 0.10 |
| tech-topic guests | 169 | 0.17 [0.11–0.22] | 0.11 |
| non-tech guests | 825 | 0.28 [0.25–0.31] | 0.14 |
| ECW tech CEOs | 96 | 0.37 [0.27–0.46] | 0.24 |
| ECW non-tech CEOs | 430 | 0.35 [0.31–0.40] | 0.24 |

**The leaders take up intimate questions about as often as other tech-podcast guests.** The variation across the table is driven by the interviewer.
- Rubenstein asks CEOs straight biographical questions ("tell me about your mother"), and they answer in kind.
- Podcast hosts ask abstract questions.

**Death is the only category where the leaders look low:**
- leaders, all venues: 0.11 (55 questions); on Lex/CWT/Dwarkesh: 0 of 8
- reference corpora: 0.14–0.33

The numbers are small, and metaphors still trigger the category ("dead end", "kill switch"). Use this for reading, not as a finding.

**Group split.** Mean uptake is 0.24 for the gay group and 0.24 for the comparison group.

**Worth reading in the packet** (quoted briefly):
- **Thiel**, asked at what age he will die: "It depends a lot on what we do about this stuff. Again, it's not as though the future exists on its own…" Death becomes a project.
- **Altman**, on the "death" of OpenAI in the board crisis: "And I was excited for the new thing."
- **Thiel**, asked whether he would prefer the human race to endure: "I don't know. I, I would, I would."
- **Cook**, asked whether Jobs taught him about dying: "He did… That was a very difficult period…" Uptake without the word.

The packet holds 400+ exchanges. A code for *how* the answer leaves the topic (future, firm, abstraction, joke, refusal) would be the real deflection measure. That is hand-coding.

## 2. Flood agency: who or what is the flood?

| corpus | flood words per 10k | threat stance |
|---|---|---|
| leaders | 1.29 | 14% |
| tech-CEO podcast guests | 0.66 | 0% |
| tech-topic guests | 2.61 | 6% |
| non-tech guests | 2.40 | 33% |
| ECW tech CEOs | 1.51 | 14% |
| ECW non-tech CEOs | 1.05 | 13% (70% are "cash flow" / capital) |

The automatic content coding is weak: 59% of leader hits come out as "other". All 87 leader hits are in the packet. Here is what I read in them:

- **The flood is what the leaders produce and sell**, not a mass that threatens them:
  - "flood of capability" (Altman)
  - "tidal wave of people coming into Codex" (Altman). That is users, the only crowd-as-flood.
  - "new wave of Internet start-ups" (Andreessen)
  - "markets exploding"
  - "the models are really starting to explode in terms of the economy" (Amodei)
  - "rising tide will lift all the boats"
- **People are almost never the flood.** The exceptions are "the flow of young talented people" and immigration "flow" (both Andreessen) and Altman's users above. Theweleit's red flood of the masses does not appear.
- **When the flood threatens, it is either technology or internal communication:**
  - "this robotics wave comes crashing in" (Altman)
  - "It's as if this tsunami is coming at us" (Amodei, on AI)
  - "drowning in messages", "this explosion of Slack" (Altman)
  - the signal "drowned out in the noise" (Amodei)
- **"Flow" turns positive as a work state:**
  - "get into flow", "flow state", "where flow happens and where progress happens" (Moskovitz)
  - "happy flow state" (Altman)
  - One bodily flow: Moskovitz, "your body … constricting your oxygen flow in your lower back."
  - This is desire coded as productivity, close to *Anti-Oedipus*'s capitalist coding of flows.

**Reading.** If Theweleit's soldier fears the flood, these speakers own it, sell it, or ride it. The only floods they fear come from their own products (robots, AI) or their own organisations (messages). That inversion is the Theweleitian point, and it is qualitative. The reference corpora are too thin in flood words to test it statistically.

## 3. Female referents

| corpus | female share of gendered referents | female per 10k | women as subject | men as subject |
|---|---|---|---|---|
| leaders | 0.11 | 4.1 | 0.59 | 0.66 |
| tech-CEO podcast guests | 0.09 | 2.3 | 0.45 | 0.74 |
| tech-topic guests | 0.04 | 1.0 | 0.44 | 0.70 |
| non-tech guests | 0.15 | 23.7 | 0.50 | 0.64 |
| ECW tech CEOs | 0.24 | 17.4 | 0.54 | 0.64 |
| ECW non-tech CEOs | 0.28 | 20.6 | 0.57 | 0.66 |

**The leaders refer to women more than other tech-podcast guests do, and less than everyone else.** Where women appear, they are grammatical subjects about as often as elsewhere. There is no special loss of agency.

**The spread is by speaker, not by group:**
- **Nadella** (0.33 female share) and **Moskovitz** (0.31) talk about their wives ("my wife": 12 and 6).
- **Amodei** (0.03), **Andreessen** (0.05), **Rabois** (0.06) and **Sacks** (0.07) barely mention women.

**Do not read female-referent counts as a gay/comparison measure.** A spouse is a female referent for some speakers and a male referent for others, so the group comparison is confounded by marriage.

What is comparable is **mention of one's own partner**:

| speaker | partner mentions |
|---|---|
| Nadella | "my wife" 12 |
| Hughes | "my husband" 7 |
| Moskovitz | "my wife" 6, "my girlfriend" 2 |
| Altman, Amodei, Cook, Rabois, Sacks, Thiel | 0 |
| Andreessen | 2 × "my partner" (probably business partner Ben Horowitz; check) |

So Theweleit's absent wife shows up across both groups: 6 of 10 never mention a partner in these interviews. That partly reflects interviewer choice.

**Generic "women" (the category, not a person) is where Thiel stands out:** 11 hits, against 0–6 for the other leaders. His women are political figures and figures of threat:
- "if you're a woman, you'll be wearing a burka"
- the village that must "find some random elderly woman and accuse her of witchcraft"
- "the plagiarizing DEI woman"
- intersectionality's "Black women"

Cook's and Hughes's generic women are equity categories: under-representation, labor-force participation, girls' education. This is a close-reading lead (Theweleit's figures of woman), not a statistic.

## Limits

- Keyword categories for the questions. A single-word detector catches metaphors.
- Uptake is lexical: an answer can engage without repeating the word, as Cook's does.
- Small counts for death and flood.
- Female and male referents come from a pronoun-and-noun list with no coreference. "She" is sometimes a generic "he or she".

## 4. Follow-up: Thiel's women; gay vs comparison mention rates (added 2026-12-10)

### Thiel's female referents (42; all listed in `female_packet_DRAFT.csv`)

Nearly every woman Thiel names is a political antagonist. Most come from 2024–25 political shows (Rubin, Peterson, Uncommon Knowledge):
- **Greta Thunberg** (CWT 2024, Uncommon Knowledge 2024, Rubin, Peterson)
  - framed through his Antichrist / katechon thesis: "She is the katechon stopping climate change"
  - mocked: "Greta on her bicycle", "past her sell-by date"
- **Elizabeth Warren:** the billboards saying "she would break up Facebook, Google, Amazon".
- **Kamala Harris:** rebranded from "the sixty-year-old person who should be a grandma" to a teenager; "the fake accent".
- **Claudine Gay:** "the plagiarizing DEI woman".
- **Rosa Luxemburg:** "this crazed communist".
- **Witches:**
  - the village that finds "some random elderly woman and accuse[s] her of witchcraft" (Girard's scapegoat)
  - Salem: "these women hadn't made a pact with the devil".
- **The one idealised woman:** "Mother Teresa was a greater saint than Constantine."
- **No woman from his own life appears.** His only kin words refer to other people's families.

**The Theweleit reading.** The mapping onto his two figures of woman is unusually direct:
- The **red woman** of *Male Fantasies* is political, revolutionary and engulfing. Rosa Luxemburg is her archetype in the Freikorps literature: the Freikorps murdered her.
- The **white woman** is the desexualised nurse, mother or saint.
- Thiel's women split the same way: Luxemburg, Thunberg, Warren, Harris and Gay against Mother Teresa.

The red figures carry the threats Theweleit traced:
- **Dissolution of order:** breaking up companies, the precautionary state.
- **The apocalyptic:** the Antichrist.
- **Expiry and age:** "grandma", "sell-by date", "elderly woman", "the mean grandmother" (2019, of Clinton).

**Caveats.**
- Interviewers on political shows ask about these women.
- The Antichrist frame is a public thesis Thiel lectures on, not a slip.
- The reading should come from the passages, not the count.

### Do the gay speakers mention women more?

Female referents per 10k tokens (pairs: gay vs comparison; exact sign-flip test over the 5 pairs; the smallest possible p is 0.06):

| measure | gay mean | comparison mean | gay higher | p |
|---|---|---|---|---|
| all female referents | 4.0 | 5.4 | 2/5 | 0.25 |
| excluding own kin and spouse words | 3.7 | 4.4 | 3/5 | 0.75 |
| generic "woman/women/female" (the category) | 0.9 | 0.1 | **5/5** | 0.06 |
| same, in-window only | 0.9 | 0.1 | 4/5 | 0.12 |

**No overall difference.** The comparison group's higher raw rate is Nadella's and Moskovitz's wives.

**Women as a category come up mostly among the gay speakers, but treat this as a lead only.**
- Counts are tiny: 26 hits in all (gay 3/11/6/1/5, comparison 1/1/1/0/0).
- I chose the measure after seeing Thiel, which is a forking path.

**In the hits, women appear inside talk about identity categories:**
- **Cook:** "a ceiling, for not only LGBTQ, but for women, for people of color"; "women and under-represented minorities".
- **Altman:** "women and racial minorities".
- **Hughes:** "African-American women", the Women's March.
- **Thiel:** the same lists, critically ("intersectionality", "Black women", "a Black trans woman").
- **Andreessen**, the one comparison hit: "gender dynamics between men and women … acceptance of homosexuality".

So women most often enter the gay speakers' talk as members of a list of minority groups that, explicitly or implicitly, includes themselves. The frame is endorsed by Cook, Altman and Hughes and attacked by Thiel. That reading is interpretive and for Lucas to judge. It is not evidence about gay men in general.
