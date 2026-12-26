---
name: drive-folder-ownership-to-owner
description: Stage 5 means creating the folder while signed in as drive-owner@example.com, so she owns it. No ownership transfer.
metadata:
  type: project
---

**Do not transfer ownership. Sign in as `drive-owner@example.com` and create the
folder there.** The creator is the owner, so she owns it from the moment it
exists. Folders go in *Kpop All Day images*, which is in her My Drive.

**Why:** the transfer route was removed on 2026-10-29. A transfer is only an
*invitation* — ownership does not move until the recipient accepts — so three
projects were reported "invitation sent", which was true and meant nothing had
been delivered.

**How to apply:** the user says when the account is live; do not assume it.
Discover the `/u/N/` index that session and **re-read the account label on the
folder page itself**, because Google silently redirects between indices. Refuse
to create a folder whose name already exists in the parent. Build the set with
`bin/upload_list.py` ([[upload-set-from-directory-walk]]) after running
`bin/clean_transcript.py`, and verify by diffing Drive against an independent
directory walk, counting duplicate names
([[drive-upload-can-duplicate-a-file]], [[drive-list-is-virtualized]]).

**The backlog was not real.** On 2026-10-30 the three projects believed missing
were all present, populated and owned by *her* — re-uploaded by hand. Check the
parent from her account before re-sending anything; the **owner column** is what
distinguishes a folder she can see from one she owns, and acting on the briefing
alone would have made three duplicates.

Folder names are the video title with apostrophes and any trailing full stop
dropped. See [[no-broll-for-branded-segments]] for the other standing rule.
