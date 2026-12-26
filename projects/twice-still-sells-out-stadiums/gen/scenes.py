# -*- coding: utf-8 -*-
"""The 71 scenes, one per non-branded cut in 03-chunks.json (phrase-driven,
cut on the audio, modelled on blackpink-four-stars / tvxq-three-restarts).
Beats 8 (channel intro) and 55 (mid-script like/subscribe call to action) are
branded and have no frame; beat 73, the comment question, keeps one per house
convention.

CAST: three members are tracked, each in her own reserved jacket colour -
Jihyo DEEP INDIGO, Jeongyeon SCARLET RED, Mina WARM OCHRE. The other six
members appear only as "the other members" in free colours (Chaeyoung is
named by a readable name card on beats 57 and 59, never by a colour). The
video's argument is that nine women stayed together, so the NINE-in-a-row
frames (1, 23, 33, 38, 62, 72) carry all nine.

NO ONE PROP CARRIES THE VIDEO. Props change scene to scene: a stadium, a news
monitor, a leaderboard, a cake, a vending machine, a scale, a ballot box, a
tin-can telephone, pencils, a recording booth, a revolving door, a map, a
rope, floating islands, a dinner table, album sleeves. gen_scenes.py audits
that no prop appears in more than three frames (a few structural ones more).

READABLE TEXT ([[incorporate-text-in-frames]]): beats that name a concrete
fact carry it as legible text on a varied object. Every word is whitelisted
per scene in WORDS_OVERRIDE; everything else gets NOWORDS.

Each entry: (n, mode, figures, body)
    mode    - 'res' (one or more tracked members present), 'nocast' (unnamed
              figures only), 'noobj' (no people)
    figures - TOTAL number of figures the body draws (members + others + crowd).
              Checked against EXPECT below, which is written from the
              narration and the real history, not read back from the bodies.
"""
from clauses import (FIG, NOWORDS, WORDS, SPARSE, FB, RES, NOCAST, NOOBJ,
                     RESERVED_NAMES, GROUNDS, CLASH, countphrase, MEMBER_ORDER, JACKET,
                     JIHYO, JEONGYEON, MINA, MEMBER, APART, NINE, OTHERS, OTHER,
                     STAGE, STADIUM, MIC, TROPHY)

BRANDED = (8, 55)


def CROWD(k, doing):
    w = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six"}[k]
    noun = "figure" if k == 1 else "figures"
    each = "in a free colour" if k == 1 else "each in a different free colour"
    return (f"exactly {w.upper()} small crowd {noun}, {each}, {doing} - "
            + countphrase(w))


def ALONE(m, doing):
    return "exactly ONE figure in the frame: " + MEMBER[m] + ", " + doing + " - " + countphrase("one")


SCENES = [

# ---- cold open: Tokyo National Stadium, the "harsh reality", the Billboard list ----
(1, 'res', 9, NINE("walking from the left of the frame toward the right along the lower part of the frame") +
    " Ahead of them at the right stands " + STADIUM + ", with a long soft cream banner across its front wall "
    "reading \"NATIONAL STADIUM\""),

(2, 'noobj', 0, STADIUM + ", filling the middle of the frame, its stands completely packed with tiny hot pink "
    "dots, with exactly THREE small hot pink flags on thin black poles standing in a row in front of it, and "
    "above it one small soft cream plaque reading \"80,000\""),

(3, 'noobj', 0, "one flat computer monitor on a small pale silver grey stand, its screen soft cream with a "
    "wobbly black outline, showing one large headline reading \"HARSH REALITY\" and below it one thin black "
    "line chart that slopes steeply downward from the upper left to the lower right"),

(4, 'noobj', 0, "one tall flat leaderboard standing in the centre of the frame, soft cream with a wobbly "
    "black outline, with exactly FIVE horizontal bars inside it stacked from top to bottom. One bar near the top "
    "is hot pink with the word \"TWICE\" written beside it; the other four bars are pale silver grey and carry "
    "no writing. Across the top of the board a small flat soft cream sign reads \"TOP TOURS\""),

(5, 'nocast', 5, CROWD(5, "standing in a loose row facing the viewer, each holding up one flat hot pink "
    "heart-shaped sign on a thin stick, arms raised")),

(6, 'noobj', 0, "one large flat round cake in the centre of the frame, light lavender with a wobbly black "
    "outline, topped with exactly TEN small flat hot pink candles in a ring, none of them lit, and a small flat "
    "soft cream plaque on the front of the cake reading \"10 YEARS\""),

(7, 'noobj', 0, "one large flat smartphone standing at the left of the frame, pale silver grey with a wobbly "
    "black outline and a soft cream screen showing one small hot pink play triangle. At the right of the frame "
    "stands one tall flat open doorway, light lavender with a wobbly black outline, with one small hot pink "
    "sign above it reading \"SOLD OUT\""),

# beat 8 is the channel intro - no frame

(9, 'noobj', 0, "exactly THREE flat tall cards standing in a row across the frame, each soft cream with a "
    "wobbly black outline and evenly spaced. The first card shows one large numeral \"1\" and a small hot pink "
    "chain link; the second card shows \"2\" and a small hot pink heart; the third card shows \"3\" and a small "
    "flat staircase of three steps, pale silver grey"),

(10, 'noobj', 0, "one flat chart board standing in the centre of the frame, soft cream with a wobbly black "
    "outline, with one thick hot pink line running across it that dips down to a deep low point in the middle and "
    "then climbs up to a peak higher than where it began, and one small flat dusty plum star sitting at the "
    "lowest point of the dip"),

(11, 'noobj', 0, "one tall flat signpost standing in the centre of the frame on a pale silver grey pole, "
    "with one single large flat arrow-shaped sign pointing to the right, hot pink with a wobbly black outline, "
    "and one small black numeral \"1\" on it"),

(12, 'nocast', 1, "exactly ONE small crowd figure standing at the left of the frame, a professor in a free-colour "
    "jacket, pointing at one large flat chalkboard standing at the right, soft cream with a wobbly black "
    "outline, covered in a dense grid of tiny black dots with one large number \"1,200\" written across the "
    "top - exactly ONE figure in the frame, " + countphrase("one")),

(13, 'noobj', 0, "exactly FIVE flat round discs in a single row across the middle of the frame, evenly spaced, "
    "each with a wobbly black outline: the first disc is hot pink and the other four are pale silver grey. "
    "Above the row floats one flat soft cream label reading \"1 IN 5\""),

(14, 'noobj', 0, "one flat sheet of paper lying in the centre of the frame, soft cream with a wobbly black "
    "outline, with rows of short thin grey lines on it and one large number \"7 YEARS\" at the top, and one "
    "flat black pen resting across its lower corner"),

(15, 'noobj', 0, "one long flat shelf in the centre of the frame, pale silver grey with a wobbly black "
    "outline, with exactly TWO small flat soft cream picture frames standing on it, well apart, the left one "
    "reading \"2NE1\" and the right one reading \"GFRIEND\", and between them one small flat pale silver grey "
    "hourglass"),

(16, 'noobj', 0, "one large flat wall calendar page pinned to the centre of the frame, light lavender with a "
    "wobbly black outline, its top edge reading \"JULY\" and below it \"2022\", and one square of its grid "
    "circled in thick hot pink"),

(17, 'noobj', 0, "one tall flat closed door in the centre of the frame, soft blush pink with a wobbly black "
    "outline and a small round black handle, with one small flat plain pale silver grey welcome mat on the "
    "floor in front of it, and nothing and no one anywhere near the door"),

(18, 'noobj', 0, "a flat grid of exactly NINE small square boxes, three rows of three, in the centre of the "
    "frame, each box soft cream with a wobbly black outline, and every one of the nine boxes ticked with one "
    "bold hot pink check mark"),

# ---- seven-year contract, the 2022 renewal ----------------------------------------------
(19, 'res', 1, ALONE("jihyo", "standing at the left of the frame, one hand raised to her chin, looking toward "
    "the right") + " At the right of the frame stands one flat signpost on a pale silver grey pole with two "
    "signs pointing in opposite directions, each soft cream with a wobbly black outline"),

(20, 'noobj', 0, "one large flat smartphone standing upright in the centre of the frame, pale silver grey "
    "with a wobbly black outline and a soft cream screen, and on the screen exactly NINE small round white "
    "mitten hands piled together in a neat stack; above the phone floats one large white speech bubble with "
    "a wobbly black outline reading \"TWICE FOREVER\""),

(21, 'noobj', 0, "one large flat pale silver grey padlock, closed, standing in the centre of the frame with "
    "a wobbly black outline, with one flat hot pink ribbon bow tied around its shackle"),

(22, 'noobj', 0, "one tall flat dusty plum heart standing in the centre of the frame, with one thin black "
    "crack running down the middle of it, and lying on its side on the floor beside it one small flat "
    "pale silver grey trophy cup, ignored"),

(23, 'res', 9, "one tall flat mountain peak with a wobbly black outline, light lavender, standing in the "
    "centre of the frame, and on its flat summit " + NINE("across the summit") + " At the very top of "
    "the frame floats one small hot pink pennant reading \"2019\""),

(24, 'res', 1, ALONE("mina", "standing at the far left of the frame beside the edge of one long flat empty "
    "stage, her shoulders low, looking away from the stage") + " The stage at the right is " + STAGE +
    ", with nobody on it"),

(25, 'noobj', 0, "one large flat round hot pink face mask with a wide smile painted on it in black, held up "
    "on a thin black stick in front of a plain flat soft cream stage curtain, the curtain with a wobbly black "
    "outline"),

(26, 'nocast', 4, CROWD(4, "standing close together in the centre of the frame facing the viewer, each "
    "with one hand pressed to their chest and looking worried")),

(27, 'noobj', 0, "one long flat winding path climbing a steep flat light lavender hill from the lower left "
    "of the frame toward the upper right, with one single large flat hot pink arrow pointing up along it"),

(28, 'res', 4, "one long flat dinner table seen from the front, dusty plum with a wobbly black outline, "
    "with one plain white plate set in front of each place. Seated behind the table, in a row, are " +
    JIHYO + ", and a clear arm's length apart from her " + JEONGYEON + ", and a clear arm's length apart "
    "from her " + MINA + "; at the head of the table, at the right end, sits " + CROWD(1, "a man, the "
    "company founder, in a free-colour jacket with short flat black hair, facing the others") + APART +
    " That is exactly FOUR figures in all: three women and one man, " + countphrase("four")),

(29, 'noobj', 0, "one flat open soft cream notebook lying in the centre of the frame, with a wobbly black "
    "outline and thin grey lines on its pages, with the words \"FEEL SPECIAL\" written across the top of "
    "the left page, and exactly FOUR small black music notes rising up out of the right page; one flat "
    "pale silver grey pencil rests beside it"),

(30, 'noobj', 0, "one flat light lavender wall in the background and, stuck to the centre of it, one large "
    "flat soft cream sticky note with a wobbly black outline reading \"YOU MATTER\", with one small hot "
    "pink star drawn beneath the words"),

(31, 'res', 1, ALONE("mina", "standing inside one small flat recording booth with soft cream walls and a "
    "wobbly black outline, singing into " + MIC) + " The booth has one small flat pale silver grey "
    "window"),

(32, 'noobj', 0, "one long flat shelf drawn as a plain dusty plum bar, with exactly SEVEN "
    "small flat " + TROPHY + " standing on it in a neat row, evenly spaced, count them carefully, seven "
    "cups, not six and not eight"),

(33, 'res', 9, STAGE + ", stretching across the frame, and on it " + NINE("on the stage, all with both "
    "arms raised cheerfully") + " Along the front of the stage runs one string of small flat hot pink "
    "bunting"),

(34, 'nocast', 1, "exactly ONE small crowd figure sitting on the floor in the centre of the frame, in a "
    "free-colour jacket, wearing one pair of large flat hot pink headphones, eyes closed, listening - "
    + countphrase("one") + " The floor around the figure is empty"),

(35, 'noobj', 0, "two flat soft cream tin cans, one at the left of the frame and one at the right, each "
    "with a wobbly black outline, joined by one long thin hot pink string stretched taut between them "
    "across the middle of the frame"),

(36, 'res', 1, ALONE("mina", "walking from the left onto one long flat stage, arms open, smiling") + " The "
    "stage is " + STAGE + ", and above it hangs one long flat hot pink banner reading \"WELCOME BACK\""),

(37, 'res', 1, ALONE("jeongyeon", "standing in the centre of the frame holding one flat soft cream "
    "U-shaped neck cushion in her hands") + " Beside her stand exactly TWO small flat hot pink pause "
    "signs, each made of two short thick vertical bars, one on either side of her"),

(38, 'res', 9, STAGE + ", stretching across the frame, and on it " + NINE("on the stage") + " Above the stage "
    "hangs one long flat soft cream banner reading \"LOS ANGELES\" and on the front of the stage the "
    "number \"2022\""),

(39, 'res', 1, STAGE + ", and on it " + JEONGYEON + ", standing alone holding a microphone, with one "
    "small white teardrop on her cheek - exactly ONE figure in the frame, " + countphrase("one") + " The "
    "rest of the stage is empty"),

(40, 'noobj', 0, "one single flat soft cream armchair standing alone in the centre of the frame, with a "
    "wobbly black outline and one small flat hot pink bow tied to its back, the floor all around it "
    "completely empty"),

(41, 'nocast', 3, CROWD(3, "standing in a row, each holding up one flat soft cream card with one big "
    "hot pink check mark on it")),

(42, 'noobj', 0, "exactly NINE flat pencils tied together into one tight bundle by one hot pink ribbon "
    "bow, standing upright in the centre of the frame, the nine pencils coloured alternately "
    "dusty plum and pale silver grey"),

(43, 'noobj', 0, "one tall flat wall height-chart standing in the centre of the frame, soft cream with "
    "a wobbly black outline and thin pale silver grey ruler marks down both sides, with exactly TWO hot "
    "pink pencil marks climbing up it side by side at the same height, the left one labelled \"FANS\" "
    "and the right one labelled \"TWICE\""),

(44, 'noobj', 0, "one flat revolving door, pale silver grey frame with wobbly black outlines, seen from "
    "above, with exactly TWO small flat posters inside its panels: one a plain hot pink poster and one a "
    "plain soft cream poster, and the soft cream poster is stuck fast so that the door will not turn"),

(45, 'nocast', 1, "exactly ONE small crowd figure standing at the right of the frame in a free-colour jacket, "
    "holding one flat soft cream ID badge on a lanyard that reads \"25\". At the left of the frame hangs "
    "one small flat picture frame on a thin pale silver grey nail, soft cream with a wobbly black outline, "
    "with the number \"15\" written inside it - exactly ONE figure in the frame, " + countphrase("one")),

(46, 'noobj', 0, "one flat open scrapbook lying in the centre of the frame, soft cream with a wobbly black "
    "outline, with exactly TEN small flat hot pink stickers scattered across its two pages and one flat "
    "ticket tucked into the centre fold, and the word \"MEMORIES\" written across the top"),

(47, 'noobj', 0, "a long flat winding road, soft cream with wobbly black edges, curling from the lower "
    "left of the frame to the upper right, with exactly TWO small flat signposts standing along it, pale "
    "silver grey, one at the beginning reading \"SCHOOL\" and one further along reading \"FIRST JOB\""),

(48, 'noobj', 0, "exactly TWO flat bar graphs standing side by side in the centre of the frame, each on "
    "its own small soft cream board with a wobbly black outline. The left graph has bars that climb higher "
    "and higher in hot pink and is labelled \"CONCERTS\"; the right graph has bars that stay flat and low "
    "in pale silver grey and is labelled \"CHARTS\""),

(49, 'noobj', 0, STADIUM + ", filling the middle of the frame, with one small flat hot pink pennant "
    "flying above it reading \"FIRST\" and below the stadium one small flat soft cream sign reading "
    "\"2022\""),

(50, 'noobj', 0, "one flat ticket booth at the left of the frame, pale silver grey with a wobbly black "
    "outline, with one soft cream sign above its window reading \"SOLD OUT\", and at the right of the "
    "frame, one tall flat soft cream sign on a post reading \"SOFI STADIUM\""),

(51, 'noobj', 0, "two flat soft cream tickets standing upright side by side in the centre of the "
    "frame, each with a wobbly black outline, the small left ticket showing the number \"22\" and the "
    "large right ticket showing the number \"35\", with one thick hot pink arrow curving from the left "
    "ticket up to the right ticket"),

(52, 'noobj', 0, "one flat smartphone standing in the centre of the frame, pale silver grey with a wobbly "
    "black outline and a soft cream screen showing one large hot pink heart, with exactly THREE small hot "
    "pink hearts floating up and away from its top edge"),

(53, 'noobj', 0, "one small flat trophy cup on a pedestal at the left of the frame, pale silver grey with "
    "a wobbly black outline, with one small soft cream plaque on the pedestal reading \"AMA\" and \"2026\", "
    "and at the right of the frame one flat soft cream ballot box with a wobbly black outline and the word "
    "\"VOTE\" on its front, with one hot pink slip of paper dropping into its slot"),

(54, 'noobj', 0, "one flat balance scale standing in the centre of the frame, pale silver grey with a wobbly "
    "black outline, tilted so that its left pan sits HIGH and light holding one small flat soft cream tag "
    "reading \"NEW\", and its right pan sits LOW and heavy holding one large flat hot pink heart reading "
    "\"LOVE\""),

# beat 55 is the mid-script like/subscribe call to action - no frame

(56, 'noobj', 0, "one thick hot pink rope pulled tight between two flat pale silver grey posts, one "
    "post at the left of the frame and one at the right, the rope stretched straight across the middle of "
    "the frame and strong, with nothing breaking it"),

(57, 'res', 3, "one tall flat office building at the left of the frame, pale silver grey with a wobbly "
    "black outline and one small soft cream sign above its entrance reading \"JYP\". Walking away from it toward "
    "the right, in a loose row a clear arm's length apart, are " + JEONGYEON + ", holding one small soft "
    "cream name card reading \"JEONGYEON\"; then " + OTHERS(1, "holding one small soft cream name card "
    "reading \"CHAEYOUNG\"") + "; and then " + JIHYO + ", holding one small soft cream name card reading "
    "\"JIHYO\"." + APART + " That is exactly THREE figures in all, " + countphrase("three")),

(58, 'noobj', 0, "one wide flat stage curtain, dusty plum with a wobbly black outline, completely closed "
    "across the frame, with one small flat soft cream sign hanging from its centre reading \"THE END\""),

(59, 'nocast', 1, OTHERS(1, "standing in the centre of the frame holding one small soft cream name card "
    "reading \"CHAEYOUNG\", with one large white speech bubble with a wobbly black outline above her "
    "reading \"AS ALWAYS\"") + " The rest of the frame is empty"),

(60, 'res', 1, ALONE("jihyo", "standing in the centre of the frame holding up one flat soft cream letter "
    "with a wobbly black outline, the letter reading \"21 YEARS\"") + " At her feet lies one small flat "
    "hot pink pen"),

(61, 'noobj', 0, "one large flat round hot pink island in the centre of the frame with the word \"TWICE\" "
    "written across it, surrounded by exactly NINE small flat round islands floating apart across the "
    "frame, coloured alternately dusty plum and pale silver grey, and every small island "
    "joined to the central island by one thin hot pink bridge"),

(62, 'res', 9, "exactly NINE figures standing in a tight circle in the centre of the frame, facing inward, "
    "each one's mitten hands joined with the figure on either side, all nine of them young women: second "
    "clockwise from the top " + JEONGYEON + "; at the very top of the circle " + JIHYO + "; second "
    "anticlockwise from the top " + MINA + "; and the other six places in the circle each hold one other "
    "member figure, " + OTHER + ", each in a different free colour - " + countphrase("nine") + " At the "
    "far right of the frame stands one small flat pale silver grey office building, far off and not "
    "touching the circle"),

(63, 'nocast', 4, "one large flat blackboard standing at the right of the frame, dusty plum with a wobbly "
    "black outline with the word \"LESSON\" written across the top. Facing it at the left, seated in a "
    "row on small flat soft cream chairs, are " + CROWD(4, "taking notes")),

(64, 'noobj', 0, "one tall flat vending machine standing in the centre of the frame, pale silver grey with "
    "a wobbly black outline, with a large soft cream window showing exactly SIX small flat soft cream boxes "
    "in two rows of three, and one label above the window reading \"YOUTH\""),

(65, 'noobj', 0, "one large flat round target standing in the centre of the frame, hot pink and soft "
    "cream rings with wobbly black outlines, with one thin black dart stuck in the middle of the "
    "bullseye, and one small flat soft cream flag on a thin pole beside it reading \"LASTING\""),

(66, 'noobj', 0, "exactly FOUR small flat buildings standing apart in a row across the lower part of the "
    "frame, coloured alternately dusty plum and pale silver grey, each with a wobbly black outline, and from the roof of each one a thin hot pink "
    "thread rising up to meet one long flat soft cream banner stretched across the top of the frame "
    "reading \"SHINEE\""),

(67, 'nocast', 5, CROWD(5, "standing in a row facing the viewer, all holding up together one long flat "
    "soft cream banner that stretches across in front of their chests and reads \"TOGETHER\"")),

(68, 'noobj', 0, "one flat island shape in the centre of the frame, light lavender with a wobbly black "
    "outline, with one flat hot pink map pin standing in its middle and one small soft cream label beside "
    "the pin reading \"TOKYO\""),

(69, 'nocast', 6, "one tall flat leaderboard standing at the left of the frame, soft cream with a wobbly "
    "black outline and rows of short thin grey lines on it, ignored. At the right of the frame stands one "
    "flat arch gate, pale silver grey with a wobbly black outline and a small soft cream sign on top "
    "reading \"ENTRANCE\". Walking past the leaderboard toward the gate, in a loose line, are " +
    CROWD(6, "walking toward the same gate")),

(70, 'noobj', 0, "one large flat television set standing in the centre of the frame, pale silver grey "
    "with a wobbly black outline and a soft cream screen, and on the screen exactly NINE small flat hot "
    "pink stars in three rows of three, with the number \"2015\" written across the top of the screen"),

(71, 'noobj', 0, "exactly TWO flat square album sleeves standing upright side by side in the centre of "
    "the frame with a clear gap between them, each with a wobbly black outline: the small left sleeve is "
    "soft blush pink and reads \"THE STORY BEGINS\"; the larger right sleeve is hot pink and reads \"THE "
    "STORY GOES ON\""),

(72, 'res', 9, "one very large flat wall of tiny hot pink dots filling the upper part of the frame like a "
    "packed stadium crowd, and in front of it " + STAGE + ", and on the stage " + NINE("on the stage") +
    " Above the crowd floats one small flat soft cream banner reading \"TWICE\""),

# ---- comment question (beat 73 keeps a frame) -------------------------------------------
(73, 'res', 3, "exactly THREE figures standing in a row across the lower half of the frame: on the left " +
    JIHYO + "; in the middle " + JEONGYEON + "; on the right " + MINA + " - " + countphrase("three") +
    " Above each figure floats one small white speech bubble with a wobbly black outline, and inside "
    "each bubble one small hot pink music note." + APART),
]

WORDS_OVERRIDE = {
    1: WORDS("NATIONAL STADIUM"),
    2: WORDS("80,000"),
    3: WORDS("HARSH REALITY"),
    4: WORDS("TWICE", "TOP TOURS"),
    6: WORDS("10 YEARS"),
    7: WORDS("SOLD OUT"),
    9: WORDS("1", "2", "3"),
    11: WORDS("1"),
    12: WORDS("1,200"),
    13: WORDS("1 IN 5"),
    14: WORDS("7 YEARS"),
    15: WORDS("2NE1", "GFRIEND"),
    16: WORDS("JULY", "2022"),
    20: WORDS("TWICE FOREVER"),
    23: WORDS("2019"),
    29: WORDS("FEEL SPECIAL"),
    30: WORDS("YOU MATTER"),
    36: WORDS("WELCOME BACK"),
    38: WORDS("LOS ANGELES", "2022"),
    43: WORDS("FANS", "TWICE"),
    45: WORDS("25", "15"),
    46: WORDS("MEMORIES"),
    47: WORDS("SCHOOL", "FIRST JOB"),
    48: WORDS("CONCERTS", "CHARTS"),
    49: WORDS("FIRST", "2022"),
    50: WORDS("SOLD OUT", "SOFI STADIUM"),
    51: WORDS("22", "35"),
    53: WORDS("AMA", "2026", "VOTE"),
    54: WORDS("NEW", "LOVE"),
    57: WORDS("JYP", "JEONGYEON", "CHAEYOUNG", "JIHYO"),
    58: WORDS("THE END"),
    59: WORDS("CHAEYOUNG", "AS ALWAYS"),
    60: WORDS("21 YEARS"),
    61: WORDS("TWICE"),
    63: WORDS("LESSON"),
    64: WORDS("YOUTH"),
    65: WORDS("LASTING"),
    66: WORDS("SHINEE"),
    67: WORDS("TOGETHER"),
    68: WORDS("TOKYO"),
    69: WORDS("ENTRANCE"),
    70: WORDS("2015"),
    71: WORDS("THE STORY BEGINS", "THE STORY GOES ON"),
    72: WORDS("TWICE"),
}

# ---------------------------------------------------------------------------
# EXPECT - written from the narration and the real history, NOT read back from
# SCENES ([[audit-cannot-read-its-own-table]]).
#   - NINE beats (the whole group on screen): 1 Tokyo walk-in, 23 the 2019 peak,
#     33 the cheerful era, 38 the 2022 LA opener ("first time ... all nine"),
#     62 "the nine of them were", 72 the closing stadium line. Each is the three
#     tracked members + six other members.
#   - Mina's own beats: 24 (2019 step-away), 31 (recorded Feel Special),
#     36 (returned). Jeongyeon's: 37 (surgery/breaks), 39 (cried in LA).
#     Jihyo's: 19 (the decision), 60 (21 years). Beat 28 is the founder's
#     dinner with the members: Jihyo, Jeongyeon, Mina + the founder (a crowd
#     figure). Beat 57: Jeongyeon, Chaeyoung and Jihyo leave JYP - Mina is NOT
#     among them, and Chaeyoung is an unreserved other member. Beat 59:
#     Chaeyoung alone. Beat 73: the three tracked members ask the question.
# Counts are the deliberate extras the narration calls for.
# ---------------------------------------------------------------------------
ALL3 = {"jihyo", "jeongyeon", "mina"}
EXPECT_MEMBERS = {
    1: ALL3, 23: ALL3, 33: ALL3, 38: ALL3, 62: ALL3, 72: ALL3,
    19: {"jihyo"}, 60: {"jihyo"},
    24: {"mina"}, 31: {"mina"}, 36: {"mina"},
    37: {"jeongyeon"}, 39: {"jeongyeon"},
    28: ALL3,
    57: {"jeongyeon", "jihyo"},
    73: ALL3,
}
# other members (unreserved TWICE members) and unnamed crowd figures
EXPECT_OTHERS = {1: 6, 23: 6, 33: 6, 38: 6, 62: 6, 72: 6, 57: 1, 59: 1}
EXPECT_CROWD = {5: 5, 12: 1, 26: 4, 28: 1, 34: 1, 41: 3, 45: 1, 63: 4, 67: 5, 69: 6}
# the six nine-in-a-row beats, stated independently
NINE_BEATS = (1, 23, 33, 38, 62, 72)
# beats that tell the Mina-absent story: she is the one who is NOT drawn
MINA_NOT_DRAWN = (19, 37, 39, 57, 60)

def present_in(body):
    return [m for m in MEMBER_ORDER if JACKET[m] in body]


def _strip_members(body):
    for d in (JIHYO, JEONGYEON, MINA):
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
