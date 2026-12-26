---
name: colour-collides-with-props-not-just-cast
description: Pick the accent colour against the props as well as the cast — a pinned prop colour can trip the frame check as easily as a garment.
metadata:
  type: project
---

When choosing a reserved accent colour, hold it against **every colour the props
will be**, not only against the cast. On lee-soo-man-return the accent was WARM
OCHRE (a money pipe and coin stacks) while the stage, doorway, game board and
camera boxes were all WARM BROWN. `check_frames.py` reported unexpected ochre at
6–10% on five frames whose pictures were completely correct.

**Why:** a pinned object colour feels like a decision about one prop, so it does
not get held against the palette the way a free clothing colour does. It is the
fourth instance of the same shape in that file: two colours in one hue family
are confused unless the predicate names what separates them.

**How to apply:** measure before deciding which end is broken — sampling the
pixels separated ochre `(192,144,56)–(208,160,80)` from brown
`(144,96,40)–(176,128,80)` immediately, on `g-b` (brown ≤63, ochre ≥72). The fix
was a predicate floor, regression-tested byte-identical on all three shipped
ochre projects; no scene needed changing. Related: [[pin-every-object-colour]],
[[predicates-expire]].
