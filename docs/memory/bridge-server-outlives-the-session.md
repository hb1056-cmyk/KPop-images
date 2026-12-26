---
name: bridge-server-outlives-the-session
description: "The Gemini batch bridge on port 8731 survives between sessions and will serve the previous project's prompts; verify its identity before generating."
metadata:
  node_type: memory
  type: feedback
  originSessionId: f01c1338-5496-4e18-9cac-cbe72932ec13
  modified: 2026-10-31T20:42:23.575Z
---

The `.gemini-run/server.py` bridge keeps running after a session ends. Start a
new one and it dies with "Address already in use" into a log nobody reads, while
every request goes to the **old** one — serving the **previous project's**
prompts. On 2026-10-31 that produced 54 frames of the wrong video and burned the
account's whole daily image quota, leaving the real set unfinished.

**Why:** the fixed grid names every window `NN_m-ss`, so filenames are a
function of runtime, not content. `/next` returning `['01_0-00','02_0-10']`
looks correct for *every project in the repo*. A check that cannot fail is not a
check, and every per-frame check downstream passed too — the frames were valid,
correctly sized, uniquely hashed PNGs of the wrong scenes.

**How to apply:** before the first send of any run, `curl /whoami` and assert
the sha256 of the prompt set matches this project's; the driver should abort the
batch on a mismatch. If a run must start fresh, `lsof -nP -iTCP:8731 -sTCP:LISTEN`
and kill what is there — never assume a listening server is yours. Probe for a
listener by **connecting**, not binding: a bind probe lacks `SO_REUSEADDR` and
false-alarms on the `TIME_WAIT` socket of a server just killed. Suspect this
whenever frame counts disagree with the scene count by a few, which is how it
was finally caught. Related: [[frames-can-hold-the-wrong-scene]],
[[checks-fail-wrong-as-often]], [[delete-gemini-thread-after-batch]].
