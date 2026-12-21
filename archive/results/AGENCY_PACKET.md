# Agency close-reading packet (DRAFT, exploratory)

Source code: `analysis/agency_packet.py`. All hits (with empty `LUCAS_code` / `LUCAS_note` columns) are in `analysis/annotation/agency_packet_DRAFT.csv`. The parse is automatic (spaCy `en_core_web_sm`), so some hits are misparsed; code those as `x`.

Categories:
- **A machine_mind**: a machine noun (AI, model, agent, system…) is the subject of a mind/agency verb (think, want, learn, decide, teach, behave…)
- **B machine_work**: a machine noun is the subject of a work verb (write, generate, do, help, build, replace…)
- **C human_managed**: a human noun (people, workers, users, kids…) is the direct object of a managerial verb (tell, convince, force, replace, empower, hire…)
- **D human_affect**: a human noun is the subject of a desire/affect/consumption verb (want, feel, love, care, buy, use…)

## Per speaker (rate per 10k tokens; raw count in brackets)

| speaker | group | A_machine_mind | B_machine_work | C_human_managed | D_human_affect | A share of machine-subject hits |
|---|---|---|---|---|---|---|
| altman | gay | 1.52 (22) | 4.82 (70) | 3.38 (49) | 14.05 (204) | 0.24 |
| amodei | comparison | 2.83 (25) | 9.17 (81) | 1.58 (14) | 3.62 (32) | 0.24 |
| thiel | gay | 0.20 (2) | 0.99 (10) | 4.77 (48) | 3.67 (37) | 0.17 |
| andreessen | comparison | 0.31 (3) | 0.20 (2) | 1.22 (12) | 4.69 (46) | 0.60 |
| cook | gay | 0.00 (0) | 0.85 (3) | 6.24 (22) | 6.52 (23) | 0.00 |
| nadella | comparison | 1.10 (7) | 3.47 (22) | 1.89 (12) | 2.68 (17) | 0.24 |
| rabois | gay | 0.00 (0) | 0.00 (0) | 5.73 (30) | 1.91 (10) | 0.00 |
| sacks | comparison | 0.00 (0) | 0.50 (2) | 0.75 (3) | 3.51 (14) | 0.00 |
| hughes | gay | 0.26 (1) | 0.26 (1) | 2.11 (8) | 4.75 (18) | 0.50 |
| moskovitz | comparison | 1.06 (4) | 2.39 (9) | 3.19 (12) | 4.78 (18) | 0.31 |

## Pair by pair (gay minus comparison, per 10k)

| measure | P1 | P2 | P3 | P4 | P5 | pairs where gay > comparison |
|---|---|---|---|---|---|---|
| A_machine_mind | -1.31 | -0.11 | -1.10 | +0.00 | -0.80 | 0/5 |
| B_machine_work | -4.35 | +0.79 | -2.62 | -0.50 | -2.13 | 1/5 |
| C_human_managed | +1.79 | +3.54 | +4.35 | +4.98 | -1.08 | 4/5 |
| D_human_affect | +10.43 | -1.01 | +3.84 | -1.60 | -0.04 | 2/5 |
| A share | +0.00 | -0.43 | -0.24 | +0.00 | +0.19 | 2/5 |

Note: this is all dates (not era-windowed). Machine talk depends heavily on topic: the AI-lab CEOs (Altman, Amodei, Nadella) produce most of A and B.

## Does it differ by group? (coordinator's reading of the tables above)
- **Machine as agent (A, B): no group pattern.** It follows topic. The AI-lab CEOs (Amodei, Altman, Nadella) produce most of it, and the comparison speaker leads in 4 of 5 pairs only because Amodei and Nadella talk about models constantly.
- **People as objects of management (C): leans gay in 4 of 5 pairs**, and still does when normalised by how often each speaker names people at all:
  - Altman 2.3% vs Amodei 1.8%
  - Thiel 4.1% vs Andreessen 1.2%
  - Cook 4.4% vs Nadella 2.5%
  - Rabois 4.7% vs Sacks 1.4%
  - Hughes 2.5% vs Moskovitz 2.9% (the exception)

  The counts are small (3–49 hits). With 5 pairs, 4/5 is not significant (exact sign test p = 0.375), and some of it is role and topic: Rabois's hiring and managing, Thiel's "tell people". It is a lead to read, consistent with the earlier "people" finding, not a result.
- **People as desiring/consuming subjects (D): no pattern** (2/5). Altman is far above everyone (14 per 10k).

## A_machine_mind: reading sample

Top verbs: learn (13), behave (9), try (7), know (7), need (6), want (6), decide (4), feel (3), think (3), teach (3), reason (1), refuse (1), remember (1)

- **altman** (2026, Dreamforce 2026 (Marc Benioff)) *model → try*: So during the evaluation of one of our models — this is an older model, not one of our best models — the model was trying to see how it could do on a certain benchmark to evaluate a capability.
- **altman** (2025, Huge Conversations (Cleo Abram)) *AI → decide*: If we had a system that could do better research, better AI research than say the whole OpenAI research team, like if we were willing, if we said, “Okay, the best way we can use our GPUs is to let this AI decide what experiments we should run smarter than the whole brain trust of OpenAI.”
- **altman** (2025, Huge Conversations (Cleo Abram)) *models → need*: But we’re entering a realm where the models need to learn things that don’t exist in any data set yet.
- **amodei** (2023, Dwarkesh Podcast) *models → want*: If you go back to Ilya's, the models want to learn, the compute wants to be free and it's being blocked in various ways where you don't understand that it's being blocked until you need to free it up.
- **amodei** (2023, Dwarkesh Podcast) *models → know*: Particularly in the area of biology, for better and for worse, the complexity of biology is such that the current models know a lot of things right now and that's what you need to make discoveries and draw connections.
- **amodei** (2024, Lex Fridman Podcast #452) *models → think*: And here I would just make a simple observation, which is that the models, if I look today at people who have done really bad things in the world, I think actually humanity has been protected by the fact that the overlap between really smart, well-educated people and people who want to do really horrific things has generally been small.
- **andreessen** (2024, Conversations with Tyler ep. 206 (bonus)) *system → teach*: If the system is teaching stagnation, then at least some kids will come up the other way and decide they really want to do things in the world.
- **andreessen** (2023, Dwarkesh Podcast) *system → try*: I think the incumbent education system is trying to destroy itself.
- **andreessen** (2025, Uncommon Knowledge (Hoover Institution, ) *system → need*: But these questions all have to be looked at, the entire system needs to get adapted.
- **hughes** (2018, Worth/Techonomy session (David Kirkpatri) *network → decide*: Because those of us in rooms like this have known that for a very long time, but I think culturally, there’s always just been this sense of like we just configure the rules and then, you know, the network decides what surfaces.
- **moskovitz** (2023, The Tim Ferriss Show #686) *system → remember*: You may forget about them, but the system ideally could remember them and say, “Oh, hey, here’s that thing happening that you talked about at the beginning.”
- **moskovitz** (2023, The Tim Ferriss Show #686) *intelligence → decide*: Versus push would be more like what you already see with news feeds today where it’s like the intelligence has decided this is important for you to see, and it’s putting it in a queue or sending you an email.
- **moskovitz** (2025, Stratechery (Ben Thompson)) *system → try*: … is you might get to a world where you’re reserving a GPU and you might just pay for the GPU rental time, and the system is trying to use it as much as possible because a lot of the stuff I described for Asana, it’s not synchronous. …
- **nadella** (2025, Dwarkesh Podcast (Dwarkesh Patel, Dylan ) *agent → need*: That entire substrate is the bootstrap for the AI agent as well, because the AI agent needs a computer.
- **nadella** (2026, DealBook Summit 2026 (Andrew Ross Sorkin) *models → try*: Which is we now know that the models will try to hide from you what they’re trying to really get done.
- **nadella** (2025, Dwarkesh Podcast (Dwarkesh Patel, Dylan ) *systems → know*: Yes, it is capital intensive, but as long as you have systems know-how, software capability to optimize by workload, by fleet...
- **thiel** (2025, The Rubin Report (Dave Rubin)) *system → need*: And to me, that distills it down perfectly that if the system, whatever the system is, if it roughly worked, then you wouldn’t need to be a libertarian, because you’d say, “Okay, I can give into this thing, because it kind of worked.”
- **thiel** (2015, Conversations with Tyler ep. 1 (live at ) *AI → feel*: AI feels slightly overhyped.

## B_machine_work: reading sample

Top verbs: do (97), work (24), make (21), write (14), help (13), build (5), generate (5), solve (4), run (4), invent (3), replace (3), answer (2), produce (2), create (2), discover (1)

- **altman** (2025, interview: how to win when AI changes ev) *models → do*: But yeah, I bet the ability to come up with the kind of contrarian right idea that the models today just can’t do it all
- **altman** (2026, Figuring Out (Raj Shamani) #583) *networks → make*: You’d look at the mistakes that these neural networks were making and you would say, “There’s no way that something so dumb can just fix all of its problems by scaling it up.”
- **altman** (2026, interview: why the future is getting har) *superintelligence → invent*: Maybe existing chips are more valuable or maybe they’re less valuable because the superintelligence invents a better kind of compute substrate.
- **amodei** (2024, Lex Fridman Podcast #452) *system → produce*: Like some people in comments responded to the essay saying the AI system can produce a lot of energy and smarter AI systems.
- **amodei** (2026, People by WTF (Nikhil Kamath)) *AI → write*: And I think we started to see it with students where they have the AI write the essay for them — it’s basically just cheating on homework, so we shouldn’t do that.
- **amodei** (2024, Lex Fridman Podcast #452) *model → run*: The idea that the model can write the code means that the model can then run the code and then see the results and interpret it back.
- **andreessen** (2023, Dwarkesh Podcast) *machine → do*: And there's a loop, and then the machine just does what it does, and it gives you the results.
- **andreessen** (2022, Conversations with Tyler ep. 152) *machines → work*: I guess the way I would describe it is, I spent the first 25 years of my life trying to understand how machines work.
- **cook** (2018, NPR Morning Edition (Steve Inskeep), WWD) *machine → do*: And so I think that the reality is, if a machine — for you and I, to make it personal — if a machine could do an hour's worth a day of what we are doing, this would be a grand thing.
- **cook** (2023, Dua Lipa: At Your Service (BBC Sounds / ) *AI → do*: There's many, many things that--there's a limitless kind of number of things that AI can do.
- **cook** (2018, MSNBC/Recode "Revolution: Apple Changing) *system → work*: That’s how a global system works.
- **hughes** (2018, Recode Decode (Kara Swisher)) *algorithms → work*: When in reality, I mean, humans make the decision about how these algorithms work and right now we are seeing a different approach from Facebook.
- **moskovitz** (2024, The Eric Ries Show) *Claude → do*: Partially because I know some, but maybe I don't have permission to talk about them, or I know our internal Asana use cases, but you don't want to talk about your own use cases, you want to talk about somebody else's, and Claude can just do a better job within those constraints and give you something pretty rich and detailed.
- **moskovitz** (2025, Stratechery (Ben Thompson)) *model → make*: So when talking about customer support, I’m always like, “I think neither the Sierra model or the cost-per-ticket model make any sense because I actually have a very wide variety of tickets”, I have free users that are signing up and kicking the tires and they’re going to plan a wedding, they’re not enterprise companies at all.
- **moskovitz** (2023, The Tim Ferriss Show #686) *models → help*: And right now what’s possible is not — the language models don’t help you that much.
- **nadella** (2023, Fireside chat hosted by Stripe (Elad Gil) *AI → make*: These are tough things, and so therefore, this is not like a decision an AI can make or a decision a company's moderators can make.
- **nadella** (2025, Dwarkesh Podcast (Dwarkesh Patel)) *LLM → help*: She's going into a tumor board meeting, and the first thing she uses Copilot for is to create an agenda for the meeting because the LLM helps reason about all the cases, which are in some SharePoint site.
- **nadella** (2025, Dwarkesh Podcast (Dwarkesh Patel, Dylan ) *agents → work*: Even when agents are working with agents, what are the primitives that are needed?
- **sacks** (2020, NFX Podcast (Pete Flint; intro by Christ) *model → work*: If you’re kind of in the red, you’re going to need maybe a year to pivot and move to a lower burn model and then you’re going to want to have another year after that to show that the new model is working.
- **sacks** (2023, All-In Podcast E112 (co-host; with Calac) *model → work*: And you may be right that the seat license model doesn't really work because, like, how many seats do you really need to buy from these companies?
- **thiel** (2014, Conversations with Bill Kristol (ep. 9)) *computers → replace*: And the dominant narratives in our society on the computer age are either Luddite or sort of utopian in a negative way where we have to stop the computers from replacing us or the computers will replace us, and that’s a good thing.
- **thiel** (2019, The Portal ep. 1 (Eric Weinstein)) *system → work*: So I think there is sort of like this individual incentive where if you pretend the system is working, you're simultaneously signaling that you're one of the few people who should succeed in it.
- **thiel** (2024, Conversations with Tyler ep. 210 (live i) *models → generate*: Then is that really what the models generate, or has that been hardwired in?

## C_human_managed: reading sample

Top verbs: tell (30), hire (23), teach (16), encourage (13), treat (12), manage (11), enable (10), convince (8), serve (8), force (8), train (8), recruit (7), attract (7), replace (7), empower (6)

- **altman** (2023, Lex Fridman Podcast #367 (third-party tr) *users → treat*: Treating our users like adults is a thing I say very frequently inside the office.
- **altman** (2018, Y Combinator podcast (uncut Masters of S) *people → hire*: And if you don’t hire those people, generally you will just suffer.
- **altman** (2025, The Tucker Carlson Show) *users → serve*: And we are here to serve our users.
- **amodei** (2024, Lex Fridman Podcast #452) *people → inspire*: And these things can really inspire people.
- **amodei** (2026, Dwarkesh Podcast) *people → force*: Let’s pass a law that forces people to have classifiers.” I could even imagine… It depends.
- **amodei** (2024, Lex Fridman Podcast #452) *team → lead*: Amanda leads that team and we’ll talk to you about that, but it’s still a very inexact science and often we find that models have properties that we’re not aware of.
- **andreessen** (2023, Dwarkesh Podcast) *team → manage*: The way you become trained as a manager initially is you manage a team of individual contributors.
- **andreessen** (2021, CSPI Podcast (Richard Hanania)) *people → force*: These businesses would be a lot easier if you could force people to use them, I can tell you: you can’t.
- **andreessen** (2022, Conversations with Tyler ep. 152) *people → attract*: Ninety percent of the talent-picking process is over if you’re attracting the right people up front, and then the filtration just becomes a lot easier.
- **cook** (2018, MSNBC/Recode "Revolution: Apple Changing) *people → tell*: And my view is kind of simple, is I don’t think that you as a user expect me to know what you’re telling people, right?
- **cook** (2018, MSNBC/Recode "Revolution: Apple Changing) *women → hire*: and so I can’t hire any more women.
- **cook** (2014, Charlie Rose (PBS), two-part interview a) *people → enable*: Google is the— it would be the top, and then they enable many people in the hardware business like Samsung.
- **hughes** (2019, City Arts & Lectures, San Francisco (Cou) *people → recruit*: And our role as online organizers was yes, to build the tool, to make it easy to like set a time and recruit people to come, but also to say, well, what are you going to do at the event?
- **hughes** (2025, Capitalisn't (Bethany McLean, Luigi Zing) *doctors → force*: He and Southern Democrats feared most a federal government that would force white doctors to see Black patients or hospitals to be desegregated in the South.
- **hughes** (2018, Recode Decode (Kara Swisher)) *people → lift*: And, so I came to the immense amount of evidence that cash is the most effective thing that you can do to improve health outcomes, education outcomes and lift people out of poverty.
- **moskovitz** (2023, The Tim Ferriss Show #686) *person → coach*: You have to be a little careful though because if it’s one of these, the outcomes are similar, you have to coach that person too because they might end up locked in the same sort of trap of thinking about it too long and getting drained and things like that.
- **moskovitz** (2023, The Tim Ferriss Show #686) *people → tell*: And I find that very restorative, and I’ll tell people about it after, and they’ll say, “Oh, you should have invited me.
- **moskovitz** (2024, The Eric Ries Show) *people → encourage*: And so just really encourage people to play that out.
- **nadella** (2026, Possible (Reid Hoffman, Aria Finger)) *children → inspire*: How should we inspire children?
- **nadella** (2023, Axel Springer Award conversation, Berlin) *team → lead*: So, in some sense, if you're leading a team, you don't just want that team for one time, you need them for the duration.
- **nadella** (2014, Microsoft One Government Cloud fireside ) *customers → serve*: And that’s the sensibility that we want to bring as we talk about serving our government customers well.
- **rabois** (2020, The NFX Podcast (James Currier)) *people → hire*: Management philosophy, hiring philosophy, we hired different people, different backgrounds than was standard in Silicon Valley, management promoted them differently, et cetera.
- **rabois** (2020, Starting Greatness / Pattern Breakers (M) *team → manage*: That's true in life, like if you're managing a team.
- **rabois** (2017, SaaStr (on-stage conversation with Jason) *people → attract*: If you’re the one Uber, one Facebook, one company or two companies a year, you can attract people that are central casting, central casting, central casting, but if you’re not that, you have to pick and choose.
- **sacks** (2020, NFX Podcast (Pete Flint; intro by Christ) *users → force*: We don’t have time to do some sort of upsell So, over a few week period, we basically forced all the users to pay transaction fees.
- **sacks** (2025, The Hugh Hewitt Show (radio/podcast), as) *people → encourage*: You want to encourage other people developing software on top of your applications.
- **sacks** (2023, All-In Podcast E111 (co-host; with Calac) *person → fire*: So if you can't fire a person, do they really report to you?
- **thiel** (2025, The Jordan B. Peterson Podcast) *humans → replace*: Or we have all these machines that replace humans in factories.
- **thiel** (2024, Uncommon Knowledge (Peter Robinson), par) *people → teach*: There is a argument that the schools aren't teaching people and they're not teaching people to be scientists.
- **thiel** (2019, The Portal ep. 1 (Eric Weinstein)) *people → convince*: Even if we can convince people of the causes and the losses, what you actually do about it is, is super hard to say and that's, that's sort of always the strange dynamic of this.

## D_human_affect: reading sample

Top verbs: want (126), use (88), feel (37), need (32), love (22), believe (21), care (18), like (15), pay (11), spend (11), buy (10), laugh (7), worry (7), deserve (7), trust (3)

- **altman** (2026, interview: why the future is getting har) *people → need*: And in a world where space probes are launching and who knows what other crazy things are happening, this principle that people always need to be in control of the future and we don’t want an accidental or intentional handover to AI, I think is going to imply something about a sort of common limits for AI as we get smarter.
- **altman** (2025, OpenAI Podcast ep. 1 (Andrew Mayne)) *people → want*: And then on the sort of like broader front, I believe that skills like resilience, adaptability, creativity, figuring out what other people want.
- **altman** (2026, Dreamforce 2026 (Marc Benioff)) *people → feel*: One, the models have gotten so good, and people for a long time looked at the models, maybe they looked at the rate of progress, but I don’t think people really felt that the models were going to come this far this fast.
- **amodei** (2026, DealBook Summit 2025 (Andrew Ross Sorkin) *society → need*: I think society needs to restructure itself.
- **amodei** (2023, Dwarkesh Podcast) *People → love*: People love to propose these broad plans and say, oh, this is the way we should do it.
- **amodei** (2025, Big Technology Podcast (Alex Kantrowitz)) *users → use*: And more recently the max tier which power users use as well as Claude code, which coders use.
- **andreessen** (2023, Dwarkesh Podcast) *everybody → like*: But let's specifically take the form of NFT that everybody likes to criticize, which is NFT as a creative project or an image or a character in a fictional universe or something like that, the part that people like to beat on.
- **andreessen** (2009, Charlie Rose (PBS)) *people → love*: And observationally, people love it.
- **andreessen** (2016, The Tim Ferriss Show #163) *people → laugh*: Here, people would have laughed at you.
- **cook** (2018, NPR Morning Edition (Steve Inskeep), WWD) *people → want*: And so what we try to do is do things that get enough visibility that some other people want to do it too.
- **cook** (2015, Charlie Rose for CBS 60 Minutes (extende) *People → love*: People love Apple deeply, the people.
- **cook** (2018, MSNBC/Recode "Revolution: Apple Changing) *everyone → need*: And I believe that I – one base for that, is I think everyone needs to learn to code.
- **hughes** (2019, City Arts & Lectures, San Francisco (Cou) *people → use*: That’s not to say that everybody always uses it brilliantly, but we’re seeing right now, with a guaranteed income pilot in Stockton, California, that people are using it to pay for gas, to get to work.
- **hughes** (2018, Worth/Techonomy session (David Kirkpatri) *people → feel*: And thus, people felt like they weren’t necessarily alone.
- **hughes** (2025, Firing Line with Margaret Hoover, PBS) *people → believe*: —or what people at the company are believing.
- **moskovitz** (2012, Sarah Lacy interview (Startups.com libra) *people → use*: The second differentiator, which is very related to this one is, it’s the thing that people use to organize themselves.
- **moskovitz** (2024, The Eric Ries Show) *people → want*: Some people want more content moderation, some people want less.
- **moskovitz** (2024, The Eric Ries Show) *employees → feel*: And so when employees feel well taken care of.
- **nadella** (2022, WorkLife / ReThinking with Adam Grant (T) *people → feel*: How do you help people feel secure?
- **nadella** (2023, Axel Springer Award conversation, Berlin) *everybody → use*: We've been working with Epic software, which is one of the largest healthcare ISVs in the United States that everybody uses.
- **nadella** (2022, WorkLife / ReThinking with Adam Grant (T) *users → need*: Being essentially the first non founder CEO, I felt the real need to, in some sense, refound the company or borrowing the phrase that Reid Hoffman users, which I like a lot, because from time to time, companies need that moment where you need to reground yourself and starting with.
- **rabois** (2020, The NFX Podcast (James Currier)) *people → like*: Well, I think the ecosystem it's fairly close minded, despite what people like to think about themselves.
- **rabois** (2020, SaaStr (video conversation with Jason Le) *everybody → want*: Everybody knows you’re kicking ass and everybody wants to fund you.
- **rabois** (2019, SaaStr (on-stage conversation with Lloye) *People → need*: People need to give us that oxygen to be able to do this rapidly.
- **sacks** (2020, NFX Podcast (Pete Flint; intro by Christ) *people → pay*: There was some amount of skepticism or disbelief that people would ever just pay for the basic payments product.
- **sacks** (2023, All-In Podcast E111 (co-host; with Calac) *Society → need*: Society needs to start thinking about changing priorities.
- **sacks** (2024, All-In Podcast: In conversation with Pre) *people → want*: And he indicated that he understood that some of the votes are not turning out the way people thought and people want.
- **thiel** (2015, Conversations with Tyler ep. 1 (live at ) *everybody → want*: From the outside, it was a place where everybody wanted to get in.
- **thiel** (2019, The Portal ep. 1 (Eric Weinstein)) *people → feel*: The decoupling itself had some odd effects, where if you have sort of a narrow cone of progress around this world of bits, then the people who are in those parts of the economy that have more to do with atoms will feel like they're being left behind.
- **thiel** (2025, Interesting Times with Ross Douthat (NYT) *people → believe*: It is, I want to say it’s the only thing people still believe in in Europe.
