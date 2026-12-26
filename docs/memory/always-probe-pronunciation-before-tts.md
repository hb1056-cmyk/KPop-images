---
name: always-probe-pronunciation-before-tts
description: Always run pronunciation probes before the ElevenLabs render; adjudicate by ASR round-trip, and when that is inconclusive decide by own judgement rather than stopping to ask.
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 78759e75-b765-48ff-b257-1921a91fb781
  modified: 2026-09-08T00:00:00.000Z
---

Always probe pronunciations and settle them BEFORE running the stage 2 ElevenLabs
render. Do not offer to skip the probes. Never block the pipeline waiting on the
user: the run is hands-off start to finish, and the user reviews the finished
output at the end.

**Why:** TTS credits are spent per render, and a mispronounced name is only
fixable by re-rendering. Stage 2 is the point where mistakes stop being free —
the script approval is the last cheap checkpoint. On the dating-silence-dividend
video the probes were run but never adjudicated, and the render went out using the
names as written, which left an unverified pronunciation baked into a finished
11-minute audio file. The probes themselves are unattended and cheap, so they stay;
what was removed (2026-09-08, at the user's explicit direction after being told the
tradeoff) is the human A/B that `docs/pronunciation.md` reaches for when the machine
methods fail.

**How to apply:** After the script is approved and before `bin/stage2_tts.py`,
extract every proper noun and non-English word from the script, run
`bin/probe_pronunciation.py`, and adjudicate by ASR round-trip per
`docs/pronunciation.md` — never by asking the user to listen and pick. Record
winners in `pronunciations.json`, and record names whose plain spelling won under
`_confirmed_as_written` so they are not re-probed.

When the round-trip is inconclusive — the transcript snaps to a real English
phrase, or the DTW margin sits inside the `eleven_v3` noise floor — do NOT stop
and ask. Establish the target pronunciation from an outside source in writing,
decide by best judgement, and write that reasoning into the entry's `note` field
saying the call was a judgement rather than a clean round-trip. A wrong entry
persists into every later video, so the note is what makes it findable later.
Still run the free unattended checks: the two-language decode, and the final
full-render transcript diff against `02-transcript-timed-clean.txt`.
