---
name: tts-can-skip-a-repeated-phrase
description: ElevenLabs can silently skip a repeated n-gram; the alignment file cannot detect it, only measuring speech duration in the window can.
metadata:
  type: project
---

**ElevenLabs will sometimes not speak a phrase it was sent**, and the usual
stage-2 checks do not see it. On 2026-10-22 (`key-second-stage`) the words
"Very few build one" were simply absent from the audio.

**The tell:** the ASR is missing a whole PHRASE rather than differing on a
word. Treat that completely differently from the orthography classes.

**`02-alignment.json` CANNOT ANSWER THIS, and I got it wrong by trusting it.**
It is ElevenLabs' character timing for the text that was **sent**, not
recognition of what came back. It allocated a full 4.4-second slot to a clause
the model never spoke. The alignment confirms what was *requested*, never what
was *spoken*.

**The test that works is duration.** Cut the window the alignment claims and
measure it:

```bash
ffmpeg -ss <start> -to <end> -i 02-narration.mp3 /tmp/w.mp3
uvx --from mlx-whisper mlx_whisper --language en /tmp/w.mp3
ffmpeg -i /tmp/w.mp3 -af "silencedetect=noise=-35dB:d=0.3" -f null -
```

~2.3s of speech where the phrase needs ~4s is conclusive.

**Cause and fix: a repeated n-gram.** The skip sat across *"build one. Very few
build one that"* — a three-word repetition spanning a sentence boundary, the
shape TTS models deduplicate. **Rewrite to remove the repetition**; re-rendering
the same text invites the same skip.

**Cheap standing check:** compare script and ASR word counts. Matching exactly
is good evidence nothing was dropped; a deficit on the ASR side is the cheapest
flag that something was.

See [[always-probe-pronunciation-before-tts]].
