# -*- coding: utf-8 -*-
# Reusable clause constants for stray-kids-kept-the-noise (KP-111), style-3.
#
# FIG, FB(), NOWORDS, WORDS(), SPARSE, COUNT_NEIGHBOURS, countphrase(), ROW()
# and COUNTROW() are copied BYTE-IDENTICALLY from exo-survived-everything's
# gen/clauses.py, the most recent shipped style-3 build (itself inherited from
# exo-blueprint-problem and the shinee line). They describe how figures and
# generic objects are drawn and carry no cast-specific content.
#
# RESERVED: the three members this script FOLLOWS across beats - the three
# who write the songs (3RACHA). Bang Chan is the protagonist (Australia, the
# audition, the seven-year wait, choosing the members, "noise as a weapon");
# Changbin and Han appear with him every time the script says who writes the
# music (beats 4, 11, 25, 43, 48). Lee Know and Felix are named for the
# survival-show cut (16-17) and Lee Know again for enlistment (52), but they
# are never followed as individuals beat to beat, so they are drawn in free
# colours like everyone else. Woojin is named once.
#
# The three colours are the DEEP INDIGO / SCARLET RED / GRASS GREEN set that
# lee-soo-man-return and newjeans-optional-floor already shipped with, so
# bin/check_frames.py's predicates for all three are measured on real frames,
# not guessed. The grounds and the CLASH table are that same proven set.
#
# FREE is colourful on purpose ([[imagery-colourful-not-drab]]), not a run of
# beiges, and holds nothing in the red/pink, blue/indigo or green families
# that the three predicates look for.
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


FREE = ("soft lilac, dusty plum, pale sage, warm butterscotch, warm brown, soft peach")

# What no unnamed figure may wear: everything near the three cast colours.
NEAR = ("red, scarlet, crimson, coral, pink, rose, blue, navy, indigo, cobalt, denim, "
        "green, grass, emerald, lime, olive, teal")

RESERVED = [
    ("DEEP INDIGO", "the leader"),
    ("SCARLET RED", "the second songwriter"),
    ("GRASS GREEN", "the third songwriter"),
]
RESERVED_NAMES = [c[0] for c in RESERVED]
RESERVED_LOWER = [c[0].lower() for c in RESERVED]

GROUNDS = ["soft sky blue", "pale dusty rose", "soft lavender", "pale aqua",
           "pale primrose yellow", "pale apricot"]
# Ground -> reserved colours that must not stand on it (a jacket on a
# same-family ground vanishes, and check_frames reads ground leak as a jacket).
CLASH = {
    "soft sky blue":        ["DEEP INDIGO"],
    "pale dusty rose":      ["SCARLET RED"],
    "soft lavender":        ["DEEP INDIGO"],
    "pale aqua":            ["GRASS GREEN"],
    "pale primrose yellow": [],
    "pale apricot":         ["SCARLET RED"],
}


def RES(names):
    """names: the reserved colours this scene actually draws."""
    who = "; ".join(f"{c} belongs ONLY to the one figure this scene names as {w}"
                    for c, w in RESERVED if c in names)
    absent = [c for c in RESERVED_NAMES if c not in names]
    ab = ""
    if absent:
        ab = (" " + " and ".join(absent) + " " + ("does" if len(absent) == 1 else "do")
              + " not appear anywhere in this frame at all, on any figure or object.")
    return ("RESERVED COLOURS, do not break these: " + who + "." + ab +
            " No crowd or background figure may wear " + ", ".join(RESERVED_LOWER) +
            " - they wear ONLY colours from this CLOSED list and nothing else at all: " + FREE +
            ". That list is EXHAUSTIVE - if a colour is not on it, do not put it on a figure. In "
            "particular no figure other than the ones this scene names may be " + NEAR + ". This "
            "applies to EVERY GARMENT, not just jackets: an unnamed figure's JACKET, TROUSERS and "
            "SHOES must all be colours from that list. THE NAMED FIGURES' TROUSERS ARE THE MOST "
            "COMMON MISTAKE: a figure named as wearing a reserved jacket colour wears it ON ITS "
            "JACKET ONLY; its trousers and shoes are picked from the CLOSED list (" + FREE + "), "
            "never a shade of its own jacket colour and never another named figure's colour. Each "
            "reserved colour appears EXACTLY ONCE in the frame, on the jacket of the one figure "
            "named as wearing it, and nowhere else at all.")


def NOCAST():
    return ("This scene contains NO named cast member, so not one figure in it may wear "
            + ", ".join(RESERVED_LOWER) + " on any garment - not on a jacket, not on trousers, not "
            "on shoes. Every figure wears ONLY colours from this CLOSED list and nothing else at "
            "all: " + FREE + ". That list is EXHAUSTIVE - if a colour is not on it, do not put it on "
            "a figure, and no figure may be " + NEAR + ". The group should be visibly varied across "
            "the allowed list rather than all one colour.")


def NOOBJ():
    return ("There are no people in this drawing at all, and no figure of any kind appears anywhere "
            "in the frame. No object in it is " + ", ".join(RESERVED_LOWER) + ".")


# ---- the three tracked members ----
# Real names never go into a prompt (the model reaches for a likeness or
# writes the name as text) - each is a role label. Colour does the identifying,
# as in every style-3 project. DEEP INDIGO = Bang Chan, SCARLET RED = Changbin,
# GRASS GREEN = Han.
BC = ("one figure in a DEEP INDIGO jacket, a young man with short flat solid black hair, the leader")
CB = ("one figure in a SCARLET RED jacket, a young man with short flat solid black hair, slightly "
      "shorter and broader than the others, the second songwriter")
HAN = ("one figure in a GRASS GREEN jacket, a young man with short flat solid black hair, the third songwriter")
TRIO = (BC + "; " + CB + "; and " + HAN)
# Use TRIO_ONLY when the three are the whole cast of the frame.
TRIO_ONLY = (TRIO + " - exactly three figures, these three and no one else, count them carefully, "
             "three figures, not two and not four")
