# -*- coding: utf-8 -*-
# Reusable clause constants for the jonghyun-permission-songs scene doc.
#
# SHARED BLOCK, BYTE-IDENTICAL. FIG, SPARSE, HOST, SINGER, LAMP_LIT, LAMP_OFF,
# MIC, NOTE, BUILDING, DISC and STAGE are spliced in from
# jonghyun-reply-songs/gen/clauses.py, which carries FIG and SPARSE from the
# house Style 3 set and the host and lamp from jonghyun-blue-night/cast.json.
# ENVELOPE comes from that project's scenes.py. gen_scenes.py re-extracts every
# one of them and asserts equality rather than trusting this comment.
#
# THIS IS THE THIRD VIDEO BUILT ON BLUE NIGHT and the second in two days. The
# cast does not change between them: same man, same jacket, same lamp on the
# same wall, same other singer. The standing rule is that the same object drawn
# in two videos has to be the same object, and three videos is not a reason to
# start drifting.
#
# WHY NO "LETTER". jonghyun-blue-night drew what listeners send as a plain
# white folded sheet. On 2026-10-19 that object proved UNGENERATABLE - every
# scene containing it failed, every scene without it rendered first time, a
# minimal control proved the account healthy, and the sibling's byte-exact
# wording failed too. It is not defined here at all. What listeners send is an
# ENVELOPE, inherited byte-identical from the project that worked it out.
#
# WHAT IS BANNED. Each sibling's argument-carrying motifs are NOT DEFINED, so a
# scene reaching for one raises NameError at build time:
#   from jonghyun-blue-night  : WALL, TRAINING RACK, ROOM, display CASE
#   from jonghyun-reply-songs : the ONE-WAY and REPLY invariant compositions
# The reply-song video's whole device was which direction an envelope travels.
# This video argues something else - whether a song asks you for something or
# releases you from something - so it must not reuse that staging.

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

LAMP_LIT = ("one small plain rectangular lamp mounted on the wall above the microphone, its face a "
            "flat CORAL RED, drawn with wobbly black outlines and nothing written on it")

LAMP_OFF = ("one small plain rectangular lamp mounted on the wall above the microphone, its face a "
            "plain flat grey-white, drawn with wobbly black outlines and nothing written on it")

MIC = ("one simple microphone drawn as a small plain rounded head on a short straight stand, flat "
       "colour with wobbly black outlines, no mesh, no grille and no detail")

NOTE = ("one small simple MUTED GOLD musical note, a plain filled oval with one straight stem and no "
        "flag, drawn flat with wobbly black outlines")

ENVELOPE = ("one small plain WHITE closed envelope, a simple flat rectangle with wobbly black outlines "
            "and one triangular flap line across its front, white and nothing else - never red, never "
            "blue, never any other colour")

# ---- the motif new to this project ----
#
# THE BENCH. The argument is instruction against permission, so the pictures
# carry the difference in posture and height:
#
#   an INSTRUCTION picture = a figure RAISED on the platform, arms up, a speech
#                            bubble over it, people below looking up at it.
#   a  PERMISSION picture  = a figure SEATED on the low bench at ground level,
#                            no bubble, nobody raised, nothing above it.
#
# The two are never mixed, and the audit counts both. Deliberately NOT the
# sibling's staging: jonghyun-reply-songs is built on which direction an
# envelope travels between two standing figures, and reusing that would make
# the third video on this subject look like a re-cut of the second.
#
# HANDLING, binding. 01-factcheck.md carries jonghyun-blue-night's rules forward
# for the third time, and the bench is the one new object that could break them.
# A seated figure sits UPRIGHT AND COMPOSED. Never slumped, never hunched, never
# head in hands, never lying down, never curled up. Sitting here means rest, not
# collapse, and the audit greps for the vocabulary that would make it collapse.

BENCH = ("one plain low flat bench, a simple long seat on two short straight legs, drawn with wobbly "
         "black outlines and no back, no arms and no cushions")

SEATED = ("sitting upright and composed on the bench with both feet flat on the ground and both hands "
          "resting on its knees, calm and square to the viewer, never slumped and never leaning")

BENCH_FIXED = ("THE BENCH IS THE SAME OBJECT EVERY TIME IT APPEARS: the same plain low backless seat on "
               "the same two short legs, always standing flat on the ground, never redrawn as a chair, "
               "a sofa, a stool, a step or a platform.")

PLATFORM = ("one plain flat raised rectangular platform standing well clear of the ground on a solid "
            "block base, drawn with wobbly black outlines and no steps and no railings")

def ROWOF(word, extra=""):
    return (f"a single horizontal row of {word} small plain figures standing shoulder to shoulder "
            f"facing the viewer, evenly spaced, all exactly the same height, all standing on one "
            f"straight horizontal black ground line that runs the full width of the frame{extra}")

def BUBBLE(colour, inside):
    return (f"one large plain {colour} speech bubble with wobbly black outlines and a short pointed "
            "tail, " + inside)

COUNT_NEIGHBOURS = {
    "one": ("none", "two"), "two": ("one", "three"), "three": ("two", "four"),
    "four": ("three", "five"), "five": ("four", "six"), "six": ("five", "seven"),
}

def COUNTED(word, thing):
    lo, hi = COUNT_NEIGHBOURS[word]
    return f"Count them carefully: {word} {thing}, not {lo} and not {hi}."
