# Cloudflare Workers AI image test — results

Model: `@cf/black-forest-labs/flux-1-schnell` (Workers AI)
Date: 2026-11-18

## Hard limits found by probing the API

| Parameter | Status |
|---|---|
| `prompt` | required, **max 2048 characters** |
| `steps` | optional, **1–8** (default used: 4) |
| `seed` | **rejected** — `Additional or unevaluated properties '/seed' not allowed` |
| `width` / `height` | **rejected** — output is always 1024×1024 |
| `negative_prompt` | **rejected** |

Output format: JPEG (magic bytes `ff d8 ff`). Generation is non-deterministic —
the same prompt run three times gave three different images, so a plain re-run
is a valid retry even without a seed.

## Prompt 1 — storybook scene, lilac building + one figure

Source prompt: `prompts/sample-01.txt` (9,054 chars — **exceeds the 2048 limit,
cannot be sent as written**). Condensed variants were used instead.

| Try | Prompt | Steps | Output | Verdict |
|---|---|---|---|---|
| 1 | `prompts/sample-01-short.txt` | 4 | `out/sample-01.jpg` | FAIL |
| 2 | `prompts/sample-01-v2.txt` | 8 | `out/sample-01-try2.jpg` | FAIL |
| 3 | `prompts/sample-01-v3.txt` | 8 | `out/sample-01-try3.jpg` | FAIL |

**Try 1** — background rendered white, not dusty rose. Building unfilled and
taller than the figure. Figure had bare stick arms, no jacket, no trousers,
no hair, no mitten hands. Essentially no colour anywhere.

**Try 2** — background and building colours correct. But: jacket rendered in
ochre/mustard (a reserved colour) as a long coat (explicitly forbidden);
trousers deep indigo (reserved); pink blush on cheeks (forbidden); a window
and a clock-like sign on the building (forbidden); pitched roof, not flat.

**Try 3** — jacket brown as asked, mitten-ish hands, flat-ish roof, no window
sign. But: trousers rendered brown, not olive green, so jacket and trousers
read as one colour; blush still present; figure is barefoot, no shoes;
building is full height, not waist height; background is a hot pink, not a
muted dusty rose.

**Result: 3 of 3 failed. Not a quota error — the API returned 200 each time.**

## Assessment

The failures are consistent, not random. flux-1-schnell is a 4-to-8-step
distilled model with no negative conditioning, and it does not hold pinned
colour assignments, forbidden-attribute lists or exact figure/garment rules.
Every try violated at least one reserved colour or a "never draw X" clause.
The 2048-character cap also means the style contract cannot be restated per
scene the way the existing prompts do.

## Frame size

Output is locked to 1024×1024, so 16:9 is a post step.
`to169.sh` centre-crops to 16:9 and scales to 1920×1080 (lanczos).
Crops written to `out/169/`. The crop discards the top and bottom 28% of the
square, so the subject must sit in the middle band.

---

## Model comparison (added after probing all eight image models)

`cf-ai-neurons` is returned as a response header on every call — that is the
authoritative per-call cost, not the pricing page.

| Model | Neurons/frame | Frames/day | Outcome on the test scene |
|---|---|---|---|
| flux-2-klein-4b @ 1360x768 | 104.20 | 95 | Correct on first attempt with a condensed prompt + negative_prompt |
| flux-1-schnell @ 4 steps | 172.80 | 57 | 3/3 failed |
| lucid-origin @ 25 steps | ~3,744 | 2 | Drew a portrait, ignored the scene |
| phoenix-1.0 @ 25 steps | ~3,120 | 3 | Not run — unaffordable |

Cost formulas, derived from measurements:
- flux-1-schnell: `tiles * (4.80 + 9.60 * steps)` — verified at 1, 4 and 8 steps
- flux-2-klein-4b: `tiles * 26.05`, **no step component** — steps are free
- lucid-origin: `tiles * (636 + 12 * steps)` — verified at 512x512, 1 step = 648

`tiles = ceil(w/512) * ceil(h/512)`.

**Conclusion: use @cf/black-forest-labs/flux-2-klein-4b at 1360x768.**
See `docs/cloudflare-mode.md` for the full instruction set.

Seed is accepted by klein-4b but ignored — the same prompt and seed produced
two different images. Reproducibility is not available on this platform.

Cost is fractional tile area with a **4-tile minimum**: 512x288, 1024x576,
1024x1024 and 1360x768 all bill 104.20, while 1536x864 bills 131.88. Generating
below ~1MP saves nothing, so 1360x768 (native 16:9) is the free maximum.
