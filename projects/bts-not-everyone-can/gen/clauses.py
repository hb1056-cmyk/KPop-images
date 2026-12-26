# -*- coding: utf-8 -*-
# Reusable clause constants for the bts-not-everyone-can scene doc.
#
# SHARED BLOCK, BYTE-IDENTICAL. FIG, FREE, NEAR, NOWORDS, SPARSE, FB, BUILDING,
# ROWOF, COUNT_NEIGHBOURS and COUNTED are spliced in from
# projects/jennie-borrowed-cool/gen/clauses.py, which carries them from
# key-dressed-the-song, which carries FIG and SPARSE from the house Style 3 set.
# They were extracted by script rather than retyped, and gen_scenes.py
# re-extracts every one of them and asserts equality rather than trusting this
# comment.
#
# THIS SUBJECT IS NOT NEW, AND THIS IS THE IMPORTANT COMMENT IN THIS FILE.
# scripts/04-grammy-bts.txt and prompts/04-grammy-bts.md are a SHIPPED VIDEO ON
# THE SAME EVENT: the Grammys' new Asian Pop category and the BTS refusal. That
# video was Style 1, thirty-one scenes, and its argument was the institutional
# pattern - Best World Music Album, the 2021 rename, the Oscars' foreign-language
# category, corporate diversity panels. This video's argument is the ENTRY RULE
# and the asymmetry of who can afford to refuse, and it reaches a different
# conclusion from different evidence. See 01-factcheck.md.
#
# SO THE SEPARATION HAS TO BE BY CONSTRUCTION, NOT BY INTENTION, and it is
# enforced two ways that a comment cannot be:
#
#   1. gen_scenes.py greps 01-script.txt for the SIBLING'S ARGUMENT TERMS and
#      refuses to build if this script has drifted into reusing them.
#   2. The sibling's VISUAL VOCABULARY is banned in prose. Its prompt doc leans
#      on standalone doors (ten of them), shelves, boxes and trophies; the
#      authored prose here may contain none of those words. The house BUILDING
#      clause happens to describe a doorway, and SPARSE happens to use the word
#      trophy as an example object, so both scans run over AUTHORED() text with
#      every clause constant subtracted - the same read-the-clause-that-forbids-it
#      trap this repo keeps rediscovering.
#
# OTHER PROJECTS' SPINES MUST NOT EXIST HERE EITHER. jennie-borrowed-cool owns
# THE SLAB AND WHICH OF TWO THINGS IS TALLER; key-dressed-the-song owns THE
# HANGER; key-second-stage owns THE TWO PLATFORMS; minho-shop-window owns THE
# SHOP WINDOW. None of their constants is defined here, so a scene reaching for
# one raises NameError, and the audit greps the authored prose for each motif.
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
#
# NOT INHERITED, and deliberately NOT the sibling video's palette either - that
# one was Style 1, which has no reserved-colour system at all, so there is
# nothing to inherit and nothing to clash with.
#
# DEEP INDIGO is the act that walked away and GRASS GREEN is the acts that
# entered, because those two are the argument: the whole last act of the script
# is that the same category reads differently depending on which of them you
# are. They are perceptually far apart, far from the charcoal the institution
# wears, and far from the gold of the disc - which matters, because
# docs/prompting.md 24 records a free colour reading as a cast colour purely by
# being a neighbouring hue. WARM OCHRE was the first choice for the entrants and
# was dropped for exactly that reason: it sits next to MUTED GOLD, and the frame
# checker's ochre predicate would have had the disc to chew on in every frame.
#
# Both cast colours already have predicates in bin/check_frames.py, which is a
# hard requirement - a cast colour the frame checker cannot test is a cast colour
# with no check at all - and gen_scenes.py asserts it rather than assuming it.
RESERVED = [
    ("DEEP INDIGO", "the figure or figures this scene names as the act that walked away"),
    ("GRASS GREEN", "the figure or figures this scene names as the acts that entered"),
]
RESERVED_NAMES = [c[0] for c in RESERVED]
COMPANY = "CHARCOAL GRAPHITE GREY"
ACCENT  = "MUTED GOLD"

# The company colour carries FOUR kinds of object in this project, so every
# clause that reserves it has to name all four or the trays and the bars are
# unpinned - and an unpinned object takes a reserved colour as soon as nothing
# else in the frame is using it (docs/fixed-grid-mode.md, twice).
COMPANY_OBJECTS = ("the institution building or buildings, the two trays and the ground line")


def RES():
    bits = ["RESERVED COLOURS, do not break these: "]
    bits.append("; ".join(f"{c} belongs ONLY to {who}" for c, who in RESERVED))
    bits.append(f"; {COMPANY} belongs ONLY to {COMPANY_OBJECTS} and is NEVER "
                f"a jacket colour; {ACCENT} belongs ONLY to the small round disc "
                "and is NEVER a garment. ")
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
            f"{ACCENT} for the small round disc, and neither is ever a jacket colour.")


def NOOBJ():
    """The reserved-colour guard for scenes with NO FIGURES AT ALL.

    Those scenes carry neither RES() nor NOCAST(), so before this existed
    nothing in their prompts reserved anything - which is how a garment came
    back in the lead's colour in the three people-free frames of
    key-second-stage. This project has a lot of people-free frames, because the
    device is two objects and a disc, so the hole would have been wide here.
    """
    return ("There are no people in this drawing, so the reserved colours apply to the OBJECTS: not "
            "one object in this frame may be "
            + ", ".join(n.lower() for n in RESERVED_NAMES)
            + f", except where this scene names that colour explicitly. "
            f"{COMPANY} belongs only to {COMPANY_OBJECTS}, and {ACCENT} belongs only to the small "
            "round disc. Every other object is drawn in the colour this scene gives it, or in a "
            "plain neutral, and never in a colour reserved for a person.")


# ---- the cast ----
#
# ONE FIGURE, NOT SEVEN, AND THAT IS A DELIBERATE SEPARATION FROM THE SIBLING.
# The shipped video's second frame is "seven small stick figures standing in a
# row, each holding up a small phone screen reading NO", and seven-in-a-row is
# its signature image. So the act is drawn here as ONE figure almost everywhere,
# and the row of seven exists for exactly one window - the one where the script
# says all seven posted - where leaving it out would be a worse offence than the
# echo.
ACT = ("one figure in a DEEP INDIGO jacket, drawn at full height and standing squarely on the "
       "ground line")

# COUNT_NEIGHBOURS is inherited byte-exact and stops at six, so seven needs its
# own line rather than an edit that would break the equality assertion.
def COUNTED_SEVEN(thing):
    return f"Count them carefully: seven {thing}, not six and not eight."

def SEVEN():
    return ("a single horizontal row of exactly SEVEN figures in DEEP INDIGO jackets standing "
            "shoulder to shoulder facing the viewer, evenly spaced, all exactly the same height, "
            "all on one straight horizontal black ground line, and ALL SEVEN OF THEM TOGETHER AT "
            "THE LEFT-HAND SIDE OF THE FRAME rather than spread across it or arranged "
            "symmetrically about the centre. " + COUNTED_SEVEN("figures"))

def ENTRANTS(word="two", desc="standing shoulder to shoulder facing the viewer"):
    lo, hi = COUNT_NEIGHBOURS[word]
    return (f"exactly {word} figures in GRASS GREEN jackets {desc}, on one straight horizontal "
            f"black ground line, all of them the same height as one another. "
            f"Count them carefully: {word} figures, not {lo} and not {hi}.")

# AN UNNAMED GROUP DESCRIBED LIKE THE CAST GETS DRESSED LIKE THE CAST. Found on
# 2026-10-31 in jennie-borrowed-cool: two frames put unnamed figures beside the
# lead with the same count and the same words the cast clause uses, and both came
# back wearing the cast's reserved colour. The ban has to sit ON THE FIGURES,
# where they are described, not at the end of the prompt in RES().
#
# The exposure is worse here than it was there, because SEVEN() is "a row of
# exactly seven figures in DEEP INDIGO jackets on one ground line" and this
# script draws a great many anonymous rows of figures on one ground line.
def PLAIN(word, desc=""):
    return (f"exactly {word} small plain figures{desc}. NONE OF THESE {word.upper()} FIGURES IS A "
            f"NAMED PERSON: they are anonymous background figures, and not one of them wears DEEP "
            f"INDIGO or GRASS GREEN on a jacket, on trousers or on shoes. In particular they are "
            f"NOT the act in deep indigo that other scenes draw and NOT the acts in grass green - "
            f"they are strangers. Their jackets take ordinary varied colours from the closed free "
            f"list and nothing else.")


# ---- the device, new to this project ----
#
# TWO TRAYS, ONE DISC, AND WHICH TRAY THE DISC IS IN.
#
# The script's spine is a single line in the Grammys' entry system: a track may
# be entered in ONE performance category, so Best Asian Pop Music Performance
# and Best Pop Duo or Group Performance are mutually exclusive FOR THAT SONG.
# Everything else in the video follows from that - what BTS gave up, why the
# Academy's rebuttal is only half an answer, and why two Filipino groups
# entering two songs in two categories is the rule working rather than a
# loophole.
#
# So the device is the rule, drawn: two identical trays standing side by side,
# and one disc that can be in one of them or in neither, but never in both.
#
#   IN_LEFT   the disc rests in the left tray, the right tray is empty
#   IN_RIGHT  the disc rests in the right tray, the left tray is empty
#   OUTSIDE   both trays are empty and the disc sits on the ground between them
#   BOTH      TWO discs, one in each tray - and this is the only state with two
#
# WHY TRAYS AND NOT DOORS, SHELVES OR BOXES. The shipped sibling video on this
# same event drew standalone doors ten times, plus shelves, boxes and trophies,
# and "a side door" is that video's own coinage. Reusing any of them would have
# made two videos about one news story structurally identical. A shallow
# open-topped tray standing on the ground is none of those things: it is not on
# a wall like a shelf, it has no lid like a box, and nothing walks through it.
#
# WHAT THE AUDIT ENFORCES, in gen_scenes.py:
#
#   * every tray frame carries the pair, the invariant, and EXACTLY ONE state;
#   * NO FRAME EVER PUTS ONE DISC IN TWO TRAYS - which is the rule itself, and
#     the only way the drawing could contradict the narration;
#   * no disc is placed in a tray before the window where the script states the
#     rule, so the device cannot explain itself before it has been explained;
#   * BOTH appears only in the section about the groups that entered, because
#     two discs before that point would read as the thing the script spends four
#     minutes saying is impossible;
#   * no two tray frames sit next to each other, and each layout is used once
#     before any is used twice.
#
# THE TRAYS ARE CHARCOAL, THE DISC IS GOLD, AND BOTH ARE PINNED. An object whose
# colour is not named takes a reserved colour as soon as no figure in the frame
# is using it, and most of these frames have no figure in them at all.

TRAYS = ("exactly TWO plain shallow open-topped CHARCOAL GRAPHITE GREY trays of the same size "
         "standing side by side on one straight horizontal CHARCOAL GRAPHITE GREY ground line that "
         "runs the full width of the frame, with one clear wide gap between them, each tray drawn "
         "as a simple flat wide rectangle with a low rim and square corners in wobbly black "
         "outlines, carrying no pattern, no markings and no writing of any kind anywhere on it. "
         "Count them carefully: two trays, not one and not three")

TRAYS_FIXED = ("THE TWO TRAYS ARE THE SAME OBJECT EVERY TIME: always exactly two, always the same "
               "size and shape as one another, always the same charcoal graphite grey, always "
               "standing level side by side directly on the ground line. They are never stacked, "
               "never tilted, never one larger than the other, never carried and never hung on "
               "anything")

DISC = ("one small flat round MUTED GOLD disc with a wobbly black outline, plain and unmarked, with "
        "no pattern, no letters, no words and no numbers on it")

DISCS_TWO = ("exactly TWO small flat round MUTED GOLD discs of the same size as one another, each "
             "with a wobbly black outline, plain and unmarked, with no pattern, no letters, no "
             "words and no numbers on either of them. Count them carefully: two discs, not one and "
             "not three")

IN_LEFT = ("THE DISC IS IN THE LEFT TRAY: the single gold disc is resting inside the LEFT-HAND tray, "
           "sitting down in it so it clearly belongs to that tray, and THE RIGHT-HAND TRAY IS "
           "COMPLETELY EMPTY with nothing in it at all. There is only ONE disc in this whole "
           "drawing and it is in one tray only. Do NOT draw a second disc, and do NOT put anything "
           "in the right-hand tray")

IN_RIGHT = ("THE DISC IS IN THE RIGHT TRAY: the single gold disc is resting inside the RIGHT-HAND "
            "tray, sitting down in it so it clearly belongs to that tray, and THE LEFT-HAND TRAY IS "
            "COMPLETELY EMPTY with nothing in it at all. There is only ONE disc in this whole "
            "drawing and it is in one tray only. Do NOT draw a second disc, and do NOT put anything "
            "in the left-hand tray")

OUTSIDE = ("BOTH TRAYS ARE COMPLETELY EMPTY: there is nothing inside either tray, and the single "
           "gold disc is lying flat on the ground line in the gap BETWEEN the two trays, plainly "
           "outside both of them. There is only ONE disc in this whole drawing and it is in neither "
           "tray. Do NOT draw a second disc and do NOT put the disc inside a tray")

BOTH = ("ONE DISC IN EACH TRAY: there are TWO separate gold discs in this drawing, one resting "
        "inside the LEFT-HAND tray and one resting inside the RIGHT-HAND tray, so both trays hold "
        "exactly one disc each and neither tray holds two. The two discs are the same size as one "
        "another and they are not touching")

# ---- supporting objects ----
#
# THE BARS ARE WHITE, AND PINNED, for the same reason jennie-borrowed-cool
# pinned its garment white: white is on neither the free list nor the reserved
# list, so a bar can collide with nothing, and the counting frames are the ones
# where several identical objects share a frame - which is precisely when the
# model starts varying colours to make a picture look decorative.

def BARS(short_word, tall_word, ratio="MORE THAN THREE TIMES"):
    lo, hi = COUNT_NEIGHBOURS[short_word]
    return (f"exactly {short_word} plain WHITE upright rectangular bars standing in a group on the "
            f"LEFT of the frame, then one clear wide gap, then exactly {tall_word} plain WHITE "
            f"upright rectangular bars standing in a group on the RIGHT of the frame, every bar the "
            f"same width as every other and every bar drawn with wobbly black outlines and nothing "
            f"written on it. THE RIGHT-HAND GROUP IS DRAWN {ratio} AS TALL AS THE LEFT-HAND GROUP, "
            f"so the two groups are plainly different heights. All of the bars stand on one straight "
            f"horizontal CHARCOAL GRAPHITE GREY ground line that runs the full width of the frame")

LADDER = ("exactly THREE plain WHITE upright rectangular bars standing side by side in a single row "
          "on one straight horizontal CHARCOAL GRAPHITE GREY ground line, every bar the same width "
          "as the others and each drawn with wobbly black outlines and nothing written on it. THE "
          "THREE BARS STEP DOWN IN HEIGHT FROM LEFT TO RIGHT: the left bar is the tallest, the "
          "middle bar is plainly shorter than the left one, and the right bar is plainly shorter "
          "again than the middle one. Count them carefully: three bars, not two and not four")

def BUILDINGS(word):
    lo, hi = COUNT_NEIGHBOURS[word]
    return (f"exactly {word} flat rectangular CHARCOAL GRAPHITE GREY building shapes of the same "
            f"size standing in a single row with clear gaps between them, each one with a flat "
            f"roofline and a small plain rectangular opening cut into the front, drawn with wobbly "
            f"black outlines and no windows, no sign and no writing anywhere on any of them. "
            f"THE WHOLE ROW SITS WELL INSIDE THE FRAME with clear empty space between the row and "
            f"both the left and the right edge of the picture: not one of the buildings is cut off "
            f"or clipped by the edge, and the row is drawn narrower rather than letting the last "
            f"building run off the side. "
            f"Count them carefully: {word} buildings, not {lo} and not {hi}")

# The bookend draws the same picture twice, ten minutes apart. Stated at scene
# level because it applies to exactly two scenes, and asserted byte-identical in
# gen_scenes.py - which proves the PROMPT matches and nothing more. The second
# occurrence still gets read by eye, because a byte-identical bookend has needed
# four attempts to render the same way before now.
SAME_FIGURE = ("THE FIGURE IN DEEP INDIGO IS DRAWN EXACTLY AS IT IS DRAWN IN EVERY OTHER SCENE: the "
               "same height, the same plain modern jacket with a straight vertical front opening, "
               "the same short flat black hair, the same pale neutral trousers")


# THE RULEBOOK IS A CLOSED BOOK, NOT A SHEET OF PAPER, AND THAT IS NOT A STYLE
# CHOICE. docs/fixed-grid-mode.md records a sheet of paper failing to generate at
# all - torn, intact, alone, accompanied, carrying simulated text or carrying
# nothing - across two projects and more than a dozen sends, and its documented
# remedy is to prefer an envelope, a card or a closed book. This script is about
# a rulebook, so the object was going to be paper unless it was chosen not to be.
BOOK = ("one plain closed WHITE book lying flat and shut, drawn as a simple flat rectangle with a "
        "single straight line along one edge for the spine, in wobbly black outlines, with its "
        "covers closed so no page is visible, and with no pattern, no letters, no words and no "
        "numbers anywhere on it")

# An empty speech bubble is how an institution speaks in a style that bans every
# letter. The building-plus-speech-bubble composition is the one that finally
# rendered when onew-longest-way-back's lone document could not be generated at
# all, so it is a known-good shape rather than a new idea.
BUBBLE = ("one plain empty WHITE speech bubble shape with a wobbly black outline and a short pointed "
          "tail, completely blank inside, with no letters, no words, no numbers and no marks of any "
          "kind written in it")

ONEBAR = ("one plain WHITE upright rectangular bar standing by itself on one straight horizontal "
          "CHARCOAL GRAPHITE GREY ground line, drawn with wobbly black outlines and nothing written "
          "on it")

def SLOTS(word, tallest=None):
    """A row of equal white bars, optionally with one of them drawn taller.

    Used for the five new categories and for the three General Field categories
    the entry limit does not touch. The bars are discrete objects with gaps
    between them rather than tick marks on a line, because docs/prompting.md 23
    records tick marks defeating every counting technique in this file.
    """
    lo, hi = COUNT_NEIGHBOURS[word]
    out = (f"exactly {word} plain WHITE upright rectangular bars standing side by side in a single "
           f"row with a clear gap between each bar and the next, every bar the same width as the "
           f"others and each drawn with wobbly black outlines and nothing written on it, all of them "
           f"standing on one straight horizontal CHARCOAL GRAPHITE GREY ground line. ")
    if tallest:
        out += (f"ALL OF THE BARS ARE THE SAME HEIGHT AS ONE ANOTHER EXCEPT ONE: {tallest} is drawn "
                f"plainly taller than all the rest, and every other bar in the row is exactly the "
                f"same height as every other. ")
    else:
        out += "EVERY BAR IN THE ROW IS EXACTLY THE SAME HEIGHT AS EVERY OTHER BAR. "
    return out + f"Count them carefully: {word} bars, not {lo} and not {hi}"

# A long anonymous row, with the strangers ban attached. ROWOF() is inherited
# byte-exact and carries no colour ban, and SEVEN() is "a row of figures in DEEP
# INDIGO on one ground line" - so an unadorned long row is the exact shape that
# dressed a crowd in the cast's colour in the previous project. The ban travels
# with the row.
def CROWD(extra=""):
    return (ROWOF("many", extra) + ". NONE OF THESE FIGURES IS A NAMED PERSON: they are anonymous "
            "background figures, and not one of them wears DEEP INDIGO or GRASS GREEN on a jacket, "
            "on trousers or on shoes. In particular this row is NOT the row of seven in deep indigo "
            "that other scenes draw and NOT the acts in grass green - they are strangers. Their "
            "jackets take ordinary varied colours from the closed free list and nothing else")
