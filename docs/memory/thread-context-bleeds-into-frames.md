---
name: thread-context-bleeds-into-frames
description: Inside one Gemini thread the model redraws the previous turn's scene; the colour check cannot see it when the two scenes share a palette.
metadata:
  type: project
---

Generating several frames in one conversation makes the model redraw the
PREVIOUS turn's scene. On newjeans-optional-floor (2026-11-22) four frames held
their neighbour's picture: 45 held 46's, 64 held 63's, 69 held 68's, 91 held
90's.

**Why:** Each was a genuinely new render, so the md5 duplicate guard did not
fire, and `bin/check_frames.py` only samples colour - two adjacent scenes that
share a palette are indistinguishable to it. Three of the four were caught only
by READING THE CONTACT SHEETS; one surfaced as an UNEXPECTED colour by luck.

**How to apply:** one frame per thread for anything re-rolled, and ~4 per thread
otherwise. Read every contact sheet against the scene list - that is the check,
not a formality. When a frame is wrong, look at the scene BEFORE and AFTER it
before blaming the prompt: if it matches a neighbour, it is bleed, not a bad
clause.

Related: [[frames-can-hold-the-wrong-scene]], [[checks-fail-wrong-as-often]],
[[gemini-image-tool-not-model]].
