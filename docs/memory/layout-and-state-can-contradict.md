---
name: layout-and-state-can-contradict
description: A device layout and a device state can disagree about where a figure stands, and the model resolves it by not drawing the figure.
metadata:
  type: project
---

In the fixed-grid generators, a device frame is a layout function plus a state
clause, and both can be individually correct while contradicting each other. On
2026-11-11 layout `T5` put its second group on the RIGHT of the frame while the
`JUNIOR_AT` state required the other cast figure to stand "off at the far side
of the frame". With three plain figures already there, the model **dropped the
cast figure** — twice, in two fresh threads.

**Why:** this is not a thread, content or wording failure, so none of the
documented escalations apply. It is the prompt being internally inconsistent
about where a figure stands, assembled from two constants that are each fine.
The tell that it was structural: a sibling frame with the same layout-plus-group
shape rendered correctly, so one frame failing twice while its twin succeeds is
a latent conflict in both, not a defect in one.

**How to apply:** when a device layout takes a second group, read the layout's
placement words and the state's placement words together before building. Prefer
a layout whose second group sits BEHIND the device, which leaves both sides free
for whatever the state puts there. Related: [[frames-can-hold-the-wrong-scene]],
[[fixed-grid-image-objects-expire]].
