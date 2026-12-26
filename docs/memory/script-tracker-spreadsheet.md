---
name: script-tracker-spreadsheet
description: "Google Sheet the user directs work from by Script ID (KP-NNN) - pipeline status, links, editor, handoff date."
metadata:
  node_type: memory
  type: reference
  originSessionId: f01c1338-5496-4e18-9cac-cbe72932ec13
  modified: 2026-12-03T20:07:29.684Z
---

The user tracks all K-Pop All Day video production in one Google Sheet,
"Kpopallday scripts tracker" (fileId
`1K5vzqydVwOiRW-zt4Iy--_HVwasJNNv63mqAzq3DqXs`, readable via the Google
Drive connector's `read_file_content`). The user directs work by naming a
Script ID (e.g. "KP-107") and expects me to look up its row for context
before acting.

**Sheet1** columns: Script ID, Video Title, Format, Writer, Pipeline
Status (Script Created -> Script Cleanup -> Delivered to Editor, etc.),
Raw Script Repository (full script text), Cleaned Script Link, Audio/VO
Link, B-Roll Footage Link, Editor, Target Handoff Date, Notes. A summary
header block above row 6 totals scripts by pipeline stage (producer
queue / ready for editor / delivered to editor).

**Sheet2** holds title/thumbnail ideas per video, keyed by a lowercase
short name (e.g. "viviz", "new jeans", "shinee") rather than the Script
ID - match by group name, not ID, when looking something up there.

**How to apply:** Script IDs map 1:1 to this repo's `projects/<slug>/`
directories (e.g. KP-107 = `projects/girls-generation-blueprint/`), but
the mapping isn't written down anywhere explicit yet - match by video
title/group name. When the user gives a bare Script ID, check this sheet
first for pipeline status, editor, and handoff date before touching the
project directory.
