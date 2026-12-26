# -*- coding: utf-8 -*-
"""The 71 scenes, one per non-branded cut in 03-chunks.json (phrase-driven,
cut on the audio; per tvxq-three-restarts / exo-survived-everything). Beat 14
(the channel intro, "Welcome to Kpop All Day...") is branded and has no frame.
This draft has no like/subscribe sign-off, so the closing beat (72) keeps a
frame.

CAST: Woozi (DEEP INDIGO), Hoshi (GRASS GREEN), S.Coups (SCARLET RED). The
other ten members are counted, never individually distinguished. A full
group is always the three teams, 4 + 5 + 4 (clauses.TEAMS); the touring nine
are 5 + 4 (clauses.NINE).

NO ONE PROP CARRIES THE VIDEO ([[imagery-colourful-not-drab]], the KP-108
candelabrum lesson). Props change scene to scene; the deliberate callbacks
are each used two or three times (the 7 numeral, the storm cloud, the block
tower, the brick house, the puzzle, the pyramid stage, the light bulb, the
contract sheet, the question mark). gen_scenes.py fails any prop in more than
three frames.

READABLE TEXT ([[incorporate-text-in-frames]]): beats naming a concrete fact
carry it as legible text on a varied object (calendar, chalkboard, banner,
signpost, ticket, newspaper, stamp, chair back, doormat, sticky label). Every
word is whitelisted per scene in WORDS_OVERRIDE; everything else is NOWORDS.

Each entry: (n, mode, cast, figures, body)
    mode    - 'res' (a tracked member present), 'nocast' (unnamed figures
              only), 'noobj' (no people)
    cast    - which tracked members are in the frame: W Woozi, H Hoshi,
              S S.Coups
    figures - TOTAL figures the body draws. Checked against EXPECT below,
              which is written from the history, not read from the bodies.
"""
from clauses import (FIG, FREE, NOWORDS, WORDS, SPARSE, FB, RES, NOCAST, NOOBJ,
                     GROUNDS, CLASH, countphrase, NUMWORD,
                     WOOZI, HOSHI, SCOUPS, TEAMS, NINE, DUO, CONTRACT, KHAKI_CAP,
                     QMARK, SEVEN, STORM, TOWER, PYRAMID, HOUSE)

BRANDED = (14,)

STAGE = ("a low flat wide stage platform, golden amber with a wobbly black outline, standing on one "
         "straight black ground line")


def CROWD(k, doing):
    w = NUMWORD[k]
    return (f"exactly {w.upper()} figures, each a young man with short flat solid black hair in a "
            f"different free colour, {doing} - " + countphrase(w))


SCENES = [

# ---- cold open ----------------------------------------------------------
(1, 'res', 'WHS', 13, TEAMS("under one long flat bright marigold banner hung across the top of the "
    "frame on two thin posts, the banner reading \"SEVENTEEN\"")),

(2, 'noobj', '', 0, "one single flat round pie, golden amber with a wobbly black outline, sitting on a "
    "small round rose pink plate in the centre of the frame, cut into very many thin slices, with one "
    "tiny thin sliver lifted out of it on a small flat cake server"),

(3, 'nocast', '', 5, "four thick black corner brackets marking out a wide camera viewfinder in the "
    "middle of the frame. Inside it, " + CROWD(5, "standing on one ground line") + " Four of them stand "
    "close together in the centre under one soft round spotlight circle; the fifth stands alone at the "
    "far right, right up against the right-hand bracket, half outside the bright circle"),

(4, 'nocast', '', 1, CROWD(1, "seen from behind, walking away from the viewer toward one plain open "
    "doorway in a flat soft lilac wall on the right") + " A small flat tangerine orange sign above the "
    "doorway reads \"EXIT\""),

(5, 'noobj', '', 0, "one single flat hourglass standing upright in the centre of the frame, its frame "
    "dusty plum with wobbly black outlines and its sand bright marigold, most of the sand already run "
    "into the bottom half. A small flat rose pink tag hangs from it on a string, reading \"7 YEARS\""),

(6, 'noobj', '', 0, SEVEN + ", standing alone in the centre of the frame, with " + STORM +
    " hovering just above it, the rain falling onto the 7"),

(7, 'noobj', '', 0, SEVEN + ", lying on its side in the centre of the frame, snapped cleanly into two "
    "separate pieces with a small gap between them. Above it hangs one small flat tangerine orange "
    "banner on a string, reading \"2021\""),

(8, 'noobj', '', 0, CONTRACT + ", a black signature scribble at its bottom and a small flat golden "
    "amber pen resting beside it. Next to the paper on the desk sits one small rolled flat khaki sand military duffel bag. A small flat "
    "rose pink sticky note stuck to the desk's front edge reads \"2026\""),

(9, 'noobj', '', 0, TOWER + ", very tall and slightly wobbly, standing on one ground line in the left "
    "half of the frame, and beside it on the right, " + QMARK),

(10, 'nocast', '', 3, CROWD(3, "spread out across the frame with wide gaps between them, each busy at "
    "a different job") + " On the left one sits at a small flat soft lilac keyboard with black music "
    "notes floating up from it; in the middle one is caught mid-dance, one arm raised and one knee "
    "lifted; on the right one stands writing in a small open notebook with a pencil"),

(11, 'nocast', '', 3, "the half-built walls of " + HOUSE + ", only half its height so far and with no "
    "roof yet. " + CROWD(3, "standing around it, each one lifting one more block into place")),

(12, 'res', 'WH', 2, DUO("standing on one ground line", "sitting at a small flat soft lilac keyboard",
    "mid-dance with one arm raised") + " Between them, in the empty gap, stands " + QMARK),

(13, 'noobj', '', 0, "one single flat wall calendar hanging on a small nail, its page rose pink with a "
    "wobbly black outline and a grid of plain empty squares, the top of the page reading "
    "\"SEPTEMBER 2025\""),

# 14 - branded (channel intro), no frame

# ---- the easy explanation ------------------------------------------------
(15, 'noobj', '', 0, "three small flat picture frames hanging in a row on a plain wall, each frame "
    "golden amber with a wobbly black outline. The first holds a flat rose pink heart, the second holds "
    "two small flat soft lilac paper tickets, the third holds one flat tangerine orange dance sneaker. "
    "Under the frames, small labels read \"FRIENDS\", \"FANS\" and \"DANCE\" in that order"),

(16, 'noobj', '', 0, "a row of exactly SIX small flat coat hooks on one long flat dusty plum rail. "
    "Three of the hooks each hold one small hanging jacket, one golden amber, one rose pink and one "
    "soft lilac; the other three hooks hang completely empty"),

(17, 'noobj', '', 0, "one straight flat starting line painted across a short stretch of tangerine "
    "orange running track, with one small flat bright marigold flag on a thin pole planted at the end "
    "of the line, the flag reading \"DAY 1\""),

# ---- where they started --------------------------------------------------
(18, 'noobj', '', 0, "one short neat stack of flat CD cases, each a different free colour, sitting at "
    "the left of a tiny flat golden amber stage, with a small flat white tag tied to the stack reading "
    "\"1,600\" and a small flat rose pink sign at the edge of the stage reading \"2015\""),

(19, 'noobj', '', 0, "one single flat sheet of music paper standing on a thin flat dusty plum music "
    "stand, with black hand-drawn notes across its lines and one small flat bright marigold pencil "
    "resting on the stand's ledge"),

(20, 'res', 'WH', 2, DUO("on one ground line", "sitting at a small flat golden amber desk beside a "
    "neat stack of exactly FIVE flat CD cases in different free colours",
    "mid-dance with both arms out, standing beside a small flat rose pink sign on a post reading "
    "\"ADORE U\"")),

(21, 'nocast', '', 1, CROWD(1, "a staff member holding a small flat golden amber clipboard, peeking "
    "around the edge of a plain open soft lilac door on the left of the frame") + " One large flat "
    "bright marigold exclamation mark floats above the figure's head"),

(22, 'noobj', '', 0, "one single flat jigsaw puzzle piece, bright marigold with a wobbly black "
    "outline, lying beside the empty outline of " + "a flat jigsaw puzzle" + " frame drawn in rose "
    "pink, the frame almost completely empty"),

# ---- the three teams -----------------------------------------------------
(23, 'res', 'WHS', 13, TEAMS("standing on a long flat stage floor") + " Above each group hangs one "
    "small flat sign on a string: above the left group \"HIP-HOP\", above the middle group \"VOCAL\", "
    "above the right group \"PERFORMANCE\""),

(24, 'res', 'WHS', 3, "exactly THREE figures in a row, each standing on top of his own short flat "
    "podium block, with wide gaps between the blocks - " + countphrase("three") + " On the LEFT, on a "
    "soft lilac block, " + WOOZI + ". In the MIDDLE, on a taller rose pink block, " + SCOUPS + ", with "
    "a small flat golden amber crown on his head. On the RIGHT, on a tangerine orange block, " + HOSHI),

(25, 'noobj', '', 0, "one wide flat black chalkboard on a simple golden amber easel, with one line "
    "written across it in big white chalk characters: \"13 + 3 + 1 = 17\""),

(26, 'noobj', '', 0, "three small flat round tables spread across the frame with wide gaps between "
    "them, the first soft lilac, the second rose pink, the third tangerine orange, each with a few "
    "small flat stools tucked around it, all of them empty"),

(27, 'nocast', '', 4, "one small flat round rose pink table in the centre of the frame. " +
    CROWD(4, "sitting around it and leaning in together, every one of them pointing at the same "
    "single flat white sheet of paper lying in the middle of the table")),

(28, 'noobj', '', 0, "one open flat notebook with soft lilac covers lying on the left, its page "
    "headed \"VERSE 1\" over rows of black scribbled lines, and on the right a pair of flat tangerine "
    "orange sneakers standing on the floor with a dashed black line of little footprints looping "
    "around them"),

(29, 'res', 'WH', 2, DUO("on one ground line", "sitting at a small flat soft lilac keyboard, with "
    "small black music notes floating up from it", "standing with one hand raised to his forehead, "
    "and above his head one large white thought bubble that holds a tiny flat drawing of an empty "
    "golden amber stage")),

(30, 'noobj', '', 0, "one single flat light bulb hanging from a short black cord in the centre of "
    "the frame, glowing bright marigold, with short straight lines radiating from it"),

(31, 'noobj', '', 0, "one single flat sheet of lyric paper pinned to a plain flat rose pink wall, "
    "covered in black hand-written lines, with a big hand-lettered heading at its top reading "
    "\"MY VERSE\""),

(32, 'noobj', '', 0, "a flat jigsaw puzzle, completely finished, every piece golden amber except "
    "one single piece in the middle that is rose pink, fitting its gap exactly"),

(33, 'noobj', '', 0, "one single flat clipboard, tangerine orange with a wobbly black outline, "
    "holding a white sheet with one single empty square tick box on it and nothing else"),

# ---- did it work ---------------------------------------------------------
(34, 'noobj', '', 0, CONTRACT + ", covered from top to bottom with a long column of short black "
    "signature scribbles, one under another. A small flat golden amber tag clipped to its corner reads "
    "\"JULY 2021\""),

(35, 'noobj', '', 0, "one long flat soft lilac banner stretched across the frame between two thin "
    "posts, covered in small round mitten-shaped handprints in golden amber, rose pink, tangerine "
    "orange, bright marigold and dusty plum, all the same size, pressed side by side"),

(36, 'noobj', '', 0, "one long flat timeline bar running across the frame, divided into seven equal "
    "segments. The first six segments are filled golden amber; a small flat bright marigold flag "
    "stands on the end of the sixth segment with a label reading \"YEAR 6\"; the seventh segment is "
    "empty, marked \"7\", with " + STORM + " hovering over it"),

(37, 'noobj', '', 0, "one big flat arrow, bright marigold with a wobbly black outline, shooting up "
    "steeply from the lower left of the frame to the upper right, with a few small flat rose pink "
    "stars scattered around its tip"),

(38, 'noobj', '', 0, "one very tall neat stack of flat album cases, each a different free colour, "
    "standing on the left, with a small flat golden amber sign leaning against it reading \"FML\" and "
    "a big flat rose pink tag hanging beside it reading \"6,000,000+\""),

(39, 'noobj', '', 0, "a flat finish-line tape, tangerine orange, snapped in the middle with its two "
    "loose ends fluttering from two short posts, and one small flat soft lilac sign on the ground in "
    "front of it reading \"FIRST WEEK\""),

(40, 'noobj', '', 0, PYRAMID + ", standing in the centre of the frame, lit by two soft round "
    "spotlight circles, with one long flat bright marigold banner across its front reading "
    "\"GLASTONBURY\" and a small flat rose pink sign at its base reading \"2024\""),

(41, 'noobj', '', 0, "on the far left, one short stack of flat CD cases with a small white tag "
    "reading \"1,600\"; on the far right, " + PYRAMID + "; between them one long dashed black arrow "
    "running from the small stack up to the stage"),

(42, 'res', 'WH', 2, DUO("on one ground line", "holding up the left end of one long flat bright "
    "marigold banner high above his head with both arms", "holding up the right end of the same banner "
    "high above his head with both arms") + " The banner stretches between them and reads "
    "\"SEVENTEEN\""),

(43, 'noobj', '', 0, "a flat empty stage floor, golden amber, with two soft round spotlight circles "
    "shining down on it side by side, both circles completely empty"),

# ---- both of them gone ---------------------------------------------------
(44, 'res', 'WHS', 13, "exactly THIRTEEN figures in total - " + countphrase("thirteen") + " At the "
    "far LEFT, apart from everyone, " + SCOUPS + ", sitting on a small flat soft lilac bench with one "
    "leg stretched out straight in a white knee brace and two crutches leaning against the bench. To "
    "his right, " + STAGE + ", with exactly TWELVE figures performing on it in three separate small "
    "groups with clear gaps between them - " + countphrase("twelve") + " The first is a group of "
    "exactly THREE figures: three young men with short flat solid black hair in a golden amber jacket, "
    "a soft lilac jacket and a tangerine orange jacket. The second is a group of exactly FIVE figures: "
    + WOOZI + ", and four more young men with short flat solid black hair in a rose pink jacket, a "
    "bright marigold jacket, a dusty plum jacket and a golden amber jacket. The third is a group of "
    "exactly FOUR figures: " + HOSHI + ", and three more young men with short flat solid black hair in "
    "a tangerine orange jacket, a rose pink jacket and a soft lilac jacket"),

(45, 'noobj', '', 0, "a pair of flat khaki sand army boots standing side by side on the floor next to "
    "one rolled flat khaki sand duffel bag, the two not touching, alone in the centre of the frame"),

(46, 'nocast', '', 2, "one plain flat tangerine orange gate standing at the right of the frame. " +
    CROWD(2, "each wearing " + KHAKI_CAP + " and seen from behind walking toward the gate; one is "
    "already at the gate, the other is far behind him near the left of the frame") + " A small sign "
    "on a post beside the first reads \"SEPT 2024\" and a small sign on a post beside the second reads "
    "\"APR 2025\""),

(47, 'res', 'WH', 2, "one large flat wall calendar page, rose pink, hanging behind them, its top "
    "reading \"SEPTEMBER\", with just two of its squares circled in black: one reading \"15\" and the "
    "one right after it reading \"16\". " + DUO("standing in front of the calendar", "wearing " +
    KHAKI_CAP + " and standing under the square marked 15", "wearing " + KHAKI_CAP + " and standing "
    "under the square marked 16")),

(48, 'noobj', '', 0, "on the left, one small flat soft lilac keyboard on a stand with an empty "
    "stool in front of it; on the right, a pair of flat tangerine orange dance sneakers standing on "
    "an empty patch of golden amber practice floor; nobody anywhere"),

(49, 'noobj', '', 0, "two flat folding director's chairs standing side by side and both empty, the "
    "first rose pink and the second soft lilac, the back of the first reading \"PRODUCER\" and the "
    "back of the second reading \"CHOREOGRAPHER\""),

(50, 'noobj', '', 0, "one flat poster pasted on a plain wall, bright marigold with a wobbly black "
    "outline, reading \"WORLD TOUR\" across its top over a simple drawing of a small globe, and one "
    "small " + QMARK.replace("one large", "one") + " drawn beside the poster"),

(51, 'noobj', '', 0, "a flat empty stage floor, golden amber, with a row of exactly NINE small "
    "microphones on thin black stands standing across it, evenly spaced, and nobody there"),

# ---- they kept going -----------------------------------------------------
(52, 'res', 'S', 9, NINE("on " + STAGE + ", each holding a small microphone")),

(53, 'noobj', '', 0, "one long flat winding road, golden amber, running from the left of the frame "
    "to the right, with four flat signposts standing along it, evenly spaced, each sign a different "
    "free colour, reading in order from left to right \"HONG KONG\", \"SINGAPORE\", \"BANGKOK\" and "
    "\"BULACAN\""),

(54, 'noobj', '', 0, "one flat oval open-air stadium seen from the side, soft lilac with a wobbly "
    "black outline, with one flat bright marigold banner across its front reading \"INCHEON\", and in "
    "the foreground one small flat rose pink ticket reading \"APRIL 5\""),

(55, 'res', 'S', 1, "exactly ONE figure: " + SCOUPS + ", standing alone in the middle of " + STAGE +
    ", holding a small microphone up to his mouth, inside one soft round spotlight circle - " +
    countphrase("one")),

(56, 'noobj', '', 0, "one flat rubber stamp with a dusty plum handle, lifted just above a small flat "
    "golden amber card, and on the card the fresh stamped mark it has just left, reading "
    "\"RENEWED\""),

(57, 'res', 'S', 9, "one long flat rowing boat, tangerine orange with a wobbly black outline, "
    "floating on a flat soft lilac sea. In it, " + NINE("sitting on its benches, each holding an oar") +
    " At the very back of the boat are four more benches with no one on them, and on each of those "
    "four empty benches sits " + KHAKI_CAP),

(58, 'noobj', '', 0, "one flat cork notice board, golden amber with a wobbly black outline, with "
    "one single white notice pinned to its centre by a rose pink pin, the notice headed "
    "\"OFFICIAL\" over a few black lines, and a small tag at its corner reading \"JULY 2026\""),

(59, 'noobj', '', 0, "one flat folded newspaper lying open, its paper white with a wobbly black "
    "outline, the masthead across the top reading \"THE KOREA HERALD\" and one big headline beneath "
    "it reading \"TOGETHER, TWICE\", with plain black lines for the text underneath"),

(60, 'noobj', '', 0, "a flat calm soft lilac sea under one big flat bright marigold sun, with one "
    "small flat rose pink sailboat floating on perfectly still water"),

(61, 'noobj', '', 0, CONTRACT + ", with a fresh black signature scribble at its bottom. On the "
    "floor beside the desk stand an empty stool in front of a small soft lilac keyboard and an empty "
    "pair of tangerine orange dance sneakers"),

(62, 'nocast', '', 5, CROWD(5, "each wearing " + KHAKI_CAP + ", walking in a single line one behind "
    "another toward one plain flat bright marigold gate on the right of the frame, seen from the "
    "side")),

(63, 'noobj', '', 0, "a row of exactly SEVEN small flat coat pegs on a long flat rose pink rail, "
    "and on every one of the seven pegs hangs " + KHAKI_CAP + ". A small flat tangerine orange sign "
    "above the rail reads \"7 OF 13\""),

(64, 'noobj', '', 0, TOWER + ", very tall and perfectly straight, standing firm on one ground line "
    "in the centre of the frame"),

# ---- why they are great --------------------------------------------------
(65, 'noobj', '', 0, "one big flat five-pointed star, bright marigold with a wobbly black outline, "
    "standing alone in the centre of the frame"),

(66, 'noobj', '', 0, "one thick flat rope running across the frame, made of many thin strands in "
    "golden amber, rose pink, soft lilac, tangerine orange and dusty plum, all twisted together into "
    "one strong cord"),

(67, 'noobj', '', 0, "a row of exactly FIVE flat light bulbs hanging from short black cords across "
    "the top of the frame, every one of them lit and glowing, each in a different colour: golden amber, "
    "rose pink, soft lilac, tangerine orange and bright marigold"),

(68, 'nocast', '', 3, "the finished " + HOUSE.replace("one small", "small") + ", standing complete. "
    + CROWD(3, "sitting side by side on its front step")),

(69, 'noobj', '', 0, "one flat wooden-looking table, golden amber with a wobbly black outline, held "
    "up by four legs: two of them very thick and two of them very thin, the tabletop still level"),

(70, 'noobj', '', 0, "one plain flat front door standing open, rose pink with a wobbly black "
    "outline, with a flat golden amber doormat in front of it reading \"WELCOME HOME\""),

(71, 'noobj', '', 0, "one tiny flat golden amber stage with a few small flat empty folding chairs in "
    "front of it, and one small flat soft lilac paper ticket in the foreground reading \"30 SEATS\""),

(72, 'res', 'WHS', 13, TEAMS("standing together in front of " + HOUSE.replace("one small", "one "
    "large") + ", every figure in each group with an arm around the next one's shoulders")),
]

WORDS_OVERRIDE = {
    1: WORDS("SEVENTEEN"),
    4: WORDS("EXIT"),
    5: WORDS("7 YEARS"),
    6: WORDS("7"),
    7: WORDS("7", "2021"),
    8: WORDS("2026"),
    13: WORDS("SEPTEMBER 2025"),
    15: WORDS("FRIENDS", "FANS", "DANCE"),
    17: WORDS("DAY 1"),
    18: WORDS("1,600", "2015"),
    20: WORDS("ADORE U"),
    23: WORDS("HIP-HOP", "VOCAL", "PERFORMANCE"),
    25: WORDS("13 + 3 + 1 = 17"),
    28: WORDS("VERSE 1"),
    31: WORDS("MY VERSE"),
    34: WORDS("JULY 2021"),
    36: WORDS("YEAR 6", "7"),
    38: WORDS("FML", "6,000,000+"),
    39: WORDS("FIRST WEEK"),
    40: WORDS("GLASTONBURY", "2024"),
    41: WORDS("1,600"),
    42: WORDS("SEVENTEEN"),
    46: WORDS("SEPT 2024", "APR 2025"),
    47: WORDS("SEPTEMBER", "15", "16"),
    49: WORDS("PRODUCER", "CHOREOGRAPHER"),
    50: WORDS("WORLD TOUR"),
    53: WORDS("HONG KONG", "SINGAPORE", "BANGKOK", "BULACAN"),
    54: WORDS("INCHEON", "APRIL 5"),
    56: WORDS("RENEWED"),
    58: WORDS("OFFICIAL", "JULY 2026"),
    59: WORDS("THE KOREA HERALD", "TOGETHER, TWICE"),
    63: WORDS("7 OF 13"),
    70: WORDS("WELCOME HOME"),
    71: WORDS("30 SEATS"),
}
# ---------------------------------------------------------------------------
# EXPECT - written from the real history and the narration, NOT read back
# from SCENES ([[audit-cannot-read-its-own-table]]).
#
# Who is in which frame:
#   Woozi + Hoshi: the hook (1), "the two who make the most" (12), the debut
#     credits (20), the teams (23, 24), how a big song gets made (29), "leaned
#     on two people" (42), the 2023 injury frame - they were still performing
#     (44), the enlistment one day apart (47), the closing group (72).
#     From beat 48 on they are serving and are NOT drawn, until 72.
#   S.Coups: hook (1), teams (23, 24), injured in Aug 2023 (44), leads the
#     nine-member tour (52, 57), the announcement (55), closing group (72).
#
# Members on screen: thirteen in a full-group frame (2015-2024: 1, 23, 72;
# 44 is the August 2023 injury - twelve perform, S.Coups watches = 13).
# Nine on the 2025-26 tour (Jeonghan, Wonwoo, Woozi, Hoshi serving): 52, 57.
# Unnamed figures (CROWD) are members or staff never singled out.
# ---------------------------------------------------------------------------
EXPECT_CAST = {
    'W': {1, 12, 20, 23, 24, 29, 42, 44, 47, 72},
    'H': {1, 12, 20, 23, 24, 29, 42, 44, 47, 72},
    'S': {1, 23, 24, 44, 52, 55, 57, 72},
}
EXPECT_MEMBERS = {1: 13, 12: 2, 20: 2, 23: 13, 24: 3, 29: 2, 42: 2, 44: 13, 47: 2,
                  52: 9, 55: 1, 57: 9, 72: 13}
EXPECT_CROWD = {3: 5, 4: 1, 10: 3, 11: 3, 21: 1, 27: 4, 46: 2, 62: 5, 68: 3}
# Full-group frames (count >= ten) and how they split. Each list is the pinned
# sub-groups; a solo is a named figure standing outside every group.
EXPECT_SPLIT = {1: ([4, 5, 4], 0), 23: ([4, 5, 4], 0), 72: ([4, 5, 4], 0),
                44: ([3, 5, 4], 1)}
TOUR_NINE = (52, 57)            # 5 + 4, S.Coups in the front row
SERVING_FROM = 48               # Woozi and Hoshi enlisted Sept 15/16 2025 (beat 47)


def _clean(g, body):
    # The cast are identified by their reserved jackets; their small trouser
    # colours are not what a ground could swallow, so they are not tested.
    for who in (WOOZI, HOSHI, SCOUPS):
        body = body.replace(who, "")
    return not any(c in body for c in CLASH.get(g, []))


def bgof(body, pos, prev):
    """Rotate through GROUNDS; skip a ground that clashes with what the scene
    draws or that repeats the previous frame's ground."""
    for k in range(len(GROUNDS)):
        g = GROUNDS[(pos + k) % len(GROUNDS)]
        if _clean(g, body) and g != prev:
            return g
    raise AssertionError(f"no clean ground for scene at pos {pos}")


def guard(mode, cast):
    if mode == 'res':
        return RES(cast)
    return NOCAST() if mode == 'nocast' else NOOBJ()


def compose(n, mode, cast, body, pos, prev=None):
    bg = bgof(body, pos, prev)
    people = mode in ('res', 'nocast')
    art = "an" if bg[0] in "aeiou" else "a"
    lead = f"A plain scene on {art} {bg.upper()} background"
    lead += "." if people else " with no people in it at all."
    parts = [lead, body if body.endswith(('.', ')')) else body + "."]
    if people:
        parts.append(FIG)
    parts.append(SPARSE)
    parts.append(guard(mode, cast))
    parts.append(FB(bg))
    parts.append(WORDS_OVERRIDE.get(n, NOWORDS))
    return bg, " ".join(" ".join(parts).split())


BUILT = []
_prev = None
for _pos, (_n, _mode, _cast, _figs, _body) in enumerate(SCENES):
    _bg, _text = compose(_n, _mode, _cast, _body, _pos, _prev)
    BUILT.append((_n, _mode, _cast, _figs, _body, _bg, _text))
    _prev = _bg

# bin/check_frames.py reads scenes.S as (n, text).
S = [(n, text) for n, mode, cast, figs, body, bg, text in BUILT]
