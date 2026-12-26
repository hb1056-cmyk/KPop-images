# -*- coding: utf-8 -*-
# Reusable clause constants for the bts-leaving-safe scene doc.
#
# FIG, SPARSE, FB(), NOWORDS and WORDS() below are copied BYTE-IDENTICALLY
# from the shared Style 3 library (verified against shinee-home-base,
# onew-longest-way-back and shinee-songs-keep-coming-back by
# gen_scenes.py) - they describe how figures and objects are drawn and
# carry no cast-specific content, so they hold across any Style 3 project
# regardless of subject.
#
# RES()/NOCAST() are NOT copied from the inherited boilerplate. The
# shinee-home-base version of these two clauses hardcodes "SCARLET RED" and
# "GRASS GREEN" even though that project's actual cast wears CORAL RED and
# OLIVE GREEN - a drift from an earlier sibling that was never caught because
# FB() is parameterised and RES/NOCAST were not. Writing them as functions of
# this project's own RESERVED colour list (the same pattern FB() already
# uses) fixes that class of bug rather than carrying it forward a sixth time.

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
# Chosen to sit well clear of all five BTS cast colours (deep indigo, coral
# red, olive green, warm ochre, deep plum) and of charcoal graphite grey -
# no reds/corals, no purples, no saturated greens, no dark blues.
FREE = ("warm grey, warm cream, sand beige, oatmeal, pale stone, soft khaki, pale sky blue")

RESERVED = [
    ("DEEP INDIGO",),
    ("CORAL RED",),
    ("OLIVE GREEN",),
    ("WARM OCHRE",),
    ("DEEP PLUM",),
]
RESERVED_NAMES = [c[0] for c in RESERVED]
RESERVED_LOWER = [c[0].lower() for c in RESERVED]

def RES():
    names = ", ".join(RESERVED_NAMES[:-1]) + f" and {RESERVED_NAMES[-1]}"
    per_colour = "; ".join(
        f"{c} belongs ONLY to the figure this scene explicitly names as wearing it"
        for c in RESERVED_NAMES
    )
    lower_list = ", ".join(RESERVED_LOWER)
    ban_words = ("red, scarlet, crimson, orange, gold, ochre, MUSTARD, YELLOW of any kind, amber, "
                 "purple, plum, lilac, magenta, green, teal, aqua, turquoise or indigo")
    return (f"RESERVED COLOURS, do not break these: {per_colour}; CHARCOAL GRAPHITE GREY belongs ONLY "
            f"to broadcast equipment, company paperwork, contracts, calendars, schedules, tickets and "
            f"stock charts and is NEVER a jacket colour. No crowd or background figure may wear "
            f"{lower_list} - they wear ONLY colours from this CLOSED list and nothing else at all: "
            f"{FREE}. That list is EXHAUSTIVE - if a colour is not on it, do not put it on a figure. "
            f"In particular no figure other than the one this scene names may be {ban_words}. A crowd "
            f"should be visibly varied across the allowed list rather than all one colour. This applies "
            f"to EVERY GARMENT, not just jackets: the CLOSED list above governs an unnamed figure's "
            f"JACKET, its TROUSERS and its SHOES alike, and all three must be colours from that list. "
            f"Trousers are the usual place this slips - no figure may be given red, orange, ochre, "
            f"plum, purple, lilac, aqua or green TROUSERS. No crowd or background figure may have a "
            f"reserved colour on its jacket, on its trousers or on its shoes. THIS ALSO BINDS THE NAMED "
            f"FIGURES: a figure named as wearing one reserved colour must NEVER wear a DIFFERENT "
            f"reserved colour on any other garment - its trousers and shoes must be a free colour. Each "
            f"reserved colour appears EXACTLY ONCE in the frame, on the one figure named as wearing it, "
            f"and nowhere else at all. ONE EXPLICIT EXCEPTION: a plain horizontal or vertical CHART BAR "
            f"or RULE is a graphic element and not clothing, so where this scene names such a bar in a "
            f"reserved colour, draw it in that colour as asked. The reservation governs what people WEAR.")

def NOCAST():
    lower_list = ", ".join(RESERVED_LOWER)
    return (f"This scene contains NO named cast member, so not one figure in it may wear {lower_list} "
            f"on any garment - not on a jacket, not on trousers, not on shoes. Every figure wears ONLY "
            f"colours from this CLOSED list and nothing else at all: {FREE}. That list is EXHAUSTIVE - "
            f"if a colour is not on it, do not put it on a figure. The group should be visibly varied "
            f"across the allowed list rather than all one colour. CHARCOAL GRAPHITE GREY stays reserved "
            f"for broadcast equipment, paperwork, contracts, calendars, schedules, tickets and stock "
            f"charts and is never a jacket colour.")

def FB(colour):
    """Full-bleed clause. docs/prompting.md 13: naming the specific colour is what
    makes it hold. The forbidden-border list must NOT name a colour - a hardcoded
    "cream" would be self-contradictory on a cream ground."""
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

RM = ("one figure in a DEEP INDIGO jacket, a young man with short flat solid black hair, standing "
      "square to the viewer with his arms straight down at his sides")
JIN = ("one figure in a CORAL RED jacket, a young man with short flat solid black hair, standing "
       "square to the viewer with his arms straight down at his sides")
SUGA = ("one figure in an OLIVE GREEN jacket, a young man with short flat solid black hair, standing "
        "square to the viewer with his arms straight down at his sides")
HOPE = ("one figure in a WARM OCHRE jacket, a young man with short flat solid black hair, standing "
        "square to the viewer with his arms straight down at his sides")
JUNGKOOK = ("one figure in a DEEP PLUM jacket, a young man with short flat solid black hair, standing "
            "square to the viewer with his arms straight down at his sides")

# ---- recurring objects ----

def ROW(desc):
    return ("THE ROW: a single horizontal row of small figures standing shoulder to shoulder facing the "
            "viewer, evenly spaced across the middle of the frame, all exactly the same height, all "
            "standing on one straight horizontal black ground line that runs the full width of the "
            "frame. " + desc)

TABLE = ("a single wide flat WARM CREAM oval tabletop seen from a slightly raised angle, with wobbly "
         "black outlines and no legs visible, no plates, no cups, no food drawn on it, resting at the "
         "bottom of the frame")

def BUBBLE(inside):
    return ("one large plain WARM CREAM speech bubble with wobbly black outlines and a short pointed "
            "tail, " + inside)

CHART = ("one simple flat bar chart on a plain upright black axis line, made of a small number of "
         "thin vertical CHARCOAL GRAPHITE GREY bars side by side with wobbly black outlines and flat "
         "colour, no numbers and no labels of any kind")

CAGE = ("one upright rectangular cage shape, a plain flat CHARCOAL GRAPHITE GREY box drawn as four "
        "evenly spaced vertical bars inside a simple rectangular frame with wobbly black outlines, "
        "completely empty inside, with no door drawn open and no gap anywhere in the bars")

HOME = ("one simple flat WARM CREAM house shape: a plain rectangle body topped by a triangular roof, "
        "with one small rectangular doorway cut into the front standing open and no windows, drawn "
        "with wobbly black outlines in the same naive style as every other object")

VALVE = ("one simple flat CHARCOAL GRAPHITE GREY pressure valve: a plain round dial shape with one "
         "short straight lever sticking out sideways at the top, drawn with wobbly black outlines and "
         "no numbers, no markings and no dial lines on its face")

TICKET = ("one single flat rectangular ticket stub lying horizontally, WARM CREAM with wobbly black "
          "outlines, with a column of small evenly spaced black dots running down one short edge to "
          "stand for a tear-off perforation, and no writing anywhere on its face")

VOTE = ("a single flat upright rectangular sheet of WARM CREAM paper with wobbly black outlines, a "
        "row of short horizontal darker cream ruled lines standing in for text across its upper half, "
        "and one large solid black check mark drawn across its lower half")

CONTRACT = ("a single flat upright rectangular sheet of WARM CREAM paper with wobbly black outlines, "
            "a row of short horizontal darker cream ruled lines standing in for text across its upper "
            "half, and one small flat black squiggle standing in for a signature in its lower corner, "
            "with no readable writing anywhere on it")

def SEVENROW(colour_phrase=None):
    extra = f" {colour_phrase}" if colour_phrase else ""
    return ("THE ROW: a single horizontal row of exactly SEVEN small figures standing shoulder to "
            "shoulder facing the viewer, evenly spaced across the middle of the frame, all exactly the "
            "same height, all standing on one straight horizontal black ground line that runs the full "
            "width of the frame - count them carefully, seven figures, not six and not eight." + extra)

STAGE = ("a low wide flat WARM CREAM platform with wobbly black outlines, drawn as one plain simple "
         "slab with no steps, no railings and no equipment standing on it")

QMARK = "one large black question mark, drawn with a thick wobbly hand-drawn outline and filled WARM CREAM"

HEART = ("one single large solid WARM CREAM heart shape with a plain wobbly black outline and no "
         "detail inside it")
