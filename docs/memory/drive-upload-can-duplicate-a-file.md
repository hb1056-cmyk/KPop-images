---
name: drive-upload-can-duplicate-a-file
description: A Drive bulk upload can land one file twice as two file ids; count duplicate NAMES, not just the file count or the name set.
metadata:
  type: project
---

**A Drive bulk upload can silently upload one file twice.** On 2026-10-19
(`jonghyun-reply-songs`) an 88-file upload produced **89 rows**: `28_4-30.png`
arrived as two distinct file ids, identical size and timestamp. Drive permits
same-name files in one folder, so nothing complained.

**The upload banner is not a check.** It read "88 uploads complete" — the count
it was asked to send — and said nothing about what landed.

**Neither of the obvious checks catches it on its own:**
- a *file count* comparison reads 89 vs 88 as a surplus and cannot say which
  file, or whether something is also missing;
- a *name set* comparison (`set(drive) ^ set(local)`) reads it as perfectly
  correct, because every name is present and no name is extra.

**Count names with multiplicity.** `collections.Counter(drive_names)` and flag
anything with a count above one, as well as diffing the sets. Then delete the
extra copy after confirming the two rows match on size.

**Harvesting the row list:** the documented `scrollTop`-stepping technique
returned only 28 of 88 rows because the scroller element could not be found
from inside `page.evaluate`. What worked was driving the virtualized table from
the Playwright side — click the first row to give it keyboard focus, press
PageUp repeatedly to force the true top, then PageDown in a loop collecting
`tr[data-id]` until the set stops growing for four consecutive pages.

See [[upload-set-from-directory-walk]] and [[drive-transfer-dialog-lies]].
