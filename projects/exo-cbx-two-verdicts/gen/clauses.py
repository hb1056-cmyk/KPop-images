# -*- coding: utf-8 -*-
# Reusable clause constants for the exo-cbx-two-verdicts scene doc.
#
# FIG, SPARSE, FB(), NOWORDS, WORDS(), ROW(), COUNTROW(), COUNT_NEIGHBOURS,
# countphrase(), CONTRACT, GAVEL, BUILDING, CHART, DOORWAY, RECORD, STAGE,
# QMARK, ENVELOPE and BUBBLE() below are copied BYTE-IDENTICALLY from
# exo-blueprint-problem/gen/clauses.py, which in turn verified the first
# group against shinee-home-base, onew-longest-way-back and
# shinee-songs-keep-coming-back. The standing rule is that the same object
# drawn twice must be the same object, and this video draws the same company
# building and the same contract sheet as its sibling.
#
# THREE MOTIFS ARE DELIBERATELY ABSENT, and their absence is the point.
# BLUEPRINT/blueprint_gaps() and MAP/map_half_fading() were
# exo-blueprint-problem's own invented spine. SCALE - the balance scale - was
# prompts/05-exo-cbx.md's. 01-factcheck.md forbids reusing any of them here.
# exo-blueprint-problem recorded that same ban in its manifest and then broke
# it anyway, using a balance scale in two scenes that nobody caught until
# stage 4. So these constants are NOT DEFINED IN THIS FILE AT ALL. A scene
# that reaches for one raises NameError at generation time instead of
# shipping. The rule is enforced by the interpreter, not by intention.
#
# CAST. This video has no individually tracked person. The three members are
# named once, together, in a single sentence and are a unit ("the three",
# "the trio") in every beat after it; the other six are never named at all.
# So DEEP PLUM is a ROLE colour rather than a person colour - it marks the
# three, drawn as three figures, wherever they appear. That is a deliberate
# extension of the one-colour-one-figure convention, not a drift from it, and
# RES() is written to match: the reserved-colour audit treats the plum trio
# the way it treats the grey company, as one entity that happens to occupy
# more than one figure.
#
# TWO COMPANIES, and telling them apart is the whole argument of the video.
# CHARCOAL GRAPHITE GREY is the first company, inherited unchanged from the
# sibling and from bts-leaving-safe's HYBE - the channel's standing corporate
# grey. FOREST GREEN is the second company, which has never appeared in a
# Kpop All Day cast before and is not a person's colour anywhere in the set.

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
FREE = ("warm cream, sand beige, oatmeal, warm taupe, soft ivory, pale stone")

RESERVED = [
    ("CHARCOAL GRAPHITE GREY",),
    ("FOREST GREEN",),
    ("DEEP PLUM",),
]
RESERVED_NAMES = [c[0] for c in RESERVED]
RESERVED_LOWER = [c[0].lower() for c in RESERVED]

def RES():
    names = ", ".join(RESERVED_NAMES[:-1]) + f" and {RESERVED_NAMES[-1]}"
    per_colour = "; ".join(
        f"{c} belongs ONLY to the figure this scene explicitly names as wearing it"
        for c in RESERVED_NAMES if c not in ("CHARCOAL GRAPHITE GREY", "FOREST GREEN")
    )
    lower_list = ", ".join(RESERVED_LOWER)
    ban_words = ("grey, charcoal, graphite, silver, slate, gunmetal, "
                 "forest green, pine green, olive, emerald, sage, mint, any green at all, "
                 "plum, purple, violet, mauve, aubergine, lilac")
    return (f"RESERVED COLOURS, do not break these: {per_colour}; CHARCOAL GRAPHITE GREY belongs ONLY "
            f"to the FIRST company building, its paperwork, contracts, calendars, schedules and "
            f"lawsuits, and FOREST GREEN belongs ONLY to the SECOND company building and its "
            f"paperwork - the two companies are different colours on purpose and must never be "
            f"drawn in each other's colour, and neither colour is EVER a jacket colour. "
            f"No crowd or background figure may wear "
            f"{lower_list} - they wear ONLY colours from this CLOSED list and nothing else at all: "
            f"{FREE}. That list is EXHAUSTIVE - if a colour is not on it, do not put it on a figure. "
            f"In particular no figure other than the one this scene names may be {ban_words}. A crowd "
            f"should be visibly varied across the allowed list rather than all one colour. This applies "
            f"to EVERY GARMENT, not just jackets: the CLOSED list above governs an unnamed figure's "
            f"JACKET, its TROUSERS and its SHOES alike, and all three must be colours from that list. "
            f"Trousers are the usual place this slips - no figure may be given forest green, "
            f"plum, purple or grey TROUSERS. No crowd or background figure may have a reserved colour on its "
            f"jacket, on its trousers or on its shoes. THIS ALSO BINDS THE NAMED FIGURES: a figure named "
            f"as wearing one reserved colour must NEVER wear a DIFFERENT reserved colour on any other "
            f"garment - its trousers and shoes must be a free colour. Each reserved colour appears "
            f"EXACTLY ONCE in the frame, on the one figure named as wearing it, and nowhere else at all. "
            f"ONE EXPLICIT EXCEPTION: a plain horizontal or vertical CHART BAR or RULE is a graphic "
            f"element and not clothing, so where this scene names such a bar in a reserved colour, draw "
            f"it in that colour as asked. The reservation governs what people WEAR.")

def NOCAST():
    lower_list = ", ".join(RESERVED_LOWER)
    return (f"This scene contains NO named cast member, so not one figure in it may wear {lower_list} "
            f"on any garment - not on a jacket, not on trousers, not on shoes. Every figure wears ONLY "
            f"colours from this CLOSED list and nothing else at all: {FREE}. That list is EXHAUSTIVE - "
            f"if a colour is not on it, do not put it on a figure. The group should be visibly varied "
            f"across the allowed list rather than all one colour. CHARCOAL GRAPHITE GREY stays reserved "
            f"for the first company building and its paperwork, FOREST GREEN for the second company "
            f"building and its paperwork, and neither is ever a jacket colour.")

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

# ---- the cast, written out in full every time they appear ----

# DEEP PLUM is a role colour: it marks THE THREE, never one man. See header.
TRIO = ("exactly THREE figures in DEEP PLUM jackets standing shoulder to shoulder facing the viewer, "
        "all three the same height, each a young man with short flat solid black hair, each standing "
        "square to the viewer with his arms straight down at his sides - count them carefully, three "
        "figures in deep plum, not two and not four")

ONEOFTHREE = ("one figure in a DEEP PLUM jacket, a young man with short flat solid black hair, "
              "standing square to the viewer with his arms straight down at his sides")

# ---- recurring objects ----

def ROW(desc):
    return ("THE ROW: a single horizontal row of small figures standing shoulder to shoulder facing the "
            "viewer, evenly spaced across the middle of the frame, all exactly the same height, all "
            "standing on one straight horizontal black ground line that runs the full width of the "
            "frame. " + desc)

def COUNTROW(n, word, desc):
    return ("THE ROW: a single horizontal row of exactly " + n.upper() + f" small figures standing "
            "shoulder to shoulder facing the viewer, evenly spaced across the middle of the frame, all "
            "exactly the same height, all standing on one straight horizontal black ground line that "
            f"runs the full width of the frame - count them carefully, {word} figures, not "
            f"{COUNT_NEIGHBOURS[word][0]} and not {COUNT_NEIGHBOURS[word][1]}. " + desc)

COUNT_NEIGHBOURS = {
    "one": ("zero", "two"), "two": ("one", "three"), "three": ("two", "four"),
    "four": ("three", "five"), "five": ("four", "six"), "six": ("five", "seven"),
    "seven": ("six", "eight"), "eight": ("seven", "nine"), "nine": ("eight", "ten"),
    "twelve": ("eleven", "thirteen"),
}

def countphrase(word):
    a, b = COUNT_NEIGHBOURS[word]
    return f"count them carefully, {word} figures, not {a} and not {b}."

CONTRACT = ("a single flat upright rectangular sheet of SAND BEIGE paper with wobbly black outlines, "
            "a row of short horizontal darker beige ruled lines standing in for text across its upper "
            "half, and one small flat black squiggle standing in for a signature in its lower corner, "
            "with no readable writing anywhere on it")

GAVEL = ("one single flat wooden gavel shape lying on its side, a short cream handle attached to a "
         "small solid rectangular head, drawn with wobbly black outlines and flat colour, no detail")

BUILDING = ("one single flat rectangular CHARCOAL GRAPHITE GREY building shape with a flat roofline and "
            "a small plain rectangular doorway cut into the front, drawn with wobbly black outlines and "
            "no windows, no sign and no writing anywhere on it")

CHART = ("one simple flat bar chart on a plain upright black axis line, made of a small number of "
         "thin vertical CHARCOAL GRAPHITE GREY bars side by side with wobbly black outlines and flat "
         "colour, no numbers and no labels of any kind")

DOORWAY = ("one simple flat rectangular doorway shape standing upright on its own, a plain WARM TAUPE "
           "frame around an open dark gap where the door has been pushed aside, drawn with wobbly "
           "black outlines in the same naive style as every other object, with no figure in the "
           "doorway and nothing visible through the gap")

RECORD = ("one single flat round disc shape lying face on, SOFT IVORY with wobbly black outlines, a "
          "small solid black circle at its exact centre standing for the spindle hole, and exactly SIX "
          "short evenly spaced black tick marks drawn around the rim of the disc - count them carefully, "
          "six tick marks, not five and not seven")

STAGE = ("a low wide flat SAND BEIGE platform with wobbly black outlines, drawn as one plain simple "
         "slab with no steps, no railings and no equipment standing on it")

QMARK = "one large black question mark, drawn with a thick wobbly hand-drawn outline and filled SOFT IVORY"

ENVELOPE = ("one single flat rectangular envelope shape lying flat, SAND BEIGE with wobbly black "
            "outlines and one triangular flap drawn across its top half, with no stamp, no address and "
            "no writing anywhere on it")

BUILDING2 = ("one single flat rectangular FOREST GREEN building shape with a flat roofline and "
             "a small plain rectangular doorway cut into the front, drawn with wobbly black outlines and "
             "no windows, no sign and no writing anywhere on it")

# ---- this video's own object: THE TABLE. Two hearings, one of them half empty.
# Not in prompts/05-exo-cbx.md and not in exo-blueprint-problem. Taken from the
# script's own words ("when the hearing came, it did not send anyone to argue",
# "the hearing was over in under ten minutes").
TABLE = ("one long low flat rectangular table seen straight from the side, a plain SAND BEIGE top with "
         "wobbly black outlines resting on two straight vertical legs, standing alone on the ground "
         "line with nothing on top of it and no cloth over it")

CHAIR = ("one small plain flat chair shape seen straight from the side, a simple seat rectangle with a "
         "straight upright back and two straight legs, OATMEAL with wobbly black outlines and no "
         "cushion, no detail and nobody sitting on it")

def BUBBLE(inside):
    return ("one large plain SOFT IVORY speech bubble with wobbly black outlines and a short pointed "
            "tail, " + inside)
