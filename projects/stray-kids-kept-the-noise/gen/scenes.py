# -*- coding: utf-8 -*-
"""The 56 scenes, one per cut point in 03-cuts.txt (phrase-driven, measured
timestamps - matching exo-survived-everything, lee-soo-man-return and
newjeans-optional-floor). Beats 7 (channel intro) and 57 (like/subscribe
sign-off) are branded spans with no frame; they stay in the cut list so later
timestamps stay true. Beat 58, the comment question, gets a frame.

VISUAL VOCABULARY - deliberately varied, no single prop carries the video (the
user rejected a set where one motif filled most frames). Recurring at most a
few times each: the volume knob (6 low, 27 max, 49 low-and-max), the
loudspeaker (20, 39, 41, 46, 51, 55), music notes as the "they write it
themselves" marker. Everything else appears once.

READABLE TEXT ([[incorporate-text-in-frames]]): wherever a beat names a
concrete fact, a different object carries it - a burst ("NOISE"), a podium
("No. 1"), a map label ("AUSTRALIA"), a building sign ("JYP"), a calendar
("7 YEARS", "AUGUST 2026", "2027"), a laptop screen ("3RACHA"), a clipboard
("MEMBERS"), a banner ("STRAY KIDS", "9 OR NONE", "KINGDOM"), a menu card and
a star plaque ("GOD'S MENU"), a scoreboard ("0"), a view counter, an album
cover ("NOEASY", "THIS & THAT"), a record plaque ("1,000,000"), a stopwatch
("0:02"), a chart tag ("2022"), a medal board ("9 IN A ROW"). Every word is
pinned with WORDS(); every other frame carries NOWORDS.

THE CAST (see clauses.py): DEEP INDIGO = Bang Chan, SCARLET RED = Changbin,
GRASS GREEN = Han - the three who write the songs, followed across the story.
No real name ever reaches a prompt.

HEADCOUNT: Stray Kids were nine at debut (2018) and eight after Woojin left
(2019). Lee Know enlists first (2027). The EXPECTED headcount for every beat
that draws the group is written out in GROUP_SIZE below, from those facts,
independently of the scene bodies - gen_scenes.py checks each body against it.
"""
from clauses import (FIG, FREE, NOWORDS, WORDS, SPARSE, FB, RES, NOCAST, NOOBJ,
                     RESERVED_NAMES, GROUNDS, CLASH, countphrase, COUNTROW,
                     BC, CB, HAN, TRIO, TRIO_ONLY)

BRANDED = (7, 57)

QMARK = ("one large flat black question mark, drawn with a thick wobbly hand-drawn outline and "
         "filled SOFT PEACH")
NOTES = "a few small black music notes floating up into the air"
SPEAKER = ("one small flat loudspeaker box, SOFT LILAC with wobbly black outlines, with one round "
           "speaker cone in its face")
LETTERS = "large flat black hand-lettered capital letters"

# Each entry: (n, mode, body, words). mode is 'res' (draws a cast colour),
# 'nocast' (figures, none of them cast) or 'noobj' (no figures).
# words is None for NOWORDS, else the tuple of exact strings allowed.
SCENES = [

(1, 'nocast', "On the left, exactly THREE small figures stand in a loose group, each pressing both "
    "mitten hands flat over its ears and leaning away - count them carefully, three figures, not two "
    "and not four. On the right, one large flat jagged starburst shape, WARM BUTTERSCOTCH with wobbly "
    "black outlines, with one word written across its middle in " + LETTERS + ".",
    ("NOISE",)),

(2, 'noobj', "One single flat three-step winner's podium, WARM BROWN with wobbly black outlines, "
    "standing in the centre of the frame. On its tall middle step stands one small flat square album "
    "shape, SOFT LILAC with wobbly black outlines, and the front face of that middle step is painted "
    "with " + LETTERS + ".",
    ("No. 1",)),

(3, 'nocast', "At the bottom left, exactly EIGHT small figures stand in a short row at the foot of one "
    "very tall flat staircase, SOFT LILAC with wobbly black outlines, that climbs steeply toward the "
    "top right corner of the frame - " + countphrase("eight") + " Near the top step floats " + QMARK
    + ".",
    None),

(4, 'res', TRIO_ONLY + ". The three sit side by side at one long flat desk, WARM BROWN with wobbly "
    "black outlines, each wearing a pair of big round headphones, each with one small flat laptop open "
    "in front of him, with " + NOTES + " above the desk.",
    None),

(5, 'noobj', "One single flat wooden signpost, WARM BROWN with wobbly black outlines, standing at the "
    "point where one plain path splits into two paths. Two flat arrow-shaped signs, SOFT PEACH with "
    "wobbly black outlines, point in opposite directions along the two paths, each carrying one short "
    "phrase in " + LETTERS + ': one sign says "CHANGE IT" and the other says "KEEP IT".',
    ("CHANGE IT", "KEEP IT")),

(6, 'noobj', "One single large flat round volume knob, SOFT LILAC with wobbly black outlines, turned "
    "all the way DOWN to its lowest setting, its pointer line resting at the very start of a curved row "
    "of small black tick marks. Beside it floats " + QMARK + ".",
    None),

(8, 'res', BC + ", standing alone, small, on top of one single large flat map of the continent of "
    "Australia that lies flat on the ground under his feet like a rug, PALE SAGE with wobbly black "
    "outlines - clearly the recognisable outline of Australia, with the island of Tasmania as one small "
    "separate shape below its south-east corner. Across the middle of the map runs one word in "
    + LETTERS + ". He is the only figure in the frame.",
    ("AUSTRALIA",)),

(9, 'res', BC + ", walking from left to right and carrying one small flat suitcase, WARM BUTTERSCOTCH "
    "with wobbly black outlines, toward one single tall flat building shape on the right, DUSTY PLUM "
    "with wobbly black outlines, with one small flat sign above its door carrying " + LETTERS + ". "
    "Above him, one small flat paper aeroplane, SOFT PEACH, flies in the same direction. He is the "
    "only figure in the frame.",
    ("JYP",)),

(10, 'res', "On the left, " + BC + ", sitting alone on one plain flat bench, SOFT LILAC with wobbly "
    "black outlines, looking toward the right. On the right, exactly THREE other small figures stand "
    "on a low flat stage under one single spotlight, facing the viewer and smiling - four figures in "
    "the frame in total, count them carefully. Behind the bench stands one tall flat wall calendar, "
    "SOFT PEACH with wobbly black outlines, its page carrying " + LETTERS + ".",
    ("7 YEARS",)),

(11, 'res', TRIO_ONLY + ". The three huddle close around one small flat keyboard on a low table, PALE "
    "SAGE with wobbly black outlines, in a small bare room lit by one single hanging bulb: two of them "
    "wear big round headphones and one holds a pencil over a sheet of paper covered in small black "
    "music notes.",
    None),

(12, 'noobj', "One single flat open laptop, WARM BROWN with wobbly black outlines, standing in the "
    "centre of the frame. Its screen shows one big flat upward arrow and one word in " + LETTERS
    + ", and small black music notes stream up out of the screen into the air.",
    ("3RACHA",)),

(13, 'res', "On the left, one single tall flat building shape, DUSTY PLUM with wobbly black outlines, "
    "with one large flat megaphone, WARM BUTTERSCOTCH, poking out of its top window, and in front of "
    "it exactly FIVE small figures standing stiffly in a row with their mouths shut and their arms "
    "pinned at their sides. On the right, well apart from them, " + TRIO + ", already surrounded by "
    "their own small black music notes - five plus three, eight figures in the frame in total, count "
    "them carefully.",
    None),

(14, 'res', "On the left, one older figure in a WARM BROWN jacket, a man with short flat solid black "
    "hair, holding out one single flat clipboard, SOFT PEACH with wobbly black outlines, together with "
    "a pen. On the right, " + BC + ", reaching out to take it. The clipboard shows one heading in "
    + LETTERS + " above a short column of empty blank lines. Exactly two figures in the frame.",
    ("MEMBERS",)),

(15, 'res', COUNTROW("NINE", "nine", "The figure in the exact middle of the row is " + BC + "; the "
    "other eight wear only free colours. Above the row hangs one long flat banner, WARM BUTTERSCOTCH "
    "with wobbly black outlines, on two thin strings - one string has snapped, so one end of the "
    "banner droops down at a steep angle. The banner carries " + LETTERS + "."),
    ("STRAY KIDS",)),

(16, 'nocast', "One large flat old-fashioned television set, SOFT LILAC with wobbly black outlines, in "
    "the centre-left of the frame. Its screen shows exactly SEVEN small figures standing shoulder to "
    "shoulder. Outside the television, on the floor to its right, exactly TWO more small figures walk "
    "away from it with their heads down - seven on the screen and two outside it, nine figures in all, "
    "count them carefully.",
    None),

(17, 'nocast', "On the left, exactly FOUR small figures stand together holding up one single long flat "
    "banner between them above their heads, SOFT PEACH with wobbly black outlines, carrying "
    + LETTERS + ". On the right, exactly TWO small figures walk back toward them, smiling - four plus "
    "two, six figures in all, count them carefully.",
    ("9 OR NONE",)),

(18, 'nocast', COUNTROW("EIGHT", "eight", "At the far right end of the ground line, standing apart "
    "from the row with a clear gap, exactly ONE more small figure walks away toward the edge of the "
    "frame, half turned away - eight in the row and one walking away, nine figures in all. Above the "
    "row hangs one small flat sign, PALE SAGE with wobbly black outlines, carrying " + LETTERS + "."),
    ("2019",)),

(19, 'res', BC + ", standing at the front centre holding up one single flat sheet of paper covered in "
    "small black music notes. Behind him and to both sides, exactly FOUR small figures reach their "
    "arms up high, each holding one small flat heart shape, SOFT PEACH with wobbly black outlines - "
    "five figures in all, count them carefully.",
    None),

(20, 'noobj', "One single large flat loudspeaker box, WARM BROWN with wobbly black outlines, with one "
    "big round speaker cone in its face, standing alone on a low flat stage, with three thick black "
    "jagged zigzag sound lines bursting out of it toward the right.",
    None),

(21, 'noobj', "A deliberately jumbled, noisy arrangement of three flat objects spread across the frame: "
    "one big round bass drum, WARM BUTTERSCOTCH with wobbly black outlines; one small flat siren light "
    "with short lines of light around it, SOFT PEACH with wobbly black outlines; and one thick black "
    "arrow that runs forward and then suddenly kinks sharply in a new direction halfway along.",
    None),

(22, 'nocast', "Exactly SIX small figures split into two groups of three - count them carefully, six "
    "figures, not five and not seven. The three on the left jump with their arms raised in delight. The "
    "three on the right turn away covering their ears with their mitten hands, and above them floats "
    "one flat speech bubble, SOFT PEACH with wobbly black outlines, holding " + LETTERS + ".",
    ("NOISE!",)),

(23, 'noobj', "One simple flat box-shaped machine, WARM BROWN with wobbly black outlines, in the centre "
    "of the frame. On its left, one big spiky jagged music note, DUSTY PLUM with wobbly black outlines, "
    "is being fed into it; on its right, a smooth round soft music note, SOFT LILAC with wobbly black "
    "outlines, comes out.",
    None),

(24, 'noobj', "One single empty office chair, SOFT LILAC with wobbly black outlines, pushed back from "
    "one plain flat desk, WARM BROWN with wobbly black outlines, with one neat stack of blank unused "
    "paper sitting untouched on the desk.",
    None),

(25, 'res', TRIO_ONLY + ". The three stand together facing the viewer, holding one single large flat "
    "open songbook between them, PALE SAGE with wobbly black outlines, its open pages covered in small "
    "black music notes, each of them with one mitten hand resting on a page.",
    None),

(26, 'noobj', "One single large flat rubber stamp with a WARM BROWN handle and a flat SOFT PEACH base, "
    "both with wobbly black outlines, hovering in the air just above one flat sheet of paper covered in "
    "small black music notes - the stamp has not touched the paper. The stamp's flat underside, turned "
    "toward the viewer, carries " + LETTERS + ".",
    ("WRONG",)),

(27, 'noobj', "One single large flat round volume knob, WARM BUTTERSCOTCH with wobbly black outlines, "
    "turned all the way UP to its highest setting, its pointer line pressed hard against the far end "
    "of a curved row of small black tick marks, with three short thick black jagged lines bursting off "
    "the top of the knob. Beside the last tick mark is one word in " + LETTERS + ".",
    ("MAX",)),

(28, 'noobj', "A simple flat kitchen counter, WARM BROWN with wobbly black outlines, holding three "
    "things: one big cooking pot, SOFT LILAC, with steam curls rising; one chopping board, PALE SAGE, "
    "with a knife beside a few chopped vegetable shapes; and one frying pan, DUSTY PLUM, with short "
    "sizzle lines above it - all with wobbly black outlines. Small black music notes rise out of the "
    "pot with the steam. Above the counter hangs one flat menu card, SOFT PEACH with wobbly black "
    "outlines, carrying " + LETTERS + ".",
    ("GOD'S MENU",)),

(29, 'noobj', "One single flat trophy shelf, WARM BROWN with wobbly black outlines, completely empty, "
    "with nothing standing on it at all. Beside it, one small flat scoreboard panel, SOFT LILAC with "
    "wobbly black outlines, shows one single large flat black numeral, the number 0.",
    ("0",)),

(30, 'noobj', "One single large flat video screen, SOFT LILAC with wobbly black outlines, with one big "
    "flat triangular play button in its centre, PALE SAGE with wobbly black outlines. Below the play "
    "button runs one line of " + LETTERS + ".",
    ("100,000,000 VIEWS",)),

(31, 'nocast', "Exactly FIVE small figures stand in a row, every one of them striking the exact same "
    "dance pose - one arm raised high, one knee lifted - with small flat motion lines around their "
    "arms - " + countphrase("five"),
    None),

(32, 'noobj', "One single flat five-pointed star plaque set into the ground like a walk-of-fame star, "
    "WARM BUTTERSCOTCH with wobbly black outlines, with a few small black music notes floating above it "
    "and small flat sparkle shapes around it. Across the star runs one line of " + LETTERS + ".",
    ("GOD'S MENU",)),

(33, 'noobj', "Exactly SIX small flat triangular flags on short poles stand in a row along one plain "
    "black ground line - count them carefully, six flags, not five and not seven - one flag each in "
    "soft lilac, dusty plum, pale sage, warm brown, soft peach and warm butterscotch, all with wobbly "
    "black outlines. One flat crown, WARM BUTTERSCOTCH with wobbly black outlines, sits on top of the "
    "fifth flag's pole only. Above the row floats one flat ribbon banner, SOFT PEACH with wobbly black "
    "outlines, carrying " + LETTERS + ".",
    ("KINGDOM",)),

(34, 'res', BC + ", standing in the centre and holding up high above his head, with both mitten "
    "hands, one huge flat jagged word-shape, WARM BUTTERSCOTCH with wobbly black outlines, raised like "
    "a trophy - the word itself written across it in " + LETTERS + ". He is the only figure in the "
    "frame.",
    ("NOISE",)),

(35, 'noobj', "One single flat square album cover, SOFT LILAC with wobbly black outlines, standing "
    "upright in the centre with one word across its front in " + LETTERS + ". Above it hangs one flat "
    "storm cloud, DUSTY PLUM with wobbly black outlines, and one flat zigzag lightning bolt, WARM "
    "BUTTERSCOTCH with wobbly black outlines, strikes down beside the album.",
    ("NOEASY",)),

(36, 'noobj', "One single flat round gold record disc, WARM BUTTERSCOTCH with wobbly black outlines, "
    "mounted in the centre of one flat rectangular wall plaque, WARM BROWN with wobbly black outlines. "
    "On a small flat label below the disc, SOFT PEACH, is one line of " + LETTERS + ".",
    ("1,000,000",)),

(37, 'noobj', "One single wide flat screen, PALE SAGE with wobbly black outlines, with one thick black "
    "jagged spiky sound wave running all the way across it. In one corner of the screen sits one small "
    "flat stopwatch, SOFT PEACH with wobbly black outlines, its face showing " + LETTERS + ".",
    ("0:02",)),

(38, 'noobj', "One single flat chart board, SOFT PEACH with wobbly black outlines, with a short column "
    "of plain blank horizontal rows. The top row is highlighted WARM BUTTERSCOTCH and holds one small "
    "flat square album shape. Pinned to the top corner of the board is one small flat tag, SOFT LILAC "
    "with wobbly black outlines, carrying " + LETTERS + ".",
    ("2022",)),

(39, 'noobj', "One single flat old-fashioned spring trap, WARM BROWN with wobbly black outlines, set "
    "open on the ground in the centre of the frame, with " + SPEAKER + " sitting in the middle of it "
    "as the bait.",
    None),

(40, 'nocast', "On a low flat stage on the right, exactly EIGHT small figures stand in a row facing "
    "the viewer - " + countphrase("eight") + " On the left, apart from them, exactly THREE small "
    "fans, drawn as the same kind of small figure, cup their mitten hands around their mouths and shout toward the stage, and above those "
    "three floats one flat speech bubble, SOFT PEACH with wobbly black outlines, holding " + LETTERS
    + ".",
    ("LOUDER!",)),

(41, 'noobj', "One single flat painter's palette, WARM BROWN with wobbly black outlines, holding six "
    "round blobs of flat paint in six different colours - soft lilac, dusty plum, pale sage, warm "
    "butterscotch, soft peach and pale primrose - with one flat paintbrush resting across it. Beside "
    "the palette sits " + SPEAKER + ".",
    None),

(42, 'noobj', "One single flat diving board, WARM BUTTERSCOTCH with wobbly black outlines, sticking "
    "straight out over empty space from the top of one tall flat cliff, PALE SAGE with wobbly black "
    "outlines. Pinned to the cliff beside the board is one flat calendar page, SOFT PEACH with wobbly "
    "black outlines, carrying " + LETTERS + ".",
    ("AUGUST 2026",)),

(43, 'res', TRIO_ONLY + ". The three sit relaxed side by side on one long flat sofa, DUSTY PLUM with "
    "wobbly black outlines, leaning back easily, beside " + SPEAKER + " giving off two gentle smooth "
    "wavy lines. On a low table in front of them stands one flat square album cover, SOFT PEACH with "
    "wobbly black outlines, carrying " + LETTERS + ".",
    ("THIS & THAT",)),

(44, 'noobj', "One single small flat cannon, WARM BROWN with wobbly black outlines, its fuse lit with a "
    "tiny flat spark - but its barrel is bent right round in a U-shape so that it points back at the "
    "cannon itself.",
    None),

(45, 'noobj', "Exactly NINE small flat round medals pinned in one straight line across one flat board, "
    "WARM BROWN with wobbly black outlines, each medal WARM BUTTERSCOTCH with a short SOFT PEACH ribbon "
    "- count them carefully, nine medals, not eight and not ten. The ninth medal, at the right end, is "
    "noticeably bigger than the rest. Above the row runs one line of " + LETTERS + ".",
    ("9 IN A ROW",)),

(46, 'noobj', "On the left, " + SPEAKER + ", small, giving off two gentle smooth wavy lines. On the "
    "right, towering over it, one huge flat trophy cup, WARM BUTTERSCOTCH with wobbly black outlines.",
    None),

(47, 'noobj', "One single flat jigsaw puzzle, PALE SAGE with wobbly black outlines, complete except for "
    "one final piece, SOFT PEACH with wobbly black outlines, which is just clicking into the last gap.",
    None),

(48, 'res', "On the right, " + TRIO + ", each holding out one flat sheet of paper covered in small "
    "black music notes. On the left, exactly FOUR small figures reach out with both mitten hands to "
    "take the sheets, smiling - three plus four, seven figures in all, count them carefully.",
    None),

(49, 'noobj', "Two flat round volume knobs side by side, both SOFT LILAC with wobbly black outlines: the "
    "left one turned all the way down, the right one turned all the way up, both with the same small "
    "flat sparkle shapes around them. Under each knob is one small flat label, SOFT PEACH with wobbly "
    "black outlines, with one word in " + LETTERS + ": \"LOW\" under the left knob, \"MAX\" under the right "
    "knob.",
    ("LOW", "MAX")),

(50, 'noobj', "Two small flat houses side by side. The left house, WARM BROWN with wobbly black "
    "outlines, has one flat crane arm reaching down from outside the frame, lowering its roof onto it "
    "from above. The right house, PALE SAGE with wobbly black outlines, glows from inside, warm light "
    "pouring out of its door and windows.",
    None),

(51, 'noobj', "On the left, one flat boxy photocopier machine, SOFT LILAC with wobbly black outlines, "
    "pushing out a stack of identical small flat loudspeakers, WARM BROWN. On the right, well apart "
    "from it, one single flat open notebook, SOFT PEACH with wobbly black outlines, its pages covered "
    "in hand-drawn black music notes, resting on a small flat stand on its own.",
    None),

(52, 'nocast', "Exactly ONE small figure, carrying one flat duffel bag, WARM BROWN with wobbly black "
    "outlines, walks toward one plain flat gate, PALE SAGE with wobbly black outlines, that stands "
    "open. Beside the gate hangs one flat calendar page, SOFT PEACH with wobbly black outlines, "
    "carrying " + LETTERS + ". He is the only figure in the frame.",
    ("2027",)),

(53, 'nocast', COUNTROW("SEVEN", "seven", "In the row there is one empty gap where an eighth figure "
    "should be standing - a bare patch of the ground line with nothing drawn in it except one small "
    "flat empty circle outline on the ground."),
    None),

(54, 'noobj', "Three small flat objects stand side by side on one plain flat shelf, WARM BROWN with "
    "wobbly black outlines, each with one small flat ribbon rosette pinned to it: one flat wall "
    "calendar, SOFT PEACH; one small flat old-fashioned television set, SOFT LILAC; and one small flat "
    "loudspeaker, PALE SAGE - all with wobbly black outlines.",
    None),

(55, 'nocast', COUNTROW("EIGHT", "eight", "The row stands on one low flat stage. Behind it stands one "
    "huge flat loudspeaker, WARM BROWN with wobbly black outlines, blasting thick black jagged sound "
    "lines up and out over their heads, with small black music notes flying everywhere."),
    None),

(56, 'noobj', "One single flat round globe of the Earth, SOFT PEACH land on SOFT LILAC sea with wobbly "
    "black outlines, wearing one big flat pair of headphones, WARM BUTTERSCOTCH with wobbly black "
    "outlines, clamped over it like a head.",
    None),

(58, 'noobj', "One single large flat speech bubble, SOFT PEACH with wobbly black outlines, with one "
    "small flat black music note and " + QMARK.replace("filled SOFT PEACH", "filled PALE SAGE")
    + " inside it, and a few smaller empty speech bubbles, SOFT LILAC, floating around it.",
    None),

]

# The group's EXPECTED headcount on every beat that draws the group, written
# from the facts (nine at debut in 2018; eight after Woojin left in 2019;
# seven present once Lee Know enlists in 2027) and NOT read back from the
# bodies above. PARTS is how the body is expected to split that headcount
# into separately counted clusters ("exactly SEVEN" on screen + "exactly
# TWO" walking away = nine).
GROUP_SIZE = {3: 8, 15: 9, 16: 9, 18: 9, 40: 8, 53: 7, 55: 8}
PARTS = {3: [8], 15: [9], 16: [7, 2], 18: [8, 1], 40: [8], 53: [7], 55: [8]}

# Which beats draw which cast member, also written independently.
CAST_BEATS = {
    "DEEP INDIGO": [4, 8, 9, 10, 11, 13, 14, 15, 19, 25, 34, 43, 48],
    "SCARLET RED": [4, 11, 13, 25, 43, 48],
    "GRASS GREEN": [4, 11, 13, 25, 43, 48],
}

# Real names that must never reach a prompt.
REAL_NAMES = ["Bang Chan", "Christopher", "Changbin", "Han ", "Lee Know", "Felix", "Woojin",
              "Park Jin", "Stray Kids", "3RACHA", "JYP"]
# ...except where a name IS the pinned text (a sign, a screen, a banner).
NAME_AS_TEXT_OK = {"STRAY KIDS", "3RACHA", "JYP"}


def _colours_in(body):
    return [c for c in RESERVED_NAMES if c in body]


def _clean(g, drawn):
    return not any(c in CLASH.get(g, []) for c in drawn)


def bgof(body, pos):
    drawn = _colours_in(body)
    for k in range(len(GROUNDS)):
        g = GROUNDS[(pos + k) % len(GROUNDS)]
        if _clean(g, drawn):
            return g
    raise AssertionError(f"no clean ground for {drawn!r}")


def compose(n, mode, body, words, pos):
    bg = bgof(body, pos)
    people = mode in ('res', 'nocast')
    art = "an" if bg[0] in "aeiou" else "a"
    lead = f"A plain scene on {art} {bg.upper()} background"
    lead += "." if people else " with no people in it at all."
    guard = {'res': lambda: RES(_colours_in(body)), 'nocast': NOCAST, 'noobj': NOOBJ}[mode]()
    parts = [lead, body if body.endswith(('.', ')')) else body + "."]
    if people:
        parts.append(FIG)
    parts += [SPARSE, guard, FB(bg), WORDS(*['"' + w + '"' for w in words]) if words else NOWORDS]
    return bg, " ".join(" ".join(parts).split())


def _inline(body, words):
    # put the pinned text on its object in the body itself, not only in the
    # closing WORDS() whitelist
    if words and len(words) == 1 and LETTERS in body:
        body = body.replace(LETTERS, LETTERS + ' that read "' + words[0] + '"', 1)
    return body


SCENES = [(n, mode, _inline(body, words), words) for n, mode, body, words in SCENES]

BUILT = [(n, mode, body, words, *compose(n, mode, body, words, pos))
         for pos, (n, mode, body, words) in enumerate(SCENES)]

# bin/check_frames.py reads scenes.S as (n, ..., text).
S = [(n, text) for n, mode, body, words, bg, text in BUILT]
