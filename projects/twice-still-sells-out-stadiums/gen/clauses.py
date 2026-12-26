# -*- coding: utf-8 -*-
# Reusable clause constants for twice-still-sells-out-stadiums (no Script ID yet),
# style-3.
#
# FIG, SPARSE, FB(), NOWORDS, WORDS(), COUNT_NEIGHBOURS and countphrase() are
# copied from blackpink-four-stars/gen/clauses.py (the shared Style 3 library).
#
# CAST. TWICE has nine members; tracking all nine would exhaust the colour
# registry. Only the THREE members the script follows individually earn a
# reserved colour, all from bin/check_frames.py's measured, mutually disjoint
# predicate registry:
#     Jihyo      DEEP INDIGO  (b-r>18, r<85)   - the leader; renewal + leaving JYP
#     Jeongyeon  SCARLET RED  (r-g>70, g<85)   - surgery, two breaks, LA tears
#     Mina       WARM OCHRE   (r-g>40, g-b>60) - the 2019 hiatus, Feel Special
# The other six members are drawn only as "the other members": young women
# with long solid black hair in FREE colours from the closed list. Chaeyoung and
# Sana appear named by readable name cards, never by a colour.
#
# THE MEMBERS ARE WOMEN. The house STYLE3 block makes every figure male with
# short hair "unless the scene says otherwise", so each member clause and the
# other-member clause say otherwise in as many words. Hair is solid black on
# everyone - blonde/orange hair would trip WARM OCHRE.
#
# TWO FIGURES SIDE BY SIDE READ AS A COUPLE ([[two-figures-read-as-a-couple]]).
# Every named member has different trousers, and every clause that places two
# or three of them together carries APART in the placing clause itself.
#
# PROPS AVOID EVERY CAST HUE ([[colour-collides-with-props-not-just-cast]]) and
# EVERY OBJECT NAMES ITS COLOUR ([[pin-every-object-colour]]): brand props are
# HOT PINK (matches no cast predicate); awards, buildings and phones are pale
# silver grey; water and glass are light lavender; nothing is gold, orange,
# red, green or blue; nothing has leaves.
#
# COLOURFUL, NOT DRAB ([[imagery-colourful-not-drab]]): soft but clear free
# colours and seven pale grounds in different hues, no run of beiges.

FIG = ("EVERY FIGURE IS BUILT THE SAME WAY: a plain white circle head with two small black dot eyes, "
       "thin black eyebrows and one small curved black mouth line and NOTHING ELSE on the face - no nose, "
       "NO BLUSH, NO PINK CHEEKS, NO ROSY SPOTS, and never any skin tone anywhere. EVERY FACE TURNED "
       "TOWARD THE VIEWER MUST HAVE THOSE FEATURES DRAWN ON IT: the faces must NOT be blank, NOT "
       "featureless, NOT empty white ovals. EVERY SINGLE FIGURE HAS HAIR: short flat solid black hair "
       "drawn on top of the white circle head, covering the top and sides of the head, unless this "
       "scene gives a figure longer hair. No figure is "
       "bald, no figure has a bare white head with no hair on it, and this applies to background and "
       "crowd figures exactly as much as to the named ones. Full sleeves in the same colour as the jacket, each sleeve "
       "ending in a tiny rounded white mitten hand with no fingers and no thumbs. Narrow full-length "
       "trousers in a flat colour with black outlines, and small simple shoes. Never bare black "
       "stick-figure arms, never bare legs, never shorts, never skirts. "
       "THE FIGURE COUNT IS EXACT AND OVERRIDES EVERYTHING ELSE: if this scene names a number of "
       "figures, draw precisely that many and no more. Do not add one extra figure to balance the "
       "composition, do not fill leftover space with another figure, and do not round the number up. "
       "Count the figures in the finished drawing and make the total match the number named. Empty "
       "background is correct and expected wherever the named figures do not reach.")

# docs/prompting.md 18: the free list must be CLOSED or it reads as a suggestion.
FREE_LIST = ["soft blush pink", "light lavender", "pale turquoise", "dusty plum",
             "pale silver grey", "soft cream"]
FREE = ", ".join(FREE_LIST)

JIHYO_C, JEONGYEON_C, MINA_C = "DEEP INDIGO", "SCARLET RED", "WARM OCHRE"

# order = left-to-right order whenever several named members stand in a row
MEMBER_ORDER = ["jihyo", "jeongyeon", "mina"]
COLOUR = {"jihyo": JIHYO_C, "jeongyeon": JEONGYEON_C, "mina": MINA_C}
JACKET = {k: f"{v} jacket" for k, v in COLOUR.items()}

RESERVED = [
    (JIHYO_C, "Jihyo"),
    (JEONGYEON_C, "Jeongyeon"),
    (MINA_C, "Mina"),
]
RESERVED_NAMES = [c[0] for c in RESERVED]
CAST_COLOURS = RESERVED_NAMES

# Grounds: pale, colourful, seven different hues; none grey, none beige.
# PALE MINT WAS CONSIDERED AND REFUSED: a pale mint around (200,240,210) sits
# at g-r=40, g-b=30, one unit off GRASS GREEN's predicate - a whole frame of
# it could read as Lisa. Nothing here comes near any cast predicate: DEEP
# INDIGO needs r<85, SCARLET g<85, OCHRE r-g>40 with g-b>60 (butter yellow and
# peach are both under r-g 40), GRASS g-b>30 (aqua is g~b).
GROUNDS = ["pale butter yellow", "pale sky blue", "soft lilac", "pale peach",
           "pale aqua", "pale rose pink", "soft periwinkle"]
# A free or prop colour that would vanish into a ground. The four cast jackets
# are all mid-to-deep and read on every one of these pale grounds.
CLASH = {
    "pale butter yellow": ["soft cream"],
    "pale sky blue": ["pale turquoise"],
    "soft lilac": ["light lavender"],
    "pale peach": ["soft cream", "soft blush pink"],
    "pale aqua": ["pale turquoise"],
    "pale rose pink": ["soft blush pink"],
    "soft periwinkle": ["light lavender"],
}


def free_for(bg):
    """The closed free list minus anything that would vanish into this ground."""
    return ", ".join(c for c in FREE_LIST if c not in CLASH.get(bg, []))


NEAR = ("red, scarlet, crimson, orange, ochre, mustard, gold, yellow, amber, "
        "green, olive, lime, mint, emerald, "
        "blue, navy, indigo, cobalt, denim, royal blue")

CAST_WORDS = {"jihyo": "deep indigo", "jeongyeon": "scarlet red", "mina": "warm ochre"}


def RES(present, bg):
    """Guard for a scene that names some of the four. Each present member's
    colour appears exactly once, on her jacket; the absent members' colours
    appear nowhere."""
    absent = [m for m in MEMBER_ORDER if m not in present]
    own = "; ".join(f"{COLOUR[m]} belongs ONLY to the one figure this scene names as wearing a "
                    f"{COLOUR[m]} jacket" for m in MEMBER_ORDER if m in present)
    s = ("RESERVED COLOURS, do not break these: " + own + ". Each of those colours appears EXACTLY "
         "ONCE in the frame, on that one jacket, and nowhere else at all - not on a prop, not on "
         "trousers, not on the floor, not in the background. ")
    if absent:
        s += ("These colours appear NOWHERE in this drawing, on nothing and on no one: " +
              ", ".join(CAST_WORDS[m] for m in absent) + ". ")
    s += ("Every OTHER garment and every unnamed figure uses ONLY colours from this CLOSED list and "
          f"nothing else at all: {free_for(bg)}. That list is EXHAUSTIVE - if a colour is not on it, "
          f"do not put it on a figure. In particular no unnamed figure may be {NEAR}. THIS ALSO BINDS "
          "THE NAMED FIGURES' TROUSERS AND SHOES: each one's trousers are the free colour the scene "
          "names for her, never another member's jacket colour.")
    return s


def NOCAST(bg):
    return ("This scene contains NO named cast member, so not one figure in it may wear deep indigo, "
            "scarlet red or warm ochre on any garment - not on a jacket, not on trousers, "
            f"not on shoes. Every figure wears ONLY colours from this CLOSED list and nothing else at "
            f"all: {free_for(bg)}. That list is EXHAUSTIVE - if a colour is not on it, do not put it "
            f"on a figure; in particular no figure may be {NEAR}. The group should be visibly varied "
            "across the allowed list rather than all one colour.")


def NOOBJ(bg=None):
    return ("There are no people in this drawing at all, and no figure of any kind appears anywhere "
            "in the frame. Nothing in it is deep indigo, scarlet red or warm ochre, and "
            "no object in it is red, orange, gold, green or dark blue.")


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
    """Readable text, whitelisted exactly ([[incorporate-text-in-frames]])."""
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
          "trees, plants, hills, clouds, furniture, landscape or crowd detail that this scene has not "
          "asked for. Everything must sit well inside the frame with clear margins on all four sides, "
          "nothing touching or running off any edge.")

COUNT_NEIGHBOURS = {
    "one": ("zero", "two"), "two": ("one", "three"), "three": ("two", "four"),
    "four": ("three", "five"), "five": ("four", "six"), "six": ("five", "seven"),
    "seven": ("six", "eight"), "eight": ("seven", "nine"), "nine": ("eight", "ten"),
    "ten": ("nine", "eleven"),
}
NUMWORD = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven",
           8: "eight", 9: "nine", 10: "ten"}


def countphrase(word):
    a, b = COUNT_NEIGHBOURS[word]
    return f"count them carefully, {word} figures, not {a} and not {b}."


# ---- the three tracked members, written out in full every time -----------

def _woman(colour, trousers, hair):
    return (f"one figure in a {colour} jacket with {trousers} trousers, a young woman - THIS FIGURE IS "
            f"FEMALE, with {hair} rather than the short flat hair the style block gives every other figure")


JIHYO = _woman(JIHYO_C, "light lavender",
               "shoulder-length flat solid black hair framing the white circle head")
JEONGYEON = _woman(JEONGYEON_C, "pale silver grey",
                   "long flat solid black hair falling just past her shoulders")
MINA = _woman(MINA_C, "dusty plum",
              "long flat solid black hair pulled up into one high ponytail")
MEMBER = {"jihyo": JIHYO, "jeongyeon": JEONGYEON, "mina": MINA}

APART = (" These are separate bandmates, NOT a couple: they stand a clear arm's length apart, not "
         "touching, not holding hands, not leaning on each other, each facing the viewer.")

OTHER = ("a young woman - THIS FIGURE IS FEMALE, with long flat solid black hair falling past her "
         "shoulders rather than the short flat hair the style block gives every other figure")


def OTHERS(k, doing):
    """The other members of the group: unreserved, free colours only."""
    w = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six"}[k]
    if k == 1:
        return (f"exactly ONE other member figure, {OTHER}, wearing one free-colour jacket, {doing} - "
                + countphrase("one"))
    return (f"exactly {w.upper()} other member figures, each {OTHER}, each in a different free colour, "
            f"{doing} - " + countphrase(w))


def NINE(where):
    """All nine members in a row. Jihyo (the leader) is fifth, the centre of the row; Jeongyeon is
    second from the left, Mina eighth. The other six are unreserved."""
    return ("exactly NINE figures standing in a single row " + where + ", evenly spaced with a clear gap "
            "between each, all nine of them young women: second from the left " + JEONGYEON +
            "; in the exact centre of the row, fifth from the left, " + JIHYO + "; eighth from the left " +
            MINA + "; and the other six places (first, third, fourth, sixth, seventh and ninth from "
            "the left) each hold one other member figure, " + OTHER + ", each in a different free colour - "
            + countphrase("nine") + " The nine are bandmates, NOT couples, and no two "
            "of them touch or hold hands.")


# ---- props, colour pinned (none in a cast family) -------------------------

STAGE = ("a low flat wide stage platform, dusty plum with a wobbly black outline, standing on one "
         "straight black ground line")
STADIUM = ("a flat oval open-air stadium drawn from a little above, its walls pale silver grey with "
           "wobbly black outlines")
MIC = ("a microphone on a tall thin black stand, the microphone head pale silver grey")
TROPHY = ("a small flat trophy cup, pale silver grey with a wobbly black outline and two small "
          "handles")
