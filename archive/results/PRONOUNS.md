# 'I' more, 'they' less: detail (EXPLORATORY)

In-window documents. Built by `analysis/pronouns.py`; tables in `analysis/outputs/pronouns/`.

## Reading (coordinator, DRAFT)
- **What the "I" does differs, not only how often it appears.** In 4 of 5 pairs, the gay speaker's "I" more often *believes*, *suspects*, *worries* and *asks*; *disagree* is 5/5 but tiny. The comparison speaker's "I" more often *says* or *said*: Amodei 6.1% of I-clauses vs Altman 2.4%, Andreessen 4.7 vs Thiel 2.8, Nadella 5.2 vs Cook 3.2, Sacks 6.5 vs Rabois 1.2 (Hughes is the exception). It also more often *sees*, *tells* and *gives*.
  - Roughly: one is an inward I of belief and worry, the other a reporting, discursive I ("as I said", "I'd say").
- **"They" refers to people more often in the gay speaker's talk:** 5 of 5 pairs by the rough antecedent heuristic, e.g. Altman 26% vs Amodei 11%, Cook 20% vs Nadella 10%. The comparison speakers' "they" more often points to models and systems (Amodei 18%, Nadella 11%) or to firms (Andreessen 10%). Together with "people" (5/5) and "you" (4/5), the gay speakers' third parties are persons and the addressee. The comparison speakers' are institutions and machines.
- **Correction to FURTHER_LEADS:** "they less" is 4 of 5 pairs, not 5. Cook says "they" far more than Nadella (115 vs 64). The I:they ratio is also 4 of 5, with Cook the exception.
- **Caveats:** interviewer and venue style matter (All-In banter inflates Sacks's "I said" and "they"). The antecedent heuristic is rough. With 5 pairs nothing is significant; p ≥ 0.06.

## Rates per 10k tokens

| pronoun | altman / amodei | thiel / andreessen | cook / nadella | rabois / sacks | hughes / moskovitz | pairs gay > comp | sign-flip p |
|---|---|---|---|---|---|---|---|
| I | 390 / 294 | 222 / 192 | 342 / 312 | 309 / 270 | 330 / 366 | 4/5 | 0.188 |
| we | 232 / 237 | 131 / 143 | 336 / 249 | 114 / 181 | 150 / 135 | 2/5 | 0.750 |
| you | 158 / 144 | 228 / 154 | 223 / 186 | 230 / 184 | 132 / 205 | 4/5 | 0.562 |
| they | 69 / 98 | 76 / 126 | 115 / 64 | 106 / 164 | 92 / 133 | 1/5 | 0.375 |
| people | 87 / 39 | 68 / 61 | 75 / 25 | 63 / 29 | 49 / 47 | 5/5 | 0.062 |

Ratio I : they (higher = more self, fewer third parties):

| altman | amodei | thiel | andreessen | cook | nadella | rabois | sacks | hughes | moskovitz |
|---|---|---|---|---|---|---|---|---|---|
| 5.7 | 3.0 | 2.9 | 1.5 | 3.0 | 4.9 | 2.9 | 1.6 | 3.6 | 2.8 |

## What 'I' does: verbs as % of each speaker's 'I'-subject clauses

Ordered by how much more the gay member of each pair uses the verb (mean log ratio). Showing verbs consistent in ≥4/5 pairs.

| verb | pairs gay > comp | altman | amodei | thiel | andreessen | cook | nadella | rabois | sacks | hughes | moskovitz |
|---|---|---|---|---|---|---|---|---|---|---|---|
| worry | 4/5 | 0.5 | 0.6 | 0.5 | 0.2 | 0.9 | 0.1 | 0.2 | 0.0 | 0.4 | 0.2 |
| suspect | 4/5 | 0.7 | 0.6 | 1.0 | 0.3 | 0.1 | 0.0 | 0.3 | 0.0 | 0.0 | 0.0 |
| believe | 4/5 | 1.8 | 1.0 | 1.4 | 0.7 | 2.6 | 1.0 | 0.6 | 1.1 | 0.9 | 0.3 |
| disagree | 5/5 | 0.1 | 0.0 | 0.3 | 0.1 | 0.2 | 0.0 | 0.1 | 0.0 | 0.3 | 0.2 |
| can | 5/5 | 0.2 | 0.1 | 0.1 | 0.0 | 0.1 | 0.1 | 0.2 | 0.0 | 0.1 | 0.0 |
| meet | 4/5 | 0.3 | 0.1 | 0.0 | 0.4 | 0.3 | 0.2 | 1.4 | 0.2 | 0.2 | 0.0 |
| come | 4/5 | 0.4 | 0.2 | 0.9 | 0.5 | 0.3 | 0.6 | 0.2 | 0.0 | 1.1 | 0.7 |
| ask | 4/5 | 0.3 | 0.2 | 0.3 | 0.2 | 0.0 | 0.3 | 0.3 | 0.0 | 0.1 | 0.0 |
| join | 1/5 | 0.0 | 0.2 | 0.0 | 0.0 | 0.0 | 0.3 | 1.1 | 0.0 | 0.0 | 0.0 |
| notice | 1/5 | 0.2 | 0.2 | 0.0 | 0.0 | 0.1 | 0.1 | 0.2 | 0.0 | 0.0 | 0.0 |
| work | 1/5 | 0.3 | 0.5 | 0.1 | 0.8 | 0.3 | 0.4 | 1.7 | 0.0 | 0.8 | 1.0 |
| want | 4/5 | 2.8 | 2.8 | 2.5 | 2.0 | 4.3 | 4.1 | 1.9 | 2.0 | 2.7 | 2.6 |
| try | 1/5 | 1.0 | 1.1 | 0.5 | 0.7 | 0.4 | 0.5 | 1.8 | 0.6 | 1.2 | 1.7 |
| know | 1/5 | 3.3 | 3.7 | 4.6 | 5.5 | 4.2 | 2.3 | 3.2 | 3.9 | 3.0 | 5.2 |
| argue | 1/5 | 0.1 | 0.1 | 0.4 | 0.5 | 0.0 | 0.0 | 0.0 | 0.2 | 0.1 | 0.0 |
| keep | 1/5 | 0.1 | 0.1 | 0.2 | 0.3 | 0.1 | 0.1 | 0.0 | 0.0 | 0.0 | 0.1 |
| give | 1/5 | 0.3 | 1.3 | 1.1 | 1.9 | 0.2 | 0.3 | 1.1 | 0.1 | 0.4 | 0.6 |
| call | 1/5 | 0.1 | 0.4 | 0.1 | 0.2 | 0.2 | 0.8 | 0.2 | 0.4 | 0.7 | 0.0 |
| expect | 1/5 | 1.0 | 0.9 | 0.0 | 0.2 | 0.0 | 0.1 | 0.1 | 0.1 | 0.1 | 0.2 |
| agree | 1/5 | 0.4 | 0.5 | 0.4 | 0.6 | 0.3 | 0.1 | 0.2 | 1.5 | 0.1 | 0.1 |
| become | 0/5 | 0.0 | 0.1 | 0.0 | 0.1 | 0.1 | 0.3 | 0.0 | 0.0 | 0.3 | 0.4 |
| watch | 1/5 | 0.2 | 0.3 | 0.1 | 0.4 | 0.0 | 0.1 | 0.2 | 0.1 | 0.0 | 0.0 |
| mention | 0/5 | 0.1 | 0.1 | 0.0 | 0.2 | 0.1 | 0.1 | 0.2 | 0.3 | 0.1 | 0.2 |
| pick | 1/5 | 0.2 | 0.0 | 0.0 | 0.4 | 0.0 | 0.3 | 0.0 | 0.0 | 0.0 | 0.0 |
| see | 1/5 | 1.0 | 2.6 | 0.3 | 1.5 | 3.7 | 1.2 | 1.0 | 1.2 | 1.3 | 1.7 |
| answer | 0/5 | 0.1 | 0.2 | 0.0 | 0.2 | 0.0 | 0.1 | 0.0 | 0.0 | 0.0 | 0.1 |
| put | 1/5 | 0.2 | 0.1 | 0.2 | 0.4 | 0.0 | 0.2 | 0.0 | 0.4 | 0.1 | 0.1 |
| write | 1/5 | 0.3 | 1.2 | 0.1 | 0.3 | 0.0 | 0.4 | 0.3 | 0.4 | 0.7 | 0.2 |
| tell | 0/5 | 0.4 | 0.4 | 0.2 | 0.7 | 0.2 | 0.3 | 0.2 | 0.6 | 0.2 | 0.3 |
| say | 1/5 | 2.4 | 6.1 | 2.8 | 4.7 | 3.2 | 5.2 | 1.2 | 6.5 | 2.0 | 1.1 |


## What 'they' does: verbs as % of each speaker's 'they'-subject clauses

Ordered by how much more the gay member of each pair uses the verb (mean log ratio). Showing verbs consistent in ≥4/5 pairs.

| verb | pairs gay > comp | altman | amodei | thiel | andreessen | cook | nadella | rabois | sacks | hughes | moskovitz |
|---|---|---|---|---|---|---|---|---|---|---|---|
| believe | 4/5 | 0.2 | 0.2 | 2.4 | 0.2 | 1.2 | 0.0 | 0.0 | 0.2 | 0.5 | 0.0 |
| see | 4/5 | 1.0 | 0.8 | 0.2 | 0.5 | 0.8 | 0.0 | 1.4 | 0.5 | 0.5 | 0.4 |
| work | 4/5 | 1.0 | 1.0 | 0.8 | 1.5 | 1.2 | 0.4 | 0.7 | 0.2 | 2.8 | 1.7 |
| ’re | 1/5 | 11.5 | 12.6 | 6.7 | 10.9 | 6.9 | 7.2 | 7.1 | 7.9 | 11.2 | 10.1 |
| get | 1/5 | 2.3 | 4.8 | 2.6 | 2.8 | 3.3 | 1.3 | 1.0 | 1.6 | 1.9 | 3.8 |
| try | 1/5 | 2.3 | 1.2 | 0.6 | 1.3 | 1.2 | 1.3 | 0.3 | 2.5 | 0.9 | 1.7 |


## Who 'they' is (rough heuristic antecedent)

| speaker | people/humans | firms/elites | state/politics | machines/products | other | no antecedent in reach |
|---|---|---|---|---|---|---|
| altman | 26% | 3% | 1% | 13% | 40% | 18% |
| amodei | 11% | 5% | 1% | 18% | 51% | 14% |
| thiel | 21% | 2% | 4% | 1% | 49% | 24% |
| andreessen | 15% | 10% | 2% | 3% | 45% | 26% |
| cook | 20% | 3% | 1% | 5% | 36% | 36% |
| nadella | 10% | 6% | 2% | 11% | 38% | 34% |
| rabois | 17% | 10% | 0% | 0% | 52% | 20% |
| sacks | 7% | 5% | 5% | 4% | 42% | 37% |
| hughes | 18% | 5% | 2% | 1% | 56% | 18% |
| moskovitz | 15% | 5% | 0% | 5% | 58% | 16% |

Examples:

- **altman** (people/humans): [people] How much does that help them create a much better world, new science, new products, new services, whatever?
- **altman** (firms/elites): [companies] I think most other companies wouldn’t, maybe now they would, it wouldn’t at the time have understood why we needed all the weird control provisions we have and why we need all the kind of like AGI spe
- **altman** (state/politics): [media] There was this like kind of, like, pretty famous guy that runs a lab another AI lab that is not doing as well as OpenAI anymore that would, like, go around to the media when they would write something
- **altman** (machines/products): [computers] And they still pointed a path to something that was going to be really important in our lives, even though it took a few decades to evolve.
- **amodei** (people/humans): [people] I think people were very focused on solving the problem in front of them.
- **amodei** (firms/elites): [companies] and I think we have, where you can get them to compete to do the best safety research and use it as a recruiting point of competition or something.
- **amodei** (state/politics): [countries] They're going to create a big problem around, is it possible for a single individual to do something bad that it's hard for everyone else to stop?
- **amodei** (machines/products): [models] The models, they just want to learn.
- **thiel** (people/humans): [people] I think the prehistory ends up being –
A very important question I like to focus on is how long have the people known each other, how often have they worked together in the past?
- **thiel** (firms/elites): [businesses] There were a lot of the small businesses that went on it, and they felt that they ended up losing money.
- **thiel** (state/politics): [universities] Well, it’s on some level, on some level, the universities have found that they can just charge more every year.
- **thiel** (machines/products): [devices] Yeah, if you were to be even more critical, you could say that all these gadgets and devices, they dazzle us
- **andreessen** (people/humans): [people] And this is the thing I’ve been talking a lot about that people occasionally get angry about, because they think it won’t possibly come true, but I’m convinced it’s going to come true, which is I thin
- **andreessen** (firms/elites): [managers] If you talk to the world’s best hedge fund managers, they’re the exact opposite.
- **andreessen** (state/politics): [governments] And why are we waiting for either governments to do them or for large, industrial companies like GE to do them or for research universities to figure them out?
- **andreessen** (machines/products): [chips] By smart, I mean they’re all going to have chips built into them.
- **cook** (people/humans): [people] They have skills that I don’t have.
- **cook** (firms/elites): [teams] They also had teams underneath them that I really liked.
- **cook** (state/politics): [countries] Yes, what it does, Chris, is that it allows you to take earnings that you are earning in other countries in the world – maybe you’re earning them in Latin America or the Middle East or wherever you’re
- **cook** (machines/products): [products] And so we have something they don’t have.
- **nadella** (people/humans): [people] but they mostly mean, OK, you’ve got to be a Ph.D. from Carnegie Mellon in order to do anything.
- **nadella** (firms/elites): [businesses] Then they have to set standards on what cultural values are expressed internally as experienced in the lived experience.
- **nadella** (state/politics): [agencies] Even the federal agencies, the Department of Agriculture, they’ve been an early pioneer with us in giving us the feedback cycle.
- **nadella** (machines/products): [algorithms] But it’s really the tool chain because the algorithms themselves are novel but there are many of them.
- **rabois** (people/humans): [people] You’ve got to figure out how to assess people and give them the opportunity to succeed.
- **rabois** (firms/elites): [investors] That’s definitely one thing to look for in investors is when you’re adding to your team, can they help you recruit, source, close, and evaluate.
- **rabois** (state/politics): [conservatives] There are a lot of people who are conservatives or Republican or whatever who are all, if they have the luxury of success, locked out.
- **rabois** (machines/products): [devices] I finally realized that what might be happening is, maybe people were seeing these little Square devices in the real world, and they were sort of virally adopting the product based on encountering thi
- **sacks** (people/humans): [people] And, you know, when I first heard the idea, I thought it was crazy because, you know, you’re just going to leave these things on the street, and people are somehow going to know how to use them.
- **sacks** (firms/elites): [competitors] They want the extra rides, and we think it’s irresponsible.
- **sacks** (state/politics): [republicans] There will be unanimous support from Democrats and Republicans to get TikTok out of the US, so they divest.
- **sacks** (machines/products): [chips] I think that it's going to have to go public and the Chinese are going to divest their interest in it and just take their chips because they're going to be faced with the existential threat during the
- **hughes** (people/humans): [people] It was a symbolic moment but it mattered because it invited people into the campaign, to participate in a way that previously they hadn’t really been asked to, and it was symbolic of a lot of other ch
- **hughes** (firms/elites): [companies] And the fact that we haven't gotten there with digital companies, I think is just a testament to how quickly not just Facebook but Google, Amazon, Apple, all of them have grown.
- **hughes** (state/politics): [media] They say yes, and I say no.
- **hughes** (machines/products): [models] What’s fascinating on this is the AI models, because they do not enjoy this liability, because their content is consider original or expressive content, they spend a lot of money preventing people fro
- **moskovitz** (people/humans): [people] Absolutely, I think there was a sort of phase where a lot of people were doing this and publishing them online and it sort of coincided with — the real catalyst for me was a book — I can’t remember th
- **moskovitz** (firms/elites): [managers] So they’re just kind of stacking their calendar end-to-end, but Ics, especially in software, really need these long focus blocks to get into their work.
- **moskovitz** (state/politics): [governments] Governments try and stop them in various ways.
- **moskovitz** (machines/products): [products] and I’ve really appreciated it, and there’s other products like this, like the Thera Cane, and I’ve tried them.