---
name: drive-list-is-virtualized
description: A partial harvest of Drive's file list reads as a confident "files are missing", not as a broken check.
metadata:
  type: feedback
---

When verifying a Drive upload, do not scroll the file list to harvest it. Set
the viewport to ~9000px tall, load the folder, and collect `c-wiz div[data-id]`
in one pass, keyed by **id** (keying by name collapses the duplicate-upload
defect you are looking for).

**Why:** the list is virtualized and recycles DOM nodes. Two different scroll
strategies each returned the same stale 28-row window out of 75, and the names
they returned were a plausible contiguous block — indistinguishable from a
genuinely interrupted upload. A short harvest is a harvest bug until a
*different* mechanism says otherwise; two scroll attempts agreeing proves
nothing, because they share the assumption.

**How to apply:** tall viewport, one pass, key by id, restore the viewport
after. Then diff against a fresh `os.walk`, per
[[upload-set-from-directory-walk]]. See also
[[drive-upload-can-duplicate-a-file]] and [[drive-transfer-dialog-lies]].
