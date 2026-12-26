# -*- coding: utf-8 -*-
# Reusable clause constants for the key-dressed-the-song scene doc.
#
# SHARED BLOCK, BYTE-IDENTICAL. FIG, FREE, NEAR, NOWORDS, SPARSE, FB, BUILDING,
# SOLOIST, ROWOF, COUNT_NEIGHBOURS and COUNTED are spliced in from
# projects/key-second-stage/gen/clauses.py, the Key-led precedent, which carries
# FIG and SPARSE from the house Style 3 set. gen_scenes.py re-extracts every one
# of them and asserts equality rather than trusting this comment.
#
# KEY IS CORAL RED, AND THIS IS THE THIRD PROJECT TO USE IT. The palette was
# fixed by projects/key-six-month-tariff (shipped 2026-09-05), which predates
# the gen/ system and has no clauses.py, so gen_scenes.py reads its 03-scenes.md
# directly and asserts the colour words are still the ones in use here. Same
# man, same jacket.
#
# THE OTHER MEMBERS ARE MUTED TEAL AND ARE NEVER INDIVIDUATED, also inherited.
# The count is NOT inherited: the sibling hardcodes "exactly three figures"
# because it is set in the present day. This video is set in 2008 and 2015, when
# the group was five, so MEMBERS() takes the count as an argument and the audit
# checks the number against the era the scene belongs to.
#
# WHAT IS BANNED, two projects:
#
#   key-second-stage owns THE TWO PLATFORMS - a wide low stage with a smaller
#       platform either resting on it or floating free. UPPER and STAGES_FIXED
#       are NOT DEFINED here, so a scene reaching for them raises NameError.
#       It also owns its GARMENT: a white jacket hanging FROM A RAIL. This
#       project's device is a hanger too, so the two are kept apart by
#       construction - here the hanger is ALWAYS IN SOMEBODY'S HAND and never
#       on a rail, and the audit greps every scene for the word "rail".
#
#   key-six-month-tariff owns THE SIX-SQUARE BAR. Not defined here either.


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

NEAR = ("red, coral, salmon, scarlet, crimson, pink, orange, rust, teal, "
        "turquoise, aqua, cyan, sea green, jade, blue, navy, gold, amber, "
        "mustard, ochre, brass, grey, charcoal, graphite, silver, slate, gunmetal")

# ---- the colour system, generated from the cast so the two cannot drift ----
# RESERVED keeps the sibling's two cast colours but restates the member count,
# which differs by era. RES()/NOCAST()/NOOBJ() are lifted unchanged.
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

BUILDING = ("one single flat rectangular CHARCOAL GRAPHITE GREY building shape with a flat roofline and "
            "a small plain rectangular doorway cut into the front, drawn with wobbly black outlines and "
            "no windows, no sign and no writing anywhere on it")

SOLOIST = ("one figure in a CORAL RED jacket, a young man with short flat solid black hair, standing "
           "square to the viewer with his arms straight down at his sides")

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

# ---- the cast ----

def MEMBERS(word, desc="standing shoulder to shoulder facing the viewer"):
    """The other members, never individuated. The COUNT is an argument because
    this video spans an era when the group was five, unlike the sibling."""
    return (f"exactly {word} figures in MUTED TEAL jackets, {word} young men with short flat solid "
            f"black hair, all of them dressed identically and never drawn as individuals, " + desc)

# ---- the device, new to this project ----
#
# THE HANGER, AND WHOSE HAND IS ON THE HOOK.
#
# The script's question is not taste, it is PERMISSION: how did one member end
# up deciding what the group wears. So the device is a single garment on a
# hanger, and the only thing that changes across the video is which figure's
# hand is holding it.
#
#   BEFORE  the hook is in the hand of the OTHER figure, held out toward the
#           named one. He is being handed a look. (2008, the SHINee Trend.)
#   AFTER   the hook is in the named figure's own hand, held out toward the
#           others. He is the one handing it over. (2015 onward.)
#
# gen_scenes.py asserts the hand NEVER GOES BACK. Every held frame is one state
# or the other, every BEFORE frame precedes every AFTER frame, and the flip
# happens exactly once, at the scene where the script dates the permission. A
# frame with the named figure holding the hook early would state the opposite of
# the script, and nothing in the prompt text alone would look wrong.
#
# IT IS DELIBERATELY NOT THE SIBLING'S RAIL. key-second-stage hangs a white
# jacket on a rail as a static prop. Here the hanger is never put down: it is
# always in a hand, because the hand IS the argument. The audit forbids the
# word "rail" anywhere in the document.

GARMENT_COLOUR = "WHITE"

# THE GARMENT COLOUR IS PINNED, and the sibling learned why the hard way: an
# object whose colour is not named takes a reserved one as soon as no figure in
# the frame is using it, and the jacket came back CORAL RED in all three
# people-free frames. WHITE is chosen because it is not on the free list either,
# so it cannot collide with a background.
HANGER = ("one plain simple clothes hanger drawn as a flat wide shallow triangle with a short curved "
          "hook rising from its top, with one plain WHITE jacket shape hanging on it, drawn flat with "
          "wobbly black outlines, no pattern, no buttons and no detail, white and nothing else - never "
          "red, never coral, never teal")

HANGER_FIXED = ("THE HANGER IS THE SAME OBJECT EVERY TIME: always one flat shallow triangle with one "
                "curved hook on top, always carrying the same plain white jacket, always drawn the "
                "same size relative to the figures, and never redrawn as a coat stand, a wardrobe, a "
                "shop rail or a peg on a wall. It is never resting on anything and never hanging from "
                "anything: it is always held.")

def HELD_BY_OTHER(desc="held out toward him at arm's length"):
    return ("and the hook is held in the tiny rounded white mitten hand of the other figure, " + desc +
            ". Exactly one hand is on the hook and no other hand touches the hanger anywhere")

def HELD_BY_NAMED(desc="held out away from him at arm's length"):
    return ("and the hook is held in the tiny rounded white mitten hand of the figure in the CORAL RED "
            "jacket, " + desc +
            ". Exactly one hand is on the hook and no other hand touches the hanger anywhere")

# ---- supporting objects ----

UNIFORM_ROW = ("a single horizontal row of small plain figures standing shoulder to shoulder facing the "
               "viewer, evenly spaced, all exactly the same height, all wearing jackets of ONE SINGLE "
               "identical colour so the row reads as a uniform, all standing on one straight horizontal "
               "black ground line that runs the full width of the frame")

DOOR = ("one plain flat rectangular doorway shape standing upright with wobbly black outlines, its "
        "opening clear and empty, with nothing drawn inside it and no door leaf, no handle and no step")

PAPER = ("one upright rectangular sheet of WARM CREAM paper with wobbly black outlines, its surface "
         "covered in short wavy black squiggle lines standing in for handwriting. THE SQUIGGLES ARE "
         "PURE ABSTRACT WAVY MARKS AND NOT LETTERS: no readable writing anywhere, no real words in any "
         "language, no alphabet and no placeholder text of any kind")

PLATE = ("one simple flat curved shoulder plate shape, a plain rounded shell form drawn with wobbly "
         "black outlines in SOFT IVORY, with no studs, no rivets, no engraving and no metal shine")

def RESERVED_FOR(word):
    return [("CORAL RED",  "the one figure this scene names as the soloist"),
            ("MUTED TEAL", f"the {word} figures this scene names as the other members")]


SAME_HAIR = ("BOTH FIGURES HAVE EXACTLY THE SAME HAIR AS ONE ANOTHER: short flat solid black hair "
             "cropped close to the head, ending well above the ear on both of them. Neither figure has "
             "a chin-length bob, neither has hair reaching the jaw or the neck, and neither has hair "
             "framing the sides of the face. The two are drawn as the same kind of figure as every "
             "other figure in this set and differ ONLY in the colour of the jacket.")
