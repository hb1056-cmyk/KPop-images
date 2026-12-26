---
name: mcp-timeout-does-not-stop-the-browser
description: An MCP idle-timeout abort kills the client call, not the browser-side script — orphaned Playwright loops keep running and keep spending quota.
metadata:
  type: feedback
---

When a `browser_run_code_unsafe` call aborts on the MCP idle timeout, **only the
client call ends. The script keeps running in the browser.** A loop that sends
several batches will carry on sending after the tool has reported failure.

**Why:** on 2026-11-18 two multi-batch calls timed out on the overflow account.
Both loops kept going, kept creating threads and kept spending image quota,
which is part of why that account burned through its limit so quickly — and it
looked, from the transcript, like nothing was happening. The account owner
noticed threads still appearing and asked about it.

**How to apply:** run ONE batch per tool call, so there is never a loop to
orphan; the call returns in a few minutes and nothing outlives it. If a
multi-batch call does time out, assume it is still running: stop the bridge
server (the driver asserts `/whoami` and fetches `/next` before every batch, so
a dead bridge ends the orphan at the next batch boundary), then confirm it has
stopped by counting sidebar threads twice across a gap before doing anything
else. Related: [[bridge-server-outlives-the-session]],
[[delete-gemini-thread-after-batch]], [[gemini-daily-image-cap]].

**A user-interrupted call orphans a loop exactly like a timeout does (2026-11-22).**
Pressing stop, or the permission classifier refusing mid-flight, ends Claude's
side of the call and nothing else. The browser-side loop keeps pasting prompts,
keeps sending, and keeps generating. It announced itself here by populating the
composer while the owner was using the browser by hand, and by banking a frame
minutes after the project's staging had been cleared.

**How to tell:** read the bridge's /state twice across a gap. A count that moves
while you believe nothing is running IS the orphan. On this run /state showed a
frame saved after the browser had been handed over.

**How to stop it:** kill the bridge first - that is one Bash call, it needs no
browser contention, and it starves the loop of both prompts and anywhere to
save. It does NOT stop sends already queued in the loop's own item list, so the
decisive kill is closing the page the loop drives. When the owner is working in
that browser, say so and let them close it rather than closing it under them.

**The real fix is structural:** one item per tool call, not one batch. A batch of
eight is eight sends that an interrupt cannot reach.
