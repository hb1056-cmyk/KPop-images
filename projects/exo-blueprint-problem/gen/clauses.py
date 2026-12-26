# -*- coding: utf-8 -*-
# Reusable clause constants for the exo-blueprint-problem scene doc.
#
# FIG, SPARSE, FB(), NOWORDS and WORDS() below are copied BYTE-IDENTICALLY
# from the shared Style 3 library (verified against shinee-home-base,
# onew-longest-way-back and shinee-songs-keep-coming-back by
# gen_scenes.py) - they describe how figures and objects are drawn and
# carry no cast-specific content, so they hold across any Style 3 project
# regardless of subject.
#
# RES()/NOCAST() are written as functions of THIS project's own reserved
# list, same pattern bts-leaving-safe established (see that project's
# clauses.py header for why the inherited boilerplate is not copied as-is).
#
# Cast is DELIBERATELY SMALL compared to bts-leaving-safe's five members.
# This script names Kris, Luhan, Tao, Baekhyun and Xiumin individually, but
# each only ONCE, inside a single tight sentence, before collapsing into a
# group noun ("three members", "the trio", "CBX") for the rest of the video
# - the same pattern bts-leaving-safe used to justify giving Jimin and V NO
# colour ("never INDIVIDUALLY named" there meant never named at all; here it
# means named once and never tracked again). A colour is earned by being
# followed across the story, not by being spoken once. Only two people are
# actually tracked across multiple cracks: LAY (flagged in the intro,
# resolves crack two, reappears in crack one's Reverxe beat) and CHEN
# (carries the whole of crack four, then reappears by name in crack one's
# CBX list). SM, the company, gets the same corporate-grey treatment as
# HYBE in bts-leaving-safe - a deliberate shared visual grammar across the
# channel's K-pop-industry videos, not a reuse of either EXO sibling's own
# invented motifs (see 01-factcheck.md's repeat-subject check).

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
# Chosen to sit well clear of all three reserved colours and their families:
# no greys/charcoals/silvers (CHARCOAL GRAPHITE GREY), no teals/cyans/blue-
# greens (DEEP TEAL), no pinks/roses/corals/salmons (DUSTY ROSE).
FREE = ("warm cream, sand beige, oatmeal, pale honey, warm taupe, soft ivory")

RESERVED = [
    ("CHARCOAL GRAPHITE GREY",),
    ("DEEP TEAL",),
    ("DUSTY ROSE",),
]
RESERVED_NAMES = [c[0] for c in RESERVED]
RESERVED_LOWER = [c[0].lower() for c in RESERVED]

def RES():
    names = ", ".join(RESERVED_NAMES[:-1]) + f" and {RESERVED_NAMES[-1]}"
    per_colour = "; ".join(
        f"{c} belongs ONLY to the figure this scene explicitly names as wearing it"
        for c in RESERVED_NAMES if c != "CHARCOAL GRAPHITE GREY"
    )
    lower_list = ", ".join(RESERVED_LOWER)
    ban_words = ("grey, charcoal, graphite, silver, slate, gunmetal, "
                 "teal, cyan, turquoise, ocean blue, pine green, forest green, "
                 "rose, pink, blush, salmon, coral, magenta")
    return (f"RESERVED COLOURS, do not break these: {per_colour}; CHARCOAL GRAPHITE GREY belongs ONLY "
            f"to the company building, its paperwork, contracts, calendars, schedules, lawsuits and "
            f"album artwork and is NEVER a jacket colour. No crowd or background figure may wear "
            f"{lower_list} - they wear ONLY colours from this CLOSED list and nothing else at all: "
            f"{FREE}. That list is EXHAUSTIVE - if a colour is not on it, do not put it on a figure. "
            f"In particular no figure other than the one this scene names may be {ban_words}. A crowd "
            f"should be visibly varied across the allowed list rather than all one colour. This applies "
            f"to EVERY GARMENT, not just jackets: the CLOSED list above governs an unnamed figure's "
            f"JACKET, its TROUSERS and its SHOES alike, and all three must be colours from that list. "
            f"Trousers are the usual place this slips - no figure may be given teal, rose, pink, coral, "
            f"salmon or grey TROUSERS. No crowd or background figure may have a reserved colour on its "
            f"jacket, on its trousers or on its shoes. THIS ALSO BINDS THE NAMED FIGURES: a figure named "
            f"as wearing one reserved colour must NEVER wear a DIFFERENT reserved colour on any other "
            f"garment - its trousers and shoes must be a free colour. Each reserved colour appears "
            f"EXACTLY ONCE in the frame, on the one figure named as wearing it, and nowhere else at all. "
            f"ONE EXPLICIT EXCEPTION: a plain horizontal or vertical CHART BAR or RULE is a graphic "
            f"element and not clothing, so where this scene names such a bar in a reserved colour, draw "
            f"it in that colour as asked. The reservation governs what people WEAR.")

def NOCAST():
    lower_list = ", ".join(RESERVED_LOWER)
    return (f"This scene contains NO named cast member, so not one figure in it may wear {lower_list} "
            f"on any garment - not on a jacket, not on trousers, not on shoes. Every figure wears ONLY "
            f"colours from this CLOSED list and nothing else at all: {FREE}. That list is EXHAUSTIVE - "
            f"if a colour is not on it, do not put it on a figure. The group should be visibly varied "
            f"across the allowed list rather than all one colour. CHARCOAL GRAPHITE GREY stays reserved "
            f"for the company building, its paperwork, contracts, calendars, schedules, lawsuits and "
            f"album artwork and is never a jacket colour.")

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

LAY = ("one figure in a DEEP TEAL jacket, a young man with short flat solid black hair, standing "
       "square to the viewer with his arms straight down at his sides")
CHEN = ("one figure in a DUSTY ROSE jacket, a young man with short flat solid black hair, standing "
        "square to the viewer with his arms straight down at his sides")

# ---- recurring objects ----

def ROW(desc):
    return ("THE ROW: a single horizontal row of small figures standing shoulder to shoulder facing the "
            "viewer, evenly spaced across the middle of the frame, all exactly the same height, all "
            "standing on one straight horizontal black ground line that runs the full width of the "
            "frame. " + desc)

def COUNTROW(n, word, desc):
    return ("THE ROW: a single horizontal row of exactly " + n.upper() + f" small figures standing "
            "shoulder to shoulder facing the viewer, evenly spaced across the middle of the frame, all "
            "exactly the same height, all standing on one straight horizontal black ground line that "
            f"runs the full width of the frame - count them carefully, {word} figures, not "
            f"{COUNT_NEIGHBOURS[word][0]} and not {COUNT_NEIGHBOURS[word][1]}. " + desc)

COUNT_NEIGHBOURS = {
    "one": ("zero", "two"), "two": ("one", "three"), "three": ("two", "four"),
    "four": ("three", "five"), "five": ("four", "six"), "six": ("five", "seven"),
    "seven": ("six", "eight"), "eight": ("seven", "nine"), "nine": ("eight", "ten"),
    "twelve": ("eleven", "thirteen"),
}

def countphrase(word):
    a, b = COUNT_NEIGHBOURS[word]
    return f"count them carefully, {word} figures, not {a} and not {b}."

BLUEPRINT = ("a single flat rectangular diagram sheet, SOFT IVORY with wobbly black outlines, seen face "
             "on, filled with a tidy grid of exactly TWELVE identical small square outlines arranged in "
             "two even rows of six, plus a scattering of thin straight ruled diagram lines in the "
             "background of the sheet standing for schematic markings, with no readable text and no "
             "numbers anywhere on it")

def blueprint_gaps(n, word):
    return (BLUEPRINT.replace(
        "filled with a tidy grid of exactly TWELVE identical small square outlines arranged in "
        "two even rows of six",
        f"filled with the same tidy grid of twelve small square outlines in two rows of six, but "
        f"exactly {n.upper()} of those twelve squares are drawn completely empty and blank, with "
        f"nothing filled inside them, while the rest each hold one small solid SOFT IVORY square "
        f"filled fully inside the outline - {countphrase(word)}"
    ))

MAP = ("one single flat rectangle shape divided down the exact middle by one straight vertical black "
       "line into two equal halves, the left half filled PALE HONEY and the right half filled WARM "
       "TAUPE, with wobbly black outlines around the whole shape and no detail inside either half")

def map_half_fading():
    return ("one single flat rectangle shape divided down the exact middle by one straight vertical "
            "black line into two equal halves: the left half filled solidly WARM TAUPE, the right half "
            "left completely empty and blank with only its outline drawn, standing empty where colour "
            "used to be, with wobbly black outlines around the whole shape")

CONTRACT = ("a single flat upright rectangular sheet of SAND BEIGE paper with wobbly black outlines, "
            "a row of short horizontal darker beige ruled lines standing in for text across its upper "
            "half, and one small flat black squiggle standing in for a signature in its lower corner, "
            "with no readable writing anywhere on it")

GAVEL = ("one single flat wooden gavel shape lying on its side, a short cream handle attached to a "
         "small solid rectangular head, drawn with wobbly black outlines and flat colour, no detail")

BUILDING = ("one single flat rectangular CHARCOAL GRAPHITE GREY building shape with a flat roofline and "
            "a small plain rectangular doorway cut into the front, drawn with wobbly black outlines and "
            "no windows, no sign and no writing anywhere on it")

CHART = ("one simple flat bar chart on a plain upright black axis line, made of a small number of "
         "thin vertical CHARCOAL GRAPHITE GREY bars side by side with wobbly black outlines and flat "
         "colour, no numbers and no labels of any kind")

DOORWAY = ("one simple flat rectangular doorway shape standing upright on its own, a plain WARM TAUPE "
           "frame around an open dark gap where the door has been pushed aside, drawn with wobbly "
           "black outlines in the same naive style as every other object, with no figure in the "
           "doorway and nothing visible through the gap")

RECORD = ("one single flat round disc shape lying face on, SOFT IVORY with wobbly black outlines, a "
          "small solid black circle at its exact centre standing for the spindle hole, and exactly SIX "
          "short evenly spaced black tick marks drawn around the rim of the disc - count them carefully, "
          "six tick marks, not five and not seven")

STAGE = ("a low wide flat SAND BEIGE platform with wobbly black outlines, drawn as one plain simple "
         "slab with no steps, no railings and no equipment standing on it")

QMARK = "one large black question mark, drawn with a thick wobbly hand-drawn outline and filled SOFT IVORY"

SCALE = ("one single flat balance-scale shape: a plain upright central post holding one straight "
         "horizontal black crossbar, with one small flat round pan hanging from each end by a short "
         "straight line, drawn level and even with wobbly black outlines and no detail inside either pan")

ENVELOPE = ("one single flat rectangular envelope shape lying flat, SAND BEIGE with wobbly black "
            "outlines and one triangular flap drawn across its top half, with no stamp, no address and "
            "no writing anywhere on it")

def BUBBLE(inside):
    return ("one large plain SOFT IVORY speech bubble with wobbly black outlines and a short pointed "
            "tail, " + inside)
