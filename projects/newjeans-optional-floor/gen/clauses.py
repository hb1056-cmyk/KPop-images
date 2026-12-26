#!/usr/bin/env python3
"""Clause constants for newjeans-optional-floor.

The house block below is SPLICED from shinee-reference-problem by splice.py and
never retyped; gen_scenes.py re-extracts each one at build time and asserts
equality, so a drift of one word fails the build rather than shipping.

Everything under PROJECT PALETTE is this project's own.
"""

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

NEAR = ("red, coral, salmon, scarlet, crimson, pink, orange, rust, teal, "
        "turquoise, aqua, cyan, sea green, jade, blue, navy, gold, amber, "
        "mustard, ochre, brass, grey, charcoal, graphite, silver, slate, gunmetal")

NOWORDS = "There are no words anywhere in this drawing, no writing of any kind, and no numbers."

SPARSE = ("EVERY OBJECT IS DRAWN FLAT AND SIMPLE, in the same naive storybook hand as the figures: plain "
          "flat blocks of colour inside wobbly black outlines. Objects must NOT be drawn realistically "
          "and must NOT be more detailed than the people - no engraving, no etching, no fine crosshatched "
          "metal texture, no photographic shading, no chrome, no gloss, no highlights, no perspective "
          "rendering. A microphone, a trophy, a calendar or a stage is drawn as a simple flat shape a "
          "child could copy. Keep the composition sparse and mostly empty. Do not add extra buildings, "
          "trees, hills, clouds, furniture, landscape or crowd detail that this scene has not asked for. "
          "Everything must sit well inside the frame with clear margins on all four sides, nothing "
          "touching or running off any edge.")

BUILDING = ("one single flat rectangular CHARCOAL GRAPHITE GREY building shape with a flat roofline and "
            "a small plain rectangular doorway cut into the front, drawn with wobbly black outlines and "
            "no windows, no sign and no writing anywhere on it")

COUNT_NEIGHBOURS = {
    "one": ("none", "two"), "two": ("one", "three"), "three": ("two", "four"),
    "four": ("three", "five"), "five": ("four", "six"), "six": ("five", "seven"),
}

def FB(colour):
    c = colour.upper()
    l = colour.lower()
    return (f"THE {c} BACKGROUND IS EDGE-TO-EDGE, filling 100% of the image like a photograph. "
            f"Every single pixel at the outer edge of this image must be {l}. The top edge is {l}. "
            f"The bottom edge is {l}. The left edge is {l}. The right edge is {l}. All four corners "
            f"are {l}. There is NO frame of any other colour, NO border, NO margin, NO lighter edge, "
            f"NO white edge, NO paper edge, NO dark pencil edging and NO outline around the picture. "
            f"Do NOT draw the illustration as a card, panel, postcard or framed picture sitting on a "
            f"lighter surface, and do NOT shade or darken the corners. THE {c} IS COMPLETELY FLAT AND "
            f"EVEN ACROSS THE WHOLE IMAGE: exactly the same shade in the centre as at every edge and "
            f"in all four corners. NO vignette, NO radial shading, NO glow in the middle, NO darkening "
            f"toward the edges and NO lightening toward the middle. There is no surface - the {l} IS "
            f"the entire image.")

def ROWOF(word, extra=""):
    return (f"a single horizontal row of {word} small plain figures standing shoulder to shoulder "
            f"facing the viewer, evenly spaced, all exactly the same height, all standing on one "
            f"straight horizontal black ground line that runs the full width of the frame{extra}")

def COUNTED(word, thing):
    lo, hi = COUNT_NEIGHBOURS[word]
    return f"Count them carefully: {word} {thing}, not {lo} and not {hi}."

# ---------------------------------------------------------------------------
# PROJECT PALETTE
# ---------------------------------------------------------------------------
# FREE is NOT spliced: it replaces the house beige list, per the standing rule
# that imagery stays colourful and never runs to beige. This list is carried
# over from lee-soo-man-return unchanged, because the reserved and pinned
# colours below are the SAME six, so the separability argument that was checked
# colour-by-colour for that project holds here without re-deriving it:
#   warm brown     vs ochre       - brown is dark and desaturated, ochre bright
#   deep olive     vs grass green - olive is brown-green and dark
#   soft lilac     vs indigo      - lilac is pale violet, indigo dark blue
#   dusty plum     vs scarlet     - plum is purple and muted
#   warm chocolate vs brown       - the only near pair, neither is a cast colour
#   pale sage      vs grass green - sage is grey-green and pale
FREE = ("warm brown, deep olive, soft lilac, dusty plum, warm chocolate, pale sage")

# Every name here resolves to a predicate that already exists in
# bin/check_frames.py's measured registry. A project that invents a colour name
# has no frame check at all while still printing a cast line, so the palette is
# chosen from the registry rather than from what would look nice.
# ROLES is the SINGLE SOURCE for what each reserved colour belongs to. The
# guards below, PLAIN() and CROWD() all read it rather than repeating the role
# words, because docs/prompting.md section 27 records a cast recolour done by
# phrase-replace that missed one mention and shipped it. A role renamed here is
# renamed everywhere.
ROLES = ["the agency executive", "the parent", "the young performers"]
RESERVED = [
    ("DEEP INDIGO", f"the figure this scene names as {ROLES[0]}"),
    ("SCARLET RED", f"the figure this scene names as {ROLES[1]}"),
    ("GRASS GREEN", f"the figures this scene names as {ROLES[2]}"),
]
RESERVED_NAMES = [c for c, _ in RESERVED]

COMPANY = "CHARCOAL GRAPHITE GREY"
ACCENT  = "WARM OCHRE"
# Both object lists name things that already have needles in check_frames.py's
# OBJECT_COLOURS table ('CHARCOAL GRAPHITE GREY paper', 'WARM OCHRE coin disc',
# 'WARM OCHRE discs'), so the accent is required in the frames that draw it and
# tested in the frames that do not. A colour whose objects are NOT in that
# table is required in no frame and tested in none - the hole that table exists
# to patch, and the reason this project does not introduce a fourth colour for
# the paperwork however tempting that is.
COMPANY_OBJECTS = ("the institution buildings, the ground line, the sheets of "
                   "paper and the clause bars")
ACCENT_OBJECTS  = ("the round coin discs and the money pipe")

# The government template and the agency's edited copy are deliberately NOT
# separated by colour. They are separated by FORM: the template is a complete
# column of clause bars, the edited copy is the same column with bars missing.
# That is the whole subject of the video, so it should be the visual difference
# rather than a hue the model has to keep straight.

GROUNDS = ["soft sky blue", "pale dusty rose", "soft lavender",
           "pale aqua", "pale primrose yellow", "pale apricot"]

CLASH = {
    "soft sky blue":        ["DEEP INDIGO"],
    "pale dusty rose":      ["SCARLET RED"],
    "soft lavender":        ["DEEP INDIGO"],
    "pale aqua":            ["GRASS GREEN"],
    "pale primrose yellow": ["WARM OCHRE"],
    "pale apricot":         ["WARM OCHRE", "SCARLET RED"],
}


# ---------------------------------------------------------------------------
# RESERVED-COLOUR GUARDS
# ---------------------------------------------------------------------------
# Carried over in SHAPE from lee-soo-man-return, not byte-identical: every
# colour name and every role word is derived from RESERVED / ROLES, so this
# project cannot inherit the wrong project's cast by accident.

def _lownames():
    return ", ".join(n.lower() for n in RESERVED_NAMES)


def _notthem():
    """'NOT the agency executive in deep indigo, NOT the parent in ...'"""
    return ", ".join(f"NOT {ROLES[i]} in {RESERVED_NAMES[i].lower()}"
                     for i in range(len(ROLES)))


def RES():
    bits = ["RESERVED COLOURS, do not break these: "]
    bits.append("; ".join(f"{c} belongs ONLY to {who}" for c, who in RESERVED))
    bits.append(f"; {COMPANY} belongs ONLY to {COMPANY_OBJECTS} and is NEVER "
                f"a jacket colour; {ACCENT} belongs ONLY to {ACCENT_OBJECTS} "
                "and is NEVER a garment. ")
    bits.append("No crowd or background figure may wear " + _lownames()
                + f", {COMPANY.lower()} or {ACCENT.lower()} - they wear ONLY "
                "colours from this CLOSED list and nothing else at all: " + FREE +
                ". That list is EXHAUSTIVE - if a colour is not on it, do not put "
                "it on a figure. In particular no figure other than the ones this "
                "scene names may be " + NEAR + ". A crowd should be visibly varied "
                "across the allowed list rather than all one colour. ")
    bits.append("This applies to EVERY GARMENT, not just jackets: the CLOSED list "
                "above governs an unnamed figure's JACKET, its TROUSERS and its "
                "SHOES alike, and all three must be colours from that list. "
                "Trousers are the usual place this slips - no figure may be given "
                + NEAR + " TROUSERS. "
                "THE NAMED FIGURE'S TROUSERS ARE THE SINGLE MOST COMMON MISTAKE, "
                "so read this twice: a figure named as wearing a reserved jacket "
                "colour wears that colour ON ITS JACKET ONLY. Its TROUSERS and its "
                "SHOES must be picked from this CLOSED list and nothing else at "
                "all: " + FREE + ". Its trousers are NOT " + NEAR + ", and in "
                "particular they are never a darker or lighter shade of its own "
                "jacket colour and never the colour reserved for a DIFFERENT "
                "named figure. A named figure in a coloured jacket therefore has "
                "quiet neutral trousers, every single time. Each reserved colour "
                "appears on the figure or figures named as wearing it, on their "
                "JACKETS, and nowhere else in the frame at all.")
    return "".join(bits)


def NOCAST():
    return ("This scene contains NO named cast member, so not one figure in it may "
            "wear " + _lownames()
            + f", {COMPANY.lower()} or {ACCENT.lower()} on any garment - not on a "
            "jacket, not on trousers, not on shoes. Every figure wears ONLY colours "
            "from this CLOSED list and nothing else at all: " + FREE + ". That list "
            "is EXHAUSTIVE - if a colour is not on it, do not put it on a figure. "
            "The group should be visibly varied across the allowed list rather than "
            f"all one colour. {COMPANY} stays reserved for {COMPANY_OBJECTS} and "
            f"{ACCENT} for {ACCENT_OBJECTS}, and neither is ever a jacket colour.")


def NOOBJ(accent=False):
    """The reserved-colour guard for scenes with NO FIGURES AT ALL.

    `accent` exists because an "X belongs only to Y" sentence NAMES Y, and a
    frame with no Y draws one. Inherited from seventeen-paid-for-gaze, where the
    unconditional form told people-free frames that the accent belongs only to a
    circle on the ground, and two frames with no circle drew one anyway at over
    20% of frame. So the coins are named only where they are actually drawn.
    """
    out = ("There are no people in this drawing, so the reserved colours apply to "
           "the OBJECTS: not one object in this frame may be " + _lownames()
           + f". {COMPANY} belongs only to {COMPANY_OBJECTS}. ")
    if accent:
        out += (f"{ACCENT} belongs only to {ACCENT_OBJECTS}, which this scene "
                "does draw. ")
    else:
        out += ("THERE IS NO PIPE AND THERE ARE NO COINS IN THIS DRAWING, and "
                f"NOTHING IN THIS DRAWING IS {ACCENT}. Do not draw a pipe, a tube, "
                "a duct, a channel, a chute or any round coin or disc anywhere in "
                "this frame, and do not add a stream of money. ")
    out += ("Every other object is drawn in the colour this scene gives it, or in "
            "a quiet neutral, and never in a colour reserved for a person.")
    return out


def PLAIN(word, desc=""):
    return (f"exactly {word} small plain figures{desc}. NONE OF THESE "
            f"{word.upper()} FIGURES IS A NAMED PERSON: they are anonymous "
            "background figures, and not one of them wears " + _lownames()
            + " on a jacket, on trousers or on shoes. In particular they are "
            + _notthem() + " - they are strangers. Their jackets take ordinary "
            "varied colours from the closed free list and nothing else.")


def CROWD(extra=""):
    return (ROWOF("many", extra) + ". NONE OF THESE FIGURES IS A NAMED PERSON: "
            "they are anonymous background figures, and not one of them wears "
            + _lownames() + " on a jacket, on trousers or on shoes. In particular "
            "this row is " + _notthem() + " - they are strangers. Their jackets "
            "take ordinary varied colours from the closed free list and nothing "
            "else")


# ---------------------------------------------------------------------------
# THE CAST
# ---------------------------------------------------------------------------
# Three roles, described ONE WAY and reused verbatim wherever they appear, so
# the callbacks land (docs/prompting.md section 7).
#
# NOBODY IS A LIKENESS. Every figure is the house stick-figure build; the only
# things distinguishing them are a jacket colour and height. No scene labels a
# figure with a person's name - docs/prompting.md section 12. That matters more
# than usual here: the real people in this story are named minors and a live
# litigant, and the drawings must not read as portraits of them.
#
# HEIGHT IS THE ONLY WAY THE AGE DIFFERENCE IS SHOWN. The performers are drawn
# SHORT because they were fourteen to seventeen; the executive and the parent
# are drawn at adult height. No scene draws a child's face, and no scene adds
# any marker of youth beyond height.

EXEC = ("one adult figure in a " + RESERVED[0][0] + " jacket, drawn at full "
        "adult height, standing straight with both arms down at its sides. Its "
        "trousers and shoes are quiet neutral colours from the closed free list "
        "and are NOT " + NEAR + ". It has the same plain white circle head as "
        "every other figure and no name anywhere near it")

PARENT = ("one adult figure in a " + RESERVED[1][0] + " jacket, drawn at full "
          "adult height, the same height as the agency executive. Its trousers "
          "and shoes are quiet neutral colours from the closed free list and are "
          "NOT " + NEAR + ". It has the same plain white circle head as every "
          "other figure and no name anywhere near it")


def PERFORMERS(word, desc=""):
    """The young performers. SHORT, and counted only when the count is spoken."""
    return (f"exactly {word} figures in " + RESERVED[2][0] + " jackets"
            f"{desc}, drawn CLEARLY SHORTER than an adult figure - about two "
            "thirds the height - because they are teenagers. Their trousers and "
            "shoes are quiet neutral colours from the closed free list and are "
            "NOT " + NEAR + ". They have the same plain white circle heads as "
            "every other figure, they are drawn the same as each other, and not "
            "one of them is labelled with a name")


def PERFORMER_GROUP(desc=""):
    """Uncounted performers, for scenes where the number is not the point.

    Inherited from lee-soo-man-return, where asking for twenty-four figures
    split into two exact counts came back wrong every time: above roughly ten,
    a count is not achievable, so the scene must be designed so the count is
    not the point (docs/prompting.md section 29). Used ONLY where the narration
    does not say a number.
    """
    return ("a loose group of figures in " + RESERVED[2][0] + f" jackets{desc}, "
            "drawn CLEARLY SHORTER than an adult figure - about two thirds the "
            "height - because they are teenagers. They are a group, and NO "
            "PARTICULAR NUMBER OF THEM IS INTENDED: do not try to make them come "
            "to any specific count. Their trousers and shoes are quiet neutral "
            "colours from the closed free list and are NOT " + NEAR + ". Not one "
            "of them is labelled with a name")


# ---------------------------------------------------------------------------
# THE MOTIFS
# ---------------------------------------------------------------------------
# Each motif pins its own colour, because an unpinned object takes a reserved
# cast colour whenever nothing else in the frame is using it.

BIGCO = ("one single large flat rectangular " + COMPANY + " building shape, tall "
         "and wide, with a flat roofline and a plain doorway opening cut into "
         "the front, drawn with wobbly black outlines and no windows, no sign "
         "and no writing anywhere on it")

SMALLCO = ("one single small flat rectangular " + COMPANY + " building shape, "
           "short and narrow, with a flat roofline and a plain doorway opening "
           "cut into the front, drawn with wobbly black outlines and no windows, "
           "no sign and no writing anywhere on it")

# THE CENTRAL MOTIF. The template is a complete column of bars; the agency's
# copy is the same column with bars MISSING. Bars, never text: NOWORDS forbids
# writing, and a "clause" drawn as writing would break it.
SHEET = ("one single large plain WHITE rectangular sheet of paper standing "
         "upright, taller than it is wide, drawn flat with wobbly black outlines "
         "and NO writing, NO text, NO letters and NO numbers on it at all")


def BARS(word, missing=0):
    """A column of clause bars on the upright sheet.

    `missing` leaves GAPS - plain empty white space where a bar would be, with
    no dotted outline and no marker of any kind, because a dotted outline reads
    as a bar that is still there. The gap IS the subject of this video.
    """
    out = (f"Across the sheet are exactly {word} short horizontal "
           + COMPANY + " bars, stacked evenly one above another like lines on a "
           "form, each bar a plain flat rounded rectangle about half the width "
           "of the sheet, all the same size as each other")
    if missing:
        out += (f". {missing} of the stacked positions are EMPTY: in those "
                "positions there is simply plain white sheet and NOTHING AT ALL - "
                "no bar, no outline, no dotted line, no dashes, no shading and no "
                "mark of any kind. An empty position must read as blank paper, "
                "not as a faint bar")
    return out + ". The bars carry no writing and no numbers"

COINS = ("a short stack of " + ACCENT + " round coin discs, drawn as four plain "
         "flat circles stacked with a slight offset, with wobbly black outlines "
         "and no markings, no writing and no numbers on them")

PIPE = ("one thick " + ACCENT + " pipe, drawn as a simple flat tube with wobbly "
        "black outlines, running horizontally with open ends and no fittings, "
        "no valves, no writing and no numbers on it")

# The statute and the court: a plain slab, distinct from a building by being
# low and wide and sitting flat on the ground.
SLAB = ("one single low wide flat " + COMPANY + " slab lying flat on the ground "
        "line, drawn as a plain shallow rectangle with wobbly black outlines and "
        "no writing, no numbers and no markings on it")

# The AI voice. A speaker cone with arcs, NOT a face and NOT a mouth.
SPEAKER = ("one single flat " + COMPANY + " speaker shape, drawn as a plain "
           "rounded trapezoid lying on its side with three simple curved black "
           "arcs spreading out from its wide end to suggest sound, with wobbly "
           "black outlines and no writing, no numbers and no face of any kind "
           "anywhere on it")

# Sleep and rest. A clock face with two hands and NO numerals, because NOWORDS
# forbids numbers and a clock is the one object the model wants to number.
CLOCK = ("one single flat WARM BROWN circle drawn as a plain clock face with "
         "exactly two straight black hands meeting at its centre, with wobbly "
         "black outlines and ABSOLUTELY NO numerals, NO tick marks, NO writing "
         "and NO numbers anywhere on it or around it")

# Schooling.
BOOK = ("one single flat DEEP OLIVE closed book shape, drawn as a plain "
        "rectangle with one straight black line down the spine side and wobbly "
        "black outlines, with no title, no writing and no numbers on it")

# The January 2022 email, and anything handed from one person to another.
ENVELOPE = ("one single small flat WHITE envelope shape, drawn as a plain "
            "rectangle with a simple triangular flap line across its upper half, "
            "with wobbly black outlines and no address, no stamp, no writing and "
            "no numbers on it")

# The doorway that could close: "it may be best to reconsider the contract".
DOORWAY = ("one single tall plain rectangular doorway standing on the ground on "
           "its own, drawn as a simple " + COMPANY + " frame around an opening, "
           "with wobbly black outlines, no door leaf, no handle, no writing and "
           "no numbers on it")

# A plain balance for the "who is right" beats. Two pans, no pointer scale.
SCALES = ("one single flat " + COMPANY + " balance shape, drawn as a plain "
          "upright post with one straight horizontal beam across its top and one "
          "small shallow pan hanging by a single straight line from each end of "
          "the beam, with wobbly black outlines and no writing and no numbers "
          "anywhere on it")
