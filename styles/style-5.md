# Style 5 — dramatic oil painting

Not yet run. Supplied by the editor as a visual-director brief, not a rendering
spec for a stick-figure cast — this is the most structurally different style
in the house so far. Where styles 1–3 build a consistent cartoon figure and
identify the lead by a reserved jacket colour, style 5 has **no figures built
to a formula and no colour reserved to a person**. It paints one symbolic
scene per beat, in a single dark chiaroscuro mood, and tells beats apart by
subject and accent colour, not by who is on screen.

Compare [Style 1](style-1.md), [Style 2](style-2.md), [Style 3](style-3.md).
Not to be confused with [Style 4](style-4.md), the Rosabel subproject's own
style — Rosabel runs as a separate pipeline ([[rosabel-runs-separately]]) and
this file does not touch it.

---

## What this style is for

Styles 1–3 are built around a recurring cast: the same few reserved colours
carry identity across 60–90 frames, and a scene mostly answers "who is doing
what." Style 5 is built around **the claim being made, not the person making
it** — closer to a researched essay's illustrations than a storybook. A fact
becomes a symbolic object (a record becomes a trophy, a contract becomes a
sealed document, a chart becomes a tall painted scoreboard), and the image
exists to make that one claim legible, not to track a continuing cast.

This changes the job of stage 3 (scene authoring) more than it changes stage
4 (rendering): picking *what to paint* for a given sentence is now as load-
bearing as describing *how to paint it*.

---

## STYLE BLOCK (paste before every scene)

Output ONLY the painting itself, filling the entire 16:9 frame edge to edge.
No title, no header, no caption, no caption box, no subtitle bar, no frame,
no border, no gallery label, no document layout, no explanatory paragraphs —
this rule exists because a model asked for "dramatic" and "classical" will
reach for a museum-placard layout if not told not to (see
[prompting.md §1](../docs/prompting.md), the single most important rule in
this whole system, and it applies here exactly as it does to every other
style).

STYLE: A dramatic classical oil painting in the manner of a Renaissance or
Baroque master — visible brushstrokes, thick impasto highlights, a richly
varnished surface. Strong chiaroscuro: one clear, directional light source,
deep warm shadow everywhere else, warm golden highlights where the light
catches. The background is dark and indistinct, never a flat colour field
and never a second competing light source. Exactly ONE clear focal subject
per painting — everything else recedes into shadow around it. This is a
painting, not a photograph, not a 3D render, not a cartoon, not anime: no
smooth digital gradients, no cel-shading, no flat vector colour, no glossy
highlights, no photographic lens blur.

Every painting in this set shares the same colour mood and the same painting
style, so the set reads as one continuous series, not a mix of different
artists.

No real or recognizable faces anywhere, on anyone, at any size. Figures are
silhouettes, figures seen from behind, figures obscured in deep shadow, or
stylized faceless painted figures with no distinguishing features — never a
likeness, never a portrait, never identifiable features of any real person.
No logos, no photographs, no watermarks.

Horizontal 16:9 wide frame, not vertical, not square. Nothing important
cropped at the edges.

---

## HOW TO PICK EACH IMAGE

This is a scene-selection discipline, not a rendering instruction — it
belongs in stage 3, same as the cut-point beat-splitting rules for styles
2/3, and it governs *which* beat gets painted and *what's in the frame*, not
how it's drawn once chosen.

- **One image per 2–4 sentences of narration** (roughly every 10–20
  seconds), in script order. This is a coarser grain than cut-point mode's
  one-frame-per-content-beat default (see
  [cut-point-mode.md](../docs/cut-point-mode.md)) — confirm against the
  specific project's hold-length cap before assuming this interval is
  exactly right; it may need the same `enforce_holds.py` re-split treatment
  if a 2–4 sentence span runs long.
- **Paint what the narration is saying in that moment.** If the script names
  a moment, an object, a place or a number, that is what gets painted.
- **Turn facts into objects, not captions.** A record becomes a trophy, years
  become an hourglass or an old calendar, sales become stacks of albums, a
  contract becomes a signed document with a wax seal, a chart becomes a tall
  painted scoreboard, a concert becomes a vast stage in a sea of lightsticks.
  Write the object down specifically — "a trophy," not "a symbol of
  success" — the same discipline [prompting.md §7](../docs/prompting.md)
  already requires for recurring motifs in styles 1–3.
- **An open question gets an unresolved image.** When the script poses a
  question or withholds an answer, the painting should feel slightly
  unsettled rather than conclusive: a shadow that doesn't match its source,
  an empty chair, a door left ajar, a light on where no one should be. This
  is a genuinely new instruction for this house — styles 1–3 have no
  equivalent, because their frames are built to be unambiguous. Use it only
  where the narration itself is being coy; don't manufacture mystery the
  script doesn't have.
- **Never paint the payoff before the narration reveals it.** If a beat sets
  up a reveal two sentences later, the image for the setup beat must not
  show the answer. This needs the same kind of explicit before/after check
  the repeat-subject and fact-check passes already do — read the next beat
  before finalizing this one.
- **Rotate shot types; never the same type twice in a row.** Cycle through:
  wide establishing scene, close-up on one object, a purely symbolic image
  (no literal depiction of the claim at all), a crowd or stage, a document
  or chart. A good audit pass checks this mechanically — list the shot type
  chosen per beat and flag any immediate repeat, the same kind of structural
  check `bin/check_frames.py` already runs for colour, just for composition
  category instead.

---

## PEOPLE (strict)

- No real or recognizable faces, ever — silhouette, from-behind, in-shadow,
  or stylized faceless. This is stricter than styles 1–3's "generic and
  unnamed": those styles still draw a face (two dots and a line), just not a
  likeness. Style 5 draws no facial features at all.
- Group scenes use the historically correct figure count for that group at
  that moment (13 for SEVENTEEN, 9 for Girls' Generation in 2009, etc.) —
  fact-checked the same way every other number in the script is. **Treat
  any count above ~10 with the same caution [prompting.md §17, §23 and §29](../docs/prompting.md)
  already document for styles 1–3**: exact counts above ten are unreliable
  without splitting into two named groups ("a cluster of seven on the left,
  six on the right"), and above roughly twenty the count stops being
  checkable at frame size at all — in which case paint "a crowd" and say so
  explicitly in the scene doc, the same deliberate-uncounted convention
  §29 established, rather than asking for an exact number nobody can verify
  against the finished frame.
- Never depict a deceased person in any identifiable way. Use a symbolic
  object instead — an empty chair, a single still light, a closed door —
  never a painted likeness, however obscured.
- No distress, no crying close-ups, no gore, no exploitative imagery. This
  is a firmer version of the restraint the house already applies by default
  (see the Jonghyun-death beat handling in KP-106's manifest for the
  established tone: respectful, minimal, nothing embellished) — style 5
  states it as a hard rule because its whole visual language leans toward
  drama, and drama is exactly what has to stay out of how real grief is
  shown.

## NO CAST-COLOUR IDENTIFICATION SYSTEM — read this before writing scenes

Styles 1–3 solve "who is this figure" with a reserved jacket colour, checked
mechanically by `bin/check_frames.py`'s per-colour pixel predicates. Style 5
has no equivalent: every figure is a faceless silhouette, and the one accent
colour per image is tied to the **beat's theme**, not to a **person** — a
system beat and an emotional beat about the same individual get different
accent colours from each other, which is the opposite of how styles 1–3 use
colour.

This means **continuity of a specific named subject across many beats has no
built-in mechanism in this style.** If a project needs the audience to
recognise "this is the same person" across several paintings, that has to
come from a **recurring symbolic motif** — a specific prop, setting, or
visual signature, written once verbatim and reused word-for-word exactly the
way [prompting.md §7](../docs/prompting.md) already requires for any
recurring object — not from colour, and not from face. Decide this
deliberately per project before scene-authoring starts; don't let it default
to "untrackable" by omission.

A consequence: `bin/check_frames.py` as it exists cannot verify a style-5
set the way it verifies styles 1–3, because there is no reserved colour to
measure. A style-5 project will need its own verification pass once real
frames exist to measure against — plausibly: correct figure count per group
scene (measurable by eye, not by pixel), the right accent colour present per
beat category (measurable, since the accent colours are pinned hex values),
and no shot-type repeated back to back (checkable from the scene doc, not
the rendered frame). Not built here, on purpose — per the house's own rule,
a predicate gets written against real frames, not guessed in advance.

## TEXT ON IMAGES

Unlike styles 1–3's default of no text unless a scene explicitly whitelists
it, style 5 expects text to appear often — a document, a scoreboard, a
chart, a sealed contract — because "turn facts into objects" routinely
produces objects that are *supposed* to carry writing. The anti-document
preamble above still applies in full: it stops the MODEL'S OWN instructions
from rendering as a caption or header, which is a different failure from a
painted object legitimately carrying text within the scene.

Where a scene calls for text, follow the house's existing word-whitelist
discipline exactly ([prompting.md §2](../docs/prompting.md)): name the exact
words that may appear, nothing else, and if a scene has no text, say so
positively ("no writing of any kind anywhere in this painting"). Use the
same `LABEL()`/`WORDS()` exception pattern the style-3 cut-point generators
already use for this, rather than inventing a new mechanism per project.

## ACCENT COLOR (one per image)

As supplied by the editor, verbatim — **this list is incomplete.** The
editor's spec ends mid-sentence after "yellow for conflict," with no further
categories and a trailing comma. Three categories only:

| Colour | Hex | Use for |
|---|---|---|
| cyan | `#00E5FF` | systems, business, industry, investigation beats |
| teal | `#00FFC3` | emotional, legacy, memory beats |
| yellow | `#FFD400` | conflict |

**Every image needs exactly one accent colour**, so a beat that doesn't
clearly fit one of these three will come up before this list is extended.
Until the editor supplies more categories: pick the closest of the three by
judgement, record the reasoning in the scene doc next to that beat (the same
judgement-call-and-record approach already standing for ambiguous
pronunciations — never block the run waiting on a fourth colour that
doesn't exist yet), and flag the gap back to the editor rather than
inventing a plausible-sounding fourth hex value. A guessed colour here
would corrupt a taxonomy that isn't ours to invent.

---

## Usage

No `bin/build_prompts.py --style=5` path exists yet, and it should not be
force-fit into that tool: `_STYLE_HEAD`/`_STYLE_TAIL`/`_LIMBS`/`_PALETTE` in
that file model styles 1–3's cartoon-figure construction (heads, limbs,
trousers, reserved jacket colours), none of which style 5 has. When the
first style-5 project is built, give it its own `gen/` pipeline the way
bts-exo-doors, viviz-the-receipt and shinee-idol-of-idols each have —
`clauses.py` for this style's STYLE BLOCK plus the per-beat accent-colour
and motif clauses, `scenes.py`/`gen_scenes.py` for assembly, and a fresh
`negtest.py` built against this style's actual failure modes once there are
real generated frames to learn them from, not against styles 1–3's (hands,
hanbok drift, vignetting) which may or may not even apply to an oil-painting
render.

## Test frames

`projects/girls-generation-blueprint/` (KP-107), 2026-12-03/04 — the first
real style-5 set, 31 frames. Overall verdict: the style renders beautifully
and consistently over a long thread; every real finding below was about
scene *content*, not the paint itself. No vignetting or flattening drift was
observed over the full 31-frame thread (contrast style 3's §26).

**A scene whose object text implies something legible, without a LABEL(),
still gets the blanket NOWORDS clause - and the model will break one of the
two instructions rather than silently dropping the number.** A symbolic
beat asking for "a single glowing number faintly visible" with no pinned
digit came back with an invented, meaningless "VII" painted directly on a
monument, on a beat whose whole point was to withhold the real number (9)
for a later reveal. Fixed by rewriting the object as explicitly non-legible
("an indistinct glowing mark, not legible as any number or letter") rather
than pinning a digit, since the beat was deliberately unresolved. Where a
beat genuinely needs a number shown, pin it with LABEL() instead - this
project's gen/gen_scenes.py now carries a permanent audit check for this
exact contradiction (object text implying "glowing number" / "inscription" /
"lettering" etc. while label is None), so it fails loud instead of shipping
a wrong number silently.

**A map (or any object whose whole meaning depends on real-world geography)
needs its geography pinned explicitly, or the model treats it as decorative.**
Two beats asked for a world map with a glow/medallion "arriving" at an
unnamed point, meant to represent Korea and then Japan. Both landed near the
Middle East and South America respectively - geographically plausible as a
*painting* of a map, completely wrong as the *claim* the beat exists to
make. Fixed by naming the real location explicitly in the object text ("over
the Korean peninsula," "directly over the Japanese archipelago") plus a
standing instruction that the map's geography must be accurate, not
invented. Generalise: style 5 trades literal depiction for symbolic objects,
but a symbol that carries a specific factual claim (a place, a date, a
count) still needs that fact pinned as tightly as a number would be -
"symbolic" is not license for "arbitrary."

**The no-face rule holds reliably on hooded/robed crowd compositions and
unreliably on a seated group lit from a close, warm light source.** Every
beat using a hood (the huddle, the nine-alcove-statue wall, the eight-candle
table's FIRST generation) came back cleanly faceless. The one beat that
failed - the same eight-candle table, regenerated - put two front-row
figures close to the candlelight with fully rendered, individually
detailed old male faces (beard, wrinkles), a direct violation despite the
NOFACE clause being present in the composed prompt verbatim. A second
generation of the identical prompt came back clean. Not yet a pattern
confirmed across multiple projects, but worth watching: **a close, warm,
upward-lighting source near a seated figure may be the composition most
likely to pull the model toward a lit human face**, the same way a
symmetric composition overrides an explicit count in style 3
([prompting.md](../docs/prompting.md), "A symmetric crowd beats the count
line"). If this recurs on a future style-5 project, the fix is probably the
same shape as that one: restate the no-face rule inside the specific beat's
object text, not just trust the shared clause.

**Illegible background "handwriting" on secondary document surfaces is a
minor, recurring texture, not a hard leak.** Two beats (a medallion on a
torn map backdrop, a scroll's marginal notes beside labelled zone panels)
came back with small, genuinely illegible scribble-texture on a SECOND
surface the prompt hadn't described in that much detail, alongside
correctly-rendered LABEL() text on the primary object. Distinct from
prompting.md §25's Lorem-ipsum failure (that was legible, readable fake
Latin; this is unreadable texture, the same category as a signature
flourish) - accepted both times rather than regenerated, but worth naming
explicitly in any object text for a document-heavy beat if a future project
needs the surfaces completely clean ("no writing, marks or decoration
anywhere else on this page besides the text named above").

**The composer's model picker matters more than which thinking-level is
set, and the pinned choice may need to be re-decided per project.** This
set was run on "Hydrogen High" for the first ~9 frames, hit a run of
"image generation is not available in this session" refusals on a freshly
rotated thread, and the model picker was found to have silently drifted to
"Auto" on that thread. On the user's direct observation, the driver was
switched to pin "Auto" instead of forcing Hydrogen High, and the refusal
rate dropped to near zero for the rest of the run (one single transient
"temporary service error," recovered on resend). Not fully explained -
possibly Auto was simply less loaded at the time - but noted here because
the next style-5 (or any) project should not assume Hydrogen High is still
the right pin; check current behaviour before assuming either model.

**A "from the previous painting" callback does not reliably carry the
object's identifying details forward - restate them.** The user caught this
by eye after the set had shipped: two adjacent frames (beat 4's blueprint
with zone I glowing, beat 6's "carved chart pillar from the previous
painting and the five-zone blueprint parchment shown together... the
blueprint's first zone seals itself shut with a wax seal") read as near-
duplicates. The render explained why - beat 6 showed neither the pillar's
glowing '9'/'7' (established two beats earlier) nor the wax seal closing
zone I; it reused the same generic pillar and the same open, unsealed zone.
Same root cause as the geography-pinning finding above, one level more
general: style 5 leans on recurring objects and "the same X, now changed"
beats for continuity, but a callback by description ("from the previous
painting") or a state-change verb ("seals itself shut") is not guaranteed to
render - restate the object's specific identifying marks AND spell out the
visible, physical form the change takes (what covers what, what
disappears, what appears) every time a beat depends on it, the same
discipline as pinning a number or a location. Checking an adjacent pair for
"does this read as different enough in a cut," not just "is this
individually correct," is now worth doing as part of the full visual read,
not just a defect check per frame.
