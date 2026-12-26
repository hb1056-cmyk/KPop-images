# -*- coding: utf-8 -*-
# Reusable clause constants for the shinee-two-addresses scene doc.
#
# SHARED BLOCK, BYTE-IDENTICAL. FIG, FREE, SPARSE, NOWORDS, WORDS, ROW, BUBBLE,
# CAL, STAGE, DOC and DISC are copied byte-for-byte out of
# shinee-home-base/gen/clauses.py, which in turn carries them from the rest of
# the SHINee Style 3 set. BUILDING and GAVEL are copied byte-for-byte out of
# exo-blueprint-problem/gen/clauses.py. gen_scenes.py re-extracts all thirteen
# from those two files and asserts equality rather than trusting this comment.
#
# WHY BUILDING AND GAVEL COME FROM THE EXO PROJECT. Both videos draw the same
# two things: the grey company building is the same company in both scripts,
# and the gavel stands for the same lawsuit. The standing rule is that if the
# same object is drawn in two videos it has to be the same object, so these are
# inherited rather than rewritten. The EXO project's DOORWAY was deliberately
# NOT inherited: it is WARM TAUPE, a colour absent from this project's free
# list, and copying it would put a colour on screen that the colour system here
# does not allow. Same shape, different palette, so it is rebuilt below.
#
# CAST COLOURS CARRIED OVER UNCHANGED, now for the third consecutive video:
# Taemin deep indigo, Onew warm ochre, Minho olive green, Key coral red, the
# company charcoal graphite grey. Matches shinee-nobody-needed-it and
# shinee-home-base exactly. Taemin also keeps deep indigo across his own two
# videos, which is the continuity the standing rule protects.
#
# RESERVED-COLOUR BUG FOUND IN THE SIBLING, AND NOT COPIED. shinee-home-base's
# RES block reserves "SCARLET RED" and "GRASS GREEN" while dressing Key in
# CORAL RED and Minho in OLIVE GREEN. Its shipped 03-scenes.md therefore bans
# two colours nobody wears and leaves two colours the cast does wear unreserved,
# so a crowd figure could legitimately have been drawn in coral red or olive
# green. Nothing in its images appears to have gone wrong, but the guard was not
# doing its job. RES and NOCAST below are generated FROM the cast list, so the
# reserved names cannot drift from the colours actually used.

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

FREE = ("dusty lavender, warm grey, warm cream, sand beige, oatmeal, pale stone, soft khaki")

# ---- the colour system, generated from the cast so the two cannot drift ----

RESERVED = [
    ("CORAL RED",   "the figure this scene explicitly names as wearing it"),
    ("DEEP INDIGO", "the figure this scene explicitly names as wearing it"),
    ("OLIVE GREEN", "the figure this scene explicitly names as wearing it"),
    ("WARM OCHRE",  "the figure this scene explicitly names as wearing it"),
]
RESERVED_NAMES = [c[0] for c in RESERVED]
RESERVED_LOWER = [c[0].lower() for c in RESERVED]
COMPANY = "CHARCOAL GRAPHITE GREY"

# Near-misses for each reserved colour, so a model cannot satisfy the ban by
# reaching for a neighbouring shade. Written out rather than inferred.
NEAR = ("red, scarlet, crimson, coral, salmon, orange, rust, indigo, navy, "
        "royal blue, cobalt, violet, purple, olive, grass green, forest green, "
        "moss, ochre, mustard, gold, amber, tan, grey, charcoal, graphite, "
        "silver, slate, gunmetal")

def RES():
    bits = ["RESERVED COLOURS, do not break these: "]
    bits.append("; ".join(f"{c} belongs ONLY to {who}" for c, who in RESERVED))
    bits.append(f"; {COMPANY} belongs ONLY to the company building, its "
                "paperwork, contracts, statements, calendars and notices, and is "
                "NEVER a jacket colour. ")
    bits.append("No crowd or background figure may wear "
                + ", ".join(n.lower() for n in RESERVED_NAMES)
                + f" or {COMPANY.lower()} - they wear ONLY colours from this "
                "CLOSED list and nothing else at all: " + FREE + ". That list "
                "is EXHAUSTIVE - if a colour is not on it, do not put it on a "
                "figure. In particular no figure other than the one this scene "
                "names may be " + NEAR + ". A crowd should be visibly varied "
                "across the allowed list rather than all one colour. ")
    bits.append("This applies to EVERY GARMENT, not just jackets: the CLOSED "
                "list above governs an unnamed figure's JACKET, its TROUSERS "
                "and its SHOES alike, and all three must be colours from that "
                "list. Trousers are the usual place this slips - no figure may "
                "be given " + NEAR + " TROUSERS. No crowd or background figure "
                "may have a reserved colour on its jacket, on its trousers or "
                "on its shoes. THIS ALSO BINDS THE NAMED FIGURES: a figure "
                "named as wearing one reserved colour must NEVER wear a "
                "DIFFERENT reserved colour on any other garment - its trousers "
                "and shoes must be a free colour. Each reserved colour appears "
                "EXACTLY ONCE in the frame, on the one figure named as wearing "
                "it, and nowhere else at all. ")
    bits.append("ONE EXPLICIT EXCEPTION: a DOORWAY FRAME is a built object and "
                "not clothing, so where this scene names a doorway in a colour, "
                "draw the frame in that colour as asked. The reservation governs "
                "what people WEAR.")
    return "".join(bits)

def NOCAST():
    return ("This scene contains NO named cast member, so not one figure in it "
            "may wear " + ", ".join(n.lower() for n in RESERVED_NAMES)
            + f" or {COMPANY.lower()} on any garment - not on a jacket, not on "
            "trousers, not on shoes. Every figure wears ONLY colours from this "
            "CLOSED list and nothing else at all: " + FREE + ". That list is "
            "EXHAUSTIVE - if a colour is not on it, do not put it on a figure. "
            "The group should be visibly varied across the allowed list rather "
            f"than all one colour. {COMPANY} stays reserved for the company "
            "building, its paperwork, contracts, statements, calendars and "
            "notices and is never a jacket colour.")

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

def WORDS(*w):
    if len(w) == 1:
        return f"The only word in the drawing is {w[0]}, and there is no other writing of any kind anywhere."
    return ("The only words in the drawing are " + ", ".join(w) +
            ", and there is no other writing of any kind anywhere.")

SPARSE = ("EVERY OBJECT IS DRAWN FLAT AND SIMPLE, in the same naive storybook hand as the figures: plain "
          "flat blocks of colour inside wobbly black outlines. Objects must NOT be drawn realistically "
          "and must NOT be more detailed than the people - no engraving, no etching, no fine crosshatched "
          "metal texture, no photographic shading, no chrome, no gloss, no highlights, no perspective "
          "rendering. A microphone, a trophy, a calendar or a stage is drawn as a simple flat shape a "
          "child could copy. Keep the composition sparse and mostly empty. Do not add extra buildings, "
          "trees, hills, clouds, furniture, landscape or crowd detail that this scene has not asked for. "
          "Everything must sit well inside the frame with clear margins on all four sides, nothing "
          "touching or running off any edge.")

# ---- the cast, written out in full every time they appear ----

MINHO = ("one figure in an OLIVE GREEN jacket, a young man with short flat solid black hair, standing "
         "square to the viewer with his arms straight down at his sides")
TAEMIN = ("one figure in a DEEP INDIGO jacket, a young man with short flat solid black hair, standing "
          "square to the viewer with his arms straight down at his sides")
ONEW = ("one figure in a WARM OCHRE jacket, a young man with short flat solid black hair, standing "
        "square to the viewer with his arms straight down at his sides")
KEY = ("one figure in a CORAL RED jacket, a young man with short flat solid black hair, standing "
       "square to the viewer with his arms straight down at his sides")

def ROW(desc):
    return ("THE ROW: a single horizontal row of small figures standing shoulder to shoulder facing the "
            "viewer, evenly spaced across the middle of the frame, all exactly the same height, all "
            "standing on one straight horizontal black ground line that runs the full width of the "
            "frame. " + desc)

def BUBBLE(inside):
    return ("one large plain WARM CREAM speech bubble with wobbly black outlines and a short pointed "
            "tail, " + inside)

CAL = ("a large plain CHARCOAL GRAPHITE GREY calendar block drawn as a simple flat rectangle with "
       "wobbly black outlines, divided by thin black lines into seven columns and five rows of small "
       "empty cells, with no numbers and no writing in any cell")

STAGE = ("a low wide flat WARM CREAM platform with wobbly black outlines, drawn as one plain simple "
         "slab with no steps, no railings and no equipment standing on it")

DOC = ("a tall upright rectangular sheet of CHARCOAL GRAPHITE GREY paper with wobbly black outlines, its "
       "surface covered in short horizontal darker grey ruled lines standing in for text, with no "
       "readable writing on it anywhere")

DISC = ("one flat WARM CREAM circle with wobbly black outlines and one small plain circular hole at its "
        "exact centre, drawn as a simple flat record with no grooves, no rings, no texture and no "
        "writing on it anywhere")

BUILDING = ("one single flat rectangular CHARCOAL GRAPHITE GREY building shape with a flat roofline and "
            "a small plain rectangular doorway cut into the front, drawn with wobbly black outlines and "
            "no windows, no sign and no writing anywhere on it")

GAVEL = ("one single flat wooden gavel shape lying on its side, a short cream handle attached to a "
         "small solid rectangular head, drawn with wobbly black outlines and flat colour, no detail")

# ---- motifs new to this project ----
#
# The script names its own device, the two-address rule, so the recurring image
# is DOORWAYS. A solo address is a doorway in a free colour that can be swapped
# for a different one; the group address is ONE doorway that is drawn the same
# way in the same place every single time it appears. The group door is the only
# doorway ever placed dead centre and the only one with a threshold slab, so the
# two kinds can never be confused even at small size.
#
# Deliberately NOT the sibling's vocabulary: shinee-home-base is built on a
# CRATE becoming a HOUSE, and bts-leaving-safe on a cage becoming a home. A
# third consecutive video with a house at the centre of it would blur all three.
# Doors are a different picture of the same idea, which is the whole reason the
# script renames it.

GROUPDOOR = ("one single flat upright doorway, a plain WARM CREAM frame around an open gap, with one "
             "plain flat WARM CREAM threshold slab lying across its base, drawn with wobbly black "
             "outlines and nothing visible through the gap")

# The invariant is asserted as its own sentence rather than buried inside the
# noun phrase, so GROUPDOOR can be dropped into any sentence position without
# making it ungrammatical. gen_scenes.py requires both in every scene that
# draws the group door.
GD_FIXED = ("THAT CENTRE DOORWAY IS THE SAME OBJECT EVERY TIME: it is always this size, always warm "
            "cream, and it is the only doorway drawn with a threshold slab across its base.")

def SOLODOOR(colour, extra=""):
    return (f"one single flat upright doorway with a plain {colour} frame around an open gap and NO "
            f"threshold slab at its base, drawn with wobbly black outlines and nothing visible "
            f"through the gap" + (", " + extra if extra else ""))

def DOORS(word, colours):
    return (f"exactly {word.upper()} separate solo doorways side by side in a single even "
            f"row, each one a plain flat upright frame around an open gap with NO threshold slab, "
            f"their frames in {colours}, drawn with wobbly black outlines")

COUNT_NEIGHBOURS = {
    "one": ("none", "two"), "two": ("one", "three"), "three": ("two", "four"),
    "four": ("three", "five"), "five": ("four", "six"), "nine": ("eight", "ten"),
}

def COUNTED(word, thing):
    lo, hi = COUNT_NEIGHBOURS[word]
    return f"Count them carefully: {word} {thing}, not {lo} and not {hi}."

CRACK = ("one single jagged black crack running down through it from top to bottom, drawn as one "
         "wobbly hand-drawn line and nothing more")

ARROW = ("one single flat solid black arrow, drawn as a plain straight shaft with a simple triangular "
         "head and no feathering or detail")

def PANEL3(left, middle, right):
    return ("THE THREE PANELS: the frame is divided into three equal upright panels by two straight "
            "vertical black lines running from the top edge to the bottom edge, each panel holding one "
            "simple object and nothing else. Left panel: " + left + ". Middle panel: " + middle +
            ". Right panel: " + right)
