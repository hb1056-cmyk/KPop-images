# -*- coding: utf-8 -*-
# Reusable clause constants for the shinee-grief-audit scene doc.
#
# SHARED BLOCK, BYTE-IDENTICAL. FIG through the recurring motifs are spliced in
# from projects/shinee-no-slot-to-fill, the family's source for this palette.
# gen_scenes.py re-extracts each one and asserts equality rather than trusting
# this comment.
#
# THE CAST COLOURS ARE UNCHANGED, for the fifth SHINee project running: the
# leader DEEP INDIGO, the one who speaks SCARLET RED, the one who visits GRASS
# GREEN, the youngest WARM OCHRE, the absent fifth PEARL AQUA BLUE and never a
# garment, the industry CHARCOAL GRAPHITE GREY. This video names all four
# individually and contrasts them, so the established colours do more work here
# than usual - a viewer who saw any earlier video already knows who is who.
#
# WHAT IS BANNED, and there are three projects to stay clear of:
#
#   shinee-always-five  owns MICSTAND + ROSE, the empty fifth stand with the
#       rose on it, which was its central image. It also owns TROPHY, CAL,
#       CRACK, SLAB and MOTHER.
#   shinee-no-slot-to-fill  owns SLOT and SLOTROW, the position drawn as an
#       object the industry ruled onto the ground.
#   shinee-tribute-came-last  owns SEQ, the three-part row whose mark position
#       carried its argument.
#
# None of those is defined here, so a scene reaching for one raises NameError at
# build time, and the audit proves each absent as a constant AND unreferenced.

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

SPEAKER = ("one figure in a SCARLET RED jacket, a young man with short flat solid black hair, standing "
           "square to the viewer with his arms straight down at his sides")
LEADER  = ("one figure in a DEEP INDIGO jacket, a young man with short flat solid black hair, standing "
           "square to the viewer with his arms straight down at his sides")
VISITOR = ("one figure in a GRASS GREEN jacket, a young man with short flat solid black hair, standing "
           "square to the viewer with his arms straight down at his sides")
YOUNGEST = ("one figure in a WARM OCHRE jacket, a young man with short flat solid black hair, standing "
            "square to the viewer with his arms straight down at his sides")

# The only figure in this video who is not male, stated explicitly because the
# style block makes every figure male by default.
# ---- recurring motifs ----

def ROW(desc):
    return ("THE ROW: a single horizontal row of small figures standing shoulder to shoulder facing the "
            "viewer, evenly spaced across the middle of the frame, all exactly the same height, all "
            "standing on one straight horizontal black ground line that runs the full width of the "
            "frame. " + desc)

# The fifth member is never drawn as a solid figure anywhere in this video.
ABSENT = ("an upright figure-shaped outline drawn entirely with thin dotted broken PEARL AQUA BLUE "
          "lines and no colour fill at all, so it reads as a place rather than a person - no face "
          "drawn inside it, no eyes, no mouth and no hair, just the empty dotted outline of where a "
          "figure would stand")

GAP = ("a clean empty gap exactly one figure wide where a figure used to stand, completely empty with "
       "nothing drawn in it at all, not a shadow and not an outline")

GLOW = ("a single soft PEARL AQUA BLUE oval of light resting on the ground line, empty in the middle, "
        "marking the place where nobody is standing")

DOC = ("a tall upright rectangular sheet of CHARCOAL GRAPHITE GREY paper with wobbly black outlines, its "
       "surface covered in short horizontal darker grey ruled lines standing in for text, with no "
       "readable writing on it anywhere")

MICS = ("a cluster of five small black microphones on thin straight black stalks, all pointing toward "
        "the figure from the right-hand side of the frame, with no hands and no arms holding them")

MIC1 = ("one single small black microphone on a thin straight black stand, drawn as a plain flat shape "
        "with a simple rounded head and no texture of any kind")

def BUBBLE(inside):
    return ("one large plain WARM CREAM speech bubble with wobbly black outlines and a short pointed "
            "tail, " + inside)

STAGE = ("a low wide flat WARM CREAM platform with wobbly black outlines, drawn as one plain simple "
         "slab with no steps, no railings and no equipment standing on it")

LIGHTSTICK = ("a short plain WARM CREAM stick standing upright with one small rounded PEARL AQUA BLUE "
              "lamp on top of it, drawn as two simple flat shapes with wobbly black outlines")

MIC1 = ("one single small black microphone on a thin straight black stand, drawn as a plain flat shape "
        "with a simple rounded head and no texture of any kind")

def BUBBLE(inside):
    return ("one large plain WARM CREAM speech bubble with wobbly black outlines and a short pointed "
            "tail, " + inside)

# ---- motifs new to this project ----
#
# THE VIEWFINDER. This video argues that the audience graded four people's
# grief, and that the grade could only ever score what was pointed at a camera.
# So the device is a camera's framing guide: four corner brackets marking out a
# rectangle, with nothing drawn between them.
#
#   A figure INSIDE the brackets is being scored.
#   A figure OUTSIDE them is grieving where the grade cannot reach.
#
# The whole argument is that the frame is too small for four people. It never
# contains all of them, and gen_scenes.py refuses to build if it ever does.
# The audit also requires frames that show one figure inside AND another
# outside at the same time, because otherwise the contrast is asserted in the
# doc and never actually drawn.

VIEWFINDER = ("four small solid black right-angle corner brackets arranged at the four corners of an "
              "invisible upright rectangle, like the framing marks in a camera viewfinder. The four "
              "brackets are the only thing drawn: there is NO continuous line joining them, no border, "
              "no box and no outline, and nothing at all is drawn in the space between them")

FRAME_FIXED = ("THE FOUR CORNER BRACKETS ARE THE SAME FOUR MARKS EVERY TIME: always exactly four, "
               "always right angles, always at the corners of one upright rectangle, and never joined "
               "up into a complete box or redrawn as a picture frame, a screen or a window.")

def INSIDE(who):
    return (f"Standing INSIDE the four corner brackets, in the middle of the space they mark out, is "
            f"{who}")

def OUTSIDE(who):
    return (f"Standing well OUTSIDE the four corner brackets, clear of them with plain background "
            f"between him and the nearest bracket, is {who}")

# ---- one object for each of the four responses ----
#
# The one who speaks gets a bubble full of marks. The leader gets the same
# bubble with nothing in it and a broken outline - the thing he said he could
# not produce. It is deliberately BLACK and not pearl aqua: in this family a
# dotted aqua outline is the absent fifth member, and nothing here may be
# mistaken for him.

SQUIGGLE = ("short wavy black squiggle lines filling it, standing in for speech. THE SQUIGGLES ARE "
            "PURE ABSTRACT WAVY MARKS AND NOT LETTERS: no readable writing, no real words in any "
            "language, no alphabet, and absolutely no placeholder text of any kind")

EMPTYBUBBLE = ("one large plain speech bubble with a short pointed tail, drawn with a THIN BROKEN "
               "BLACK DOTTED outline and no colour fill at all, completely empty inside with nothing "
               "drawn in it. Its outline is BLACK and dotted, never aqua, never blue and never any "
               "colour at all")

WINDKEY = ("one small simple flat black wind-up key shape, drawn as a short straight stem with a plain "
           "oval loop at its top, like the key on the back of a clockwork toy, with no teeth, no "
           "detail and no texture")

def ROWOF(word, extra=""):
    return (f"a single horizontal row of {word} small plain figures standing shoulder to shoulder "
            f"facing the viewer, evenly spaced, all exactly the same height, all standing on one "
            f"straight horizontal black ground line that runs the full width of the frame{extra}")

COUNT_NEIGHBOURS = {
    "one": ("none", "two"), "two": ("one", "three"), "three": ("two", "four"),
    "four": ("three", "five"), "five": ("four", "six"), "six": ("five", "seven"),
}

def COUNTED(word, thing):
    lo, hi = COUNT_NEIGHBOURS[word]
    return f"Count them carefully: {word} {thing}, not {lo} and not {hi}."

PLAQUE = ("one small plain flat upright rectangular WARM CREAM plaque with wobbly black outlines, "
          "completely blank with nothing drawn on it and no writing on it anywhere")
