# -*- coding: utf-8 -*-
# Reusable clause constants for tvxq-three-restarts (KP-109), style-3.
#
# FIG, SPARSE, FB(), NOWORDS, WORDS() and countphrase() are copied from
# exo-survived-everything's gen/clauses.py (the shared Style 3 library that
# project inherited from exo-blueprint-problem and the SHINee projects). They
# describe how figures and generic objects are drawn and carry no cast content.
#
# CAST. Two people are tracked through the whole story and earn a colour:
# YUNHO (DEEP INDIGO) and CHANGMIN (GRASS GREEN) - the two members who stay
# through all three restarts. Jaejoong, Yoochun and Junsu are named once
# (beat 36) and leave; they are drawn as a COUNTED group of three in free
# colours, never individually distinguished, so none of them earns a colour.
# Both reserved cast colours already have measured predicates in
# bin/check_frames.py's registry (DEEP INDIGO, GRASS GREEN), and neither was
# used by the two most recent style-3 builds (exo-survived-everything:
# SLATE BLUE; exo-cbx-two-verdicts: FOREST GREEN/DEEP PLUM).
#
# CHARCOAL GRAPHITE GREY is reserved for SM's building and contract paper
# only, the shared convention across the SM-agency projects.
#
# WHY NOT SCARLET RED for anyone: TVXQ's fandom colour is red, and the closing
# beats draw a sea of red lightsticks. A red cast jacket would make every
# lightstick an "unexpected cast colour" hit and make the jacket unfindable.
# Red here is a PROP colour (lightsticks), never a person's.
#
# COLOURFUL, NOT DRAB ([[imagery-colourful-not-drab]]): the free list and the
# grounds are saturated-but-soft, no run of beiges. No free colour and no
# ground sits in either cast colour's family: nothing green or olive (GRASS
# GREEN's predicate is g>85, g-r>30, g-b>30 - an olive drab uniform passes
# it, which is why the military beats use KHAKI SAND, not olive), and nothing
# navy/indigo/dark blue (DEEP INDIGO's is b-r>18, r<85).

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
FREE = ("warm coral, golden amber, dusty plum, warm terracotta, bright marigold, rose pink")

YUNHO_C = "DEEP INDIGO"
CHANGMIN_C = "GRASS GREEN"
COMPANY = "CHARCOAL GRAPHITE GREY"

RESERVED = [
    (YUNHO_C, "Yunho"),
    (CHANGMIN_C, "Changmin"),
    (COMPANY, "SM's building and contract paper"),
]
RESERVED_NAMES = [c[0] for c in RESERVED]
CAST_COLOURS = [YUNHO_C, CHANGMIN_C]

# Grounds: pale, colourful, varied; none grey.
GROUNDS = ["pale peach", "soft lavender", "pale sky blue", "warm butter yellow",
           "blush pink", "pale aqua", "pale apricot", "soft periwinkle"]
# Three cool grounds (sky blue, aqua, periwinkle) because the five-member
# lineup wears amber, plum and rose with marigold/coral trousers, which rules
# out every warm ground. All three are pale: DEEP INDIGO's predicate needs
# r<85 and GRASS GREEN's needs g-b>30, which no pale tint satisfies.
# A ground is swapped if a scene's own drawn colours would vanish into it.
CLASH = {
    "pale peach": ["warm coral", "warm terracotta"],
    "soft lavender": ["dusty plum"],
    "warm butter yellow": ["golden amber", "bright marigold"],
    "blush pink": ["rose pink", "warm coral"],
    "pale apricot": ["warm terracotta", "golden amber", "bright marigold"],
    "pale sky blue": [],
    "pale aqua": [],
    "soft periwinkle": [],
}

NEAR = ("blue, navy, indigo, denim, cobalt, royal blue, violet, purple-blue, "
        "green, olive, khaki green, lime, emerald, forest green, mint, teal, "
        "grey, charcoal, graphite, silver, black")


def RES():
    return ("RESERVED COLOURS, do not break these: DEEP INDIGO belongs ONLY to the one figure this "
            "scene names as wearing a DEEP INDIGO jacket, and GRASS GREEN belongs ONLY to the one figure "
            "this scene names as wearing a GRASS GREEN jacket. CHARCOAL GRAPHITE GREY belongs ONLY to "
            "the company building and contract paper where this scene names them and is NEVER a jacket "
            "colour. Every OTHER figure wears ONLY colours from this CLOSED list and nothing else at "
            f"all: {FREE}. That list is EXHAUSTIVE - if a colour is not on it, do not put it on a "
            f"figure. In particular no other figure may be {NEAR}. This applies to EVERY GARMENT, not "
            "just jackets: an unnamed figure's jacket, trousers and shoes all come from that list. THIS "
            "ALSO BINDS THE NAMED FIGURES: the DEEP INDIGO figure's trousers and shoes are a free colour, "
            "never green; the GRASS GREEN figure's trousers and shoes are a free colour, never indigo or "
            "blue. DEEP INDIGO appears EXACTLY ONCE in the frame, on one jacket, and GRASS GREEN appears "
            "EXACTLY ONCE, on one jacket, and neither appears anywhere else at all - not on a prop, not "
            "on the floor, not in the background.")


def NOCAST():
    return ("This scene contains NO named cast member, so not one figure in it may wear deep indigo, "
            "grass green or charcoal graphite grey on any garment - not on a jacket, not on trousers, "
            f"not on shoes. Every figure wears ONLY colours from this CLOSED list and nothing else at "
            f"all: {FREE}. That list is EXHAUSTIVE - if a colour is not on it, do not put it on a "
            f"figure; in particular no figure may be {NEAR}. The group should be visibly varied across "
            "the allowed list rather than all one colour.")


def NOOBJ():
    return ("There are no people in this drawing at all, and no figure of any kind appears anywhere "
            "in the frame. Nothing in it is deep indigo or grass green.")


def FB(colour):
    """Full-bleed clause. docs/prompting.md 13: naming the specific colour is what
    makes it hold."""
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
    """Readable text, whitelisted exactly ([[incorporate-text-in-frames]]).
    Each item is the literal text, rendered in bold black capitals."""
    q = [f'"{x}"' for x in w]
    if len(q) == 1:
        return (f"The only writing in the drawing is {q[0]}, spelled exactly like that in clear bold "
                "black hand-lettered capitals, and there is no other writing, letter or number of any "
                "kind anywhere.")
    return ("The only writing in the drawing is " + ", ".join(q[:-1]) + f" and {q[-1]}, each spelled "
            "exactly like that in clear bold black hand-lettered capitals, each appearing once where the "
            "scene places it, and there is no other writing, letter or number of any kind anywhere.")


SPARSE = ("EVERY OBJECT IS DRAWN FLAT AND SIMPLE, in the same naive storybook hand as the figures: plain "
          "flat blocks of colour inside wobbly black outlines. Objects must NOT be drawn realistically "
          "and must NOT be more detailed than the people - no engraving, no etching, no fine crosshatched "
          "metal texture, no photographic shading, no chrome, no gloss, no highlights, no perspective "
          "rendering. Keep the composition sparse and mostly empty. Do not add extra buildings, "
          "trees, hills, clouds, furniture, landscape or crowd detail that this scene has not asked for. "
          "Everything must sit well inside the frame with clear margins on all four sides, nothing "
          "touching or running off any edge.")

COUNT_NEIGHBOURS = {
    "one": ("zero", "two"), "two": ("one", "three"), "three": ("two", "four"),
    "four": ("three", "five"), "five": ("four", "six"), "six": ("five", "seven"),
    "seven": ("six", "eight"),
}
NUMWORD = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven"}


def countphrase(word):
    a, b = COUNT_NEIGHBOURS[word]
    return f"count them carefully, {word} figures, not {a} and not {b}."


# ---- the two tracked members, written out in full every time -------------

YUNHO = ("one figure in a DEEP INDIGO jacket with marigold trousers, a young man with short flat solid "
         "black hair")
CHANGMIN = ("one figure in a GRASS GREEN jacket with warm coral trousers, a young man with short flat "
            "solid black hair, a little taller than average")
DUO = YUNHO + ", and beside him " + CHANGMIN


def FIVE(where):
    """The five-member lineup. Two cast figures plus three free-colour members."""
    return ("exactly FIVE figures standing in a single row " + where + ": in the middle " + YUNHO +
            "; beside him " + CHANGMIN + "; and three more young men with short flat solid black hair, "
            "one in a golden amber jacket, one in a dusty plum jacket and one in a rose pink jacket - "
            + countphrase("five"))


def TWO(where):
    return ("exactly TWO figures " + where + ": " + DUO + " - " + countphrase("two") +
            " No other figure stands anywhere near them.")


# ---- props, colour pinned ------------------------------------------------

SM_BUILDING = ("one single flat tall rectangular CHARCOAL GRAPHITE GREY building shape with wobbly black "
               "outlines, a plain doorway at its base and no windows")
CONTRACT = ("one single flat sheet of CHARCOAL GRAPHITE GREY paper with wobbly black outlines lying on a "
            "small warm terracotta desk, with a thin black line for a signature and no readable writing")
MAP_KR_JP = ("a simple flat map with two land shapes on a pale sea: on the LEFT, the Korean peninsula "
             "drawn as one tall narrow upright land shape pointing downward, filled golden amber; on the "
             "RIGHT, the islands of Japan drawn as a long thin curved chain of four land shapes arcing "
             "from top right down to bottom centre, filled rose pink; open sea between them")
QMARK = "one large black question mark, drawn with a thick wobbly hand-drawn outline and filled bright marigold"
STAIRS = ("one single flat staircase of exactly seven wide steps climbing from the lower left of the frame "
          "to the upper right, each step warm terracotta with a wobbly black outline")
STEPS3 = ("three flat podium blocks standing side by side on one ground line, each one taller than the "
          "one before from left to right, the first golden amber, the second warm coral, the third bright "
          "marigold, marked on their fronts with the numbers 1, 2 and 3 in order")
LIGHTSTICK = ("a small flat lightstick: a short straight white handle topped with a round glowing BRIGHT "
              "RED ball")
