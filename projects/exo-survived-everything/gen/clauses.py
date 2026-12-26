# -*- coding: utf-8 -*-
# Reusable clause constants for exo-survived-everything (KP-108), style-3.
#
# FIG, SPARSE, FB(), NOWORDS, WORDS(), ROW()/COUNTROW()/countphrase()/
# COUNT_NEIGHBOURS are copied BYTE-IDENTICALLY from exo-blueprint-problem's
# gen/clauses.py - the shared Style 3 library, same convention that project
# itself inherited from shinee-home-base/onew-longest-way-back/
# shinee-songs-keep-coming-back. They describe how figures and generic
# objects are drawn and carry no cast-specific content.
#
# FREE is DELIBERATELY NOT the six-beige list the two EXO siblings used -
# see [[imagery-colourful-not-drab]]: the standing house rule is that crowd/
# background colour must be colourful, not a run of beiges. This project
# uses a fresh, colourful free list instead.
#
# RESERVED is a DELIBERATELY SMALL cast: only ONE person is tracked across
# multiple beats closely enough to earn a colour (D.O. - enlists in beat 21,
# anchors the final six-member roster in beat 37, and gets his own
# dedicated beat, 44, for leaving to his own company and still returning).
# Everyone else this script names (Kris, Luhan, Tao, Chen, Baekhyun, Lay,
# Suho, Chanyeol, Kai, Sehun) is named once or twice but never individually
# tracked by a distinct visual beat of their own, so none of them earns a
# colour - same bar exo-blueprint-problem used for Lay/Chen and the one
# bts-leaving-safe used for Jimin/V. Xiumin is named twice (beat 21's
# enlistment list, beat 34's CBX list) but never as an individually
# distinguished figure in either beat, so he does not clear the bar either.
#
# CHARCOAL GRAPHITE GREY is reserved for paperwork/documents/company
# buildings, the same shared convention as both EXO siblings. SLATE BLUE is
# this project's one cast colour, for D.O. Both already have predicates in
# bin/check_frames.py's registry, so no new predicate had to be written or
# tuned without ground-truth frames to calibrate against.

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
# Colourful on purpose (not six beiges): warm coral, golden amber, soft moss
# green, dusty plum, warm terracotta, bright marigold - none grey/charcoal
# (CHARCOAL GRAPHITE GREY) and none blue/blue-grey (SLATE BLUE).
FREE = ("warm coral, golden amber, soft moss green, dusty plum, warm terracotta, bright marigold")

RESERVED = [
    ("CHARCOAL GRAPHITE GREY", "paperwork, documents, buildings, contracts, calendars"),
    ("SLATE BLUE", "D.O."),
]
RESERVED_NAMES = [c[0] for c in RESERVED]
RESERVED_LOWER = [c[0].lower() for c in RESERVED]

# Grounds: pale tints, colourful and varied, none close to either reserved
# colour (no greys, no blues/blue-greys) and none identical to a FREE crowd
# colour (a figure on a same-colour ground would vanish).
GROUNDS = ["pale peach", "soft lavender", "pale mint", "warm butter yellow",
           "dusty rose pink", "pale apricot"]
# A ground is substituted if a scene's own drawn colours would be confused
# with it. None of the six grounds is close to CHARCOAL GRAPHITE GREY or
# SLATE BLUE, so the table only has to guard the FREE list's warmer members
# against the warmer grounds.
CLASH = {
    "pale peach": ["warm terracotta", "bright marigold"],
    "warm butter yellow": ["golden amber", "bright marigold"],
    "dusty rose pink": ["dusty plum"],
    "pale apricot": ["warm terracotta", "golden amber"],
}


def RES():
    names = ", ".join(RESERVED_NAMES[:-1]) + f" and {RESERVED_NAMES[-1]}"
    lower_list = ", ".join(RESERVED_LOWER)
    ban_words = ("grey, charcoal, graphite, silver, slate, gunmetal, "
                 "blue, navy, denim, steel blue, powder blue")
    return (f"RESERVED COLOURS, do not break these: SLATE BLUE belongs ONLY to the figure this scene "
            f"explicitly names as wearing it; CHARCOAL GRAPHITE GREY belongs ONLY "
            f"to paperwork, documents, contracts, calendars and company-building shapes and is NEVER a "
            f"jacket colour. No crowd or background figure may wear "
            f"{lower_list} - they wear ONLY colours from this CLOSED list and nothing else at all: "
            f"{FREE}. That list is EXHAUSTIVE - if a colour is not on it, do not put it on a figure. "
            f"In particular no figure other than the one this scene names may be {ban_words}. A crowd "
            f"should be visibly varied across the allowed list rather than all one colour. This applies "
            f"to EVERY GARMENT, not just jackets: the CLOSED list above governs an unnamed figure's "
            f"JACKET, its TROUSERS and its SHOES alike, and all three must be colours from that list. "
            f"No crowd or background figure may have a reserved colour on its "
            f"jacket, on its trousers or on its shoes. THIS ALSO BINDS THE NAMED FIGURE: the figure "
            f"named as wearing SLATE BLUE must NEVER wear a different reserved colour on any other "
            f"garment - its trousers and shoes must be a free colour. SLATE BLUE appears "
            f"EXACTLY ONCE in the frame, on the one figure named as wearing it, and nowhere else at all.")


def NOCAST():
    lower_list = ", ".join(RESERVED_LOWER)
    return (f"This scene contains NO named cast member, so not one figure in it may wear {lower_list} "
            f"on any garment - not on a jacket, not on trousers, not on shoes. Every figure wears ONLY "
            f"colours from this CLOSED list and nothing else at all: {FREE}. That list is EXHAUSTIVE - "
            f"if a colour is not on it, do not put it on a figure. The group should be visibly varied "
            f"across the allowed list rather than all one colour. CHARCOAL GRAPHITE GREY stays reserved "
            f"for paperwork, documents, contracts, calendars and company-building shapes and is never a "
            f"jacket colour.")


def NOOBJ():
    return ("There are no people in this drawing at all, and no figure of any kind appears anywhere "
            "in the frame.")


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
          "rendering. A clock, a gate, a vessel or a stage is drawn as a simple flat shape a "
          "child could copy. Keep the composition sparse and mostly empty. Do not add extra buildings, "
          "trees, hills, clouds, furniture, landscape or crowd detail that this scene has not asked for. "
          "Everything must sit well inside the frame with clear margins on all four sides, nothing "
          "touching or running off any edge.")

COUNT_NEIGHBOURS = {
    "one": ("zero", "two"), "two": ("one", "three"), "three": ("two", "four"),
    "four": ("three", "five"), "five": ("four", "six"), "six": ("five", "seven"),
    "seven": ("six", "eight"), "eight": ("seven", "nine"), "nine": ("eight", "ten"),
    "twelve": ("eleven", "thirteen"),
}


def countphrase(word):
    a, b = COUNT_NEIGHBOURS[word]
    return f"count them carefully, {word} figures, not {a} and not {b}."


def ROW(desc):
    return ("THE ROW: a single horizontal row of small figures standing shoulder to shoulder facing the "
            "viewer, evenly spaced across the middle of the frame, all exactly the same height, all "
            "standing on one straight horizontal black ground line that runs the full width of the "
            "frame. " + desc)


def COUNTROW(n, word, desc):
    return ("THE ROW: a single horizontal row of exactly " + n.upper() + f" small figures standing "
            "shoulder to shoulder facing the viewer, evenly spaced across the middle of the frame, all "
            "exactly the same height, all standing on one straight horizontal black ground line that "
            f"runs the full width of the frame - {countphrase(word)} " + desc)


# ---- D.O., the one tracked individual ----

DO = ("one figure in a SLATE BLUE jacket, a young man with short flat solid black hair, standing "
      "square to the viewer with his arms straight down at his sides")

# ---- recurring objects, original to this project ----
# NOT reused from either EXO sibling: exo-blueprint-problem owns the
# twelve-slot blueprint sheet and the two-way map; exo-cbx-two-verdicts owns
# the hearing table/empty chair, the brick wall, the long scroll, the
# balance scale and the locked box. None of those shapes appear below.

VESSEL_WHOLE = ("a single tall flat urn-shaped vessel, standing upright, SOFT IVORY with wobbly black "
                "outlines, its surface completely smooth and unmarked, whole and intact")

VESSEL_HAIRLINE = ("the same tall flat urn-shaped vessel, SOFT IVORY with wobbly black outlines, "
                    "standing upright and whole, but now with a few thin hairline cracks running "
                    "across its surface - the cracks are thin black lines only, the vessel is not "
                    "broken, nothing has fallen away from it and it has not lost its shape")

VESSEL_CRACKED = ("the same tall flat urn-shaped vessel, SOFT IVORY with wobbly black outlines, "
                   "standing upright and whole, now with one single thick black crack running all the "
                   "way down its middle from rim to base, but the vessel is still standing in one "
                   "piece, has not broken apart and has not lost its shape")

GATE = ("one single flat tall gate shape, WARM TAUPE with wobbly black outlines, two solid leaves meeting "
        "and shut tight at the centre with no gap between them, standing upright on its own with nothing "
        "visible through or around it")

CALENDAR = ("one single flat upright calendar shape, SOFT IVORY with wobbly black outlines, a row of "
            "small identical page corners stacked along its top edge, with no numbers or writing "
            "anywhere on it")


def calendar_fewer_pages(n, word):
    return (CALENDAR.replace(
        "a row of small identical page corners stacked along its top edge",
        f"a row of exactly {n.upper()} small identical page corners stacked along its top edge, "
        f"noticeably fewer than a full stack would show - {countphrase(word)}"
    ))


TALLY = ("one single flat vertical pole standing upright, SOFT IVORY with wobbly black outlines, marked "
         "along its length with a column of small evenly spaced horizontal tick marks, with one solid "
         "flat GOLDEN AMBER fill climbing from the base up to partway along the pole, with no numbers "
         "or labels anywhere on it")


def tally_to(fraction_desc):
    return (TALLY.replace(
        "with one solid flat GOLDEN AMBER fill climbing from the base up to partway along the pole",
        f"with one solid flat GOLDEN AMBER fill climbing from the base up to {fraction_desc} of the "
        "pole's full height, noticeably higher than any previous climb"
    ))


HOURGLASS = ("one single flat hourglass shape, WARM TERRACOTTA with wobbly black outlines, standing "
             "upright on a small flat base, its sand frozen completely still and not falling")

TROPHY_SHELF = ("one single flat horizontal shelf, SOFT IVORY with wobbly black outlines, holding "
                 "exactly FIVE identical small flat trophy-cup shapes standing in a row along its top, "
                 "all the same size and shape - count them carefully, five trophies, not four and not six")

RIBBON = ("one single small flat ribbon-medal shape, GOLDEN AMBER with wobbly black outlines, a short "
          "loop of ribbon above a round disc, standing apart on its own with nothing else touching it")

MILITARY_DRESS = ("plain solid OLIVE DRAB uniform jackets with matching trousers, replacing the usual "
                   "free-list jacket colour only on the figures this scene names as currently serving")

QMARK = "one large black question mark, drawn with a thick wobbly hand-drawn outline and filled SOFT IVORY"

SETTLEMENT_DOC = ("one single flat rectangular sheet of CHARCOAL GRAPHITE GREY-outlined SOFT IVORY paper "
                   "lying flat, with a small round red wax-seal disc stamped near its lower edge, and no "
                   "readable writing anywhere on it")


def settlement_doc_cracked():
    return (SETTLEMENT_DOC.replace(
        "with a small round red wax-seal disc stamped near its lower edge",
        "with a small round red wax-seal disc stamped near its lower edge, now split across its middle "
        "by a single thin crack"
    ))


FLAG = ("one single small flat triangular pennant flag on a short straight pole, GOLDEN AMBER with "
        "wobbly black outlines, planted upright on its own")

BUILDING_SMALL = ("one single flat small rectangular building shape, DUSTY PLUM with wobbly black "
                   "outlines, a flat roofline and a small plain rectangular doorway cut into the "
                   "front, with no windows, no sign and no writing anywhere on it")

BUILDING_SM = ("a cluster of small flat rectangular building shapes of varying heights, each DUSTY "
               "PLUM with wobbly black outlines and a small plain rectangular doorway, with no "
               "windows, no signs and no writing anywhere on any of them")

LINE_THIN = ("one single thin straight black line running from the ROW's base to a small distant shape, "
             "noticeably thinner than a solid connection but still unbroken")

SKY_OPEN = ("open sky with no roof, building or ceiling of any kind anywhere above or behind the ROW")

BANNER = ("one single flat rectangular banner shape hanging from two short posts, GOLDEN AMBER with "
          "wobbly black outlines, with no writing on it")

SHADOW = ("one single flat solid dark grey-brown shadow shape, roughly person-sized but with no "
          "features, no face, no limbs and no outline of a head, cast alone on the ground")
