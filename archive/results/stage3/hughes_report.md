# Stage 3 report: Chris Hughes (`hughes`, gay, P5)

Facebook co-founder, later publisher of The New Republic, co-founder and chair of the Economic Security Project, and author of *Fair Shot* (2018) and *Marketcrafters* (2025). Other people named Chris Hughes turned up in searches (a British TV quiz personality, a "Chase Hughes" on singjupost, a TEDx military figure, the founder of Estendio) and were all excluded. I collected only documents where the guest is clearly this Chris Hughes.

## Corpus

All 8 documents have **publisher transcripts** (`transcript_quality=published`). There are no third-party transcripts.

| doc_id | date (basis) | venue / interviewer | quality | speaker tokens |
|---|---|---|---|---:|
| hughes_recode_decode_2018 | 2018-03-14 (episode release date from the feed; transcript page published 2018-03-16) | Recode Decode, Kara Swisher (vox.com transcript) | published | 7,555 |
| hughes_worth_kirkpatrick_2018 | 2018-05-14 (date shown on the page; event date not stated) | Worth/Techonomy on-stage session, David Kirkpatrick | published | 5,240 |
| hughes_cnn_bolduan_2019 | 2019-05-10 (air date) | CNN *At This Hour*, Kate Bolduan (rush transcript) | published | 1,703 |
| hughes_cityarts_2019 | 2019-11-07 (event date) | City Arts & Lectures, San Francisco, Courtney E. Martin | published | 10,395 |
| hughes_amanpour_2020 | 2020-01-13 (broadcast date) | PBS *Amanpour and Company*, Hari Sreenivasan | published | 2,388 |
| hughes_fool_2025 | 2025-05-10 (recording date stated on the page; published 2025-05-16) | Motley Fool Money podcast, Ricky Mulvey | published | 3,673 |
| hughes_firingline_2025 | 2025-06-13 (air date) | PBS *Firing Line*, Margaret Hoover | published | 3,046 |
| hughes_capitalisnt_2025 | 2025-07-10 (publication date; recording date not stated) | *Capitalisn't* (Chicago Booth), Bethany McLean and Luigi Zingales | published | 3,897 |

**Totals:** 8 documents, **37,897 tokens**. All 37,897 come from publisher transcripts; none come from third parties.

**Date range:** earliest 2018-03-14, latest 2025-07-10. Era clusters: 2018 (*Fair Shot* book tour), 2019–20 (the "break up Facebook" campaign), and 2025 (*Marketcrafters* book tour). Nothing from 2004–2017, which covers Facebook, the Obama campaign, Jumo and The New Republic, and nothing from 2021–2024.

Within-speaker splits are dropped project-wide (§5), so none apply here.

## Checks

- **verify.py:** `verify.py --shard hughes --verbatim 6` gives 8 rows, **0 errors, 0 warnings**.
  - Verbatim: **48/48** passages found in the raw file. Log: `results/checks/verbatim_log_hughes.tsv`.
- **Diarization:** I ran `diarize.py --check hughes` and read every document's label counts and first and last 3 kept turns. I also scanned every kept paragraph for label debris, stage directions, URLs and ad text, and compared the words captured in turns with the words on each page.
  - **Coverage:** Recode captured 10.8k words in turns against 11.6k on the page. City Arts captured 13.5k against 14.3k, Worth 7.5k against 8.3k, and Capitalisn't 7.6k against 8.5k. The rest of each page is navigation, show notes and disclosures.

Problems found and fixed:
1. **Recode Decode (vox.com): labels only on the first turn.** Kara Swisher's paragraphs are set wholly in bold, and Hughes's are plain. Only the first turn of each speaker carries a "Name:" label. I wrote a new parser that attributes wholly bold paragraphs to the host and plain paragraphs to the guest.
   - The result has 125 host turns and 124 Hughes turns, strictly alternating.
   - I checked the 7 Hughes paragraphs that end in "?". All are his own ("What's that?", rhetorical questions).
   - Reading stops at the "This article originally appeared on Recode.net" footer.
2. **Turns separated by `<br>` inside one `<p>` (worth.com, CNN).** The generic `labels` parser flattens `<br>` to a space, which would merge turns. A new parser splits on `<br>` before reading labels.
   - CNN's label forms "NAME, TITLE:" and "[11:31:20] NAME:" are handled.
   - Stage directions such as "(COMMERCIAL BREAK)" and "(CROSSTALK)" are skipped.
   - **CNN leak, fixed:** the anchor's "BOLDUAN: Thank you so much, Chris. Coming up…" was run into Hughes's last line with no `<br>`, so it was attributed to him. The option `inline_caps_labels` splits the line at an inline ALL-CAPS label (2 such splits), and that text is no longer in Hughes's turn.
3. **Amanpour: first answer dropped.** Hughes's first answer is labelled "CHRIS HUGHES, CO-FOUNDER, FACEBOOK:". The generic `labels` regex allows no comma, so that answer went to the interviewer's turn. It now uses the `<br>`-split parser, and the answer is kept.
4. **Cold opens:**
   - *Firing Line:* the opening voice-over narration was labelled HUGHES and mixed with teaser clips and an archival 2019 clip labelled "HUGHES NYT video 2019". It is cut with `start_regex` ("Chris Hughes, welcome to Firing Line"), which drops 3 segments. The archival "BUCKLEY" clip was also not kept.
   - *Capitalisn't:* the cold open (a Hughes teaser plus Donahue, Sanders, Friedman and Buffett clips) is dropped from the hosts' intro, 9 segments.
   - *Motley Fool:* the cold-open clip and the ad are dropped from the host intro, 2 segments.
5. **Bracketed reactions kept:** worth.com keeps "[APPLAUSE]"/"[LAUGHTER]" annotations where the transcriber put them. They are verbatim page text, so I left them in place.

## New parsers (`scripts/site_parsers/hughes.py`)

- `hughes_recode_vox`: Recode Decode transcripts on vox.com, where the host is set in bold and labels appear only on first turns. Other Recode Decode transcripts on vox.com from 2018–2019 probably use the same format, so other agents may be able to reuse it (`host` and `guest` keys).
- `hughes_br_labels`: turns separated by `<br>` inside `<p>` (worth.com, transcripts.cnn.com, and the PBS Amanpour transcript, which has comma-titled labels).
  - Options: `selector`, `p_selector`, `start_regex`, `stop_regex`, `inline_caps_labels`.
  - It is probably useful for any CNN transcript (transcripts.cnn.com).

**Shared-script issue (not edited):** the generic `labels`/`singjupost` label regex (`LABEL_SJ2`) rejects TV-style labels with a comma, such as "NAME, TITLE:". Those turns are silently merged into the previous speaker's turn. Any agent using `labels` on PBS or CNN transcripts may be dropping the guest's first answer.

## Skipped sources

| source | reason |
|---|---|
| **Columbia Obama Presidency Oral History**, interviewed by Nicole Hemmer on 2021-11-16 (39 pp., probably about 12–15k Hughes words) | `obamaoralhistory.columbia.edu` returns **403** (robots.txt too). dlc.library.columbia.edu has only the catalog record. Not worked around. **High value: see decisions.** |
| NPR transcripts (2012 TNR purchase; 2013 TNR redesign; 2014 TNR exodus; 2018 Zuckerberg apology; 2019 break-up op-ed; 2023 Planet Money and The Indicator on Arthur Burns and the Fed) | `www.npr.org` fails through this environment's proxy (ProxyError on every request). Most are also short news interviews, likely under 2k Hughes tokens each. |
| Recode Decode, 2019-05-10 (Facebook break-up) | No transcript was published. The vox.com sitemaps for May–June 2019 hold only the episode page (about 1.8k words of article). |
| Odd Lots, May 2025 (live at NYPL) | Bloomberg is paywalled. The podscripts.co copy is auto-generated and has **no speaker labels**. The NYPL page is behind an Incapsula bot challenge. |
| Lawfare Daily, Apr 2025 (Kevin Frazier) | 403 (auto-generated transcript in any case). |
| Mercatus *Macro Musings*, June 2023 (Arthur Burns) | mercatus.org returns 403 on both hosts. The libsyn page has show notes only. |
| Goldman Sachs *Talks at GS*, Apr 2018 | goldmansachs.com returns 403 (page and transcript PDF). |
| Harvard Shorenstein Center talk (2013); UMich basic-income teach-out; Big Think; Cato event; WEF 2018 | 403. |
| Macro Hive ep. 325 | 403. It is also unverified that the guest is this Chris Hughes. |
| South Park Commons UBI panel (2018) | Edited, condensed transcript of a two-person panel, about 2k words in total, so well under 2k for Hughes. |
| What Could Go Right?, The Realignment #548, Organized Money, This Is Success, Technovation/Metis (2025), The Bulwark, Shah Foundation *Deep Dives*, LSE, Cheddar, WBUR *Here & Now* | No transcript on the publisher page (Metis and the Bulwark pages checked). Only aggregator auto-transcripts exist (metacast, podchaser), and they have no reliable speaker labels. |
| Ezra Klein Show, Pivot, The Gist, Freakonomics, Harvard IOP, Commonwealth Club, Intelligence Squared/Open to Debate | No Hughes episode with a transcript found. The Harvard IOP study group (2025) is off the record. |
| singjupost.com | No Hughes (Facebook) transcripts. Site search returns 403, and web search found only other people named Hughes. |
| Hughes's own Substack live conversations; his Medium Q&A with Irv Garfinkel | He is the **host/interviewer**, not the interviewee (and the Medium Q&A is written). Excluded. |
| Presidency Project "Interview with Franklin Foer and Chris Hughes" (2013) | Hughes is an interviewer of Obama. Excluded. |

## Shortfall and decisions for Lucas

1. **Shortfall: 37.9k tokens against the 50k floor.** All of it is published-quality, but it rests on 8 documents, two of them under 2.5k tokens. I did not pad with written texts or third-party auto-transcripts that lack labels.
2. **Obama Presidency Oral History (2021):** the largest missing piece, probably 12–15k tokens, and the only source that covers 2007–2016 in Hughes's own spoken words. The portal refuses our crawler (403), and I did not try to get around that. Options:
   - (a) leave it out;
   - (b) you obtain the transcript through Columbia's own access route, and the coordinator adds it as a local raw file with provenance.
3. **CNN *At This Hour* (2019): 1,703 tokens**, below the ~2k guideline. I kept it, with a SHORT note in the manifest, because it is a full publisher transcript and the speaker is short of material. Keep or drop?
4. **NPR is unreachable from this environment** (proxy error, not robots). If the network allowlist is fixed, the 2023 Planet Money/Indicator Fed episodes and the 2018–2019 NPR interviews could add perhaps 3–6k tokens. Most single items are under 2k.
5. **Era coverage:** nothing before 2018 and nothing in 2021–2024. That matters for the P5 era window: compare Moskovitz's date range when drafting `analysis/era_windows_DRAFT.yaml`.
6. **Venue/topic confound:** 2025 is all *Marketcrafters* book-tour material (economic history, the Fed, industrial policy), and 2018 is all *Fair Shot* (guaranteed income). Topic will shape the semantic-field rates strongly.
7. **Date basis to check:** the worth.com session is dated by the page (May 14, 2018), and the event date is not stated (probably Techonomy NYC 2018). Recode Decode uses the episode release date, not the transcript-page date.
