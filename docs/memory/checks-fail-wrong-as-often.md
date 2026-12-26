---
name: checks-fail-wrong-as-often
description: A verification that fires is as likely to be broken as the thing it checks — confirm the failure before acting on it.
metadata:
  type: feedback
---

When a check reports a problem, confirm the problem by a second, independent
route before fixing anything. When a check reports *nothing*, perturb something
and watch it fail before trusting the pass.

**Why:** this has now happened four times in four runs, and every time the check
was wrong, not the work.
- `bin/verify_asr.py` silently discarded content when a re-cut segment still
  looped, turning a complete render into an apparent 400-word skip.
- `bin/check_frames.py` confused gold with ochre (23 flags, 11 real), then on
  the next project confused scarlet with ochre and tested the full-bleed
  background, flagging 43 of 59 frames.
- A scene-audit rule scanned the whole prompt body, where `RES()` names every
  reserved colour in order to reserve them, so it passed vacuously — caught only
  by a negative test that removed the thing it was meant to protect.

**2026-11-02 added three more, all in `bin/check_frames.py`, all found by one
project.** A new cast colour is **unchecked until proven otherwise**, and
"there is a predicate for it" is not the proof.

- The gold predicate had **no lower bound on `r-g`**, so it matched grass
  green: with `g` above `r`, `(r-g)<48` is trivially true. It reported 11.6%
  "unexpected gold" on a frame whose only colour is two green jackets. Third
  instance of the hue-family confusion already described above, so when a
  project introduces a cast colour, test it against **every** existing
  predicate, not just that one exists for it.
- `MARKS` mapped MUTED GOLD to the **plural** "MUTED GOLD discs", so a frame
  drawing a *single* gold disc had the colour unchecked — which in that project
  was most of the set.
- `HI`/`LO` are tuned to a figure **wearing** a colour. A small prop cannot
  reach them: thirteen frames whose disc is plainly present measured 0.56–1.16%
  against a 1.2% "present" bar, so every correct frame came back `faint` and
  the colour carried no signal. Frames genuinely lacking it measured 0.02% —
  take the thresholds from that gap.

**And a fix can be a regression.** Widening the gold predicate's blue bound let
one pale disc through and introduced a 9.3% false positive in a *shipped*
project. It was reverted and the frame was fixed where it belonged, by moving
it off a hue-adjacent background. **Baseline every other project before
changing shared checker code, and compare after** — a predicate that stops
reporting a real absence has stopped being a check.

**How to apply:** two reserved colours in the same hue family will be confused
unless the predicate names what separates them. A guard that scans text
containing the word it forbids always passes — scope it to the authored prose.
And a short or sweeping result is a bug signal: 28 of 75 Drive rows, 43 of 59
frames, 408 missing words. See [[drive-list-is-virtualized]] and
[[frames-can-hold-the-wrong-scene]].

**A suppression added on reasoning concealed a real defect within the hour.**
On 2026-11-08 two backgrounds were added to a colour's `CLASH` family in
`bin/check_frames.py` on the plausible ground that a warm ground leaks matching
pixels at anti-aliased edges. It was never measured. The first set it ran
against proved it wrong twice over: frames drawing the object measured
**19.4-82.8%** of frame and frames without it **0.00-0.95%** — no leak existed —
and the entry **suppressed the report** on one of two stray-object frames while
the identical defect on another background was caught. Reverted. A `CLASH` entry
stops a colour being checked across a whole family of backgrounds, so it needs
the same measured gap any threshold does. Second time a widening has been tried
and reverted in this file; the pattern is that widenings get reasoned and
narrowings get measured, and it should be the other way round.
