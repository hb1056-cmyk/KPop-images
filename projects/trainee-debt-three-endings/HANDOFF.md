# Handoff — stages 4 to 6 remain

Stages 1–3 are done and verified. The work below is deliberately mechanical;
the judgement-heavy stages are finished and recorded.

## Done

| | |
|---|---|
| Fact-check | `01-factcheck.md` — **one structural correction**, see below |
| Script | `01-script.txt` (1,527 words) + `01-script-tagged.txt` (32 v3 emotion tags) |
| Pronunciation | 3 names probed; `Minjun`→`Minjoon` added to `pronunciations.json`, `Park Hae-wan` and `TVXQ` confirmed as written |
| Audio | `02-narration.mp3`, **641.04s (10:41)**, 9,061 billed chars, 2 stitched chunks |
| Verification | `verify-asr.txt` — **97.5%**, audio confirmed complete |
| Grid | `03-chunks.json` — **64 windows**, words conserved exactly |
| Clause library | `gen/clauses.py` — cast + motifs; shared clauses byte-identical to the previous project |
| Generator | `gen/gen_scenes.py` — audits verified live by negative test |

**The structural correction matters if you touch the script.** The source
article said the subject never debuted. He did, after eight years as a trainee.
The hook was re-aimed onto the debt rather than onto non-debut. Do not "restore"
the original framing — it is factually wrong. `01-factcheck.md` §1 has the
primary-source quote.

## To do

### Stage 4 — write frames 6 to 64 in `gen/scenes.py`

Five worked examples (1–5) are in place and establish the pattern. For each
remaining window, read its words in `03-chunks.json` and show **the gist**.
Loose and general is correct here; this is fixed-grid mode
(`docs/fixed-grid-mode.md`), not cut-point mode. A frame that is merely broad
is fine. A frame that contradicts its window is not.

Every body ends with the same four clauses in this order:

    FIG + (RES or NOCAST) + SPARSE + FB(background) + NOWORDS/WORDS(...)

While filling in, run:

    ALLOW_PARTIAL=1 python3 gen/gen_scenes.py

which runs every audit against what exists and writes nothing. When all 64 are
written, drop the flag and it writes `03-scenes.md`.

**Check the CLASH table in `gen_scenes.py` before choosing a background.** A
cast figure on a background near its own reserved colour is the single most
common defect; that audit caught 17 scenes on the previous video before any
frame was generated. Both it and the full-bleed check have been negative-tested
and are confirmed to fire.

**Keep any counted group at six objects or fewer.** Above that the model
reliably miscounts (`docs/prompting.md` 23) and three frames shipped wrong last
run because of it.

### Stage 5 — generate 64 frames

Standard browser route. Watch for the four known recurring defects: corner
vignetting, Lorem ipsum on paper objects, pink blush cheeks, and a background
colour reading as a cast colour. **Read every frame** — do not batch-accept.

Quota has capped at exactly 100 images per account on four consecutive runs.
64 frames should fit in one account for the first time in a while. If it
overruns, switch to a fresh thread on the other `/u/N/`.

### Stage 6 — Drive

Upload to the shared folder, scroll-harvest to verify, then **send the
ownership invitation to drive-owner@example.com**. The upload alone is not the end
of the stage. Expect the harvest to return each file twice — the row tooltip
suffix ends in `Shared`, so a stripped and an unstripped copy both match. Count
MISSING, not extras.

## Session facts that do not survive a restart

- `/u/0/` → `account-a@example.com`, `/u/1/` → `account-b@example.com`, verified signed
  in on 2026-09-24. **Rediscover this; never assume it.** The index is assigned
  by sign-in order.
- Google sign-in is done **by hand, by the user**. Never put credentials
  through the automated browser.
- **No real name goes in an image prompt.** The generator asserts this. The
  subject is a real person behind a pseudonym and two others are real named
  individuals.
