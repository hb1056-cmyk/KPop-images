---
name: script-id-to-project-mapping
description: "Which projects/<slug>/ directory each KP-NNN Script ID maps to, and how far each has been pre-processed."
metadata:
  node_type: memory
  type: project
  originSessionId: f01c1338-5496-4e18-9cac-cbe72932ec13
  modified: 2026-12-11T06:55:53.967Z
---

Confirmed with the user 2026-12-04 against [[script-tracker-spreadsheet]]:

- KP-101 Seventeen (backup-dancer trucks) -> `seventeen-paid-for-gaze` - fully
  shipped (all 4 stages, Drive uploaded).
- KP-102 Shinee -> not yet matched to a folder.
- KP-103 BTS (doors) -> likely `bts-exo-doors` (unconfirmed).
- KP-104 Viviz -> `viviz-the-receipt` (unconfirmed by script_id field, name match).
- KP-105 New Jeans -> `newjeans-optional-floor` (unconfirmed by script_id field, name match).
- KP-106 Shinee ("favorite idol's favorite idol") - already delivered to the
  editor and correctly marked so in the tracker's Pipeline Status - the user
  confirmed this is NOT a discrepancy, just noting it. Folder not yet matched.
- KP-107 Girls' Generation -> `girls-generation-blueprint` - fully shipped
  (style-5, see [[style-5-dramatic-oil-painting]]).
- KP-108 EXO ("lost everything, kept coming back") -> `exo-survived-everything`
  (confirmed via manifest.json `script_id` field). Pre-processed: stages 1-3
  done (script, audio, scene breakdown/03-scenes.md), stages 3_images and
  4_drive explicitly out of scope for that run - not yet started.
- KP-109 TVXQ (Japan migration) -> `tvxq-great-migration` (confirmed via
  manifest.json `script_id` field). Same pre-processed state as KP-108:
  stages 1-3 done, images/Drive not started.
- KP-110 Seventeen (contract renewal) -> `seventeen-owns-the-machine`
  (confirmed via manifest.json `script_id` field). Pre-processed 2026-12-04:
  stages 1-3 done, images/Drive not started (distinct from KP-101, which is a
  different Seventeen story already shipped).
- KP-111 Stray Kids (noise to No. 1) -> `stray-kids-turned-it-down` (confirmed
  via manifest.json `script_id` field). Pre-processed 2026-12-04: stages 1-3
  done, images/Drive not started.
- KP-112 BLACKPINK (four empires) -> `blackpink-four-empires` (confirmed via
  manifest.json `script_id` field). Pre-processed 2026-12-04: stages 1-3 done,
  images/Drive not started.
- KP-113 Super Junior (built to graduate) -> `super-junior-built-to-graduate`
  (confirmed via manifest.json `script_id` field). Pre-processed 2026-12-04:
  stages 1-3 done, images/Drive not started.

**UPDATE 2026-12-11: KP-109 through KP-113 scripts were REWRITTEN in the
tracker.** All the prep listed above for them is stale and must be discarded,
not reused. KP-109 is being redone as `tvxq-three-restarts` (old
`tvxq-great-migration` removed in commit 8b36008). KP-110..113's old folders
(`seventeen-owns-the-machine`, `stray-kids-turned-it-down`,
`blackpink-four-empires`, `super-junior-built-to-graduate`) are still on disk
but stale; remove and redo each from the tracker's new script when its turn
comes. KP-108 shipped in style-3 after a rejected style-5 attempt.

**DONE 2026-12-11:** all five rewritten scripts pre-processed in style-3,
including the built gen/ prompt layer (audit clean), so only images + Drive
remain for each: KP-109 `tvxq-three-restarts` (63 frames), KP-110
`seventeen-nobody-left` (71), KP-111 `stray-kids-kept-the-noise` (56),
KP-112 `blackpink-four-stars` (57), KP-113 `super-junior-refused-to-end`
(57). Prompts are in `.gemini-run/prompts-<slug>.json`.

**Why:** the user wants to direct work purely by Script ID going forward, so
I need this mapping to find the right project directory without re-asking
each time. Only `exo-survived-everything` and `tvxq-great-migration` carry an
explicit `script_id` field in manifest.json; every other project's manifest
predates that convention, so the rest of this mapping is by title/subject
match, not a machine-checked field - re-verify before assuming blind.

**How to apply:** when the user gives a bare Script ID, check this memory
first, then confirm against the project's own manifest.json/video_title
before acting, since most of this list is an unconfirmed name match, not a
pinned field. Update this memory whenever a new script_id field is added or
a mapping is confirmed/corrected.
