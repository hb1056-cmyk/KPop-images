# -*- coding: utf-8 -*-
# Reusable clause constants for the minho-the-long-way-around scene doc.
# Written once, reused verbatim, so repeated wording is byte-identical.
#
# The shared block below (FIG through SPARSE) is copied BYTE-IDENTICALLY from
# shinee-no-slot-to-fill, shinee-always-five, shinee-five-every-year and
# ejae-the-fit-test, and gen_scenes.py asserts that equality rather than
# trusting this comment.
#
# THE CAST COLOURS HERE ARE DELIBERATELY NEW, NOT CARRIED OVER. This is a
# solo biography, not a sequel to either prior SHINee ensemble video or to
# minho-four-relationships - no scene, image or callback is shared with any
# of them, so there is nothing to keep continuous. (The two existing Minho
# projects already disagree with each other on his colour - crimson in
# minho-four-relationships, grass green in shinee-no-slot-to-fill - so there
# was no single scheme to inherit even if continuity were wanted here.)
#
# Minho carries SCARLET RED throughout, on-theme for "Flaming Charisma." The
# four other members appear only as a historical set (the Ace/Base/Face/Voice
# rhyme sequence) and in a handful of named beats, so each gets one locked
# colour of its own: Taemin GRASS GREEN (first, "opened the door"), Jonghyun
# DEEP INDIGO (the one who is gone), Key WARM OCHRE, Onew DUSTY PLUM. Industry
# stays CHARCOAL GRAPHITE GREY as always.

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

MINHO = ("one figure in a SCARLET RED jacket, a young man with short flat solid black hair, standing "
         "square to the viewer with his arms straight down at his sides")
TAEMIN = ("one figure in a GRASS GREEN jacket, a young man with short flat solid black hair, standing "
          "square to the viewer with his arms straight down at his sides")
JONGHYUN = ("one figure in a DEEP INDIGO jacket, a young man with short flat solid black hair, standing "
            "square to the viewer with his arms straight down at his sides")
KEY = ("one figure in a WARM OCHRE jacket, a young man with short flat solid black hair, standing "
       "square to the viewer with his arms straight down at his sides")
ONEW = ("one figure in a DUSTY PLUM jacket, a young man with short flat solid black hair, standing "
        "square to the viewer with his arms straight down at his sides")

# ---- generic recurring objects, inherited from the shared SHINee library ----

def ROW(desc):
    return ("THE ROW: a single horizontal row of small figures standing shoulder to shoulder facing the "
            "viewer, evenly spaced across the middle of the frame, all exactly the same height, all "
            "standing on one straight horizontal black ground line that runs the full width of the "
            "frame. " + desc)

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

DOC = ("a tall upright rectangular sheet of CHARCOAL GRAPHITE GREY paper with wobbly black outlines, its "
       "surface covered in short horizontal darker grey ruled lines standing in for text, with no "
       "readable writing on it anywhere")

CRACK = ("a single jagged black crack line, like a crack in a plaster wall, running from the top edge of "
         "the frame all the way down to the bottom edge, with sharp angular turns and no curves")

SLAB = ("one large plain CHARCOAL GRAPHITE GREY rectangle with wobbly black outlines, hanging in the "
        "upper part of the frame and suspended from the top edge by two thin straight black lines")

NOTE3 = ("three small solid black musical notes, each drawn as one filled oval with one short straight "
         "stem, floating in a loose rising diagonal line with clear space between them")

DISC = ("one flat WARM CREAM circle with wobbly black outlines and one small plain circular hole at its "
        "exact centre, drawn as a simple flat record with no grooves, no rings, no texture and no "
        "writing on it anywhere")


# ---- motifs new to this project ----
# This is a biography of one person across sixteen years, so the two new
# recurring images are a BOOKSHELF (Minho's own metaphor for the five-album
# set) and a PUZZLE (his own metaphor for being the last piece). A SOCCER
# BALL covers "wanted to be a footballer." The rest of the cast's five solo
# EPs reuse DISC and the generic EP-sleeve row below.

SHELF = ("one long plain flat WARM CREAM horizontal shelf drawn as a single rectangle with wobbly "
         "black outlines, mounted on the wall with two short diagonal support brackets beneath it, "
         "drawn in the same naive flat style as every other object")

def PUZZLE(colours):
    """colours: list of 5 colour-name strings, left to right, for a complete set."""
    parts = ", then ".join(f"{c.upper()}" for c in colours)
    return (f"a row of exactly FIVE interlocking puzzle-piece shapes fitted together edge to edge with "
            f"simple wobbly black outlines, forming one short complete rectangle with no gaps and no "
            f"overlaps. From left to right the five pieces are coloured, in order: {parts}.")

PUZZLEGAP = ("a row of exactly FOUR interlocking puzzle-piece shapes fitted together edge to edge "
             "with simple wobbly black outlines, each a different flat colour, forming most of a "
             "short rectangle. To their right is a GAP exactly one piece wide, shaped like the "
             "missing interlocking piece, completely empty with nothing drawn inside it at all - not "
             "a shadow, not an outline, not a colour of any kind")

BALL = ("one small round football drawn as a simple flat white circle with a pattern of black "
        "pentagon shapes on its surface, with wobbly black outlines and no shading or highlight")

def EPROW(desc):
    return ("THE EP ROW: a single horizontal row of identical small upright rectangular sheets of "
            "WARM CREAM with wobbly black outlines, standing on end like books on a shelf, evenly "
            "spaced, all the same size, all sitting on one straight horizontal black ground line "
            "that runs the full width of the frame. " + desc)

TORCH = ("one single torch drawn as a simple flat shape: a short straight CHARCOAL GRAPHITE GREY "
         "handle topped by a rounded flame shape in flat WARM CREAM with wobbly black outlines, no "
         "shading, no glow, no gradient")

RINGS = ("five simple flat circle outlines, all the same size, drawn with thin black lines and no "
         "colour fill at all, overlapping in a single horizontal row the way Olympic rings do - they "
         "are a plain uncoloured line diagram, not the real multi-colour Olympic mark, and this scene "
         "uses them only as a generic symbol for the Olympics")

CLAPPER = ("one small flat film clapperboard drawn as two simple rectangles, a striped black-and-"
           "white top board and a plain CHARCOAL GRAPHITE GREY bottom board, hinged at the back left "
           "corner, with wobbly black outlines and no texture")

TVSCREEN = ("one plain upright rectangle of CHARCOAL GRAPHITE GREY with a thin black outline, "
            "standing on a short flat stand, with a small flat WARM CREAM circle in its centre "
            "standing in for a glowing screen dot")
