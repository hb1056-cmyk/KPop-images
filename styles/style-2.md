# Style 2 — Muted storybook figures

Reference: the `null.histories` explainer series. Adopted 2026-08-23 as an alternative to [Style 1](style-1.md). Untested in production as of writing.

**The look in one line:** blank white ball heads with simple features, wearing real clothes, rendered in colored-pencil texture.

Note what is *not* in that sentence: the colours. The reference frames are drab terracotta and slate because their subject is postwar North Korea. The palette is chosen per project to match the tone of the article — see [Palette](#palette-choose-per-project).

Style 1 is a joke about being badly drawn. Style 2 is not a joke — it is competent illustration whose charm comes from featureless white faces sitting on properly dressed bodies. They share the prompt scaffolding and nothing else.

---

## What defines the style

These are the parts to copy exactly. They are what makes a frame recognisably Style 2.

**Line and texture** — wobbly hand-drawn black ink outlines of uneven weight, visible colored-pencil grain and crosshatching, soft pencil shading for volume. Never smooth digital gradients, never glossy, never 3D, never cel-shaded anime.

**Heads and faces** — a plain white circle, softly pencil-shaded at the edge to give it volume. Two small black dot eyes, thin black eyebrows, one small curved line for a mouth. No nose, no ears, and **no skin tone anywhere, ever**. The features are minimal but they are *present and expressive* — the eyebrows and mouth do all the acting, and they read clearly as worried, smug, sad, angry or cheerful.

**Hair and hats** — flat solid black shapes sitting on the head: a bob, a side part, a bun, a fedora, a bowler, a wide-brimmed Korean gat, a military cap, a helmet. Many figures have neither and are simply bald white circles. Both are correct; mix them.

**Clothing** — this is the biggest departure from Style 1. Figures are **fully and properly dressed** in solid flat colour with black outlines, and clothing does real work identifying who someone is. **What they wear is a separate decision from how it is drawn** — see [Wardrobe](#wardrobe-dress-for-the-subject).

**Limbs and hands** — arms and legs are thin bare black lines, stick-figure style, attached to the solid clothed body. Say **"legs are bare black lines, not trousers"** or they often come back fully drawn. The exception is a suited business figure, where trousers read correctly and bare lines look wrong — let those keep them. Hands are tiny rounded white mittens with no fingers, no thumbs, nothing anatomical.

**Colour handling** — flat fills inside black outlines, with pencil texture over the top. Which colours is a separate decision, below. Whatever the palette, heads stay plain white and never take a skin tone; that is what keeps a figure recognisably ours.

---

## Wardrobe: dress for the subject

The reference series is about mid-century Korea, so its figures wear trench coats, greatcoats, hanbok, fedoras, bowlers and the wide-brimmed gat. Copying that wardrobe imports a period setting into a story about the modern music industry — the rendering technique is worth taking, the costume department is not.

**Default to contemporary Korean dress**, chosen by who the figure is:

| Who | Wears |
|---|---|
| Executives, lawyers, label staff | Modern business: a fitted suit and tie, a blazer over a dress shirt, plain trousers. Timeless and safe — this is the one carried over from the reference |
| Idols and artists | Contemporary casual and streetwear: hoodie, bomber or varsity jacket, oversized tee, cropped jacket, jeans, sneakers |
| Trainees and staff | Practical: hoodie or polo, lanyard, headset, tote bag |
| Fans | Casual: hoodie or concert tee, cap, backpack, light stick |
| Ordinary people in a general scene | Plain modern clothes — jacket, jumper, shirt. Nothing period |

**Say what to avoid**, because the model reaches for it otherwise: no long trench coats, no ankle-length greatcoats, no period robes, no hanbok unless the scene is genuinely historical, and no fedoras, bowlers, flat caps, gat or military caps.

**Headwear follows the same logic.** Where the reference uses a bowler or fedora, use a baseball cap, beanie or bucket hat — still a flat solid black shape on the head.

Hair stays a flat solid black shape by default, but contemporary cuts rather than a 1950s side part: bangs, an undercut, longer layers, a ponytail, a bun. Giving one figure dyed hair in a palette colour is an obvious fit for the subject matter and would read as a strong identifier — untested so far, and it does bend the flat-black rule, so try it on a single frame before adopting it.

## Palette: choose per project

Pick one palette per video, matched to the tone of the article, and record it in the scene doc's NOTES and in `manifest.json`. Then apply it consistently across every frame.

The rules that hold regardless of which palette:

- **Five colours, no more.** The discipline is what makes the frames feel like a set.
- **All at similar saturation.** One neon accent among five muted tones reads as a mistake rather than emphasis.
- **Heads stay white.** No skin tone, ever, in any palette.
- **Assign colours to meaning, once.** One label or faction in one colour across the whole video — decided up front, not per scene.
- **Name one palette colour as the accent.** Style 1 used red for arrows, brackets, crossings-out and question marks. Red does not exist in a five-colour muted palette, so nominate a replacement — muted gold worked well in testing — and use it everywhere Style 1 would have used red.

Worked starting points:

| Palette | Colours | Fits |
|---|---|---|
| **Muted vintage** (the reference) | terracotta rust, ochre mustard, sage green, slate blue-grey, warm cream | History, war, hardship, archival subjects |
| **Industry cool** | slate blue, cool grey, desaturated teal, muted gold, off-white | Contracts, lawsuits, label disputes, awards politics — serious without being bleak |
| **Stage bright** | magenta pink, cyan, violet, warm gold, deep navy | Debuts, comebacks, fandom, performance, chart success |

Most of the channel's back catalogue — contracts, the EXO-CBX suit, Grammy politics — is business reporting, so **Industry cool** is the likely default rather than either extreme.

**Test the bright end before committing to it.** The colored-pencil texture and wobbly ink line were built around desaturated tones, and saturated colour may push the model toward a glossy modern vector look, which is the one thing this style must not become. Generate two or three frames and check the texture survives before running eighty.

## What varies scene to scene

Do not over-specify these — the reference frames differ widely and the scene should decide.

- **Background.** Sometimes a plain flat field of muted colour behind the figures, sometimes a fully rendered environment — a ruined city, a street, an interior, a coloured map with wobbly black coastlines. Both are in the source and both are correct.
- **Cast size.** Whatever the scene calls for — usually one or two figures. Most scenes are not crowd scenes, and a crowd should appear only where the beat asks for one.
- **Composition and framing.** Per scene, as always.

---

## STYLE BLOCK (paste before every scene)

Draw this as a hand-textured digital illustration in a storybook style, like a colored-pencil drawing scanned from a printed book.

*(Fill in [PALETTE] with the project's five colours before use.)*

- Wobbly hand-drawn black ink outlines of uneven weight, with visible colored-pencil texture, crosshatching and soft pencil shading. No smooth digital gradients, nothing glossy, no 3D, no cel-shaded anime look.
- Every person's head is a plain white circle with soft pencil shading at the edge — never any skin tone. The face is two small black dot eyes, thin black eyebrows and one small curved line for a mouth. No nose, no ears. Expressions are clear and readable using only the eyebrows and mouth.
- Hair and hats are flat solid black shapes on the head. Some figures have hair, some wear hats, some have neither.
- Everyone is fully dressed in solid flat muted colour with black outlines — long coats, robes, suits with collars and ties, uniforms.
- Arms and legs are thin bare black lines like stick-figure limbs, attached to the solid clothed body. Hands are tiny rounded white mittens with no fingers and no thumbs.
- Use only these five colours, all at similar saturation: [PALETTE — e.g. slate blue, cool grey, desaturated teal, muted gold, off-white]. No colours outside this list.
- No caption box, no subtitle bar, no text banner, no lettering overlay.
- No real people, no recognisable likenesses, no logos, no photographs, no watermarks.

Format: horizontal 16:9 wide YouTube frame. Not vertical, not square. Keep the lower middle of the frame uncluttered so a subtitle can sit there. Nothing important cropped at the edges.

Scene:

---

## What still applies from Style 1

The scaffolding is style-independent — see [../docs/prompting.md](../docs/prompting.md). Keep all of it: the anti-document preamble, word whitelists, counts stated twice, recurring motifs quoted verbatim, paired edit beats generated back to back, and reading every frame at the end plus the mechanical gap and dimension checks.

## What changes

**The hands rule inverts.** Style 1's rule was *never draw a hand* — in that style any hand came out as a claw. Style 2 has a hand vocabulary that works, the little white mitten, so figures can point and hold and reach. The new failure is the opposite: a photorealistic hand appearing where you asked for a mitten. One reference frame shows exactly this — two fully rendered human hands drawing on a map, jarringly off-style against everything around it. Say "tiny white mitten hands, no fingers" on any scene where a hand does something.

**Expressions become directable.** Style 1 faces were nearly inert. Here they carry the argument — one figure's uneasy mouth can do the work a whole caption used to. Name the expression you want on each figure.

**Colour carries meaning, and sets tone.** Style 1 was black on white with occasional flat colour, so colour was decoration. Here the palette is chosen per project to match the article and then does structural work inside it — one faction in one colour throughout. Both decisions belong in the scene doc's NOTES, not in individual scenes.

**Frames get denser, so defects get more places to hide.** Expect a higher regeneration rate than Style 1's roughly one-in-eight, and expect miscounts to be the main offender.

---

## First test run (2026-08-23)

Five EXO scenes regenerated in Style 2 with the Industry cool palette, chosen to stress different things: a nine-figure count, a two-figure exchange, a near-empty frame, a frame with no people, and a recurring object motif. Saved as `NN_m-ss_alt.png` alongside the Style 1 originals.

**Held up better than expected:**

- **Palette discipline is excellent.** Five colours named explicitly, and all five frames stayed inside them with no drift and no stray saturated accent.
- **Lettering was flawless in all five** — including a two-line sign and a full sentence. Noticeably better than Style 1, where text-heavy frames were a known weak point. The larger, more deliberate in-world lettering seems to suit the model better than Style 1's cramped handwriting.
- **Dotted outlines for absence translate perfectly.** Three ghosted figures beside six solid ones read instantly.
- **The building-with-arms motif survives.** A grey office block with black stick arms and white mittens holding a sign works exactly as it did in Style 1, and the mitten hands were clean in every frame that used them — no realistic hands appeared once.

**Still needs work:**

- **Counts still drift.** Asked for six solid figures plus three dotted; got seven plus three. Stated twice, still wrong. Unchanged from Style 1 — verify visually, always.
- **Texture strength is inconsistent.** Two frames came back with strong pencil grain and wobbly ink; two were noticeably flatter and cleaner, closer to vector. Worth reinforcing the texture language and re-rolling flat results.
- **Legs came back as trousers in one frame** rather than bare black lines, which changes the character silhouette. Now called out in the style spec above.
- **Structural glitches appear in complex objects.** The balance scale rendered with four pans instead of two — a duplicated pan on each side. This is precisely the defect class predicted for long-form: invisible in a one-second Short, obvious over an eight-second hold. Simple objects with repeated parts need a stated count too, not just figures.
- **Faces drift slightly more rendered** than the reference — occasional hint of a nose or cheek blush. Minor, but it accumulates across a set.

**Verdict:** the style transfers. The defect profile is different from Style 1 rather than worse — text got easier, object geometry got harder, counts stayed exactly as unreliable.

### Second pass: wardrobe

The first pass wore the reference's clothes — trench coats and long overcoats — which quietly set the frames in the mid-century. Three were re-rolled with the wardrobe spec above: a hoodie and cap, a bomber jacket, a blazer over a shirt. That fixed it, and the frames stopped reading as period pieces.

Two things learned in the re-roll:

- **Explicit part counts fix object geometry.** The four-panned balance scale came back correct as soon as the prompt said *"exactly two pans in the whole drawing, not three and not four"* — the same double-statement trick that figure counts need.
- **Trousers are right for suits.** The instruction to draw bare black legs is correct for casual figures but wrong under a blazer. Now noted as an exception rather than a defect.

### Third pass: frames with no people

The obvious worry was that a style carried by faces would collapse into a clean corporate infographic once the figures were removed. Tested on the three most abstract scene types in the doc — a bare timeline, a bar chart and two labelled buildings. **It holds**, but only with two additions to the prompt.

**Name the thing to avoid.** With no figures present, the model's default for a diagram is chart software: flat fills, ruled lines, even spacing. Adding *"not an infographic, no chart software look, no flat clean vector"* is what keeps it hand-drawn. This matters far more here than on a frame with people in it, where the figures anchor the style by themselves.

**Give the pencil something to sit on.** Ask for *"plain flat off-white background with visible paper texture."* On a people frame the clothing carries the colour and grain; strip the people out and there is nothing left holding the texture unless the paper does it. The bars came back with visible hatching inside each one, which is what sells it.

With those two in place the results were as strong as the character frames — arguably stronger, since there are no counts of figures to get wrong and no anatomy to break.

Two things to know:

- **Style 2 draws objects in three-quarter perspective by default.** Buildings and the balance scale all came out dimensional rather than flat-on, unlike Style 1's flat shapes. It looks good, but if a scene wants a flat straight-on diagram, say so.
- **Watch the top edge.** The tallest bar ran off the top of the frame despite the general framing instruction. On sparse frames with one dominant tall object, state the margin explicitly.

## Reading the reference screenshots

They are phone screenshots of a vertical Short, so most of what surrounds the art should be ignored: the app chrome, the like and comment icons, the profile row, the 9:16 crop. The **white caption box** is in that category too — it is the editor's burned-in subtitle, not part of the illustration, and must never be generated.

One thing about the source is worth keeping in mind rather than copying. In a Short each image holds about a second; ours hold 5 to 13, averaging about 8. Several reference frames have duplicated faces in the crowds and smeared figures at the edges — invisible at Shorts pace, plainly visible at ours. **Treat the source as a look to copy, not a quality bar to match.**

And copy the technique, not the colours — those belong to its subject, not to the style.
