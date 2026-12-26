---
name: run-the-pipeline-unattended
description: Run the whole article-to-Drive pipeline start to finish without consulting the user or waiting to be told to keep going; flag issues in a single summary at the end.
metadata:
  type: feedback
---

Run all six pipeline stages end to end without stopping. Do not ask which option to
take, do not pause between stages for approval, and never end a turn mid-image-set
waiting to be told "keep going" — stage 4 runs all ~90 frames in one continuous push.
Flag anything questionable, but keep processing; deliver the flags and the judgement
calls together in one summary at the end.

**Why:** stated twice by the channel owner (2026-09-08 and 2026-09-11), the second
time as an explicit complaint about being consulted on every decision and having to
prompt the run forward. A human reviews only the finished output. The cost of a wrong
autonomous call is one flagged item in the end summary; the cost of stopping is the
whole run stalling.

**No stage boundary is a stopping point, and that includes stopping to report.**
This has now been got wrong twice in a row, at two different boundaries, and the
second time was after writing this very note:

- 2026-11-18, after stage 4: stopped to ask whether to proceed to the Drive
  upload, reasoning that writing to the owner's Drive is outward-facing and had
  not been asked for *this session*. Wrong: the standing instruction authorises
  the whole pipeline and the upload is its last stage.
- 2026-11-22, after stage 2: stopped to summarise the fact-check, the re-render
  and a judgement call about whether the mid-roll call to action gets art. No
  question was asked, but the turn ended, which stalls the run just the same.

So the rule is not "don't ask for approval." It is **don't end the turn**. A
progress report, a flagged judgement call, a correction worth showing off, and a
natural-looking checkpoint are all the same failure: the owner has to type "why
did you stop" to get the rest. Decide the judgement call, record it, keep going,
and put everything in one summary when the last stage is finished. The only
thing that stops a run is a genuine blocker that no assumption can get past,
such as a required account not being signed in.

**How to apply:** when a choice comes up, decide by best judgement, record the reasoning,
and continue. See [[always-probe-pronunciation-before-tts]] for the same rule applied to
pronunciation adjudication, and [[drive-folder-ownership-to-owner]] for the stage-6 step
that must not be skipped just because the upload toast looked final. The one thing worth
asking for is the article itself.
