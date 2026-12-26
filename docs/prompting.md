# Prompting playbook

Everything here was learned by generating ~220 frames across five videos and reading every one of them. The failures are repeatable, so the fixes are too.

---

## 1. The anti-document preamble

**This is the single most important thing in this document.**

The style instructions — whether held in a Gemini Gem or pasted inline — will sometimes be rendered *as literal text inside the picture*: paragraphs of style rules laid out like a document, with the actual drawing shrunk into a corner. Early on this hit roughly one frame in five.

Open every scene prompt with this:

> Output ONLY the drawing itself, filling the entire 16:9 frame edge to edge on a white background. No title, no header, no caption, no style block, no border, no gray panel, no document layout, no explanatory paragraphs.
>
> The drawing: *(scene description)*. The only words in the drawing are *(whitelist)*.

Since adopting it: **zero leaks across 220+ consecutive frames.** Do not drop it, and do not shorten it — each clause is blocking a specific failure that actually occurred.

## 2. Word whitelists

End every prompt by naming exactly which words may appear:

> The only words in the drawing are GRAMMYS and ASIAN POP.

Without this, the model invents captions, labels objects that should be blank, and fills empty signs with garbled lettering. When a scene should have no text at all, say so explicitly and positively:

> There are no words anywhere in this drawing, no writing of any kind.

## 3. Counts

Figure counts drift constantly — ask for six and get five. Where a count carries meaning (six active members vs. three frozen out is the spine of the EXO video), spell it out twice:

> exactly six stick figures … count them carefully: six walking figures, not five and not seven

Even then, verify. Miscounts were the single most common defect at final audit.

## 4. Never draw hands

**Hands are the most reliable way to wreck a frame.** In a stick-figure style the model will render an anatomically detailed hand — fingers, knuckles, a thumb — and it lands somewhere between a mitten and a claw. This broke frames in three separate videos before the pattern was obvious.

Always state it:

> its arm is a plain straight line with no hand and no fingers, ending where the object begins

For a stubborn case (a building "holding" something), escalate:

> Those arms must be plain thin black lines exactly like stick figure arms, ending bluntly where they meet the folder. Absolutely no hands, no fingers, no thumbs, no palms, nothing fleshy or realistic anywhere.

If a pose *requires* a hand, redesign the pose. A detached hand holding a pencil failed twice; replacing it with a whole figure whose straight-line arm simply touches the pencil worked first time.

## 5. Strikethroughs that stay readable

A red X over a sign usually obliterates the word underneath. Two techniques, in order of reliability:

1. **Break the lines at the letters** (best):
   > a thin red X … the two red lines are BROKEN, interrupted with gaps wherever they would touch a black letter, so every letter stays completely clean and fully readable
2. **Draw the X behind the letters** — works sometimes, fails silently the rest of the time.

Where the X covers a whole panel rather than a word, neither is needed.

## 6. Absence, faintness, "not really there"

Dotted outlines read reliably:

> drawn entirely with dotted broken outlines so they look faint

Used for departed members, hypothetical events, and faded documents. Pairs well with a solid-lined counterpart in the same frame for contrast.

## 6b. Branded segments get no scenes

Two spans in every script belong to the editor, not to this pipeline:

- the channel intro — *"Welcome to Kpop All Day, where we go beyond what happened, to understand why it mattered."*
- the sign-off — *"Thanks for watching Kpop All Day. Please support the channel by liking our video..."*

The editor drops the channel's own branded visuals over both. **Do not write a
scene for either, and do not generate a frame for either.** They stay in the
script and in the narration, so their timestamps still exist in the alignment —
the scene doc simply skips the span, and the preceding scene's hold runs through
it to the next real scene.

State the skipped spans explicitly in the scene doc header, with their
timestamps, so the gap is visibly deliberate rather than a lost frame. The
end-of-run gap check counts scene numbers, not seconds, so a skipped span will
not trip it either way.

## 7. Recurring motifs

When an object appears in several scenes (a brick wall, a scroll, a balance scale), it must look the same each time or the callback fails.

- Write **one verbatim description** and reuse it word for word in every scene that features it.
- Generate the first instance, **look at it**, then reference it explicitly: *"the same gray brick wall as before, rows of offset rectangular bricks outlined in thick wobbly black."*
- Keep them close together in the same thread where possible — in-thread context does real work.

Verified consistent this way: the brick wall (3 scenes), the scroll (2), the balance scale (4), the shelf (2), the building (2).

## 8. Paired frames / edit beats

When two scenes are the same picture with one change, generate the second **from** the first rather than from scratch:

> Redraw the previous image exactly as it was, keeping [everything] identical.
>
> Make only this one change: [the change].

This produced near-pixel-identical pairs that cut seamlessly. Do these back to back — the reference degrades as the thread grows.

## 9. Framing and cropping

The model happily runs text and objects off the edge. When a frame is dense, say:

> everything must sit well inside the frame with clear white margins on all four sides, nothing touching or running off any edge

Also worth stating on tall objects, which otherwise get sliced at the bottom.

## 10. Colour discipline

The house style is black line on white with occasional flat colour. Left alone, the model will sometimes fill faces with skin tones and clothe figures — producing a frame that is fine in isolation but an obvious outlier in sequence. When drawing crowds:

> a plain empty white circle for the head with two dot eyes and a simple line mouth … Do not fill any head with skin colour. No colour anywhere on the people at all.

## 11. Text-heavy scenes

Scenes with five or more labels are where lettering garbles. If one comes back malformed, **regenerate with fewer words** rather than trying to correct the spelling in the prompt — arguing with it about spelling does not work.

Ambiguous glyphs are a related trap: `INB100` renders as `INBIOO` (letter I, letter O) in a handwritten face. Worth accepting or renaming, not worth fighting.

## 12. Real people

Keep every figure generic and unnamed. Company names on buildings and signs are fine; individual name labels on figures are not, except where the source doc explicitly calls for a plain text label rather than a likeness.

---

## 13. Full bleed: the generic clause does not hold on coloured grounds

The clause in `build_prompts.py` ("the background colour reaches all four edges…
no drawn border") **leaks on roughly one coloured-ground frame in eight**. The
frame comes back as a neat card sitting on a lighter page — correct content,
wrong presentation — and across a 90-frame set the inconsistency is obvious.

Escalate to this form, which fixed it on every attempt it was tried (7 for 7):

> THE <COLOUR> BACKGROUND IS EDGE-TO-EDGE, filling 100% of the image like a
> photograph. Every single pixel at the outer edge of this image must be
> <COLOUR>. The top edge is <colour>. The bottom edge is <colour>. The left edge
> is <colour>. The right edge is <colour>. All four corners are <colour>. There
> is NO cream frame, NO cream border, NO cream margin, NO white edge, NO paper
> edge, NO dark pencil edging and NO outline around the picture. Do NOT draw the
> illustration as a card, panel, postcard or framed picture sitting on a lighter
> surface, and do NOT shade or darken the corners. There is no surface — the
> <colour> IS the entire image.

Naming the specific colour matters. The generic "background colour" wording is
what the model treats as advisory.

## 14. Reserved colours must bind the NAMED figures too

The reserved-colour clause used to forbid only *crowd* figures from wearing a
cast colour. That leaves a hole: a named lead can be given **another lead's**
reserved colour on its trousers or shoes, which quietly destroys the signal the
reserve exists to protect. Seen live — the indigo figure in coral-red trousers,
in a scene the coral character is not even in.

The clause now ends:

> THIS ALSO BINDS THE NAMED FIGURES: a figure named as wearing one reserved
> colour must NEVER wear a DIFFERENT reserved colour on any other garment — its
> trousers and shoes must be a free colour. Each reserved colour appears EXACTLY
> ONCE in the frame, on the one figure named as wearing it, and nowhere else at
> all.

For a scene with **no** named cast member in it, say so explicitly and ban the
whole palette — "this scene contains NO named cast member, so not one figure may
wear <list>" — otherwise crowds drift into coral and ochre. A coral-red bystander
in a crowd scene reads as the coral-red cast member.

## 15. Faces go blank on small background figures

Front-facing crowd figures sometimes come back as featureless white ovals. It
reads as unfinished rather than stylised, and it is inconsistent with the rest of
the set. Add positively:

> EVERY FACE MUST HAVE FEATURES DRAWN ON IT: two small black dot eyes, thin black
> eyebrows and one small curved black line for a mouth. The faces must NOT be
> blank, NOT featureless, NOT empty white ovals.

(Figures drawn **from behind** are correctly blank — this only applies to faces
turned toward the viewer.)

## 16. State direction of travel, not just position

"Two figures cross the finish line side by side" produced two runners charging
**at each other** across the line — every count and colour correct, and the frame
read as a confrontation instead of teammates finishing together. Position alone
does not pin motion:

> BOTH FACING AND MOVING IN THE SAME DIRECTION — both running toward the RIGHT of
> the frame, side by side, in identical mid-stride poses. They are teammates
> finishing together, NOT running toward each other.

## 17. Counts above ten need to be split into two groups

"Exactly THIRTEEN identical bars - count them carefully, thirteen, not twelve and
not fourteen" produced **eleven**. Restating the number harder does not work,
because the model is not counting; it is producing a plausible-looking row.

Give it two small counts to add instead:

> Lay them out as TWO GROUPS with one clear wider gap between the groups: a group
> of SIX on the left, then a gap, then a group of SEVEN on the right. Six plus
> seven is thirteen.

Thirteen, first attempt. The same fix took a three-row chart that had come back
**14 / 14 / 10** to an exact **12 / 13 / 9** (6+6, 6+7, 5+4) on one reroll — and
all three of those numbers were spoken in the narration, so all three were
load-bearing. Use this for anything above about ten. Below ten, a plain count is
usually fine.

## 18. A colour list must be CLOSED, or it is read as a suggestion

The reserve clause used to name free colours as *"ordinary free colours such as
pale blue, mustard, brown, teal…"*. On the very first frame of this set the crowd
came back wearing scarlet, ochre and plum — the three cast colours the reserve
exists to protect. "Such as" is an invitation.

State the list as exhaustive, and say what happens to anything off it:

> they wear ONLY colours from this CLOSED list and nothing else at all: pale sky
> blue, mustard yellow, warm brown, dusty teal, warm grey, warm cream, soft lilac,
> pale mint. That list is EXHAUSTIVE - if a colour is not on it, do not put it on
> a figure.

Two further points learned the same way:

- **Say it governs trousers and shoes, not just jackets.** Trousers are where it
  slips: a bystander in red trousers appeared while every jacket obeyed.
- **For the widest row in the set, enumerate one colour per figure in order.**
  Twelve named colours left to right fixed both the palette and the count at once.

## 19. Enumerate positions rather than describing an arrangement

"THREE of the figures, spread apart along the row and not next to each other, are
dotted" produced **two** dotted figures, **adjacent**. The same scene with

> Positions 4, 8 and 12 are EMPTY OUTLINES … All nine remaining positions (2, 3,
> 5, 6, 7, 9, 10, 11 and 13) hold solid figures. That is three dotted and ten
> solid, thirteen positions in total.

came back exactly right. Naming the slots beats describing the pattern.

## 20. Audit the scene doc for figure-on-its-own-colour before generating

Last run a scene put an indigo figure on an indigo ground and cost a reroll. That
class of mistake is findable in the doc with a script, before a single frame is
generated. Extract each scene's background and each named jacket colour, and flag
the collisions:

```python
CLASH = {'indigo': ['DEEP NAVY BLUE','COOL SLATE BLUE'],
         'green' : ['MUTED OLIVE GREEN','DEEP TEAL'],
         'red'   : ['WARM TERRACOTTA'],
         'ochre' : ['GOLDEN YELLOW','WARM TERRACOTTA'],
         'plum'  : ['DEEP PLUM']}
```

This run it flagged **thirteen** scenes, including a plum figure on a deep plum
ground. All thirteen were remapped before generating. Check at the same time that
the full-bleed clause names the same colour as the scene's stated background — a
remap that updates one and not the other produces a frame that contradicts itself.

## 21. Objects drift realistic; say they are drawn like the people

A single-object frame came back as a finely crosshatched engraving of a
microphone — beautiful, and a total outlier against 90 flat storybook frames. The
style block describes how *figures* are built, so an object with no figure in the
frame has nothing anchoring it.

Add to every scene, people or not:

> EVERY OBJECT IS DRAWN FLAT AND SIMPLE, in the same naive storybook hand as the
> figures … no engraving, no etching, no fine crosshatched metal texture, no
> photographic shading, no chrome, no gloss … a simple flat shape a child could
> copy.

## 22. Two more that only show up in a long set

**Hair goes missing before faces do.** A row came back with seven bald white
heads — features present, hair absent. The style block said "short flat black
hair" once, as part of describing a figure; it needed its own emphatic clause
("No figure is bald, no figure has a bare white head") applying explicitly to
crowd figures.

**The first send in a brand-new thread is the risky one.** The anti-document
preamble held for 220+ consecutive frames and then leaked the entire style block
as literal text in the picture — on the *first* prompt of a fresh thread on a new
account, with no in-thread context to anchor it. Resending the identical prompt
cleared it. Expect this when starting a thread, and read that first frame with
particular care.


## 23. The two-group split fixes BARS. It does not fix TICK MARKS.

Section 17 says counts above ten need splitting into two groups, and on this set
that held perfectly for **bars** and **figures**: eight ticks as 4+4 came back
exactly eight, six bars came back exactly six, thirteen and 12/13/9 landed first
time on the previous set.

It failed every time on a **long row of thin tick marks on a line**:

| Asked | Layout given | Got |
|---|---|---|
| sixteen | 8 + 8 | 18 (twice, two separate generations) |
| six | evenly spaced | 7 |
| seven | 3 + 4 | 8 |

All three of those numbers are spoken in the narration, so all three shipped
wrong. A reroll of the sixteen produced 18 again — the same error, not a
different one, which is the tell that it is systematic rather than noise.

The difference seems to be that a tick is a *texture* rather than an object: the
model draws a plausible ruler and stops. **If a number above about six is
load-bearing, do not draw it as tick marks on a line.** Use discrete objects the
model has to place individually — bars with gaps, figures, boxes — or design the
scene so the count is not the point.

## 24. A "free" colour has to be perceptually distant, not merely different

`mustard yellow` was on the free list and `warm ochre` was a cast colour. On the
third crowd frame a background figure in mustard read, at frame size, as the
ochre cast member standing in a scene he is not in — exactly the failure the
reserve exists to prevent, committed *by a colour the clause explicitly allowed*.

Neighbouring hues are not separated by being separately named. When you pick the
free list, hold each candidate against every cast colour and ask whether they
would be told apart in a 1024px frame at a glance, not whether they have
different names. Mustard was replaced with `dusty lavender` mid-run and the
problem stopped.

Also: **ban the offending colour explicitly once you drop it.** Removing mustard
from the allowed list was not enough on its own; the prohibition list had to gain
"MUSTARD, YELLOW of any kind, amber" before it stayed away.

## 25. Placeholder text leaks onto anything that looks like a document

A handwritten letter drawn large came back twice with legible text on it — once
with scattered real English words, and once with a clean, fully readable
**"Lorem ipsum dolor sit amet, consectetuer adipiscing elit"**. The standard
"no readable writing on it anywhere" wording did not stop it, because the model
does not classify Lorem ipsum as writing so much as as *texture for a document*.

Name it:

> THE SQUIGGLES ARE PURE ABSTRACT WAVY MARKS AND NOT LETTERS: no readable
> writing anywhere, no real words in any language, no alphabet, and absolutely
> NO Lorem ipsum and no Latin or English placeholder text of any kind. If a mark
> could be read as a letter or a word, it is wrong — draw a plain wavy line
> instead.

Zero leaks after that, including on the three frames where the same sheet is
drawn largest.

## 26. Vignetting accumulates through a long thread

Frames 9 and 30 came back with darkened corners; by frame 35 roughly one frame in
four had a soft radial vignette. The full-bleed clause already said "do NOT shade
or darken the corners" and it was being partly ignored — the model was drifting
toward a photographic look as the thread lengthened.

The fix was a positive statement of flatness rather than another prohibition:

> THE <COLOUR> IS COMPLETELY FLAT AND EVEN ACROSS THE WHOLE IMAGE: exactly the
> same shade in the centre as at every edge and in all four corners. NO vignette,
> NO radial shading, NO glow in the middle, NO darkening toward the edges and NO
> lightening toward the middle.

It stopped on the next frame and recurred only twice in the following sixty.
Worth adding pre-emptively rather than waiting for the drift.

## 27. When you change a cast colour mid-run, grep the colour, not the phrase

The mother figure was moved from soft lilac to warm grey partway through writing
the doc, by find-and-replacing the phrase that introduced her. One scene
described her with the words in a different order, so the replace silently missed
it and she appeared in lilac in the video's closing summary frame — the one place
the whole cast is laid out side by side.

After any cast recolour, grep for the **colour name** across the scene files and
confirm zero hits. A phrase-level replace cannot be trusted to have caught every
mention, and the generator's audit does not check for it because a colour that is
no longer reserved is no longer in the CLASH table.


---

## Audit discipline

**Read every single frame at the end. Not a sample, not the suspicious ones, not by file size.**

This rule exists because it was learned the hard way: a spot-check passed a set that turned out to have five leaked frames in it, caught by the client, not by me. Since adopting a full read, the final audit has caught miscounts, glitched overlaps, stray borders, cropped text, colour outliers, and — in one case — a scene that had been silently skipped entirely and would have shipped missing.

Also verify mechanically, because eyes miss structural gaps:

```bash
# every expected scene number present?
ls | sed 's/_.*//' | sort -V > /tmp/have.txt
for i in $(seq -w 1 90); do echo $i; done > /tmp/want.txt
comm -13 /tmp/have.txt /tmp/want.txt      # missing
comm -23 /tmp/have.txt /tmp/want.txt      # unexpected extras

# all frames the same size?
for f in *.png; do python3 -c "
import struct; d=open('$f','rb').read(33); w,h=struct.unpack('>II',d[16:24])
if (w,h)!=(1024,572): print('MISMATCH','$f',w,h)"; done
```

The gap check is what caught the missing scene. Run it every time.

---

## Portability

The style block does **not** need to live in a Gem. Pasting it inline ahead of the scene text produces output indistinguishable from the Gem's — same line weight, same head shapes, same dimensions. Verified on a separate account with no Gem configured.

This matters for the roadmap: it means the whole of stage 5 can move to the image API without losing the look.

---

## 28. A pale reserved colour needs a light background to read at all

`PEARL AQUA BLUE` is deliberately pale — it has to read as an absence, not a
presence — and that makes it background-dependent in a way the saturated cast
colours are not. Both proven precedent frames (the SHINee project's scenes 7
and 90) put the dotted outline on `WARM CREAM`. On the trainee-debt project,
the four scenes that actually draw the motif were assigned mid-to-dark
saturated backgrounds by default (`WARM TERRACOTTA`, `MUTED OLIVE GREEN`,
`CHOCOLATE BROWN` twice) with no thought given to the interaction, and the
first one generated twice as a nearly invisible white/cream outline —
confirmed by pixel sampling (essentially zero blue channel dominance anywhere
in the figure) rather than by eye, because at this resolution "very pale
blue" and "white" are genuinely hard to tell apart on screen.

This is not the same failure as prompting.md 24 (a free colour reading as a
reserved one) — here the reserved colour rendered as *no colour at all*
against a background close to it in lightness. The fix is the same kind of
move as that section, though: **check every scene that actually uses a pale
reserved motif against its assigned background before generating**, the same
way the CLASH table is checked for saturated cast colours. A pale motif needs
a light or desaturated background, not merely a background outside the CLASH
table — CLASH only catches hue collisions between saturated colours, not a
pale colour drowning in mid-tone contrast.

---

## 29. Sparse two-object people-free scenes invite unrequested corner doodles

On the trainee-debt project, several scenes with no human figure and just one
or two flat objects on an empty background came back with small unrequested
decorations added around the edges: a floating question mark and bracket
marks (scene 34, the seven-year-cap arch), corner focus-brackets and an arrow
(scene 36, the document), motion-lines beside a lone standing figure (scenes
16, 46). None of these were asked for, none carry a colour or count violation,
and none contain readable text — they read as the model filling visual
emptiness rather than following the "keep the composition sparse" instruction
literally.

None of these needed a reroll: they don't touch the reserved-colour system,
don't add real words, and don't misrepresent anything the narration says. But
across one project this happened at least four times, all on the same shape
of scene (very few objects, lots of empty background), so it's a pattern
worth watching rather than four unrelated one-offs. If a future project needs
these frames completely clean, tighten SPARSE with an explicit ban on
"decorative marks, sparkles, motion lines, arrows or corner accents that are
not named in this scene" — this project did not need that fix, so it's not
applied pre-emptively here.

## 30. The FB() flatness clause is necessary but not always sufficient

Frame 41 (the school-desk-and-badge scene) came back with a genuine vignette —
measured, not eyeballed: the centre was roughly 30 points darker across all
three RGB channels than every one of the four corners, despite the FB()
clause's explicit "NO vignette... NO lightening toward the middle." A reroll
of the identical prompt produced a flat background (~10-15 point corner
variance, in the normal texture-noise range) with no wording change at all.

So the flatness clause does not make vignetting impossible, only much less
likely — this is the same non-determinism documented elsewhere for eleven_v3
renders, showing up in Gemini image generation too. **Measure before
concluding a background is flat.** A quick four-corner-versus-centre pixel
sample (`PIL.Image.getpixel`) settles it in seconds and is far more reliable
than judging it by eye, especially on a saturated background where a 20-30
point difference is easy to miss on screen.

## 31. A pale reserved colour on an object is not enough — pin the object's colour too

The reserved-colour rules govern what figures *wear*, which leaves every prop
unconstrained. On the Fit Test set the shape-sorter's disc was left uncoloured
in the prompt and came back **scarlet red** — the colour reserved for the
company figure. Harmless in that frame, which had no company figure in it, but
two later frames put the sorter and the company man in shot together, where a
red disc would have read as a second instance of him.

Pinned both shapes to explicit free colours (`SOFT KHAKI`, `DUSTY LAVENDER`)
plus an explicit "NOT red, NOT scarlet, NOT ochre, NOT green, NOT indigo", and
the clash never occurred. **Any prop that shares a frame with a named figure
should name its own colour.** Left unspecified, the model reaches for the
palette it has been told about, which is the cast palette.

Fixed ahead of the clash rather than after it — the frame that revealed the
problem was kept, since rerolling it would have proved nothing the later frames
didn't already need fixing for.

## 32. A group of named figures in a dance pose drifts into traditional dress

The style block bans hanbok in three separate sentences — "Absolutely no ...
period robes, no hanbok", "Never a hanbok, never a wrap-over or crossed
diagonal collar, never a sash, never a robe", "Bright colour must not turn the
clothing traditional". All three were in the prompt, and all three lost.

On the no-slot set, a scene asking for **four named figures in one row, in the
four reserved cast colours, with their arms raised in a dance pose** came back
with every figure in a hanbok: crossed diagonal collar, tie at the chest,
matching trousers. A plain resend reproduced it exactly. A *single* figure in
the same dance pose, two scenes earlier, was drawn in a correct modern zip
jacket — so neither the pose nor the colours is enough on its own.

What does it is the combination: **a row of saturated single-colour figures,
all the same, all mid-movement**, which is a picture of a traditional dance
troupe in almost any training set. The reserved-colour scheme actively makes
this worse, because it guarantees the row is four flat jewel tones.

The fix is to say it in the *scene body*, where the model is actually reading,
rather than trusting the style block to hold:

    EVERY ONE OF THE FOUR WEARS A PLAIN MODERN ZIP-UP JACKET WITH A STRAIGHT
    VERTICAL FRONT OPENING RUNNING STRAIGHT DOWN THE CENTRE OF THE CHEST,
    exactly like the jackets in every other scene: NOT a hanbok, NOT a
    wrap-over or crossed diagonal collar, NOT a robe, NOT a tunic, NOT a tied
    sash and nothing traditional or historical of any kind.

Two supporting details that also helped: describing the pose as **one** arm
raised rather than both (less "formation"), and naming a single neutral trouser
colour for all four, which breaks the head-to-toe block of colour. Correct on
the next send.

**Generalise:** the style block is a default, not a guarantee. When a scene's
own composition actively argues for the thing the style block forbids, restate
the prohibition inside the scene, in caps, with the positive form first.

---

## A two-figure frame can differentiate the pair by lengthening one's hair (2026-10-30)

On the Key set, the single most important frame — the before/after comparison,
two figures each holding a hanger — came back twice with the right-hand figure
given a **chin-length bob that reads as a woman**, which the style block bans by
name. Both attempts were in **fresh threads**, so the usual thread-lock-on
explanation was ruled out immediately and the wording was the suspect.

The style block already mandates "short flat black hair" for every figure. The
failure is specific to a frame holding **two large figures in the same pose**:
the model appears to look for a way to tell them apart, and reaches for hair
when the only stated difference is jacket colour.

**Stating the sameness fixes it where stating the rule did not.** A scene-level
clause that says the two figures have *the same* hair as each other, naming the
failure mode, produced a correct frame on the first send:

```
BOTH FIGURES HAVE EXACTLY THE SAME HAIR AS ONE ANOTHER: short flat solid black
hair cropped close to the head, ending well above the ear on both of them.
Neither figure has a chin-length bob... The two are drawn as the same kind of
figure as every other figure in this set and differ ONLY in the colour of the
jacket.
```

The general lesson: a global rule that holds everywhere else can still fail in
the one frame where the composition gives the model a reason to break it. When
two figures must differ in exactly one attribute, say which attribute — and say
that everything else is identical.

## The frame check only covers colours it has a predicate for

`bin/check_frames.py` reported **0 mismatches on 55 frames while silently
testing only one of the two cast colours**, because it had a predicate for
`SCARLET RED` but none for `CORAL RED`. The printed cast list is what gave it
away: `cast in this project: ['MUTED TEAL']`, with the lead's colour simply
absent.

Worse, the old scarlet predicate *matched* coral — `r>120 and r-g>70 and r-b>70`
is true of both — so adding coral without tightening scarlet would have made
every coral frame look like a scarlet frame.

They are the same hue family and separate on **green**: coral ~(240,105,85) has
g 85–150, scarlet ~(200,55,45) has g under 85. Both predicates were calibrated
by sampling shipped frames rather than guessed.

**Read the cast line before trusting the verdict.** A project whose lead colour
is missing from it is not being checked, and a clean result in that state is
worse than no result at all — the same failure as `scenes checked: 67` on a
41-frame set.

## A crowd described like the cast will be dressed like the cast (2026-10-31)

Two frames in `jennie-borrowed-cool` came back with their **unnamed background
figures in the members' reserved colour**. Every other crowd scene in the same
set was clean, and that contrast is the whole finding.

The two that failed were the two that said:

> Standing in a row behind her ... are exactly THREE small plain figures.

and the clause defining the real group says:

> exactly three figures in SLATE BLUE jackets ...

So the scene was asking for the members **by shape**: same count, same word,
same arrangement, standing next to the lead. The model supplied the colour that
completes the pattern. A crowd of *many* figures never triggered it, and neither
did a single figure; the trigger is a crowd whose description matches the cast
group's own signature.

`RES()` already forbade it — at the end of the prompt, in the colour block. That
is too far away. **The ban has to sit on the figures, where they are
described**, which is the same lesson the trousers rule learned: a prohibition
stated in the colour section and a noun phrase stated in the composition are not
read with equal weight.

The fix is a `PLAIN(count)` clause used wherever unnamed figures appear, which
says in the composition itself that these are strangers, that they are **not**
the group of three in the reserved colour that other scenes draw, and that they
take their colours from the free list.

**And then the fix broke the audit, in the way this repo keeps rediscovering.**
`PLAIN()` has to *name* both reserved colours in order to forbid them, so the
generator's "does this composition name the cast?" test started firing on the
clause that exists to keep the cast out. That is the third time a check has read
the text enforcing a rule as a violation of it. Cast detection now subtracts
every `PLAIN()` rendering first — and a dedicated negative test proves the
detector still catches a scene that genuinely names the lead without `RES()`,
because a subtraction that silences a real detection is worse than the bug.

## Compare by geometry, not by anatomy

`jennie-borrowed-cool`'s device is which of two things is taller, and the first
draft of it said the slab reached "her waist" before the turn and "well above
her shoulder" after. Both are body words, in a video about clothing, with a
female lead — the exact combination the handling rules in that project's scene
doc exist to avoid.

Rewritten as **"more than twice the full height of the figure"** and **"no more
than half the full height of the figure"**, it is clearer to the model, trivially
checkable from the prompt text, and carries no anatomy at all. Prefer a ratio
between two objects over a landmark on a person.

## A symmetric crowd beats the count line (2026-11-01)

Two scenes in `jennie-borrowed-cool` asked for **exactly three** unnamed
figures beside the lead, both carrying the same `COUNTED()`-style instruction
("three figures, not two and not four"):

- scene 14 put them **in a row on one side**, facing her, and rendered
  **exactly three**, twice;
- scene 4 put them **behind her**, and rendered **two on each side** — four —
  on two independent generations.

The count instruction was identical. What differed was the arrangement: a
centred named figure with a group "behind" her is a symmetric composition, and
the model balances it, which overrides an explicit number. This is the same
class as the reserved-colour finding above — the composition's *shape* is read
more strongly than a rule stated in words.

**So when an exact small count matters, put the group on one side of the
frame.** When it does not matter, do not state a number you are not willing to
check, because the scene doc then disagrees with the frame the editor receives.

## A global framing rule loses to a row that wants to be wide (2026-11-02)

`SPARSE` says "everything must sit well inside the frame with clear margins on
all four sides, nothing touching or running off any edge". A scene asking for a
row of four buildings cropped the fourth one at the right edge anyway.

Same shape as section 32: the style block is a default, and a composition that
actively wants more width than the frame has will take it. The fix is the same
one — **restate the rule inside the clause that draws the thing**, positively
and specifically:

> THE WHOLE ROW SITS WELL INSIDE THE FRAME with clear empty space between the
> row and both the left and the right edge of the picture: not one of the
> buildings is cut off or clipped by the edge, and the row is drawn narrower
> rather than letting the last building run off the side.

The last clause is the one doing the work. "Do not crop it" leaves the model no
way out when the row it has drawn is too wide; "draw the row narrower" gives it
one.

## A container object needs its viewing angle pinned, not just its count

This project's device is two trays. The invariant clause pinned their number,
size, colour and footing, and said nothing about perspective — so most frames
drew them in light three-quarter view as open boxes, and a handful drew them
almost edge-on as a floor line with two end posts. Both read, and which tray
holds the disc is legible in all of them, so it shipped as cosmetic.

It is still a gap worth closing the next time a **container** carries a device,
because the whole point of a container is that something is *in* it, and an
edge-on container makes "in" and "beside" harder to tell apart at thumbnail
size. One frame looked wrong on a contact sheet for exactly that reason and was
correct at full size — which is its own small lesson: **check a suspect frame at
full size before concluding anything from a thumbnail.**

## 28. A pinned OBJECT colour can collide with the accent as easily as a garment can

Section 24 says a *free* colour has to be perceptually distant from every cast
colour. The same is true of every colour you **pin on an object**, and it is
easier to miss, because an object colour feels like a decision about one prop
rather than a palette entry.

On `lee-soo-man-return` the accent was `WARM OCHRE` (a money pipe and coin
stacks) and the props were wooden: a `WARM BROWN` stage, doorway, game board,
camera boxes and bars. `warm brown` was also on the free list, so it reached
trousers as well.

`check_frames.py` then reported **UNEXPECTED WARM OCHRE at 6–10% on five frames
whose pictures were entirely correct** — a brown doorway, brown trousers, a
brown game board. The pictures were right; the predicate could not tell the two
browns apart.

Two things worth taking from it.

**Measure before you decide which end is broken.** Sampling the actual pixels
separated them immediately: intended ochre ran `(192,144,56)–(208,160,80)`,
brown ran `(144,96,40)–(176,128,80)`. On `g-b` — the same axis that already
separates scarlet from ochre in that file — brown tops out at 63 and ochre
starts at 72. The fix was a predicate floor of `g-b > 60`, regression-tested
byte-identical on all three shipped projects that use ochre. Nothing in the
scene doc needed to change.

**The fourth instance of the same failure.** `check_frames.py`'s own comments
already record gold-vs-ochre, scarlet-vs-ochre and coral-vs-scarlet. The
pattern: *two colours in one hue family are confused unless the predicate names
what separates them.* When you pick an accent, hold it against the colours your
props will be, not just against the cast.

## 29. Twenty-four figures with two exact counts is past the limit

Section 17 (split a count above ten into two groups) and section 23 (if a
load-bearing count will not land, design the scene so the count is not the
point) meet here.

A frame asking for **fifteen figures and nine figures at once**, on a stage,
behind a named lead, came back as roughly twelve and ten — *with both groups
already split* (8+7 and 5+4). Restating it harder was not going to work: the
model was drawing two plausible crowds, which is what it does.

The deciding question is not whether the count is in the narration. It is
whether anyone can *check* it. Nobody counts fifteen figures in a 1024px frame
during a thirteen-second hold, so an exact count buys nothing there and costs a
reroll every time. Both frames were rewritten to ask for a **larger cluster and
a smaller one**, naming no number at all, and saying so explicitly — *"they are
a crowd, and no particular number of them is intended"* — so that "uncounted"
stays a deliberate decision about two specific frames rather than something that
spreads by omission. The generator asserts that clause is used in exactly those
two frames and nowhere else.
