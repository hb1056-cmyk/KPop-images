# -*- coding: utf-8 -*-
"""The 63 scenes, one per non-branded cut in 03-chunks.json (phrase-driven,
cut on the audio; per lee-soo-man-return / newjeans-optional-floor /
exo-survived-everything). Beats 9 (channel intro) and 64 (like/subscribe
sign-off plus the channel line) are branded and have no frame; beat 65, the
comment question, keeps one per house convention.

CAST: Yunho (DEEP INDIGO) and Changmin (GRASS GREEN) are the two members who
stay through all three restarts, so they are the throughline instead of any
single recurring prop. Before the 2009 split the group is drawn as FIVE:
the two cast figures plus three free-colour members (Jaejoong, Yoochun and
Junsu, never individually distinguished). From beat 37 on it is TWO.

NO ONE PROP CARRIES THE VIDEO. The user rejected a set whose one motif sat in
most frames (KP-108 style-5). Props here change scene to scene: a map, a
chart board, signs, a TV set, domes, a stadium, tickets, boots, a ballot box.
Only two callbacks are deliberate and each is used twice: the three podium
steps (beats 5 and 53, "came back bigger") and the staircase (17 and 28,
"from the bottom"). gen_scenes.py audits that no prop appears in more than
three frames.

READABLE TEXT ([[incorporate-text-in-frames]]): beats that name a concrete
fact carry it as legible text on a varied object (chart row, record sleeve,
medal, banner, ticket, sign, speech bubble). Every word is whitelisted per
scene in WORDS_OVERRIDE; everything else gets NOWORDS.

Each entry: (n, mode, figures, body)
    mode    - 'res' (Yunho/Changmin present), 'nocast' (unnamed figures only),
              'noobj' (no people)
    figures - TOTAL number of figures the body draws (members + crowd). Checked
              against EXPECT below, which is written from the real history,
              not read back from the bodies.
"""
from clauses import (FIG, FREE, NOWORDS, WORDS, SPARSE, FB, RES, NOCAST, NOOBJ,
                     RESERVED_NAMES, CAST_COLOURS, GROUNDS, CLASH, countphrase,
                     YUNHO, CHANGMIN, DUO, FIVE, TWO, SM_BUILDING, CONTRACT,
                     MAP_KR_JP, QMARK, STAIRS, STEPS3, LIGHTSTICK)

BRANDED = (9, 64)

STAGE = ("a low flat wide stage platform, warm terracotta with a wobbly black outline, standing on one "
         "straight black ground line")


def CROWD(k, doing):
    w = {3: "three", 4: "four", 5: "five", 6: "six"}[k]
    return (f"exactly {w.upper()} small crowd figures, each in a different free colour, {doing} - "
            + countphrase(w))


SCENES = [

# ---- cold open: three restarts ------------------------------------------
(1, 'noobj', 0, "a long winding flat path running from the lower left to the upper right of the frame, "
    "drawn as a golden amber band with wobbly black edges, with exactly THREE small flat bright marigold "
    "banners standing along it on short posts, evenly spaced, each banner reading \"START\""),

(2, 'noobj', 0, MAP_KR_JP + ". A small flat bright marigold star sits on the Korean peninsula. A dashed "
    "black arrow arcs across the sea from the star on the left to the islands of Japan on the right. The "
    "word \"KOREA\" is written beside the peninsula and the word \"JAPAN\" beside the islands"),

(3, 'res', 2, "a row of exactly FIVE small flat round stools standing on one straight ground line, each "
    "stool rose pink with a wobbly black outline. " + TWO("sitting on the two middle stools") +
    " The other three stools, on either side, stand completely empty"),

(4, 'res', 2, TWO("walking away from the viewer toward one plain flat warm terracotta gate at the right "
    "edge of the frame, side by side, each carrying one small khaki sand duffel bag, each wearing a "
    "small khaki sand peaked cap on top of his black hair")),

(5, 'noobj', 0, STEPS3 + ", standing alone in the centre of the frame"),

(6, 'noobj', 0, QMARK + ", standing in the centre of the frame beside one small flat golden amber "
    "crown, the two not touching"),

(7, 'noobj', 0, "a pair of small flat worn-out dance sneakers, warm coral with wobbly black outlines, "
    "sitting on the floor next to one single flat sheet of white paper pinned to a small easel, the sheet "
    "reading \"PRACTICE\" across its top"),

(8, 'res', 9, STAGE + ", with " + FIVE("on the stage, each holding a small microphone") + " In the "
    "foreground, below the stage, " + CROWD(4, "walking AWAY from the stage toward the bottom edge of the "
    "frame with their backs turned") + " Nine figures in total, five on the stage and four walking away"),

# 9 - branded (channel intro), no frame

# ---- who they are --------------------------------------------------------
(10, 'res', 5, FIVE("in front of " + SM_BUILDING + ", which stands behind them to the left") +
    " A small flat bright marigold banner hangs above the row on two thin posts, reading \"2003\""),

(11, 'noobj', 0, "one single flat map shape of the Korean peninsula, a tall narrow upright land shape "
    "pointing downward, filled golden amber with a wobbly black outline, standing alone in the frame, "
    "with one small flat bright marigold crown sitting on top of it and the word \"KOREA\" written "
    "beside it"),

(12, 'noobj', 0, "one single flat small suitcase, dusty plum with a wobbly black outline and a short "
    "handle, standing at the right edge of an empty lit stage, the stage a low flat warm terracotta "
    "platform with one soft round spotlight circle shining on its empty middle"),

(13, 'noobj', 0, "one single flat map shape of the islands of Japan, a long thin curved chain of four "
    "land shapes arcing from top right to bottom centre, filled rose pink with wobbly black outlines, "
    "with the word \"JAPAN\" written beside it, and next to it a tall neat stack of exactly SIX flat CD "
    "cases, each a different free colour"),

(14, 'noobj', 0, MAP_KR_JP + ". A small flat white airplane shape flies along a curved dashed black "
    "loop that goes from Korea to Japan and straight back again. Hanging below the airplane on a short "
    "string is one flat lanyard pass, white with a golden amber band, reading \"GUEST\""),

(15, 'res', 5, "a row of exactly FIVE small flat school desks, warm terracotta, facing a flat black "
    "chalkboard on the right that reads \"JAPANESE 101\" in white chalk letters. " +
    FIVE("seated one at each desk, each with an open flat white book")),

(16, 'noobj', 0, "a low flat wide stage, warm terracotta with a wobbly black outline, with one long flat "
    "bright marigold banner hanging above it on two posts, the banner reading \"TOHOSHINKI\" in large "
    "letters, and a small flat warm coral sign standing at the stage's edge reading \"2005\""),

(17, 'res', 5, STAIRS + ". " + FIVE("standing together on the ground at the very bottom of the "
    "staircase, before the first step, all looking up at it") + " The staircase above them is "
    "completely empty"),

(18, 'noobj', 0, "one single round soft spotlight circle shining down onto a completely empty patch of "
    "flat warm terracotta stage floor, nothing at all standing in the light"),

(19, 'noobj', 0, "one single flat upright chart board, white with a wobbly black outline, showing a "
    "column of horizontal rows; near the BOTTOM of the column, one row is highlighted warm coral and "
    "reads \"No. 37\". The other rows are blank lines with no writing"),

(20, 'res', 5, "an outdoor festival stage, a low flat warm terracotta platform, under a big flat bright "
    "marigold sun high in the sky, with a small flat white sign at the edge of the stage reading "
    "\"OPENING ACT\". " + FIVE("on the stage, small, singing")),

(21, 'nocast', 4, CROWD(4, "walking away from the viewer toward two small flat booths at the right of "
    "the frame") + " The first booth is golden amber with a sign on its roof reading \"FOOD\"; the "
    "second is rose pink with a sign on its door reading \"WC\""),

(22, 'noobj', 0, "rows of empty flat folding chairs, dusty plum with wobbly black outlines, every chair "
    "empty, with one small flat paper hand-fan dropped on the floor between the rows"),

(23, 'noobj', 0, "one single microphone on a tall thin black stand, standing alone in the centre of "
    "the frame inside one soft round spotlight circle"),

# ---- doing it the slow way -----------------------------------------------
(24, 'noobj', 0, "exactly FIVE flat CD single sleeves fanned out across the frame like a hand of cards, "
    "each a different colour - warm coral, golden amber, dusty plum, rose pink, bright marigold - each "
    "with a plain round disc peeking out, no writing on any of them"),

(25, 'noobj', 0, "one single flat wall calendar hanging on a nail, white with a wobbly black outline, "
    "with three pages flying off it into the air, the three flying pages reading \"2005\", \"2006\" and "
    "\"2007\" in that order"),

(26, 'noobj', 0, "a long gentle winding path climbing a wide low flat hill, the path warm coral, the "
    "hill golden amber, with one small flat rose pink road sign on a post beside the path reading "
    "\"SLOW\""),

(27, 'nocast', 3, CROWD(3, "standing together and turning to look toward the right edge of the frame, "
    "the middle one holding up one small flat warm coral heart shape")),

(28, 'res', 5, STAIRS + ". " + FIVE("standing together on the FOURTH step of the staircase, halfway "
    "up, still climbing") + " The steps above them are empty"),

(29, 'nocast', 4, CROWD(4, "standing in a row facing the right edge of the frame, each bowing politely "
    "forward at the waist")),

# ---- breakthrough --------------------------------------------------------
(30, 'noobj', 0, "one single flat square record sleeve, dusty plum with a wobbly black outline and one "
    "thick bright marigold stripe across it, reading \"PURPLE LINE\", standing propped against one flat "
    "white chart board whose TOP row is highlighted golden amber and reads \"No. 1\""),

(31, 'noobj', 0, "exactly THREE flat round golden amber medals hanging side by side from short warm "
    "coral ribbons, each medal stamped \"No. 1\""),

(32, 'noobj', 0, "one single flat old-fashioned television set, dusty plum with a wobbly black outline "
    "and two short antennae, its screen showing a tiny stage split down the middle into a RED half and a "
    "WHITE half, with a small flat bright marigold banner above the set reading \"NEW YEAR'S EVE\""),

(33, 'noobj', 0, "one large flat white dome-shaped stadium building with a wobbly black outline, a long "
    "flat bright marigold banner across its front reading \"TOKYO DOME\", and one round warm coral stamp "
    "on the banner's corner reading \"SOLD OUT\""),

(34, 'res', 5, STAGE + ", with " + FIVE("on the stage facing the viewer, arms raised") + " In front of "
    "the stage, filling the whole lower part of the frame, is a huge sea of tiny round dots in many free "
    "colours standing for a crowd of fifty thousand - small dots only, NOT drawn as figures, no heads, "
    "no faces"),

(35, 'noobj', 0, "one single tall flat golden amber trophy cup standing on a small plinth, with one "
    "thick black crack running down its middle from rim to base, but still standing in one piece"),

# ---- the split -----------------------------------------------------------
(36, 'res', 5, FIVE("across the frame") + " The three figures in golden amber, dusty plum and rose pink "
    "have turned away and are walking off toward the left edge, toward " + CONTRACT + ". The other "
    "two figures stay where they are, facing the viewer"),

(37, 'res', 2, STAGE + ", wide and mostly empty. " + TWO("standing together on the stage") + " On the "
    "stage floor beside them are exactly THREE small taped X marks, bright marigold, where nobody stands"),

(38, 'res', 2, "a row of exactly FIVE tall thin black microphone stands across a stage. " +
    TWO("each standing behind one of the two middle stands") + " The other three stands are empty. On "
    "the floor in front lies one flat folded white newspaper whose headline reads \"FINISHED?\""),

(39, 'res', 2, "one small flat bright marigold banner on a short post reading \"START\", at the start "
    "of a path drawn as a golden amber band. " + TWO("standing right beside the banner, facing the "
    "viewer")),

(40, 'res', 2, TWO("stacking flat rose pink building blocks into a small low wall between them") +
    " A small flat white sign on a post at the right reads \"2012\""),

(41, 'res', 5, TWO("on a low warm terracotta stage on the left, holding up together one flat white "
    "hand-painted sign reading \"HELLO AGAIN\"") + " On the right, " + CROWD(3, "standing and watching "
    "them") + " Five figures in total, two on the stage and three watching"),

(42, 'noobj', 0, "exactly FIVE flat white dome-shaped buildings standing in a row across the frame, "
    "each with one small golden amber flag on top, and one long flat bright marigold banner above them "
    "reading \"5 DOMES\" with a small sign beneath it reading \"2013\""),

(43, 'noobj', 0, "one huge flat oval open-air stadium seen from slightly above, warm coral stands "
    "around a golden amber field, with one long flat white banner along its rim reading "
    "\"NISSAN STADIUM\""),

(44, 'res', 2, TWO("standing side by side on top of a tall flat warm terracotta podium, lifting one "
    "big flat golden amber trophy cup between them")),

(45, 'noobj', 0, "one single flat dusty plum rain cloud drifting in from the left toward one small lit "
    "empty stage on the right, the stage a low warm terracotta platform"),

# ---- military service ----------------------------------------------------
(46, 'noobj', 0, "one pair of flat khaki sand military boots standing side by side, with one folded "
    "khaki sand peaked cap resting on top of them"),

(47, 'noobj', 0, "an empty stage with its flat dusty plum curtain fully closed, and one small flat "
    "white sign hanging on the curtain reading \"2015 - 2017\""),

(48, 'nocast', 3, "exactly THREE small new stages in a row on the right, each a low flat platform with "
    "its own bright spotlight circle, one rose pink, one golden amber, one warm coral. On the left, "
    + CROWD(3, "walking toward the three new stages")),

(49, 'noobj', 0, "one long row of empty flat seats, dusty plum with wobbly black outlines, every seat "
    "empty except one, on which lies " + LIGHTSTICK),

# ---- Begin Again ---------------------------------------------------------
(50, 'noobj', 0, "one huge flat concert ticket, white with a warm coral stub edge and a wobbly black "
    "outline, filling the middle of the frame, reading \"BEGIN AGAIN\" across its top and "
    "\"1,000,000+\" in large numbers beneath"),

(51, 'noobj', 0, "one single flat golden amber plaque on a small stand, with a wobbly black outline, "
    "engraved with the word \"FIRST\""),

(52, 'noobj', 0, "exactly THREE flat concert tickets laid side by side, rose pink, golden amber and "
    "warm coral, each with a wobbly black outline, reading \"NIGHT 1\", \"NIGHT 2\" and \"NIGHT 3\" in "
    "that order from left to right"),

(53, 'res', 2, STEPS3 + ". " + TWO("standing together on top of the tallest block, the third one, "
    "marked 3")),

# ---- why they're great ---------------------------------------------------
(54, 'noobj', 0, "one single flat golden amber crown sitting alone in the centre of the frame"),

(55, 'noobj', 0, "three objects standing side by side, evenly spaced: one microphone on a short stand, "
    "one small flat warm terracotta stage block, and one flat round dusty plum vinyl record standing on "
    "its edge"),

(56, 'res', 2, TWO("standing at the foot of one tall flat warm terracotta ladder, both rolling up their "
    "sleeves and looking up at it")),

(57, 'res', 2, TWO("in a dance practice room, mid-dance, in front of one wide flat pale wall mirror, "
    "with one small flat round wall clock above the mirror and one white towel lying on the floor")),

(58, 'nocast', 5, CROWD(5, "standing in a row facing the viewer, each holding up " + LIGHTSTICK)),

(59, 'noobj', 0, "one tall flat open door, golden amber with a wobbly black outline, warm light "
    "spilling through it onto a path, and beyond it three small flat white signposts along the path "
    "reading \"SUPER JUNIOR\", \"GIRLS' GENERATION\" and \"SHINEE\""),

(60, 'noobj', 0, "one huge flat oval open-air stadium seen from above, every seat filled with tiny "
    "glowing BRIGHT RED dots like a red sea, with one long flat white banner along its rim reading "
    "\"20 YEARS\""),

(61, 'res', 2, TWO("on a low warm terracotta stage, each holding a microphone, facing the viewer") +
    " One flat white speech bubble floats above them reading \"ARIGATO\""),

(62, 'noobj', 0, "a short trail of flat footprints leading away from a small empty low stage toward the "
    "bottom edge of the frame, with one small flat white sign beside the stage reading \"2005\""),

(63, 'nocast', 6, "a curved row of flat warm coral stadium seats. " + CROWD(6, "seated in the seats, "
    "facing the viewer, each holding up " + LIGHTSTICK)),

# 64 - branded (like/subscribe + channel line), no frame

(65, 'noobj', 0, "one flat white ballot box with a slot in its top, with two flat voting cards "
    "hovering above it: a golden amber card reading \"5\" and a rose pink card reading \"2\""),
]

# Exact text per scene. Everything not listed gets NOWORDS.
WORDS_OVERRIDE = {
    1: WORDS("START"),
    2: WORDS("KOREA", "JAPAN"),
    5: WORDS("1", "2", "3"),
    7: WORDS("PRACTICE"),
    10: WORDS("2003"),
    11: WORDS("KOREA"),
    13: WORDS("JAPAN"),
    14: WORDS("GUEST"),
    15: WORDS("JAPANESE 101"),
    16: WORDS("TOHOSHINKI", "2005"),
    19: WORDS("No. 37"),
    20: WORDS("OPENING ACT"),
    21: WORDS("FOOD", "WC"),
    25: WORDS("2005", "2006", "2007"),
    26: WORDS("SLOW"),
    30: WORDS("PURPLE LINE", "No. 1"),
    31: WORDS("No. 1"),
    32: WORDS("NEW YEAR'S EVE"),
    33: WORDS("TOKYO DOME", "SOLD OUT"),
    38: WORDS("FINISHED?"),
    39: WORDS("START"),
    40: WORDS("2012"),
    41: WORDS("HELLO AGAIN"),
    42: WORDS("5 DOMES", "2013"),
    43: WORDS("NISSAN STADIUM"),
    47: WORDS("2015 - 2017"),
    50: WORDS("BEGIN AGAIN", "1,000,000+"),
    51: WORDS("FIRST"),
    52: WORDS("NIGHT 1", "NIGHT 2", "NIGHT 3"),
    53: WORDS("1", "2", "3"),
    59: WORDS("SUPER JUNIOR", "GIRLS' GENERATION", "SHINEE"),
    60: WORDS("20 YEARS"),
    61: WORDS("ARIGATO"),
    62: WORDS("2005"),
    65: WORDS("5", "2"),
}

# ---------------------------------------------------------------------------
# EXPECT - written from the real history, NOT read back from SCENES
# ([[audit-cannot-read-its-own-table]]). Members on screen: 5 until the 2009
# split (beat 36 is the split itself, still five on screen), 2 from beat 37.
# Beat 3 is the cold-open preview of the split: two seated, three empty
# stools. Beat 4 is the cold-open preview of enlistment: the duo. Crowd
# counts are the deliberate extras the narration calls for.
# ---------------------------------------------------------------------------
MEMBERS_BEFORE_SPLIT = 5
MEMBERS_AFTER_SPLIT = 2
SPLIT_BEAT = 36

EXPECT_MEMBERS = {
    3: 2, 4: 2,                                   # cold-open previews (after the split)
    8: 5, 10: 5, 15: 5, 17: 5, 20: 5, 28: 5, 34: 5, 36: 5,
    37: 2, 38: 2, 39: 2, 40: 2, 41: 2, 44: 2, 53: 2, 56: 2, 57: 2, 61: 2,
}
EXPECT_CROWD = {8: 4, 21: 4, 27: 3, 29: 4, 41: 3, 48: 3, 58: 5, 63: 6}


def _colours_in(body):
    return [c for c in RESERVED_NAMES if c in body]


def _free_in(body):
    return [c for c in FREE.split(", ") if c in body]


def _clean(g, body):
    # The cast are identified by their dark jackets; their small trouser
    # colours are not what a ground could swallow, so they are not tested.
    body = body.replace(YUNHO, "").replace(CHANGMIN, "")
    return not any(c in body for c in CLASH.get(g, []))


def bgof(body, pos, prev):
    """Rotate through GROUNDS; skip a ground that clashes with what the scene
    draws or that repeats the previous frame's ground."""
    for k in range(len(GROUNDS)):
        g = GROUNDS[(pos + k) % len(GROUNDS)]
        if _clean(g, body) and g != prev:
            return g
    raise AssertionError(f"no clean ground for scene at pos {pos}")


GUARDS = {'res': RES, 'nocast': NOCAST, 'noobj': NOOBJ}


def compose(n, mode, body, pos, prev=None):
    bg = bgof(body, pos, prev)
    people = mode in ('res', 'nocast')
    art = "an" if bg[0] in "aeiou" else "a"
    lead = f"A plain scene on {art} {bg.upper()} background"
    lead += "." if people else " with no people in it at all."
    parts = [lead, body if body.endswith(('.', ')')) else body + "."]
    if people:
        parts.append(FIG)
    parts.append(SPARSE)
    parts.append(GUARDS[mode]())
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
