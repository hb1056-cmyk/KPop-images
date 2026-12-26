# -*- coding: utf-8 -*-
# Reusable clause constants for the jennie-borrowed-cool scene doc.
#
# SHARED BLOCK, BYTE-IDENTICAL. FIG, FREE, NEAR, NOWORDS, SPARSE, FB, BUILDING,
# ROWOF, COUNT_NEIGHBOURS and COUNTED are spliced in from
# projects/key-dressed-the-song/gen/clauses.py, which carries FIG and SPARSE
# from the house Style 3 set. They were extracted by script rather than retyped,
# and gen_scenes.py re-extracts every one of them and asserts equality rather
# than trusting this comment.
#
# THIS SUBJECT IS NEW TO THE CHANNEL. The repeat-subject diff found no project
# led by her or by her group, and zero hits anywhere in the repo for either
# fashion house, so there is no palette to inherit and no sibling argument to
# keep clear of. Her colour is set here for the first time.
#
# THE NAMED CAST ARE ALL WOMEN, which is unusual for this style and has to be
# said in as many words. The house FIG clause makes every figure male by
# default - short flat hair, no exceptions - so LEAD and MEMBERS override it
# explicitly, the way projects/ejae-the-fit-test does for its singer. The
# override is deliberately narrow: it changes the HAIR LENGTH of the named
# figures and nothing else, and every unnamed crowd figure keeps the house
# default.
#
# WHAT IS BANNED, three fashion-adjacent projects. None of these is a sibling -
# the subject is new - but all three are about clothing, so they are kept apart
# by construction rather than by hoping the scenes differ:
#
#   key-dressed-the-song owns THE HANGER AND WHOSE HAND IS ON THE HOOK. HANGER,
#       HANGER_FIXED, HELD_BY_OTHER and HELD_BY_NAMED are NOT DEFINED here, so
#       a scene reaching for them raises NameError. The audit also greps every
#       scene for "hanger" and for "hook", and refuses any scene that makes a
#       hand the carrier of the argument.
#
#   key-second-stage owns THE TWO PLATFORMS and a white jacket ON A RAIL.
#       Neither UPPER nor STAGES_FIXED is defined, and the audit greps for
#       "rail" and for "platform".
#
#   minho-shop-window owns THE SHOP WINDOW. Not defined; the audit greps for
#       "window" and for "glass", so this project's slab can never be read as
#       a pane.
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

# ---- the colour system, generated from the cast so the two cannot drift ----
# NOT INHERITED. There is no precedent for this subject, so these are chosen
# here: DEEP MAGENTA for the lead because it is distinctive and sits nowhere
# near the charcoal the houses wear, SLATE BLUE for the other members. Both
# already have predicates in bin/check_frames.py, which is a hard requirement -
# a cast colour the frame checker cannot test is a cast colour with no check at
# all, and that hole cost a whole set on 2026-10-30.
#
# "the figure or figureS" is deliberate. One scene sets the before and the after
# side by side and therefore draws TWO leads, and RES() has to permit that
# without loosening the rule for every other scene.
RESERVED = [
    ("DEEP MAGENTA", "the figure or figures this scene names as the lead"),
    ("SLATE BLUE",   "the three figures this scene names as the other members"),
]
RESERVED_NAMES = [c[0] for c in RESERVED]
COMPANY = "CHARCOAL GRAPHITE GREY"
ACCENT  = "MUTED GOLD"

# The company colour carries THREE objects in this project, not one, so every
# clause that reserves it has to name all three or the slab and the emblem are
# unpinned - and an unpinned object takes a reserved colour as soon as nothing
# else in the frame is using it.
COMPANY_OBJECTS = "the company building, the company slab and the company emblem"


def RES():
    bits = ["RESERVED COLOURS, do not break these: "]
    bits.append("; ".join(f"{c} belongs ONLY to {who}" for c, who in RESERVED))
    bits.append(f"; {COMPANY} belongs ONLY to {COMPANY_OBJECTS} and is NEVER "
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
            f"all one colour. {COMPANY} stays reserved for {COMPANY_OBJECTS} and "
            f"{ACCENT} for musical notes, and neither is ever a jacket colour.")


def NOOBJ():
    """The reserved-colour guard for scenes with NO FIGURES AT ALL.

    Those scenes carry neither RES() nor NOCAST(), so before this existed
    nothing in their prompts reserved anything - which is exactly how a garment
    came back in the lead's colour in the three people-free frames of
    key-second-stage.
    """
    return ("There are no people in this drawing, so the reserved colours apply to the OBJECTS: not "
            "one object in this frame may be "
            + ", ".join(n.lower() for n in RESERVED_NAMES)
            + f" or {ACCENT.lower()}, except where this scene names that colour explicitly. "
            f"{COMPANY} belongs only to {COMPANY_OBJECTS}. Every other object is drawn in the "
            "colour this scene gives it, or in a plain neutral, and never in a colour reserved for a "
            "person.")


# ---- the cast ----
#
# THE HAIR OVERRIDE IS STATED TWICE ON PURPOSE, once here and once in each
# clause, because the house FIG text in this same file says the opposite and the
# model reads both.

FEMALE_HAIR = ("shoulder-length flat solid black hair framing the white circle head, drawn as one "
               "solid black shape with no strands and no parting")

LEAD = ("one figure in a DEEP MAGENTA jacket who is a young woman - THIS FIGURE IS FEMALE, with "
        + FEMALE_HAIR + " rather than the short flat hair the style block gives every other figure, "
        "standing square to the viewer with her arms straight down at her sides")


def MEMBERS(word="three", desc="standing shoulder to shoulder facing the viewer"):
    """The other members, never individuated. All of them women, like the lead."""
    lo = {"two": ("one", "three"), "three": ("two", "four")}[word]
    return (f"exactly {word} figures in SLATE BLUE jackets, {word} young women - THESE FIGURES ARE "
            f"FEMALE, each with {FEMALE_HAIR} rather than the short flat hair the style block gives "
            f"every other figure - all of them dressed identically and never drawn as individuals, "
            f"{desc}. Count them carefully: {word} figures in SLATE BLUE, not {lo[0]} and not {lo[1]}")


# ---- the device, new to this project ----
#
# THE SLAB AND THE FIGURE, AND WHICH ONE IS TALLER.
#
# The script's question is the DIRECTION OF BORROWING: a fashion house normally
# lends its prestige to a performer, and here the lending appears to run the
# other way. So the device is one plain charcoal slab standing for the house and
# one figure standing for her, and the only thing that changes across the video
# is which of the two is the bigger object in the frame.
#
#   BEFORE  the slab is drawn TALL, more than twice her height. The house is the
#           large thing and she stands beside it. (2016 to early 2023.)
#   AFTER   the slab is drawn SHORT, no more than half her height. She is the
#           large thing and the house stands beside her. (The capsule onward.)
#
# gen_scenes.py asserts THE HEIGHT NEVER GOES BACK. Every slab frame is one
# state or the other, every BEFORE frame precedes every AFTER frame, and the
# flip happens exactly once, at the scene where the script puts the handover:
# the window in which the logo is redrawn in her handwriting. A tall slab after
# that point would state the opposite of the narration, and nothing in the
# prompt text alone would look wrong.
#
# WHY HEIGHT AND NOT A HAND. key-dressed-the-song already spent a whole video on
# whose hand is on an object, and reusing that spine would have made two
# clothing videos structurally identical. Height is also measurable from the
# prompt text, which is what lets the audit do its job.
#
# THE RATIO IS GEOMETRIC, NOT ANATOMICAL. "More than twice her height" and "half
# her height" are deliberate: an earlier phrasing compared the slab to her waist
# and her shoulder, which puts body words into a prompt for a video about
# clothing, and this file's own handling rule forbids that.

SLAB = ("one plain upright rectangular CHARCOAL GRAPHITE GREY slab with square corners and a flat "
        "top, drawn with wobbly black outlines, with no door, no windows, no sign and no writing "
        "anywhere on it")

SLAB_FIXED = ("THE SLAB IS THE SAME OBJECT EVERY TIME: always one plain upright charcoal graphite "
              "grey rectangle with square corners and a flat top, always standing directly on the "
              "same straight horizontal black ground line as the figure beside it, and never redrawn "
              "as a tower, a wall, a column, a plinth, a doorway or a pane of any kind. Only its "
              "HEIGHT changes from scene to scene, and this scene states that height exactly.")

TALL = ("THE SLAB IS DRAWN TALL: its flat top rises to MORE THAN TWICE the full height of the figure "
        "standing beside it, so the slab is plainly the larger of the two objects in this drawing. "
        "The figure is drawn small against it")

SHORT = ("THE SLAB IS DRAWN SHORT: its flat top reaches NO MORE THAN HALF the full height of the "
         "figure standing beside it, so the figure is plainly the larger of the two objects in this "
         "drawing. The figure is drawn large against it")


# ---- supporting objects ----
#
# THE EMBLEM stands in for a logo, which cannot be drawn: this house style bans
# every letter, word and number, so a mark that reads as a logo has to be purely
# geometric. It is charcoal because it belongs to the house, which also keeps it
# out of the way of both cast colours.
#
# THE TWO EMBLEMS ARE WORDED AS DIFFERENTLY AS THEIR SHAPES ALLOW. They sit near
# each other in the doc and share their subject, which is exactly the pairing
# that produced a wrong-but-valid frame on 2026-10-02, so they do not share
# phrasing beyond the colour.

EMBLEM = ("one plain flat emblem drawn as a single neat CHARCOAL GRAPHITE GREY ring, perfectly round "
          "and even in thickness all the way around, with a smaller solid CHARCOAL GRAPHITE GREY disc "
          "centred inside it and clear of it, and no letters, no words and no numbers on it anywhere")

EMBLEM_HAND = ("one loose hand-drawn CHARCOAL GRAPHITE GREY loop, sketched in a single wobbly stroke "
               "that does not quite close and is visibly uneven in thickness, lumpy on one side and "
               "thin on the other, looking like a shape somebody drew quickly by hand rather than a "
               "printed one, and carrying no letters, no words and no numbers anywhere")

# WHITE, and pinned, for the same reason key-dressed-the-song pinned its jacket:
# an object whose colour is not named takes a reserved colour as soon as no
# figure in the frame is using it. White is chosen because it is on neither the
# free list nor the reserved list, so it can collide with nothing - and because
# it keeps the pastel palette the script describes out of the drawing entirely,
# where a lilac or a chalk blue would have sat close to a reserved colour and
# given bin/check_frames.py a false positive to chew on.
GARMENT = ("a plain WHITE folded garment shape drawn flat with wobbly black outlines, no pattern, no "
           "buttons and no detail, white and nothing else - never magenta, never pink, never blue")


def GARMENTS(word="three"):
    lo = {"two": ("one", "three"), "three": ("two", "four")}[word]
    return (f"exactly {word} identical plain WHITE folded garment shapes of the same size, drawn flat "
            f"with wobbly black outlines, no pattern, no buttons and no detail, all of them white and "
            f"nothing else - never magenta, never pink, never blue. Count them carefully: {word} "
            f"garment shapes, not {lo[0]} and not {lo[1]}")


# AN UNNAMED GROUP STANDING BESIDE THE LEAD TAKES THE MEMBERS' COLOUR.
#
# Found on 2026-10-31, in the two frames that drew it: scenes 4 and 14 both put
# the lead beside "exactly THREE small plain figures" and both came back with
# those three in SLATE BLUE, the colour reserved for the other members. Every
# other crowd scene in the set was clean, which is the tell - the trigger is not
# "a crowd", it is a crowd whose DESCRIPTION MATCHES THE MEMBERS' OWN SIGNATURE.
# MEMBERS() reads "exactly three figures in SLATE BLUE jackets", so a scene
# saying "exactly three figures" next to the lead is asking for them by shape.
#
# RES() already forbade it, at the end of the prompt. That was not enough: the
# ban has to sit ON THE FIGURES, where they are described. Same lesson as the
# trousers rule, which also had to move next to the garment it governs.
def PLAIN(word, desc=""):
    lo = {"one": ("none", "two"), "two": ("one", "three"), "three": ("two", "four"),
          "four": ("three", "five"), "five": ("four", "six")}[word]
    return (f"exactly {word} small plain figures{desc}. NONE OF THESE {word.upper()} FIGURES IS A "
            f"NAMED PERSON: they are anonymous background figures, and not one of them wears DEEP "
            f"MAGENTA or SLATE BLUE on a jacket, on trousers or on shoes. In particular they are NOT "
            f"the group of three in slate blue that other scenes draw - they are strangers. Each of "
            f"them wears ONLY colours from this CLOSED list and nothing else at all: " + FREE + ", "
            f"and the {word} of them should be visibly varied across that list rather than all one "
            f"colour as a group. Count them carefully: {word} figures, not {lo[0]} and not {lo[1]}")


NOTES = ("exactly THREE small plain MUTED GOLD musical note shapes of the same size, each drawn as a "
         "solid filled oval with one straight stem rising from it, evenly spaced one above another "
         "and clear of one another. Count them carefully: three notes, not two and not four")

# The comparison frame draws the lead twice, at two sizes, and the two have to
# read as the same person or the frame says something else entirely. Stated at
# scene level because it applies to exactly one scene.
SAME_FIGURE = ("THE TWO FIGURES IN DEEP MAGENTA ARE THE SAME KIND OF FIGURE AS ONE ANOTHER in every "
               "respect: the same jacket colour, the same shoulder-length flat solid black hair, the "
               "same face, the same pale neutral trousers and the same shoes. They differ ONLY in how "
               "large they are drawn. Neither of them is given different hair, a different garment or "
               "a different colour from the other.")
