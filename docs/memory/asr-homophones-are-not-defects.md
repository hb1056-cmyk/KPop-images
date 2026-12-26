---
name: asr-homophones-are-not-defects
description: A term homophonous with another word reads as a recurring ASR error for a whole script; check once, record it, never chase it.
metadata:
  type: reference
---

When a script's key term is a homophone of another word, `verify_asr` reports it
as a difference at **every occurrence** and drags the similarity figure down, and
it is not a defect. In `seventeen-paid-for-gaze` the central term *gaze* decoded
as *gays* in three of five occurrences; *Carats* decoded as *carrots*. Both pairs
are identical in sound, so the transcriber is choosing the commoner spelling of
audio that is already correct.

**Why:** it looks exactly like a bad render — 92.4% similarity instead of the
usual 97.5% — and it invites a re-render that cannot change anything.

**How to apply:** when a diff shows the same substitution repeatedly, ask whether
the two words sound the same before anything else. Record the verdict so the next
run does not re-litigate it. Two further techniques for when ASR snaps to a real
word are in `docs/pronunciation.md`: **ZCR in the low-energy region** separates a
stop closure from a weak fricative (energy alone cannot), and **LPC formants**
separate two vowels the transcriber spells the same.
See [[always-probe-pronunciation-before-tts]] and [[whisper-loops-mid-file]].
