# Style 4 — Rosabel

The look for the **Rosabel** subproject. Adopted 2026-10-05 from two reference
images supplied by the editor, saved at
[projects/rosabel/refs/](../projects/rosabel/refs/).

Output is **vertical 9:16 for Instagram Reels**, not the 16:9 YouTube frame the
other styles target. This is the only style in the repo that is not horizontal.

Unlike Styles 1–3 this is a **rendered, appealing, full-colour character style**.
Nothing about it is a joke, nothing is deliberately bad, and figures are specific
named people rather than anonymous stick figures. It shares no prompt scaffolding
with the other three beyond the 16:9 format line.

---

## The two references are not the same style

This matters, so it is stated before the block rather than buried in notes.

| | Ref A (`ref-a-2d-portrait.jpg`) | Ref B (`ref-b-3d-chibi.jpg`) |
|---|---|---|
| Rendering | **2D** flat digital painting, cel-shaded | **3D** rendered, subsurface skin, raytraced |
| Proportions | Adult, roughly realistic head-to-body | Chibi child, head ≈ ⅓ of body |
| Background | Flat single-colour field, slight paper grain | Photoreal sky, foliage, depth of field |
| Lighting | Soft ambient, almost none | Strong directional sun, bloom, bounce light |
| Camera | Eye-level portrait, shallow crop | Low hero angle, wide lens |
| Mood | Wistful, poised, a little melancholy | Bright, innocent, hopeful |

They share a character **design** — not a rendering style. Trying to prompt for
both at once produces a muddy middle that is neither, and the inconsistency shows
badly across a 40-frame set where the same character must be recognisable in
every frame.

### What they genuinely share — the Rosabel design DNA

This is the part to preserve whichever rendering wins:

- Young female lead, dark **warm brown hair worn up** — a high bun or half-up —
  with a small accessory at the tie: a ribbon, a scrunchie
- **Large expressive brown eyes**, upper lash line heavy and clearly drawn, thick
  dark well-groomed eyebrows that carry the whole emotion
- Warm skin with **soft rosy blush high on the cheeks**
- **Hand raised to the cheek or chin** — the thinking/wistful pose, in both refs
- Simple **plain dark top**, no pattern, no logo
- Soft matte finish, never glossy or neon
- One subject, clearly separated from a simple background, generous negative space

### Recommendation: build on Ref A

Reasons, in order of weight:

1. **Consistency over a set.** 2D flat shading has far fewer variables to drift
   between frames. 3D renders drift in skin subsurface, lighting direction and
   face shape from one generation to the next, and the drift is obvious on a
   character the viewer is tracking.
2. **Backgrounds are the stage-3 lever here.** The editor's note is that the
   background changes where the script changes. A flat colour field recolours
   cleanly per beat; a photoreal sky-and-foliage plate does not, it just becomes
   a different photo.
3. **Legibility under the Reels safe area.** Both references are natively
   portrait, so neither needs recropping — but Ref A's flat field gives a clean
   margin to lose to the caption and button overlays. Ref B's photoreal plate
   puts detail exactly where the UI sits.
4. **Refusal risk.** Ref B sits very close to one studio's recognisable house
   render. Describing traits is fine; the block below never names a studio, and
   it should stay that way.

Ref B's warmth is not lost — the brighter palette, the rosier blush and the
hopeful eye-line are folded into the block as the **"bright" background mood**.

---

## STYLE BLOCK (paste before every scene)

Draw this as a single 2D digital character illustration in a soft, modern
storybook style. Flat cel-shaded colour with gentle soft-edged shadows, a subtle
paper or canvas grain over the whole image, and clean confident line work of
even weight. Matte finish throughout.

The character:

- A young woman with warm medium-brown wavy hair worn up in a high bun or half-up
  style, with loose strands framing the face and a small coloured ribbon or
  scrunchie at the tie
- Large expressive brown eyes with a heavy drawn upper lash line, thick dark
  eyebrows that clearly carry the emotion, small simple nose, full lips
- Warm skin with soft rosy blush high on the cheeks
- Simple plain clothing in solid colour, no patterns, no logos, no text on
  clothing
- Natural adult proportions, not chibi, not exaggerated

Rendering rules:

- Flat colour fills with one soft shadow pass, no harsh cel edges and no smooth
  airbrush gradients
- No photorealism, no 3D render, no raytracing, no subsurface skin, no glossy
  highlights, no neon, no heavy outlines, no anime style, no comic halftone
- Soft ambient light, no strong directional sun, no lens flare, no bloom

Background: [BACKGROUND]
Render the background in the same flat style as the figure, clearly behind her
and never competing with her. Keep detail low and shapes large.

Absolutely no text anywhere in the image. No words, no letters, no numbers, no
signage, no labels, no writing on clothing or objects, no watermark. Captions are
added later by the editor.

Composition: vertical 9:16 portrait frame for Instagram Reels, 1080x1920. Not
horizontal, not square. The character is placed in the middle band of the frame,
roughly between 20% and 75% of the height, with the face comfortably inside that
band. Keep the top 15% and the bottom 20% clear of anything important, and keep
the right 15% clear of the face and hands. Do not crop the head or hands.
Readable at a glance on a phone.

---

## `[BACKGROUND]` — filled per scene

This is Style 4's equivalent of Style 2's palette slot, and it is the main
expressive control. Rosabel's scene mode is **background-driven**: a new scene
begins where the background should change, not on a fixed clock. Record each
scene's background in the scene doc.

Three moods, so a script can move between them without the style breaking:

- **Flat** — a single muted colour field with slight grain, as in Ref A. Sage
  green, dusty rose, warm cream, slate blue, muted terracotta. The default, and
  the right choice for any beat that is about what she is thinking rather than
  where she is.
- **Bright** — open sky with soft rounded clouds, simple foliage shapes, warm
  daylight. Carries Ref B's hopefulness. Use sparingly, for turns and payoffs.
- **Place** — a real location reduced to large flat shapes: a window, a desk, a
  doorway, a street. Lowest detail possible. Use when the script names a place.

A background change is the cut. If three consecutive beats share a mood and a
setting, they are one scene.

---

## What this style makes easy and hard

**Easy** — emotional range, because the brows and eyes do the work and the style
renders them clearly. Recognisable continuity of one lead across a long set.
Recolouring a beat without redrawing it.

**Hard** — crowds, since every extra face is another chance at drift; keep scenes
to the lead plus at most one other figure. Hands, as always; prefer the hand-to-
cheek pose or hands out of frame over anything articulated.

**Text is never generated.** Not as a style limitation but as a rule: the editor
places every caption. The block carries an explicit no-text clause, and a frame
that comes back with lettering is a reroll, not a keep.

**Watch for** — the generator drifting toward a glossy 3D render over a long
thread, which is the pull of the design itself. Spot-check against Ref A every
ten or so frames and restate the "no 3D render, no glossy" clause in the next
send if it starts to creep.
