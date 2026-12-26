# Style 3 — full-colour storybook

Style 2's rendering, opened up to a full picture-book palette. Requested by the
editor: "more colours — reds, blues, greens — but keep the overall style the same."

**Almost nothing about how a figure is built changes.** White circle heads, dot
eyes, flat black hair, solid-colour torso, tiny white mitten hands, all male by
default. The colour rules change, and so do the limbs — see below.

---

## What changes

| | Style 2 | Style 3 |
|---|---|---|
| Palette | Five fixed colours, all muted | Full warm picture-book range |
| Backgrounds | Off-white paper | Any colour that suits the scene |
| Other figures | Drawn from the same five | Visibly varied |
| Lead figure | The only slate blue / muted gold figure | Unchanged — still the only one |
| Legs | Bare black lines, no trousers | **Full-length trousers and simple shoes** |
| Arms | Bare black lines | **Full sleeves in the jacket colour, ending in mitten hands** |

The free range: clear reds, corals, blues, indigo, grass and olive greens,
yellows, ochre, plum, warm cream. Rich but always coloured pencil on cream
paper — never neon, never fluorescent, never glossy.

## The part that is not optional

**Reserved colours.** In Style 2 the palette restriction was not decoration —
it was the cast-identification mechanism. The leader is findable because he is
the only slate blue figure in the video. Open the palette without a rule and
that signal disappears, and the editor can no longer tell who is who.

So Style 3 reserves:

- **the lead's jacket colour** — no other figure and no piece of scenery may use it
- **each building's named colour** — these encode which company is on screen

Everything else is free, and a crowd should be varied rather than uniform.

---

## Two things the colour freedom changes

Both were caught in the first test frames and are handled in the style block
itself, not per scene.

**1. The legs.** Style 2 draws bare black line legs. Given a colourful palette
the model puts trousers on them instead — and that turned out to be *correct*.
Against a muted palette bare legs read as stylisation; against full colour they
read as a figure who is not wearing any trousers, and at small sizes they just
look odd. Style 3 therefore requires full-length trousers in a flat colour with
black outlines, ending in small simple shoes, usually a different colour from
the jacket.

This is the one rule where Style 3 genuinely departs from Style 2 rather than
extending it. The limb clause is defined per style in the builder precisely so
Style 2 keeps bare legs — the finished 82-frame Onew set is drawn that way and
any later Style 2 frame has to match it.

**1b. The arms.** Style 2 draws bare black line arms. Under Style 3 the model
keeps putting sleeves on instead, and on the SHINee set the client preferred
them: against full colour a sleeveless torso reads as a gilet, and sleeves look
more finished. Style 3 therefore requires full sleeves in the jacket colour,
ending in the same tiny white mitten hands.

Forcing bare line arms is possible but expensive — it needs an emphatic clause
and still leaks on background figures. Going with the model's default is both
better-looking and more stable across a long set.

**Note on the Taemin set.** It was generated before this rule existed and is
inconsistent: some frames have line arms, some sleeves. It shipped that way. If
those frames are ever regenerated, sleeves are the target.

**2. Named greys drift blue.** Surrounded by warm colour, "cool grey" comes back
blue-grey. That is fatal where grey and blue distinguish two different things —
in the Taemin doc, cool grey is SM and slate blue is Big Planet Made, and the
frames where he walks out of each are meant to be read against each other.

The block asks for true neutral grey, but the reliable fix is at the doc level:
**name a colour so forcefully it cannot drift.** "A strong clear blue, like
cornflower or denim, unmistakably blue and not grey" produced a correct
building first time; "slate blue" alone did not.

### Recommended recolour for the Taemin doc under Style 3

| Motif | Style 2 | Style 3 |
|---|---|---|
| The artist | muted gold | warm gold — works as-is, reads distinct |
| First company (SM) | cool grey | **charcoal graphite grey**, near-black, unmistakably neutral |
| Second company (BPM) | slate blue | **strong cornflower blue** |
| Third company (Galaxy) | desaturated teal | **deep green** |

Grey and blue are the pair that collide; pushing SM to charcoal and BPM to a
true blue separates them at a glance even at small size.

---

## Usage

```bash
python3 bin/build_prompts.py projects/<name> --style=3
```

Style 2 remains the default. Both share one `_STYLE_HEAD` and `_STYLE_TAIL` in
[bin/build_prompts.py](../bin/build_prompts.py) so the rules they have in common
cannot drift apart as either is edited; only the palette clause differs.

The people-free clause is also style-aware — under Style 3 it asks for a flat
coloured ground instead of off-white, or half the set comes back colourless.

## Test frames

`projects/taemin-borrowed-identity/style3-test/` — scenes 1, 2 and 5, chosen to
cover a figure against a building, a people-free frame, and the second building
whose colour must not collide with the first.

---

## Watch item

The figure-construction rules and the "no hanbok, no period robes" clause must
stay in **every** prompt, including people-free ones. A test frame typed by hand
without them came back with four figures in hanbok-style crossed-collar tops,
and an earlier one came back with them as coloured dolls with skin-tone faces.
The builder always emits the full block; the risk is only in hand-edited
prompts.
