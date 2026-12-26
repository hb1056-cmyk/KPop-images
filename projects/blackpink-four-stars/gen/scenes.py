# -*- coding: utf-8 -*-
"""The 57 scenes, one per non-branded cut in 03-chunks.json (phrase-driven,
cut on the audio, modelled on exo-survived-everything / tvxq-three-restarts).
Beats 10 (channel intro) and 58 (like/subscribe sign-off) are branded and
have no frame; beat 59, the comment question, keeps one per house convention.

CAST: all four members are tracked, each in her own reserved jacket colour -
Jisoo DEEP INDIGO, Jennie SCARLET RED, Rosé WARM OCHRE, Lisa GRASS GREEN. The
video's argument is that each one is a star on her own AND they stay a team,
so the frames alternate between one member alone (her solo beat), two or
three together (the cheering beats) and all four in a row.

NO ONE PROP CARRIES THE VIDEO. Props change scene to scene: an arch sign, a
festival poster, a stadium, placards, a leaderboard, a plaque, a calendar, a
newspaper, rafts, star platforms, phones, a chart board, an envelope, a
pavilion, a clapperboard, a TV, a door sign, signposts, billboards, a ticket
board, a record sleeve, planets, a glass dome. gen_scenes.py audits that no
prop appears in more than three frames.

READABLE TEXT ([[incorporate-text-in-frames]]): beats that name a concrete
fact carry it as legible text on a varied object. Every word is whitelisted
per scene in WORDS_OVERRIDE; everything else gets NOWORDS.

Each entry: (n, mode, figures, body)
    mode    - 'res' (one or more members present), 'nocast' (unnamed figures
              only), 'noobj' (no people)
    figures - TOTAL number of figures the body draws (members + crowd).
              Checked against EXPECT below, which is written from the
              narration and the real history, not read back from the bodies.
"""
from clauses import (FIG, NOWORDS, WORDS, SPARSE, FB, RES, NOCAST, NOOBJ,
                     RESERVED_NAMES, GROUNDS, CLASH, countphrase, MEMBER_ORDER, JACKET,
                     JISOO, JENNIE, ROSE, LISA, MEMBER, APART, FOUR,
                     STAGE, STADIUM, LIGHTSTICK, QMARK, FERRIS, MIC)

BRANDED = (10, 58)


def CROWD(k, doing):
    w = {2: "two", 3: "three", 4: "four", 5: "five", 6: "six"}[k]
    return (f"exactly {w.upper()} small crowd figures, each in a different free colour, {doing} - "
            + countphrase(w))


def ALONE(m, doing):
    return "exactly ONE figure in the frame: " + MEMBER[m] + ", " + doing + " - " + countphrase("one")


SCENES = [

# ---- cold open: Coachella 2025, then LA --------------------------------------
(1, 'noobj', 0, "a wide flat arched entrance sign on two pale silver grey posts, the arch hot pink with "
    "a wobbly black outline, with the word \"COACHELLA\" lettered across the arch and \"2025\" on a small "
    "soft cream plaque hanging beneath it. Behind the arch, to the right, stands " + FERRIS),

(2, 'res', 2, "two separate low flat stage platforms, far apart, one at the left of the frame and one at "
    "the right, each dusty plum with a wobbly black outline and wide empty space between them. On the "
    "left stage stands " + LISA + ", holding a microphone. On the right stage stands " + JENNIE +
    ", holding a microphone - exactly TWO figures in all, " + countphrase("two") + " Above the left "
    "stage hangs a small soft cream banner reading \"FRIDAY\" and above the right stage a small soft "
    "cream banner reading \"SUNDAY\""),

(3, 'res', 6, STAGE + ", and on it " + JENNIE + ", singing into a microphone. Down in front of the "
    "stage, among the audience, stand " + ROSE + ", and a little apart from her " + LISA + ", both "
    "cheering with their arms raised, both holding up one shared large flat hot pink heart-shaped sign "
    "between them." + APART + " Around them stand " + CROWD(3, "watching the stage") +
    " That is exactly SIX figures in all: three members and three crowd figures"),

(4, 'noobj', 0, "one tall flat festival line-up poster pinned to a pale silver grey board, the poster "
    "soft cream with a wobbly black outline, covered in neat rows of short thin black lines standing for "
    "small names, and two of the rows written large in the middle: \"LISA\" on one row and \"JENNIE\" "
    "on the row beneath it"),

(5, 'res', 4, FOUR("walking across the lower part of the frame toward the right") + " Ahead of them "
    "at the right stands " + STADIUM + ", with a long soft cream banner across its front wall "
    "reading \"LOS ANGELES\""),

(6, 'noobj', 0, QMARK + ", standing in the centre of the frame, with one small flat black five-point "
    "star beside it, the two not touching"),

(7, 'noobj', 0, "exactly FOUR large flat five-point stars floating in a single row across the middle "
    "of the frame, all the same size, evenly spaced with clear gaps between them, coloured from left to "
    "right hot pink, dusty plum, pale silver grey and white, each with a wobbly black "
    "outline. Count them carefully, four stars, not three and not five, and no fifth larger star "
    "anywhere"),

(8, 'noobj', 0, "one large flat round globe in the centre of the frame, its sea light lavender and its "
    "land shapes soft cream, with a wobbly black outline, and a ring of exactly TWELVE small flat hot "
    "pink hearts circling it like a halo, evenly spaced"),

(9, 'noobj', 0, "one single large black music note standing in the centre of the frame, and around it in "
    "a wide ring exactly FIVE small flat oval stadiums, each pale silver grey with a wobbly black "
    "outline and each one packed with tiny hot pink dots"),

# ---- who they are -----------------------------------------------------------
(11, 'res', 4, FOUR("in the middle of the frame, each holding a small flat soft cream placard at chest "
    "height with her own name on it") + " The placards read, from left to right, \"JISOO\", \"JENNIE\", "
    "\"ROSÉ\" and \"LISA\". Above the row hangs one small hot pink pennant reading \"2016\""),

(12, 'noobj', 0, "one tall flat leaderboard standing in the centre of the frame, soft cream with a "
    "wobbly black outline, with exactly THREE horizontal bars inside it stacked from top to bottom. The "
    "top bar is the longest by far and is hot pink, with the word \"BLACKPINK\" written beside it. The "
    "two bars beneath it are clearly shorter, pale silver grey, and carry no writing"),

(13, 'noobj', 0, "one large flat diamond-shaped plaque standing upright on a small pale silver grey "
    "stand, the plaque soft blush pink with a wobbly black outline and a small white triangle shape in "
    "its centre, and beneath the triangle the number \"100,000,000\" written across the plaque"),

(14, 'noobj', 0, "a long flat conveyor belt running across the frame from left to right, pale silver "
    "grey with a wobbly black outline, carrying a neat line of exactly EIGHT identical small plain soft "
    "cream boxes. Below the belt, set apart on the floor on its own, sits one single box that is "
    "different: hot pink with a black lid"),

(15, 'noobj', 0, "one large flat wall calendar page, soft cream with a wobbly black outline, divided "
    "into a grid of twelve squares, three rows of four. Four of the squares, one in each column of the "
    "top row and spread down the page, are circled in thick black and labelled \"JAN\", \"APR\", "
    "\"JUL\" and \"OCT\", each with a small black music note inside; the other eight squares are "
    "plain and empty"),

(16, 'noobj', 0, MIC + ", standing alone in the centre of an empty frame, and drifting slowly past "
    "it exactly TWO loose flat calendar pages, soft cream with wobbly black outlines, one reading "
    "\"2023\" and the other reading \"2024\""),

(17, 'noobj', 0, "one folded flat newspaper lying in the centre of the frame, soft cream with a wobbly "
    "black outline, its front page blank except for one large headline reading \"NO NEWS\" and below "
    "it rows of short thin grey lines; beside it stands one small flat pale silver grey alarm clock"),

(18, 'res', 4, FOUR("in the middle of the frame, all four holding up together one long flat soft cream "
    "banner that stretches across in front of their chests and reads \"BLACKPINK\"") + " Behind them "
    "exactly FOUR thin dotted black paths fan out from the row toward the four top corners, one path "
    "behind each member"),

(19, 'res', 4, "a flat light lavender lake filling the lower part of the frame, and on it exactly FOUR "
    "small flat rafts, each soft cream with a wobbly black outline, drifting apart from one another "
    "with wide water between them. On each raft stands one figure: on the far left raft " + JISOO +
    "; on the next " + JENNIE + "; on the next " + ROSE + "; on the far right raft " + LISA + " - "
    "exactly FOUR figures, " + countphrase("four") + " Each looks toward the others across the water"),

(20, 'res', 4, "exactly FOUR large flat five-point star-shaped platforms floating at different heights "
    "across the frame, each hot pink with a wobbly black outline and well apart from the others. On "
    "each star stands one figure: on the left star " + JISOO + "; on the next " + JENNIE + "; on the "
    "next " + ROSE + "; on the right star " + LISA + " - exactly FOUR figures, " + countphrase("four")),

# ---- Rosé ---------------------------------------------------------------------
(21, 'res', 1, ALONE("rose", "standing in the centre of the frame singing into a small pale silver grey "
    "handheld microphone") + " One large white speech bubble with a wobbly black outline rises from the "
    "microphone, and inside it the word \"APT.\""),

(22, 'noobj', 0, "one large looping spiral of exactly NINE small black music notes winding round and "
    "round the centre of the frame like a whirlpool, the spiral path drawn as a thin dusty plum "
    "line"),

(23, 'nocast', 6, "exactly SIX flat upright smartphones standing in a single row across the frame, "
    "each pale silver grey with a wobbly black outline and a soft cream screen. On each screen dances "
    "one small crowd figure, arms up, exactly SIX small crowd figures in all, each in a different free colour - " + countphrase("six") +
    " Each figure is drawn inside its own phone screen, one figure per phone"),

(24, 'noobj', 0, "one tall flat chart board standing in the centre of the frame, soft cream with a "
    "wobbly black outline, ruled into five rows. The top row is hot pink and reads \"No. 1\" at its left "
    "end and \"APT.\" beside it; the four rows below are plain pale silver grey and empty. Pinned to the "
    "top right corner of the board is one small soft blush pink tag reading \"12 WEEKS\""),

(25, 'res', 1, ALONE("rose", "standing at the left of the frame holding up one flat white envelope with "
    "a wobbly black outline, the envelope reading \"NOMINEE\"") + " To her right stands one flat "
    "old-fashioned gramophone, pale silver grey with a wobbly black outline, on a small dusty plum "
    "stand"),

# ---- Lisa ---------------------------------------------------------------------
(26, 'res', 1, ALONE("lisa", "standing in front of one small flat pavilion with a tall pointed tiered "
    "roof, the roof light lavender and the walls soft cream, each with wobbly black outlines") +
    " A small flat soft cream sign on a post beside the pavilion reads \"THAILAND\""),

(27, 'res', 1, ALONE("lisa", "standing at the right of the frame holding up one flat black-and-white "
    "film clapperboard that reads \"TAKE 1\"") + " At the left of the frame floats one single large "
    "flat white lotus flower with soft blush pink petal tips and a wobbly black outline, with no leaves "
    "and no stem"),

(28, 'res', 6, "one large flat television set standing at the left of the frame, pale silver grey with "
    "a wobbly black outline and a soft cream screen. On the screen is " + LISA + ", with one small "
    "white teardrop on her cheek. At the right of the frame, on one long flat dusty plum sofa, sit " +
    CROWD(5, "facing the television") + " That is exactly SIX figures in all: one on the screen and "
    "five on the sofa"),

# ---- Jennie -------------------------------------------------------------------
(29, 'res', 1, ALONE("jennie", "standing beside one tall flat door, the door soft blush pink with a "
    "wobbly black outline and a small round black handle") + " Above the door hangs one flat soft cream "
    "sign reading \"ODD ATELIER\""),

(30, 'res', 1, STAGE + ", at the right of the frame, and on it " + JENNIE + ", singing into a "
    "microphone - exactly ONE figure in the frame, " + countphrase("one") + " At the left of the frame "
    "stands one large flat festival ticket, soft cream with a wobbly black outline and a torn edge, "
    "reading \"APRIL 13\""),

(31, 'noobj', 0, "a tall flat Ferris wheel with a pale silver grey frame and exactly EIGHT small round "
    "gondolas: six of them are white and two of them, on opposite sides of the wheel, are hot pink. "
    "Beside the wheel, at the lower right, one small flat soft cream festival flag on a thin pole, "
    "drooping slightly"),

# ---- Jisoo --------------------------------------------------------------------
(32, 'res', 1, ALONE("jisoo", "standing in the centre of the frame holding up one flat square album "
    "sleeve, light lavender with a wobbly black outline, its front reading \"ME\"") + " Beside her "
    "stands one flat round film reel, pale silver grey with a wobbly black outline"),

(33, 'res', 1, "one tall flat single podium block in the centre of the frame, soft blush pink with a "
    "wobbly black outline, with the number \"1,000,000\" written across its front, and standing on top "
    "of it " + JISOO + " - exactly ONE figure in the frame, " + countphrase("one") + " On either side "
    "of the podium the floor is completely empty"),

# ---- four paths ---------------------------------------------------------------
(34, 'noobj', 0, "one flat signpost standing in the centre of the frame on a pale silver grey pole, with "
    "exactly FOUR flat arrow-shaped signs pointing in four different directions, each soft cream with a "
    "wobbly black outline, reading \"MUSIC\", \"TV\", \"FESTIVAL\" and \"DRAMA\""),

(35, 'noobj', 0, "one large flat magnifying glass with a black handle and a pale silver grey rim, held "
    "in the air in the centre of the frame over one small flat hot pink heart, the heart showing larger "
    "through the lens"),

(36, 'nocast', 6, "exactly THREE flat objects standing in a row across the upper half of the frame, "
    "well apart: on the left a large upright smartphone, in the middle a small television set, and on "
    "the right a small flat festival stage with a dusty plum floor, all three pale silver grey with "
    "wobbly black outlines. From each object two small figures walk down toward the bottom centre of "
    "the frame: " + CROWD(6, "walking toward the same spot, two from each object")),

(37, 'nocast', 6, "one large flat sign standing on two posts at the right of the frame, hot pink with a "
    "wobbly black outline and the word \"BLACKPINK\" lettered across it in black. Walking toward the "
    "sign from the left, in a loose line, come " + CROWD(6, "arriving from different directions")),

(38, 'noobj', 0, "exactly FOUR flat billboards standing in a row on thin pale silver grey posts, each "
    "soft cream with a wobbly black outline, evenly spaced. Each billboard shows one simple black "
    "picture: on the first a music note, on the second a heart, on the third a microphone, "
    "on the fourth a film reel"),

(39, 'res', 3, STAGE + ", and on it " + LISA + ", dancing. Down in front of the stage stand " + JENNIE +
    ", and a little apart from her " + ROSE + ", both cheering with their arms raised, each holding "
    "one end of one long flat soft cream sign reading \"GO LISA!\"." + APART + " That is exactly "
    "THREE figures in all, " + countphrase("three")),

# ---- the big question -----------------------------------------------------------
(40, 'noobj', 0, STAGE + ", completely empty, with exactly FOUR microphone stands standing on it in "
    "a row, each one a thin black stand with a pale silver grey microphone head. Above the stage "
    "floats " + QMARK),

(41, 'noobj', 0, "rows of empty flat seats seen from the front, every seat soft cream with a wobbly "
    "black outline, all of them empty, and on one single seat near the middle lies one small flat "
    "deflated hot pink balloon"),

(42, 'noobj', 0, "one large flat calendar page pinned to the centre of the frame, light lavender with "
    "a wobbly black outline, its top edge reading \"JULY\" and below it \"2025\", and one square of "
    "its grid circled in thick hot pink"),

# ---- the tour -------------------------------------------------------------------
(43, 'res', 4, STAGE + ", stretching across the frame, with " + FOUR("on the stage, each holding a "
    "small microphone") + " Above the stage hangs one long flat hot pink banner reading \"WORLD TOUR\""),

(44, 'noobj', 0, "one large flat ticket-office board standing at the left of the frame, soft cream "
    "with a wobbly black outline, with the words \"SOLD OUT\" across it in large letters. At the right "
    "of the frame, one extra short row of exactly FIVE small flat soft blush pink folding chairs has "
    "been set out on its own"),

(45, 'noobj', 0, "one large flat square record sleeve standing upright in the centre of the frame, hot "
    "pink with a wobbly black outline, its front reading \"JUMP\", and one flat black vinyl record "
    "peeking half out of its right side"),

(46, 'noobj', 0, STADIUM + ", filling the middle of the frame, its stands completely packed with tiny "
    "hot pink dots, and above it one small soft cream banner reading \"100,000+\""),

(47, 'noobj', 0, "a long flat winding road, soft cream with wobbly black edges, curling from the lower "
    "left of the frame to the upper right, with exactly FIVE small flat oval stadiums standing along "
    "it, each pale silver grey, getting smaller as the road goes away. Near the start of the road "
    "stands one small hot pink signpost reading \"33 SHOWS\""),

(48, 'noobj', 0, STAGE + ", completely empty except for one single black vinyl record standing upright "
    "on its edge in the very centre, lit by one soft cream cone of spotlight falling on it from above"),

(49, 'res', 10, STAGE + ", across the upper half of the frame, with " + FOUR("on the stage") +
    " Below the stage in the foreground stand " + CROWD(6, "with their backs half to the viewer, each "
    "holding up one " + LIGHTSTICK) + " That is exactly TEN figures in all: four on the stage and six "
    "in the crowd"),

(50, 'noobj', 0, "one small flat hot pink gemstone resting on a small soft cream cushion, covered by a "
    "tall clear glass bell-dome drawn as a simple wobbly black outline, all standing on one flat dusty "
    "plum pedestal in the centre of the frame"),

(51, 'noobj', 0, "one single large " + LIGHTSTICK + ", standing upright in the centre of an otherwise "
    "empty frame"),

# ---- why they're great ------------------------------------------------------------
(52, 'res', 4, "exactly FOUR small flat round planets floating well apart across the frame, coloured "
    "from left to right hot pink, dusty plum, pale silver grey and white, each with a "
    "wobbly black outline. On top of each planet stands one figure: on the first " + JISOO + "; on the "
    "second " + JENNIE + "; on the third " + ROSE + "; on the fourth " + LISA + " - exactly FOUR "
    "figures, " + countphrase("four")),

(53, 'res', 4, "the frame divided into exactly FOUR equal panels by thin black lines, two on top and two "
    "below. Top left: " + ROSE + ", beside a small chart board with one tall hot pink bar. Top right: " +
    LISA + ", drawn inside a small pale silver grey television frame. Bottom left: " + JENNIE + ", on a "
    "small dusty plum stage holding a microphone. Bottom right: " + JISOO + ", beside one round pale "
    "silver grey film reel. One figure per panel, exactly FOUR figures in all, " + countphrase("four")),

(54, 'res', 4, "exactly FOUR figures standing in a small circle in the centre of the frame, facing "
    "inward, each one's mitten hands joined with the figure on either side, all four of them young "
    "women: at the left " + JISOO + "; at the back " + JENNIE + "; at the right " + ROSE + "; at the "
    "front " + LISA + " - " + countphrase("four") + " Around them the frame is empty"),

(55, 'noobj', 0, "one small flat side stage standing at the lower left of the frame, dusty plum with a "
    "wobbly black outline, with a small soft cream sign on its front reading \"2019\". Floating above "
    "it, one large white speech bubble with a wobbly black outline reading \"NOVELTY ACT?\""),

(56, 'res', 4, "one very large flat main stage filling the width of the frame, dusty plum with a wobbly "
    "black outline, and on it " + FOUR("in the centre of the stage") + " Above the stage hangs one long "
    "flat soft cream banner reading \"HEADLINER\", and on the front of the stage the number \"2023\""),

(57, 'res', 3, "two separate low flat stage platforms, far apart, one at the left of the frame and one at "
    "the right, each dusty plum with a wobbly black outline. On the left stage stands " + LISA + ". On "
    "the right stage stands " + JENNIE + ". Down on the ground in the empty space between the two "
    "stages stands " + ROSE + ", cheering with both arms raised. That is exactly THREE figures in all, "
    + countphrase("three") + " One small hot pink pennant reading \"2025\" hangs high in the centre of "
    "the frame"),

# ---- comment question (beat 58 is branded) -------------------------------------------
(59, 'res', 4, FOUR("across the lower half of the frame") + " Above each figure floats one small white "
    "speech bubble with a wobbly black outline, and inside each bubble one small hot pink heart"),
]

WORDS_OVERRIDE = {
    1: WORDS("COACHELLA", "2025"),
    2: WORDS("FRIDAY", "SUNDAY"),
    4: WORDS("LISA", "JENNIE"),
    5: WORDS("LOS ANGELES"),
    11: WORDS("JISOO", "JENNIE", "ROSÉ", "LISA", "2016"),
    12: WORDS("BLACKPINK"),
    13: WORDS("100,000,000"),
    15: WORDS("JAN", "APR", "JUL", "OCT"),
    16: WORDS("2023", "2024"),
    17: WORDS("NO NEWS"),
    18: WORDS("BLACKPINK"),
    21: WORDS("APT."),
    24: WORDS("No. 1", "APT.", "12 WEEKS"),
    25: WORDS("NOMINEE"),
    26: WORDS("THAILAND"),
    27: WORDS("TAKE 1"),
    29: WORDS("ODD ATELIER"),
    30: WORDS("APRIL 13"),
    32: WORDS("ME"),
    33: WORDS("1,000,000"),
    34: WORDS("MUSIC", "TV", "FESTIVAL", "DRAMA"),
    37: WORDS("BLACKPINK"),
    39: WORDS("GO LISA!"),
    42: WORDS("JULY", "2025"),
    43: WORDS("WORLD TOUR"),
    44: WORDS("SOLD OUT"),
    45: WORDS("JUMP"),
    46: WORDS("100,000+"),
    47: WORDS("33 SHOWS"),
    55: WORDS("2019", "NOVELTY ACT?"),
    56: WORDS("HEADLINER", "2023"),
    57: WORDS("2025"),
}

# ---------------------------------------------------------------------------
# EXPECT - written from the narration and the real history, NOT read back from
# SCENES ([[audit-cannot-read-its-own-table]]).
#   - Coachella 2025 (beats 2-4, 30, 57): Lisa played Friday 11 April, Jennie
#     Sunday 13 April. Jisoo was not there, so she is never drawn at Coachella.
#     Rosé attended and cheered (beats 3, 57); Lisa cheered Jennie (beat 3).
#   - Each member's solo beats draw her alone: Rosé 21, 25; Lisa 26, 27, 28
#     (on a TV); Jennie 29, 30; Jisoo 32, 33.
#   - Beat 39 (cheering each other on): Lisa performing, Jennie and Rosé
#     cheering. Beat 53 pairs each member with her lane: four.
#   - Every "all four" beat: 5, 11, 18, 19, 20, 43, 49, 52, 53, 54, 56, 59.
# Crowd counts are the deliberate extras the narration calls for.
# ---------------------------------------------------------------------------
ALL4 = {"jisoo", "jennie", "rose", "lisa"}
EXPECT_MEMBERS = {
    2: {"lisa", "jennie"},
    3: {"jennie", "rose", "lisa"},
    5: ALL4, 11: ALL4, 18: ALL4, 19: ALL4, 20: ALL4,
    21: {"rose"}, 25: {"rose"},
    26: {"lisa"}, 27: {"lisa"}, 28: {"lisa"},
    29: {"jennie"}, 30: {"jennie"},
    32: {"jisoo"}, 33: {"jisoo"},
    39: {"lisa", "jennie", "rose"},
    43: ALL4, 49: ALL4, 52: ALL4, 53: ALL4, 54: ALL4, 56: ALL4,
    57: {"lisa", "jennie", "rose"},
    59: ALL4,
}
EXPECT_CROWD = {3: 3, 23: 6, 28: 5, 36: 6, 37: 6, 49: 6}
# Jisoo did not perform at or attend Coachella 2025 - never draw her on a
# Coachella beat.
COACHELLA_BEATS = (1, 2, 3, 4, 30, 31, 57)


def present_in(body):
    return [m for m in MEMBER_ORDER if JACKET[m] in body]


def _strip_members(body):
    for d in (JISOO, JENNIE, ROSE, LISA):
        body = body.replace(d, "")
    return body


def _clean(g, body):
    # The cast are identified by their mid/deep jackets; their trouser colours
    # are not what a ground could swallow, so they are not tested.
    body = _strip_members(body)
    return not any(c in body for c in CLASH.get(g, []))


def bgof(body, pos, prev):
    """Rotate through GROUNDS; skip a ground that clashes with what the scene
    draws or that repeats the previous frame's ground."""
    for k in range(len(GROUNDS)):
        g = GROUNDS[(pos + k) % len(GROUNDS)]
        if _clean(g, body) and g != prev:
            return g
    raise AssertionError(f"no clean ground for scene at pos {pos}")


def compose(n, mode, body, pos, prev=None):
    bg = bgof(body, pos, prev)
    people = mode in ('res', 'nocast')
    art = "an" if bg[0] in "aeiou" else "a"
    lead = f"A plain scene on {art} {bg.upper()} background"
    lead += "." if people else " with no people in it at all."
    parts = [lead, body if body.endswith(('.', ')', '!', '?')) else body + "."]
    if people:
        parts.append(FIG)
    parts.append(SPARSE)
    if mode == 'res':
        parts.append(RES(present_in(body), bg))
    elif mode == 'nocast':
        parts.append(NOCAST(bg))
    else:
        parts.append(NOOBJ())
    parts.append(FB(bg))
    parts.append(WORDS_OVERRIDE.get(n, NOWORDS))
    return bg, " ".join(" ".join(parts).split())


BUILT = []
_prev = None
for _pos, (_n, _mode, _figs, _body) in enumerate(SCENES):
    _bg, _text = compose(_n, _mode, _body, _pos, _prev)
    BUILT.append((_n, _mode, _figs, _body, _bg, _text))
    _prev = _bg

# bin/check_frames.py reads scenes.S as (n, ..., text).
S = [(n, text) for n, mode, figs, body, bg, text in BUILT]
