---
name: verify-drive-with-harvest-code
description: Drive upload verification is generated per project by bin/harvest_code.py; never hand-edit a harvest URL
metadata:
  type: reference
---

After a Drive upload, run `python3 bin/harvest_code.py projects/<slug> > .pwsend/gen/h.js` and execute it with `browser_run_code_unsafe` using `filename` (path must be under the repo). It takes the folder id from the manifest (`stages.4_drive.folder_id`, so record it right after creating the folder) and the expected names from a fresh `upload_list.py` walk, and returns verdict PASS/FAIL (missing, extra, duplicate names, manifest title on the page, non-"me" owners). Proven 2026-12-25: PASS on TWICE, FAIL when pointed at the Super Junior folder.

**Why:** the old `.pwsend/harvest_list.js` had a hard-coded folder URL; a forgotten edit would verify the previous project's folder. [[drive-harvest-lies-three-ways]]

Also: `bin/envload.py` makes the TTS scripts read `.env` themselves (`.env` wins over `~/.zshrc`, which exports a different ELEVENLABS_VOICE_ID). See [[run-the-pipeline-unattended]].
