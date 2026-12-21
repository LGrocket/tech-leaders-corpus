# Peter Thiel: close-reading packet, with Sam Altman alongside (DRAFT)

Built by `analysis/thiel_packet.py`. Every theme hit for Thiel and Altman (with an empty `LUCAS_code` / `LUCAS_note` column) is in `analysis/annotation/thiel_packet_DRAFT.csv`.
Corpus: Thiel 96,655 words in 14 interviews; Altman 140,173 words in 21.
Everything here is exploratory. Its job is to point to passages.

## A. Thiel's profile (per 10k words; role-matched baseline = 10 same-show investors)

- **Certainty:** 65.5, against 36.5 for investors [CI 29.7–49.1]. The highest of the ten.
- **Hedges:** 154.7, against 75.2. Twice anyone else.
- **Certainty and hedge in the same sentence:** 33% of his certainty markers, the most of the ten.
- **Totalisers** (*always/never/everything/nothing*): 51 (*always* 342 times), against 19–22 for every CEO/investor baseline.
- **Pronouns:** "I" 224 and "they" 75, both below investors (322, 149). "people" 68.
- **Money:** 19, against 66 for investors.
- **Women:** almost all political antagonists (see §C, women).

## B. Is Thiel like Altman?

### Nearest neighbours among the ten

| speaker | closest in style profile (r) | closest in vocabulary (cosine) |
|---|---|---|
| thiel | andreessen 0.14, rabois 0.11, altman 0.02 | andreessen 0.97, hughes 0.97, amodei 0.96 |
| altman | moskovitz 0.15, nadella 0.08, thiel 0.02 | amodei 0.98, moskovitz 0.97, nadella 0.97 |

Thiel–Altman: style r = 0.02, vocabulary cosine = 0.96. Thiel's style r with the other 8 ranges -0.41 to 0.14.

**Both in the top 3 of 10:** hedges, noun: people, future/time-ahead words.
**Both in the bottom 3:** pron: they, money.
**Opposite extremes** (Thiel vs Altman): body:hands(literal-ish) (0.2 vs 1.8); touch verbs (touch/hold/grab/hug/kiss/squeeze/hug…) (0.5 vs 2.1); pron: I (223.7 vs 393.6); pron: you (226.7 vs 162.8); emotion words (5.8 vs 16.3).

**Words over-represented in both** (each against the other 8 leaders; z > 2 for both, ≥ 8 uses each): *much* (10.3/10.5), *society* (13.6/9.9), *think* (9.0/18.3), *people* (8.7/17.4), *bad* (8.6/8.4), *world* (8.3/9.6), *hard* (8.3/8.3), *something* (9.1/8.0), *maybe* (15.0/7.8), *seem* (9.0/7.8), *than* (7.7/9.6), *progress* (11.0/7.4), *more* (7.7/6.9), *but* (6.4/13.9), *scientific* (6.1/6.1), *version* (9.0/5.9), *this* (5.7/12.0), *not* (6.5/5.5), *science* (15.6/5.4), *believe* (5.3/6.0), *still* (8.6/5.1), *one* (6.1/5.1), *strange* (6.7/5.0), *computer* (5.0/5.7), *too* (9.7/4.7), *future* (4.6/4.8), *crazy* (4.7/4.6), *sort* (30.7/4.6), *revolution* (4.6/4.8), *suspect* (4.9/4.4), *degree* (4.3/4.7), *cancer* (5.9/4.3), *answer* (4.2/8.0), *ask* (4.2/4.9), *physics* (5.5/4.2), *incredible* (4.1/7.5), *would* (8.5/3.9), *very* (8.0/3.9), *probably* (13.1/3.7), *relative* (3.7/4.9).

### Theme families (per 10k words)

| family | thiel | altman | other 8 (range) |
|---|---|---|---|
| sacred_apocalyptic | 41.2 | 0.9 | 0.8–4.6 |
| death_longevity | 4.0 | 1.2 | 0.6–2.5 |
| stagnation_future | 15.2 | 4.8 | 0.6–3.0 |
| mass_scapegoat | 26.6 | 0.5 | 0.2–1.2 |
| sex_body | 2.2 | 0.7 | 0.2–4.4 |

### *always* frames

| frame | thiel | altman |
|---|---|---|
| other | 191 (19.8/10k) | 65 (4.6/10k) |
| self-habit (I always…) | 97 (10.0/10k) | 40 (2.9/10k) |
| existential (there's always a…) | 32 (3.3/10k) | 3 (0.2/10k) |
| evaluative (it's always hard to…) | 21 (2.2/10k) | 6 (0.4/10k) |
| constancy (has always been…) | 2 (0.2/10k) | 4 (0.3/10k) |

## C. Theme passages

Thiel: up to 14 per family, spread across interviews. Altman: up to 6. Sentences are cut at 55 words.

### sacred_apocalyptic
**thiel** (398 hits; matches: god 63, antichrist 55, christian 52, christ 44, armageddon 33, apocalyptic 26, christianity 19, bible 13)
- (2024, Conversations with Tyler ep. 210 (live) In a **biblical** eschatological context, you’re supposed to worry about Armageddon.
- (2024, Conversations with Tyler ep. 210 (live) To see **Satan** is to see Satan fall, so the only time Satan appears in the Bible is at the very end of the world.
- (2024, Conversations with Tyler ep. 210 (live) A **Christian** division that I suggested at the Harvard talk was that it’s okay to say you’re a victim.
- (2024, Conversations with Tyler ep. 210 (live) I don’t think the great books are quite as holy as the **Bible**, and as a result, I probably don’t read enough of them, but yes, that’s the closest approximation.
- (2024, Uncommon Knowledge (Peter Robinson), p) We no longer believed that **God** was so violent that God would do it even if you believed he existed.
- (2024, Uncommon Knowledge (Peter Robinson), p) It is in some ways, and it's related to **Christ** in a very complicated way.
- (2024, Uncommon Knowledge (Peter Robinson), p) And there's a way that **Christ**'s ministry and death and resurrection was a part of history or a hinge moment of history.
- (2024, Uncommon Knowledge (Peter Robinson), p) Maybe you have a fantastic communist government, but somehow the AI still goes mad and you still get to **Armageddon**.
- (2024, Uncommon Knowledge (Peter Robinson), p) In some ways Alexander the Great was sort of a pre-Christ prototype of the **Antichrist**.
- (2025, The Jordan B. Peterson Podcast) **God** is not a violent God.
- (2025, The Jordan B. Peterson Podcast) There’s one **God** above you.
- (2025, The Jordan B. Peterson Podcast) And I’m always a sort of hardcore Girardian, this great thinker, intellectual sort of some ways **Christian** polymath that I studied under Stanford in the late 80s 90s and influenced me tremendously.
- (2025, Interesting Times with Ross Douthat (N) Attributing too much causation to **God** is always a problem.
- (2025, Interesting Times with Ross Douthat (N) From a **Christian** point of view, these people are not ambitious enough.

**altman** (13 hits; matches: religion 5, religions 3, religious 2, divine 1, gods 1, bible 1)
- (2018, Talks at Google: The Winding Path of P) But you know, one that stuck out of memory was a company came to us and said, churches, you know, organized **religion** had this really important effect that was totally separate from the religion itself, which was this tight-knit community.
- (2023, Lex Fridman Podcast #367 (third-party ) I think it’s interesting how much the Silicon Valley **religion** of the simulation has gotten close to Brahman and how little space there is between them, but from these very different directions.
- (2025, The Tucker Carlson Show) Like my family, my community, my school, my **religion**, probably that.
- (2025, The Tucker Carlson Show) No, there’s nothing to me at all that feels **divine** about it or spiritual in any way.
- (2026, Dreamforce 2026 (Marc Benioff)) And I hope the second decade is about how we take this amazing thing — this is like “we went to go get fire from the **gods**,” this is a crazy thing that has just happened in the world — and figure out how to give that value to people in a way that is …
- (2026, Matthew Berman interview) They would say that either consciousness is something outside of physical reality and exists in either something like what the Eastern religions would say, and it’s the base layer of reality, or something supernatural and **religious**, more like the Western religions would traditionally say, or that it is an emergent property of matter and energy …

### death_longevity
**thiel** (39 hits; matches: death 6, life extension 5, dead 4, cryonics 4, die 4, cure cancer 3, mortality 3, immortal 3)
- (2015, Conversations with Tyler ep. 1 (live a) I always think it’s very odd how weirdly strange the anti-aging, **life extension** idea is.
- (2015, Conversations with Tyler ep. 1 (live a) We are not going to get that many gains from reductions in infant **mortality**, or things of that sort.
- (2015, Conversations with Tyler ep. 1 (live a) We accept that we’re all going to **die**, and so we don’t do anything, and we think we’re not going to die anytime soon, so we don’t really need to worry about it.
- (2019, The Portal ep. 1 (Eric Weinstein)) You could date it to the year 1953, the year Stalin **died**, and the reason was they were not communist in spite of the millions of people being killed.
- (2019, The Portal ep. 1 (Eric Weinstein)) I'm super interested in the problem of **longevity**, radical life extension.
- (2019, The Portal ep. 1 (Eric Weinstein)) And so in this world of extreme hyper specialization, where it's narrower and narrower subsets of experts policing themselves and talking about how great they are, the string theorists talking about how great string theory is, the cancer researchers talking about how they're just about to **cure cancer**, the quantum computer researchers are just about …
- (2019, The Portal ep. 1 (Eric Weinstein)) I think we need to keep training people in physics or even these fields that seem completely **dead**, you know?
- (2019, The Portal ep. 1 (Eric Weinstein)) And I'm hopeful that in a similar way, the left will move beyond identity politics even though, right now it feels like the monster is flopping about more violently than ever, even though I think it might be its **death** throes, but maybe not.
- (2024, Uncommon Knowledge (Peter Robinson), p) Their slogan was **Dead** of the world, unite and then of course, they didn't make much progress on this.
- (2024, Uncommon Knowledge (Peter Robinson), p) They both **die** at 33.
- (2025, The Jordan B. Peterson Podcast) Radical **life extension** was sort of an important part of the early modern project.
- (2025, Interesting Times with Ross Douthat (N) Okay, well, maybe it’s not about **cryonics**.
- (2025, Interesting Times with Ross Douthat (N) I remember 1999, 2000, when I was running PayPal, one of my co founders, Luke Nosek, he was into Alcor and **cryonics** and people should freeze themselves.
- (2025, Interesting Times with Ross Douthat (N) There’s no cure for **mortality**.

**altman** (17 hits; matches: cure cancer 4, die 4, dead 3, cure for cancer 3, died 2, dying 1)
- (2019, Conversations with Tyler ep. 61) They will happily breathe in coal smoke all day and then someday **die** of cancer and not connect that together.
- (2025, Federal Reserve conference (Michelle B) I never met my grandfather, he **died** before I was born.
- (2025, Conversations with Tyler ep. 259) The related thing I worry about is that there is a huge phase shift on how we do compute, and we’re all chasing a **dead**-end paradigm.
- (2026, Matthew Berman interview) And the reason I hate that is because if you dig a little deeper into that, what people are saying is, or often saying, is that AI is going to **cure cancer** and it’s going to make stuff cheaper, and the price of that is going to be human agency and you in control of …
- (2026, Matthew Berman interview) Well, the normal answer to that that people in AI give, which I hate, is “AI is going to **cure cancer**.”
- (2026, Matthew Berman interview) So I hope we get a **cure for cancer**.

### stagnation_future
**thiel** (147 hits; matches: progress 71, stagnation 56, science fiction 7, dystopian 5, utopian 3, utopia 3, stagnationist 1, indefinitely 1)
- (2014, Conversations with Bill Kristol (ep. 9) I do worry that a sort of pro-big **progress** political message resonates very strangely.
- (2019, The Portal ep. 1 (Eric Weinstein)) Scientific, technological **progress**, in a way, the hope is it can lead towards a more cornucopian world in which there's less Malthusian struggle, less violence, and then at the very same time, an honest account of the history of these things is that a lot of it was used to develop more advanced weapons.
- (2019, The Portal ep. 1 (Eric Weinstein)) The thing I keep thinking of, the main thing it's distracting us from, is the **stagnation** and it's that there are these problems that we don't want to talk about in our society.
- (2019, The Portal ep. 1 (Eric Weinstein)) Well, again I sort of date this era of relative stagnation and slowed **progress** all the way back to the 1970s, so I think it's been close to half a century that we've been in this era of seriously slowed progress.
- (2019, The Portal ep. 1 (Eric Weinstein)) I think one of the main ways inequality has manifested in our society in the last 20, 30 years - I think it's more **stagnation** than inequality - but just on the inequality side it's the runaway housing costs, and there's sort of, there's a baby boomer version where you have super strict zoning laws …
- (2019, The Portal ep. 1 (Eric Weinstein)) Maybe there's some **dystopian** risks, because the technology is so fast and so scary that it might be destructive.
- (2022, Uncommon Knowledge (Peter Robinson), F) I'd like there to be more **progress** in biotech, but maybe if we'd had a lot of progress, there would've been some dangers with that, and people were very, very scared of those dangers.
- (2024, Uncommon Knowledge (Peter Robinson), p) Jensen's Star Trek, the sort of optimistic **science fiction** of the 50s and 60s where, yeah, we'd have flying cars, you'd have supersonic aviation everywhere, all sorts of cures for diseases.
- (2025, The Jordan B. Peterson Podcast) So how do we compare **progress** in AI with, let’s say, lack of progress in dementia research, curing Alzheimer’s, and all these different complicated ways of how you weight all these different things.
- (2025, Interesting Times with Ross Douthat (N) Where if we continue to have accelerating **progress**, were you accelerating towards environmental apocalypse or nuclear apocalypse or things like that?
- (2025, Interesting Times with Ross Douthat (N) But, but the question is, you know, is it enough to, to really get out of this, this generalized sense of **stagnation**?
- (2025, Interesting Times with Ross Douthat (N) How do we even, how do we even know whether we’re in **stagnation** or acceleration?
- (2025, Interesting Times with Ross Douthat (N) And with a benefit of hindsight, that’s when **progress** stopped and the hippies won.
- (2025, Interesting Times with Ross Douthat (N) Yeah, this is deeply linked to the **stagnation** issue in my telling.

**altman** (67 hits; matches: progress 65, utopianists 1, science fiction 1)
- (2023, Lex Fridman Podcast #367 (third-party ) I think we’re making good **progress**.
- (2025, ReThinking with Adam Grant (TED)) Certainly, scientific **progress** I hope will move much faster.
- (2025, ReThinking with Adam Grant (TED)) And then on the kind of like non-selfish reason, I feel a sense of duty to scientific **progress**.
- (2025, ReThinking with Adam Grant (TED)) As a way that society progresses and of all of the things that I have a personal capacity to contribute to, or maybe just of all of the things, this is the one that I believe will drive scientific **progress** and thus standards of living, the quality of the human experience, whatever you wanna call …
- (2025, interview: future of OpenAI, ChatGPT o) Finally, five more years, I think we’ll be able to maintain the same rate of **progress**.
- (2026, Figuring Out (Raj Shamani) #583) Well, I think that one that I just gave, this question of how do we think about the pace of **progress** as we enter this RSI era and how do we avoid these 2 ways that things could go wrong either way from a loss of control incident or a concentration of power incident and …

### mass_scapegoat
**thiel** (257 hits; matches: violence 49, totalitarian 37, girard 36, crowds 18, violent 16, one-world 16, mimetic 14, scapegoating 14)
- (2015, Conversations with Tyler ep. 1 (live a) I worry that the **conformity** problem is actually more acute than it was in the ’50s or ’60s, so that the category of the eccentric scientist, or even the eccentric professor, is a species that is steadily going extinct because there is less space for that in our research universities than there used to be.
- (2019, The Portal ep. 1 (Eric Weinstein)) Well, that might require a tremendous amount of **violence** to enact or if we're going to have no more violence at all, maybe you'll have just total chaos and a lot of violence in that form.
- (2019, The Portal ep. 1 (Eric Weinstein)) It's, again, this question of are you more scared of the **violence** of individuals or more scared of centralized violence?
- (2019, The Portal ep. 1 (Eric Weinstein)) But I think a world without growth is either going to be a much more **violent** or a much more deformed world.
- (2019, The Portal ep. 1 (Eric Weinstein)) They were sort of satanic in an innocent way because the **violence** was actually a way to limit violence, that violence is both the disease and a cure for the disease.
- (2024, Conversations with Tyler ep. 210 (live) One of **Girard**’s books was I See Satan Fall Like Lightning.
- (2024, Conversations with Tyler ep. 210 (live) I don’t think that if we had a **one-world** state, this would automatically be for the best.
- (2024, Uncommon Knowledge (Peter Robinson), p) It's gonna be a zero sum nasty Malthusian society and it will push towards something that's much more autocratic, much more **totalitarian**, because the pie won't grow.
- (2024, Uncommon Knowledge (Peter Robinson), p) But they agree on the far more important question that one of God's attributes is **violence**, and so the violence comes from God and this is the new atheist.
- (2025, The Rubin Report (Dave Rubin)) There’s obviously some point where consensus tells you that we have the truth, and then there’s some point where consensus, a too powerful consensus, tells you that you have something **totalitarian** going on.
- (2025, The Rubin Report (Dave Rubin)) It’s basically **totalitarian**, one world government, control of the whole world to maybe in the limit case monitor every keystroke on every computer to make sure nobody can program a dangerous AI.
- (2025, The Jordan B. Peterson Podcast) In the Bible the **crowd** is always wrong, the crowd is always crazy, it is mad.
- (2025, The Jordan B. Peterson Podcast) And then isn’t it just okay, you should be less **mimetic**?
- (2025, Interesting Times with Ross Douthat (N) Like, you know, they believe in the green thing more than Islamic Sharia law or more than in, you know, the Chinese communist **totalitarian** takeover.

**altman** (7 hits; matches: mimetic 3, crowd 2, herd 1, violence 1)
- (2019, Conversations with Tyler ep. 61) If you compete with other people, you end up in this **mimetic** trap, and you sort of play this tournament, and if you win, you lose.
- (2019, Conversations with Tyler ep. 61) I think the **mimetic** stuff is always super dangerous, but I don’t think you should ever try to be somebody else, or I don’t think you should ever even try to take too much inspiration from someone else’s life path.
- (2019, Conversations with Tyler ep. 61) Many people in the field have gotten trapped in various dead ends, and one problem with being really smart is that really smart people tend to be super **mimetic**, so most physicists I’ve met have the same aspiration, work on the same problem.
- (2025, TED2025 live interview (Chris Anderson) And if we say, hey, I want thing X, you know, rather than like the **crowd** spin that up, AI can say, “Hey, totally understand that’s what you want.
- (2025, TED2025 live interview (Chris Anderson) So if you ask the model to depict a bunch of **violence** or something like that, or to sort of reinforce some stereotype, there’s a question of whether or not it should do that.
- (2026, Figuring Out (Raj Shamani) #583) I have a bunch of theories on this, but many of them boil down to, people want to stay part of the **herd** and it’s more comfortable to not do something unusual and maybe fail or maybe look wrong or maybe look dumb.

### sex_body
**thiel** (21 hits; matches: body 7, sex 5, desires 3, sexual 2, gay 2, desire 1, bodies 1)
- (2019, The Portal ep. 1 (Eric Weinstein)) You copy your parents language, that's how, but then you also imitate **desire** and then there are sort of all sorts of aspects of mimesis that can lead to sort of mass violence mass insanity.
- (2019, The Portal ep. 1 (Eric Weinstein)) It's a portal onto the future in terms of, you know, are we going to let these mimetic **desires** run amok and head towards apocalyptic violence where, you know, even the entire planet can no longer absorb the violence that we can unleash or are we going to learn from this and transcend this, in …
- (2019, The Portal ep. 1 (Eric Weinstein)) Assange's Swedish **sex** cult, Assange against the NSA, NSA against Assange's Swedish sex cult or something like that.
- (2019, The Portal ep. 1 (Eric Weinstein)) Snowden's Swedish **sex** cult, whatever you want to describe it as.
- (2025, The Rubin Report (Dave Rubin)) The Republicans should never have won another election if you believed in the sort of demographic determinism of identity politics, where you do not vote based on reason or argument, but you vote on subrational factors like your gender or your race or your **sexual** orientation or other things like that.
- (2025, The Rubin Report (Dave Rubin)) There was the Harvard president, Claudine **Gay**, who was sort of the plagiarizing DEI woman.
- (2025, The Rubin Report (Dave Rubin)) And for conservatives, it’s much easier for us to critique Claudine **Gay** than Marc Tessier-Lavigne.
- (2025, The Jordan B. Peterson Podcast) I think it’s Hosea, where “God **desires** mercy and not sacrifice.”
- (2025, Interesting Times with Ross Douthat (N) And there’s a critique of, let’s say, the trans people in a **sexual** context or, I don’t know, transvestite is someone who changes their clothes and cross dresses, and a transsexual is someone where you change your, I don’t know, penis into a vagina.
- (2025, Interesting Times with Ross Douthat (N) So they’re not transhumanists on a physical **body**.
- (2025, Interesting Times with Ross Douthat (N) Transhumanism is this, you know, the ideal was this radical transformation where your human natural **body** gets transformed into an immortal body.
- (2025, Interesting Times with Ross Douthat (N) And okay, we want more than cross dressing or changing your **sex** organs.
- (2025, Interesting Times with Ross Douthat (N) You could get a full **body** or just the head?
- (2025, Interesting Times with Ross Douthat (N) I’d rather have my **body**.

**altman** (10 hits; matches: desire 6, body 2, desired 1, gay 1)
- (2019, Conversations with Tyler ep. 61) Any bacteria or virus in your **body**, we have a perfect diagnostics for.
- (2023, Stripe Sessions 2023 (fireside chat wi) And, yeah, so I think that the user **desire** was right.
- (2024, Lex Fridman Podcast #419) One thing that we’ve been thinking about more and more, I think this is a great idea somebody here had, it would be nice to write out what the **desired** behavior of a model is, make that public, take input on it, say, “Here’s how this model’s supposed to behave,” and explain the edge cases …
- (2025, Huge Conversations (Cleo Abram)) I do believe in human adaptability and infinite creativity and **desire** for stuff.
- (2025, interview: how to win when AI changes ) I do sort of think that human demand, **desire**, ability to play status games, whatever is, is it seems pretty limitless.
- (2026, interview: why the future is getting h) That was a, and it did a bunch of damage to your **body**.

### women (from `female_packet_DRAFT.csv`: Thiel all named or generic women; Altman all)
**thiel** (42 female referents, 34 sentences)
- He had just divorced his wife.
- And so if you can't even have a debate about politics, you can't say you know, I like the man with the strange orange hairdo or I like the mean grandmother.
- Yeah, this was an interview they gave just before their eldest daughter Malia was thinking about what university to go to.
- She went to Harvard.
- You know, Elizabeth Warren is taking out these banners saying that she would, in Silicon Valley these billboards saying that she would break up Facebook, Google, Amazon for antitrust.
- She got more donations than anybody else.
- And so if she were, by some miracle, to get elected I think she would be able to argue that even the people at the big tech companies think they should be destroyed.
- I think there's sort of three pictures of a very different future, and sort of behind door number one is Islamic Sharia law, and if you're a woman, you'll be wearing a burka.
- If you say, “We’re having a lot of conflicts in our village, and we have to find some random elderly woman and accuse her of witchcraft, so that will achieve some psychosocial unity as a village,” this sort of thing doesn’t really work if you’re …
- Or the planet has always muddled through, so Greta’s wrong, and we shouldn’t really pay attention to her.
- I’m sympathetic to not paying attention to her, but I don’t think this is a great argument.
- This is what Greta says she’s doing.
- She is the katechon stopping climate change.
- Rosa Luxemburg, who’s this crazed communist from the early 20th century — I think one of the things she said was that there can be nobody more revolutionary than a factory worker, that nobody can be more revolutionary than a proletarian.
- You don’t get to muddle through with Greta on her bicycle.
- If you look at the individual scientists, it's much less of this sort of heroic, bold figure, breaks with dogmas and thinks for him or herself.
- And Greta, she's, it's just the climate.
- She's not worried about AI and she's not worried about nukes, and much less the COVID virus that was bioengineered in the Wuhan lab or something like this.
- I think Mother Teresa was a greater saint than Constantine.
- Then she was branded as the sixty-year-old person who should be a grandma gets rebranded as the seventeen-year-old teenager who’s come from the Nicki Minaj concert, and is the youngest, most dynamic person you can imagine.
- There was the Harvard president, Claudine Gay, who was sort of the plagiarizing DEI woman.
- She was a neurobiologist, probably stole tens of millions of dollars, engaged in fraudulent research.
- You can’t tell women to vote for you because you’re a woman and men to vote for you because you’re post-gender.
- But even the smallest things where she had the fake accent and changed a little bit from one setting to another, it doesn’t work anymore.
- And so, if you say, you know, intersectionality, I don’t know, maybe seven percent of the population are Black women, and so it means that the Black women are supposed to vote for you, and does that mean the other ninety-three percent of the people …
- People in 2020, it seems delusional what they were saying, but some of the intersectionality was the union of Blacks and women and all these people.
- It’s always, is it a white woman?
- Is it a Black trans woman, man, girl, whatever?
- She’s not worried enough about AI and nuclear war and all these other ones.
- So she’s moved from the planet to the Palestinians to really jump the shark or whatever.

**altman** (29 female referents, 27 sentences)
- We still have a CFO that yells at people if she finds there was a $50 cheaper flight to buy.
- I think no matter what you believe about biology, no one that I respect does not believe that women and racial minorities and a number of other groups face an absolutely unfair playing field their entire lives.
- You know, we have six female GPs on our team.
- And that’s probably a large part of the women in top investing roles in Silicon Valley.
- But I think the number of things that technology has done to make us more isolated, feeling relatively worse– a friend of mine a little bit older said she never used to be unhappy.
- Because she had no idea what she was missing.
- And now that she has to watch, like– I’m very bad a pop culture, I’m going to pick a name at random– Kim Kardashian fly around in private jets, on Instagram all day, she’s jealous.
- And it makes her very unhappy.
- And I think it’s really easy to pick on people and say, you know, that person’s not spending her time right.
- One of our software engineers went there for– I think she went for like eight weeks, almost the whole program, sat in their offices, helped them.
- I think being a single teen mother and coming through to the other side of that successfully is probably one of the hardest things that anyone can do in the world.
- Where we might miss her is the upper filters of our application process.
- But most other people say him or her or something like that.
- Well, she did a great job during that weekend in a lot of chaos, but people often see leaders in the crisis moments, good or bad.
- they could push your thinking in a new direction, that seems like a good thing to me, and I've also had this experience with AI where I, I had the experience of talking to a real expert in an important area and that changing how …
- She never thought of a world that didn’t have, you know, touch screens in them.
- But I think the key of her is not the little piece of hardware.
- I may know a lot of private information about you, but I understand when I can share that with him and when I can share that with her and that I should never share it with him.
- But a story that was told to me by my grandmother was about what happened.
- She didn’t want to.
- And I know you had been involved and his mother reached out to the case.
- She just reached out cold.
- She reached out cold.
- Now she’s much better at it than me.
- I’m sure she’ll figure it out.
- A kid growing up today will never be smarter than AI, but he or she will also never have understood a world where every product and service that they interact with is not really smart and really capable and really helpful.
- I think that a wise grandmother is still probably a much, much, much better choice for that.

## D. Thiel's *always*: a sample per frame

**other** (191)
- (2015) Writing is **always** such a dangerous thing.
- (2019) We're **always** told it's about to accelerate like crazy.
- (2021) But of course, science **always** thinks of itself as more fighting against dogmatism, and the scientists still think that they're in 1750, and they're the sort of Deist, free-thinking rationalists who are fighting against the system and the power, and in the sort of paradoxical, …
- (2015) A healthy attitude is **always** either something that’s milder.
- (2014) Yeah, it’s **always** over-determined, it’s some combination of all of the above.
- (2025) And so if you’re in a world where you think you’re on the winning side, you will **always** be able to get to rewrite the rules.

**self-habit (I always…)** (97)
- (2024) I **always** try to be more on the protect side.
- (2024) I’m **always** into these Georgist real estate theories, where if you’re not very careful, all the value in a place gets captured by this corrupt real estate group of people.
- (2025) And then the Christian addendum, I would **always** say, was that Marx Jesus Christ was the first person to actually do that, really, and started that whole process where you can think so much of it was calling into question the social institutions, the religious …
- (2025) I **always** have this riff where when people use “I’m in favor of science,” but I’m skeptical when people use the word science.
- (2015) I **always** think, “Why would people think that you would need a life mission or some extraordinary reason to want to live longer?” Part of it goes to these very strange psychological ways we deal with mortality, through a combination of acceptance and denial.
- (2025) And I **always** think one needs to interpret the Old Testament through the New Testament.

**existential (there's always a…)** (32)
- (2024) There's **always** a book I like to reference from 1910, the Great Illusion by Norman Angel.
- (2014) And so you know the – And so even though there’s **always** this sense that STEM, we need more STEMs for science technology, engineering, math.
- (2025) But no, I think there’s **always** a question, you know, how do we articulate, you know, some of these existential risks, some of the challenges we have, and they’re all framed this sort of runaway dystopian science text.
- (2019) It's targeted at the lower-middle class, at the deplorables, or whatever you want to call them, and it's a way to tell them that they will never get ahead, nothing will happen in their life and, and that's actually why a lot of people who …
- (2020) Well, I think it's unclear, I think there's **always** a lot of propaganda around all these buzzwords and so I think it's somewhat exaggerated, but yes of course, there's sort a continuation of the computer revolution where you'll have, you know, more powerful Leninist controls …
- (2014) And so it’s **always** this question – is it an external reality that’s made it hard or is it something in the culture that’s changed that makes us less ambitious, more risk-averse, you know more scared to try to do things?

**evaluative (it's always hard to…)** (21)
- (2025) It’s **always** hard to know exactly why.
- (2024) It’s **always** very hard to know, or maybe it’s sort of a Christian nihilistic view of the world or something like that.
- (2014) It was **always** worth going to the top college because you’d make more money and it would sort of seemingly make up for it.
- (2025) If I had to give a critique of Silicon Valley, it’s **always** bad at what the meaning of tech is.
- (2014) This is certainly one of the things that’s **always** very difficult calibrate in these businesses is how far does the growth go, how long does it keep going.
- (2014) But I think it’s **always** worth asking those questions.

**constancy (has always been…)** (2)
- (2021) Has **always** been somewhat libertarian, somewhat heterodox on health policy.
- (2024) Or the planet has **always** muddled through, so Greta’s wrong, and we shouldn’t really pay attention to her.

## E. Certainty and hedge in one sentence

**thiel** (216 hedged certainty markers)
- (2024) _I think_ it’s **always** a mistake for conservatives or anti-woke people to whitewash it too much.
- (2014) _I think_ -- _I think_ there is **always** this -- _I think_ there is always some -- some inspiration, some very heterodox idea that people don't think make sense.
- (2025) And then in that _sort of_ a context, _maybe_ science was also a way to find natural explanations when you’re in an archaic, scapegoating is **always** an explanation.
- (2025) Obviously there were ways people were very anti-Bush or there were _probably_ a lot of Republicans who were very deranged about Clinton in different ways, but **certainly** the way it happened with Trump was, _I think_, quite unprecedented.
- (2005) _I think_ that the alternatives to globalization are not going back to the world of the 1950s, in which **everything** is segregated by country or race or religion, or in _sort of_ a sectarian _kind of_ a way.
- (2025) I **always** didn’t want to exaggerate my abilities in these things, but _I think_ for a long time I had a keenly felt sense that there was some need to rethink Republican priorities.
- (2014) Well, here is a good example of a _somewhat_ unconventional solution that we came up with, where the conventional approaches to fraud were either, number one, that you had a human team that investigated **everything**.
- (2021) But the view I have is that it was _probably_ the thing that really made a good ending in Afghanistan impossible was the 20 years of epistemic closure of the lies we were telling ourselves about it, and they were these lies about nation-building, that **everything** was going wonderfully in …
- (2014) _I think_ it’s **always** the part that people are more uncomfortable because it suggests that there was some _sort of_ generational failure versus just external circumstances that are outside of people’s control.
- (2024) _Maybe_ these are _sort of_ paradox of globalization, like Hegelian thought is **always** thesis-antithesis-synthesis.
- (2020) _I think_ **always** extreme optimism, extreme pessimism, are both equally wrong.
- (2019) So _I think_ it has to **always** be coupled a little bit to...
- (2024) And of course, _I don't know_ how **literally** one should take these biblical accounts, but in the biblical accounts, the Antichrist comes first because people are more scared of Armageddon than the Antichrist, _perhaps_.
- (2020) I would say that there is a question how much innovation is actually happening that I **always** come back to, where I'm _somewhat_ on the _sort of_ side that we've had generally limited progress in technology and science the last 50 years.
- (2022) I, _I think_, _I think_, you know, _I think_ we have to, look, _I think_, you know, I **always**, I always think the, you know, the right, broadly, is, it's a very ragtag Rebel Alliance.
- (2025) And _maybe_ there’s, _maybe_ there’s some way you can have a feudal society in which things are **always** static and stuck or _Maybe_ there’s some way you can shift to some radically different society, but it’s not the way the Western world, it’s not the way the United States has …

**altman** (190 hedged certainty markers)
- (2025) But _I guess_ what I would've naively thought a decade ago is the day that we had a model as powerful as our most powerful model, now **everything** was gonna change, and now _I think_ that was a naive take.
- (2023) _I think_ that I mean, _maybe_ you should at some points along the way, but, like, long term that's **clearly** not the answer.
- (2026) I _kind of_ can’t believe this happened to me, but I **always** thought it was awesome.
- (2025) And _I think_ AI really does **totally** open the playing field for something completely new.
- (2026) It was like, “Okay, AGI, _maybe_ 100 years from now, _maybe_ **never**.
- (2024) _I think_ with many **fundamentally** new things, you start fumbling through the dark and you make some assumptions, most of which turned out to be wrong.
- (2025) And we’ve _probably_ **never** seen it change this much.
- (2018) _I think_ it’s **always** easy to pick on people and say, you’re not working on a cure for cancer.

Suggested codes for the CSV: `A` apocalyptic/eschatological · `M` mortality as a problem to solve · `S` stagnation/no future · `G` Girardian mob/scapegoat · `W` woman as threat (red) · `W+` woman idealised (white) · `B` body · `X` sex/sexuality · `D` dead or topical use, not worth reading.
