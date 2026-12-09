# Stage 3 report: Marc Andreessen (`andreessen`, comparison, P2)

Status: collection done. 12 documents, **98,147 tokens**, all publisher transcripts (`published`), none third-party. verify: 0 errors; verbatim 72/72.

## 1. Documents

| doc_id | date (basis) | venue / interviewer | quality | tokens |
|---|---|---|---|---:|
| andreessen_charlierose_1996 | 1996-10-16 (air date, charlierose.com guest page) | Charlie Rose (PBS) | published (caption-derived) | 6,109 |
| andreessen_charlierose_2000 | 2000-02-10 (air date) | Charlie Rose | published (caption-derived) | 2,924 |
| andreessen_charlierose_2009 | 2009-02-19 (air date) | Charlie Rose | published (caption-derived) | 11,035 |
| andreessen_charlierose_2012 | 2012-06-27 (air date) | Charlie Rose | published (caption-derived) | 6,879 |
| andreessen_charlierose_2012b | 2012-11-21 (air date) | Charlie Rose, Facebook episode (Auletta, Sandberg segments dropped) | published (caption-derived) | 3,091 |
| andreessen_a16z_2014_explain1 | 2014-08-25 (publication) | a16z Podcast, with Ben Horowitz, host Michael Copeland | published | 2,859 |
| andreessen_ferriss163 | 2016-05-29 (episode release; transcript page is dated 2018-01-02) | Tim Ferriss Show #163 | published | 12,337 |
| andreessen_hanania_cspi | 2021-08-16 (publication) | CSPI Podcast, Richard Hanania (lightly edited transcript) | published | 13,321 |
| andreessen_cwt152 | 2022-04-14 (recording) | Conversations with Tyler ep. 152 | published | 9,952 |
| andreessen_dwarkesh | 2023-02-01 (publication) | Dwarkesh Podcast | published | 13,564 |
| andreessen_cwt206 | 2024-01-30 (recording; live at a16z American Dynamism Summit) | Conversations with Tyler ep. 206 | published | 5,279 |
| andreessen_hoover_uk | 2025-01-09 (recording, corrected year; see §5) | Uncommon Knowledge, Peter Robinson (read-aloud manifesto excerpt removed) | published | 10,797 |

**Totals:** published 98,147 (12 docs); third-party 0.
**Earliest date: 1996-10-16. Latest: 2025-01-09.** Substantial material (>= 2k tokens per doc) exists from 1996 on, so Andreessen does not constrain the P2 era window; Thiel's earliest date will set it.
By decade: 1990s 6.1k, 2000s 14.0k, 2010s 25.2k (2012–2016), 2020s 53.0k. Gap: 2017–2020 (nothing with a publisher transcript found that fit under the cap).

Within-speaker splits are dropped project-wide, so there is no before/after table here.

## 2. Checks

- `verify.py --shard andreessen --verbatim 6`: 12 rows, 0 errors, 0 warnings; **72/72** passages verbatim (`results/checks/verbatim_log_andreessen.tsv`).
- Diarization: label counts and first/last 3 kept turns read for all 12 documents (output appended below). Captured-turn words vs page words: 85–97% per page; the rest is page chrome.
- Problems found and fixed:
  1. **Charlie Rose caption debris.** The publisher's transcripts are caption-derived and contain spurious "labels" made of title-cased caption text (`Ok:`, `Aol Shareholder:`, `Ibm During The Summer:`). In context the text under them is sometimes Rose and sometimes Andreessen, so the parser assigns it to `UNATTRIBUTED (caption label debris)`, which is never kept (2–10 segments per episode). A debris label that ends with a real speaker's name (`I. Marc Andreessen:`) is given to that speaker. One inline `>>` speaker change inside an Andreessen entry (2000) let a Rose question leak ("What was your job?"); text after an inline `>>` is now unattributed too. After the fix, a scan of question sentences in the kept Charlie Rose text found only Andreessen's own rhetorical or tag questions.
  2. **Caption alignment.** Speaker changes in these captions sometimes fall mid-sentence (e.g. "In 1990, I was actually working at" / next entry). That can't be repaired without the audio. The effect is a few words per change, not whole turns.
  3. **Re-airs.** Charlie Rose re-aired the 2012 interview in three later compilations, and part of the 2009 interview in another. An 8-gram overlap check removed them (see §4). 2012b has no overlap with 2012.
  4. **Read-aloud manifesto removed (Lucas, 2026-12-09).** Andreessen's last Uncommon Knowledge turn read an excerpt of his written Techno-Optimist Manifesto aloud. The 4 quoted passages are removed with `drop_text` in the sources file. His own spoken words around them stay as separate paragraphs ("Love to." / "This is really key point today."). This removed 144 tokens. Last 3 kept turns re-read: "Yes, 100%, no question…" / "Love to. This is really key point today." / "Peter, a pleasure."
  5. Ferriss copyright notice ("WHAT YOU'RE WELCOME TO DO:") and Hoover video clips (Reagan ad, Friedman, Gore, Letterman, Trump) are under their own labels and dropped. Host outros are dropped with the host's turns.

## 3. Parsers

New plugin `scripts/site_parsers/andreessen.py`:
- `andreessen_charlierose`: charlierose.com `/video/transcripts/<id>`. This is the publisher's transcript endpoint that the video page loads; it is plain HTML with no login. The markup is `<dl><dt>time<dd><a>Name:</a><span>…`. Debris handling is described in §2.
- `andreessen_plain`: plain-text labels from a `label_regex` in the sources file (`Marc:` on a16z 2014; `>> Marc Andreessen:` on hoover.org), reading only `<p>` that share a parent with labelled paragraphs. Optional `drop_text` removes exact passages that aren't the speaker's own words; any remainder of the paragraph becomes its own paragraph, so verbatim sampling (which stays inside one paragraph) still matches the raw page. The existing `labels` parser needs bold or ALL-CAPS labels, so it doesn't fit these pages.

Existing parsers were used as-is: `cwt`, `substack_transcript` (Dwarkesh), and `labels` (Ferriss: `div.entry-content`; Hanania: `div.body.markup`). No shared-script bugs.

## 4. Skipped sources

| source | reason |
|---|---|
| Lex Fridman #458 (2025-01-26), lexfridman.com/marc-andreessen-2-transcript/ | **Venue-comparison reserve** (Lucas, 2026-12-09: stays out of the main corpus). Token cap. It parsed cleanly: 38,792 tokens, 27% of the corpus from one document, and the total would have been ~137k. 2025 is covered by Hoover. Listed under `dropped:` as a reserve. |
| Lex Fridman #386 (2023) | lexfridman.com/marc-andreessen-transcript/ returns 404 (no transcript) |
| Huberman Lab (2023), hubermanlab.com (published, labelled) | token cap (~25k est.); page says the transcript is "under human review"; reserve |
| Cheeky Pint (Stripe, John Collison, with Charlie Songhurst), cheekypint.substack.com | token cap; labelled `Marc (hh:mm:ss):`; reserve |
| David Senra (davidsenra.com) | token cap; `[Marc Andreessen]` labels; reserve |
| Stratechery interview (2023) | token cap; interviewer turns are unlabelled (only `MA:` is marked), so it would need its own parser |
| singjupost: Stanford GSB "Big Breakthrough Ideas" (2014) | third-party; 2014 is already covered by a published source; labels are header paragraphs (would need a parser) |
| Erik Torenberg Substack interview | edited excerpt; some interviewer text is unlabelled |
| Charlie Rose 15979 (2011, with Eric Schmidt) | ~1k Andreessen words, under the 2k floor |
| Charlie Rose 17145, 20983, 22042 / 22260 | re-airs of the 2012 / 2009 interviews (41–100% 8-gram overlap) |
| Fortune 2013 (Lashinsky, with Horowitz) | under the 2k floor (short) |
| Joe Rogan #2010 / #2234 / #2501 | no publisher transcript; third-party copies are on podscripts/happyscribe (happyscribe returns 403) with doubtful labels. Not taken. |
| a16z.com podcast pages since ~2019 | episode pages carry no transcript; only AI third-party sites (podscripts, ulisten, audioscrape) |
| Smithsonian 1995 oral history (americanhistory.si.edu) | 403 |
| The Free Press (Bari Weiss), Knowledge Project (fs.blog), Ross Douthat (NYT) | paywalled or members-only; Douthat not tried (paywalled per CLAUDE.md) |
| Invest Like the Best, Uncapped (Jack Altman) | not pursued: cap reached; Uncapped only on a third-party site |
| Andreessen essays, a16z blog posts | excluded genre |

## 5. Decisions (resolved by Lucas, 2026-12-09)

1. Lex #458 stays out of the main corpus, kept under `dropped:` as a venue-comparison reserve.
2. The Charlie Rose transcripts stay, coded `published`. They are caption-derived, with debris labels and some mid-sentence speaker-boundary errors (§2).
3. The Uncommon Knowledge date 2025-01-09 is confirmed. The page says "Recorded on January 9, 2024", but the content (the Nov 2024 election, the incoming Trump administration) and the 2025-01-14 feed date fix the year. The note is kept.
4. The read-aloud Techno-Optimist Manifesto excerpt is removed, and his own surrounding words are kept (§2 item 4). The removal is noted in the document's `notes`.

Still open (no action needed):
- Hanania's transcript is "lightly edited" by the host. It is coded `published`.
- Venue confound: 5 of 12 documents (30k tokens) are Charlie Rose, and all of the 1990s–2000s material is Charlie Rose, so era and interviewer are confounded for the early years.

## Appendix: diarization check output (`diarize.py --check andreessen`)

Every document's first/last 3 kept turns were read. They open with greetings or answers to the first question and close with thanks or a final answer. No host text was found in kept turns after the `>>` fix.

```
### andreessen_charlierose_1996
labels (turns): {'Charlie Rose': 200, 'Marc Andreessen': 199, 'UNATTRIBUTED (caption label debris)': 2}
kept turns: 199 / 401; unmatched labels dropped: ['Charlie Rose', 'UNATTRIBUTED (caption label debris)']
teaser_paras_dropped: 0
first kept turns:
- [Marc Andreessen] Thanks.
- [Marc Andreessen] Sure. What this is about is that, as it turns out, that in '96 and '97, the market for software like this is in businesses and businesses are using this now to solve real business problems, using this to manage their sal…
- [Marc Andreessen] Sure. They need an Intranet-- they need an Intranet, specifically, for two reasons. One is because every company now needs to have an internal network that ties together its people--
last kept turns:
- [Marc Andreessen] What kind of (unintelligible)
- [Marc Andreessen] I know! Hey, they set that up. They brought the chair. They did everything.
- [Marc Andreessen] You bet. Thank you.

### andreessen_charlierose_2000
labels (turns): {'Charlie Rose': 68, 'Marc Andreessen': 72, 'UNATTRIBUTED (caption label debris)': 6}
kept turns: 72 / 146; unmatched labels dropped: ['Charlie Rose', 'UNATTRIBUTED (caption label debris)']
teaser_paras_dropped: 0
first kept turns:
- [Marc Andreessen] Well, it seems like it's another step in the evolution of the Internet from sort of a-- a-- a playground for academics and scientists to a real business environment. We've seen a series of these over the last several yea…
- [Marc Andreessen] Right.
- [Marc Andreessen] Yeah, well, it's sort of the Internet equivalent of sort-of driving by a storefront and throwing a brick through the window.
last kept turns:
- [Marc Andreessen] Yeah, although I tend to get into things really deeply. So, if Netscape were still independent, I would definitely still be at Netscape. And so this one could go for years and years and years and years, I think, if we re…
- [Marc Andreessen] It's not a motivation really. It's a kind of a way of keeping score. And it's-- it's-- it's a-- it's a-- it's a nice side effect. But the way I look at it is the more money I make, the more money I can eventually give aw…
- [Marc Andreessen] Good-- good to--

### andreessen_charlierose_2009
labels (turns): {'Charlie Rose': 331, 'Marc Andreessen': 333, 'UNATTRIBUTED (caption label debris)': 10}
kept turns: 333 / 674; unmatched labels dropped: ['Charlie Rose', 'UNATTRIBUTED (caption label debris)']
teaser_paras_dropped: 0
first kept turns:
- [Marc Andreessen] Thank you.
- [Marc Andreessen] I don't think there are nexts. Like, for example, there's IBM, and then people said who is the next IBM? And there never was the next IBM. I don't think -- Google is a totally different business than Microsoft.
- [Marc Andreessen] IBM was not the next IBM. Microsoft was the next IBM. Google -- Google is its own company. It's a fantastic company. It's its own company with its own model. Facebook is a fantastically successful company with a huge amo…
last kept turns:
- [Marc Andreessen] Actually, it abbreviates to A to Z.
- [Marc Andreessen] So we get listed first in the Yellow Pages. We might also have a tow truck. We're not sure yet.
- [Marc Andreessen] Thank you.

### andreessen_charlierose_2012
labels (turns): {'Charlie Rose': 210, 'Marc Andreessen': 207, 'UNATTRIBUTED (caption label debris)': 2}
kept turns: 207 / 419; unmatched labels dropped: ['Charlie Rose', 'UNATTRIBUTED (caption label debris)']
teaser_paras_dropped: 0
first kept turns:
- [Marc Andreessen] Great. Thank you.
- [Marc Andreessen] Yes, it's really interesting, it's a lot of the icons of philanthropy and it's also a lot of the new thinkers.
- [Marc Andreessen] So I was on the same stage as Marc Benioff who's a, you know a huge innovator of (inaudible). My lovely wife Laura is speaking today as well on new models of social ventures.
last kept turns:
- [Marc Andreessen] Yes. Yes. And that's why I keep coming back to --
- [Marc Andreessen] Yes. We've never lived in a world where people are connected the way they are today and where everybody is going to be connected the way that they are. We just never lived in that world and so it's going to be very excit…
- [Marc Andreessen] Thank you.

### andreessen_charlierose_2012b
labels (turns): {'Charlie Rose': 145, 'UNATTRIBUTED (caption label debris)': 2, 'Ken Auletta': 58, 'Marc Andreessen': 53, 'Sheryl Sandberg': 45}
kept turns: 53 / 303; unmatched labels dropped: ['Charlie Rose', 'Ken Auletta', 'Sheryl Sandberg', 'UNATTRIBUTED (caption label debris)']
teaser_paras_dropped: 0
first kept turns:
- [Marc Andreessen] Sure. So the big thing I think that's happening in the industry, we're 35 years into the PC, we're 20 years into the Internet, we're you know five years into the smart phone. And you know for the first time we have past …
- [Marc Andreessen] And I think it's a very exciting time for that.
- [Marc Andreessen] So I think the -- I think there's actually -- yes I think there's a bigger opportunity. I think -- I mean, one way of looking at the question is how do you go from desktop to mobile, and how do you adapt? I think there's…
last kept turns:
- [Marc Andreessen] -- that would be extremely embarrassing, which wouldn't be the first time. My motto is "Often wrong, never in doubt."
- [Marc Andreessen] It could be the title of your show. So I think it's going to be the unanticipated consequences of all these changes happening at the same time.
- [Marc Andreessen] All industries will get (inaudible). Our kids are different. It's going to be exciting.

### andreessen_a16z_2014_explain1
labels (turns): {'Michael': 22, 'Marc': 13, 'Ben': 11}
kept turns: 13 / 46; unmatched labels dropped: ['Ben', 'Michael']
teaser_paras_dropped: 0
first kept turns:
- [Marc] Hey.
- [Marc] So, yeah, the thesis is that the computer itself is only about 75 years old, right? The computer was originally invented to crack codes during World War II, and then got adopted by governments and big businesses in the ’…
- [Marc] Well, I would characterize it as building. We tend to be glass-half-full people. We think there’s huge opportunities that flow from this. Media’s been an obvious one. Financial services, software’s taking over at a very …
last kept turns:
- [Marc] Yeah. Well, there’s two ways to come at it. One is on the zone side. So, there is actually a long history of this sort of concept of a special economic zone. And actually, countries like Hong Kong at one point and actual…
- [Marc] And there’s all these entrepreneurs who want to start all these online businesses. If you want to meet… a 22-year-old who’s incredibly frustrated by the fact that his entire country has been embargoed, he or she in the T…
- [Marc] I think I’d say a lot of our companies actually bear directly on this, right? And so companies like Facebook and Twitter as platforms for global communication. Entrepreneurs are communicating on Facebook and Twitter ever…

### andreessen_ferriss163
labels (turns): {'WHAT YOU’RE WELCOME TO DO': 1, 'Tim Ferriss': 112, 'Marc Andreessen': 111}
kept turns: 111 / 224; unmatched labels dropped: ['Tim Ferriss', 'WHAT YOU’RE WELCOME TO DO']
dropped_cold_open_segments: 0
embedded_labels_split: 0
teaser_paras_dropped: 0
first kept turns:
- [Marc Andreessen] Thanks, Tim.
- [Marc Andreessen] Yeah. So it’s kind of a mentality around how to start a company for sure. And it’s a mentality of how to invest for sure. And I think it’s a mentality that’s probably helpful in a lot of other areas of life. And so it’s …
- [Marc Andreessen] So take, as an example, politician who flip flops is viewed as bad and weak and probably evil. Actually, it’s interesting. If you talk to the world’s best hedge fund managers, they’re the exact opposite. They love changi…
last kept turns:
- [Marc Andreessen] Oh, Twitter is good.
- [Marc Andreessen] It’s an old, old joke. I had a boss one time who was so important that he had his public email address, and then, he had P with his name behind it, which was his private email address. So we thought that was a little bit…
- [Marc Andreessen] Thanks, Tim.

### andreessen_hanania_cspi
labels (turns): {'Richard': 41, 'Marc': 41}
kept turns: 41 / 82; unmatched labels dropped: ['Richard']
dropped_cold_open_segments: 0
embedded_labels_split: 0
teaser_paras_dropped: 0
first kept turns:
- [Marc] Hey good morning Richard, how are you?
- [Marc] I’ve had three phases in my career. Phase one I was an engineer and software developer where I was lucky enough to be involved in the formation of what we now call the internet. Originally with the web and then the web b…
- [Marc] Yeah. In some ways it’s the most cutting-edge side of finance. We’re funding the new things, the new technologies; we basically make bets on very fringe ideas, many of which don’t work. We work typically with very idiosy…
last kept turns:
- [Marc] I’ll start with a pessimistic scenario. I don’t know if I’m an original thinker on this one. The pessimistic scenario is just simply lack of energy and lack of will, right? The pessimistic scenario is simply we could do …
- [Marc] Semi-optimism!
- [Marc] Good, fantastic. Thank you Richard, I appreciate it.

### andreessen_cwt152
labels (turns): {'TYLER COWEN': 1, 'MARC ANDREESSEN': 1, 'COWEN': 51, 'ANDREESSEN': 51}
kept turns: 52 / 104; unmatched labels dropped: ['COWEN', 'TYLER COWEN']
teaser_paras_dropped: 0
first kept turns:
- [MARC ANDREESSEN] Hey, Tyler. Great to be here.
- [ANDREESSEN] [laughs] Yes. I believe that my friends would say that I have.
- [ANDREESSEN] That’s a really good question. I read a lot. Probably, like a lot of people like me, it was a lot of science fiction. I’m one of the few people I know who thinks that late Robert Heinlein was better than early Robert Hei…
last kept turns:
- [ANDREESSEN] Real Genius is actually a good movie for you. It was a mid ’80s comedy, but it’s like the MIT movie. This kid basically ends up testing off the charts on its aptitude test and, essentially, at MIT. It was Val Kilmer’s fi…
- [ANDREESSEN] That one’s easy. Deadwood by far, by a mile. Deadwood is a product of an auteur named David Milch, who’s a legend, who I’ve had the pleasure of meeting one time and really enjoyed. Deadwood, in my opinion, is the closest…
- [ANDREESSEN] Tyler, a pleasure. Thank you so much.

### andreessen_dwarkesh
labels (turns): {'Dwarkesh Patel': 39, 'Marc Andreessen': 40, 'Dwarkesh Patel:': 1}
kept turns: 40 / 80; unmatched labels dropped: ['Dwarkesh Patel', 'Dwarkesh Patel:']
chapter_headings_skipped: 14
teaser_paras_dropped: 0
first kept turns:
- [Marc Andreessen] Good morning. And thank you for having me. It's great to be here.
- [Marc Andreessen] No. The short answer is we did. We started our venture firm in 2009 and it's given my partner, Ben and I, a chance to fully exercise our entrepreneurial ambitions and energies to build this firm. We're over 500 people no…
- [Marc Andreessen] I think of this a lot. We look at this through the lens of — “What would I do if I were 23 again?” And I always have those ideas. But starting a company is a real commitment, it really changes your life. My favorite all …
last kept turns:
- [Marc Andreessen] Yes, yes. That’s correct. You could and they’re not. That’s exactly right. And then you see the federal student loan kind of crazy thing. By the way, the universities are voluntarily shutting down use of admissions testi…
- [Marc Andreessen] My friend Andy Rachleff, who is the founder of Benchmark and teaches venture capital at Stanford. I think his description of this is correct. He says — Venture capital is always over staffed and over funded. His estimate…
- [Marc Andreessen] That can happen. At the early stages the best companies tend to raise at less than the optimal price because the signal of who invests is more important than the absolute price. And so almost every investment that we fun…

### andreessen_cwt206
labels (turns): {'TYLER COWEN': 1, 'MARC ANDREESSEN': 1, 'COWEN': 23, 'ANDREESSEN': 23}
kept turns: 24 / 48; unmatched labels dropped: ['COWEN', 'TYLER COWEN']
teaser_paras_dropped: 0
first kept turns:
- [MARC ANDREESSEN] [chuckles] For those of you who do care and know who Tyler Cowen is, this is how his podcasts start. This is how he intimidates his guests into submission. First of all, I just wanted to say thank you, everybody, for bei…
- [ANDREESSEN] Or both. Let’s see. I guess we have to rule out Beethoven’s Ninth Symphony because that’s the official music of the European Union, is that right?
- [ANDREESSEN] That’s the official anthem of the European Union.
last kept turns:
- [ANDREESSEN] Oh, yes, my favorite is James Burnham. He’s my favorite.
- [ANDREESSEN] Why Burnham? Burnham is not famous, but he should be famous. Burnham has a fascinating story. He’s a thinker in the 20th century who talked a lot about these issues. He started out life, as a lot of people do in the 1920…
- [ANDREESSEN] Good. Great. Thank you, everybody. [applause]

### andreessen_hoover_uk
labels (turns): {'Peter Robinson': 186, 'Marc Andreessen': 180, 'Ad': 2, 'Milton Friedman': 8, 'Al Gore': 2, 'David Letterman': 1, 'Donald Trump': 1}
kept turns: 180 / 380; unmatched labels dropped: ['Ad', 'Al Gore', 'David Letterman', 'Donald Trump', 'Milton Friedman', 'Peter Robinson']
teaser_paras_dropped: 0
first kept turns:
- [Marc Andreessen] Thank you, Peter, it's great to be here.
- [Marc Andreessen] There we go.
- [Marc Andreessen] Makes the hair on the back of your neck go up.
last kept turns:
- [Marc Andreessen] Yes, 100%, no question. He is, and then his people are. And they, yes, this stuff, they understand.
- [Marc Andreessen] Love to. This is really key point today.
- [Marc Andreessen] Peter, a pleasure.

```
