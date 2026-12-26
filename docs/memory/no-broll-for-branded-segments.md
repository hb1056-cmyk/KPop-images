---
name: no-broll-for-branded-segments
description: Kpop All Day scripts — the channel intro and sign-off get no scene and no generated frame; the editor overlays branded visuals there.
metadata:
  type: feedback
---

In every Kpop All Day script, the "Welcome to Kpop All Day, where we go beyond
what happened, to understand why it mattered" intro and the "Thanks for watching
Kpop All Day..." sign-off are spots where the editor places the channel's own
visuals. Write no scene and generate no image for either span.

**Why:** stated by the user on 2026-08-31 while handing over the Minho draft.
Frames made for those spans would be thrown away.

**How to apply:** at stage 3, skip the span and let the preceding scene's hold
carry through to the next real scene. Name the skipped spans and their
timestamps in the scene doc header so the gap reads as deliberate. Recorded in
docs/prompting.md §6b. Related: [[kpop-pipeline-stage-gates]].
