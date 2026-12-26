# -*- coding: utf-8 -*-
# Reusable clause constants for the shinee-tribute-came-last scene doc.
#
# SHARED BLOCK, BYTE-IDENTICAL. Everything from FIG down to the end of the
# recurring-motif list is spliced in from projects/shinee-no-slot-to-fill,
# which is this video's closest sibling: same four men, same absent fifth, same
# February 2018 staging. gen_scenes.py re-extracts each block and asserts
# equality rather than trusting this comment.
#
# THE CAST COLOURS ARE DELIBERATELY UNCHANGED, now for the fourth SHINee
# project running. The leader deep indigo, the one who speaks scarlet red, the
# one who visits grass green, the youngest warm ochre, the absent fifth pearl
# aqua blue and never a garment, the industry charcoal graphite grey. A viewer
# who saw any of the earlier videos reads this row without being told who is
# who, and changing a colour would be a silent continuity break no audit catches.
#
# PEARL AQUA BLUE EARNS ITS KEEP TWICE HERE. In the siblings it is simply the
# colour of the absent fifth. In this script it is also a stated fact: the lone
# microphone in the "Our Page" video glows in the fandom's own colour. So the
# device colour and the reported colour are the same colour, and that is not a
# coincidence the frames should hide.
#
# MICSTAND and ROSE come across unchanged because this video is built on the
# same Tokyo Dome staging that introduced them. Two projects drawing the same
# night must draw it identically or the shared image stops being shared.
#
# WHAT IS BANNED. The sibling's spine was THE SLOT - a plain unbroken black
# rectangle standing for a POSITION the industry drew, deliberately not the same
# object as the dotted aqua person-shaped absence. That distinction WAS its
# argument. This video argues about sequence instead, so SLOT and SLOTROW are
# NOT DEFINED here and a scene reaching for either raises NameError at build
# time.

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
# Every blue, green, teal, red, orange, ochre and lilac is deliberately absent
# from the free list, because each one of those would collide with a reserved
# cast colour at small size. The backgrounds carry the colour range instead.
FREE = ("dusty lavender, warm grey, warm cream, sand beige, oatmeal, pale stone, soft khaki")

RES = ("RESERVED COLOURS, do not break these: SCARLET RED belongs ONLY to the figure this scene "
       "explicitly names as wearing it; DEEP INDIGO belongs ONLY to the figure this scene explicitly "
       "names as wearing it; GRASS GREEN belongs ONLY to the figure this scene explicitly names as "
       "wearing it; WARM OCHRE belongs ONLY to the figure this scene explicitly names as wearing it; "
       "PEARL AQUA "
       "BLUE is NEVER a garment colour at all and belongs ONLY to the empty place where a figure is "
       "missing, to dotted outlines and to small lamps, exactly as this scene describes; CHARCOAL "
       "GRAPHITE GREY belongs ONLY to broadcast equipment, company paperwork, calendars, schedules and "
       "notices and is NEVER a jacket colour. No crowd or background figure may wear scarlet red, deep "
       "indigo, grass green, warm ochre or pearl aqua blue - they wear ONLY colours from "
       "this CLOSED list and nothing else at all: " + FREE + ". That list is "
       "EXHAUSTIVE - if a colour is not on it, do not put it on a figure. In particular no figure other "
       "than the one this scene names may be red, scarlet, crimson, orange, gold, ochre, MUSTARD, "
       "YELLOW of any kind, amber, purple, plum, "
       "lilac, magenta, grass green, teal, aqua, turquoise or indigo. A crowd should be visibly varied "
       "across the allowed list rather than all one colour. This "
       "applies to EVERY GARMENT, not just jackets: the CLOSED list above governs an unnamed figure's "
       "JACKET, its TROUSERS and its SHOES alike, and all three must be colours from that list. "
       "Trousers are the usual place this slips - no figure may be given red, orange, ochre, plum, "
       "purple, lilac, aqua or grass green TROUSERS. No crowd or background figure may have a reserved "
       "colour on its jacket, on its trousers or on its shoes. THIS ALSO BINDS THE NAMED FIGURES: a "
       "figure named as wearing one reserved colour must NEVER wear a DIFFERENT reserved colour on any "
       "other garment - its trousers and shoes must be a free colour. Each reserved colour appears "
       "EXACTLY ONCE in the frame, on the one figure named as wearing it, and nowhere else at all. "
       "ONE EXPLICIT EXCEPTION: a plain horizontal or vertical CHART BAR or RULE is a graphic element "
       "and not clothing, so where this scene names such a bar in a reserved colour, draw it in that "
       "colour as asked. The reservation governs what people WEAR.")

NOCAST = ("This scene contains NO named cast member, so not one figure in it may wear scarlet red, deep "
          "indigo, grass green, warm ochre or pearl aqua blue on any garment - not on a "
          "jacket, not on trousers, not on shoes. Every figure wears ONLY colours from this CLOSED list "
          "and nothing else at all: " + FREE + ". That list is EXHAUSTIVE - if a colour is not on it, "
          "do not put it on a figure. The group should be visibly varied across the allowed list rather "
          "than all one colour. CHARCOAL GRAPHITE GREY stays reserved for broadcast equipment, "
          "paperwork, calendars and notices and is never a jacket colour, and PEARL AQUA BLUE stays "
          "reserved for empty places and small lamps and is never a garment colour.")

def FB(colour):
    """Full-bleed clause. docs/prompting.md 13: naming the specific colour is what
    makes it hold. The forbidden-border list must NOT name a colour - an earlier
    version hardcoded "cream", which is self-contradictory on a cream ground."""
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

SPEAKER = ("one figure in a SCARLET RED jacket, a young man with short flat solid black hair, standing "
           "square to the viewer with his arms straight down at his sides")
LEADER  = ("one figure in a DEEP INDIGO jacket, a young man with short flat solid black hair, standing "
           "square to the viewer with his arms straight down at his sides")
VISITOR = ("one figure in a GRASS GREEN jacket, a young man with short flat solid black hair, standing "
           "square to the viewer with his arms straight down at his sides")
YOUNGEST = ("one figure in a WARM OCHRE jacket, a young man with short flat solid black hair, standing "
            "square to the viewer with his arms straight down at his sides")

# The only figure in this video who is not male, stated explicitly because the
# style block makes every figure male by default.
MOTHER = ("one figure in a plain WARM GREY coat who is an older woman - THIS ONE FIGURE IS FEMALE, with "
          "shoulder-length flat solid black hair framing the white circle head, and she is the only "
          "figure in the whole drawing who is not a young man")

# ---- recurring motifs ----

def ROW(desc):
    return ("THE ROW: a single horizontal row of small figures standing shoulder to shoulder facing the "
            "viewer, evenly spaced across the middle of the frame, all exactly the same height, all "
            "standing on one straight horizontal black ground line that runs the full width of the "
            "frame. " + desc)

# The fifth member is never drawn as a solid figure anywhere in this video.
ABSENT = ("an upright figure-shaped outline drawn entirely with thin dotted broken PEARL AQUA BLUE "
          "lines and no colour fill at all, so it reads as a place rather than a person - no face "
          "drawn inside it, no eyes, no mouth and no hair, just the empty dotted outline of where a "
          "figure would stand")

GAP = ("a clean empty gap exactly one figure wide where a figure used to stand, completely empty with "
       "nothing drawn in it at all, not a shadow and not an outline")

GLOW = ("a single soft PEARL AQUA BLUE oval of light resting on the ground line, empty in the middle, "
        "marking the place where nobody is standing")

LETTER = ("an upright rectangular sheet of WARM CREAM paper with wobbly black outlines, its surface "
          "covered in short wavy black squiggle lines standing in for handwritten text. THE SQUIGGLES "
          "ARE PURE ABSTRACT WAVY MARKS AND NOT LETTERS: there must be no readable writing on it "
          "anywhere, no real words in any language, no alphabet, and absolutely NO Lorem ipsum and no "
          "Latin or English placeholder text of any kind. If a mark could be read as a letter or a "
          "word, it is wrong - draw a plain wavy line instead")

DOC = ("a tall upright rectangular sheet of CHARCOAL GRAPHITE GREY paper with wobbly black outlines, its "
       "surface covered in short horizontal darker grey ruled lines standing in for text, with no "
       "readable writing on it anywhere")

MICS = ("a cluster of five small black microphones on thin straight black stalks, all pointing toward "
        "the figure from the right-hand side of the frame, with no hands and no arms holding them")

MIC1 = ("one single small black microphone on a thin straight black stand, drawn as a plain flat shape "
        "with a simple rounded head and no texture of any kind")

TROPHY = ("a small plain CHARCOAL GRAPHITE GREY trophy cup drawn as a simple flat rounded bowl on a "
          "short stem and a square base, with wobbly black outlines and no detail on it at all")

def BUBBLE(inside):
    return ("one large plain WARM CREAM speech bubble with wobbly black outlines and a short pointed "
            "tail, " + inside)

CAL = ("a large plain CHARCOAL GRAPHITE GREY calendar block drawn as a simple flat rectangle with "
       "wobbly black outlines, divided by thin black lines into seven columns and five rows of small "
       "empty cells, with no numbers and no writing in any cell")

STAGE = ("a low wide flat WARM CREAM platform with wobbly black outlines, drawn as one plain simple "
         "slab with no steps, no railings and no equipment standing on it")

LIGHTSTICK = ("a short plain WARM CREAM stick standing upright with one small rounded PEARL AQUA BLUE "
              "lamp on top of it, drawn as two simple flat shapes with wobbly black outlines")

CRACK = ("a single jagged black crack line, like a crack in a plaster wall, running from the top edge of "
         "the frame all the way down to the bottom edge, with sharp angular turns and no curves")

SLAB = ("one large plain CHARCOAL GRAPHITE GREY rectangle with wobbly black outlines, hanging in the "
        "upper part of the frame and suspended from the top edge by two thin straight black lines")

# ---- the February 2018 staging, inherited byte-identically ----
# Both objects come across unchanged from shinee-no-slot-to-fill, which
# introduced them for this exact night. The rose is DUSTY LAVENDER and not
# red for the reason that project gives: scarlet red is a reserved cast
# colour, and a red flower beside the scarlet figure would read as his.

MICSTAND = ("a tall thin straight black vertical microphone stand standing on a small flat black "
            "round base, with one small rounded black microphone head on top of it, drawn as a few "
            "plain flat shapes with no texture and no detail")

ROSE = ("one small flat DUSTY LAVENDER rose drawn as a simple round flower of five rounded petals "
        "with wobbly black outlines and no detail inside it. It is NOT red, NOT scarlet, NOT crimson, "
        "NOT ochre, NOT green and NOT indigo")

NOTE3 = ("three small solid black musical notes, each drawn as one filled oval with one short straight "
         "stem, floating in a loose rising diagonal line with clear space between them")

DISC = ("one flat WARM CREAM circle with wobbly black outlines and one small plain circular hole at its "
        "exact centre, drawn as a simple flat record with no grooves, no rings, no texture and no "
        "writing on it anywhere")

# ---- motifs new to this project ----
#
# THE THREE-PART ROW. This video's argument is not about who fills a place. It
# is about SEQUENCE: an anniversary album came out in three parts, two weeks
# apart, and the tribute was the third one. So the spine has to be a thing that
# can be drawn in an order, and whose order is visible at a glance.
#
# SEQ is three identical upright rectangles in a left-to-right row - the three
# parts of the release. One of them, and only ever one, carries the PEARL AQUA
# BLUE mark that stands for the tribute. WHICH ONE carries it is the whole
# video:
#
#   TRIBUTE_LAST   the mark is on the RIGHTMOST rectangle. What happened.
#   TRIBUTE_FIRST  the mark is on the LEFTMOST rectangle. What did not happen,
#                  and is drawn only inside the counterfactual.
#
# gen_scenes.py asserts the two are mutually exclusive, that TRIBUTE_FIRST
# appears ONLY in the counterfactual window, and that the mark is never on the
# middle rectangle and never on two at once. If the frames ever put the mark in
# the wrong place the video is arguing against itself, and no reader of the
# prompt text alone would notice.

MARK = ("one small solid PEARL AQUA BLUE square")

def SEQ(which):
    """The three-part row. `which` is 'last' or 'first' - nothing else."""
    assert which in ("last", "first")
    pos = "RIGHT-HAND" if which == "last" else "LEFT-HAND"
    other = "left-hand and the middle" if which == "last" else "middle and the right-hand"
    return ("THE THREE-PART ROW: exactly three identical plain upright WARM CREAM rectangles with "
            "wobbly black outlines, standing side by side in one straight horizontal row across the "
            "middle of the frame, evenly spaced with a clear even gap between each one and the next, "
            "all three exactly the same size and all three standing level with one another. Count them "
            "carefully: three rectangles, not two and not four. " + MARK + " sits in the middle of the "
            f"{pos} rectangle and nowhere else at all. The {other} rectangles are completely plain and "
            "empty inside, with nothing drawn in them. There is no mark on more than one rectangle, and "
            "no writing, no number and no letter on any of them.")

SEQ_FIXED = ("THE THREE RECTANGLES ARE THE SAME THREE OBJECTS EVERY TIME: always three, always the same "
             "size as one another, always in one level left-to-right row with clear gaps, and never "
             "redrawn as a stack, a column, a grid, a staircase or a set of boxes of different sizes.")

# ---- the full-frame rule, which is the other half of the argument ----
#
# The script names the industry convention outright: the audience should never
# see a gap. That needs two pictures that differ in exactly one respect, so the
# difference IS the point and nothing else moves.
#
#   FULLROW  figures shoulder to shoulder with no space between them.
#   GAPROW   the same row, same figure size, same ground line, with one clean
#            figure-wide space left open in it.
#
# These are deliberately NOT the sibling's SLOT: nothing marks the gap, nothing
# is drawn in it, and it is not a rectangle the industry ruled onto the ground.
# It is simply where somebody is not.

def FULLROW(desc=""):
    return ("THE CLOSED ROW: a single horizontal row of small plain figures standing shoulder to "
            "shoulder facing the viewer, touching one another along the whole row with NO space of any "
            "kind between any two of them, all exactly the same height, all standing on one straight "
            "horizontal black ground line that runs the full width of the frame. The row is unbroken "
            "from end to end: there is no gap in it anywhere. " + desc).rstrip()

def GAPROW(desc=""):
    return ("THE OPEN ROW: a single horizontal row of small plain figures standing shoulder to shoulder "
            "facing the viewer, all exactly the same height, all standing on one straight horizontal "
            "black ground line that runs the full width of the frame, with " + GAP + " left open in the "
            "middle of the row. Nothing is drawn in that space: no outline, no mark, no rectangle and "
            "no shadow. The figures on either side of it have NOT closed up to fill it. " + desc).rstrip()

# ---- the memorial trap ----
#
# The risk the script names is a group turning into a symbol: a thing that can
# be visited but cannot change. PLINTH is that, and it is the one object in the
# video that is deliberately static and slightly too grand for the hand it is
# drawn in.

PLINTH = ("one plain flat PALE STONE pedestal drawn as a simple wide rectangle standing on a slightly "
          "wider flat base, with wobbly black outlines and no carving, no inscription and no detail on "
          "it at all")

# ---- the calendar that does not stop ----

ARROW = ("one long straight horizontal black arrow running left to right with a plain simple triangular "
         "head at its right end and no feathering and no detail")

STAIRS = ("a plain flight of steps drawn as four flat WARM CREAM rectangles of equal size stacked in a "
          "rising left-to-right stair shape with wobbly black outlines, each step sitting on the one "
          "below it, with no railing and no detail")
