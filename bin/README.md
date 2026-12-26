# Pipeline scripts

## `stage2_tts.py` — script to narration + timings

```bash
set -a && . ./.env && set +a
python3 bin/stage2_tts.py projects/<name>            # preview, spends nothing
python3 bin/stage2_tts.py projects/<name> --confirm  # renders, costs credits
```

Reads `01-script-tagged.txt`, writes `02-narration.mp3`, `02-alignment.json` and
`02-transcript-timed.txt` into the same folder.

**Rendering is gated.** Without `--confirm` the script prints the chunk plan, the
billable character count and an audio estimate, then exits without sending
anything. Credits can only be spent deliberately.

### What it handles

**Chunking.** Splits only at sentence boundaries when the script exceeds
`ELEVENLABS_CHUNK_LIMIT` (default 4800). A single sentence over the limit is an
error rather than a silent mid-sentence cut.

**Voice continuity.** Passes the previous request IDs so the voice does not
reset between chunks.

**Timestamp offsets.** This is the part that silently corrupts everything
downstream if it is wrong. Each chunk's alignment comes back relative to *that
chunk*, so every chunk after the first must be shifted. The offset used is the
**true audio duration** measured with `ffprobe`, not the last character
timestamp — trailing silence is real time that the alignment does not report,
and using the last timestamp would drift every scene progressively earlier.

**Emotion tags.** `[curious]`, `[dry]` and friends are consumed by the model but
still appear in the returned alignment. They are stripped, so the saved timings
map to spoken words only.

**Seam clamp.** The measured audio duration and the reported alignment disagree
by a few milliseconds, which can place the next chunk's first character just
before the previous chunk's last. Timestamps are clamped so they never step
backwards. Observed on the first real run: one point, 10 ms.

### Billing is not one credit per character

The first real run sent 8,566 characters and was billed **4,711 credits** — a
ratio of 0.55. `eleven_v3` evidently does not bill at one credit per character,
so the preview's character count is a **ceiling, not an invoice**. Treat the
quota check as conservative: if it says a script fits, it fits.

**Credit pre-flight.** The preview reports remaining balance and refuses to
render at all if the script would not fit:

```
billable characters: 78000
quota:               59,408 of 121,177 left on creator, resets 2026-08-24

*** NOT ENOUGH CREDITS: short by 18,591 characters. ***
```

This matters because a render that runs out midway **still bills for what it
sent** — you pay for a broken file. It also warns when a run would leave less
than a quarter of the balance behind.

If the key ever loses the `user_read` scope the check degrades gracefully to
`quota: unavailable` rather than blocking the run.

---

## `apply_pronunciations.py` — respell names for the voice

```bash
python3 bin/apply_pronunciations.py projects/<name>
```

Some names are read wrong by ElevenLabs and need respelling. The glossary lives
at `pronunciations.json`:

```json
"Onew": { "say": "Ohnyu", "superseded": ["Ohnew"] }
```

It rewrites `01-script-tagged.txt` only, and **refuses to finish if a respelling
has leaked into `01-script.txt`** — that file feeds the video description and
chapter titles, where "Ohnyu" would be visible to viewers.

**`superseded` matters.** A respelling that turns out to be wrong is still
sitting in old tagged scripts, and it matches neither the real name nor the new
respelling — so a naive find-and-replace silently does nothing and the bad audio
gets rendered again. Listing rejected spellings makes the tool normalise them
back to the real name first. Onew cost one wasted render before this existed.

Run it after writing the tagged script and before stage 2.
