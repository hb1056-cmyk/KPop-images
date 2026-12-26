---
name: style-5-dramatic-oil-painting
description: "Visual style (style-5, not style-4) from an editor's brief - dramatic oil-painting/chiaroscuro, faceless figures, no cast-colour ID system. First run 2026-12-03/04 on KP-107 (girls-generation-blueprint): 31/31 frames shipped after fixing 3 defects, then a 4th found post-ship (recurring-object callback didn't render) - see styles/style-5.md's Test frames section for specifics."
metadata:
  node_type: memory
  type: project
  originSessionId: f01c1338-5496-4e18-9cac-cbe72932ec13
  modified: 2026-12-03T17:52:25.000Z
---

Set up `styles/style-5.md`: a dramatic classical oil-painting style (chiaroscuro,
one focal subject, faceless silhouette figures, symbolic objects standing in
for facts) supplied by the editor as a visual-director brief.

**Why:** the user asked to set this up as "style 4," but `styles/style-4.md`
was already taken by the Rosabel subproject's own style (in production since
2026-10-05, [[rosabel-runs-separately]]). Confirmed with the user before
naming it — this became style-5 instead, leaving Rosabel's file untouched.

**How to apply:** before authoring scenes or a `gen/` pipeline for the first
style-5 project, read `styles/style-5.md` in full — it is structurally
different from styles 1-3 (no reserved cast colour, so no person-level
identity-by-colour the way `bin/check_frames.py` checks for; continuity of a
named subject across beats needs a deliberate recurring motif instead, chosen
per project before scene-authoring starts, or it silently has no mechanism at
all). Shot selection (what to paint, never reveal the payoff early, rotate
shot types, don't repeat the same shot type back to back) is scene-authoring
discipline, not a rendering instruction — it belongs in stage 3 same as
cut-point beat-splitting.

**Open gap, needs the editor:** the accent-colour taxonomy supplied is
incomplete — cyan (systems/business/industry/investigation), teal
(emotional/legacy/memory), yellow (conflict), and then the editor's message
cut off mid-sentence after "yellow for conflict," with no further categories.
Every image needs exactly one accent colour, so a beat that doesn't fit one
of the three will come up. Do not invent a fourth category — flag it back to
the editor. Until then, pick the closest of the three by judgement and record
the reasoning in the scene doc, the same way an inconclusive pronunciation
probe gets a recorded judgement call rather than a blocked run
([[always-probe-pronunciation-before-tts]]).

No `gen/` pipeline exists yet and none should be force-fit into
`bin/build_prompts.py` (that tool models styles 1-3's cartoon-figure
construction, which style-5 doesn't have). The first real project should get
its own bespoke `gen/` pipeline, the same pattern used for bts-exo-doors,
viviz-the-receipt and shinee-idol-of-idols, and its own `negtest.py` built
against style-5's actual failure modes once real frames exist to learn them
from — not against styles 1-3's (hands, hanbok drift, vignetting), which may
not even apply to an oil-painting render.

**Update 2026-12-04, after the first real run (KP-107, 31 frames):** the
style renders beautifully and holds up over a long thread - no vignetting
drift like style 3 showed. Three real defects found by a full visual read
(not a sample) and fixed, all now documented with the fix pattern in
styles/style-5.md's Test frames section:
1. A scene asking for "a glowing number" with no `LABEL()` still carries the
   blanket NOWORDS clause, and the model will invent an arbitrary, wrong
   digit rather than silently drop the request - `gen_scenes.py` now has a
   permanent audit check for this exact contradiction (object text implying
   legible marks + `label=None`).
2. A map (or anything whose meaning depends on real geography) needs its
   locations pinned explicitly in the object text, or the model treats it as
   decorative and puts the "arrival" point anywhere.
3. The no-face rule holds reliably on hooded/robed figures and failed once
   on a close, warm-candlelit seated group (detailed human faces appeared
   despite the NOFACE clause being present verbatim) - a second generation
   of the identical prompt came back clean, so likely non-determinism tied
   to that specific lighting/composition, not yet confirmed as a pattern.

Also: the driver ended up pinned to the "Auto" model rather than "Hydrogen
High", per the user's direct observation that it produced far fewer
session-level "image generation not available" refusals on this set -
re-check which model is actually working best before assuming either pin
on a future project. [[gemini-image-tool-not-model]]

**Update 2026-12-04, post-ship correction:** after the 44-file Drive upload,
the user caught by eye that three adjacent frame pairs looked too similar in
sequence. Two were fine by design (an explicit "same object, before/after"
beat with a real rendered change). The third was a real defect: beat 6's
"the carved chart pillar from the previous painting... the blueprint's first
zone seals itself shut with a wax seal" rendered as a near-duplicate of the
prior frame - the pillar's established glowing '9'/'7' and the wax-seal
action both failed to render. A "from the previous painting" callback does
NOT reliably carry an object's identifying marks forward - restate them
explicitly, and spell out the physical form of any state-change verb
("seals shut"), same discipline as pinning geography or a number. Fixed by
rewriting both the pillar's and the world map's object text with explicit
detail, regenerated on account-a@example.com (drive-owner@example.com showed
"Image Generation Limit Reached" in her recent chats and a different Images
UI surface at the time - not used), then trashed and re-uploaded the two
corrected files to Drive with a fresh independent verification. Worth
checking ADJACENT frame pairs for "different enough in a cut," not just each
frame in isolation, on any future style-5 project that uses recurring-object
continuity beats.
