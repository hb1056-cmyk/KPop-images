---
name: incorporate-text-in-frames
description: "Editor feedback that image-only frames read as \"just shapes\" — work readable text into illustrations where the content supports it, and don't lean on one repeated stand-in prop."
metadata:
  node_type: memory
  type: feedback
  originSessionId: f01c1338-5496-4e18-9cac-cbe72932ec13
  modified: 2026-11-26T15:32:45.107Z
---

On the NewJeans leaked-contracts run, the editor's comment on the finished
frames was: "These look like just shapes." The specific culprit named was a
single stylized "contract" object repeated across many scenes as the stand-in
for every legal/document beat.

**Why:** a drawn object with no label is ambiguous and generic — it reads as
abstract iconography rather than as the specific fact the narration just said.
Numbers, names, dates and headlines are exactly what a beat is often *about*,
and a storybook illustration can render them as legible text inside the frame
(a chart with a number on it, a headline, a sold-out sign, a plaque with an
engraved figure, a boarding-pass stamp, a closed/open sign) instead of reaching
for one generic prop every time the topic is "a document" or "a deal."

**How to apply:** when building a project's scene/prompt layer (stage 4),
look for beats whose content names a concrete fact — a chart position, a sales
figure, a date, an award name, a tour gross, a ban/lockout — and give that
beat a textual element that states it, rather than a wordless object. Vary
*which* object carries the text scene to scene (banner, sign, plaque, ticket,
headline, map label) so no single prop becomes the video's whole visual
vocabulary the way "the contract" did. This sits alongside, not against,
[[pin-every-object-colour]] and [[clause-naming-draws-the-thing]] — a textual
element is still an object that must be deliberately authored into the scene
clause, not left for the model to invent, or it will draw inconsistently
across frames and the guard audit won't catch a missing or wrong label since
it doesn't read image text at all.
