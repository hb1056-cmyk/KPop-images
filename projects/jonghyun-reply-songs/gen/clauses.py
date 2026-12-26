# -*- coding: utf-8 -*-
# Reusable clause constants for the jonghyun-reply-songs scene doc.
#
# SHARED BLOCK, BYTE-IDENTICAL. FIG and SPARSE are spliced in from
# shinee-home-base/gen/clauses.py; BUILDING from exo-blueprint-problem; DISC
# and STAGE from shinee-home-base. gen_scenes.py re-extracts every one of them
# from those files and asserts equality rather than trusting this comment.
#
# THIS IS THE SECOND VIDEO BUILT ON BLUE NIGHT. The first,
# projects/jonghyun-blue-night ("The K-pop Industry Wasn't Built to Hear This",
# shipped 2026-08-29), predates the gen/ system and carries its cast in
# cast.json with a hand-written 03-scenes.md. Its objects are inherited here by
# hand, from that file, because the standing rule is that the same object drawn
# in two videos has to be the same object:
#
#   THE HOST        cornflower blue            same man, same jacket
#   THE ON-AIR LAMP coral red lit / grey unlit  the same lamp on the same wall
#   THE MICROPHONE  one simple mic on a stand
#   THE LETTER      plain white folded sheet, nothing written on it
#   THE NOTE        a small muted gold musical note - what a letter becomes
#
# WHAT IS DELIBERATELY NOT INHERITED, and is banned outright below. The first
# video's spine was the industry's mental-health infrastructure, and three of
# its motifs carried that argument rather than the subject: THE WALL (a low
# brick wall he builds by hand), THE TRAINING RACK (four slots, one of them
# permanently empty) and THE ROOM (a muted gold room outline drawn in mid-air,
# the "psychological space"). This video argues something else entirely - how
# the songs are addressed - and reusing those three would make it look like a
# re-cut of the first. They are NOT DEFINED HERE AT ALL, so a scene reaching
# for one raises NameError at build time. 01-factcheck.md records the same ban
# in prose; exo-blueprint-problem proved prose is not enough.
#
# CORAL RED IS THE LAMP HERE, NOT A PERSON. In the SHINee Style 3 set coral red
# is Key's cast colour. Key does not appear in this script at all, and the
# shipped Blue Night video already fixed coral red to the on-air lamp for this
# subject, so the lamp keeps it. RES() and NOCAST() are generated FROM the
# table below, so the reserved names cannot drift from the colours in use.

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
    ("CORNFLOWER BLUE", "the one figure this scene names as the host"),
    ("DEEP TEAL",       "the one figure this scene names as the other singer"),
]
RESERVED_NAMES = [c[0] for c in RESERVED]
COMPANY = "CHARCOAL GRAPHITE GREY"
LAMPRED = "CORAL RED"
ACCENT  = "MUTED GOLD"

# Near-misses for each reserved colour, so a model cannot satisfy the ban by
# reaching for a neighbouring shade. Written out rather than inferred.
NEAR = ("blue, cornflower, periwinkle, sky blue, royal blue, cobalt, navy, "
        "indigo, teal, turquoise, aqua, cyan, sea green, red, coral, salmon, "
        "scarlet, crimson, orange, rust, gold, amber, mustard, ochre, brass, "
        "grey, charcoal, graphite, silver, slate, gunmetal")

def RES():
    bits = ["RESERVED COLOURS, do not break these: "]
    bits.append("; ".join(f"{c} belongs ONLY to {who}" for c, who in RESERVED))
    bits.append(f"; {COMPANY} belongs ONLY to the company building and is NEVER "
                f"a jacket colour; {LAMPRED} belongs ONLY to the on-air lamp when "
                f"it is lit and is NEVER worn by anybody; {ACCENT} belongs ONLY to "
                "musical notes and is NEVER a garment. ")
    bits.append("No crowd or background figure may wear "
                + ", ".join(n.lower() for n in RESERVED_NAMES)
                + f", {COMPANY.lower()}, {LAMPRED.lower()} or {ACCENT.lower()} - "
                "they wear ONLY colours from this CLOSED list and nothing else at "
                "all: " + FREE + ". That list is EXHAUSTIVE - if a colour is not "
                "on it, do not put it on a figure. In particular no figure other "
                "than the one this scene names may be " + NEAR + ". A crowd should "
                "be visibly varied across the allowed list rather than all one "
                "colour. ")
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
                "appears EXACTLY ONCE in the frame, on the one figure named as "
                "wearing it, on that figure's JACKET, and nowhere else at all.")
    return "".join(bits)

def NOCAST():
    return ("This scene contains NO named cast member, so not one figure in it may "
            "wear " + ", ".join(n.lower() for n in RESERVED_NAMES)
            + f", {COMPANY.lower()}, {LAMPRED.lower()} or {ACCENT.lower()} on any "
            "garment - not on a jacket, not on trousers, not on shoes. Every "
            "figure wears ONLY colours from this CLOSED list and nothing else at "
            "all: " + FREE + ". That list is EXHAUSTIVE - if a colour is not on "
            "it, do not put it on a figure. The group should be visibly varied "
            f"across the allowed list rather than all one colour. {COMPANY} stays "
            f"reserved for the company building, {LAMPRED} for the lit on-air lamp "
            f"and {ACCENT} for musical notes, and none of the three is ever a "
            "jacket colour.")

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

# ---- the cast, written out in full every time they appear ----
#
# THE HOST carries cornflower blue out of projects/jonghyun-blue-night/cast.json,
# which described him as "a figure in a cornflower blue jacket and dark trousers
# with small shoes, flat solid black hair". Rebuilt into this project's standard
# figure sentence rather than copied verbatim, because that file predates FIG and
# its "dark trousers" is not a colour on any free list. The jacket colour - the
# only part a viewer carries between the two videos - is unchanged.

HOST = ("one figure in a CORNFLOWER BLUE jacket, a young man with short flat solid black hair, "
        "standing square to the viewer with his arms straight down at his sides")

SINGER = ("one figure in a DEEP TEAL jacket, a young woman with short flat solid black hair, "
          "standing square to the viewer with her arms straight down at her sides")

BUILDING = ("one single flat rectangular CHARCOAL GRAPHITE GREY building shape with a flat roofline and "
            "a small plain rectangular doorway cut into the front, drawn with wobbly black outlines and "
            "no windows, no sign and no writing anywhere on it")

DISC = ("one flat WARM CREAM circle with wobbly black outlines and one small plain circular hole at its "
        "exact centre, drawn as a simple flat record with no grooves, no rings, no texture and no "
        "writing on it anywhere")

STAGE = ("a low wide flat WARM CREAM platform with wobbly black outlines, drawn as one plain simple "
         "slab with no steps, no railings and no equipment standing on it")

# ---- objects inherited by hand from projects/jonghyun-blue-night/cast.json ----
#
# That project has no gen/clauses.py to compare against, so gen_scenes.py cannot
# assert these byte-identical the way it can for BUILDING. What it DOES assert is
# that the colour words survive the copy: the lamp is still coral red when lit,
# the host is still cornflower blue. The cast.json source text is quoted in each
# comment so a reader can check the copy by eye.

# cast.json: "A small plain rectangular lamp mounted on the wall above the
# microphone, lit in coral red"
LAMP_LIT = ("one small plain rectangular lamp mounted on the wall above the microphone, its face a "
            "flat CORAL RED, drawn with wobbly black outlines and nothing written on it")

LAMP_OFF = ("one small plain rectangular lamp mounted on the wall above the microphone, its face a "
            "plain flat grey-white, drawn with wobbly black outlines and nothing written on it")

MIC = ("one simple microphone drawn as a small plain rounded head on a short straight stand, flat "
       "colour with wobbly black outlines, no mesh, no grille and no detail")

# cast.json: "A plain white folded sheet with a black outline and no writing on it"
LETTER = ("one plain white folded sheet with wobbly black outlines and nothing at all drawn on its "
          "surface, no lines, no marks and no writing of any kind")

NOTE = ("one small simple MUTED GOLD musical note, a plain filled oval with one straight stem and no "
        "flag, drawn flat with wobbly black outlines")

# ---- motifs new to this project ----
#
# The script names its own device - the ONE WAY SONG against the REPLY SONG - so
# the recurring image is which direction a letter travels. A one-way scene is the
# host at the microphone with a wide row of listeners facing him and NO letter in
# the frame. A reply scene is the host and exactly one listener with a letter
# between them. The two compositions are never mixed, which is what lets a viewer
# read the argument off the pictures alone.

DIARY = ("one plain closed book lying flat, drawn as a simple flat rectangle with a plain spine and "
         "wobbly black outlines, with nothing at all on its cover - no title, no marks and no writing")

def PLINTH(height, colour):
    return (f"one plain flat {height} rectangular {colour} plinth with wobbly black outlines, a simple "
            f"block with no steps, no mouldings and no writing on it")

def ROW(desc):
    return ("THE ROW: a single horizontal row of small figures standing shoulder to shoulder facing the "
            "viewer, evenly spaced across the middle of the frame, all exactly the same height, all "
            "standing on one straight horizontal black ground line that runs the full width of the "
            "frame. " + desc)

def BUBBLE(colour, inside):
    return (f"one large plain {colour} speech bubble with wobbly black outlines and a short pointed "
            "tail, " + inside)

COUNT_NEIGHBOURS = {
    "one": ("none", "two"), "two": ("one", "three"), "three": ("two", "four"),
    "four": ("three", "five"), "five": ("four", "six"), "six": ("five", "seven"),
    "nine": ("eight", "ten"),
}

def COUNTED(word, thing):
    lo, hi = COUNT_NEIGHBOURS[word]
    return f"Count them carefully: {word} {thing}, not {lo} and not {hi}."
