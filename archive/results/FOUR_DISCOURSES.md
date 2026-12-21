# Four discourses: Andreessen, Altman, Thiel, Amodei (DRAFT, close-reading notes)

**Method.** Distinctive lemmas, bigrams and trigrams for each speaker against the other nine leaders. Statistic: weighted log-odds with an informative Dirichlet prior (all dates). Short KWIC samples were then read, together with earlier results (`THIEL_PACKET.md`, `PRONOUNS.md`, `AGENCY_PACKET.md`, `CERTAINTY_FINDINGS.md`, `NARCISSISM_TESTS.md`).

**Caveats.**
- These are the speakers' *distinctive* features relative to the other leaders, so topic leaks in: Amodei's models, Andreessen's venture capital.
- Venue also leaks in: Andreessen's Charlie Rose decades.
- Transcripts matter too: several Altman documents are third-party transcripts, which may keep more "like".

Quotes are kept short.

## Andreessen: the narrator of capitalism's history
- **Signature moves:**
  - *by the way* (100);
  - *it turns out* (27);
  - *I'll give you an example*;
  - *goes back to*;
  - decades: "in the [19]50s…", "the last [n] years";
  - anecdote with *he said*.
- **Vocabulary:** internet, venture, capital(ism/ist), bank, fund, market, industry, software, entrepreneur, Twitter, "the Valley". There is a lot of *they*, and his *they* points to firms and institutions (`PRONOUNS.md`).
- **The self:**
  - The lowest I/(I+we) ratio among the roster's investors.
  - The self appears as a member of a class: "the capitalist system takes **people like me** and … Bill Gates and Jim Barksdale". Almost all of the corpus's twinship hits are his.
- **Evaluation:** the most idealising vocabulary in the corpus (genius, legend). For example: "this super **genius**, real life Tony Stark…, the Howard Hughes of our time."
- **Reading:**
  - Argument proceeds as revelation by history: *it turns out* means that the past has already vindicated the claim.
  - The affect goes into heroes: founders idealised, a fraternity of great men.
  - The fewest image and reputation words of any group.
  - Kernberg's idealising pole, aimed at others, plus Kohut's twinship. A Männerbund of builders.

## Altman: the feeling "I think" and the people who want
- **Signature moves:**
  - *I think* (think 2,084; *and I think* 233; *I don't think* 144);
  - *like* (1,789);
  - *whatever* / *or whatever* (86);
  - *figure out how to* (42);
  - *the world* (331);
  - *going to* / *will*.
- **Boosters:** amazing, cool, incredible, super, totally, huge.
- **"People":** 1,275 uses; *people want / feel / love*. In the agency counts, people as wanting and consuming subjects run at 14 per 10k words, far above every other leader.
- **The self:**
  - The highest "I" rate.
  - The most "I" sentences with negative emotion.
  - High anxiety words.
  - Mirroring: "people think I…".
  - *I hope*, *I feel*.
  - This is the vulnerable profile (Holtzman 2024), not the grandiose one.
- **Reading:**
  - "People" is a soft aggregate of desire to be served ("I believe **people want** to create and contribute"). It is not a mob.
  - Problems become procedure: *figure out how to* make it safe.
  - *Or whatever* deflates the stakes as fast as *the world* raises them.
  - The self is felt and seen; it is never armoured.

## Thiel: the hedged eschatologist
- **Signature moves:**
  - *sort of* (590);
  - *somehow* (115);
  - *always* (342);
  - *maybe*, *probably*, *somewhat*, *quite*;
  - *in some ways*, *something like*, *all these / all sorts of*.
- **Stance:** the highest certainty rate *and* the highest hedging rate in the corpus.
- **Vocabulary:** science, progress, stagnation, globalization, society, century, political, university, Harvard/Stanford, God, violence, sacrifice, crowd, communist, libertarian. Antichrist and Armageddon appear 96 times.
- **The self:**
  - Low "I".
  - Impersonal pronouns.
  - Almost no talk of depending on others or of gratitude: 1 hit in about 100k tokens.
- **Reading:**
  - *Somehow* is causation without an agent: things happen to "society" through hidden forces. That is the grammar of Girardian mimesis and the scapegoat. Example: "Antichrist or Armageddon? … they are **somehow** the same."
  - World-historical assertion is withdrawn by *sort of* in the same breath: armour with a vent.
  - Of the four, his imagery is closest to Theweleit's: the crowd, violence, sacrifice, the end. But it comes as theory, never as body.

## Amodei: the forecaster of the curve
- **Signature moves:**
  - *the model(s) are / have / will* (822 uses of model);
  - *I would guess*;
  - *we need to* (46);
  - *a bunch of*;
  - *race to the top*.
- **Vocabulary:** train, compute, scaling, exponential, curve, data center, inference, task, code, biology, risk, safety, security, national security, worried, hypothesis, predict, constitution.
- **Agency:** the model is the grammatical subject that acquires skills: "when … **the models have** those skills, then robotics will be revolutionized". He has the most machine-as-mind and machine-as-worker clauses on the roster.
- **The self:**
  - The lowest certainty.
  - High anxiety and negative-emotion "I".
  - Many seeing words (*we've seen* the curve).
  - The extreme praise is mostly for things: "a country of geniuses in a data center".
- **Reading:**
  - The future arrives as an exponential, so it reads like fate.
  - The speaker stands as observer and forecaster; agency passes to the models.
  - Containment words do the work: safety, security, constitution, race to the top. Worth checking against the `armor_containment` field counts.

## Across the four
| | Relation to time | Where agency sits | The self | Typical affect |
|---|---|---|---|---|
| Andreessen | the past, which vindicates | founders, firms, capitalism | one of "people like me" | admiration |
| Altman | the near future people want | "people", desire; "we'll figure it out" | felt, hoped, seen by others | warm hope plus anxiety |
| Thiel | the end-time, stagnation | hidden forces ("somehow"), the crowd | withdrawn, impersonal | ironic dread |
| Amodei | the exponential curve | the models | observer and forecaster | worry |

- **Groups don't explain the four.** The gay/comparison split doesn't organise them. Thiel and Altman are opposites on almost every axis (style correlation r = 0.02).
- **Role and topic do better.** Andreessen and Thiel share the investor's sweep of history but differ in affect: admiration vs dread. Altman and Amodei share the AI topic but differ on where agency sits: people vs models.
