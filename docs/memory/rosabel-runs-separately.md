---
name: rosabel-runs-separately
description: Rosabel reels run in their own session, one model start to finish, frames cut at phrase boundaries.
metadata:
  type: project
---

Rosabel is kept in its own session, separate from Kpop All Day, and runs on a
single model start to finish rather than Opus for stage 1 and a switch to
Sonnet for stages 2-5. Several reels may arrive in one message; each gets its
own project slug and its own Drive folder, never merged.

**Scene cadence: phrase-driven, not a fixed grid.** A new frame starts at each
change of phrase, read off `02-transcript-timed-clean.txt` (real word timings
from the ElevenLabs alignment). Two short consecutive phrases get two frames
even seconds apart; one long phrase holding a single idea gets one. Frame count
therefore falls out of the script, not the runtime. Briefly specified as a fixed
5s grid on 2026-10-15 and corrected the same day - do not use `chunk_10s.py`
for Rosabel at all.

**Why:** the process is far shorter than a 13-minute Kpop script, so the model
switch buys nothing; and a reel is edited against what is being said, so the
cuts have to land on the words rather than on a clock.

**How to apply:** stay on whatever model is set and run every stage on it.
Author scene timestamps from the timed transcript. Because the filenames are no
longer addressable by arithmetic, verify every frame against the scene doc's
timestamp list before upload - the grid is not there to catch a gap. Keep
[[drive-folder-ownership-to-owner]] in mind: the `Rosabel images` parent grants
the Drive owner no inherited access, so she must be added as Editor on each new
subfolder before ownership can transfer.

**CTAs are narrated.** Rosabel scripts end with a CTA, and it must reach the
audio: it goes into `01-script-tagged.txt` verbatim and through stage 2 with
everything else, never trimmed before TTS. Stated by the user 2026-10-15; the
two 2026-10-05 reels had no CTA at all, so nothing in the existing setup
handled this. Unless told otherwise, CTA phrases also get frames - the
[[no-broll-for-branded-segments]] rule is scoped to Kpop All Day's channel intro
and sign-off, and a reel with narration over a blank tail has nothing on screen.
