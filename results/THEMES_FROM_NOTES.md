# Themes from Lucas's paper notes, in all 10 leaders' interviews (EXPLORATORY, 2026-12-09)

**Scope:** all 104 interviews pooled (about 700k tokens), with no gay/comparison contrast. These are leads for close reading, not findings; most counts are small.

**Method:** spaCy dependency parses, PMI collocates (±5 words), and KWIC samples.
- Code: `analysis/themes.py`.
- Outputs: `analysis/outputs/themes/*.csv` and `analysis/outputs/kwic/themes/*.tsv`.

## 1. Agency transfer: machines do the work, people want, feel and are managed (strongest pattern)
I counted which verbs take a machine as grammatical subject (AI, model, agent, system, robot…) versus a human subject (people, person, workers, users…).
- **Machine as subject:** *write, behave, help* (13 vs 0 for humans), *generate, launch, change, replace, teach, learn, decide*. Passives: *be trained, be built, be used*.
- **Human as subject:** *want* (126 vs 6), *think* (113 vs 3), *feel, know, understand, love, believe, care, worry, deserve, laugh*. Also, as consumers: *use, pay, buy, spend*.
- **Verbs acting on machines:** *build, train, use, create, release, deploy, scale, align, control*.
- **Verbs acting on people:** *tell, teach, hire, encourage, treat, enable, force, convince, replace, recruit, empower, attract, protect, coach, lift*.

**Reading lead:**
- *Work* is assigned to the machine, which writes, generates, helps and behaves.
- *Desire and affect* stay with humans, who want, feel, love, care, buy and pay.
- Humans also appear as objects of management: told, taught, hired, convinced, forced, replaced, empowered.

This maps onto your "live labor replaced by dead labor" and onto Benjamin's domination: the other is managed rather than met. People are kept as desiring consumers, and their labor is handed to the machine.

**Caveat:** part of this asymmetry is ordinary grammar, since machines don't conventionally "want". The interesting question is which human verbs the machine *is* granted (*learn, decide, teach, behave*) and when.

## 2. How the machine is figured
The figures are few but pointed:
- Amodei: "a country of geniuses in the data center".
- Altman: an AI "companion" that will "embody itself" in hardware.
- "Colleague", "junior employee", "brainstorming partner", "great human assistant".
- Also "master", "weapon", "replacement", "universal agent", "equalizing force".

AI is figured as labor and as an intimate (companion, colleague), and seldom as a tool. These need hand reading; the parse found them only one or two at a time.

## 3. Death: displaced onto the firm and the civilization, not the body
Death language is rare: 162 hits in about 700k tokens. It is highest for Andreessen, Thiel, Moskovitz and Sacks.

Most of it is figurative:
- **Competition as killing:** "keep people from killing us" (Rabois on PayPal), "Claude's going to kill you" (Nadella on competitors), "great ideas are easy to kill" (Altman).
- **Existential risk:** models that could "kill thousands even millions" (Amodei).
- **Decline:** "innovation is dead", "the American Dream… on life support" (Hughes).

Immortality and longevity are almost absent; Nadella says outright that "longevity is not a goal".

**Lead:** the death drive shows up as threat to and from the company or civilization, not as a fantasy about the speaker's own body.

## 4. Merging and uploading
This vocabulary is nearly absent. Altman gives "merge with AI" and "no opt out" to *other* "techno-utopianists", and Thiel mentions simulation theory in passing.

The mind-as-computer figure runs both ways: Rabois's "your brain is also just dead" from too many meetings; Amodei scanning neural nets "as we would scan a human brain".

**Lead:** in interviews, the leaders keep singularity fantasies at arm's length, or attribute them to others. That is itself worth reading as disavowal.

## 5. Abundance and distribution (the "post-capitalism" fear)
This is present, and the speakers take opposing positions:
- Hughes: guaranteed income, wealth concentration (the top 0.1%).
- Altman: expects "social support or redistribution" to increase.
- Thiel: redistribution only arrives "very far left".
- Andreessen: "the left hates inequality".
- Nadella: "token abundance".

**Lead:** the question of the post-labor economy is openly debated, not repressed. The leaders split on whether to fear it or manage it.

## 6. Intersubjectivity
"Relationship" is mostly *business* relationships: partners, deals, "contractual relationship". "Partner" is frequent (Nadella 26, Rabois 20).

Other uses:
- **Empathy** appears as a managerial virtue (Nadella, Amodei).
- **Loneliness** is the founder's ("a very lonely journey", Rabois).
- The AI companion and "parasocial" relationships appear as product questions.

**Lead:** the vocabulary of relation is largely transactional. That fits your point about fantasies that avoid encountering the other.

## 7. Sex
Effectively absent: 13 uses of "sex" across the corpus. Sexuality, if it is there, has to be read in its displacements: companion, embodiment, merging, control.

## Per-speaker rates (per 10k tokens) for these theme sets
See `analysis/outputs/themes/theme_rates_per10k.csv`. Highlights:
- abundance/distribution: Hughes 7.9.
- merging/uploading: Amodei 3.5 and Altman 2.8. This set also catches "brain", "consciousness" and "simulation", so it is noisy.
- "genius/colleague/employee": Moskovitz 5.9 and Rabois 4.8, mostly literal employees.
- death: Andreessen 4.1 and Thiel 4.0.

## Suggested next steps
1. Close reading of §1: a sample of machine-subject sentences with *learn, decide, teach, behave, help, write*, and of human-object sentences with *convince, force, replace, empower*.
2. Hand-code a 200-passage annotation sample across these themes (CLAUDE.md Stage 4.4).
3. Prune the DRAFT paper-derived fields in `analysis/lexicons/lexicon_review_DRAFT.xlsx`.
