# -*- coding: utf-8 -*-
# Reusable clause constants for the min-ownership-gap scene doc.
#
# SHARED BLOCK, BYTE-IDENTICAL. FIG, SPARSE, NOWORDS and the FB/RES/NOCAST
# machinery are spliced in from projects/exo-cbx-two-verdicts, the most recent
# project built on this structure. gen_scenes.py re-extracts each one and
# asserts equality rather than trusting this comment.
#
# A NEW CAST, because this is a new subject. Nothing in the channel's catalogue
# covers Min Hee-jin, NewJeans or ADOR, so no palette is inherited and none is
# owed. The colours are chosen to sit clear of one another's families and of
# the free list.
#
# WHAT IS BANNED. The nearest sibling, exo-cbx-two-verdicts, is also built on a
# K-pop contract fight decided in court, and its spine was THE TABLE AND THE
# EMPTY CHAIR - a negotiating table drawn with nobody on one side of it. That
# motif carried its whole argument about who turns up to answer. This video
# argues about ownership rather than attendance, so TABLE, CHAIR, AGREEMENT and
# GAVEL are NOT DEFINED here and a scene reaching for any of them raises
# NameError at build time.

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
# Chosen to sit well clear of all three reserved colours and their families:
# no greys/charcoals/silvers (CHARCOAL GRAPHITE GREY), no greens of any kind
# (FOREST GREEN), no plums/purples/violets/mauves (DEEP PLUM). Pale honey,
# which the sibling carried, is dropped with the MAP constant that used it.
# docs/prompting.md 18: the free list must be CLOSED or it reads as a suggestion.
# Chosen to clear all six reserved families: no pinks/magentas/purples
# (DEEP MAGENTA), no teals/greens/aquas (MUTED TEAL), no ochres/ambers/yellows
# (WARM OCHRE and MUTED GOLD share that neighbourhood), no blues/slates
# (SLATE BLUE), no greys/charcoals/silvers (CHARCOAL GRAPHITE GREY).
FREE = ("warm cream, sand beige, oatmeal, warm taupe, soft ivory, pale stone")

RESERVED = [
    ("DEEP MAGENTA",),            # the creator
    ("MUTED TEAL",),              # the four who went back, never individuated
    ("WARM OCHRE",),              # the one whose contract was ended
    ("SLATE BLUE",),              # the chairman
    ("CHARCOAL GRAPHITE GREY",),  # the company: buildings, slabs, paperwork
    ("MUTED GOLD",),              # money, and money only
]
RESERVED_NAMES = [c[0] for c in RESERVED]
RESERVED_LOWER = [c[0].lower() for c in RESERVED]

# RES() and NOCAST() are NOT inherited, deliberately.
#
# The sibling's versions are parameterised by RESERVED_NAMES in places and
# HARDCODED in others: they name FOREST GREEN as a second company colour and
# carry a ban-word list tuned to that project's palette. Copying them forward
# is how shinee-home-base ended up reserving "scarlet red" while its cast wore
# "coral red" - a drift nothing caught, because the parts that were
# parameterised kept working. So these two are rewritten here as genuine
# functions of THIS project's cast, and gen_scenes.py asserts they mention
# every colour in use and none of the other projects' stale ones.
#
# One structural difference from the house version: MUTED TEAL is worn by FOUR
# figures at once, so "each reserved colour appears EXACTLY ONCE in the frame"
# is false here and is not used.

GARMENT_COLOURS = ["DEEP MAGENTA", "MUTED TEAL", "WARM OCHRE", "SLATE BLUE"]
COMPANY_COLOUR = "CHARCOAL GRAPHITE GREY"
MONEY_COLOUR = "MUTED GOLD"

# every hue family that sits near a reserved colour, named so the CLOSED list
# cannot be read as a suggestion
NEAR = ("magenta, pink, rose, fuchsia, purple, violet, mauve, lilac, plum, "
        "teal, turquoise, aqua, cyan, jade, sea green, any green at all, "
        "ochre, amber, mustard, gold, yellow, orange, tan, "
        "blue, navy, slate, periwinkle, indigo, "
        "grey, charcoal, graphite, silver, gunmetal")

def RES():
    per = "; ".join(f"{c} belongs ONLY to the figure or figures this scene explicitly names as "
                    f"wearing it" for c in GARMENT_COLOURS)
    return (f"RESERVED COLOURS, do not break these: {per}. "
            f"{COMPANY_COLOUR} belongs ONLY to the company building, the flat slab and the "
            f"paperwork, and is NEVER a jacket colour. {MONEY_COLOUR} belongs ONLY to the round "
            f"discs and is NEVER a garment and never anything else. "
            f"No crowd or background figure may wear "
            + ", ".join(c.lower() for c in GARMENT_COLOURS)
            + f", {COMPANY_COLOUR.lower()} or {MONEY_COLOUR.lower()} - they wear ONLY colours from "
            f"this CLOSED list and nothing else at all: {FREE}. That list is EXHAUSTIVE - if a "
            f"colour is not on it, do not put it on a figure. In particular no figure other than "
            f"the ones this scene names may be {NEAR}. A crowd should be visibly varied across the "
            f"allowed list rather than all one colour. "
            f"This applies to EVERY GARMENT, not just jackets: the CLOSED list above governs an "
            f"unnamed figure's JACKET, its TROUSERS and its SHOES alike, and all three must be "
            f"colours from that list. Trousers are the usual place this slips - no figure may be "
            f"given {NEAR} TROUSERS. "
            f"THE NAMED FIGURE'S TROUSERS ARE THE SINGLE MOST COMMON MISTAKE, so read this twice: a "
            f"figure named as wearing a reserved jacket colour wears that colour ON ITS JACKET "
            f"ONLY. Its TROUSERS and its SHOES must be picked from this CLOSED list and nothing "
            f"else at all: {FREE}. Its trousers are never a darker or lighter shade of its own "
            f"jacket colour, and never the colour reserved for a DIFFERENT named figure. A named "
            f"figure in a coloured jacket therefore has pale neutral trousers, every single time.")

def NOCAST():
    return ("This scene contains NO named cast member, so not one figure in it may wear "
            + ", ".join(c.lower() for c in GARMENT_COLOURS)
            + f", {COMPANY_COLOUR.lower()} or {MONEY_COLOUR.lower()} on any garment - not on a "
            "jacket, not on trousers, not on shoes. Every figure wears ONLY colours from this "
            f"CLOSED list and nothing else at all: {FREE}. That list is EXHAUSTIVE - if a colour "
            "is not on it, do not put it on a figure. The group should be visibly varied across "
            f"the allowed list rather than all one colour. {COMPANY_COLOUR} stays reserved for the "
            f"company building, the slab and the paperwork, and {MONEY_COLOUR} for the discs, and "
            "neither is ever a garment colour.")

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

# docs/prompting.md 21: an object with no figure in the frame has nothing anchoring it.
SPARSE = ("EVERY OBJECT IS DRAWN FLAT AND SIMPLE, in the same naive storybook hand as the figures: plain "
          "flat blocks of colour inside wobbly black outlines. Objects must NOT be drawn realistically "
          "and must NOT be more detailed than the people - no engraving, no etching, no fine crosshatched "
          "metal texture, no photographic shading, no chrome, no gloss, no highlights, no perspective "
          "rendering. A microphone, a trophy, a calendar or a stage is drawn as a simple flat shape a "
          "child could copy. Keep the composition sparse and mostly empty. Do not add extra buildings, "
          "trees, hills, clouds, furniture, landscape or crowd detail that this scene has not asked for. "
          "Everything must sit well inside the frame with clear margins on all four sides, nothing "
          "touching or running off any edge.")

# ---- the cast ----

CREATOR = ("one figure in a DEEP MAGENTA jacket, a woman with chin-length flat solid black hair framing "
           "the white circle head, standing square to the viewer with her arms straight down at her "
           "sides. She is the only figure in DEEP MAGENTA anywhere in this video")

CHAIRMAN = ("one figure in a SLATE BLUE jacket, a man with short flat solid black hair, standing square "
            "to the viewer with his arms straight down at his sides")

def FOUR(desc="standing shoulder to shoulder in a row facing the viewer"):
    return ("exactly FOUR figures in MUTED TEAL jackets, four young women with chin-length flat solid "
            "black hair, all four dressed identically and never drawn as individuals, " + desc)

REMOVED = ("one figure in a WARM OCHRE jacket, a young woman with chin-length flat solid black hair, "
           "standing square to the viewer with her arms straight down at her sides")

# ---- the device, new to this project ----
#
# THE TOKEN AND THE STACK. The whole argument is that two things in this story
# behave completely differently:
#
#   THE TOKEN is the group. Nobody can hold it. It only ever rests on the
#       company's slab, or sits in open space with a visible gap between it and
#       every hand in the frame. UNTOUCHED travels with it, always, and the
#       audit refuses to build if a token scene ever omits that clause or
#       describes a figure holding, carrying, gripping or taking it.
#
#   THE STACK is the money. It CAN be held, and the video has to show that at
#       least once or the contrast is only asserted rather than drawn. The
#       audit requires it.
#
# "Money was the only thing she could win. The thing she actually built was
# never hers to keep." That line is the device, stated.

TOKEN = ("one smooth plain flat rounded lozenge shape, SOFT IVORY with wobbly black outlines, about as "
         "big as a figure's head, completely blank with nothing drawn on it and no writing on it")

UNTOUCHED = ("NOBODY IS HOLDING THE LOZENGE AND NOBODY IS TOUCHING IT. There is a clear visible gap of "
             "plain background between the lozenge and every single mitten hand in this frame. No "
             "sleeve reaches it, no hand rests on it, no arm is wrapped around it and nobody is "
             "carrying it. If a figure reaches toward it, the reach stops short and the gap stays open.")

SLAB = ("one long low flat CHARCOAL GRAPHITE GREY slab with wobbly black outlines, lying flat and level "
        "like a plain shelf, with no legs, no detail and nothing written on it")

STACK = ("a short neat stack of exactly THREE flat round MUTED GOLD discs piled one on top of another, "
         "each drawn as a plain flat circle with wobbly black outlines and nothing on its face")

BUILDING = ("one single flat rectangular CHARCOAL GRAPHITE GREY building shape with a flat roofline and "
            "a small plain rectangular doorway cut into the front, drawn with wobbly black outlines and "
            "no windows, no sign and no writing anywhere on it")

PAPER = ("one single flat upright rectangular sheet of CHARCOAL GRAPHITE GREY paper with wobbly black "
         "outlines, its surface covered in short horizontal darker ruled lines standing in for text, "
         "with no readable writing on it anywhere")

def ROW(desc):
    return ("a single horizontal row of small plain figures standing shoulder to shoulder facing the "
            "viewer, evenly spaced across the middle of the frame, all exactly the same height, all "
            "standing on one straight horizontal black ground line that runs the full width of the "
            "frame. " + desc)

MICS = ("a cluster of exactly THREE small black microphones on thin straight black stalks, all pointing "
        "toward the figure from the right-hand side of the frame, with no hands and no arms holding them")

ARROW = ("one long straight horizontal black arrow with a plain simple triangular head at one end and no "
         "feathering and no detail")

COUNT_NEIGHBOURS = {
    "one": ("none", "two"), "two": ("one", "three"), "three": ("two", "four"),
    "four": ("three", "five"), "five": ("four", "six"), "six": ("five", "seven"),
}

def COUNTED(word, thing):
    lo, hi = COUNT_NEIGHBOURS[word]
    return f"Count them carefully: {word} {thing}, not {lo} and not {hi}."
