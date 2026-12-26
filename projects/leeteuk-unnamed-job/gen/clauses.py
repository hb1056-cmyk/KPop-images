# -*- coding: utf-8 -*-
# Reusable clause constants for the leeteuk-unnamed-job scene doc.
# Written once, reused verbatim, so repeated wording is byte-identical.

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

RES = ("RESERVED COLOURS, do not break these: DEEP INDIGO belongs ONLY to the figure this scene "
       "explicitly names as wearing it; GRASS GREEN belongs ONLY to the figure this scene explicitly "
       "names as wearing it; SCARLET RED belongs ONLY to the figure this scene explicitly names as "
       "wearing it; WARM OCHRE belongs ONLY to the figure this scene explicitly names as wearing it; "
       "PLUM belongs ONLY to the figure this scene explicitly names as wearing it; CHARCOAL GRAPHITE "
       "GREY belongs ONLY to the company building, company paperwork and company notices and is NEVER "
       "a jacket colour. No crowd or background figure may wear deep indigo, grass green, scarlet red, "
       "warm ochre or plum - they wear ONLY colours from this CLOSED list and nothing else at all: pale sky blue, mustard "
       "yellow, warm brown, dusty teal, warm grey, warm cream, soft lilac, pale mint. That list is "
       "EXHAUSTIVE - if a colour is not on it, do not put it on a figure. In particular no figure other "
       "than the one this scene names may be red, orange, gold, ochre, purple, plum, magenta, grass "
       "green or indigo. A crowd should be visibly varied across the allowed list rather than all one "
       "colour. This "
       "applies to EVERY GARMENT, not just jackets: the CLOSED list above governs an unnamed figure's JACKET, its TROUSERS and its SHOES alike, and all three must be colours from that list. Trousers are the usual place this slips - no figure may be given red, orange, ochre, plum, purple or grass green TROUSERS. No crowd or background figure may have a reserved "
       "colour on its jacket, on its trousers or on its shoes. THIS ALSO BINDS THE NAMED FIGURES: a "
       "figure named as wearing one reserved colour must NEVER wear a DIFFERENT reserved colour on any "
       "other garment - its trousers and shoes must be a free colour. Each reserved colour appears "
       "EXACTLY ONCE in the frame, on the one figure named as wearing it, and nowhere else at all. "
       "ONE EXPLICIT EXCEPTION: a plain horizontal or vertical CHART BAR or RULE is a graphic element "
       "and not clothing, so where this scene names such a bar in a reserved colour, draw it in that "
       "colour as asked. The reservation governs what people WEAR.")

NOCAST = ("This scene contains NO named cast member, so not one figure in it may wear deep indigo, "
          "grass green, scarlet red, warm ochre or plum on any garment - not on a jacket, not on "
          "trousers, not on shoes. Every figure wears ONLY colours from this CLOSED list and nothing else at all: pale sky "
          "blue, mustard yellow, warm brown, dusty teal, warm grey, warm cream, soft lilac, pale mint. "
          "That list is EXHAUSTIVE - if a colour is not on it, do not put it on a figure. The group "
          "should be visibly varied across the allowed list rather than all one "
          "colour. CHARCOAL GRAPHITE GREY stays reserved for company buildings, company paperwork and "
          "company notices and is never a jacket colour.")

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
            f"do NOT shade or darken the corners. There is no surface - the {l} IS the entire image.")

NOWORDS = "There are no words anywhere in this drawing, no writing of any kind, and no numbers."
def WORDS(*w):
    if len(w) == 1:
        return f"The only word in the drawing is {w[0]}, and there is no other writing of any kind anywhere."
    return ("The only words in the drawing are " + ", ".join(w) +
            ", and there is no other writing of any kind anywhere.")

SPARSE = ("EVERY OBJECT IS DRAWN FLAT AND SIMPLE, in the same naive storybook hand as the figures: plain flat blocks of colour inside wobbly black outlines. Objects must NOT be drawn realistically and must NOT be more detailed than the people - no engraving, no etching, no fine crosshatched metal texture, no photographic shading, no chrome, no gloss, no highlights, no perspective rendering. A microphone, a clock, a car or a building is drawn as a simple flat shape a child could copy. Keep the composition sparse and mostly empty. Do not add extra buildings, trees, hills, "
          "clouds, furniture, landscape or crowd detail that this scene has not asked for. Everything "
          "must sit well inside the frame with clear margins on all four sides, nothing touching or "
          "running off any edge.")

# ---- recurring motifs, written out in full every time they appear ----

LEAD = ("one figure in a DEEP INDIGO jacket, a young man with short flat solid black hair, standing "
        "square to the viewer with his arms straight down at his sides")

def ROW(desc):
    return ("THE ROW: a single horizontal row of small figures standing shoulder to shoulder facing the "
            "viewer, evenly spaced across the middle of the frame, all exactly the same height, all "
            "standing on one straight horizontal black ground line that runs the full width of the "
            "frame. " + desc)

DOTTED = ("drawn entirely with thin dotted broken black outlines and no colour fill at all, so it looks "
          "faint and not really there")

GAP = ("a clean empty gap exactly one figure wide where a figure used to stand, completely empty with "
       "nothing drawn in it at all, not a shadow and not an outline")

CRACK = ("a single jagged black crack line, like a crack in a plaster wall, running from the top edge of "
         "the frame all the way down to the bottom edge, with sharp angular turns and no curves")

MICS = ("a cluster of five small black microphones on thin straight black stalks, all pointing toward "
        "the figure from the right-hand side of the frame, with no hands and no arms holding them")

DOC = ("a tall upright rectangular sheet of CHARCOAL GRAPHITE GREY paper with wobbly black outlines, its "
       "surface covered in short horizontal darker grey ruled lines standing in for text, with no "
       "readable writing on it anywhere")

BLANK = ("a single upright rectangular sheet of warm cream paper with wobbly black outlines and a "
         "completely blank empty surface - no ruled lines, no writing, nothing printed on it at all")

BUILDING = ("a tall plain CHARCOAL GRAPHITE GREY office building drawn as a simple flat rectangle with "
            "wobbly black outlines and four rows of small square windows, a true neutral grey with no "
            "blue in it")
