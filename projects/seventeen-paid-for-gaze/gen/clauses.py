# -*- coding: utf-8 -*-
# Reusable clause constants for the seventeen-paid-for-gaze scene doc.
#
# SHARED BLOCK, BYTE-IDENTICAL. FIG, FREE, NEAR, NOWORDS, SPARSE, FB, BUILDING,
# ROWOF, COUNT_NEIGHBOURS and COUNTED are spliced in from
# projects/bts-not-everyone-can/gen/clauses.py, which carries them from
# jennie-borrowed-cool, which carries them from key-dressed-the-song, which
# carries FIG and SPARSE from the house Style 3 set. They were extracted by
# script rather than retyped, and gen_scenes.py re-extracts every one of them
# and asserts equality rather than trusting this comment.
#
# THE MECHANISM IN THIS VIDEO IS NOT NEW, AND THIS IS THE IMPORTANT COMMENT IN
# THIS FILE. SEVENTEEN has never been covered by this channel - the repeat-subject
# diff is clean on subject, on group and on event. But PROTEST TRUCKS AT HYBE
# are the spine of a shipped video: projects/dating-silence-dividend ("K-pop's
# Dating Rule Was Never About Morality", 81 scenes, August 2026) quotes Karina's
# truck and Jungkook's trucks at length, assigns a RESERVED CAST COLOUR -
# CORAL RED - to the protest truck itself, and draws THE LED PANEL ALONE,
# FILLING MOST OF THE FRAME, WITH ROWS OF BLACK LINES STANDING IN FOR TEXT, in
# scenes 60 and 61. It also already delivers this draft's closing observation,
# that the trucks were "presented as coming from the whole fandom when they
# weren't".
#
# That video's thesis is the economics of silence around dating and the trucks
# are its evidence. This one's thesis is who is permitted to be looked at and
# the trucks are the subject. The separation is real. It is also a judgement,
# and judgements do not survive a rewrite, so it is enforced three ways that a
# comment cannot be:
#
#   1. gen_scenes.py greps 01-script.txt for the SIBLING'S ARGUMENT TERMS -
#      silence dividend, dating ban, cost center, renewable asset, Karina,
#      Lee Jae-wook, Jungkook, Winter, Winkook - and refuses to build on a hit.
#   2. The sibling's VISUAL PROPERTY is banned in the authored prose: CORAL in
#      any form, and the panel-drawn-alone composition. A truck appears here,
#      because a video about trucks must draw one, but it is NEVER CORAL and
#      its screen is NEVER THE SOLE SUBJECT OF A FRAME. The ban therefore has to
#      be on the colour and the composition, not on the word "truck".
#   3. A tripwire asserts the sibling's files still exist, so a future reader
#      cannot fail to notice them.
#
# OTHER PROJECTS' SPINES MUST NOT EXIST HERE EITHER. bts-not-everyone-can owns
# THE TWO TRAYS AND THE DISC; jennie-borrowed-cool owns THE SLAB AND WHICH OF
# TWO THINGS IS TALLER; key-dressed-the-song owns THE HANGER; key-second-stage
# owns THE TWO PLATFORMS; minho-shop-window owns THE SHOP WINDOW. None of their
# constants is defined in this file, so a scene reaching for one raises
# NameError, and the audit greps the authored prose for each motif.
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
# NOT INHERITED. The mechanism sibling, dating-silence-dividend, reserved
# CORAL RED for the protest truck. Coral is therefore barred from this project
# outright - not because the predicate would confuse them, but because a second
# video with a red protest truck in it would be the same video. The truck here
# is WHITE and its screen is BLANK, which is the deliberate inversion: that
# project's signature frame is the panel drawn alone with rows of black lines
# standing in for text, and a blank screen is the opposite image as well as the
# safer one - docs/fixed-grid-mode.md records a surface carrying simulated text
# as a standing generation risk in its own right.
#
# SLATE BLUE is the member, DEEP MAGENTA is the dancer, SCARLET RED is the fans
# who paid. Those three are the argument: the whole video is about which of them
# is allowed inside the circle and who decides. Checked pairwise against
# bin/check_frames.py's predicates rather than assumed, because that file's own
# comments record three separate cases of two colours being confused:
#
#   slate   b-r>25            needs blue above red
#   magenta r-g>55, b-g>25, not(b<g)
#   scarlet r-g>70, r-b>70, g-b<42, g<85
#   ochre   r>140, 95<g<190, b<125, r-g>40, g-b>45
#
# scarlet needs g<85 and ochre needs g>95, so they are disjoint on green.
# ochre has g-b>45, i.e. b<g, which fails magenta's not(b<g) outright. slate
# needs b above r and both ochre and scarlet put b well below r. MUTED TEAL was
# the first choice for the accent and was REJECTED: a slate blue at
# (110,130,170) satisfies teal's g-r>18, b-r>12 and abs(g-b)<60, so the teal
# predicate matches slate blue and the member's colour would have been
# unchecked. MUTED GOLD was the second choice and was also rejected, for a
# different reason - it is in check_frames.py's SMALL_OBJECT_COLOURS with
# thresholds taken from a disc a hundredth of a frame wide, and this project's
# accent is a LARGE circle, so it would have been measured against the wrong
# bar in every frame.
RESERVED = [
    ("SLATE BLUE",   "the figure this scene names as the member of the group"),
    ("DEEP MAGENTA", "the figure this scene names as the dancer"),
    ("SCARLET RED",  "the figures this scene names as the fans who paid for the truck"),
]
RESERVED_NAMES = [c[0] for c in RESERVED]
COMPANY = "CHARCOAL GRAPHITE GREY"
ACCENT  = "WARM OCHRE"

# The company colour carries two kinds of object here and the accent carries
# exactly one. Both lists have to be complete in every clause that reserves
# them, because an object whose colour is not named takes a reserved colour as
# soon as no figure in the frame is using it, and a great many frames in this
# project have no figure in them at all (docs/fixed-grid-mode.md, twice).
COMPANY_OBJECTS = ("the institution building or buildings and the ground line")
ACCENT_OBJECTS  = ("the large flat circle on the ground")


def RES():
    bits = ["RESERVED COLOURS, do not break these: "]
    bits.append("; ".join(f"{c} belongs ONLY to {who}" for c, who in RESERVED))
    bits.append(f"; {COMPANY} belongs ONLY to {COMPANY_OBJECTS} and is NEVER "
                f"a jacket colour; {ACCENT} belongs ONLY to {ACCENT_OBJECTS} "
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
            f"{ACCENT} for {ACCENT_OBJECTS}, and neither is ever a jacket colour.")


def NOOBJ(circle=False):
    """The reserved-colour guard for scenes with NO FIGURES AT ALL.

    Those scenes carry neither RES() nor NOCAST(). Before this clause existed
    nothing in their prompts reserved anything, which is how a garment came back
    in the lead's colour in the three people-free frames of key-second-stage.

    THE `circle` ARGUMENT EXISTS BECAUSE AN "X BELONGS ONLY TO Y" SENTENCE NAMES
    Y, AND A FRAME WITH NO Y DRAWS ONE. This clause used to say, in every
    people-free frame, that WARM OCHRE belongs only to "the large flat circle on
    the ground" - in order to stop the accent landing on anything else. In a
    scene with no circle in it, that was the only mention of a circle in the
    whole prompt, and it read as a statement that one was there. Scene 1 (the
    bookend: a truck, a building and a wide empty ground) and scene 76 (the
    sign-off: a building and a speech bubble) each came back with a large ochre
    circle lying on the ground that nothing in their composition asked for, at
    20.3% and 22.2% of frame.

    This is the MIRROR of the failure this repo already knows. There, naming a
    reserved colour in order to FORBID it made an audit fire on the clause doing
    the forbidding; here, naming an object in order to RESERVE its colour makes
    the model DRAW the object. Same root: a clause cannot mention a thing
    neutrally.

    SCOPED TO PEOPLE-FREE FRAMES ON PURPOSE, and the scope is measured rather
    than assumed. RES() and NOCAST() name the circle too, and all 49 non-device
    frames carrying one of them came back at 0.00-0.95% ochre - no circle at
    all. That matches the rule this repo already has: an unpinned object takes a
    reserved colour whenever NOTHING ELSE IN THE FRAME IS USING IT. With figures
    present there is something else; with nobody present there is not.
    """
    out = ("There are no people in this drawing, so the reserved colours apply to the OBJECTS: not "
           "one object in this frame may be "
           + ", ".join(n.lower() for n in RESERVED_NAMES)
           + f". {COMPANY} belongs only to {COMPANY_OBJECTS}. ")
    if circle:
        out += f"{ACCENT} belongs only to {ACCENT_OBJECTS}, which this scene does draw. "
    else:
        out += ("THERE IS NO LARGE FLAT CIRCLE ON THE GROUND IN THIS DRAWING, and NOTHING IN THIS "
                f"DRAWING IS {ACCENT}. Do not draw a circle, an oval, a disc, a pool of colour or a "
                "shadow lying on the ground anywhere in this frame. The ground is bare. ")
    out += ("Every other object is drawn in the colour this scene gives it, or in a plain neutral, "
            "and never in a colour reserved for a person.")
    return out


# ---- the cast ----
#
# ONE MEMBER AND ONE DANCER, drawn as individuals rather than as a group of
# thirteen. Partly because thirteen figures cannot be counted reliably - this
# repo's counting clauses stop at six for a reason - and partly because the
# argument is about a pair: one person who is permitted to be looked at and one
# who is not. The group as a whole appears as a counted row in exactly the
# windows where the script talks about the group.
MEMBER = ("one figure in a SLATE BLUE jacket, drawn at full height and standing squarely on the "
          "ground line")

DANCER = ("one figure in a DEEP MAGENTA jacket, drawn at full height and standing squarely on the "
          "ground line, the same height as every other figure in the drawing")

def MEMBERS(word):
    """A counted row of the group. Caps at six by the inherited table."""
    lo, hi = COUNT_NEIGHBOURS[word]
    return (f"exactly {word} figures in SLATE BLUE jackets standing shoulder to shoulder facing the "
            f"viewer, evenly spaced, all exactly the same height, all on one straight horizontal "
            f"black ground line. Count them carefully: {word} figures, not {lo} and not {hi}")

def FANS(word, desc="standing shoulder to shoulder facing the viewer"):
    lo, hi = COUNT_NEIGHBOURS[word]
    return (f"exactly {word} figures in SCARLET RED jackets {desc}, on one straight horizontal "
            f"black ground line, all of them the same height as one another. "
            f"Count them carefully: {word} figures, not {lo} and not {hi}")

def DANCERS(word, desc="standing shoulder to shoulder facing the viewer"):
    lo, hi = COUNT_NEIGHBOURS[word]
    return (f"exactly {word} figures in DEEP MAGENTA jackets {desc}, on one straight horizontal "
            f"black ground line, all of them the same height as one another. "
            f"Count them carefully: {word} figures, not {lo} and not {hi}")

# AN UNNAMED GROUP DESCRIBED LIKE THE CAST GETS DRESSED LIKE THE CAST. Found on
# 2026-10-31 in jennie-borrowed-cool and repeated in bts-not-everyone-can: a
# frame that puts unnamed figures beside the lead with the same count and the
# same words the cast clause uses comes back with them wearing the cast's
# reserved colour. The ban has to sit ON THE FIGURES, where they are described,
# not at the end of the prompt in RES(). The exposure is worse here than in
# either of those projects, because this one has THREE cast colours and the
# cast clauses are all "a row of figures in <colour> jackets on one ground
# line" - which is the shape of every anonymous row in the video.
def PLAIN(word, desc=""):
    return (f"exactly {word} small plain figures{desc}. NONE OF THESE {word.upper()} FIGURES IS A "
            f"NAMED PERSON: they are anonymous background figures, and not one of them wears SLATE "
            f"BLUE, DEEP MAGENTA or SCARLET RED on a jacket, on trousers or on shoes. In particular "
            f"they are NOT the member in slate blue that other scenes draw, NOT the dancer in deep "
            f"magenta and NOT the fans in scarlet red - they are strangers. Their jackets take "
            f"ordinary varied colours from the closed free list and nothing else.")

def CROWD(extra=""):
    return (ROWOF("many", extra) + ". NONE OF THESE FIGURES IS A NAMED PERSON: they are anonymous "
            "background figures, and not one of them wears SLATE BLUE, DEEP MAGENTA or SCARLET RED "
            "on a jacket, on trousers or on shoes. In particular this row is NOT the member in "
            "slate blue that other scenes draw, NOT the dancer in deep magenta and NOT the fans in "
            "scarlet red - they are strangers. Their jackets take ordinary varied colours from the "
            "closed free list and nothing else")


# ---- the device, new to this project ----
#
# ONE CIRCLE ON THE GROUND, AND WHO IS STANDING IN IT.
#
# The script's spine is a rule nobody states out loud, which the video calls the
# paid-for gaze: a ticket buys a stage on which only the members are worth
# looking at. The protest's own English-language message says it in three lines -
# love for the staff, money from the fans, fame on the group - so the thing being
# rationed is ATTENTION, and the argument is about who is permitted inside it.
#
# So the device is attention, drawn: one large flat circle lying on the ground,
# and the question of who has both feet in it.
#
#   MEMBER_IN  the member stands in the circle, the dancer stands outside it
#   DANCER_IN  the dancer stands in the circle, the member stands outside it
#   BOTH_IN    both stand in it together
#   EMPTY      the circle is there and nobody is in it
#
# WHY A CIRCLE AND NOT A TRUCK, A SCREEN, A SPOTLIGHT OR A STAGE. The mechanism
# sibling, dating-silence-dividend, already owns the protest truck as a reserved
# CORAL RED object and owns the LED panel drawn alone with rows of black lines
# standing in for text. A truck has to appear in a video about trucks, so it
# appears - WHITE, with a BLANK panel, and never as the only thing in a frame -
# but it cannot be the spine without making two videos the same video. A stage
# platform is key-second-stage's spine. A spotlight is a beam of light, which
# this flat storybook hand cannot draw without shading, and shading is banned by
# SPARSE. A flat circle on the ground is none of those, needs no light source,
# and reads instantly: either a figure's feet are inside the ring of colour or
# they are not.
#
# WHAT THE AUDIT ENFORCES, in gen_scenes.py:
#
#   * every circle frame carries the circle, the invariant and EXACTLY ONE state;
#   * NO FIGURE EVER STANDS ON THE CIRCLE'S EDGE, half in and half out - which is
#     the only way the drawing could fail to answer the question it is asking;
#   * no circle frame at all before the window where the script names the rule,
#     so the device cannot explain itself before it has been explained;
#   * DANCER_IN appears ONLY in the windows where the narration says the
#     competition show pulled dancers out from behind the idols and made them the
#     show, because a dancer alone in the circle anywhere else would read as the
#     protest's accusation stated as fact;
#   * BOTH_IN appears only from the window where the script says the label
#     dropped the word backup, because two figures sharing the circle is the
#     industry change and drawing it earlier would give away the answer;
#   * SCARLET RED fans appear at the circle only from the window where the
#     protest turns on the group, because the fans standing round an attention
#     they do not occupy IS that beat;
#   * all nine layouts get used, and no two consecutive circle frames share BOTH
#     layout and state.
#
# THE CIRCLE IS WARM OCHRE AND THE TRUCK IS WHITE, AND BOTH ARE PINNED. An
# object whose colour is not named takes a reserved colour as soon as no figure
# in the frame is using it, and most of these frames have one figure or none.

CIRCLE = ("one large plain flat WARM OCHRE circle lying flat on the ground in the middle of the "
          "frame, drawn as a simple flat filled oval shape with a wobbly black outline, carrying no "
          "pattern, no markings, no letters, no words and no numbers of any kind anywhere on it, and "
          "with one straight horizontal CHARCOAL GRAPHITE GREY ground line running the full width of "
          "the frame behind it. Count it carefully: ONE circle, not two")

# THE SHAPE HAD TO BE SPECIFIED AS AN ELLIPSE, NOT ASKED TO "LIE FLAT".
# "Lying flat on the ground rather than standing upright" is a statement about
# ORIENTATION, and a flat drawing has no orientation to read it against. Of the
# first twenty-five device frames, twenty-three drew a wide ellipse - correct,
# because something else in the frame (a crowd, a building, a row of bars) gave
# the ground a direction - and two drew a PERFECT CIRCLE standing behind the
# figures like a disc on a wall. Both of those failed the same way twice, which
# this repo's own rule says is the point to stop resending and change the
# picture. The fix is to name the proportions, which is a thing the drawing can
# actually be checked against: a shape twice as wide as it is tall cannot be
# read as upright.
CIRCLE_FIXED = ("THE CIRCLE IS THE SAME OBJECT EVERY TIME: always exactly one, always the same warm "
                "ochre, never drawn as a ring or an outline with the middle left empty, and never "
                "carried, hung or held by anybody. IT IS A FILLED SHAPE, not a hoop. "
                "ITS PROPORTIONS ARE FIXED AND THEY MATTER MORE THAN ANYTHING ELSE ABOUT IT: IT IS A "
                "WIDE FLAT ELLIPSE, AT LEAST TWICE AS WIDE AS IT IS TALL, like a round shape seen "
                "from a low angle lying on the ground and squashed by perspective. It is NOT a "
                "perfect round circle, NOT as tall as it is wide, and NOT a disc standing up behind "
                "the figures like a sun or a wall panel. Its lower edge passes in FRONT of the feet "
                "of anybody standing in it and its upper edge passes BEHIND their feet, so the "
                "shape plainly lies on the ground and the figures plainly stand on top of it")

EDGE = ("NO FIGURE IN THIS DRAWING IS STANDING ON THE EDGE OF THE CIRCLE. Every figure is either "
        "COMPLETELY INSIDE it, with both feet clearly within the ochre shape, or COMPLETELY OUTSIDE "
        "it, with a plain visible gap between its feet and the circle's outline. Not one figure "
        "straddles the outline, overlaps it, or stands half in and half out")

MEMBER_IN = ("THE MEMBER IS IN THE CIRCLE AND THE DANCER IS NOT: the figure in the SLATE BLUE jacket "
             "is standing INSIDE the ochre circle with both feet within it, and the figure in the "
             "DEEP MAGENTA jacket is standing OUTSIDE the circle altogether, off to one side on the "
             "bare ground, with clear empty space between it and the circle. There is exactly ONE "
             "figure inside the circle and it is the slate blue one")

DANCER_IN = ("THE DANCER IS IN THE CIRCLE AND THE MEMBER IS NOT: the figure in the DEEP MAGENTA "
             "jacket is standing INSIDE the ochre circle with both feet within it, and the figure in "
             "the SLATE BLUE jacket is standing OUTSIDE the circle altogether, off to one side on "
             "the bare ground, with clear empty space between it and the circle. There is exactly "
             "ONE figure inside the circle and it is the deep magenta one")

# TWO FIGURES STANDING SIDE BY SIDE GET DRAWN AS A COUPLE, and that is a
# composition effect rather than a wording one. Every frame that puts the slate
# and magenta figures APART rendered them correctly: coloured jacket, pale
# neutral trousers, the same short flat black hair on both. Every frame that put
# them shoulder to shoulder inside the circle tended to come back with the
# magenta figure in a chin-length bob and BOTH figures in full-length outfits
# the same colour as their jackets - which RES() forbids in as many words and
# which bin/check_frames.py cannot catch, because the colour is expected in
# those frames and the checker measures whether it is present, not which garment
# it is on. The pair clause therefore has to carry the denial itself; stating it
# once at the end of the prompt in RES() was not enough.
BOTH_IN = ("BOTH FIGURES ARE IN THE CIRCLE: the figure in the SLATE BLUE jacket and the figure in "
           "the DEEP MAGENTA jacket are standing side by side INSIDE the ochre circle, both of them "
           "with both feet within it, the same height as one another, with neither of them in front "
           "of the other. There are exactly TWO figures inside the circle and nobody is outside it. "
           "THESE TWO ARE NOT A COUPLE AND MUST NOT BE DRAWN AS ONE. They are two separate people "
           "who happen to be standing in the same place. BOTH OF THEM HAVE THE SAME SHORT FLAT BLACK "
           "HAIR drawn close to the head, exactly like every other figure in this set: neither has a "
           "bob, neither has chin-length hair, neither has long hair, and neither reads as a woman. "
           "AND EACH ONE'S COLOUR IS ON ITS JACKET ONLY: the slate blue figure wears PALE NEUTRAL "
           "TROUSERS and the deep magenta figure wears PALE NEUTRAL TROUSERS, so neither is dressed "
           "in a single colour from the shoulders down. Do not give either figure trousers that "
           "match its own jacket")

EMPTY = ("THE CIRCLE IS COMPLETELY EMPTY: there is nobody standing inside the ochre circle at all "
         "and nothing is lying in it. The ochre shape is bare")

STATE_NAMES = {}  # filled in by scenes.py so the audit can name a state


# ---- supporting objects ----
#
# THE TRUCK IS WHITE AND ITS SCREEN IS BLANK, and both halves of that are the
# separation from dating-silence-dividend rather than a style preference. That
# project's truck is CORAL RED and its signature frame is the panel alone,
# filling most of the image, carrying four rows of thick black lines standing in
# for text. So: white body, blank panel, and THERE IS NO CLAUSE IN THIS FILE THAT
# DRAWS THE PANEL ON ITS OWN. The panel exists only as part of TRUCK, and
# gen_scenes.py asserts that the word appears in no authored prose outside this
# constant - which means no scene can reach for the sibling's picture even by
# accident.
#
# Blank is also the safer choice independently: docs/fixed-grid-mode.md records
# a surface carrying simulated text failing to generate at all across twenty
# scenes of one project, because the house preamble forbids the very thing such
# an object asks the model to draw.
TRUCK = ("one plain WHITE box truck seen from the side, with one large plain BLANK WHITE rectangular "
         "panel mounted flat on its side, the truck drawn as simple flat shapes with wobbly black "
         "outlines and two plain round black wheels, and with no pattern, no markings, no letters, "
         "no words and no numbers anywhere on the truck or on the panel. The panel is completely "
         "empty")

def TRUCKS(word):
    lo, hi = COUNT_NEIGHBOURS[word]
    return (f"exactly {word} plain WHITE box trucks of the same size seen from the side, standing in "
            f"a single row with clear gaps between them, each with one large plain BLANK WHITE "
            f"rectangular panel mounted flat on its side and two plain round black wheels, all drawn "
            f"as simple flat shapes with wobbly black outlines, and with no pattern, no markings, no "
            f"letters, no words and no numbers anywhere on any of them. Every panel is completely "
            f"empty. THE WHOLE ROW SITS WELL INSIDE THE FRAME with clear empty space between the row "
            f"and both the left and the right edge of the picture, and the row is drawn narrower "
            f"rather than letting the last truck run off the side. "
            f"Count them carefully: {word} trucks, not {lo} and not {hi}")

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

# An empty speech bubble is how an institution speaks in a style that bans every
# letter. The building-plus-speech-bubble composition is the shape that finally
# rendered when onew-longest-way-back's lone document could not be generated at
# all, so it is a known-good shape rather than a new idea.
BUBBLE = ("one plain empty WHITE speech bubble shape with a wobbly black outline and a short pointed "
          "tail, completely blank inside, with no letters, no words, no numbers and no marks of any "
          "kind written in it")

def SLOTS(word, tallest=None):
    """A row of equal white bars, optionally with one drawn taller.

    Discrete objects with gaps between them rather than tick marks on a line,
    because docs/prompting.md records tick marks defeating every counting
    technique in this repo.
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

# The bookend draws the same picture twice, twelve minutes apart. Stated at
# scene level because it applies to exactly two scenes, and asserted
# byte-identical in gen_scenes.py - which proves the PROMPT matches and nothing
# more. The second occurrence still gets read by eye, because a byte-identical
# bookend has needed four attempts to render the same way before now.
SAME_TRUCK = ("THE TRUCK IS DRAWN EXACTLY AS IT IS DRAWN IN EVERY OTHER SCENE: the same plain white "
              "box body seen from the same side, the same large blank white panel on its flank, the "
              "same two plain round black wheels, standing at the same height on the ground line")

# A SECOND TRUCK AS A CONSTANT, NOT AS PROSE. Two scenes need a second truck
# that is not a counted row - one back to back, one with a figure standing
# between them - and writing either of them out in prose would put the word
# "panel" into authored text. That matters because the panel-drawn-alone
# composition is dating-silence-dividend's signature frame, and the audit that
# keeps this project clear of it works by asserting the word appears NOWHERE
# except inside these truck constants. A constant keeps the scan strict.
TRUCK_SECOND = ("a second truck drawn exactly the same way as the first: a plain WHITE box truck "
                "seen from the side with one large plain BLANK WHITE rectangular panel mounted flat "
                "on its side and two plain round black wheels, drawn as simple flat shapes with "
                "wobbly black outlines, with no pattern, no markings, no letters, no words and no "
                "numbers anywhere on it, and with its panel completely empty")
