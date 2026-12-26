# -*- coding: utf-8 -*-
# Reusable clause constants for the ejae-the-fit-test scene doc.
# Written once, reused verbatim, so repeated wording is byte-identical.
# Inherited from projects/trainee-debt-three-endings/gen/clauses.py, which in
# turn came from projects/shinee-five-every-year. Every clause here is
# load-bearing, see docs/prompting.md.
#
# FIG, FREE, RES, NOCAST, FB, SPARSE, NOWORDS and WORDS are BYTE-IDENTICAL to
# BOTH of those files - they now carry four runs of accumulated fixes and must
# not be 'improved' in place. Verified programmatically by gen_scenes.py.
#
# THE RESERVED COLOURS ARE DELIBERATELY UNCHANGED FROM THE PREVIOUS VIDEO, and
# that is an editorial decision, not laziness. This script is a direct sequel:
# it calls back to the trainee (deep indigo) and the coach (grass green) by
# name in its closing section, and its own subject is the same warm-ochre
# figure who closed the last video. Keeping each person on the colour they
# already had means a viewer who saw the previous video reads the callback
# without being told. Do not recolour the cast.
#
# This project is scene_mode=fixed-grid (see docs/fixed-grid-mode.md); the
# clause library is deliberately unchanged by that, so the two scene modes
# cannot drift apart.

FIG = ("EVERY FIGURE IS BUILT THE SAME WAY: a plain white circle head with two small black dot eyes, "
       "thin black eyebrows and one small curved black mouth line and NOTHING ELSE on the face - no nose, "
       "NO BLUSH, NO PINK CHEEKS, NO ROSY SPOTS, and never any skin tone anywhere. EVERY FACE TURNED "
       "TOWARD THE VIEWER MUST HAVE THOSE FEATURES DRAWN ON IT: the faces must NOT be blank, NOT "
       "featureless, NOT empty white ovals. EVERY SINGLE FIGURE HAS HAIR: short flat solid black hair "
       "drawn on top of the white circle head, covering the top and sides of the head. No figure is "
       "bald, no figure has a bare white head with no hair on it, and this applies to background and "
       "crowd figures exactly as much as to the named ones. Full sleeves in the same colour as the jacket, each sleeve "
       "ending in a tiny rounded white mitten hand with no fingers and no thumbs. Narrow full-length "
       "trousers in a flat colour with black outlines, and small simple shoes. Never bare black "
       "stick-figure arms, never bare legs, never shorts. "
       "THE FIGURE COUNT IS EXACT AND OVERRIDES EVERYTHING ELSE: if this scene names a number of "
       "figures, draw precisely that many and no more. Do not add one extra figure to balance the "
       "composition, do not fill leftover space with another figure, and do not round the number up. "
       "Count the figures in the finished drawing and make the total match the number named. Empty "
       "background is correct and expected wherever the named figures do not reach.")

# docs/prompting.md 18: the free list must be CLOSED or it reads as a suggestion.
# Every blue, green, teal, red, orange, ochre and lilac is deliberately absent
# from the free list, because each one of those would collide with a reserved
# cast colour at small size. The backgrounds carry the colour range instead.
FREE = ("dusty lavender, warm grey, warm cream, sand beige, oatmeal, pale stone, soft khaki")

RES = ("RESERVED COLOURS, do not break these: SCARLET RED belongs ONLY to the figure this scene "
       "explicitly names as wearing it; DEEP INDIGO belongs ONLY to the figure this scene explicitly "
       "names as wearing it; GRASS GREEN belongs ONLY to the figure this scene explicitly names as "
       "wearing it; WARM OCHRE belongs ONLY to the figure this scene explicitly names as wearing it; "
       "PEARL AQUA "
       "BLUE is NEVER a garment colour at all and belongs ONLY to the empty place where a figure is "
       "missing, to dotted outlines and to small lamps, exactly as this scene describes; CHARCOAL "
       "GRAPHITE GREY belongs ONLY to broadcast equipment, company paperwork, calendars, schedules and "
       "notices and is NEVER a jacket colour. No crowd or background figure may wear scarlet red, deep "
       "indigo, grass green, warm ochre or pearl aqua blue - they wear ONLY colours from "
       "this CLOSED list and nothing else at all: " + FREE + ". That list is "
       "EXHAUSTIVE - if a colour is not on it, do not put it on a figure. In particular no figure other "
       "than the one this scene names may be red, scarlet, crimson, orange, gold, ochre, MUSTARD, "
       "YELLOW of any kind, amber, purple, plum, "
       "lilac, magenta, grass green, teal, aqua, turquoise or indigo. A crowd should be visibly varied "
       "across the allowed list rather than all one colour. This "
       "applies to EVERY GARMENT, not just jackets: the CLOSED list above governs an unnamed figure's "
       "JACKET, its TROUSERS and its SHOES alike, and all three must be colours from that list. "
       "Trousers are the usual place this slips - no figure may be given red, orange, ochre, plum, "
       "purple, lilac, aqua or grass green TROUSERS. No crowd or background figure may have a reserved "
       "colour on its jacket, on its trousers or on its shoes. THIS ALSO BINDS THE NAMED FIGURES: a "
       "figure named as wearing one reserved colour must NEVER wear a DIFFERENT reserved colour on any "
       "other garment - its trousers and shoes must be a free colour. Each reserved colour appears "
       "EXACTLY ONCE in the frame, on the one figure named as wearing it, and nowhere else at all. "
       "ONE EXPLICIT EXCEPTION: a plain horizontal or vertical CHART BAR or RULE is a graphic element "
       "and not clothing, so where this scene names such a bar in a reserved colour, draw it in that "
       "colour as asked. The reservation governs what people WEAR.")

NOCAST = ("This scene contains NO named cast member, so not one figure in it may wear scarlet red, deep "
          "indigo, grass green, warm ochre or pearl aqua blue on any garment - not on a "
          "jacket, not on trousers, not on shoes. Every figure wears ONLY colours from this CLOSED list "
          "and nothing else at all: " + FREE + ". That list is EXHAUSTIVE - if a colour is not on it, "
          "do not put it on a figure. The group should be visibly varied across the allowed list rather "
          "than all one colour. CHARCOAL GRAPHITE GREY stays reserved for broadcast equipment, "
          "paperwork, calendars and notices and is never a jacket colour, and PEARL AQUA BLUE stays "
          "reserved for empty places and small lamps and is never a garment colour.")

def FB(colour):
    """Full-bleed clause. docs/prompting.md 13: naming the specific colour is what
    makes it hold. The forbidden-border list must NOT name a colour - an earlier
    version hardcoded "cream", which is self-contradictory on a cream ground."""
    c = colour.upper()
    l = colour.lower()
    return (f"THE {c} BACKGROUND IS EDGE-TO-EDGE, filling 100% of the image like a photograph. Every "
            f"single pixel at the outer edge of this image must be {l}. The top edge is {l}. The bottom "
            f"edge is {l}. The left edge is {l}. The right edge is {l}. All four corners are {l}. There "
            f"is NO frame of any other colour, NO border, NO margin, NO lighter edge, NO white edge, NO "
            f"paper edge, NO dark pencil edging and NO outline around the picture. Do NOT draw the "
            f"illustration as a card, panel, postcard or framed picture sitting on a lighter surface, and "
            f"do NOT shade or darken the corners. THE {c} IS COMPLETELY FLAT AND EVEN ACROSS THE WHOLE "
            f"IMAGE: exactly the same shade in the centre as at every edge and in all four corners. "
            f"NO vignette, NO radial shading, NO glow in the middle, NO darkening toward the edges and "
            f"NO lightening toward the middle. There is no surface - the {l} IS the entire image.")

NOWORDS = "There are no words anywhere in this drawing, no writing of any kind, and no numbers."
def WORDS(*w):
    if len(w) == 1:
        return f"The only word in the drawing is {w[0]}, and there is no other writing of any kind anywhere."
    return ("The only words in the drawing are " + ", ".join(w) +
            ", and there is no other writing of any kind anywhere.")

# docs/prompting.md 21: an object with no figure in the frame has nothing anchoring it.
SPARSE = ("EVERY OBJECT IS DRAWN FLAT AND SIMPLE, in the same naive storybook hand as the figures: plain "
          "flat blocks of colour inside wobbly black outlines. Objects must NOT be drawn realistically "
          "and must NOT be more detailed than the people - no engraving, no etching, no fine crosshatched "
          "metal texture, no photographic shading, no chrome, no gloss, no highlights, no perspective "
          "rendering. A microphone, a trophy, a calendar or a stage is drawn as a simple flat shape a "
          "child could copy. Keep the composition sparse and mostly empty. Do not add extra buildings, "
          "trees, hills, clouds, furniture, landscape or crowd detail that this scene has not asked for. "
          "Everything must sit well inside the frame with clear margins on all four sides, nothing "
          "touching or running off any edge.")

# ---- the cast, written out in full every time they appear ----
# Four named roles, one reserved colour each, CARRIED OVER FROM THE PREVIOUS
# VIDEO UNCHANGED - see the header. NO REAL NAME APPEARS IN ANY PROMPT: the
# subject and the professor are real named people, the trainee is a real person
# behind a pseudonym, and the coach gave one interview. The public-figure
# refusal fires inconsistently, so a clean opening run proves nothing - the
# rule is absolute.

# THE SINGER. The subject of this video. Was the WRITER in the previous one and
# keeps that colour. The only figure in the video who is not male, stated
# explicitly because the style block makes every figure male by default.
SINGER = ("one figure in a WARM OCHRE jacket who is a young woman - THIS ONE FIGURE IS FEMALE, with "
          "shoulder-length flat solid black hair framing the white circle head, and she is the only "
          "figure in the whole drawing who is not a young man")

# The company: whoever does the judging. Same colour as the previous video's
# president, because it is the same institutional role.
COMPANY = ("one figure in a SCARLET RED jacket, an older man with short flat solid black hair, standing "
           "square to the viewer with his arms straight down at his sides")

# The trainee from the previous video, named only in the closing callback.
TRAINEE = ("one figure in a DEEP INDIGO jacket, a young man with short flat solid black hair, standing "
           "square to the viewer with his arms straight down at his sides")

# The ordinary ending, also a callback. 'The guy working in merchandising.'
COACH = ("one figure in a GRASS GREEN jacket, a young man with short flat solid black hair, standing "
         "square to the viewer with his arms straight down at his sides")

# NO PROFESSOR FIGURE EXISTS ON PURPOSE. The Berklee academic quoted in the
# script is a real, named woman, and there was no honest way to draw her: the
# style block makes every figure male unless overridden, the only female
# override in the library is the subject's own reserved colour, and inventing a
# seventh reserved colour would have broken the byte-identical guarantee above.
# Her two windows are people-free instead - a lectern facing a row of empty
# dotted outlines - which is a better picture of her actual point ("most of the
# people I knew left music completely") than a figure of her would have been.

# ---- recurring motifs ----

def ROW(desc):
    return ("THE ROW: a single horizontal row of small figures standing shoulder to shoulder facing the "
            "viewer, evenly spaced across the middle of the frame, all exactly the same height, all "
            "standing on one straight horizontal black ground line that runs the full width of the "
            "frame. " + desc)

# The debut that does not arrive: an empty place in a line-up.
# WARNING - THIS MOTIF NEEDS A LIGHT BACKGROUND. Pearl aqua blue is pale by
# design, and on a mid or dark ground the dotted outline renders as near-white
# and effectively disappears. Measured by pixel sampling on the previous
# project, where four scenes had to be rebacked; see docs/prompting.md 28.
# Every scene using ABSENT here is on WARM CREAM, PALE DUSTY ROSE or GOLDEN
# YELLOW for that reason, and gen_scenes.py asserts it.
ABSENT = ("an upright figure-shaped outline drawn entirely with thin dotted broken PEARL AQUA BLUE "
          "lines and no colour fill at all, so it reads as a place rather than a person - no face "
          "drawn inside it, no eyes, no mouth and no hair, just the empty dotted outline of where a "
          "figure would stand")

GAP = ("a clean empty gap exactly one figure wide where a figure used to stand, completely empty with "
       "nothing drawn in it at all, not a shadow and not an outline")

GLOW = ("a single soft PEARL AQUA BLUE oval of light resting on the ground line, empty in the middle, "
        "marking the place where nobody is standing")

# ---- THE TWO WAVEFORMS: the central contrast of the whole video ----
# The argument is that one voice was rejected by a house style, not by a
# standard, so the two sounds have to be drawn as the SAME KIND OF OBJECT
# differing only in shape. Anything that made one look like equipment and the
# other like a drawing would smuggle in a verdict the script spends ten minutes
# refusing to reach.

# Her voice. Low and husky: tall, jagged, uneven.
WAVE_ROUGH = ("THE ROUGH WAVE: one single horizontal waveform drawn as a continuous jagged black line "
              "running left to right, with tall sharp uneven spikes of clearly different heights, some "
              "much taller than others, like a torn edge. It is one plain line only - no box around it, "
              "no axis, no grid, no numbers and no equipment of any kind")

# The house style. Clean and light: low, smooth, regular.
WAVE_CLEAN = ("THE CLEAN WAVE: one single horizontal waveform drawn as a continuous smooth black line "
              "running left to right, with small gentle rounded even bumps all exactly the same height, "
              "like a row of identical low hills. It is one plain line only - no box around it, no axis, "
              "no grid, no numbers and no equipment of any kind")

# What happened when she tried to become the clean wave. The script's hardest
# beat: the attempt to comply physically damaged the instrument.
WAVE_BROKEN = ("THE BROKEN WAVE: one single horizontal waveform drawn as a jagged black line running "
               "left to right, BROKEN CLEANLY IN HALF at the centre with an obvious empty gap where the "
               "line simply stops and then starts again, the two loose ends left hanging in the air. It "
               "is one plain line only - no box around it, no axis, no grid and no numbers")

# ---- THE FIT TEST, drawn as a shape sorter ----
# The whole essay in one object: a hole of a fixed shape, and something that
# cannot go through it. Nothing about the shape says which is better, which is
# exactly the point the script keeps making about the rule not being evil.
def SORTER(desc):
    return ("THE SORTER: one large upright flat panel of SAND BEIGE with wobbly black outlines, standing "
            "on the ground line, with a single clean ROUND hole cut right through the middle of it, the "
            "hole drawn as a plain circle of the background colour showing through. " + desc)

# The shape that will not pass. Deliberately not ugly - just not round.
# Both shapes are pinned to FREE colours. Left unspecified, the model reached
# for the cast palette - frame 25 came back with the disc in SCARLET RED, which
# is the company's reserved colour. Harmless in a frame with no company figure
# in it, but frames 48 and 60 put the sorter and the company man together, and
# a red disc there would read as a second instance of him. Pinned rather than
# rerolled: the rule should not depend on the model's restraint.
STARSHAPE = ("one flat irregular many-pointed star shape in DUSTY LAVENDER with wobbly black outlines "
             "and clearly jagged uneven points of different lengths, plainly too wide and too spiky to "
             "pass through a round hole. It is NOT red, NOT scarlet, NOT ochre, NOT green and NOT "
             "indigo")

ROUNDSHAPE = ("one plain flat circular disc in SOFT KHAKI with wobbly black outlines, sized to pass "
              "cleanly through a round hole. It is NOT red, NOT scarlet, NOT ochre, NOT green and NOT "
              "indigo")

# ---- objects ----

MIC1 = ("one single small black microphone on a thin straight black stand, drawn as a plain flat shape "
        "with a simple rounded head and no texture of any kind")

# The World Cup stadium. Drawn as a bowl, because a stadium drawn with detail
# stops matching the rest of the set instantly.
STADIUM = ("THE BOWL: one very wide shallow open oval drawn flat with wobbly black outlines, seen from "
           "slightly above so it reads as the rim of an enormous stadium, its inner band filled with "
           "many tiny plain dots standing in for a crowd, with no seats drawn individually, no roof, no "
           "floodlights, no flags and no writing anywhere")

TROPHY = ("a small plain CHARCOAL GRAPHITE GREY trophy cup drawn as a simple flat rounded bowl on a "
          "short stem and a square base, with wobbly black outlines and no detail on it at all")

# The award statuette, kept deliberately generic - no real award is depicted or
# named anywhere, and it must not resemble a specific trophy design.
# Deliberately WARM CREAM, not ochre: ochre is the singer's reserved colour and
# each reserved colour must appear exactly once, on the figure named as wearing
# it. An ochre award would read as a second instance of her.
STATUE = ("one small plain featureless upright standing figurine drawn flat as a simple smooth WARM "
          "CREAM column on a small square base, with wobbly black outlines, no face, no arms and no "
          "detail of any kind on it")

STAGE = ("a low wide flat WARM CREAM platform with wobbly black outlines, drawn as one plain simple "
         "slab with no steps, no railings and no equipment standing on it")

DOOR = ("one plain upright WARM CREAM rectangular doorway with wobbly black outlines standing on the "
        "ground line, drawn as a simple flat opening with no door panel, no handle and no frame detail")

# The merchandising job: the calmest object in the set. Callback motif.
BOX = ("one plain closed SAND BEIGE cardboard box drawn flat as a simple rectangle with wobbly black "
       "outlines and two short straight black lines across the top for the seam, with no labels, no "
       "symbols and no writing on it")

CLOCK = ("a plain round WARM CREAM clock face with wobbly black outlines and two straight black hands, "
         "with no numbers anywhere on the dial and no markings around its edge")

CAL = ("a large plain CHARCOAL GRAPHITE GREY calendar block drawn as a simple flat rectangle with "
       "wobbly black outlines, divided by thin black lines into seven columns and five rows of small "
       "empty cells, with no numbers and no writing in any cell")

# 'First one in to turn the lights on.' A practice-room lamp, aqua because it
# marks the empty room rather than a person.
LAMP = ("one small plain PEARL AQUA BLUE ceiling lamp drawn flat as a simple shallow inverted bowl "
        "hanging from the top edge of the frame on one thin straight black line, with no bulb drawn and "
        "no light rays coming off it")

# Company paperwork, as distinct from anything handwritten.
DOC = ("a tall upright rectangular sheet of CHARCOAL GRAPHITE GREY paper with wobbly black outlines, its "
       "surface covered in short horizontal darker grey ruled lines standing in for text, with no "
       "readable writing on it anywhere")

# The lectern, for the academic. Never has a figure behind it in this project.
LECTERN = ("a plain narrow WARM CREAM lectern drawn as one simple flat upright block with a small "
           "sloped top, with wobbly black outlines and no detail on it at all")

# Songwriting. Notes are a graphic layer, not writing - same standing as the
# question mark and the chart bar.
NOTES = ("three plain solid black musical notes of the same size floating side by side, each drawn flat "
         "as a filled oval with one short straight stem, with no stave, no clef, no lines behind them "
         "and no other markings")

# The screen the cartoon arrives on.
SCREEN = ("one plain wide CHARCOAL GRAPHITE GREY rectangle with wobbly black outlines standing upright on "
          "two short straight black legs, its face completely blank and empty with nothing drawn on it "
          "at all, no picture, no image and no writing")

def BUBBLE(inside):
    return ("one large plain WARM CREAM speech bubble with wobbly black outlines and a short pointed "
            "tail, " + inside)

SLAB = ("one large plain CHARCOAL GRAPHITE GREY rectangle with wobbly black outlines, hanging in the "
        "upper part of the frame and suspended from the top edge by two thin straight black lines")

# The doubt. A graphic element, not writing - see the six-question-marks
# precedent in docs/prompting.md.
QMARK = ("one single large flat black question mark shape, drawn with the same wobbly outline as "
         "everything else, floating on its own with nothing touching it")

# The venture-fund logic and the chart beats: many short bars, one tall one.
# KEEP ANY COUNTED GROUP AT OR BELOW SIX. The narration says 'eight weeks' and
# 'twelve years' aloud, but those numbers are NEVER drawn as countable objects -
# above six the model reliably miscounts (docs/prompting.md 23), which would
# turn a cosmetic slip into a factual error.
def BARS(desc):
    return ("a plain bar chart drawn flat: a row of upright rectangular bars standing side by side on "
            "one straight horizontal black base line, each bar a flat block of colour with wobbly black "
            "outlines, with no axis labels, no numbers and no writing anywhere. " + desc)

# The gate she aged out of. A limit, drawn rather than counted.
ARCH = ("one plain flat archway drawn as two upright SAND BEIGE posts joined by a single curved SAND "
        "BEIGE beam across the top, with wobbly black outlines and open space underneath, low enough "
        "that a standing figure could not pass under it without stooping")

CRACK = ("a single jagged black crack line, like a crack in a plaster wall, running from the top edge of "
         "the frame all the way down to the bottom edge, with sharp angular turns and no curves")

# 'Songs that never found the right home.'
HOUSE = ("one small plain flat house shape drawn as a SAND BEIGE rectangle topped by a triangular roof, "
         "both with wobbly black outlines, with one small square window and no door and no other detail")
