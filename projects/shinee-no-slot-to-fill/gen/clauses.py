# -*- coding: utf-8 -*-
# Reusable clause constants for the shinee-no-slot-to-fill scene doc.
# Written once, reused verbatim, so repeated wording is byte-identical.
#
# The shared block below (FIG through SPARSE) is copied BYTE-IDENTICALLY from
# projects/shinee-always-five, projects/shinee-five-every-year and
# projects/ejae-the-fit-test, and gen_scenes.py asserts that equality rather
# than trusting this comment.
#
# THE CAST COLOURS ARE DELIBERATELY UNCHANGED FROM THE TWO EARLIER SHINee
# PROJECTS. Same four men, same absent fifth, third pass at the subject on a
# different spine. A viewer who saw either earlier video reads this row without
# being told who is who. Changing them would be a silent continuity break that
# no audit could catch.
#
# The cast and motif section below is likewise copied verbatim, INCLUDING
# MICSTAND and ROSE, which the previous project introduced for the February
# 2018 dome staging. This video is built around that staging, so the two
# projects must draw it identically or the shared image stops being shared.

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
MOTHER = ("one figure in a plain WARM GREY coat who is an older woman - THIS ONE FIGURE IS FEMALE, with "
          "shoulder-length flat solid black hair framing the white circle head, and she is the only "
          "figure in the whole drawing who is not a young man")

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

LETTER = ("an upright rectangular sheet of WARM CREAM paper with wobbly black outlines, its surface "
          "covered in short wavy black squiggle lines standing in for handwritten text. THE SQUIGGLES "
          "ARE PURE ABSTRACT WAVY MARKS AND NOT LETTERS: there must be no readable writing on it "
          "anywhere, no real words in any language, no alphabet, and absolutely NO Lorem ipsum and no "
          "Latin or English placeholder text of any kind. If a mark could be read as a letter or a "
          "word, it is wrong - draw a plain wavy line instead")

DOC = ("a tall upright rectangular sheet of CHARCOAL GRAPHITE GREY paper with wobbly black outlines, its "
       "surface covered in short horizontal darker grey ruled lines standing in for text, with no "
       "readable writing on it anywhere")

MICS = ("a cluster of five small black microphones on thin straight black stalks, all pointing toward "
        "the figure from the right-hand side of the frame, with no hands and no arms holding them")

MIC1 = ("one single small black microphone on a thin straight black stand, drawn as a plain flat shape "
        "with a simple rounded head and no texture of any kind")

TROPHY = ("a small plain CHARCOAL GRAPHITE GREY trophy cup drawn as a simple flat rounded bowl on a "
          "short stem and a square base, with wobbly black outlines and no detail on it at all")

def BUBBLE(inside):
    return ("one large plain WARM CREAM speech bubble with wobbly black outlines and a short pointed "
            "tail, " + inside)

CAL = ("a large plain CHARCOAL GRAPHITE GREY calendar block drawn as a simple flat rectangle with "
       "wobbly black outlines, divided by thin black lines into seven columns and five rows of small "
       "empty cells, with no numbers and no writing in any cell")

STAGE = ("a low wide flat WARM CREAM platform with wobbly black outlines, drawn as one plain simple "
         "slab with no steps, no railings and no equipment standing on it")

LIGHTSTICK = ("a short plain WARM CREAM stick standing upright with one small rounded PEARL AQUA BLUE "
              "lamp on top of it, drawn as two simple flat shapes with wobbly black outlines")

CRACK = ("a single jagged black crack line, like a crack in a plaster wall, running from the top edge of "
         "the frame all the way down to the bottom edge, with sharp angular turns and no curves")

SLAB = ("one large plain CHARCOAL GRAPHITE GREY rectangle with wobbly black outlines, hanging in the "
        "upper part of the frame and suspended from the top edge by two thin straight black lines")

# ---- motifs new to this project ----
# The empty fifth microphone stand is this video's central image, and it is the
# one the earlier project did not have: a published first-hand account of Tokyo
# Dome describes Jonghyun's stand left standing in the centre with a rose on it
# and a spotlight on it. The rose is DUSTY LAVENDER and not red, because scarlet
# red is a reserved cast colour and a red flower beside the scarlet figure would
# read as his (docs/prompting.md 31 - pin the object's colour too).

MICSTAND = ("a tall thin straight black vertical microphone stand standing on a small flat black "
            "round base, with one small rounded black microphone head on top of it, drawn as a few "
            "plain flat shapes with no texture and no detail")

ROSE = ("one small flat DUSTY LAVENDER rose drawn as a simple round flower of five rounded petals "
        "with wobbly black outlines and no detail inside it. It is NOT red, NOT scarlet, NOT crimson, "
        "NOT ochre, NOT green and NOT indigo")

NOTE3 = ("three small solid black musical notes, each drawn as one filled oval with one short straight "
         "stem, floating in a loose rising diagonal line with clear space between them")

# ---- motifs new to this project ----
# This video's argument is structural: the industry builds POSITIONS, and a
# position is a shape that outlives whoever stands in it. So the position needs
# to be a drawable object in its own right, separate from any figure - an empty
# marked-out place on the ground that looks exactly the same whether or not
# somebody is in it. That is what SLOT is for, and it is deliberately NOT the
# same object as the absent fifth member's dotted aqua outline: a slot is a
# plain black rectangle the industry drew, and the dotted aqua outline is a
# person-shaped absence. The whole thesis is that those two things are not the
# same, so they must never be drawn the same.

SLOT = ("one upright rectangular outline drawn with a thin plain unbroken black line and no colour fill "
        "inside it at all, standing on the ground line and about the height and width of a standing "
        "figure, so it reads as a marked-out empty position on the ground rather than as a person. It "
        "is a plain rectangle: it is NOT figure-shaped, it has NO head, NO face, NO arms and NO legs, "
        "and its outline is one CONTINUOUS SOLID black line and never dotted, dashed or broken")

def SLOTROW(desc):
    return ("THE SLOT ROW: a single horizontal row of identical upright rectangular outlines, each drawn "
            "with a thin plain unbroken SOLID black line and no colour fill inside it, evenly spaced "
            "across the middle of the frame, all exactly the same size, all standing on one straight "
            "horizontal black ground line that runs the full width of the frame. Each rectangle is "
            "about the height and width of a standing figure. They are plain rectangles and NOT "
            "figure-shaped, with no heads, no faces, no arms and no legs, and none of their outlines is "
            "dotted, dashed or broken. " + desc)

PEN = ("one small slim black pen drawn as a plain flat narrow tapering shape with wobbly black outlines "
       "and no detail on it at all, lying at a slight diagonal")

STAFF = ("a set of exactly FIVE thin straight horizontal black lines stacked evenly one above another "
         "like a short piece of ruled music paper, spanning a little less than half the width of the "
         "frame, with three small solid black musical notes sitting on the lines, each drawn as one "
         "filled oval with one short straight stem")

DISC = ("one flat WARM CREAM circle with wobbly black outlines and one small plain circular hole at its "
        "exact centre, drawn as a simple flat record with no grooves, no rings, no texture and no "
        "writing on it anywhere")

def PHONEROW(desc):
    return ("a single horizontal row of small figures standing shoulder to shoulder facing the viewer, "
            "evenly spaced across the lower half of the frame, all exactly the same height, all standing "
            "on one straight horizontal black ground line. EVERY ONE of them has both sleeves bent "
            "upward above its head, and each pair of mitten hands holds up one small upright WARM CREAM "
            "rectangle with wobbly black outlines, with one small rounded PEARL AQUA BLUE lamp shape on "
            "top of it. " + desc)

DOOR = ("one tall upright plain WARM CREAM door drawn as a simple flat rectangle with wobbly black "
        "outlines, standing closed and flush on the ground line, with one small solid black circle for "
        "a handle near its right edge and two thin straight horizontal black lines across it as panels. "
        "It is completely shut, there is no gap at its edge and nothing can be seen past it")

FRAME = ("one upright rectangular WARM CREAM picture frame drawn as a plain flat rectangle with a "
         "second thin black rectangle inside it as the mount, standing upright on a small flat black "
         "easel base. The whole inner area is completely blank and empty: nothing is drawn inside it, "
         "no portrait, no face, no figure and no writing of any kind")

LID = ("one long plain flat WARM CREAM slab with wobbly black outlines, lying flat and level like a lid "
       "laid over an opening, drawn as one simple rectangle seen almost edge-on")
