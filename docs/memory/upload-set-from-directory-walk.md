---
name: upload-set-from-directory-walk
description: Build the Drive upload set with bin/upload_list.py; a verification that reuses the build list proves nothing. The narration mp3 is the file that goes missing.
metadata:
  type: feedback
---

Build the stage-5 upload set with `python3 bin/upload_list.py projects/<slug>`,
and diff the harvested Drive listing against **its** output — never against the
list that was handed to the uploader.

**Why:** on 2026-10-05 the shinee-home-base folder shipped 97 files instead of
98. The list had been hand-built from `ls -1 *.md *.txt *.json`, a glob that
cannot match `.mp3`, so `02-narration.mp3` — the file the editor actually cuts
against — never went up. The post-upload check reported a confident "97/97,
0 missing, 0 extra" because it compared Drive against that same hand-built
list. The check wasn't weak, it was **circular**: a file absent from the build
list is invisible to any verification derived from the build list. The user
caught it after delivery and uploaded the mp3 by hand. Every earlier project
had shipped it correctly, so this was a one-run regression from typing the list
out instead of walking the directory.

**How to apply:** never hand-type or glob-by-extension the upload set.
`upload_list.py` walks the project directory, drops `.DS_Store` and other junk,
appends `images/*.png`, and refuses to emit anything when `02-narration.mp3`,
`03-scenes.md`, `01-script.txt` or `manifest.json` is missing. Expect
`frames + project files` (86 + 12 = 98 for shinee-home-base). The Drive harvest
returns one extra name — the parent folder's breadcrumb — so discard that
before diffing. Full writeup in `docs/drive-upload.md`.

More generally: when a check and the thing it checks share an origin, the check
is decorative. Make the verifying walk independent of the building walk.
See [[drive-folder-ownership-to-owner]].
