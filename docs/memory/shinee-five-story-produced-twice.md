---
name: shinee-five-story-produced-twice
description: Articles arrive repeating a subject already shipped; diff against projects/*/00-source.md AND the pre-projects videos before stage 1, and if it is a sequel, separate it by construction rather than by intention.
metadata:
  node_type: memory
  type: project
  originSessionId: a73c88d1-b735-4dd6-a898-5b9e1df2250f
  modified: 2026-11-02T18:30:00.000Z
---

Supplied articles repeat subjects already produced, with no indication they are
a second or third pass. Three cases so far:

- **SHINee after Jonghyun, produced THREE times.** `shinee-five-every-year`
  (2026-09-12, 98 cut-point frames) and `shinee-always-five` (2026-09-27, 64
  fixed-grid) are two drafts of one article about *what the four men said over
  seven years and what saying it cost them*. `shinee-no-slot-to-fill`
  (2026-09-30, 78 fixed-grid) is genuinely different: it asks *why the place was
  never filled* and answers it structurally — the industry builds positions,
  positions outlive people, Jonghyun was an author. Cast colours identical
  across all three on purpose, so they read as one set.
- **Taemin, three times on different spines**: `taemin-borrowed-identity`
  (2026-08-23, the label journey), `taemin-came-back-different` (2026-09-29, the
  military hiatus) and `taemin-left-without-leaving` (2026-10-16, what the 2024
  group/solo contract split bought him). The third one repeats shipped work on
  TWO axes at once: it is a third pass on the label journey *and* the third
  video built on the March 2024 SM split, the second of which
  (`shinee-two-addresses`) shipped only two days before it arrived. Check both
  axes, not just the person's name.
- **Taemin's reserved colour is not constant — there are two palettes.** An
  earlier version of this memory said he keeps WARM OCHRE everywhere; that is
  wrong and cost a run some time. The older Style-2 "five" set gives Taemin
  WARM OCHRE; the Style 3 full-colour set (`shinee-home-base`,
  `shinee-two-addresses`, `taemin-left-without-leaving`) gives him DEEP INDIGO
  and puts WARM OCHRE on Onew. Pick the palette the nearest sibling uses and
  record the choice in `01-factcheck.md`; do not assume one cast colour across
  all styles.

**BTS and the Grammys' Asian Pop category, produced TWICE** (2026-11-02). The
second draft arrived with no indication it was a follow-up, and it was not a
redraft: the sibling (`scripts/04-grammy-bts.txt`, `prompts/04-grammy-bts.md`,
`images-grammy/` — another pre-`projects/` one) stops at mid-August 2026 with
the category "under review", and the new draft carries the November nomination
date, the submission counts, the four-agency absence, Stray Kids, the October
decision to keep the category and the two Filipino groups who entered. **So the
answer to a repeat is not always "stop" — sometimes it is "ship it as a sequel
and separate it by construction."**

What that separation looked like, and it is the reusable part:

- **The sibling owns its argument.** Its spine is the institutional pattern —
  Best World Music Album, the 2021 rename, the Oscars' foreign-language
  category, diversity panels. The generator now greps `01-script.txt` for those
  terms and refuses to build on a hit, so a later rewrite cannot drift back into
  them.
- **The sibling owns its pictures too, and this is the part that is easy to
  miss.** Its prompt doc draws standalone **doors** ten times, plus shelves,
  boxes, trophies and a pile, and "a side door" is its own coinage. All of that
  is banned in the new project's authored prose, and **the device was chosen
  under that constraint** rather than in spite of it. Read the old prompt doc's
  motif vocabulary before picking a new device, not after.
- **One phrase was kept on purpose.** "Side door" survives once, in the
  sceptic's mouth, as a callback rather than as the thesis. Recorded in
  `01-factcheck.md` so it reads as a decision.

**Why:** nothing in the pipeline notices a repeat subject, and stage 1 is the
only cheap place to catch one. All runs went ahead on judgement, but that
judgement should be the user's to confirm, not a silent decision.

**How to apply:** before stage 1, diff a new article against
`projects/*/00-source.md` and grep the shipped `01-script.txt` files for the
subject's name. Say plainly in the end-of-run summary whether it is another pass
at a shipped story and what distinguishes it.

Two things the third SHINee pass added:

- **A companion piece has to be kept clear of the earlier ones deliberately.**
  The no-slot script does *not* reach for Key's PTSD, the 2021 speech with no
  name in it, or the 2025 *You Quiz* admission, all of which are checked and
  available and would have strengthened individual paragraphs. Using them would
  have turned a different argument into a third telling of the same one. Decide
  what to leave out, and record that decision in `01-factcheck.md`.
- **Reuse the motifs, not just the colours.** `MICSTAND` and `ROSE` were written
  for `shinee-always-five` and the third pass is built around the same February
  2018 staging, so the generator now asserts those two constants byte-identical
  against the sibling. If the same object is drawn in two videos it has to be
  the same object.

**The sibling may not be in `projects/` at all.** EXO, 2026-10-12: the closest
sibling to *Why EXO Never Fully Became the Group People Expected* is
`prompts/05-exo-cbx.md` ("The Paperwork Wall", 91 frames, generated 2026-08-22),
a pre-`projects/` video whose frames live in `images-exo/` and whose script was
never saved to a file. A check that greps `projects/` alone reports "no prior
EXO video" and is wrong. The five oldest videos are all shaped like this —
`README.md`'s image-set table is the index of them. Grep `prompts/` and the
`images-*/` table too, and read the old prompt doc's scene list, which is the
only surviving record of what that video actually covered.

A pre-`projects/` sibling also silently contradicts the new script: this draft
said the CBX courts were "still working through" the case, while the earlier
video's entire spine is that CBX lost. Check the new draft against what the old
video asserted, not just against its subject.

When it *is* a redraft of the same article, also diff against the earlier
`01-factcheck.md` — the SHINee second draft had regressed two corrections the
first check made. A regression check is worth the minute it costs.
See [[run-the-pipeline-unattended]].

**Updated 2026-11-11.** The diff needs a THIRD axis: **evidence**. The SHINee
reference-spot run was clean on subject and clean on mechanism — no shipped
project argued that influence cannot be transferred — and still had roughly a
third of its draft's proof already spent, because
`shinee-songs-keep-coming-back` owns Ring Ding Dong, Lucifer, Sherlock and the
junior-cover material, and `shinee-reinvention-tax` owns eighteen-years-never-
replaced. A new thesis on an old subject is still a repeat if it reaches for the
same facts. Grep the shipped scripts for the draft's **named evidence**, not
only for its argument, and expect to replace what collides rather than trim it.

Also: `exo-blueprint-problem` owns the WORD *blueprint* as a named mechanism for
a different group. Vocabulary is ownable too, and a draft will reach for it.
