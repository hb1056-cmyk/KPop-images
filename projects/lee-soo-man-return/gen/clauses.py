# -*- coding: utf-8 -*-
# Reusable clause constants for the lee-soo-man-return scene doc.
#
# SHARED BLOCK, BYTE-IDENTICAL. FIG, NEAR, NOWORDS, SPARSE, BUILDING,
# COUNT_NEIGHBOURS, FB, ROWOF and COUNTED are spliced in from
# projects/shinee-reference-problem/gen/clauses.py by gen/splice.py, which
# carries them from bts-not-everyone-can, which carries them from
# jennie-borrowed-cool, which carries them from key-dressed-the-song, which
# carries FIG and SPARSE from the house Style 3 set. They were extracted by
# script rather than retyped, and gen_scenes.py re-extracts every one of them
# and asserts equality against the parent rather than trusting this comment.
#
# ===================================================================
# FREE IS NOT PART OF THE SHARED BLOCK ANY MORE. THIS IS DELIBERATE.
# ===================================================================
# Every project up to and including shinee-reference-problem used
#
#     FREE = "warm cream, sand beige, oatmeal, warm taupe, soft ivory, pale stone"
#
# which is six near-identical neutrals. On 2026-11-18 the editor set a standing
# rule: the imagery must be COLOURFUL, never drab, and not garish either. Six
# beiges is the definition of drab, and nothing in check_frames.py can see it,
# so it has to be fixed where the palette is chosen.
#
# gen_scenes.py therefore asserts that FREE **differs** from the parent's FREE,
# so the divergence stays deliberate and cannot quietly revert the next time the
# shared block is re-spliced. Every other shared clause is asserted EQUAL.
#
# The colour load is carried mostly by the GROUNDS, not by the crowd clothing,
# and that is the "not overly colourful" half of the rule: a coloured ground, two
# or three strong cast colours, and everything else quiet. NEAR (the prohibition
# list) is unchanged and still bans every hue that neighbours a cast colour,
# which is why the free list cannot simply be filled with brights - see
# docs/prompting.md section 24.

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
# FREE replaces the house beige list. Checked one by one against every reserved
# and pinned colour below for separability at 1024px, per docs/prompting.md 24:
#   warm brown      vs ochre    - brown is dark and desaturated, ochre is bright
#   deep olive      vs grass green - olive is brown-green and dark, grass is vivid
#   soft lilac      vs indigo   - lilac is pale violet, indigo is dark blue
#   dusty plum      vs scarlet  - plum is purple and muted, scarlet is pure red
#   warm chocolate  vs brown    - the only near pair in the list, and neither is
#                                 a cast colour, so a confusion between them
#                                 costs nothing
#   pale sage       vs grass green - sage is grey-green and pale
FREE = ("warm brown, deep olive, soft lilac, dusty plum, warm chocolate, pale sage")

# THE COLOUR NAMES ARE NOT FREE CHOICES. bin/check_frames.py holds a fixed
# registry of colour predicates, every one of them MEASURED off shipped frames
# rather than reasoned, and a colour name that is not in that registry has no
# predicate - so a project that invents its own names has no frame check at all
# while still printing a cast line. 'BRIGHT CRIMSON RED' and 'WARM GOLDEN AMBER'
# were the first draft of this palette and were replaced for exactly that
# reason. Every name below resolves to a predicate that already exists and has
# already been regression-tested:
#   DEEP INDIGO    - widened from measurement on 2026-11-11 (the model draws it
#                    at (48,48,72)-(72,48,96), below the old floor)
#   SCARLET RED    - separated from CORAL RED and WARM OCHRE on measured bounds
#   GRASS GREEN    - the g-r and g-b bounds that keep it clear of gold
#   WARM OCHRE     - separated from MUTED GOLD on r-g
# docs/prompting.md and bin/check_frames.py's own comments record all four.
RESERVED = [
    ("DEEP INDIGO", "the figure this scene names as the founder"),
    ("SCARLET RED", "the figure this scene names as the other named person"),
    ("GRASS GREEN", "the figures this scene names as the young performers"),
]
RESERVED_NAMES = [c for c, _ in RESERVED]

COMPANY = "CHARCOAL GRAPHITE GREY"
ACCENT  = "WARM OCHRE"
COMPANY_OBJECTS = ("the institution building or buildings and the ground line")
ACCENT_OBJECTS  = ("the money pipe and the round coin discs")

# The six grounds. Pale TINTS, not beiges: the lightness gap to the saturated
# cast colours is what keeps a figure readable on a coloured ground, so every
# one of these is deliberately light and every cast colour deliberately is not.
GROUNDS = ["soft sky blue", "pale dusty rose", "soft lavender",
           "pale aqua", "pale primrose yellow", "pale apricot"]

# A ground must never sit under a figure wearing a colour it could be confused
# with. gen_scenes.py checks every scene against this and refuses to build on a
# hit, which is docs/prompting.md section 20 applied before anything is drawn.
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
# RES, NOCAST and NOOBJ are the house guards, carried over in shape but NOT
# byte-identical: the parent versions hard-code "DEEP INDIGO, SCARLET RED or
# GRASS GREEN" as literal text inside PLAIN and CROWD, which would name the
# WRONG project's cast here. Every colour name below is therefore derived from
# RESERVED_NAMES, so a palette change cannot leave a stale name behind - which
# is the failure docs/prompting.md section 27 records, where a cast recolour done
# by phrase-replace missed one mention and shipped it.

def _lownames():
    return ", ".join(n.lower() for n in RESERVED_NAMES)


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

    Those scenes carry neither RES() nor NOCAST(), so without this nothing in
    their prompts reserves anything, and an unpinned object takes a cast colour
    whenever nothing else in the frame is using it.

    THE `accent` ARGUMENT EXISTS BECAUSE AN "X BELONGS ONLY TO Y" SENTENCE NAMES
    Y, AND A FRAME WITH NO Y DRAWS ONE. Inherited from seventeen-paid-for-gaze,
    where the unconditional form told people-free frames that the accent belongs
    only to a circle on the ground, and two frames with no circle drew one
    anyway at over 20% of frame, because that sentence was the only mention of a
    circle in the prompt. Naming a colour in order to FORBID it makes an audit
    fire on the clause doing the forbidding; naming an object in order to
    RESERVE its colour makes the model DRAW the object. A clause cannot mention
    a thing neutrally, so the pipe is named only where it is actually drawn.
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
            + " on a jacket, on trousers or on shoes. In particular they are NOT "
            f"the founder in {RESERVED_NAMES[0].lower()} that other scenes draw, "
            f"NOT the other named person in {RESERVED_NAMES[1].lower()} and NOT "
            f"the young performers in {RESERVED_NAMES[2].lower()} - they are "
            "strangers. Their jackets take ordinary varied colours from the closed "
            "free list and nothing else.")


def CROWD(extra=""):
    return (ROWOF("many", extra) + ". NONE OF THESE FIGURES IS A NAMED PERSON: "
            "they are anonymous background figures, and not one of them wears "
            + _lownames() + " on a jacket, on trousers or on shoes. In particular "
            f"this row is NOT the founder in {RESERVED_NAMES[0].lower()} that "
            "other scenes draw, NOT the other named person in "
            f"{RESERVED_NAMES[1].lower()} and NOT the young performers in "
            f"{RESERVED_NAMES[2].lower()} - they are strangers. Their jackets take "
            "ordinary varied colours from the closed free list and nothing else")


# ---------------------------------------------------------------------------
# THE CAST
# ---------------------------------------------------------------------------
# Three figures, described ONE WAY and reused verbatim wherever they appear, so
# the callbacks land (docs/prompting.md section 7). The founder carries the whole
# video and appears in roughly half the frames, so his description is the one
# that has to stay fixed.
#
# NOBODY IS A LIKENESS. Every figure is the house stick-figure build; the only
# things distinguishing them are a jacket colour, hair colour and height. No
# scene labels a figure with a person's name - docs/prompting.md section 12.

FOUNDER = ("one adult figure in a " + RESERVED[0][0] + " jacket with SHORT FLAT "
           "SOLID WHITE HAIR, drawn slightly taller than everybody else in the "
           "frame. He is the founder. His hair is white because he is the oldest "
           "person in every scene he appears in, and that white hair is how the "
           "viewer finds him: it is the only white hair in the drawing")

YOUNGER = ("one adult figure in a " + RESERVED[1][0] + " jacket with short flat "
           "solid black hair, drawn the same height as an ordinary adult figure "
           "and clearly shorter than the white-haired founder")


def PERFORMERS(word, desc=""):
    """The young performers: shorter figures, grass green, counted exactly."""
    return (f"exactly {word} CHILD-SIZED figures in {RESERVED[2][0]} jackets with "
            "short flat solid black hair, each drawn about two thirds the height "
            "of an adult figure so they read clearly as children rather than small "
            f"adults{desc}. Count them carefully: {word}, and no more")


# ---------------------------------------------------------------------------
# RECURRING OBJECTS
# ---------------------------------------------------------------------------
# One verbatim description each, reused word for word in every scene that uses
# them. EVERY ONE NAMES ITS OWN COLOUR: an unpinned object takes a reserved cast
# colour, which is the rule that cost a reroll on three previous projects.

BIGCO = ("one single large flat rectangular " + COMPANY + " building shape, tall "
         "and wide, with a flat roofline and a small plain rectangular doorway cut "
         "into the front, drawn with wobbly black outlines and no windows, no sign "
         "and no writing anywhere on it")

SMALLCO = ("one single small flat rectangular " + COMPANY + " building shape, "
           "about one third the height and one third the width of the large "
           "building, with a flat roofline and no doorway, drawn with wobbly black "
           "outlines and no windows, no sign and no writing anywhere on it")

PIPE = ("one thick " + ACCENT + " pipe, drawn as a simple flat tube with wobbly "
        "black outlines, running horizontally from the side of the large building "
        "across to the side of the small building and joining them. It is a plain "
        "empty tube shape with nothing drawn inside it and no arrows on it. Count "
        "it carefully: ONE pipe, not two")

COINS = ("a short stack of " + ACCENT + " round coin discs, drawn as four plain "
         "flat overlapping circles with wobbly black outlines and no markings, no "
         "faces and no numbers on them. Count them carefully: four discs")

SHEET = ("one single large plain WHITE rectangular sheet of paper standing upright, "
         "drawn with a wobbly black outline, with four or five plain abstract wavy "
         "horizontal lines across it to suggest text. THE SQUIGGLES ARE PURE "
         "ABSTRACT WAVY MARKS AND NOT LETTERS: no readable writing anywhere, no "
         "real words in any language, no alphabet, and absolutely NO Lorem ipsum "
         "and no Latin or English placeholder text of any kind. If a mark could be "
         "read as a letter or a word, it is wrong - draw a plain wavy line instead")

BOARD = ("one flat square game board lying on the ground, drawn in simple flat "
         "alternating WHITE and WARM BROWN squares with wobbly black outlines, four "
         "squares across and four squares down and nothing else on it")

STAGE = ("one low flat WARM BROWN stage platform, drawn as a plain shallow "
         "rectangular block with wobbly black outlines and nothing on its front")

RISE = ("one single thick BLACK line climbing in a simple zigzag from low on the "
        "left to high on the right, drawn as a plain wobbly hand-drawn line with no "
        "axes, no grid, no numbers and no labels of any kind")

LAND = ("one single large flat PALE SAGE landmass shape, drawn as a plain rounded "
        "blob with a wobbly black outline and no coastline detail, no countries "
        "marked, no grid lines and no writing on it")

CAMERAS = ("exactly six small plain WARM BROWN box shapes arranged evenly in a ring, "
           "each drawn as a simple flat rectangle with a wobbly black outline and "
           "one small black circle on the face pointing inward toward the middle of "
           "the ring. Lay them out as TWO GROUPS of three, three along the top of "
           "the ring and three along the bottom. Three plus three is six")

DOORWAY = ("one single tall plain rectangular doorway standing on the ground on its "
           "own, drawn as a simple flat WARM BROWN frame with a wobbly black "
           "outline and an open WHITE gap inside it, with no door, no handle and no "
           "writing on it")


def PERFORMER_GROUP(size, desc=""):
    """A CLUSTER of young performers, deliberately UNCOUNTED.

    docs/prompting.md 17 says a count above ten has to be split into two groups
    to land, and 23 says that if a number above about six is load-bearing and
    will not land, the scene should be designed so the count is not the point.
    Scene 2 asks for fifteen figures and nine figures in one frame, on a stage,
    behind a named lead - twenty-four in total. It came back as roughly twelve
    and ten even with both groups split (8+7 and 5+4).

    Nobody counts fifteen figures in a 1024px frame during a thirteen-second
    hold, so an exact count buys nothing here and costs a reroll every time.
    These two clauses ask for a LARGER cluster and a SMALLER one, which is the
    thing the picture actually has to say, and name no number at all.
    """
    return (f"a {size} CLOSE-PACKED CLUSTER of CHILD-SIZED figures in "
            f"{RESERVED[2][0]} jackets with short flat solid black hair, standing "
            "shoulder to shoulder in two or three overlapping rows, every one of "
            "them drawn about two thirds the height of an adult figure so they "
            "read clearly as children rather than small adults. Do not draw them "
            "as a neat counted line: they are a crowd, and no particular number "
            f"of them is intended{desc}")
