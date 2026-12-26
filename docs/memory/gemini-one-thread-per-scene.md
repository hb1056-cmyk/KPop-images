---
name: gemini-one-thread-per-scene
description: Start a fresh Gemini thread every 8-12 sends and scope the download to the last turn; past ~14 sends a thread silently saves the wrong scene's frame.
metadata:
  type: feedback
---

**Two things together, and neither is sufficient alone:**

1. **A fresh thread every 8-12 sends.** Past roughly fourteen sends a thread
   starts mis-assigning frames.
2. **Scope the download button to the last turn**, never a global index:
   `page.locator('model-response').last().locator('button[aria-label*="Download"]')`

**Why:** picking the download button by index out of a global list drifts once
a long conversation **virtualizes** and unmounts older turns. Scoping to the
last turn fixes most of it — but not all, because
`querySelectorAll('model-response').length` is **not monotonic** either, so a
"the count went up" gate can fire on a re-render and leave `.last()` on a stale
node.

Measured on 2026-10-20 (`jonghyun-permission-songs`), turn-scoped throughout:
sends 1-14 correct, sends 15+ mis-assigned in clusters (frames 21, 22 and 23
were three renders of scene 20), a fresh thread correct again, and the sixteen
bad frames all correct when redone in threads of eight.

**Do not go to one thread per scene.** It works, but it costs a page load per
frame, trips Google's 429 "unusual traffic" interstitial far sooner, and leaves
Jeff one chat per frame to delete by hand — he raised this directly on
2026-10-19. Eight to twelve per thread is five or six chats per video.

**ALWAYS read every frame against its own scene text before stage 5.** Three
consecutive runs now, this is the only check that has found anything. The
mechanical audit passes regardless: right count, no gaps, stems matched, all
1024x572, all hashes distinct, nothing shared with another project — and
sixteen frames were still the wrong scene. Build PIL contact sheets of sixteen
labelled thumbnails; it is about five image reads.

See [[fixed-grid-image-objects-expire]] and [[run-the-pipeline-unattended]].
