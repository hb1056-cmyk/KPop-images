# -*- coding: utf-8 -*-
# Reusable clause constants for the key-second-stage scene doc.
#
# SHARED BLOCK, BYTE-IDENTICAL. FIG, SPARSE, BUILDING, DISC, STAGE and NOTE are
# spliced in from jonghyun-permission-songs/gen/clauses.py, which carries FIG
# and SPARSE from the house Style 3 set. gen_scenes.py re-extracts every one of
# them and asserts equality rather than trusting this comment.
#
# KEY IS CORAL RED, INHERITED FROM THE SIBLING. projects/key-six-month-tariff
# (shipped 2026-09-05, 90 cut-point scenes) fixed the palette for this subject:
# Key coral red, the other three members muted teal, the company charcoal
# graphite grey. That project predates the gen/ system and has no clauses.py,
# so the colours cannot be compared block-for-block; gen_scenes.py reads its
# 03-scenes.md directly and asserts the three colour words are still the ones
# in use here. Same man, same jacket.
#
# WHAT IS BANNED. The sibling's spine was THE SIX-SQUARE BAR - a horizontal band
# of exactly six equal squares, the six-month tariff, drawn identically for Key
# and for the YouTuber because that identity WAS the argument. This video argues
# something else entirely, so that motif is NOT DEFINED here and a scene
# reaching for it raises NameError at build time.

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

FREE = ("warm cream, sand beige, oatmeal, warm taupe, soft ivory, pale stone")

# ---- the colour system, generated from the cast so the two cannot drift ----

RESERVED = [
    ("CORAL RED",  "the one figure this scene names as the soloist"),
    ("MUTED TEAL", "the three figures this scene names as the other members"),
]
RESERVED_NAMES = [c[0] for c in RESERVED]
COMPANY = "CHARCOAL GRAPHITE GREY"
ACCENT  = "MUTED GOLD"

NEAR = ("red, coral, salmon, scarlet, crimson, pink, orange, rust, teal, "
        "turquoise, aqua, cyan, sea green, jade, blue, navy, gold, amber, "
        "mustard, ochre, brass, grey, charcoal, graphite, silver, slate, gunmetal")

def RES():
    bits = ["RESERVED COLOURS, do not break these: "]
    bits.append("; ".join(f"{c} belongs ONLY to {who}" for c, who in RESERVED))
    bits.append(f"; {COMPANY} belongs ONLY to the company building and is NEVER "
                f"a jacket colour; {ACCENT} belongs ONLY to musical notes and is "
                "NEVER a garment. ")
    bits.append("No crowd or background figure may wear "
                + ", ".join(n.lower() for n in RESERVED_NAMES)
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
                "pale neutral trousers, every single time. Each reserved colour "
                "appears on the figure or figures named as wearing it, on their "
                "JACKETS, and nowhere else in the frame at all.")
    return "".join(bits)

def NOCAST():
    return ("This scene contains NO named cast member, so not one figure in it may "
            "wear " + ", ".join(n.lower() for n in RESERVED_NAMES)
            + f", {COMPANY.lower()} or {ACCENT.lower()} on any garment - not on a "
            "jacket, not on trousers, not on shoes. Every figure wears ONLY colours "
            "from this CLOSED list and nothing else at all: " + FREE + ". That list "
            "is EXHAUSTIVE - if a colour is not on it, do not put it on a figure. "
            "The group should be visibly varied across the allowed list rather than "
            f"all one colour. {COMPANY} stays reserved for the company building and "
            f"{ACCENT} for musical notes, and neither is ever a jacket colour.")

def NOOBJ():
    """The reserved-colour guard for scenes with NO FIGURES AT ALL.

    Those scenes carry neither RES() nor NOCAST(), so before this existed
    nothing in their prompts reserved anything - which is exactly how the
    garment came back coral red in the three frames that had no figure in them.
    """
    return ("There are no people in this drawing, so the reserved colours apply to the OBJECTS: not "
            "one object in this frame may be "
            + ", ".join(n.lower() for n in RESERVED_NAMES)
            + f" or {ACCENT.lower()}, except where this scene names that colour explicitly. "
            f"{COMPANY} belongs only to the company building. Every other object is drawn in the "
            "colour this scene gives it, or in a plain neutral, and never in a colour reserved for a "
            "person.")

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

DISC = ("one flat WARM CREAM circle with wobbly black outlines and one small plain circular hole at its "
        "exact centre, drawn as a simple flat record with no grooves, no rings, no texture and no "
        "writing on it anywhere")

STAGE = ("a low wide flat WARM CREAM platform with wobbly black outlines, drawn as one plain simple "
         "slab with no steps, no railings and no equipment standing on it")

NOTE = ("one small simple MUTED GOLD musical note, a plain filled oval with one straight stem and no "
        "flag, drawn flat with wobbly black outlines")

# ---- the cast ----

SOLOIST = ("one figure in a CORAL RED jacket, a young man with short flat solid black hair, standing "
           "square to the viewer with his arms straight down at his sides")

def MEMBERS(desc="standing shoulder to shoulder facing the viewer"):
    return ("exactly three figures in MUTED TEAL jackets, three young men with short flat solid black "
            "hair, all three dressed identically and never drawn as individuals, " + desc)

# ---- the device, new to this project ----
#
# THE TWO STAGES. The script names them: the FIRST STAGE is the group, the
# SECOND STAGE is everything the soloist built outside it. So the frames stack
# them literally.
#
#   LOWER  = STAGE, the wide low platform. The group. It is always on the ground.
#   UPPER  = a smaller platform. The second stage. It is only ever in one of two
#            places: resting ON the lower one, or drawn alone with nothing under
#            it - which is how the video shows what everyone THOUGHT was true
#            before the collapse.
#
# The arc is carried by which of the three pictures a frame is:
#   SEPARATE  the upper platform alone, soloist on it, no lower platform -
#             the second stage looking self-supporting. Used before the fall.
#   GONE      the lower platform only, soloist standing on it beside the three -
#             the second stage removed. Used after the fall.
#   RESTING   the upper platform sitting ON the lower one - the reveal, that it
#             was never free-standing. Used at the end.
#
# gen_scenes.py asserts the three are mutually exclusive and that RESTING never
# appears before the reveal.

UPPER = ("one smaller plain flat rectangular platform with wobbly black outlines, clearly narrower than "
         "a wide floor platform, with no steps and no railings")

STAGES_FIXED = ("THE TWO PLATFORMS ARE THE SAME TWO OBJECTS EVERY TIME: the wide low one always stands "
                "flat on the ground, and the smaller one is always the narrower of the two, never "
                "redrawn as a box, a table, a podium or a staircase.")

# ---- the three pillars, one concrete object each ----

SCREEN = ("one plain flat rectangular screen standing upright on a short straight stand, drawn with "
          "wobbly black outlines, its face completely blank with nothing shown on it at all")

# THE COLOUR IS PINNED, and it has to be. The first version left it unstated
# and the model put CORAL RED - the soloist's reserved colour - on the garment
# in all three frames where no figure was present to wear it. Same lesson as
# the envelope on 2026-10-19: an object whose colour is not named will take a
# reserved one as soon as nothing else in the frame is using it. WHITE is
# chosen deliberately because it is NOT on the free list, so it can never
# collide with a background either.
GARMENT = ("one plain simple WHITE jacket shape hanging from a short straight rail, drawn flat with "
           "wobbly black outlines, with no pattern, no buttons and no detail, white and nothing else - "
           "never red, never coral, never teal")

def ROWOF(word, extra=""):
    return (f"a single horizontal row of {word} small plain figures standing shoulder to shoulder "
            f"facing the viewer, evenly spaced, all exactly the same height, all standing on one "
            f"straight horizontal black ground line that runs the full width of the frame{extra}")

COUNT_NEIGHBOURS = {
    "one": ("none", "two"), "two": ("one", "three"), "three": ("two", "four"),
    "four": ("three", "five"), "five": ("four", "six"), "six": ("five", "seven"),
}

def COUNTED(word, thing):
    lo, hi = COUNT_NEIGHBOURS[word]
    return f"Count them carefully: {word} {thing}, not {lo} and not {hi}."
