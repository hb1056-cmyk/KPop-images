# Cut-point mode — one frame per content beat

The alternative to [fixed-grid mode](fixed-grid-mode.md). The grid gives frame N
a start time of (N−1)×10s and lets the editor find any frame by arithmetic.
Cut-point mode gives each frame **its own measured timestamp**, taken from where
the narration actually says the thing the picture is about.

First used at scale on `lee-soo-man-return` (166 frames over 24:51), at the
editor's request: *"remove the 10 second blocks and assign a timestamp to each
image, and each image should conform to the audio content at specific times."*

`scene_mode` in `manifest.json` records which mode a project used.

---

## The shape

```
01-script-tagged.txt   one paragraph per beat, the record of what produced the mp3
       |
02-alignment.json      character-level timings from the render
       |
03-cuts.txt            one line per image - may ONLY re-break the script
       |
bin/phrase_times.py    finds each line's true start in the alignment
       |
03-chunks.json         n, start, end, frame stem, the spoken text
```

**`03-cuts.txt` may move boundaries and never words.** `phrase_times.py` compares
the cut list against `01-script-tagged.txt` on letters and digits alone and
refuses to run if they disagree. That matters because `01-script-tagged.txt` is
the record of what produced the audio: re-breaking it after the render would
make the alignment lookup silently wrong rather than loudly wrong.

It also refuses when the audio carries spoken characters past the end of the
script, which is a cheap tail-hallucination check that comes free with the
matching.

## Choosing the boundaries

`gen/make_cuts.py` on that project encodes two rules:

- **No beat may hold longer than a cap.** A single drawing on screen for
  twenty-eight seconds is a dead screen, so a long paragraph is re-broken at
  sentence boundaries. Sentences are never split, so every frame covers whole
  sentences and the picture can be about something the narration finishes
  saying.
- **No beat may be shorter than a floor *unless it is a whole paragraph*.** A
  short paragraph is a deliberate punch line — *"It did not."* — and earns its
  own frame. A short fragment left over from splitting a long paragraph is an
  accident and is absorbed into its neighbour.

Characters-per-second is **measured off the render**, not assumed, so the cap
and the floor mean the same thing on a fast read as on a slow one.

The resulting density is close to the grid's by itself: 166 frames over 1491s is
a median hold of 9.1s against the grid's flat 10s. Frame count falls out of the
writing rather than out of the runtime.

## What it costs

**A missing frame cannot be spotted by a gap in the numbering** the way a grid's
can, because the stems are no longer addressable by arithmetic. Two mitigations:

1. Keep a **sequence prefix** on the filename — `001_0-00.png`, not `0-00.png`.
   It sorts correctly regardless of minute digits and it makes a gap visible
   again. Three digits, not two, once a set passes 99 frames.
2. `03-chunks.json` publishes a `windows` list of `{n, stem}` alongside its
   `phrases`, because `bin/check_frames.py`, `bin/save_frame_from.py` and the
   bridge server all key on the stem. Publishing the same facts under both keys
   is cheaper than teaching the frame check a second format — it is the only
   thing that catches a frame holding the *wrong* scene, and it should never be
   the thing that needs porting.

**`bin/build_prompts.py` does not parse a cut-point scene doc.** Its header regex
is written for the fixed-grid header shape. Rather than bend a regex every
shipped project depends on, that project emits its prompt set straight from
`scenes.BUILT` and **imports the house style block** from `bin/build_prompts.py`
so Style 3 cannot drift between the two paths. Parsing a document the repo
generated from `scenes.py`, in order to recover what `scenes.py` already holds,
is a round trip that can only lose.

## Branded spans

Unchanged from the grid: the channel intro and the sign-off get no frame
(docs/prompting.md section 6b). They stay **in the cut list**, because taking
them out would shift every timestamp after them. The scene doc lists both spans
with their timestamps so the gap is visibly deliberate, and the generator
asserts they have no scene and that they are still present in the cut list.

## Mid-rolls

A draft that arrives with mid-roll marks on it has them placed against the
writer's estimate of the runtime, which is usually wrong — on this project the
draft's own timing map was out by seventy-five percent. Recompute them from the
real alignment and list them in the scene doc by beat number and measured time.

---

## The hold cap must be enforced against measured time (2026-11-22)

`gen/make_cuts.py` applies `MAX_S` to a **character count**, converted with one
global chars-per-second average taken off the whole render. Delivery speed is
not uniform, so this does not work:

- A slow, emphatic closing paragraph carries fewer characters per second than
  the file average, so a beat can sit under the character cap and still hold on
  screen well past `MAX_S`.
- Nothing downstream can catch it, because every later stage trusts
  `03-cuts.txt`.

**lee-soo-man-return shipped six beats over its own 16.0s cap** — beats 73,
134, 161, 162, 165 and 167, the longest holding **18.8s** on one drawing,
clustered in the slow closing section exactly as the mechanism predicts. On
this project the first cut list had a **21.0s** beat.

`bin/enforce_holds.py` closes it: measure every beat against the alignment,
re-split any over-cap beat at a sentence boundary, re-measure, repeat.

    python3 projects/<slug>/gen/make_cuts.py
    python3 bin/enforce_holds.py projects/<slug> --check    # report only
    python3 bin/enforce_holds.py projects/<slug>            # re-split

### Measure TIME ON SCREEN, not time spent speaking

The first version of the enforcer used `end - start`, the duration of the
words. That is the wrong quantity. A frame stays up until the **next** frame
replaces it, so it also carries the pause that follows it, and the pause is
exactly where a dead screen lives.

On lee-soo-man-return the speech measure found **5** beats over the cap and put
the longest at **17.8s**; the screen-time measure finds **6** and the true
**18.8s**. Both numbers look authoritative. Validate any change here against a
project whose answer was derived separately — an enforcer checked only against
its own measurement cannot disagree with itself.

### A single over-long sentence is a script problem, not a cut problem

Sentences are never split, so a beat that is one sentence longer than the cap
cannot be fixed by re-cutting. The enforcer reports it instead of forcing it.

The fix is to break the sentence in `01-script.txt` and **re-render**. That is
what happened here: three sentences held 16.9s, 18.2s and 19.3s, were broken in
two, and the file was re-rendered. Both renders verified clean. Budget for it —
a re-render costs the full character count again and invalidates the previous
verify pass.

Residual after enforcement on this project: 93 beats, longest **16.7s**, two
single sentences at 16.7s and 16.0s. Accepted; the defect was 21.0s.
