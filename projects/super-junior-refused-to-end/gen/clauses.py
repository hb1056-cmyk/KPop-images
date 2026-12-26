# -*- coding: utf-8 -*-
# Clause library for super-junior-refused-to-end (KP-113), style-3.
#
# FIG, SPARSE, FB(), NOWORDS, countphrase()/COUNT_NEIGHBOURS are carried over
# from the shared Style 3 library (exo-survived-everything / exo-blueprint-
# problem). They describe how figures and generic objects are drawn and carry
# no cast-specific content.
#
# CAST - deliberately small. A colour is earned by being drawn as an
# individually distinguished figure in more than one beat:
#   HEECHUL  - DEEP MAGENTA: pre-debut acting (26), funniest on TV (32), the
#              Knowing Bros pay comparison (33), the nine in 2025 (51).
#   KYUHYUN  - MUTED TEAL:  the one member added instead of replacing anyone
#              (22), the thirteen (23), leaving SM (45), still doing Super
#              Junior (47), choosing to stay (49), the nine in 2025 (51).
# Everyone else the script names (Leeteuk, Eunhyuk, Donghae, Kibum, Hangeng,
# Kangin) is named once or twice but never carried as a distinct figure from
# beat to beat, so none earns a colour - the bar exo-survived-everything used
# for D.O. Donghae and Eunhyuk walk out beside Kyuhyun in 45/47/49 as
# free-colour figures; the trio is identified by being the three, not by
# colour.
#
# CHARCOAL GRAPHITE GREY is reserved for paperwork, contracts, newspapers and
# the company building, never a jacket - same shared convention as the EXO
# projects. All three reserved colours have calibrated predicates in
# bin/check_frames.py (DEEP MAGENTA jacket, MUTED TEAL jacket, charcoal
# objects), so no new predicate is needed.
#
# FREE is colourful, not a run of beiges ([[imagery-colourful-not-drab]]),
# and every member was checked against the magenta/teal predicates' numeric
# bounds so a crowd jacket cannot read as a cast colour: no plum, no
# pink-purple, no blue-green.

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
FREE_LIST = ["warm coral", "golden amber", "soft moss green", "warm terracotta",
             "bright marigold", "soft periwinkle"]
FREE = ", ".join(FREE_LIST)

RESERVED = [
    ("DEEP MAGENTA", "Heechul"),
    ("MUTED TEAL", "Kyuhyun"),
    ("CHARCOAL GRAPHITE GREY", "paperwork, contracts, newspapers, the company building"),
]
RESERVED_NAMES = [c[0] for c in RESERVED]
RESERVED_LOWER = [c[0].lower() for c in RESERVED]
CAST_COLOURS = ["DEEP MAGENTA", "MUTED TEAL"]

# Grounds: pale, colourful, varied. None is a near-match for a cast colour
# by the predicates' bounds (no dusty pink beside magenta, no grey).
GROUNDS = ["pale peach", "soft lavender", "warm butter yellow", "pale sky blue",
           "pale mint green", "pale rose pink"]
# A ground is substituted if a colour the scene actually draws would vanish
# into it or leak into a cast predicate at its edges.
CLASH = {
    "pale peach": ["warm coral", "warm terracotta", "golden amber"],
    "soft lavender": ["soft periwinkle", "DEEP MAGENTA"],
    "warm butter yellow": ["golden amber", "bright marigold"],
    "pale sky blue": ["soft periwinkle", "MUTED TEAL"],
    "pale mint green": ["soft moss green", "MUTED TEAL"],
    "pale rose pink": ["warm coral", "DEEP MAGENTA"],
}

HEECHUL = ("one figure in a DEEP MAGENTA jacket, a young man with short flat solid black hair "
           "(this is Heechul)")
KYUHYUN = ("one figure in a MUTED TEAL jacket, a young man with short flat solid black hair "
           "(this is Kyuhyun)")

_BAN = {"DEEP MAGENTA": "magenta, fuchsia, hot pink, purple, violet, plum",
        "MUTED TEAL": "teal, turquoise, aqua, cyan, blue-green"}


def RES(*cast):
    """Guard for a scene that names one or both cast colours."""
    own = "; ".join(f"{c} belongs ONLY to the one figure this scene names as wearing it" for c in cast)
    others = [c for c in CAST_COLOURS if c not in cast]
    absent = ""
    if others:
        absent = (" " + " and ".join(others) + " does not appear anywhere in this scene, on any "
                  "figure or object.")
    ban = ", ".join(_BAN[c] for c in CAST_COLOURS)
    return (f"RESERVED COLOURS, do not break these: {own}. CHARCOAL GRAPHITE GREY belongs ONLY to "
            f"paperwork, contracts, newspapers and company-building shapes and is NEVER a jacket "
            f"colour.{absent} Every other figure wears ONLY colours from this CLOSED list and nothing "
            f"else at all: {FREE}. That list is EXHAUSTIVE - if a colour is not on it, do not put it "
            f"on a figure. No figure other than the one named may be {ban}. This applies to EVERY "
            f"GARMENT - jacket, trousers and shoes alike. THE NAMED FIGURE'S trousers and shoes are "
            f"also from the free list, never a reserved colour. Each reserved jacket colour appears "
            f"EXACTLY ONCE in the frame, on the one figure named as wearing it.")


def NOCAST():
    lower = ", ".join(RESERVED_LOWER)
    ban = ", ".join(_BAN[c] for c in CAST_COLOURS)
    return (f"This scene contains NO named cast member, so not one figure in it may wear {lower} "
            f"on any garment - not on a jacket, not on trousers, not on shoes, and no figure may be "
            f"{ban}. Every figure wears ONLY colours from this CLOSED list and nothing else at all: "
            f"{FREE}. That list is EXHAUSTIVE. The group should be visibly varied across the allowed "
            f"list rather than all one colour. CHARCOAL GRAPHITE GREY stays reserved for paperwork, "
            f"contracts, newspapers and company-building shapes and is never a jacket colour.")


def NOOBJ():
    return ("There are no people in this drawing at all, and no figure of any kind appears anywhere "
            "in the frame.")


def FB(colour):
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
    """Readable text, per the editor's 'these look like just shapes' note
    ([[incorporate-text-in-frames]]). Each phrase is written exactly once
    unless the scene body says otherwise."""
    q = [f'"{x}"' for x in w]
    lst = q[0] if len(q) == 1 else ", ".join(q[:-1]) + " and " + q[-1]
    noun = "text" if len(q) == 1 else "pieces of text"
    return (f"The only {noun} in the drawing: {lst}, written in large, clear, plain black capital "
            f"letters exactly as spelled here, easy to read, on the object this scene names. There is "
            f"no other writing, no other numbers, no extra letters and no captions anywhere in the "
            f"drawing.")


SPARSE = ("EVERY OBJECT IS DRAWN FLAT AND SIMPLE, in the same naive storybook hand as the figures: plain "
          "flat blocks of colour inside wobbly black outlines. Objects must NOT be drawn realistically "
          "and must NOT be more detailed than the people - no engraving, no fine texture, no "
          "photographic shading, no chrome, no gloss, no highlights, no perspective rendering. Keep the "
          "composition sparse and mostly empty. Do not add extra buildings, trees, hills, clouds, "
          "furniture, landscape or crowd detail that this scene has not asked for. Everything must sit "
          "well inside the frame with clear margins on all four sides, nothing touching or running off "
          "any edge.")

COUNT_NEIGHBOURS = {
    "two": ("one", "three"), "three": ("two", "four"), "four": ("three", "five"),
    "five": ("four", "six"), "six": ("five", "seven"), "seven": ("six", "eight"),
    "nine": ("eight", "ten"), "ten": ("nine", "eleven"),
    "twelve": ("eleven", "thirteen"), "thirteen": ("twelve", "fourteen"),
}


def countphrase(word, noun="figures"):
    a, b = COUNT_NEIGHBOURS[word]
    return f"count them carefully, {word} {noun}, not {a} and not {b}"


WORDNUM = {"two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7,
           "nine": 9, "ten": 10, "twelve": 12, "thirteen": 13}


def TWOROWS(total, back, front, desc=""):
    """Counts above seven are split into two short rows - one long row of
    twelve or thirteen is where Gemini drifts by one (exo-survived-everything
    shipped five count defects on long rows)."""
    return (f"EXACTLY {total.upper()} small figures standing in TWO SHORT ROWS facing the viewer: a "
            f"back row of exactly {back.upper()} figures and, slightly lower and in front, a front row "
            f"of exactly {front.upper()} figures, every figure fully visible and none hidden behind "
            f"another - {countphrase(total)}, {back} at the back and {front} at the front. " + desc)


# ---- recurring objects ----------------------------------------------------
# Deliberately several, each used only a handful of times, so no single prop
# carries the video (the KP-108 style-5 candelabrum lesson). The audit in
# gen_scenes.py caps how many frames any one of them may appear in.

PLAQUE = ("a flat rectangular name plaque, GOLDEN AMBER with a wobbly black outline, standing "
          "upright on two short legs")

LIST_SHEET = ("one single flat sheet of SOFT IVORY paper with a CHARCOAL GRAPHITE GREY paper border "
              "clipped to a WARM TERRACOTTA clipboard, a heading written across its top and a column of "
              "short blank lines beneath it with nothing written on them")

SM_BUILDING = ("one CHARCOAL GRAPHITE GREY building, a plain flat tall rectangle with a flat roof and "
               "one open rectangular doorway at its base, the letters SM written large on its front "
               "above the door")

CONTRACT = ("a flat CHARCOAL GRAPHITE GREY paper contract sheet, a plain rectangle with a few short "
            "blank lines on it and no readable writing")

LIGHTSTICK = "a small handheld lightstick with a round SOFT PERIWINKLE glowing tip"
