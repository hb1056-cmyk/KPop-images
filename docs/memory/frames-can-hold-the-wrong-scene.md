---
name: frames-can-hold-the-wrong-scene
description: A downloaded frame can be a different scene's image, and nothing in the pipeline notices because it still looks like a valid frame.
metadata:
  type: feedback
---

Run `bin/check_frames.py <project>` after every image set, before the contact
sheets. It reads which reserved colours each scene's prompt requires and forbids,
and tests the saved PNG against that fingerprint.

**Why:** on 2026-10-25 eight of 72 frames held an earlier scene's image, in
batches that reported no failures. The cause was `model-response` `.last()`
resolving to a previous turn while the new one was still rendering; the driver
must capture the turn count first and use `.nth(before)`. This is a stronger
version of [[gemini-one-thread-per-scene]] — it is not about thread length.

Nothing else catches it. The filename is correct (it comes from the loop
variable), the dimensions are right, the md5s are unique, and a contact sheet
shows a perfectly good frame. Only the *content* is wrong.

**How to apply:** confirm each flagged frame by eye before regenerating — the
check's own first run was wrong, confusing MUTED GOLD with WARM OCHRE and
reporting 23 flags where there were 11. A failing check is as likely to be wrong
as the thing it checks. Also: one stalled send wedges the composer and kills the
rest of its batch, so the driver starts a fresh thread after any failure.
