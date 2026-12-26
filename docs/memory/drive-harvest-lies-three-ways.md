---
name: drive-harvest-lies-three-ways
description: Harvesting a Drive folder listing - a bare [data-id] matches a script tag, the suffix-strip loop cannot remove a new word, and the owner column only exists in list layout.
metadata:
  type: feedback
---

Three separate ways the Drive harvest reported the wrong thing on 2026-11-11,
all new:

1. **`[data-id]` matches a script tag.** Drive carries `window.WIZ_global_data`
   on an element with that attribute, and harvesting it dumped ~100KB of Google
   config into the transcript as the first "row". Filter on the id's SHAPE:
   20–60 characters, `[A-Za-z0-9_-]` only.
2. **The type-suffix strip loop cannot remove a word it has never seen.** The
   loop exists because the suffix grew from `Folder` to `Shared folder`; inside
   a folder the suffixes are `Image`, `Audio` and `Unknown`. It reported 94 of
   104 files missing while all were present. Anchor the name on a known
   extension instead: `/^(.*?\.(?:png|mp3|md|txt|json))\b/i`.
3. **The owner column only exists in LIST layout**, and in grid layout a missing
   column reads exactly like a folder with no owner. The column order also
   differs: the parent is `Name | Owner | Modified`, inside a folder it is
   `Name | Shared | Owner | Modified`.

**Why:** each one produces a confident wrong answer rather than an error, and
two of them would have been read as "the upload failed".

**How to apply:** switch to list layout before reading owners, take the owner
from the right index for where you are, and **read the column next to a row you
know says something different** — a transfer-era folder reading "Jeff" beside
the new one reading "me" is what proves the column is live. Related:
[[drive-list-is-virtualized]], [[drive-folder-ownership-to-owner]],
[[upload-set-from-directory-walk]].
