# -*- coding: utf-8 -*-
# Reusable clause constants for the shinee-songs-keep-coming-back scene doc.
#
# The shared block below (FIG through SPARSE) is copied BYTE-IDENTICALLY from
# shinee-home-base, shinee-no-slot-to-fill, shinee-always-five,
# shinee-five-every-year, ejae-the-fit-test, trainee-debt-three-endings,
# taemin-came-back-different, minho-the-long-way-around and
# onew-longest-way-back, and gen_scenes.py asserts that equality rather than
# trusting this comment.
#
# NO CAST COLOURS ARE RESERVED IN THIS PROJECT. This is the first SHINee
# script with zero member names in it - the argument is about the songs, not
# the people - so Onew/Key/Minho/Taemin never appear and every scene with
# figures uses NOCAST. The RES clause, ONEW/KEY/MINHO/TAEMIN constants and the
# CLASH dict exist unused below purely so this file keeps the same shape as
# its siblings; gen_scenes.py's "a scene with figures must carry a colour
# rule" audit still passes because every scene here is NOCAST.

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

# ---- the cast, written out in full every time they appear (UNUSED here) ----

ONEW = ("one figure in a WARM OCHRE jacket, a young man with short flat solid black hair, standing "
        "square to the viewer with his arms straight down at his sides")
KEY = ("one figure in a CORAL RED jacket, a young man with short flat solid black hair, standing "
       "square to the viewer with his arms straight down at his sides")
MINHO = ("one figure in an OLIVE GREEN jacket, a young man with short flat solid black hair, standing "
         "square to the viewer with his arms straight down at his sides")
TAEMIN = ("one figure in a DEEP INDIGO jacket, a young man with short flat solid black hair, standing "
          "square to the viewer with his arms straight down at his sides")

# ---- generic recurring objects, inherited from the shared SHINee library ----

def ROW(desc):
    return ("THE ROW: a single horizontal row of small figures standing shoulder to shoulder facing the "
            "viewer, evenly spaced across the middle of the frame, all exactly the same height, all "
            "standing on one straight horizontal black ground line that runs the full width of the "
            "frame. " + desc)

MIC1 = ("one single small black microphone on a thin straight black stand, drawn as a plain flat shape "
        "with a simple rounded head and no texture of any kind")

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

NOTE3 = ("three small solid black musical notes, each drawn as one filled oval with one short straight "
         "stem, floating in a loose rising diagonal line with clear space between them")

DISC = ("one flat WARM CREAM circle with wobbly black outlines and one small plain circular hole at its "
        "exact centre, drawn as a simple flat record with no grooves, no rings, no texture and no "
        "writing on it anywhere")

DOME = ("a wide, low WARM CREAM half-dome building with a flat base line and one plain rectangular "
        "doorway at its centre, drawn as a simple flat curved shape with wobbly black outlines and no "
        "texture, no windows and no detail on its curved surface")

def RANKROW(n, highlight_pos):
    return (f"a single horizontal row of exactly {n} small identical WARM CREAM rectangles side by "
            f"side, all the same size, evenly spaced, all empty except the rectangle in position "
            f"{highlight_pos} from the left, which is filled solid CORAL RED")

# ---- motifs new to this project ----
# The meme section's own metaphor is a DOOR ("best case, the meme is a door"),
# so the door is the single most important new motif and it is kept to this
# one job rather than reused for anything else, unlike in onew-longest-way-back
# where it stood for several different things. TORNDOC is reused for the
# Sherlock "two songs taken apart and rebuilt" beat - same shape, same idea,
# different sentence.

DOOR = ("one single flat upright door shape with a plain rectangular frame and one small round "
        "doorknob, drawn with wobbly black outlines in the same naive style as every other object, "
        "standing alone with no wall or building around it")

SMBUILD = ("one tall CHARCOAL GRAPHITE GREY rectangular building block with a flat roofline and one "
           "small rectangular doorway cut into its front, drawn with wobbly black outlines and no "
           "windows")

TORNDOC = ("a tall upright rectangular sheet of CHARCOAL GRAPHITE GREY paper with wobbly black "
           "outlines, its surface covered in short horizontal darker grey ruled lines standing in for "
           "text, torn raggedly in two along a jagged diagonal line with a visible gap between the two "
           "halves")

QMARK = ("one large black question mark, drawn with a thick wobbly hand-drawn outline and filled WARM "
         "CREAM")

TROPHY = ("a small plain SAND BEIGE trophy cup drawn as a simple flat rounded bowl on a "
          "short stem and a square base, with wobbly black outlines and no detail on it at all")

SCREEN = ("one flat rectangular screen shape with rounded corners and a thin wobbly black outline, its "
          "face a single flat blank WARM CREAM rectangle with no icons, no buttons and no writing on it "
          "anywhere, propped upright on a short simple stand with no cables and no other detail")

PHONE = ("one small upright rectangular phone shape with rounded corners and a thin wobbly black "
         "outline, its face a single flat blank WARM CREAM rectangle with no icons, no buttons and no "
         "writing on it anywhere, standing upright on its own with nothing holding it")

CRITTER = ("one small simple cartoon-animal silhouette with two round ears on top of a plain rounded "
           "head and an oval body, drawn flat in SOFT KHAKI with a wobbly black outline and no face "
           "detail beyond two small black dot eyes - generic and invented, not based on any existing "
           "character")

DRUM = ("one small simple cylindrical drum standing upright on its flat end, drawn as a plain flat "
        "shape in SAND BEIGE with a wobbly black outline and one single straight horizontal line near "
        "its top standing in for the drum skin seam, with no texture of any kind")

SOUNDWAVE = ("three vertical solid black bars of different heights standing side by side on a single "
             "straight ground line, like a simple flat sound-level display, drawn with no texture and "
             "no gradient")

# THE WOMAN OVERRIDE. The style block makes every figure male by default, and
# this project draws two different real women (Lee Hyo-ri, Bebe Rexha) across
# ten scenes - never in the same frame, so one override phrase serves both,
# the same technique ejae-the-fit-test used for its one female SINGER
# constant, except here there is no reserved colour to tie it to, because this
# project reserves none at all.
WOMAN = ("who is a young woman - THIS ONE FIGURE IS FEMALE, not a young man, with shoulder-length flat "
         "solid black hair framing the white circle head instead of the short flat hair every male "
         "figure has, and she is the only figure in the frame who is not a young man")
