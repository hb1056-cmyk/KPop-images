---
name: gemini-daily-image-cap
description: Gemini's daily image cap landed at ~96 frames in one sitting; probe BOTH accounts before starting a large set.
metadata:
  type: project
---

Gemini's daily image-generation limit stopped a 166-frame set at **96 frames**
on 2026-11-18. The thread title becomes "Image Generation Limit Reached"; the
driver still reports sends going through and simply saves nothing.

**Why:** a set materially over ~96 frames will not finish on one account in one
day. That is a fact to know at stage 3, when the frame count is chosen, not at
frame 97. Cut-point mode makes large sets easy to produce — 166 frames for a
25-minute script — so it makes this wall much easier to hit.

**How to apply:** probe `/u/0` **and** `/u/1` for a resolving account label
before generating, since a signed-out account renders as a blank shell rather
than a sign-in page. Check `/state` between driver calls, not just the driver's
return value, or a loop burns its whole timeout producing nothing. Resuming
costs nothing: `/next` returns only what is missing and counts promoted frames
as done. Related: [[delete-gemini-thread-after-batch]],
[[bridge-server-outlives-the-session]].
