# -*- coding: utf-8 -*-
# Reusable clause constants for the minho-shop-window scene doc.
#
# SHARED BLOCK, BYTE-IDENTICAL. FIG, FREE, NOWORDS, SPARSE and FB are spliced in
# from projects/minho-the-long-way-around, the Minho-led precedent.
# gen_scenes.py re-extracts each and asserts equality.
#
# MINHO IS SCARLET RED, INHERITED DELIBERATELY. That project re-cast him from
# the ensemble palettes and said why: scarlet is on-theme for "Flaming
# Charisma". This video leans on that nickname harder than any before it, so
# the choice is reused rather than reopened. No other member is named anywhere
# in this script, so none of the ensemble reservations apply and none are made.
#
# RES() AND NOCAST() ARE NOT INHERITED. The sibling's versions hardcode its
# five-member cast - Taemin, Jonghyun, Key, Onew - none of whom appear here.
# Copying them forward is how a project ends up reserving colours nobody in it
# wears. They are rewritten below as functions of THIS cast and the audit checks
# them against it.
#
# WHAT IS BANNED, two projects:
#   minho-the-long-way-around  owns the solo-timeline argument and its objects.
#   shinee-grief-audit (yesterday)  owns VIEWFINDER - four disconnected corner
#       brackets marking a space a figure is inside or outside of. This video
#       also puts a figure in a frame, so the two must not converge: the window
#       here is a COMPLETE rectangle with a sill, it is looked INTO rather than
#       scored against, and the argument is about what ACCUMULATES inside it.
#       VIEWFINDER, FRAME_FIXED, INSIDE and OUTSIDE are undefined, and the audit
#       proves the window is never drawn as separate corner marks.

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

FREE = ("dusty lavender, warm grey, warm cream, sand beige, oatmeal, pale stone, soft khaki")

NOWORDS = "There are no words anywhere in this drawing, no writing of any kind, and no numbers."
def WORDS(*w):
    if len(w) == 1:
        return f"The only word in the drawing is {w[0]}, and there is no other writing of any kind anywhere."
    return ("The only words in the drawing are " + ", ".join(w) +
            ", and there is no other writing of any kind anywhere.")

SPARSE = ("EVERY OBJECT IS DRAWN FLAT AND SIMPLE, in the same naive storybook hand as the figures: plain "
          "flat blocks of colour inside wobbly black outlines. Objects must NOT be drawn realistically "
          "and must NOT be more detailed than the people - no engraving, no etching, no fine crosshatched "
          "metal texture, no photographic shading, no chrome, no gloss, no highlights, no perspective "
          "rendering. A microphone, a trophy, a calendar or a stage is drawn as a simple flat shape a "
          "child could copy. Keep the composition sparse and mostly empty. Do not add extra buildings, "
          "trees, hills, clouds, furniture, landscape or crowd detail that this scene has not asked for. "
          "Everything must sit well inside the frame with clear margins on all four sides, nothing "
          "touching or running off any edge.")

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

# ---- the cast ----

RESERVED_NAMES = ['SCARLET RED', 'BURNT ORANGE', 'CHARCOAL GRAPHITE GREY']
GARMENT_COLOURS = ['SCARLET RED']
FLAME_COLOUR = 'BURNT ORANGE'
COMPANY_COLOUR = 'CHARCOAL GRAPHITE GREY'

NEAR = ("red, scarlet, crimson, cherry, burgundy, maroon, pink, rose, "
        "orange, burnt orange, amber, rust, terracotta, coral, "
        "grey, charcoal, graphite, silver, slate, gunmetal")

def RES():
    return (f"RESERVED COLOURS, do not break these: SCARLET RED belongs ONLY to the one figure this "
            f"scene explicitly names as wearing it, and to nothing else in the frame. "
            f"{FLAME_COLOUR} belongs ONLY to the flame shape and is NEVER a garment, never a jacket, "
            f"never trousers and never shoes. {COMPANY_COLOUR} belongs ONLY to the company building "
            f"and its paperwork and is NEVER a jacket colour. "
            f"No crowd or background figure may wear scarlet red, {FLAME_COLOUR.lower()} or "
            f"{COMPANY_COLOUR.lower()} - they wear ONLY colours from this CLOSED list and nothing "
            f"else at all: {FREE}. That list is EXHAUSTIVE - if a colour is not on it, do not put it "
            f"on a figure. In particular no figure other than the one this scene names may be {NEAR}. "
            f"A crowd should be visibly varied across the allowed list rather than all one colour. "
            f"This applies to EVERY GARMENT, not just jackets: the CLOSED list governs an unnamed "
            f"figure's JACKET, its TROUSERS and its SHOES alike. Trousers are the usual place this "
            f"slips - no figure may be given {NEAR} TROUSERS. "
            f"THE NAMED FIGURE'S TROUSERS ARE THE SINGLE MOST COMMON MISTAKE, so read this twice: the "
            f"figure named as wearing SCARLET RED wears it ON HIS JACKET ONLY. His TROUSERS and SHOES "
            f"must be picked from this CLOSED list and nothing else at all: {FREE}. They are never a "
            f"darker or lighter shade of scarlet, and never {FLAME_COLOUR.lower()}.")

def NOCAST():
    return (f"This scene contains NO named cast member, so not one figure in it may wear scarlet red, "
            f"{FLAME_COLOUR.lower()} or {COMPANY_COLOUR.lower()} on any garment - not on a jacket, not "
            f"on trousers, not on shoes. Every figure wears ONLY colours from this CLOSED list and "
            f"nothing else at all: {FREE}. That list is EXHAUSTIVE - if a colour is not on it, do not "
            f"put it on a figure. The group should be visibly varied across the allowed list rather "
            f"than all one colour. {FLAME_COLOUR} stays reserved for the flame shape and "
            f"{COMPANY_COLOUR} for the company building, and neither is ever a garment colour.")

MINHO = ("one figure in a SCARLET RED jacket, a young man with short flat solid black hair, standing "
         "square to the viewer with his arms straight down at his sides")

# ---- the device, new to this project ----
#
# THE SHOP WINDOW. The script's own metaphor: a group's visual is the window a
# passer-by sees from the street, and the question is whether there is any
# reason to walk in. So the device is a window, and the argument is what
# ACCUMULATES inside it over nineteen years.
#
#   Early frames: the window holds the figure and nothing else.
#   Late frames:  the window holds the figure AND three objects he put there -
#                 a sheet of lyrics, a blank screen for the acting, and the
#                 flame that stands for the nickname.
#
# gen_scenes.py asserts the count only ever goes UP across the video, and that
# the full set of three appears only after the turn. That ordering IS the
# argument; a frame with all three early would say the opposite.
#
# IT IS DELIBERATELY NOT YESTERDAY'S VIEWFINDER. That was four disconnected
# corner brackets and a figure scored by being inside or outside them. This is
# a complete rectangle with a sill that you look INTO. The audit forbids the
# window ever being drawn as separate corner marks.

WINDOW = ("one large upright rectangular shop window drawn as a COMPLETE unbroken rectangle with "
          "wobbly black outlines and one low straight horizontal sill across its base. Its four sides "
          "are joined all the way round into a single closed shape: it is NOT four separate corner "
          "marks, NOT a set of brackets and NOT a broken outline. The opening inside it is clear and "
          "empty, with no glass, no reflection, no panes and no bars drawn across it")

WINDOW_FIXED = ("THE WINDOW IS THE SAME OBJECT EVERY TIME: always one complete closed rectangle, "
                "always with the low sill across its base, always drawn the same size relative to the "
                "figures, and never redrawn as a picture frame, a doorway, a screen or a television.")

SHEET = ("one upright rectangular sheet of WARM CREAM paper with wobbly black outlines, its surface "
         "covered in short wavy black squiggle lines standing in for handwriting. THE SQUIGGLES ARE "
         "PURE ABSTRACT WAVY MARKS AND NOT LETTERS: no readable writing anywhere, no real words in any "
         "language, no alphabet and no placeholder text of any kind")

SCREEN = ("one plain flat rectangular screen standing upright on a short straight stand, drawn with "
          "wobbly black outlines, its face completely blank with nothing shown on it at all")

FLAME = ("one simple flat BURNT ORANGE flame shape, drawn as a single rounded teardrop form with a "
         "wavy pointed tip and wobbly black outlines, with no inner detail and no smoke")

BUILDING = ("one single flat rectangular CHARCOAL GRAPHITE GREY building shape with a flat roofline and "
            "a small plain rectangular doorway cut into the front, drawn with wobbly black outlines and "
            "no windows, no sign and no writing anywhere on it")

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
