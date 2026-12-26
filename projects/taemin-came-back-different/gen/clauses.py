# -*- coding: utf-8 -*-
# Reusable clause constants for the taemin-came-back-different scene doc.
# Written once, reused verbatim, so repeated wording is byte-identical.
#
# The block from FIG down to SPARSE is SHARED, byte-for-byte, with
# shinee-five-every-year, shinee-always-five, ejae-the-fit-test and
# trainee-debt-three-endings. gen_scenes.py asserts that identity rather than
# trusting this comment. Do not "improve" a clause here without copying the
# change to all five.
#
# CAST COLOURS. Taemin keeps WARM OCHRE, the colour he already wears as the
# youngest member in shinee-five-every-year and shinee-always-five. He is the
# subject here rather than one of five, but the channel now has three videos
# with him in it and a colour change would read as a different person.
#
# PEARL AQUA BLUE IS REPURPOSED. In the two SHINee videos it marked the absent
# fifth member. There is no absent person in this story, so here it marks THE
# UNKNOWN SELF and THE EMPTY GAP - the man he had not met yet, the silence, the
# schedule with nothing in it. Same rule as before: never a garment colour,
# only dotted outlines, empty places and small lamps. Same rule also means the
# ABSENT motif still needs a LIGHT background or it renders near-white and
# vanishes; gen_scenes.py audits that.
#
# SCARLET RED is the company, following ejae-the-fit-test and
# trainee-debt-three-endings, where the institutional role wears it. NOTE THAT
# THE SCRIPT IS EXPLICIT THAT THE COMPANY IS NOT A VILLAIN. No scene may draw
# the company figure as looming, angry, larger than the subject, or standing
# over him. It is a role, not an antagonist, and the colour is inherited rather
# than chosen for menace.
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
# NO REAL NAME APPEARS IN ANY PROMPT. Every person in this story is a real named
# individual, and one of them is a living actor mentioned by name in the script.
# The public-figure refusal fires inconsistently, so a clean opening run proves
# nothing - the rule is absolute and gen_scenes.py asserts it programmatically
# before the scene doc is written.

# THE SUBJECT. Taemin. WARM OCHRE, carried over - see the header.
SUBJECT = ("one figure in a WARM OCHRE jacket, a young man with short flat solid black hair, standing "
           "square to the viewer with his arms straight down at his sides")

# The company. An institutional role, NOT an antagonist - see the header.
COMPANY = ("one figure in a SCARLET RED jacket, an older man with short flat solid black hair, standing "
           "square to the viewer with his arms straight down at his sides")

# Whoever is asking the questions: the magazine interviewer.
INTERVIEWER = ("one figure in a DEEP INDIGO jacket, a young man with short flat solid black hair, "
               "standing square to the viewer with his arms straight down at his sides")

# The administrative figure who moves him from the band to a desk. Deliberately
# ordinary: the script does not blame anybody for the transfer either.
OFFICER = ("one figure in a GRASS GREEN jacket, a young man with short flat solid black hair, standing "
           "square to the viewer with his arms straight down at his sides")

# NO FIGURE EXISTS FOR THE ACTOR NAMED IN THE TRUMAN SHOW LINE, on purpose. He
# is a living, named person and there was no honest way to draw him. The frame
# under that line uses the television-set motif instead, which is what the line
# is actually about.

# ---- recurring motifs ----

def ROW(desc):
    return ("THE ROW: a single horizontal row of small figures standing shoulder to shoulder facing the "
            "viewer, evenly spaced across the middle of the frame, all exactly the same height, all "
            "standing on one straight horizontal black ground line that runs the full width of the "
            "frame. " + desc)

# The man he had not met yet. Never drawn as a solid figure anywhere in this
# video - the whole point is that he could not yet be filled in. Needs a LIGHT
# background; gen_scenes.py audits that.
UNKNOWN = ("an upright figure-shaped outline drawn entirely with thin dotted broken PEARL AQUA BLUE "
           "lines and no colour fill at all, so it reads as a place rather than a person - no face "
           "drawn inside it, no eyes, no mouth and no hair, just the empty dotted outline of where a "
           "figure would stand")

GAP = ("a clean empty gap exactly one figure wide where a figure used to stand, completely empty with "
       "nothing drawn in it at all, not a shadow and not an outline")

GLOW = ("a single soft PEARL AQUA BLUE oval of light resting on the ground line, empty in the middle, "
        "marking the place where nobody is standing")

# THE FENCE. The central metaphor of the back half, and his own word for it.
# Deliberately low and plain: the script is explicit that it is comfortable, not
# a prison, so it must never read as a wall, a cage or a barbed enclosure.
FENCE = ("a low simple wooden picket fence drawn as a straight horizontal row of short flat SAND BEIGE "
         "vertical planks with rounded tops, evenly spaced with narrow gaps between them, joined by two "
         "thin horizontal SAND BEIGE rails, all with wobbly black outlines. IT IS LOW AND FRIENDLY, "
         "reaching only to about waist height on a standing figure. It is NOT a wall, NOT a cage, NOT a "
         "prison fence, NOT chain link and NOT barbed wire, and it has no spikes and no points")

# The army band he auditioned for and was moved out of.
HORN = ("one small plain MUTED BRASS GOLD trumpet drawn as a simple flat curved tube with three tiny "
        "round buttons on top and one wide round bell opening at the front end, with wobbly black "
        "outlines and no shine, no gloss and no highlights on it at all")

DRUM = ("one small plain WARM CREAM marching drum drawn as a simple flat cylinder seen from the side "
        "with two thin black hoops around its ends, with wobbly black outlines and no detail on it")

# The desk he was moved to.
DESK = ("one plain simple OATMEAL desk drawn as a flat rectangular top on two straight vertical legs, "
        "with wobbly black outlines, bare and with nothing on it unless this scene says otherwise")

# The television set, for the line about growing up while people watched.
TV = ("one small plain boxy OATMEAL television set drawn as a simple flat rectangle with a slightly "
      "smaller plain rectangular screen inside it, two tiny round knobs at one side and two short "
      "straight black aerial lines on top, with wobbly black outlines. The screen is EMPTY - flat plain "
      "PALE STONE with nothing drawn on it, no picture, no face and no writing")

MIC1 = ("one single small black microphone on a thin straight black stand, drawn as a plain flat shape "
        "with a simple rounded head and no texture of any kind")

NOTE3 = ("three small solid black musical notes, each drawn as one filled oval with one short straight "
         "stem, spaced apart and floating free with nothing connecting them")

TROPHY = ("a small plain CHARCOAL GRAPHITE GREY trophy cup drawn as a simple flat rounded bowl on a "
          "short stem and a square base, with wobbly black outlines and no detail on it at all")

def BUBBLE(inside):
    return ("one large plain WARM CREAM speech bubble with wobbly black outlines and a short pointed "
            "tail, " + inside)

# The phone, because the departure was confirmed in a message to fans and not in
# a company announcement. That distinction is a beat in the script, so the
# drawing has to be able to tell a phone from a press release.
PHONE = ("one small plain upright OATMEAL mobile phone drawn as a simple flat rounded rectangle with a "
         "slightly smaller plain rectangular screen inside it, with wobbly black outlines, and the "
         "screen covered in three short wavy black squiggle lines standing in for a typed message. THE "
         "SQUIGGLES ARE PURE ABSTRACT WAVY MARKS AND NOT LETTERS: no readable writing, no real words in "
         "any language, no alphabet, and absolutely NO Lorem ipsum")

DOC = ("a tall upright rectangular sheet of CHARCOAL GRAPHITE GREY paper with wobbly black outlines, its "
       "surface covered in short horizontal darker grey ruled lines standing in for text, with no "
       "readable writing on it anywhere")

CAL = ("a large plain CHARCOAL GRAPHITE GREY calendar block drawn as a simple flat rectangle with "
       "wobbly black outlines, divided by thin black lines into seven columns and five rows of small "
       "empty cells, with no numbers and no writing in any cell")

STAGE = ("a low wide flat WARM CREAM platform with wobbly black outlines, drawn as one plain simple "
         "slab with no steps, no railings and no equipment standing on it")

SLAB = ("one large plain CHARCOAL GRAPHITE GREY rectangle with wobbly black outlines, hanging in the "
        "upper part of the frame and suspended from the top edge by two thin straight black lines")

# Moving out, which is his own comparison for leaving the company.
BOX = ("one plain closed OATMEAL cardboard box drawn as a simple flat square with one straight "
        "horizontal black line across its middle standing in for the seam, with wobbly black outlines "
        "and no writing and no labels on it")

DOOR = ("one plain simple SAND BEIGE door drawn as a tall flat rectangle standing upright with one "
        "small round black handle at one side, with wobbly black outlines, standing on its own with no "
        "wall around it and nothing behind it")
