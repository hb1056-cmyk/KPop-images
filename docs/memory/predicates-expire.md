---
name: predicates-expire
description: A frame-checker colour predicate goes stale as the model's rendering drifts, and the tell is a frame that PASSES on a sliver, not the ones that fail.
metadata:
  type: feedback
---

`bin/check_frames.py`'s colour predicates are measurements of how the model
rendered a colour on the day they were written, and the model drifts. On
2026-11-11 the `DEEP INDIGO` predicate (`b>85`, `b-r>30`) was tuned to a lighter
indigo than the voice now draws: six frames that plainly contain the jacket
measured 0.00%, and one frame of four indigo figures filling the screen
**passed on a 2.9% sliver** of pixels that landed one bucket higher than the
rest of the garment.

**Why:** a check that passes on a sliver has already stopped working and has not
reported it yet. Treating the six failures as bad frames would have re-rolled
six good ones and left the predicate broken for the next project.

**How to apply:** when a cast colour reports MISSING on a frame you can see it
in, measure the actual rendering before re-rolling anything — quantise the
non-background pixels and look at what the jacket really is. Retune from the
**measured gap** between the frames that require the colour and the frames that
forbid it, never from reasoning, and regression-test byte-identical on every
shipped set that uses it. Related: [[checks-fail-wrong-as-often]],
[[pin-every-object-colour]].
