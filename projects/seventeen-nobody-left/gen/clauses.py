# -*- coding: utf-8 -*-
# Reusable clause constants for seventeen-nobody-left (KP-110), style-3.
#
# FIG, FB(), NOWORDS, WORDS() and SPARSE are copied byte-for-byte from
# tvxq-three-restarts' gen/clauses.py, which copied them from
# exo-survived-everything (the shared Style 3 library). They describe how
# figures and generic objects are drawn and carry no cast content.
#
# CAST. SEVENTEEN has thirteen members, but the script only FOLLOWS three of
# them across beats: WOOZI (the music) and HOSHI (the dances), whose
# enlistment is the crisis, and S.COUPS (the leader: the 2023 injury, leads
# the nine-member tour, makes the renewal announcement). Each earns a colour
# that already has a measured predicate in bin/check_frames.py's registry:
#   WOOZI   DEEP INDIGO
#   HOSHI   GRASS GREEN
#   S.COUPS SCARLET RED
# The other ten members are never individually distinguished: they are a
# COUNTED crowd in free colours. Thirteen is over the ten-figure ceiling, so
# a full group is always drawn as SEVENTEEN's own three teams (4 + 5 + 4), each
# group pinned separately and led by its cast member.
#
# CHARCOAL GRAPHITE GREY is reserved for contract paper only.
#
# COLOURFUL, NOT DRAB ([[imagery-colourful-not-drab]]). No free colour and no
# ground sits in a cast colour's family: nothing red/crimson (SCARLET RED's
# predicate is r-g>70, g<85: a terracotta or brick darkens into it, so no
# terracotta and no coral either - a coral jacket would also make S.Coups
# hard to find), nothing green or olive (GRASS GREEN g-r>30, g-b>30), nothing
# navy/indigo (DEEP INDIGO r<85, b-r>18). Military kit is KHAKI SAND, which is
# yellow-brown (g<r) and passes none of them.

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


# docs/prompting.md 18: the free list must be CLOSED or it reads as a suggestion.
FREE = "golden amber, dusty plum, bright marigold, rose pink, soft lilac, tangerine orange"

WOOZI_C = "DEEP INDIGO"
HOSHI_C = "GRASS GREEN"
SCOUPS_C = "SCARLET RED"
PAPER = "CHARCOAL GRAPHITE GREY"

RESERVED = [
    (WOOZI_C, "Woozi"),
    (HOSHI_C, "Hoshi"),
    (SCOUPS_C, "S.Coups"),
    (PAPER, "contract paper"),
]
RESERVED_NAMES = [c[0] for c in RESERVED]
CAST = {"W": WOOZI_C, "H": HOSHI_C, "S": SCOUPS_C}

# Grounds: pale, colourful, varied; none grey, none beige.
GROUNDS = ["pale peach", "soft lavender", "pale sky blue", "warm butter yellow",
           "blush pink", "pale aqua", "pale apricot", "soft periwinkle"]
# A ground is skipped when a scene's own drawn colours would vanish into it.
# Pale sky blue and pale aqua clash with nothing on the free list, which is
# what lets the thirteen-member frames (every free colour present) land.
CLASH = {
    "pale peach": ["tangerine orange"],
    "soft lavender": ["soft lilac", "dusty plum"],
    "warm butter yellow": ["golden amber", "bright marigold"],
    "blush pink": ["rose pink"],
    "pale apricot": ["tangerine orange", "golden amber"],
    "soft periwinkle": ["soft lilac"],
    "pale sky blue": [],
    "pale aqua": [],
}

NEAR = ("red, crimson, scarlet, cherry, brick, terracotta, coral, maroon, "
        "blue, navy, indigo, denim, cobalt, royal blue, violet, purple-blue, "
        "green, olive, khaki green, lime, emerald, forest green, mint, teal, "
        "grey, charcoal, graphite, silver, black")

_WHO = {"W": "Woozi", "H": "Hoshi", "S": "S.Coups"}


def RES(present):
    """Guard for a scene with cast members in it. present: e.g. 'WHS', 'S'."""
    here = [CAST[k] for k in "WHS" if k in present]
    gone = [CAST[k] for k in "WHS" if k not in present]
    s = "RESERVED COLOURS, do not break these: "
    s += " ".join(f"{c} belongs ONLY to the one figure this scene names as wearing a {c} jacket."
                  for c in here)
    if gone:
        g = " and ".join(c.lower() for c in gone)
        s += (" " + g[0].upper() + g[1:] +
              " must not appear anywhere in this drawing at all, on any figure or object.")
    s += (" CHARCOAL GRAPHITE GREY belongs ONLY to contract paper where this scene names it and is "
          "NEVER a jacket colour. Every OTHER figure wears ONLY colours from this CLOSED list and "
          f"nothing else at all: {FREE}. That list is EXHAUSTIVE - if a colour is not on it, do not put "
          f"it on a figure. In particular no other figure may be {NEAR}. This applies to EVERY GARMENT, "
          "not just jackets: an unnamed figure's jacket, trousers and shoes all come from that list. "
          "THIS ALSO BINDS THE NAMED FIGURES: their trousers and shoes are the free colour the scene "
          "names, never a reserved colour. ")
    s += " ".join(f"{c} appears EXACTLY ONCE in the frame, on one jacket, and nowhere else at all - "
                  "not on a prop, not on the floor, not in the background." for c in here)
    return s


def NOCAST():
    return ("This scene contains NO named cast member, so not one figure in it may wear deep indigo, "
            "grass green, scarlet red or charcoal graphite grey on any garment - not on a jacket, not "
            "on trousers, not on shoes. Every figure wears ONLY colours from this CLOSED list and "
            f"nothing else at all: {FREE}. That list is EXHAUSTIVE - if a colour is not on it, do not "
            f"put it on a figure; in particular no figure may be {NEAR}. The group should be visibly "
            "varied across the allowed list rather than all one colour.")


def NOOBJ():
    return ("There are no people in this drawing at all, and no figure of any kind appears anywhere "
            "in the frame. Nothing in it is deep indigo, grass green or scarlet red.")


COUNT_NEIGHBOURS = {
    "one": ("zero", "two"), "two": ("one", "three"), "three": ("two", "four"),
    "four": ("three", "five"), "five": ("four", "six"), "six": ("five", "seven"),
    "seven": ("six", "eight"), "eight": ("seven", "nine"), "nine": ("eight", "ten"),
    "twelve": ("eleven", "thirteen"), "thirteen": ("twelve", "fourteen"),
}
NUMWORD = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven",
           8: "eight", 9: "nine", 12: "twelve", 13: "thirteen"}
# Totals of ten or more are only allowed when split into pinned groups of at
# most five (gen_scenes.py audits this).
SPLIT_FLOOR = 10


def countphrase(word):
    a, b = COUNT_NEIGHBOURS[word]
    return f"count them carefully, {word} figures, not {a} and not {b}."


# ---- the three tracked members, written out in full every time -----------
# Distinct trousers and distinct activities in every shared frame, so no two
# of them read as a couple ([[two-figures-read-as-a-couple]]).

WOOZI = ("one figure in a DEEP INDIGO jacket with bright marigold trousers, a young man with short flat "
         "solid black hair, a little shorter than the others")
HOSHI = ("one figure in a GRASS GREEN jacket with dusty plum trousers, a young man with short flat "
         "solid black hair")
SCOUPS = ("one figure in a SCARLET RED jacket with golden amber trousers, a young man with short flat "
          "solid black hair")


def _team(side, k, lead, others):
    w = NUMWORD[k]
    return (f"{side}, a group of exactly {w.upper()} figures standing close together: {lead}, and "
            f"{NUMWORD[len(others)]} more young men with short flat solid black hair in a "
            + ", a ".join(f"{c} jacket" for c in others[:-1]) + f" and a {others[-1]} jacket.")


HIPHOP_REST = ["golden amber", "soft lilac", "tangerine orange"]
VOCAL_REST = ["rose pink", "bright marigold", "dusty plum", "golden amber"]
PERF_REST = ["tangerine orange", "rose pink", "soft lilac"]


def TEAMS(where):
    """All thirteen, as SEVENTEEN's own three teams: 4 + 5 + 4."""
    return ("exactly THIRTEEN figures in total " + where + ", standing in three separate small groups "
            "on one ground line with a clear gap between the groups - " + countphrase("thirteen") +
            " " + _team("On the LEFT", 4, SCOUPS, HIPHOP_REST) +
            " " + _team("In the MIDDLE", 5, WOOZI, VOCAL_REST) +
            " " + _team("On the RIGHT", 4, HOSHI, PERF_REST))


def NINE(where):
    """The nine who toured: S.Coups plus eight free-colour members, 5 + 4."""
    return ("exactly NINE figures in total " + where + ", in two rows - " + countphrase("nine") +
            " The FRONT row is a group of exactly FIVE figures: " + SCOUPS + " in the middle, and four "
            "more young men with short flat solid black hair in a golden amber jacket, a rose pink "
            "jacket, a soft lilac jacket and a tangerine orange jacket. The BACK row, standing a little "
            "higher behind them, is a group of exactly FOUR figures: four young men with short flat "
            "solid black hair in a bright marigold jacket, a dusty plum jacket, a golden amber jacket "
            "and a rose pink jacket.")


def DUO(where, woozi_doing, hoshi_doing):
    return ("exactly TWO figures " + where + ", well apart from each other with a wide empty gap "
            "between them, never touching and never facing each other - " + countphrase("two") +
            " On the LEFT, " + WOOZI + ", " + woozi_doing + ". On the RIGHT, " + HOSHI + ", " +
            hoshi_doing + ".")


# ---- props, colour pinned ------------------------------------------------

CONTRACT = ("one single flat sheet of CHARCOAL GRAPHITE GREY paper with wobbly black outlines, a "
            "contract, lying on a small golden amber desk")
KHAKI_CAP = "a small khaki sand peaked military cap"
QMARK = ("one large black question mark, drawn with a thick wobbly hand-drawn outline and filled "
         "bright marigold")
SEVEN = ("one tall flat numeral \"7\", cut out of thick card, bright marigold with a wobbly black outline")
STORM = "one small flat dusty plum storm cloud with short black rain lines falling from it"
TOWER = ("one tall flat tower of stacked rectangular building blocks, each block a different colour "
         "from golden amber, rose pink, soft lilac, tangerine orange and dusty plum, with wobbly black "
         "outlines")
PYRAMID = ("one large flat stage built in the shape of a tall open pyramid frame, its triangular "
           "outline drawn in thick soft lilac bars, with a flat golden amber stage floor at its base")
HOUSE = ("one small flat house built of stacked rectangular blocks in golden amber and tangerine "
         "orange, with a rose pink triangular roof and a plain doorway")
PUZZLE = "a flat jigsaw puzzle"
BULB = "light bulb"
