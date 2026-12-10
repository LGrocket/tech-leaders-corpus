# Certainty markers: close-reading packet (DRAFT)

Built by `analysis/certainty_packet.py`. Every hit (with a ±40-word KWIC and empty `LUCAS_code` / `LUCAS_note` columns) is in `analysis/annotation/certainty_packet_DRAFT.csv`. *Head* and *subject* come from the automatic parse; check them.

**Why this packet.** Certainty markers are the one leader-vs-reference difference that held against every CEO corpus (`results/LEADERS_VS_REFERENCE.md` §3). The question for close reading is what the certainty is attached to.

**Suggested codes:**
- `F`: forecast / the future ("it will obviously happen")
- `T`: technology's capability or destiny
- `W`: world, history or civilisation claims ("the world has always…")
- `O`: judging others (people, institutions, rivals)
- `S`: the self (own record, motives, decisions)
- `V`: moral/value claims
- `R`: response token or agreement with the interviewer
- `D`: dead intensifier, nothing to read
- `x`: misparse

## 1. What drives the gap (per 10k tokens; same 14 words; regex count, same rules for every corpus)

| corpus | tokens | all markers | epistemic | intensifier | totalizer | phrases | response-token share | hedged share | future share | markers excluding response tokens |
|---|---|---|---|---|---|---|---|---|---|---|
| tech_leaders | 672,142 | 48.0 | 14.7 | 5.8 | 27.4 | 5.4 | 3% | 24% | 14% | 46.5 |
| guests_techceo | 136,137 | 38.6 | 13.4 | 4.0 | 21.2 | 10.6 | 1% | 20% | 9% | 38.0 |
| ceo_tech_ecw | 92,741 | 32.9 | 10.1 | 3.3 | 19.4 | 4.9 | 9% | 9% | 10% | 30.0 |
| ceo_nontech_ecw | 381,175 | 34.3 | 10.5 | 2.2 | 21.6 | 4.8 | 4% | 11% | 9% | 32.8 |

*Response-token share* is the share of markers that stand alone as an answer ("Absolutely."). *Hedged share* is the share of markers that sit in a sentence that also contains a hedge.

## 2. By speaker (parsed)

| speaker | group | tokens | per 10k | epistemic | intensifier | totalizer | phrases | response | hedged | future | top markers |
|---|---|---|---|---|---|---|---|---|---|---|---|
| altman | gay | 140,173 | 49.7 | 17.5 | 6.6 | 25.6 | 6.7 | 2% | 27% | 19% | always 118, never 114, everything 85, totally 74 |
| amodei | comparison | 84,603 | 30.0 | 8.6 | 2.5 | 18.9 | 4.7 | 1% | 28% | 19% | always 65, everything 49, certainly 32, never 30 |
| andreessen | comparison | 94,601 | 50.0 | 12.7 | 9.9 | 27.4 | 8.9 | 3% | 13% | 13% | everything 91, always 87, never 70, literally 56 |
| cook | gay | 33,975 | 56.2 | 10.3 | 4.1 | 41.8 | 5.0 | 5% | 9% | 8% | always 60, never 57, everything 16, absolutely 13 |
| hughes | gay | 36,691 | 26.2 | 12.3 | 3.8 | 10.1 | 4.1 | 8% | 21% | 17% | always 18, absolutely 13, certainly 10, obviously 9 |
| moskovitz | comparison | 35,943 | 41.5 | 13.1 | 10.3 | 18.1 | 5.8 | 8% | 18% | 12% | always 30, totally 21, definitely 19, never 17 |
| nadella | comparison | 61,158 | 41.9 | 12.8 | 6.5 | 22.6 | 4.3 | 6% | 25% | 18% | always 74, everything 38, absolutely 27, fundamentally 26 |
| rabois | gay | 50,210 | 56.6 | 26.9 | 8.8 | 20.9 | 1.6 | 2% | 18% | 9% | definitely 39, obviously 36, never 35, always 32 |
| sacks | comparison | 38,133 | 46.4 | 19.1 | 3.9 | 23.3 | 2.9 | 6% | 19% | 12% | always 33, never 30, obviously 28, everything 20 |
| thiel | gay | 96,655 | 68.3 | 14.4 | 2.5 | 51.4 | 5.1 | 1% | 33% | 10% | always 342, certainly 79, never 58, everything 57 |

## 3. What the markers attach to (non-response hits; parser heads and subjects)

- **epistemic**: heads: be 310, ’ 62, have 40, think 29, go 29, do 22, want 21, ’s 19, seem 14, work 14, need 13, say 12. Subjects: *it* 153, *i* 115, *we* 80, *there* 74, *that* 68, *you* 49, *they* 24, *this* 22, *he* 17, *people* 13.
- **intensifier**: heads: be 122, ’ 16, go 15, have 12, think 11, do 9, take 9, get 8, understand 7, ’s 6, change 6, believe 5. Subjects: *i* 53, *it* 50, *that* 31, *they* 26, *we* 25, *you* 23, *there* 9, *he* 6, *people* 5, *which* 5.
- **totalizer**: heads: be 461, ’ 111, go 99, have 95, do 83, think 81, say 49, get 42, ’s 30, know 30, want 25, try 24. Subjects: *i* 385, *it* 192, *we* 166, *there* 123, *you* 121, *that* 80, *they* 64, *everything* 64, *this* 22, *he* 21.

### *always* / *never* frames (word before + marker + two after; top 6 per speaker)

- **altman**: "will never be smarter" 4; "’re never going to" 3; "are never going to" 3; "i always try to" 2; "’s always easy to" 2; "’s always tempting to" 2
- **amodei**: "’s always going to" 4; "can always put guard" 2; "we never solved continual" 2; "’re always going to" 2; "i always had wanted" 1; "i never learned that" 1
- **andreessen**: "'ve never lived in" 2; "will never be able" 2; "’re never going to" 2; "’m always thinking in" 2; "have always been a" 2; "has always been a" 2
- **cook**: "will always be the" 3; "’re always looking at" 2; "'ve never been about" 2; "'ve always been about" 2; "has always been to" 1; "’s never had a" 1
- **hughes**: "to always be the" 2; "’ve never lived in" 1; "is always going to" 1; "’s always just been" 1; "’s always going to" 1; "have always been a" 1
- **moskovitz**: "i always like to" 2; "i always fantasized of" 1; "he always had a" 1; "was always pretty focused" 1; "was always one or" 1; "he always felt like" 1
- **nadella**: "i always think about" 4; "i always ask myself" 2; "i always say ," 2; "i always say that" 2; "is always going to" 2; "’ve always felt like" 2
- **rabois**: "should never have coos" 1; "they always say ," 1; "linearly always . i" 1; "might never do this" 1; "are always new challenges" 1; "’ve never done x" 1
- **sacks**: "i never said ," 2; "i never understood why" 2; "’m always looking for" 1; "’m always trying to" 1; "we never allowed it" 1; "not always possible ," 1
- **thiel**: "’s always hard to" 5; "i always give is" 5; "’s always a question" 5; "i always think that" 4; "i always think of" 4; "i always come back" 4

## 4. Reading sample (stratified, non-response hits; in-window documents first)

Per speaker: 3 epistemic, 2 intensifier, 3 totalizer, 1 phrase, and up to 2 *hedged* epistemic hits (certainty and hedge in the same sentence). The sentence is cut at 60 words.

### altman
- `epistemic` (2023, Lex Fridman Podcast #367 (third-party tr): head *be*, subject *you*  
  What are you **absolutely** certain is true?
- `epistemic` (2026, Dreamforce 2026 (Marc Benioff)): head *seem*, subject *what*  
  I think in the first decade we set out on this — what seemed at the time an **absolutely** insane mission — to try to figure out how to build AGI.
- `epistemic` (2025, Huge Conversations (Cleo Abram)): head *know*, subject *we*  
  **Obviously** we don’t know the answer to that.
- `intensifier` (2024, Lex Fridman Podcast #419): head *go*, subject *they*  
  And they might not **literally** go there, but effectively it’ll feel like that.
- `intensifier` (2023, Lex Fridman Podcast #367 (third-party tr): head *think*, subject *I*  
  I think **totally** the fault of the management team, although I’m not sure what the regulators were thinking either.
- `totalizer` (2025, interview: future of OpenAI, ChatGPT ori): head *say*, subject *–*  
  And I think with current O3, to say **nothing** of our next model, you can build a lot of experiences like this.
- `totalizer` (2024, Lex Fridman Podcast #419): head *explain*, subject *–*  
  That first one is not going to be the one which is like, I don’t think, “Go explain to me the grand unified theory of physics, the theory of **everything** for physics.”
- `totalizer` (2025, Huge Conversations (Cleo Abram)): head *be*, subject *data*  
  But I think data will **always** be important.
- `phrase` (2023, Lex Fridman Podcast #367 (third-party tr): head *–*, subject *–*  
  And **of course**, not that many people actually throw their computer out a window, but it’s sort of nice to know that you can.
- `epistemic+hedge` (2024, Lex Fridman Podcast #419): head *like*, subject *–*  
  Like Black Nazis, **obviously** ridiculous, but there are a lot of other kind of subtle things that you could make a judgment call on either way.
- `epistemic+hedge` (2023, Lex Fridman Podcast #367 (third-party tr): head *be*, subject *GPT-4*  
  So I think that GPT-4, although quite impressive, is **definitely** not an AGI.

### amodei
- `epistemic` (2023, Dwarkesh Podcast): head *think*, subject *I*  
  I **definitely** think that things like alignment and values are not guaranteed to emerge with scale.
- `epistemic` (2026, People by WTF (Nikhil Kamath)): head *be*, subject *–*  
  What their basis is — whether it’s entirely materialistic or there’s something more mystical going on — is **obviously** very hard to know, and I think is ultimately not relevant to these questions.
- `epistemic` (2026, Dwarkesh Podcast): head *talk*, subject *we*  
  **Certainly**, during the transition—we can talk about the point where humans have no role—humans will still have some role in starting up these companies and supervising the AI models.
- `intensifier` (2026, DealBook Summit 2025 (Andrew Ross Sorkin): head *be*, subject *–*  
  Can’t be **literally** all worlds, but we think we’re going to be okay in almost all worlds.
- `intensifier` (2023, Dwarkesh Podcast): head *be*, subject *he*  
  And he was **totally** unaware of this.
- `totalizer` (2024, Lex Fridman Podcast #452): head *’*, subject *It*  
  It’s the same story for **everything**.
- `totalizer` (2026, DealBook Summit 2025 (Andrew Ross Sorkin): head *give*, subject *I*  
  And so the formulation I’ve **always** given when I think about how to apply these models for national security is I think we should aggressively use them in every possible way except in the ways that would make us more like our authoritarian adversaries.
- `totalizer` (2026, Dwarkesh Podcast): head *catch*, subject *The other side*  
  The other side is **always** catching up.
- `phrase` (2026, DealBook Summit 2025 (Andrew Ross Sorkin): head *–*, subject *–*  
  **Of course**.
- `epistemic+hedge` (2026, Dwarkesh Podcast): head *make*, subject *It*  
  It was **clearly** made by legislators who just probably had little idea what AI models could do and not do.
- `epistemic+hedge` (2024, Lex Fridman Podcast #452): head *raise*, subject *a vocal minority*  
  I think the majority of things are about that, but **certainly** a vocal minority raise these concerns, are frustrated by the model refusing things that it shouldn’t refuse or apologizing too much or just having these annoying verbal tics.

### andreessen
- `epistemic` (2016, The Tim Ferriss Show #163): head *be*, subject *the title*  
  But the title is **absolutely** brilliant.
- `epistemic` (2025, Uncommon Knowledge (Hoover Institution, ): head *can*, subject *we*  
  But we **certainly** can, I mean, look, we have the preconditions for all of it.
- `epistemic` (2014, a16z Podcast (with Ben Horowitz, host Mi): head *be*, subject *which*  
  We think about things in terms of market sizes, market expansion on the order of 40, 50, 60-fold over the course of 15 years, which is just **absolutely** amazing.
- `intensifier` (2016, The Tim Ferriss Show #163): head *be*, subject *it*  
  Frankenstein was a reinterpretation of the Promethean myth, except, in this case, it was **literally** the monster that was stitched together and then brought back to life through, literally, unholy science.
- `intensifier` (2021, CSPI Podcast (Richard Hanania)): head *be*, subject *It*  
  It was **literally** a handful of senior officials and bank CEOs sitting in a room deciding what they’re going to do.
- `totalizer` (2024, Conversations with Tyler ep. 206 (bonus)): head *’s*, subject *there*  
  The good news of AI — and the good news also, by the way, with crypto because there’s **always** a lot of controversy around crypto and Web3 and blockchain around energy use.
- `totalizer` (2024, Conversations with Tyler ep. 206 (bonus)): head *get*, subject *which*  
  My favorite idea there, which **always** gets me in trouble
- `totalizer` (2021, CSPI Podcast (Richard Hanania)): head *tolerate*, subject *we*  
  What everyone knew was the whole problem with the national crisis was the too big to fail banks are too big, so the obvious framing for regulation is that we can **never** tolerate banks this big again because big banks mean systemic risk, which therefore requires the bailouts, so we have to make sure this never happens again.
- `phrase` (2024, Conversations with Tyler ep. 206 (bonus)): head *–*, subject *–*  
  Then, **of course**, there’s always the question of whether it stands up in court.
- `epistemic+hedge` (1996, Charlie Rose (PBS)): head *speed*, subject *it*  
  Most of the people in the industry, I think, would say that it's **definitely** sped up, maybe by a factor of-- (crosstalk)
- `epistemic+hedge` (2025, Uncommon Knowledge (Hoover Institution, ): head *want*, subject *you*  
  And so **obviously** you want to know what's happening, bu this was like, right in the teeth of the build a wall kind of moment.

### cook
- `epistemic` (2015, Charlie Rose for CBS 60 Minutes (extende): head *have*, subject *we*  
  I don’t know if those numbers are exactly right or not, but **clearly** we have a higher percentage of profits than we do of units.
- `epistemic` (2018, MSNBC/Recode "Revolution: Apple Changing): head *have*, subject *the system to help people retr*  
  And now, those people that embrace that, they’re going to do incredibly well, and **certainly** the system to help people retrain has to be put in place and largely needs a lot of work right now to do that, but I think there are going to be incredible jobs in AI, AR.
- `epistemic` (2014, Charlie Rose (PBS), two-part interview a): head *think*, subject *he*  
  And so he **obviously** thought through that deeply — about who he wanted to lead Apple.
- `intensifier` (2023, Dua Lipa: At Your Service (BBC Sounds / ): head *be*, subject *–*  
  It's not something I envisioned for myself, to be **totally** honest with you.
- `intensifier` (2015, Charlie Rose for CBS 60 Minutes (extende): head *come*, subject *We*  
  We could come up with an infinite list, **literally**, of things to work on, but we know we can’t do them all great.
- `totalizer` (2018, MSNBC/Recode "Revolution: Apple Changing): head *focus*, subject *we*  
  We’ve **always** been – we’ve always been focused on curation.
- `totalizer` (2015, Charlie Rose for CBS 60 Minutes (extende): head *want*, subject *You*  
  You **never** want to give it up because you know how special it is.
- `totalizer` (2015, Charlie Rose for CBS 60 Minutes (extende): head *be*, subject *there*  
  And there feels like there is **nothing** impossible.
- `phrase` (2023, Dua Lipa: At Your Service (BBC Sounds / ): head *–*, subject *–*  
  **I'm pretty confident** that will happen.
- `epistemic+hedge` (2015, Charlie Rose for CBS 60 Minutes (extende): head *have*, subject *I*  
  And I **clearly** had great respect for him, and I think he felt the same way about me.
- `epistemic+hedge` (2018, NPR Morning Edition (Steve Inskeep), WWD): head *grow*, subject *the society in general , and c*  
  I think that the society in general, and **certainly** in the United States but outside of the United States as well, this — the inequality issue is growing in almost every country.

### hughes
- `epistemic` (2019, City Arts & Lectures, San Francisco (Cou): head *be*, subject *the much bigger force*  
  And, but the much bigger force **obviously** was the candidate who was asking them to believe again in the first place.
- `epistemic` (2025, Capitalisn't (Bethany McLean, Luigi Zing): head *be*, subject *This*  
  This is **obviously** a recent story in the CHIPS and Science Act that began in the first Trump administration and then was passed in the Biden administration, but it goes back way further.
- `epistemic` (2018, Recode Decode (Kara Swisher)): head *feel*, subject *People*  
  People **certainly** feel more relaxed.
- `intensifier` (2019, City Arts & Lectures, San Francisco (Cou): head *be*, subject *that*  
  If you look at the empirical research, that **fundamentally** is not true.
- `intensifier` (2025, Motley Fool Money (Ricky Mulvey)): head *turn*, subject *He*  
  He **literally** turned down the temperature in the White House and told everybody to put on an extra sweater.
- `totalizer` (2018, Recode Decode (Kara Swisher)): head *live*, subject *we*  
  I mean, we’ve **never** lived in a time where 20-year-olds are able to go from zero dollars to hundreds of millions of dollars, billions of dollars, before.
- `totalizer` (2019, City Arts & Lectures, San Francisco (Cou): head *be*, subject *I*  
  I had **always** been interested in journalism and really believe in its importance in democracy, and I particularly loved the long form kind of journalism.
- `totalizer` (2018, Worth/Techonomy session (David Kirkpatri): head *be*, subject *there*  
  Because those of us in rooms like this have known that for a very long time, but I think culturally, there’s **always** just been this sense of like we just configure the rules and then, you know, the network decides what surfaces.
- `phrase` (2025, Motley Fool Money (Ricky Mulvey)): head *–*, subject *–*  
  Then, **of course**, you mentioned the Strategic Petroleum Reserve, which is something that some folks are familiar with coming out of the 1973 oil crisis, Bill Simon, who I mentioned earlier, who was a libertarian, teamed up with Alan Greenspan and other folks in the Ford administration.
- `epistemic+hedge` (2018, Recode Decode (Kara Swisher)): head *be*, subject *a guaranteed income*  
  And so my argument is that I think in the long run a guaranteed income is good for everyone, **certainly** for the middle class and the poor who need the funds the most, but it should also be good for ...
- `epistemic+hedge` (2019, City Arts & Lectures, San Francisco (Cou): head *be*, subject *there*  
  But what you see is that, you know, **certainly** on the left, but also in the center and on the center right there is a pretty broad consensus that we need antitrust scrutiny of tech…I mean, just the Attorney Generals, 50 Attorney Generals–fifty!–are investigating Google, and I think it’s 47 for Facebook.

### moskovitz
- `epistemic` (2023, The Tim Ferriss Show #686): head *’m*, subject *I*  
  And **obviously**, I’m still there so it’s not like this coaching led me to think I should leave Asana or shut it down.
- `epistemic` (2024, The Eric Ries Show): head *encourage*, subject *I*  
  And so if you used Asana then and it felt slow to you, I **definitely** encourage you to come back and try again.
- `epistemic` (2023, The Tim Ferriss Show #686): head *great*, subject *–*  
  **Absolutely**, great to be here, Tim.
- `intensifier` (2024, The Eric Ries Show): head *say*, subject *they*  
  I heard there was a new crypto offering where they **literally** said they were going to rug pole at the beginning.
- `intensifier` (2025, Stratechery (Ben Thompson)): head *swap*, subject *the platform fee*  
  and so the platform fee is just **totally** swapping that seat revenue already.
- `totalizer` (2023, The Tim Ferriss Show #686): head *give*, subject *I*  
  I’m an Audible guy, so I **never** give a physical book to people, but something that’s come up a lot lately is this book, The Road Back to You, which is about the Enneagram.
- `totalizer` (2023, The Tim Ferriss Show #686): head *watch*, subject *–*  
  And just be **always** watching for you as well as helping you celebrate accomplishments and recognize people for doing great work.
- `totalizer` (2025, Stratechery (Ben Thompson)): head *go*, subject *AI*  
  You tried AI, you’re like, “It’s shit, AI is **never** going to work”, and then you learn the wrong lesson, you let the first cut scar.
- `phrase` (2023, The Tim Ferriss Show #686): head *–*, subject *–*  
  **Of course**, so this is the Back Buddy.
- `epistemic+hedge` (2023, The Tim Ferriss Show #686): head *think*, subject *I*  
  **Absolutely**, I think there was a sort of phase where a lot of people were doing this and publishing them online and it sort of coincided with — the real catalyst for me was a book — I can’t remember the title, I think it’s The Making of a Manager, but it’s by Julie Zhuo, who’s an old colleague from …
- `epistemic+hedge` (2017, SaaStr Annual 2017 (on-stage interview w): head *be*, subject *the things that immediately co*  
  I think this is something we’re all still collectively figuring out, but the things that immediately come to mind are **certainly** just being active, paying attention to what’s happening in the news.

### nadella
- `epistemic` (2021, Decoder with Nilay Patel (The Verge)): head *substitute*, subject *others*  
  If there are things that are independent of the operating system, then others can **absolutely** substitute without compromising the integrity of the system.
- `epistemic` (2023, Decoder with Nilay Patel (The Verge)): head *want*, subject *they*  
  And I hope that, with our innovation, they will **definitely** want to come out and show that they can dance.
- `epistemic` (2017, Freakonomics Radio (Stephen Dubner), ful): head *ground*, subject *we*  
  I think, if anything, at least I hope for us, we are **clearly** grounded in all the things that we can do better — in terms of whether it’s the products we build, the capability we create, or the culture we have — and on all three fronts, I feel there’s a lot to be done.
- `intensifier` (2023, Axel Springer Award conversation, Berlin): head *change*, subject *it*  
  And I know it changed me as a leader, and it changed me **fundamentally** as a human being.
- `intensifier` (2026, Possible (Reid Hoffman, Aria Finger)): head *think*, subject *I*  
  So because I **literally** think of learning from it is matching my ability to essentially form a deductive understanding in some sense of what an agent did.
- `totalizer` (2025, Dwarkesh Podcast (Dwarkesh Patel)): head *be*, subject *nothing*  
  At scale, **nothing** is commodity.
- `totalizer` (2023, Decoder with Nilay Patel (The Verge)): head *be*, subject *this*  
  So when I first saw the raw model back in the summer of, I would say, 2022, that’s where I thought that this is a game-changer in terms of the search category, aside from **everything** else that I’m excited about, because I do care about Azure having these APIs even.
- `totalizer` (2023, Decoder with Nilay Patel (The Verge)): head *assume*, subject *I*  
  I will **never** assume that great partnerships can’t have great returns for our customers, shareholders, and Microsoft.
- `phrase` (2026, Possible (Reid Hoffman, Aria Finger)): head *–*, subject *–*  
  **Of course** the country should even prioritize whether that’s our own semiconductor production and what have you.
- `epistemic+hedge` (2026, DealBook Summit 2026 (Andrew Ross Sorkin): head *buy*, subject *I*  
  I mean, when I sort of took even the initial bet on OpenAI, I **obviously** bought into it, but I quite frankly would have not— I didn’t sort of see it as clearly and as passionately as they did.
- `epistemic+hedge` (2021, Decoder with Nilay Patel (The Verge)): head *’s*, subject *that*  
  So that’s, I think, **absolutely** right.

### rabois
- `epistemic` (2020, Operators ep. 14 (Delian Asparouhov)): head *work*, subject *it*  
  So not necessarily ideal, but **obviously** with the benefit of 20 years of hindsight, it worked out fine.
- `epistemic` (2019, SaaStr (on-stage conversation with Lloye): head *’s*, subject *there*  
  There might be some Venn diagram overlap there, but there’s **definitely** some differences in the ideal composition of the team.
- `epistemic` (2020, SaaStr (video conversation with Jason Le): head *call*, subject *–*  
  People will reach out called though **certainly** through Twitter and Email.
- `intensifier` (2020, Starting Greatness / Pattern Breakers (M): head *break*, subject *You*  
  You could actually **literally** break this down by vertical.
- `intensifier` (2020, The NFX Podcast (James Currier)): head *know*, subject *I*  
  There would be times where, **literally**, I don't know if I should invest in a founder because they're working on, "Oh my God, this is the perfect problem for you.
- `totalizer` (2021, Ben Greenfield Fitness podcast): head *verify*, subject *I*  
  I was taught, but I’ve **never** independently verified that 54 degrees was the ideal temperature for this.
- `totalizer` (2020, Starting Greatness / Pattern Breakers (M): head *do*, subject *every single person in your or*  
  But this is how the philosophy of The Score Takes Care of Itself works is, every single person in your organization should do **everything** precisely and accurately and perfectly all the time.
- `totalizer` (2020, The NFX Podcast (James Currier)): head *reinvent*, subject *–*  
  And so if you're trying to reinvent **everything**, that probably means you're not really successfully reimagining anything.
- `phrase` (2017, SaaStr (on-stage conversation with Jason): head *–*, subject *–*  
  It’s almost never **100 percent** or 0 percent.
- `epistemic+hedge` (2020, The NFX Podcast (James Currier)): head *be*, subject *that*  
  I think with benefit of hindsight that's **clearly** right by the time that you go.
- `epistemic+hedge` (2021, Ben Greenfield Fitness podcast): head *’*, subject *it*  
  So, that’s, maybe, not ideal a little bit too high, but it’s **definitely** not at the crazy level where you’re taking on a significant incremental risk.

### sacks
- `epistemic` (2025, The Hugh Hewitt Show (radio/podcast), as): head *’*, subject *It*  
  It’s a little bit more bureaucratic, **obviously**.
- `epistemic` (2023, The Hugh Hewitt Show (radio/podcast)): head *remember*, subject *–*  
  Remember the narrative we were told for the whole last year, or at least **certainly** since the fall of Kharkiv, was that we were going to arm the Ukrainians.
- `epistemic` (2019, Upfront Summit 2019, on-stage interview ): head *go*, subject *I*  
  And, you know that, I’m going to rely on things like, you know, **obviously**, how great is the team, and, you know, does this product make sense, can I put myself in the shoes of who the customer is, and have they thought of that distribution trick.
- `intensifier` (2026, All-In Podcast (co-host; with Calacanis,): head *surprising*, subject *–*  
  Not **totally** surprising.
- `intensifier` (2024, All-In Podcast: In conversation with Pre): head *run*, subject *they*  
  So they're **literally** running out of people.
- `totalizer` (2026, All-In Podcast (co-host; with Calacanis,): head *be*, subject *this*  
  And this is **always** what people go to as a weapon, is sex is very embarrassing to people, and in politics it gets used as a weapon.
- `totalizer` (2019, Upfront Summit 2019, on-stage interview ): head *look*, subject *I*  
  And I’m **always** looking for a team that’s figured out a distribution trick.
- `totalizer` (2020, NFX Podcast (Pete Flint; intro by Christ): head *deliver*, subject *Everything that can be deliver*  
  **Everything** that can be delivered will be delivered basically.
- `phrase` (2023, All-In Podcast E112 (co-host; with Calac): head *–*, subject *–*  
  Meet and talk to an O.C., **of course**, because it would be interesting.
- `epistemic+hedge` (2023, The Hugh Hewitt Show (radio/podcast)): head *be*, subject *the United States*  
  And I think that if you read his recommendations in that book, you know, **obviously** the United States being strong and creating deterrence and creating, you know, a balancing alliance, a balancing coalition in the region is part of what we should do.
- `epistemic+hedge` (2023, All-In Podcast E110 (co-host; with Calac): head *consider*, subject *Prime memberships ,*  
  There are three pillars in their stool: e-commerce, **obviously** when you buy stuff; Prime memberships, which is kind of considered a separate revenue stream; and of course, AWS cloud computing.

### thiel
- `epistemic` (2019, The Portal ep. 1 (Eric Weinstein)): head *look*, subject *I*  
  But **certainly**, I would look at the college debt thing very seriously.
- `epistemic` (2015, Conversations with Tyler ep. 1 (live at ): head *be*, subject *there*  
  **Certainly**, there probably are some people who are just vaguely oblivious to it, so in Silicon Valley, I point out that many of the more successful entrepreneurs seem to be suffering from a mild form of Asperger’s where it’s like you’re missing the imitation, socialization gene.
- `epistemic` (2024, Uncommon Knowledge (Peter Robinson), par): head *be*, subject *there*  
  And then **certainly**, there are ways that you defer it if you can, you try to do new things.
- `intensifier` (2015, Conversations with Tyler ep. 1 (live at ): head *help*, subject *–*  
  The overarching agenda is always to try to figure out some way to get out of the stagnation by **literally** helping people to start companies that will change the world.
- `intensifier` (2025, Interesting Times with Ross Douthat (NYT): head *be*, subject *it*  
  And yeah, it was not **literally** Charles, man.
- `totalizer` (2019, The Portal ep. 1 (Eric Weinstein)): head *seem*, subject *that*  
  I would say that there's something about the extreme revolutionary movements that **always** seem to be...
- `totalizer` (2024, Conversations with Tyler ep. 210 (live i): head *’*, subject *There*  
  There’s **always** a question why the Antichrist hasn’t taken over yet, and it’s this mysterious force that holds it back, this restraining force that holds back the totalitarian one-world state.
- `totalizer` (2022, Uncommon Knowledge (Peter Robinson), Fie): head *nuance*, subject *that*  
  Well, the thing I wanna say that's **always** nuanced and complicated is that it's quite bad, but we have to also weight it against the alternative, and the extreme alternative is the sort of soft totalitarianism, a society that simply is locked down, where nothing happens.
- `phrase` (2024, Uncommon Knowledge (Peter Robinson), par): head *–*, subject *–*  
  And **of course**, I don't know how literally one should take these biblical accounts, but in the biblical accounts, the Antichrist comes first because people are more scared of Armageddon than the Antichrist, perhaps.
- `epistemic+hedge` (2019, The Portal ep. 1 (Eric Weinstein)): head *be*, subject *it*  
  And you know, sort of like, it's a dynamic with super majorities where you know, in a democracy, we think 51 percent of people believe something, they're probably right if 70 to 80 percent believe something, it's almost more **certainly** right.
- `epistemic+hedge` (2014, Conversations with Bill Kristol (ep. 9)): head *believe*, subject *you*  
  Like maybe it’s true as long as you **absolutely** never believe it to be true.

