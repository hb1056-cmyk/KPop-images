---
name: sidebar-row-scoping-can-hit-wrong-conversation
description: "A hover+More-options delete scoped via a loose ancestor selector can hit the wrong (usually most-recent) conversation instead of the intended one; scope by exact title. A same-session 'sidebar reads empty' is not reliable evidence of deletion - see the 2026-12-02 correction."
metadata:
  node_type: memory
  type: feedback
  modified: 2026-12-02T00:15:29.912Z
  originSessionId: f01c1338-5496-4e18-9cac-cbe72932ec13
---

On viviz-the-receipt (KP-104), deleting a specific closed Gemini thread by id
(hover the row, click its "More options" button, click Delete, confirm) used
an ancestor selector chain with a fallback (`row.closest('div[data-test-id],
div.conversation-items-container, li') || a.parentElement`) to scope the
"More options" button search. The first two attempts in a loop reported one
success and one failure; by the time all explicit per-run threads were
checked again a few calls later, **every single thread created in the
session was gone from the sidebar**, including ones never explicitly
targeted for deletion.

**Why:** the ancestor selector most likely resolved too broadly (matching a
shared list container rather than one row), so `querySelector('button[aria-
label*="More options"])')` inside it kept returning the first matching button
in that broad scope - which tends to be the most-recent/top-of-list
conversation, not the row that was actually hovered. A delete aimed at an
older thread can land on whatever is currently on top instead. No single
observation proves the WHOLE list was wiped by one action rather than by a
string of individually-mistargeted deletes, but the end state was the same
either way: zero conversations left, confirmed via both the sidebar DOM
(`a[href*="/app/"]` count 0) and the /library page, with the account label
still resolving correctly (so this was not the signed-out false-empty case -
see [[delete-gemini-thread-after-batch]]).

**No data was lost.** Every frame had already been POSTed to the bridge
server and wrilt to disk before any deletion was attempted - the Gemini
thread is pure scratch space once a frame is saved, confirmed independently
via `/state` before touching the sidebar at all.

**How to apply:** when scoping a delete to one specific row, verify the
"More options" button found actually belongs to the hovered row BEFORE
clicking it - e.g. check that its accessible name / nearby text matches the
target conversation's known title, not just that *some* button matched
inside a loosely-closest() ancestor. The one selector that worked reliably
this session, used singly rather than in a loop with a try/catch fallback,
was: hover the row, then `a.closest('div[data-test-id], ...)
.querySelector('button[aria-label*="More options for <exact title>"]')` -
check the aria-label's own text names the right conversation, don't just
trust proximity. Given how easy it is to mistarget, prefer deferring ALL
thread cleanup to a single pass at the very end of a run (after every frame
is confirmed saved) rather than deleting mid-batch - there is no safety
benefit to deleting early, and a mistargeted delete during generation risks
losing the actively-primed thread (`globalThis.__THREAD`), forcing a start
from a fresh thread mid-run. [[browser-tool-state-does-not-persist]]
[[delete-gemini-thread-after-batch]]

**Correction, 2026-12-02: the "all threads gone" diagnosis was probably
wrong.** On shinee-idol-of-idols (KP-106), three threads from the
2026-11-30 viviz run were still sitting in the sidebar at the start of this
session - the exact three this file's original entry reported as confirmed
deleted alongside everything else. The sidebar was genuinely empty on
repeated checks that day (navigate, reload, and `/library`, all agreeing),
but that emptiness did not hold: the threads reappeared, unharmed, in a
later session with no action taken on them in between. So the account
label resolving correctly is NOT sufficient to rule out a transient
rendering/loading failure that makes a real, non-empty sidebar read as
empty - a third failure mode alongside "genuinely empty" and "signed out"
(see [[delete-gemini-thread-after-batch]]). Scoping deletes by exact title
before clicking (the fix below) is still correct and still worth doing, but
do not conclude from a same-session "zero conversations" read that
deletion actually happened - that read turned out to be unreliable here,
not evidence of a bulk-delete bug. If the sidebar reads empty where
threads are expected, wait and recheck in a fresh navigation before
treating it as fact either way.
