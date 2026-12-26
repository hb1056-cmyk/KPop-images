# -*- coding: utf-8 -*-
# Reusable clause constants for the trainee-debt-three-endings scene doc.
# Written once, reused verbatim, so repeated wording is byte-identical.
# Inherited from projects/shinee-five-every-year/gen/clauses.py with the cast
# roles changed; every clause here is load-bearing, see docs/prompting.md.
# FIG, FREE, RES, NOCAST, FB, SPARSE, NOWORDS and WORDS are BYTE-IDENTICAL to
# that file - they carry three runs of accumulated fixes and must not be
# 'improved' in place. This project is stage_mode=fixed-grid (see
# docs/fixed-grid-mode.md); the clause library is deliberately unchanged by
# that, so the two scene modes cannot drift apart.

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
# Four named roles, one reserved colour each. NO REAL NAME APPEARS IN ANY
# PROMPT: Minjun is a pseudonym for a real person, and Park Hae-wan and EJAE
# are real named people. The public-figure refusal fires inconsistently, so a
# clean opening run proves nothing - the rule is absolute.

# Minjun. The figure the video follows.
TRAINEE = ("one figure in a DEEP INDIGO jacket, a young man with short flat solid black hair, standing "
           "square to the viewer with his arms straight down at his sides")

# RETIRED - do not use. Refused live on scene 4 ('signing a contract') with:
# "I can't create more images for you today... I can't depict minors like that."
# Unlike the public-figure refusal (docs/automation.md), which fires inconsistently,
# a minor-depiction refusal is a hard content policy and should be assumed to fire
# every time, not gambled on. Every scene that needed a younger figure now uses the
# adult version instead; the age is carried by the narration, not the drawing.
# Kept here, unused, so the reason is visible if someone reaches for it again.
TRAINEE_YOUNG = ("one figure in a DEEP INDIGO jacket, a boy with short flat solid black hair, drawn "
                 "clearly SHORTER than any adult figure in the frame, about three quarters their "
                 "height, standing square to the viewer with his arms straight down at his sides")

# The company president.
PRESIDENT = ("one figure in a SCARLET RED jacket, an older man with short flat solid black hair, standing "
             "square to the viewer with his arms straight down at his sides")

# Park Hae-wan. The ordinary ending.
COACH = ("one figure in a GRASS GREEN jacket, a young man with short flat solid black hair, standing "
         "square to the viewer with his arms straight down at his sides")

# EJAE. The only figure in this video who is not male, stated explicitly
# because the style block makes every figure male by default.
WRITER = ("one figure in a WARM OCHRE jacket who is a young woman - THIS ONE FIGURE IS FEMALE, with "
          "shoulder-length flat solid black hair framing the white circle head, and she is the only "
          "figure in the whole drawing who is not a young man")

# RETIRED - do not use. See the note above TRAINEE_YOUNG.
WRITER_YOUNG = ("one figure in a WARM OCHRE jacket who is a young girl - THIS ONE FIGURE IS FEMALE, with "
                "shoulder-length flat solid black hair framing the white circle head, drawn clearly "
                "SHORTER than any adult figure in the frame, about two thirds their height, and she is "
                "the only figure in the whole drawing who is not male")

# ---- recurring motifs ----

def ROW(desc):
    return ("THE ROW: a single horizontal row of small figures standing shoulder to shoulder facing the "
            "viewer, evenly spaced across the middle of the frame, all exactly the same height, all "
            "standing on one straight horizontal black ground line that runs the full width of the "
            "frame. " + desc)

# The debut that does not arrive: an empty place in a line-up.
ABSENT = ("an upright figure-shaped outline drawn entirely with thin dotted broken PEARL AQUA BLUE "
          "lines and no colour fill at all, so it reads as a place rather than a person - no face "
          "drawn inside it, no eyes, no mouth and no hair, just the empty dotted outline of where a "
          "figure would stand")

GAP = ("a clean empty gap exactly one figure wide where a figure used to stand, completely empty with "
       "nothing drawn in it at all, not a shadow and not an outline")

GLOW = ("a single soft PEARL AQUA BLUE oval of light resting on the ground line, empty in the middle, "
        "marking the place where nobody is standing")

# THE central object. Handwritten, which is the whole point of the story, so it
# gets the squiggle treatment rather than the ruled-line treatment.
CONTRACT = ("an upright rectangular sheet of WARM CREAM paper with wobbly black outlines, its surface "
            "covered in short wavy black squiggle lines standing in for handwriting. THE SQUIGGLES ARE "
            "PURE ABSTRACT WAVY MARKS AND NOT LETTERS: there must be no readable writing on it "
            "anywhere, no real words in any language, no alphabet, no numbers, and absolutely NO Lorem "
            "ipsum and no Latin or English placeholder text of any kind. If a mark could be read as a "
            "letter or a word, it is wrong - draw a plain wavy line instead")

# Company paperwork, as distinct from the handwritten contract.
DOC = ("a tall upright rectangular sheet of CHARCOAL GRAPHITE GREY paper with wobbly black outlines, its "
       "surface covered in short horizontal darker grey ruled lines standing in for text, with no "
       "readable writing on it anywhere")

# The debt. A stack, because the number is the point.
COINS = ("a tall stack of small flat CHARCOAL GRAPHITE GREY discs piled one on top of another like a "
         "column of coins, each drawn as a plain flat ellipse with wobbly black outlines, with no "
         "markings, no symbols and no numbers on any of them")

# The shared-bet myth: a balance that only tips one way.
SCALES = ("a simple two-pan balance drawn flat: one upright black post, one straight horizontal black "
          "beam across the top of it tilted clearly down to one side, and one small shallow WARM CREAM "
          "pan hanging from each end of the beam by two short straight black lines")

# The president's 'life lessons', billed by the hour.
LECTERN = ("a plain narrow WARM CREAM lectern drawn as one simple flat upright block with a small "
           "sloped top, with wobbly black outlines and no detail on it at all")

CLOCK = ("a plain round WARM CREAM clock face with wobbly black outlines and two straight black hands, "
         "with no numbers anywhere on the dial and no markings around its edge")

CAL = ("a large plain CHARCOAL GRAPHITE GREY calendar block drawn as a simple flat rectangle with "
       "wobbly black outlines, divided by thin black lines into seven columns and five rows of small "
       "empty cells, with no numbers and no writing in any cell")

# The face-tracing detail. One of the script's hardest images; keep it plain.
GLASSES = ("a single pair of spectacles drawn flat as two plain round black circles joined by one short "
           "straight black bridge, with one straight black arm going out from each side, held up in the "
           "air on its own with no hand and no arm holding it")

MIC1 = ("one single small black microphone on a thin straight black stand, drawn as a plain flat shape "
        "with a simple rounded head and no texture of any kind")

TROPHY = ("a small plain CHARCOAL GRAPHITE GREY trophy cup drawn as a simple flat rounded bowl on a "
          "short stem and a square base, with wobbly black outlines and no detail on it at all")

STAGE = ("a low wide flat WARM CREAM platform with wobbly black outlines, drawn as one plain simple "
         "slab with no steps, no railings and no equipment standing on it")

# Leaving. Used for both the exit and the ordinary ending.
DOOR = ("one plain upright WARM CREAM rectangular doorway with wobbly black outlines standing on the "
        "ground line, drawn as a simple flat opening with no door panel, no handle and no frame detail")

# The merchandising job: the calmest object in the video.
BOX = ("one plain closed SAND BEIGE cardboard box drawn flat as a simple rectangle with wobbly black "
       "outlines and two short straight black lines across the top for the seam, with no labels, no "
       "symbols and no writing on it")

# The venture-fund logic: many short bars, one tall one.
def BARS(desc):
    return ("a plain bar chart drawn flat: a row of upright rectangular bars standing side by side on "
            "one straight horizontal black base line, each bar a flat block of colour with wobbly black "
            "outlines, with no axis labels, no numbers and no writing anywhere. " + desc)

# School, for the right-to-education provision.
DESK = ("one small plain WARM CREAM school desk drawn flat as a simple sloped rectangular top on two "
        "thin straight black legs, with nothing on top of it")

def BUBBLE(inside):
    return ("one large plain WARM CREAM speech bubble with wobbly black outlines and a short pointed "
            "tail, " + inside)

SLAB = ("one large plain CHARCOAL GRAPHITE GREY rectangle with wobbly black outlines, hanging in the "
        "upper part of the frame and suspended from the top edge by two thin straight black lines")

CRACK = ("a single jagged black crack line, like a crack in a plaster wall, running from the top edge of "
         "the frame all the way down to the bottom edge, with sharp angular turns and no curves")

# ---- motifs added while writing frames 6-64 ----

# RETIRED - do not use. See the note above TRAINEE_YOUNG.
COACH_YOUNG = ("one figure in a GRASS GREEN jacket, a boy with short flat solid black hair, drawn "
               "clearly SHORTER than any adult figure in the frame, about three quarters their height, "
               "standing square to the viewer with his arms straight down at his sides")

# The gamble the easy explanation reaches for.
DICE = ("two small flat cubes side by side, each a plain SAND BEIGE square with wobbly black outlines "
        "and a few small solid black dots on the visible face standing in for dice pips, with no numbers "
        "and no other markings anywhere on them")

# The company's overhead the trainee is really repaying.
HOUSE = ("one small plain flat house shape drawn as a SAND BEIGE rectangle topped by a triangular roof, "
         "both with wobbly black outlines, with one small square window and no door and no other detail")

# The lawsuit.
GAVEL = ("one small plain gavel drawn flat: a short cylindrical CHARCOAL GRAPHITE GREY head lying on its "
         "side above a small flat round CHARCOAL GRAPHITE GREY sound block, both with wobbly black "
         "outlines and a thin straight black handle, with no hand holding it")

# The required youth protection officer.
BADGE = ("one small plain shield-shaped badge drawn flat as a SAND BEIGE outline with wobbly black "
         "edges, with no symbol, no star and no writing on it at all")

# The seven-year cap, drawn as a limit rather than counted.
ARCH = ("one plain flat archway drawn as two upright SAND BEIGE posts joined by a single curved SAND "
        "BEIGE beam across the top, with wobbly black outlines and open space underneath, low enough "
        "that a standing figure could not pass under it without stooping")

# The unspoken doubt in the industry's own defence of itself. A graphic
# element, not writing - see the six-question-marks precedent in
# docs/prompting.md.
QMARK = ("one single large flat black question mark shape, drawn with the same wobbly outline as "
         "everything else, floating on its own with nothing touching it")
