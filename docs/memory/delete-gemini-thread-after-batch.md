---
name: delete-gemini-thread-after-batch
description: Delete each Gemini chat thread as soon as its frames are saved; never leave the cleanup as manual work.
metadata:
  node_type: memory
  type: feedback
  originSessionId: f01c1338-5496-4e18-9cac-cbe72932ec13
  modified: 2026-11-26T21:57:00.608Z
---

At stage 4, once a batch's images are written to disk, delete that Gemini
conversation as part of the same run. Do not leave the threads to accumulate.

**Why:** a 67-frame set opens roughly nine threads (see
[[gemini-one-thread-per-scene]]), and deleting them one by one in the Gemini
sidebar is tedious manual work the user ends up doing by hand. They were doing
exactly that mid-run on 2026-10-28.

**How to apply:** delete the thread only AFTER its frames are confirmed on disk
in `.gemini-run/raw/` — the bytes must be safe before the thread goes. Do it at
the end of each batch, in the driver, not as a separate pass at the end of the
run: a thread deleted immediately cannot be confused with the live one. Deleting
a thread after its frames are saved is harmless; the capture reads the open page,
never the history.

**Two traps when clearing a backlog of threads in bulk (2026-11-01).**

*The sidebar is capped and backfills, so a count is not evidence.* The list
loads at most ~60 conversations; delete one and an older hidden one slides in,
leaving the count unchanged. "The list shrank" therefore reports failure on a
deletion that worked. **The evidence is the targeted conversation's own id
disappearing** (`a[href*="<id>"]` gone), never the row count.

*A leftover `cdk-overlay-backdrop` silently blocks everything.* If a confirm
dialog is left open — easy, since the dialog does not survive between tool
calls — the backdrop intercepts every pointer event and the next loop does
nothing while appearing to run. One loop reported 22 deletions and changed
nothing. Press Escape and assert `.cdk-overlay-backdrop` count is zero at the
top of each iteration, and never count "no exception thrown" as success.

**Only the pipeline's own threads.** These accounts hold the user's personal and
unrelated business chats mixed in with generation threads. Delete on a POSITIVE
match against illustration vocabulary plus an explicit keep-list, so anything
unclassifiable survives; never delete by "everything recent". Confirmed with the
user on 2026-11-01: *"if it doesn't look like pipeline work you can leave it
in."* Related: [[bridge-server-outlives-the-session]].

**Cleanup itself can trip the 429.** On 2026-11-08 the `google.com/sorry`
interstitial arrived during thread cleanup after twenty-one consecutive page
loads with **no prompts sent at all** — navigation is what the limit counts, not
generation. Worse, a loop that verifies a thread by reading its text will read
the 429 page, find no marker, and report **"not a pipeline thread, keep"**: a
safe-looking answer that is the wrong page. Assert the URL is still on the
expected origin before trusting anything read, and treat a 429 as invalidating
every result after it. Also: the sidebar row is **not mounted** on a direct
`/app/<id>` URL, so verify in one pass and delete from a single `/app` load
rather than navigating per row, which doubles the loads.

**VERIFY AGAINST THE CONVERSATION, NEVER `document.body.innerText`.** On
2026-11-08 a cleanup loop checked each thread's body text for the prompt
preamble before deleting it, and reported **PIPELINE for the account owner's own
chats**. The sidebar lists every conversation title, and one of that run's own
threads was titled *"Output ONLY the drawing itself, filling the entire 16:9
frame…"* — so the marker was present on literally every page in the account. A
body-wide check is therefore not a check at all; it would have deleted two of
the user's chats. Scope it to the turns:

    const turns = Array.from(document.querySelectorAll('user-query, model-response'));
    const convo = turns.map(t => t.innerText).join('\n');

Scoped, the same five ids split correctly: the two personal chats read KEEP and
the three pipeline ones read PIPELINE. Keep an explicit KEEP list as a second
guard and refuse any id on it, whatever the content check says.

**Updated 2026-11-11: delete from the SIDEBAR, never by navigating to each
thread.** Navigating to eighteen threads to verify them, then navigating again
to delete them, trips the HTTP 429 interstitial on the first delete. Every row
is in the sidebar on every page, so the delete loop needs no `page.goto` at all:
hover the row, More options, Delete, confirm. Seventeen deleted in one pass with
no 429. Verify first (that pass must navigate), then wait, then delete without
navigating. The cooldown ran past half an hour, not the eight minutes I first
allowed. And **a blank page is not a clean account** — a probe that returns zero
conversations while the account label is also missing is SIGNED OUT, not empty.
Confirmed by the account owner: the password had been changed. A signed-out
Gemini index renders as a blank app shell at the same URL instead of redirecting
to a sign-in page, so it is indistinguishable from an empty history unless the
account label is checked. If the label does not resolve, report "could not
read", never "clean" — and expect an index to drop out of the overflow rotation
between sessions, needing a by-hand sign-in before the run.

**Updated 2026-11-26: a debugging-heavy run is exactly when this gets
skipped.** On bts-exo-doors, fixing the driver mid-run (busy-detection, error
regexes, thread-continuity bugs - see [[busy-detection-needs-a-structural-signal]]
and [[browser-tool-state-does-not-persist]]) rotated through sixteen threads
instead of the usual eight or nine, and none were deleted — the whole run was
declared complete with all sixteen left sitting in the sidebar, caught only
because the user asked "you didn't delete the chats." The rule does not get a
pass just because the run was messy or the attention was on a different bug;
if anything, a chaotic run needs the cleanup checked MORE deliberately, not
less, precisely because it is the run most likely to have forgotten it. Do
not treat stage 4 as finished until the thread list for that session's
account is confirmed empty (or down to its pre-run baseline).
