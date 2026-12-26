#!/usr/bin/env python3
"""Clause constants for bts-exo-doors.

The house block below is SPLICED from shinee-reference-problem by splice.py and
never retyped; gen_scenes.py re-extracts each one at build time and asserts
equality, so a drift of one word fails the build rather than shipping.

Everything under PROJECT PALETTE is this project's own, including a departure
from house practice: NOWORDS is no longer unconditionally appended to every
prompt. Editor feedback on the previous project (newjeans-optional-floor) was
that the frames read as "just shapes" - one wordless stand-in prop carried too
much of the visual vocabulary. For beats that name a verifiable number, chart
position, date or name, this project renders that text literally, via LABEL()
below, which both grants the exception and bounds it: ONLY the named carrier
gets the named text, and nothing else in the frame carries any other text.
NOWORDS still applies, unedited, to every beat that has no LABEL() (see
scenes.py's TEXT_LABELS and compose()).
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
    "seven": ("six", "eight"), "eight": ("seven", "nine"), "nine": ("eight", "ten"),
    "twelve": ("eleven", "thirteen"),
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
# All seven pinned colours below resolve to a predicate that already exists in
# bin/check_frames.py's measured registry (audit rule 5 checks this). FREE is
# deliberately colourful, never beige, per imagery-colourful-not-drab.md.
FREE = ("warm brown, deep olive, soft lilac, dusty plum, warm chocolate, pale sage")

# ROLES is the SINGLE SOURCE for what each reserved colour belongs to, read by
# every guard below rather than retyped, per docs/prompting.md section 27 (a
# cast recolour done by phrase-replace that missed one mention).
#
# NOBODY IS A LIKENESS here either, in a different sense than the reference
# project: these are not individual idols but entire GROUPS, drawn as the
# house stick-figure build with no distinguishing faces. No scene labels a
# figure with a member's name.
ROLES = ["SHINee", "EXO", "BTS"]
RESERVED = [
    ("DEEP INDIGO",  f"the group this scene names as {ROLES[0]}"),
    ("DEEP MAGENTA", f"the group this scene names as {ROLES[1]}"),
    ("GRASS GREEN",  f"the group this scene names as {ROLES[2]}"),
]
RESERVED_NAMES = [c for c, _ in RESERVED]

COMPANY = "CHARCOAL GRAPHITE GREY"
COMPANY_OBJECTS = "the company buildings, the ground line, the bet-board scoreboard and the chart boards"

# Three accent colours, one per door/gate motif, each matched to a needle in
# check_frames.py's OBJECT_COLOURS-equivalent table (added there for this
# project). Each belongs to exactly one motif and nothing else, same principle
# as the reference project's single ACCENT - generalised to three because this
# video's whole spine is three doors, not one money pipe.
TORII_ACCENT    = "CORAL RED"
MOONGATE_ACCENT = "MUTED GOLD"
BTSDOOR_ACCENT  = "PEARL AQUA BLUE"
ACCENTS = {"torii": TORII_ACCENT, "moongate": MOONGATE_ACCENT, "btsdoor": BTSDOOR_ACCENT}
ACCENT_OBJECTS = {
    "torii":    "the torii-style gate",
    "moongate": "the round moon-gate",
    "btsdoor":  "BTS's glowing borderless doorway",
}

GROUNDS = ["soft sky blue", "pale dusty rose", "soft lavender",
           "pale mint", "pale primrose yellow", "pale peach"]

CLASH = {
    "soft sky blue":        ["DEEP INDIGO", "PEARL AQUA BLUE"],
    "pale dusty rose":      ["DEEP MAGENTA", "CORAL RED"],
    "soft lavender":        ["DEEP INDIGO"],
    "pale mint":            ["GRASS GREEN", "PEARL AQUA BLUE"],
    "pale primrose yellow": ["MUTED GOLD"],
    "pale peach":           ["CORAL RED", "MUTED GOLD"],
}


# ---------------------------------------------------------------------------
# RESERVED-COLOUR GUARDS
# ---------------------------------------------------------------------------

def _lownames():
    return ", ".join(n.lower() for n in RESERVED_NAMES)


def _accentnames():
    return ", ".join(c.lower() for c in ACCENTS.values())


def _notthem():
    return ", ".join(f"NOT {ROLES[i]} in {RESERVED_NAMES[i].lower()}"
                     for i in range(len(ROLES)))


def RES():
    bits = ["RESERVED COLOURS, do not break these: "]
    bits.append("; ".join(f"{c} belongs ONLY to {who}" for c, who in RESERVED))
    bits.append(f"; {COMPANY} belongs ONLY to {COMPANY_OBJECTS} and is NEVER "
                "a jacket colour; " +
                "; ".join(f"{c} belongs ONLY to {ACCENT_OBJECTS[k]} and is "
                          "NEVER a garment" for k, c in ACCENTS.items()) + ". ")
    bits.append("No crowd or background figure may wear " + _lownames()
                + f", {COMPANY.lower()} or " + _accentnames()
                + " - they wear ONLY colours from this CLOSED list and nothing "
                "else at all: " + FREE + ". That list is EXHAUSTIVE - if a "
                "colour is not on it, do not put it on a figure. In particular "
                "no figure other than the ones this scene names may be " + NEAR +
                ". A crowd should be visibly varied across the allowed list "
                "rather than all one colour. ")
    bits.append("This applies to EVERY GARMENT, not just jackets: the CLOSED "
                "list above governs an unnamed figure's JACKET, its TROUSERS "
                "and its SHOES alike, and all three must be colours from that "
                "list. Trousers are the usual place this slips - no figure may "
                "be given " + NEAR + " TROUSERS. "
                "THE NAMED GROUP'S TROUSERS ARE THE SINGLE MOST COMMON "
                "MISTAKE, so read this twice: a figure named as part of a "
                "reserved-colour group wears that colour ON ITS JACKET ONLY. "
                "Its TROUSERS and its SHOES must be picked from this CLOSED "
                "list and nothing else at all: " + FREE + ". Its trousers are "
                "NOT " + NEAR + ", and in particular they are never a darker "
                "or lighter shade of its own jacket colour and never the "
                "colour reserved for a DIFFERENT named group. A named group's "
                "figures therefore have quiet neutral trousers, every single "
                "time. Each reserved colour appears on the figures named as "
                "wearing it, on their JACKETS, and nowhere else in the frame "
                "at all.")
    return "".join(bits)


def NOCAST():
    return ("This scene contains NO named group, so not one figure in it may "
            "wear " + _lownames()
            + f", {COMPANY.lower()} or " + _accentnames() + " on any garment - "
            "not on a jacket, not on trousers, not on shoes. Every figure "
            "wears ONLY colours from this CLOSED list and nothing else at "
            "all: " + FREE + ". That list is EXHAUSTIVE - if a colour is not "
            "on it, do not put it on a figure. The group should be visibly "
            "varied across the allowed list rather than all one colour. "
            f"{COMPANY} stays reserved for {COMPANY_OBJECTS} and each accent "
            "colour for its own motif, and none of them is ever a jacket "
            "colour.")


def NOOBJ(present=()):
    """The reserved-colour guard for scenes with NO FIGURES AT ALL.

    `present` is the subset of {'torii', 'moongate', 'btsdoor'} this scene
    actually draws. An "X belongs only to Y" sentence NAMES Y, and a frame
    with no Y draws one anyway (pin-every-object-colour.md) - so each absent
    gate motif is explicitly denied, not just left unmentioned, the same fix
    seventeen-paid-for-gaze needed for its coins.
    """
    present = set(present)
    out = ("There are no people in this drawing, so the reserved colours "
           "apply to the OBJECTS: not one object in this frame may be "
           + _lownames() + f". {COMPANY} belongs only to {COMPANY_OBJECTS}. ")
    for key, colour in ACCENTS.items():
        if key in present:
            out += (f"{colour} belongs only to {ACCENT_OBJECTS[key]}, which "
                    "this scene does draw. ")
        else:
            out += (f"THERE IS NO {key.upper()} IN THIS DRAWING, and NOTHING "
                    f"IN THIS DRAWING IS {colour}. Do not draw "
                    f"{ACCENT_OBJECTS[key]} anywhere in this frame. ")
    out += ("Every other object is drawn in the colour this scene gives it, "
            "or in a quiet neutral, and never in a colour reserved for a "
            "group or a gate.")
    return out


def PLAIN(word, desc=""):
    return (f"exactly {word} small plain figures{desc}. NONE OF THESE "
            f"{word.upper()} FIGURES BELONGS TO A NAMED GROUP: they are "
            "anonymous background figures, and not one of them wears "
            + _lownames() + " on a jacket, on trousers or on shoes. In "
            "particular they are " + _notthem() + " - they are strangers. "
            "Their jackets take ordinary varied colours from the closed "
            "free list and nothing else.")


def CROWD(extra=""):
    return (ROWOF("many", extra) + ". NONE OF THESE FIGURES BELONGS TO A "
            "NAMED GROUP: they are anonymous background figures, and not one "
            "of them wears " + _lownames() + " on a jacket, on trousers or on "
            "shoes. In particular this row is " + _notthem() + " - they are "
            "strangers. Their jackets take ordinary varied colours from the "
            "closed free list and nothing else")


# ---------------------------------------------------------------------------
# LITERAL TEXT (the departure from NOWORDS - see module docstring)
# ---------------------------------------------------------------------------

def LABEL(carrier, text):
    """One piece of literal, legible text rendered in the frame.

    Grants and bounds the exception at once: the named carrier gets the
    named text, spelled exactly, and - because this replaces NOWORDS rather
    than joining it - the sentence below is what stops the model scattering
    extra writing elsewhere once the general ban is lifted for this beat.
    """
    return (f'The {carrier} carries the following text, lettered by hand in '
            f'plain blocky capital letters, legible and spelled EXACTLY as '
            f'given, with no other letters added, dropped or changed: '
            f'"{text}". The lettering is in the same wobbly hand-drawn ink '
            f'style as the rest of the illustration, not a printed or '
            f'digital font. Nowhere else in this frame is there any other '
            f'text, caption or writing of any kind - this is the ONLY text '
            f'anywhere in the drawing.')


def WORDS(labels, extra_nowords=True):
    """Compose the word-clause for a beat: its LABEL()s, joined.

    `extra_nowords` restates, after the labels, that there is no OTHER text -
    kept as a second, differently-worded sentence (not a repeat of NOWORDS,
    which forbids ALL text) so a scene with two labelled carriers cannot grow
    a third, uninvited one.
    """
    if not labels:
        return NOWORDS
    out = " ".join(LABEL(carrier, text) for carrier, text in labels)
    if extra_nowords:
        out += (" Other than the text named above, there is NO other writing, "
                "lettering or number anywhere else in this frame.")
    return out


# ---------------------------------------------------------------------------
# THE CAST
# ---------------------------------------------------------------------------
# Three groups, described ONE WAY and reused verbatim wherever they appear.
# Nobody is a likeness: every figure is the house stick-figure build, with
# only a jacket colour and group membership distinguishing it. No scene
# labels a figure with a member's name.

def SHINEE(desc=""):
    return (f"exactly five figures in {RESERVED[0][0]} jackets{desc}. "
            "Their trousers and shoes are quiet neutral colours from the "
            "closed free list and are NOT " + NEAR + ". They have the same "
            "plain white circle heads as every other figure, drawn the same "
            "as each other, and not one of them is labelled with a name")


def EXO(word, desc=""):
    """EXO's figure count changes once Kris/Luhan/Tao leave (beat 29 on)."""
    return (f"exactly {word} figures in {RESERVED[1][0]} jackets{desc}. "
            "Their trousers and shoes are quiet neutral colours from the "
            "closed free list and are NOT " + NEAR + ". They have the same "
            "plain white circle heads as every other figure, drawn the same "
            "as each other, and not one of them is labelled with a name")


def EXO_GROUP(desc=""):
    """Uncounted EXO, for the pre-2014 twelve-member beats.

    Above about ten, an exact count is not reliably achievable
    (docs/prompting.md 29) - inherited as PERFORMER_GROUP from
    newjeans-optional-floor. Used ONLY where the beat's point is "a large
    group", not a specific number.
    """
    return (f"a loose group of figures in {RESERVED[1][0]} jackets{desc}, "
            "about a dozen of them. They are a group, and NO PARTICULAR "
            "NUMBER OF THEM IS INTENDED: do not try to make them come to "
            "any specific count. Their trousers and shoes are quiet "
            "neutral colours from the closed free list and are NOT " + NEAR +
            ". Not one of them is labelled with a name.")


def BTS(desc=""):
    return (f"exactly seven figures in {RESERVED[2][0]} jackets{desc}. "
            "Their trousers and shoes are quiet neutral colours from the "
            "closed free list and are NOT " + NEAR + ". They have the same "
            "plain white circle heads as every other figure, drawn the same "
            "as each other, and not one of them is labelled with a name")


# ---------------------------------------------------------------------------
# THE MOTIFS
# ---------------------------------------------------------------------------
# Each motif pins its own colour, because an unpinned object takes a reserved
# cast colour whenever nothing else in the frame is using it.

SMTOWER = ("one single large flat rectangular " + COMPANY + " building shape, "
           "tall and narrow, with a flat roofline and a plain doorway opening "
           "cut into the front, drawn with wobbly black outlines and no "
           "windows and no markings anywhere on it unless a label is named "
           "for it")

BIGHIT = ("one single small flat rectangular " + COMPANY + " building shape, "
          "short and cramped, with a flat roofline and a plain doorway "
          "opening cut into the front, drawn with wobbly black outlines and "
          "no windows and no markings anywhere on it unless a label is named "
          "for it")

# The torii-style gate. A simple two-post, two-crossbar silhouette - the one
# widely recognised shape, kept flat and plain like every other object here.
TORII = ("one single flat " + TORII_ACCENT + " torii-style gate, drawn as two "
         "plain upright posts with one straight crossbar near the top and a "
         "second shorter straight crossbar just below it, with wobbly black "
         "outlines, standing alone on the ground line with open sky visible "
         "through the gap between the posts and no wall or fence attached to "
         "either side of it")

# The moon-gate. A plain circular opening cut into a short curved wall
# section, split down the middle when EXO-K/EXO-M need distinguishing.
MOONGATE = ("one single flat " + MOONGATE_ACCENT + " moon-gate, drawn as a "
            "plain circular opening cut into a short, low, curved wall "
            "section, with wobbly black outlines, standing alone on the "
            "ground line with open sky visible through the circular opening")

# BTS's doorway. Deliberately NOT a gate: no posts, no crossbar, no wall, no
# frame of any kind - the whole point of the video's visual spine.
BTSDOOR = ("one single glowing rectangular patch of soft " + BTSDOOR_ACCENT +
           " light floating just above the ground line, with a gently "
           "blurred, undefined edge rather than a hard outline. It has "
           "ABSOLUTELY NO visible frame, NO border, NO posts, NO crossbar, "
           "NO arch, NO wall and NO structure of any kind around or behind "
           "it - it is light alone, unlike the torii gate and the moon-gate, "
           "which are both built from a hard black-outlined structure. Do "
           "not give this glow straight edges, a rectangle outline, or any "
           "architectural framing")

SCOREBOARD = ("one single flat " + COMPANY + " scoreboard, drawn as a plain "
              "wide rectangle standing on two short legs, with a single "
              "straight black line down its centre dividing it into a left "
              "half and a right half, and wobbly black outlines")

CHARTBOARD = ("one single flat " + COMPANY + " chart board, drawn as a plain "
              "upright rectangle on a thin stand, with a few short horizontal "
              "bars of varying length rising from its base like a simple bar "
              "chart, drawn flat with wobbly black outlines")

TROPHY = ("one single flat WARM BROWN trophy shape, drawn as a plain cup on "
          "a short stem and a small square base, with wobbly black outlines "
          "and no engraving unless a label is named for it")

LAPTOP = ("one single flat " + COMPANY + " laptop shape, drawn as a plain "
          "open rectangle screen hinged to a flat rectangle base, with "
          "wobbly black outlines and a plain lighter rectangle for the "
          "screen's glow")

TALLYBOARD = ("one single flat WARM CHOCOLATE board, drawn as a plain "
              "upright rectangle with wobbly black outlines, with its "
              "surface left otherwise blank except for whatever tally marks "
              "or name a label asks for")

ALBUM = ("one single flat DEEP OLIVE square album sleeve, drawn lying flat "
         "or standing on its edge, with wobbly black outlines and a plain "
         "lighter square inset near its centre, and no other markings unless "
         "a label is named for it")

GLOBE = ("one single flat SOFT LILAC globe or world map shape, drawn as a "
         "plain circle or a plain wide rectangle with a few simple curved "
         "continent outlines on it in the same flat colour family, wobbly "
         "black outlines, and no country names or borders drawn as writing")
