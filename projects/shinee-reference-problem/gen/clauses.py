# -*- coding: utf-8 -*-
# Reusable clause constants for the shinee-reference-problem scene doc.
#
# SHARED BLOCK, BYTE-IDENTICAL. FIG, FREE, NEAR, NOWORDS, SPARSE, FB, BUILDING,
# ROWOF, COUNT_NEIGHBOURS and COUNTED are spliced in from
# projects/bts-not-everyone-can/gen/clauses.py, which carries them from
# jennie-borrowed-cool, which carries them from key-dressed-the-song, which
# carries FIG and SPARSE from the house Style 3 set. They were extracted by
# script rather than retyped, and gen_scenes.py re-extracts every one of them
# and asserts equality against BOTH parents rather than trusting this comment.
#
# THE SUBJECT IS THE MOST-PRODUCED ONE ON THIS CHANNEL, AND THIS IS THE
# IMPORTANT COMMENT IN THIS FILE. SHINee has eight shipped group projects plus
# three Taemin, three Key, two Minho, one Onew and three Jonghyun. The
# repeat-subject diff is CLEAN ON THESIS - no shipped project argues that
# influence cannot be transferred, and "replaced SHINee", "reference spot" and
# "role model" return nothing across all of them - but it is NOT CLEAN ON
# EVIDENCE, and two siblings matter:
#
#   projects/shinee-songs-keep-coming-back already spends RING DING DONG,
#   LUCIFER and SHERLOCK, including Sherlock-as-hybrid-remix, and already uses
#   JUNIOR GROUPS COVERING SHINEE as its proof of standing: RIIZE performing
#   Replay for Lee Hyo-ri, ZEROBASEONE on Weekly Idol, TXT at the 2020 SBS Gayo
#   Daejeon. Its thesis is that the SONGS escaped the industry's expiration
#   rule. This one's is that the POSITION cannot be transferred.
#
#   projects/shinee-reinvention-tax already runs eighteen years, never replaced,
#   talent-is-not-the-answer and the nostalgia-act contrast, and contains the
#   line "SHINee's older work still gets treated as a technical reference
#   point" - this project's title concept, delivered in passing.
#
# The separation is real. It is also a judgement, and judgements do not survive
# a rewrite, so it is enforced in ways a comment cannot be:
#
#   1. gen_scenes.py greps 01-script.txt for BOTH siblings' argument terms -
#      expiration rule, nostalgia, reinvention tax, Replay, RIIZE, ZEROBASEONE,
#      Lee Hyo-ri, Bebe Rexha, Yoo Young-jin, Our Page, Lock You Down - and
#      refuses to build on a hit.
#   2. THE COMPOSITION. shinee-songs-keep-coming-back's picture of influence is
#      A JUNIOR FIGURE PERFORMING THE SENIORS' MATERIAL. There is no clause in
#      this file that draws a figure holding, carrying or performing anything
#      belonging to another figure, and no clause that draws a record, a sleeve
#      or a song. The audit scans the authored prose for every one of those.
#   3. THE WORD "BLUEPRINT" IS BANNED OUTRIGHT, in the clauses and in the
#      prose, because projects/exo-blueprint-problem owns it as a NAMED
#      MECHANISM for a different group. The script was written without it; the
#      audit keeps it that way.
#   4. Tripwires assert both siblings' files still exist and still say what
#      these comments claim, so a future reader cannot be misled by a file that
#      has since changed.
#
# OTHER PROJECTS' SPINES MUST NOT EXIST HERE EITHER. seventeen-paid-for-gaze
# owns THE FLAT CIRCLE ON THE GROUND AND WHO IS STANDING IN IT;
# bts-not-everyone-can owns THE TWO TRAYS AND THE DISC; jennie-borrowed-cool
# owns THE SLAB AND WHICH OF TWO THINGS IS TALLER; key-dressed-the-song owns
# THE HANGER; key-second-stage owns THE TWO PLATFORMS; minho-shop-window owns
# THE SHOP WINDOW. None of their constants is defined in this file, so a scene
# reaching for one raises NameError, and the audit greps the authored prose for
# each motif.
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
# DEEP INDIGO is the senior performer, SCARLET RED is the junior performer,
# GRASS GREEN is the students. Those three are the argument: the video is about
# what happens to a position when the people who study it try to take it.
#
# CHOSEN AGAINST bin/check_frames.py's PREDICATES PAIRWISE, not merely checked
# for existing, because that file's own comments record three separate cases of
# two reserved colours being confused because the predicate did not name what
# separates them:
#
#   indigo   b>85, b-r>30, b-g>20, r<120
#   scarlet  r>120, r-g>70, r-b>70, g-b<42, g<85
#   grass    g>85, g-r>30, g-b>30
#   ochre    r>140, 95<g<190, b<125, r-g>40, g-b>45
#   charcoal abs(r-g)<22, abs(g-b)<22, 55<r<150
#
# scarlet needs r>120 and indigo needs r<120, so they are disjoint on red.
# grass needs g above r and both scarlet and ochre need r well above g. indigo
# needs b above g and both grass and ochre need g above b. charcoal needs all
# three channels within 22 of each other, which every one of the four breaks.
#
# CORAL RED WAS CONSIDERED FOR THE JUNIOR AND REJECTED, and the reason is one
# this repo has not recorded before: its CLASH family in check_frames.py
# contains SAND BEIGE and WARM TAUPE, and BOTH OF THOSE ARE ON THE FREE
# BACKGROUND LIST. A CLASH entry suppresses the unexpected-colour test for a
# whole family of backgrounds, so a coral cast would have had no
# unexpected-colour check at all on a third of this project's frames. Every
# colour below was checked for that: scarlet's family is soft coral, warm
# terracotta and chocolate brown; indigo's is deep navy, deep plum and deep
# teal; grass's is muted olive and deep teal; ochre's is golden yellow, soft
# butter yellow and warm terracotta. Not one of those eleven is a free colour,
# so nothing here is ever unchecked.
#
# MUTED TEAL IS BARRED while DEEP INDIGO is in the cast: a slate blue at
# (110,130,170) satisfies teal's g-r>18, b-r>12 and abs(g-b)<60, and so does a
# lighter indigo, so the teal predicate would match the senior's own colour.
#
# THE PALETTE OVERLAPS TWO RECENT PROJECTS AND THAT IS UNAVOIDABLE. There are
# nine usable predicates in bin/check_frames.py and forty-three projects.
# bts-not-everyone-can used indigo and grass; seventeen-paid-for-gaze used
# ochre as its accent. What separates two sets is the DEVICE and the
# COMPOSITION, not the palette, and both are new here - the audit refuses every
# one of those projects' device constants by name.
RESERVED = [
    ("DEEP INDIGO",  "the figure this scene names as the senior performer"),
    ("SCARLET RED",  "the figure this scene names as the junior performer"),
    ("GRASS GREEN",  "the figures this scene names as the students"),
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
ACCENT_OBJECTS  = ("the tall upright marker post")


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


def NOOBJ(marker=False):
    """The reserved-colour guard for scenes with NO FIGURES AT ALL.

    Those scenes carry neither RES() nor NOCAST(). Before this clause existed
    nothing in their prompts reserved anything, which is how a garment came back
    in the lead's colour in the three people-free frames of key-second-stage.

    THE `marker` ARGUMENT EXISTS BECAUSE AN "X BELONGS ONLY TO Y" SENTENCE NAMES
    Y, AND A FRAME WITH NO Y DRAWS ONE. Inherited straight from
    seventeen-paid-for-gaze, where the unconditional version told every
    people-free frame that the accent belongs only to "the large flat circle on
    the ground" - and two frames with no circle in them drew one anyway, at
    20.3% and 22.2% of frame, because that sentence was the only mention of a
    circle in the whole prompt. Same root as the audit version of the trap:
    naming a colour in order to FORBID it makes a scan fire on the clause doing
    the forbidding; naming an object in order to RESERVE its colour makes the
    model DRAW the object. A clause cannot mention a thing neutrally.

    SCOPED TO PEOPLE-FREE FRAMES ON PURPOSE. RES() and NOCAST() name the marker
    too, and in that project all 49 non-device frames carrying one of them
    measured 0.00-0.95% of the accent - no stray object at all. An unpinned
    object takes a reserved colour whenever NOTHING ELSE IN THE FRAME IS USING
    IT; with figures present there is something else, with nobody present there
    is not.
    """
    out = ("There are no people in this drawing, so the reserved colours apply to the OBJECTS: not "
           "one object in this frame may be "
           + ", ".join(n.lower() for n in RESERVED_NAMES)
           + f". {COMPANY} belongs only to {COMPANY_OBJECTS}. ")
    if marker:
        out += f"{ACCENT} belongs only to {ACCENT_OBJECTS}, which this scene does draw. "
    else:
        out += ("THERE IS NO TALL UPRIGHT MARKER POST IN THIS DRAWING, and NOTHING IN THIS "
                f"DRAWING IS {ACCENT}. Do not draw a post, a pillar, a column, a standing stone, a "
                "pole or any tall narrow upright shape anywhere in this frame. The ground is bare. ")
    out += ("Every other object is drawn in the colour this scene gives it, or in a plain neutral, "
            "and never in a colour reserved for a person.")
    return out


# ---- the cast ----
#
# ONE SENIOR AND ONE JUNIOR, drawn as individuals rather than as groups. The
# argument is about a pair: one person who set a standard and one who studied
# it. The senior group appears as a counted row in the windows where the script
# talks about the group, and the students appear as a counted row because the
# exam list is a thing a lot of people do at once and nobody organises.
SENIOR = ("one figure in a DEEP INDIGO jacket, drawn at full height and standing squarely on the "
          "ground line")

JUNIOR = ("one figure in a SCARLET RED jacket, drawn at full height and standing squarely on the "
          "ground line, the same height as every other figure in the drawing")

def SENIORS(word):
    """A counted row of the senior group. Caps at six by the inherited table."""
    lo, hi = COUNT_NEIGHBOURS[word]
    return (f"exactly {word} figures in DEEP INDIGO jackets standing shoulder to shoulder facing the "
            f"viewer, evenly spaced, all exactly the same height, all on one straight horizontal "
            f"black ground line. Count them carefully: {word} figures, not {lo} and not {hi}")

def JUNIORS(word, desc="standing shoulder to shoulder facing the viewer"):
    lo, hi = COUNT_NEIGHBOURS[word]
    return (f"exactly {word} figures in SCARLET RED jackets {desc}, on one straight horizontal "
            f"black ground line, all of them the same height as one another. "
            f"Count them carefully: {word} figures, not {lo} and not {hi}")

def STUDENTS(word, desc="standing shoulder to shoulder facing the viewer"):
    lo, hi = COUNT_NEIGHBOURS[word]
    return (f"exactly {word} figures in GRASS GREEN jackets {desc}, on one straight horizontal "
            f"black ground line, all of them the same height as one another. "
            f"Count them carefully: {word} figures, not {lo} and not {hi}")

# AN UNNAMED GROUP DESCRIBED LIKE THE CAST GETS DRESSED LIKE THE CAST. Found on
# 2026-10-31 in jennie-borrowed-cool and repeated in bts-not-everyone-can and
# again in seventeen-paid-for-gaze: a frame that puts unnamed figures beside the
# lead with the same count and the same words the cast clause uses comes back
# with them wearing the cast's reserved colour. The ban has to sit ON THE
# FIGURES, where they are described, not at the end of the prompt in RES().
def PLAIN(word, desc=""):
    return (f"exactly {word} small plain figures{desc}. NONE OF THESE {word.upper()} FIGURES IS A "
            f"NAMED PERSON: they are anonymous background figures, and not one of them wears DEEP "
            f"INDIGO, SCARLET RED or GRASS GREEN on a jacket, on trousers or on shoes. In particular "
            f"they are NOT the senior in deep indigo that other scenes draw, NOT the junior in "
            f"scarlet red and NOT the students in grass green - they are strangers. Their jackets "
            f"take ordinary varied colours from the closed free list and nothing else.")

def CROWD(extra=""):
    return (ROWOF("many", extra) + ". NONE OF THESE FIGURES IS A NAMED PERSON: they are anonymous "
            "background figures, and not one of them wears DEEP INDIGO, SCARLET RED or GRASS GREEN "
            "on a jacket, on trousers or on shoes. In particular this row is NOT the senior in deep "
            "indigo that other scenes draw, NOT the junior in scarlet red and NOT the students in "
            "grass green - they are strangers. Their jackets take ordinary varied colours from the "
            "closed free list and nothing else")


# ---- the device, new to this project ----
#
# ONE TALL UPRIGHT MARKER POST, AND WHO IS STANDING BESIDE IT.
#
# The script's spine is a position that cannot change hands: not the top spot,
# which is decided by numbers and therefore always beatable, but the thing other
# performers measure themselves against. The mechanism is that measuring
# yourself against it is the one move that confirms it, so the argument needs a
# picture of A FIXED THING PEOPLE STAND NEXT TO.
#
#   SENIOR_AT  the senior stands beside the post, the junior stands away from it
#   JUNIOR_AT  the junior stands beside the post, the senior stands away from it
#   BOTH_AT    both stand beside it, one on each side
#   EMPTY      the post is there and nobody is beside it
#
# WHY A MARKER POST AND NOT A CIRCLE, A PODIUM, A CHART OR A TROPHY.
# seventeen-paid-for-gaze - shipped three days before this one - owns THE LARGE
# FLAT CIRCLE ON THE GROUND AND WHO IS STANDING IN IT, so a circle is the one
# shape this project cannot have. A podium and a chart are both pictures of the
# TOP SPOT, which is the thing the script spends four windows distinguishing the
# reference spot FROM, so either would argue the opposite of the script. A
# trophy is named in the inherited SPARSE clause as an example object and is
# barred from authored prose for that reason. A tall narrow upright post is none
# of those: it needs no light source, it has no winner, and it reads instantly
# as a thing with a fixed height that people come and stand next to.
#
# WHAT THE AUDIT ENFORCES, in gen_scenes.py:
#
#   * every post frame carries the post, the invariant and EXACTLY ONE state;
#   * NOBODY EVER TOUCHES, HOLDS, CLIMBS OR STANDS ON THE POST - which is the
#     only way the drawing could contradict the argument it is making, because
#     the whole point is that the post is not something you can take;
#   * no post frame at all before the window where the script names the
#     reference spot, so the device cannot explain itself before it has been
#     explained;
#   * JUNIOR_AT appears ONLY from the window where the narration introduces the
#     junior who studied them, because a junior at the post before that reads as
#     an answer the script has not given yet;
#   * BOTH_AT appears only from the window where the junior ends up performing
#     beside the senior, because two figures at the same post IS that beat and
#     it is the thesis frame of the set;
#   * EMPTY appears only from the window where the script says most reference
#     points become history and the group is gone, because an empty post
#     earlier would read as nobody caring;
#   * all nine layouts get used, and no two consecutive post frames share BOTH
#     layout and state.
#
# THE POST IS WARM OCHRE AND EVERY OTHER OBJECT IS PINNED TOO. An object whose
# colour is not named takes a reserved colour as soon as no figure in the frame
# is using it, and a great many of these frames have one figure or none.

MARKER = ("one tall plain WARM OCHRE upright post standing on the ground in the middle of the "
          "frame, drawn as a simple flat filled shape with a wobbly black outline, with one single "
          "short horizontal black line drawn straight across it near the top and nothing else on it "
          "at all - no pattern, no markings, no letters, no words and no numbers of any kind "
          "anywhere on it - and with one straight horizontal CHARCOAL GRAPHITE GREY ground line "
          "running the full width of the frame behind it. Count it carefully: ONE post, not two")

# THE SHAPE IS SPECIFIED AS PROPORTIONS, NOT AS AN ATTITUDE, and that is
# seventeen-paid-for-gaze's lesson applied before it could cost anything.
# That project's device said the circle "always lies flat on the ground rather
# than standing upright, never tilted on its edge" - a statement about
# ORIENTATION, which a flat storybook drawing has nothing to read it against -
# and two of twenty-five frames drew a perfect circle standing up behind the
# figures like a disc on a wall, each failing that way twice. What fixed it was
# naming the proportions, because a shape twice as wide as it is tall cannot be
# read as upright. This device is the same problem turned ninety degrees, so it
# is specified the same way from the start: at least four times as TALL as it is
# WIDE, which is a thing the drawing can be checked against.
MARKER_FIXED = ("THE POST IS THE SAME OBJECT EVERY TIME: always exactly one, always the same warm "
                "ochre, always a single solid filled shape rather than an outline with the middle "
                "left empty. "
                "ITS PROPORTIONS ARE FIXED AND THEY MATTER MORE THAN ANYTHING ELSE ABOUT IT: IT IS "
                "A TALL NARROW UPRIGHT POST, AT LEAST FOUR TIMES AS TALL AS IT IS WIDE, standing "
                "vertically with its foot on the ground line and its top well above the heads of "
                "every figure in the drawing. It is NOT a wide slab, NOT a square block, NOT as "
                "wide as it is tall, and NOT lying down on the ground. Its foot rests on the ground "
                "line so the post plainly stands on the ground, and it reaches higher than anybody "
                "beside it")

TOUCH = ("NOBODY IN THIS DRAWING IS TOUCHING THE POST. Every figure stands on the bare ground with "
         "a plain visible gap between itself and the post: not one figure has a hand on it, leans "
         "against it, holds it, carries it, climbs it, sits on it or stands on top of it, and not "
         "one figure overlaps its outline. The post stands by itself and the figures stand near it")

SENIOR_AT = ("THE SENIOR IS BESIDE THE POST AND THE JUNIOR IS NOT: the figure in the DEEP INDIGO "
             "jacket is standing immediately beside the ochre post, close to it but not touching "
             "it, and the figure in the SCARLET RED jacket is standing well AWAY from the post "
             "altogether, off at the far side of the frame on the bare ground, with a wide empty "
             "gap between it and the post. There is exactly ONE figure beside the post and it is "
             "the deep indigo one")

JUNIOR_AT = ("THE JUNIOR IS BESIDE THE POST AND THE SENIOR IS NOT: the figure in the SCARLET RED "
             "jacket is standing immediately beside the ochre post, close to it but not touching "
             "it, and the figure in the DEEP INDIGO jacket is standing well AWAY from the post "
             "altogether, off at the far side of the frame on the bare ground, with a wide empty "
             "gap between it and the post. There is exactly ONE figure beside the post and it is "
             "the scarlet red one")

# TWO FIGURES STANDING SIDE BY SIDE GET DRAWN AS A COUPLE, and that is a
# composition effect rather than a wording one. Carried over from
# seventeen-paid-for-gaze, where every frame that put the two cast figures APART
# rendered them correctly and every frame that put them shoulder to shoulder
# came back with one in a chin-length bob and both in full-length outfits
# matching their jackets - which RES() forbids in as many words, and which
# bin/check_frames.py CANNOT CATCH, because the colour is expected in those
# frames and the checker measures whether a colour is present, not which garment
# carries it. The pair clause therefore has to carry the denial itself. Here the
# two figures are also put on OPPOSITE SIDES of the post rather than next to
# each other, which removes the composition that causes it in the first place.
BOTH_AT = ("BOTH FIGURES ARE BESIDE THE POST, ONE ON EACH SIDE OF IT: the figure in the DEEP INDIGO "
           "jacket stands immediately to the LEFT of the ochre post and the figure in the SCARLET "
           "RED jacket stands immediately to the RIGHT of it, both close to it, NEITHER OF THEM "
           "TOUCHING IT, with the post standing between them so that they are not shoulder to "
           "shoulder. They are the same height as one another and neither is in front of the other. "
           "There are exactly TWO figures beside the post and nobody else in the drawing. "
           "THESE TWO ARE NOT A COUPLE AND MUST NOT BE DRAWN AS ONE. They are two separate people "
           "who happen to be standing in the same place. BOTH OF THEM HAVE THE SAME SHORT FLAT BLACK "
           "HAIR drawn close to the head, exactly like every other figure in this set: neither has a "
           "bob, neither has chin-length hair, neither has long hair, and neither reads as a woman. "
           "AND EACH ONE'S COLOUR IS ON ITS JACKET ONLY: the deep indigo figure wears PALE NEUTRAL "
           "TROUSERS and the scarlet red figure wears PALE NEUTRAL TROUSERS, so neither is dressed "
           "in a single colour from the shoulders down. Do not give either figure trousers that "
           "match its own jacket")

EMPTY = ("THERE IS NOBODY BESIDE THE POST AT ALL: no figure is standing anywhere near the ochre "
         "post and nothing is leaning on it. The ground around the post is bare")

STATE_NAMES = {}  # filled in by scenes.py so the audit can name a state


# ---- supporting objects ----
#
# NO PAPER AND NO SURFACE CARRYING SIMULATED TEXT. Both of the objects this
# script naturally wanted are the ones docs/fixed-grid-mode.md records as
# unrenderable. The video opens on A LIST, and a list is a sheet of paper
# covered in lines standing in for text - which is both of the recorded
# failures at once. A sheet of paper has failed to generate across two projects
# and more than a dozen sends, torn, intact, alone, accompanied, carrying
# simulated text or carrying nothing at all; and a surface covered in lines
# standing in for text failed in twenty scenes of a third project, because the
# house preamble forbids the very thing such an object asks the model to draw.
#
# So THE LIST IS NEVER DRAWN. It is drawn as the people who make it: a counted
# row of students. That is also the better picture, because the script's point
# about the exam list is that nobody administers it.

# An empty speech bubble is how an institution speaks in a style that bans every
# letter. The building-plus-speech-bubble composition is the shape that finally
# rendered when onew-longest-way-back's lone document could not be generated at
# all, so it is a known-good shape rather than a new idea.
BUBBLE = ("one plain empty WHITE speech bubble shape with a wobbly black outline and a short pointed "
          "tail, completely blank inside, with no letters, no words, no numbers and no marks of any "
          "kind written in it")

def BARS(word, tallest=None):
    """A row of equal white bars, optionally with one drawn taller.

    This is how every number in the script gets drawn. Discrete objects with
    gaps between them rather than tick marks on a line, because
    docs/prompting.md records tick marks defeating every counting technique in
    this repo.

    THE BARS ARE WHITE AND THE POST IS OCHRE, AND THAT SEPARATION IS LOAD
    BEARING. Both are upright rectangles, so if the bars took the accent colour
    the frame checker could not tell a bar from the device, and the whole
    ordering audit would be measuring the wrong object. White is on neither the
    free list nor the reserved list, so it can collide with nothing.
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

# The bookend draws the same picture twice, fourteen and a half minutes apart.
# Stated at scene level because it applies to exactly two scenes, and asserted
# byte-identical in gen_scenes.py - which proves the PROMPT matches and nothing
# more. The second occurrence still gets read by eye, because a byte-identical
# bookend has needed four attempts to render the same way before now.
SAME_STUDENTS = ("THE ROW IS DRAWN EXACTLY AS IT IS DRAWN IN EVERY OTHER SCENE THAT DRAWS IT: the "
                 "same number of figures, the same grass green jackets, the same pale neutral "
                 "trousers, the same short flat black hair, standing at the same height on the same "
                 "straight horizontal ground line, evenly spaced and facing the viewer")
