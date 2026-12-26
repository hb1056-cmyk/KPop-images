# Handoff: continuing this work on another machine

This repo is the **Kpop All Day** production pipeline: article → fact-checked script →
ElevenLabs audio → scene/cut breakdown → Gemini image frames → upload to Drive.
`README.md` explains the pipeline. This file explains what a fresh clone needs.

Account names and emails in this copy were replaced with placeholders
(`account-a@example.com` etc.). Use your own accounts. History was reset to a single
commit; older context lives in `projects/*/manifest.json` and `docs/memory/`.

## What is NOT in this repo (you must supply it)

| Missing | Why | What to do |
|---|---|---|
| `.env` | secrets, gitignored | `cp .env.example .env`, add `ELEVENLABS_API_KEY`. House voice id is in README "Setup". Scripts load `.env` themselves (`bin/envload.py`), and `.env` wins over the shell. |
| Generated frames (`projects/*/images/`) | large, gitignored | Frames for finished scripts are already in Drive. Only regenerate if you need to. |
| Browser sessions | never stored | Sign into Gemini and Google Drive **by hand** in the automation browser. Never automate a Google sign-in. |
| The script tracker sheet | private Google Sheet | Sheet id is in `docs/memory/script-tracker-spreadsheet.md`. You need access to it. Scripts are keyed KP-NNN. |
| Drive parent folder | private | Folder id for "Kpop All Day images" is in `docs/memory/` and `docs/drive-upload.md`. Create new project folders directly under it **as the Drive owner**, with no ownership transfer. |

## Tools to install

Python 3 with `pip install pillow requests python-dotenv` (Pillow does the 1024×572 downscale in `bin/save_frame_from.py`), `ffmpeg`/`ffprobe` (used by `stage2_tts.py` and `verify_asr.py`), Node for `.pwsend/*.js`, and a Playwright MCP browser the agent can drive.

## State of the work (from manifests; verify with `git log`)

Scripts **KP-109 to KP-114** have all five stages done: script, audio, scenes, images,
Drive upload. KP-108 was redone in style-3. Anything newer than KP-114 on the sheet
is unprocessed. Check each manifest's `stages` block, the source of truth, before
starting. A script is "pre-processed" at stage 3 (script, audio+ASR verify, scene/cut
breakdown plus the per-project style prompt layer in `projects/<slug>/gen/`).

## The workflow, in order

1. Pick the Script ID. Map it to a project: `docs/memory/script-id-to-project-mapping.md`.
2. Pre-process: fact-check the script, probe pronunciations, render TTS (`bin/stage2_tts.py`,
   credit-gated by `--confirm`), verify by ASR, then scenes. See `docs/memory/` notes on TTS and pronunciation.
3. Images: `.gemini-run/server.py` is the bridge that serves prompts on port 8731 (check `/whoami` for sha and prompt count before generating). Its prompt files `.gemini-run/prompts-<slug>.json` are NOT in the repo: regenerate with `python3 projects/<slug>/gen/gen_scenes.py --write`. `.pwsend/drive.js` drives Gemini in batches. Fresh thread about every 10 frames,
   delete each thread when frames are on disk. Daily cap about 96 frames per account.
4. Review every frame with `bin/check_frames.py` AND by eye (it has false flags and cannot see thread-context bleed).
5. Drive: build the upload set with `bin/upload_list.py`, upload with the browser file chooser,
   upload `manifest.json` last as a new version, then verify:
   `python3 bin/harvest_code.py projects/<slug>` prints a Playwright script that returns PASS/FAIL.
   The manifest needs `stages.4_drive.folder_id` set first.

## Known unfixed tool bugs

- `bin/apply_pronunciations.py`: its regex cannot match keys ending in a period (E.L.F. had to be respelled by hand).
- `bin/save_frame_from.py` converts onto the final path before its duplicate check, so a good frame
  being regenerated can be destroyed. Back up before regenerating.
- `bin/check_frames.py` gives false colour flags; confirm by eye.

## Open items for a human

- Tracker "Pipeline Status" is updated by hand (there is no Sheets-write tool).
- Old style-5 KP-108 Drive folder is still there to trash.
- Drive owner's storage is near its limit.
