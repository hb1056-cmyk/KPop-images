---
name: two-figures-read-as-a-couple
description: Two named cast figures drawn side by side come back as a couple - matching trousers, one with long hair - and the frame checker structurally cannot catch it.
metadata:
  type: project
---

Placing two reserved-colour figures **shoulder to shoulder** makes the model draw
them as a couple: one in a chin-length bob, and both in full-length outfits the
colour of their jackets. Every frame in `seventeen-paid-for-gaze` that put the
same two figures **apart** rendered them correctly.

**Why:** `RES()` forbids both things in as many words at the end of the prompt
and that was not enough, because the composition is doing the arguing.
And **`bin/check_frames.py` cannot catch it at all**: the colour is *expected*
in those frames, and the checker measures whether a colour is **present**, not
which **garment** carries it. So this is invisible to the only mechanical check
that exists and is found only by reading the frames.

**How to apply:** put the denial in the clause that places the figures together,
not in the global colour clause — name the hair and the trousers there. More
generally, a rule that depends on *where figures stand* has to live in the clause
that stands them there. See [[frames-can-hold-the-wrong-scene]] and
[[checks-fail-wrong-as-often]].
