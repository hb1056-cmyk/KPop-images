# Kpop-images

Production pipeline for the **Kpop All Day** YouTube channel: raw article → fact-checked script → narrated audio → timestamped scene list → MS-Paint-style illustrations, one per scene, named so they drop straight into the edit.

This repo documents the process and holds the finished image sets.

---

## The pipeline

| # | Stage | Tool | Output |
|---|-------|------|--------|
| 1 | Article → script | Claude | Clean, fact-checked script with ElevenLabs v3 emotion tags |
| 2 | Script → audio | ElevenLabs API | Narration in a fixed voice |
| 3 | Audio → timestamps | ElevenLabs alignment | Per-character timing for the script |
| 4 | Timestamps → scene list | Claude | Prompt doc: one scene per cut point |
| 5 | Scene list → images | Gemini (browser) | One PNG per scene, timestamp-named |
| 6 | Project folder → Drive | Drive web (browser) | Per-video subfolder in the shared Drive |

Stages 1 and 4 are judgment calls made in conversation. Stage 4 has a mechanical
alternative — see [docs/fixed-grid-mode.md](docs/fixed-grid-mode.md). Stages 2, 3, 5 and 6 are mechanical.

### Two things worth knowing about the shape

**Stages 2 and 3 are one API call, not two.** ElevenLabs' text-to-speech endpoint has a `with-timestamps` variant that returns audio *and* character-level alignment in the same response. The separate VTT round-trip only existed because files were being moved between apps by hand. Alignment data is also strictly better than a subtitle file: character offsets give exact sentence start times rather than cue boundaries.

**Everything downstream depends on the audio.** Timestamps derive from the render, so any script edit invalidates the alignment, the scene list, and every image. Approving the script before spending TTS credits is the cheap checkpoint; there is no cheap one after it.

---

## Image sets

Finished frames stay **local and untracked** — they are build output, they are large, and they change as frames get regenerated. A curated handful lives in [examples/](examples/), each chosen to demonstrate a documented technique.

| Directory (local) | Video | Frames | Naming |
|-------------------|-------|--------|--------|
| `images/` | K-Pop Contracts | 26 | `NN_m-ss.png` |
| `images-bts/` | BTS Made K-pop Bigger | 33 | `MM-SS.png` |
| `images-shinee/` | SHINee Solo Careers | 37 | `MM-SS.png` |
| `images-grammy/` | Grammy Asian Pop Category | 34 | `NN_m-ss.png` |
| `images-exo/` | The Paperwork Wall (EXO-CBX vs SM) | 91 | `NN_m-ss.png` |

All frames are 1024×572 (16:9). 221 total.

### Naming

Two conventions, both sorting in playback order:

- **`NN_m-ss.png`** — used when the source doc gives one timestamp per scene (`01_0-00.png`, `31_9-11.png`). The sequence prefix keeps ordering correct regardless of minute digits, and lets optional scenes slot in as `08b_2-14`.
- **`MM-SS.png`** — used when the source doc names the file explicitly in the scene header. Zero-padded, so it already sorts correctly without a prefix.

Match whichever the source doc implies rather than imposing one.

---

## Repo layout

```
bin/        pipeline scripts
projects/   one folder per video — all stage outputs live here
styles/     the STYLE BLOCK for each visual style — pick one per project
scripts/    stage 1 — fact-checked narration, with v3 emotion tags
prompts/    stage 4 — scene docs: one entry per cut point, with timestamps
images*/    stage 5 — finished frames
docs/       how to do stages 4 and 5 without repeating known mistakes
```

- **[styles/](styles/)** — Style 1 (MS Paint amateur, all five videos so far) and Style 2 (muted storybook crowds, new). Paste the block ahead of every scene.
- **[docs/prompting.md](docs/prompting.md)** — how to write a scene prompt that survives. The anti-document preamble, word whitelists, failure modes and their fixes. Read this before writing a new prompt doc.
- **[docs/drive-upload.md](docs/drive-upload.md)** — stage 6. Why the browser is the only route that reaches the shared folder, and why rclone's failure here is silent.
- **[docs/pronunciation.md](docs/pronunciation.md)** — how to decide which respelling won a probe, by ASR round-trip rather than by ear. Read this before writing anything into `pronunciations.json`.
- **[docs/automation.md](docs/automation.md)** — driving Gemini through Playwright: image extraction, silent stalls, quota limits, and the checks that catch a lost frame.
- **[docs/cloudflare-mode.md](docs/cloudflare-mode.md)** — the alternate stage 5: one frame per stateless API call to Cloudflare Workers AI instead of the Gemini browser. ~95 frames/day on the free allocation, native 16:9, shorter positive prompts plus a shared negative prompt. Loses motif consistency and paired frames; Gemini remains the default.
- **[docs/fixed-grid-mode.md](docs/fixed-grid-mode.md)** — the alternate stage 4: one frame per fixed 10s window instead of one per cut point. Faster to edit against, looser per frame. Cut-point mode remains the default; `scene_mode` in `manifest.json` records which a project used.

---

## Setup

```bash
cp .env.example .env   # then fill in real values
```

`.env` is gitignored and must stay that way — it holds a live ElevenLabs key.

To find a voice ID by name:

```bash
curl -s https://api.elevenlabs.io/v1/voices \
  -H "xi-api-key: $ELEVENLABS_API_KEY" \
  | python3 -c "import json,sys; [print(v['voice_id'], v['name']) for v in json.load(sys.stdin)['voices']]"
```

Current voice: **Kpop All Day More Energy** (`B6fNWrPIxY0nyTY8X99N`). The account also holds other voices; confirm the ID against the name before spending credits, since picking the wrong one is only obvious after a full render.

---

## Status

Stages 5 and 6 are automated end to end through the browser. Stage 2 is now scripted as [bin/stage2_tts.py](bin/stage2_tts.py) — one call for audio and timings, credit-gated behind `--confirm`. Stage 1 stays a judgment call made in conversation. Stage 4 does too in its default cut-point form, but [bin/chunk_10s.py](bin/chunk_10s.py) now supports a mechanical fixed-grid alternative.
