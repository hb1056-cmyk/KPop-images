# Cloudflare mode

A parallel stage 5. Instead of driving Gemini in a browser, each frame is one
stateless HTTPS call to Cloudflare Workers AI.

Everything below was measured against the live API on 2026-11-18, not taken
from documentation. Where a number came from the pricing page rather than a
response header, it says so.

This mode is **not** a drop-in replacement for the Gemini stage. The prompt
format is different, three playbook techniques are structurally impossible, and
the daily ceiling is comparable. Read "What you lose" before committing a set
to it.

---

## 1. The model, and why

Workers AI lists eight text-to-image models. Only one is worth using here.

| Model | Neurons per frame | Frames/day free | Verdict |
|---|---|---|---|
| **@cf/black-forest-labs/flux-2-klein-4b** | **104.20** @ 1360x768 | **95** | **Use this** |
| @cf/black-forest-labs/flux-1-schnell | 172.80 @ 4 steps | 57 | Cannot hold the style |
| @cf/leonardo/lucid-origin | ~3,744 @ 25 steps | 2 | Unusable on free |
| @cf/leonardo/phoenix-1.0 | ~3,120 @ 25 steps | 3 | Unusable on free |
| @cf/black-forest-labs/flux-2-dev | per-step, multipart | — | Not tested; priced per step |
| flux-2-klein-9b | 1,363 first MP | 7 | 13x the cost of 4b |
| sdxl-lightning, sdxl-base, dreamshaper-8-lcm | not on pricing page | — | Unpriced |

klein-4b is both the cheapest capable model and the best at holding the house
style. That is unusual and worth not second-guessing.

**flux-1-schnell is the obvious-looking choice and it is the wrong one.** It
caps prompts at 2048 characters, rejects `negative_prompt`, rejects `seed`,
rejects `width`/`height`, and caps `steps` at 8. Across three tries on one
scene it put the figure in two different reserved cast colours, drew blush
through three explicit prohibitions, and once produced a figure with no
trousers. It costs 66% more per frame than klein-4b for all of that.

## 2. The call

klein-4b takes **multipart/form-data**, not JSON. A JSON body returns
`required properties at '/' are 'multipart'`, which is easy to misread as a
missing parameter.

Use [`bin/cf_gen.py`](../bin/cf_gen.py):

    python3 bin/cf_gen.py \
      --prompt-file scene.txt \
      --neg-file prompts/cf-negative.txt \
      --out images/01_0-00.jpg \
      --seed 7

It prints the neuron cost of the call, taken from the `cf-ai-neurons` response
header, which is the authoritative per-call figure.

Accepted: `prompt`, `negative_prompt`, `seed`, `width`, `height`, `steps`,
`guidance`. Max width/height 2048. Output is JPEG.

## 3. Cost, and getting the most frames out of the day

Free allocation is **10,000 neurons per day, resetting at 00:00 UTC**
(08:00 Manila — the same wall-clock reset the Gemini cap has, by coincidence).

klein-4b is priced **per 512x512 output tile, measured as fractional area, with
a 4-tile minimum charge and no step component**. Steps are free. This is the
single most useful fact in this document.

    tiles   = max(4.0, (width * height) / (512 * 512))
    neurons = tiles * 26.05

The 4-tile floor is the part that matters. **Anything at or under 1024x1024 of
area bills the same 104.20**, so generating small saves nothing at all.

Measured, not inferred: 512x288, 1024x576, 1024x1024 and 1360x768 all billed
exactly 104.20, while 1536x864 billed 131.88 (= 5.0625 x 26.05). The first
naive reading of the pricing page — tiles rounded up per axis — predicts 156.30
for 1536x864 and is wrong.

| Size | Ratio | Tiles | Neurons | Frames/day |
|---|---|---|---|---|
| 512x288 | 16:9 | 4.000 (floor) | 104.20 | 95 |
| 1024x576 | 16:9 | 4.000 (floor) | 104.20 | 95 |
| 1024x1024 | 1:1 | 4.000 | 104.20 | 95 |
| **1360x768** | **16:9** | **4.000 (floor)** | **104.20** | **95** |
| 1536x864 | 16:9 | 5.062 | 131.88 | 75 |
| 1920x1080 | 16:9 | 7.910 | 206.06 | 48 |

**Generate at 1360x768.** It is native 16:9, it sits just under the 4-tile
floor, and it costs exactly what 512x288 costs. It is 77% more pixels than
1024x576 for the same neurons. Going smaller is pure waste; going to 1536x864
costs a fifth of the day's output for a 13% linear resolution gain.

Native 16:9 also means there is no square-to-16:9 crop, so unlike the Gemini
stage you do not throw away the top and bottom 28% of the frame. Upscale
1360x768 to 1920x1080 at the end with [`to169.sh`](../to169.sh) or any scaler —
upscaling costs no neurons.

Two further consequences:

- **Raising `steps` is free.** Unlike every other model on the platform, step
  count does not enter klein-4b's price. If more steps improve a frame, use
  them.
- **A rejected call costs nothing, but klein-4b rejects very little.** Only
  out-of-range `width`/`height` returns a 400. Out-of-range `steps` and
  `guidance` are silently clamped, and unknown fields are silently ignored —
  all of which **generate an image and bill you 104.20**. Probing this model's
  parameters cost 417 neurons before that was noticed. Probe with
  `width=99999`, which errors for free, or do not probe at all.

Rate limit is 720 req/min for text-to-image (pricing page figure, not measured)
— far above anything this pipeline does. The binding constraint is the daily
neuron budget, not throughput.

## 4. Prompt format: shorter, and positive

**This is where Cloudflare mode diverges hardest from the playbook.**

klein-4b accepts prompts of at least 12,000 characters without error. It does
not follow them. The full 9,054-character prompt that `build_prompts.py`
produces was sent verbatim and came back as a figure standing in front of a
rainbow scribble — the model had drawn the *palette clause* as scenery, omitted
the building entirely, and dressed the figure in two reserved cast colours.

The same scene, condensed to ~1,400 characters and phrased positively, came
back correct on the first attempt.

**Target 1,200-1,600 characters.** `cf_gen.py` warns above 1,800.

The budget forces a split that the Gemini prompts do not make:

| Playbook clause | Where it goes in Cloudflare mode |
|---|---|
| §1 anti-document preamble | **Drop it.** This is an API, not a chat model; it has no document mode to leak. Zero leaks observed without it. Saves ~250 chars. |
| §4 never draw hands | `negative_prompt` |
| §10 no skin tone / blush | `negative_prompt` |
| §13 full-bleed escalation | One positive sentence in the prompt, plus `border, frame, card on a surface, paper edge, vignette` in `negative_prompt`. The 700-char escalation does not fit and is not needed. |
| §14/§18 reserved + closed colour list | Split: name the colours each figure **does** wear in the prompt; put the reserved colours in `negative_prompt`. |
| §15 faces must have features | Positive, in the prompt |
| §2 word whitelists | `negative_prompt`: `text, letters, numbers, writing` |

The shared ban list lives in [`prompts/cf-negative.txt`](../prompts/cf-negative.txt)
and is passed to every call, so it costs nothing from the prompt budget.

**`negative_prompt` does real work.** Adding it to an otherwise identical call
removed both the blush and the nose that had survived three explicit textual
prohibitions in the prompt body.

Write the prompt itself as: style sentence, background sentence, scene, then
each figure's garments as positive colour statements. Say what to draw. Reserve
the prompt body for things that must be *present*.

## 5. What you lose

Three playbook techniques do not survive the move, and no amount of prompt work
recovers them.

- **§7 recurring motifs.** The Gemini method is to generate the first instance,
  look at it, then refer back to it in the same thread. There is no thread. Each
  call starts cold. A brick wall across three scenes will be three different
  brick walls.
- **§8 paired frames.** "Redraw the previous image exactly as it was, change
  only X" has nothing to redraw from. This endpoint is text-to-image only.
- **Seeds do not rescue either of these.** `seed` is accepted and silently
  ignored: the same prompt with `--seed 11` twice produced two different images
  (verified by hash). Do not build a consistency strategy on it.

If a set depends on callbacks, paired edit beats, or a recurring object, that
set belongs in the Gemini stage.

## 6. Scene wording that was actually tested

Four refinement calls (417 neurons) took the test scene from two clear
violations to one cosmetic one. The winning wording is in
[`prompts/cf-scene-template.txt`](../prompts/cf-scene-template.txt) and
[`prompts/cf-figure-block.txt`](../prompts/cf-figure-block.txt); the shared ban
list is [`prompts/cf-negative.txt`](../prompts/cf-negative.txt). Final frame:
`out/v7.jpg`.

Each fix below was verified by a single call, and **three of the four broke
something else on the way** — which is the real argument for changing one thing
at a time and keeping the frame that works.

**Flat rooflines: do not use the word "house".** "Flat roofline" was ignored on
every attempt while the noun was house, hut or shop — a child's house has a
triangular roof, and the noun wins. Calling it "a plain wide rectangle" with
"its top edge is one perfectly straight horizontal line all the way across"
fixed it on the first try. Add `pitched roof, gabled roof, triangular roof,
peaked roof, A-frame, chimney, house shape` to the negative prompt.

**Relative scale: state it against the figure, twice.** "Much smaller than an
adult figure is tall" was ignored every time. "He towers over it... its flat top
edge reaches only up to his waist, far below his shoulders. He is twice its
height" worked. Give the model a body part to measure against, not an adjective.

**Do not reach for a solid-object simile.** "Like a flat shipping container or a
low shoebox" produced a correctly flat-topped building drawn in full 3D
perspective, with a visible side wall. Any simile naming a real object imports
that object's volume. Use "a simple 2D silhouette... no thickness, no side
walls, no top surface, no perspective of any kind".

**Do not reach for a paper simile either.** Replacing the shipping container
with "like a piece of coloured paper cut out and glued down" flattened the
building correctly and simultaneously turned the whole frame into a pink card
floating on a white page — the exact §13 full-bleed failure. The fix is to carry
a compressed §13 clause in every scene prompt; the version in the template is
~460 characters and held on every call after it was added.

**Faces: ban the nose positively and negatively.** `nose` in the negative prompt
alone was not enough; a faint nose line survived several frames. Adding "on his
face ONLY three marks... He has NO nose at all - there is no nose line, no nose
dot and no nose shape anywhere on his face" removed it.

### Intermittent, not failing

**Rectangular doorways come back arched about half the time.** The identical
prompt produced an arched doorway on one call (`out/v7.jpg`) and a correct
rectangular one on the next (`out/stability.jpg`). It is a coin flip, not a
wording problem — so reroll it rather than rewriting the clause, and do not
spend calls arguing with it.

This is the general shape of failure on a settled template: not a clause that
never works, but a clause that works most of the time. Budget rerolls, not
rewrites.

## 7. Operating a batch

- Budget before starting: `frames * 104.20` against 10,000. A 166-frame set is
  ~17,300 neurons — **two days**, not one.
- `cf_gen.py` prints the neuron cost per call. Keep a running total; stop at
  ~9,500 rather than discovering the ceiling mid-frame.
- Check each frame against the scene before moving on, exactly as in the Gemini
  stage. `bin/check_frames.py` still applies — the reserved-colour failure mode
  is if anything more frequent here.
- Retry by rerunning. Generation is non-deterministic even with a fixed seed, so
  a plain rerun is a real retry. Reword after two failures rather than
  re-rolling a third time.
- **Change one thing per reroll.** Three of the four refinement calls in §6
  fixed their target and broke something else. Keep the last good frame on disk
  before rerolling, so a regression costs one call and not a rediscovery.
- lucid-origin's safety filter rejected the prompt "a red cube" as NSFW. If a
  prompt is ever refused with code 3030, it is a false positive, not a content
  judgement — reword and continue. Not observed on klein-4b.

## 8. Throughput: how long a set actually takes

Measured: **~11-12 seconds per call**, wall clock. Generation time is not the
constraint and never will be — 100 calls is 20 minutes of API time.

**The daily neuron cap is the only hard constraint.** 95 frames/day. A
100-frame set therefore cannot be done in one day on the free plan, regardless
of how well the prompts work.

Reroll rate, from this repo's Gemini history: a 95-frame set cost 111 sends
(17% overhead), a 79-frame set cost 85 (8%), and a 90-frame set "lands right at
the ceiling" of 100. Assume **15-25%** on a tuned prompt set, and more on the
first set in a new style.

| Set size | Calls at 20% reroll | Neurons | Days on free |
|---|---|---|---|
| 35 | 42 | 4,376 | 1 |
| 95 | 114 | 11,879 | 2 |
| 100 | 120 | 12,504 | 2 |
| 166 | 200 | 20,840 | 3 |

Add 10-20 calls at the start of a new style for prompt tuning — settling the
test scene in this document took 4 calls after the recipe was already known,
and more before it.

**Paid removes the constraint for pennies.** Overage is $0.011 per 1,000
neurons, so the 2,504 neurons that push a 100-frame set past the free cap cost
about **3 cents**, and a full 166-frame set costs about **12 cents** over the
included allowance. If these sets are routine, the Workers Paid plan turns a
two-day job into a single sitting. That is a better lever than any prompt
optimisation.

Active working time, not elapsed: ~20 min of generation per 100 frames, plus
frame-by-frame review, which is the real cost. Review every frame — the failure
mode here is a frame that looks fine alone and is wrong in sequence.



Stated plainly so it does not get assumed:

- Dotted/faint outlines (§6 of the playbook).
- Strikethroughs over text (§5).
- Whether frames from this stage are visually consistent enough to intercut with
  Gemini frames in the same video. They are a different model and probably are
  not.
- flux-2-dev, which is priced per step and may be better still at a higher cost.
