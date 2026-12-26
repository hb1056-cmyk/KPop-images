---
name: device-orientation-needs-proportions
description: Telling a flat drawing an object "lies flat rather than standing upright" does nothing; specify proportions, which can be checked.
metadata:
  type: project
---

A device clause that says its object "always lies flat on the ground rather than
standing upright, never tilted on its edge" is making a claim about
**orientation**, and a flat storybook drawing has no orientation to read it
against. In `seventeen-paid-for-gaze` (2026-11-08) 23 of 25 device frames drew a
correct wide ellipse — because a crowd or a building gave the ground a direction
— and two drew a perfect circle standing behind the figures like a disc on a
wall. Each failed that way twice.

**Why:** the model can only obey an instruction it can evaluate against what it
is drawing. "Flat" is relative to a camera that does not exist; "twice as wide as
it is tall" is a property of the marks on the page.

**How to apply:** state the shape, not the attitude — *a wide flat ellipse, at
least twice as wide as tall, its lower edge passing in front of the feet of
anyone standing in it*. All 25 rendered correctly afterwards. The same logic
covers any device with an implied viewing angle, which is also the unfixed
defect in the previous project ([[fixed-grid-image-objects-expire]]).
