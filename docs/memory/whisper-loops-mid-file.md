---
name: whisper-loops-mid-file
description: Whisper hallucination loops fire mid-file too, and they cluster exactly where real TTS skips happen.
metadata:
  type: feedback
---

A repeating one-line loop in a whisper transcript is evidence about whisper, not
about the audio — and it is not confined to the end of the file. Settle it on the
audio: `silencedetect` across the whole file first, then clip the suspect window
and re-transcribe it **in a fresh context**, which is where the loop does not
survive.

**Why:** both loops on 2026-10-24 fired immediately after narration containing a
repeated n-gram, which is the same neighbourhood that produced a *genuine* TTS
drop on an earlier video. So the suspicion is always worth having and never
worth resolving with a second full-file transcript.

**How to apply:** build the similarity figure from loop-free segments, and run a
repeated-6-gram check on each segment before trusting it — one four-way split had
a third loop hiding inside it. Discard a looping segment, never patch it. Relates
to [[tts-can-skip-a-repeated-phrase]].
