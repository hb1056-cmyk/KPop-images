# -*- coding: utf-8 -*-
"""The 57 scenes, one per cut point in 03-cuts.txt (phrase-driven, measured
timestamps - per exo-survived-everything, lee-soo-man-return,
newjeans-optional-floor). Beats 11 (channel intro) and 58 (like/subscribe
sign-off) are branded and have no frame; they stay in the cut list so later
timestamps stay true. Beat 59 (the comment question) keeps its frame.

Visual vocabulary is spread on purpose: name plaques, a clipboard list, the
SM building, contracts, tickets, signs, a TV set, a radio desk, coat hooks, a
balance scale, an album cover. The audit in gen_scenes.py caps every one of
them (MOTIF_CAP) so no single prop becomes the whole video.

Readable text carries the beat wherever the narration names a concrete fact
(SUPER JUNIOR 05 / 06 / 25, 1ST WIN, ON AIR, SOLD OUT, the departure years,
THREE LEAVE SM, 3 NIGHTS) - [[incorporate-text-in-frames]]. Every text frame
is word-whitelisted; every other frame carries NOWORDS.

Each entry: (n, mode, cast, body, words)
  mode  'res'    - names one or both cast colours (cast lists which)
        'nocast' - figures present, none of them the tracked cast
        'noobj'  - no figures at all
  words tuple of exact strings to render, or () for none
"""
from clauses import (FIG, FREE, FREE_LIST, NOWORDS, WORDS, SPARSE, FB, RES, NOCAST, NOOBJ,
                     RESERVED_NAMES, CAST_COLOURS, GROUNDS, CLASH, countphrase, TWOROWS,
                     HEECHUL, KYUHYUN, PLAQUE, LIST_SHEET, SM_BUILDING, CONTRACT, LIGHTSTICK)

BRANDED = (11, 58)

MAG, TEAL = "DEEP MAGENTA", "MUTED TEAL"

# ---------------------------------------------------------------------------
# EXPECT - written from the group's real history, NOT read back from the
# scene bodies, so the audit can catch a body that drifts from the facts.
#   12  Super Junior 05 lineup, 2005
#   13  after Kyuhyun joined, 2006
#   13 hooks / 10 filled  after Hangeng 2011, Kibum 2015, Kangin 2019
#    6  members who renewed with SM, July 2023 (Leeteuk, Heechul, Yesung,
#       Shindong, Siwon, Ryeowook)
#    3  members who left SM but stayed in the group (Donghae, Eunhyuk,
#       Kyuhyun)
#    9  members on Super Junior25, 2025 (the six plus the three)
# ---------------------------------------------------------------------------
EXPECT = {
    7:  (9, "figures", "present-day group, the nine of 2023-2025"),
    15: (12, "figures", "Super Junior 05, 2005"),
    23: (13, "figures", "thirteen after Kyuhyun, 2006"),
    41: (13, "hooks", "thirteen places, three emptied 2011/2015/2019"),
    44: (6, "contracts", "six renewed with SM, July 2023"),
    45: (3, "figures", "Donghae, Eunhyuk, Kyuhyun leave SM"),
    47: (3, "figures", "the same three, still Super Junior"),
    49: (3, "figures", "the same three, choosing to stay"),
    51: (9, "figures", "nine on Super Junior25, 2025"),
    57: (9, "figures", "the nine, choosing each other"),
}
EXPECT_FILLED_HOOKS = 10   # 13 - Hangeng - Kibum - Kangin

SCENES = [

(1, 'noobj', (), "one single wide flat banner stretched between two short upright WARM TERRACOTTA "
    "poles, the banner BRIGHT MARIGOLD with a wobbly black outline, the words 21 YEARS written large "
    "across it, standing alone in the middle of the frame", ("21 YEARS",)),

(2, 'noobj', (), "one single old-fashioned flip phone, opened, its body SOFT PERIWINKLE with a wobbly "
    "black outline, its small screen pale white showing the number 2005, with two small black music "
    "notes floating just above the phone", ("2005",)),

(3, 'noobj', (), "one single " + CONTRACT.replace("a flat ", "", 1) + ", torn into three separate "
    "pieces that are drifting slowly apart from one another in the middle of the frame, with small "
    "gaps of empty background between the pieces", ()),

(4, 'noobj', (), "three flat concert tickets fanned out side by side in the middle of the frame, each "
    "ticket GOLDEN AMBER with a wobbly black outline and a small round punched hole at one end, the "
    "words SOLD OUT stamped across each ticket in black - the same two words on all three tickets",
    ("SOLD OUT",)),

(5, 'noobj', (), "one single tall stage microphone on a thin black stand, the microphone head WARM "
    "CORAL, standing on the left, and one large black question mark with a SOFT IVORY fill standing "
    "beside it on the right, the same height as the microphone", ()),

(6, 'nocast', (), "one figure standing at a crossroads in the centre of the frame, with three short "
    "flat signposts pointing away in three different directions, each signpost board SOFT MOSS GREEN "
    "with a wobbly black outline: one reads TV, one reads RADIO and one reads MUSIC",
    ("TV", "RADIO", "MUSIC")),

(7, 'nocast', (), "exactly NINE small figures standing in two short rows, a back row of exactly FIVE "
    "and a front row of exactly FOUR, every figure fully visible - " + countphrase("nine") + " - all "
    "of them lifting together one long flat BRIGHT MARIGOLD banner held high above their heads with "
    "both hands, the words SUPER JUNIOR written across the banner; the banner rests on all of their "
    "hands at once and no single figure is holding it alone", ("SUPER JUNIOR",)),

(8, 'noobj', (), "one single large flat magnifying glass, its handle WARM TERRACOTTA and its rim "
    "GOLDEN AMBER, held in the air over one small closed SOFT IVORY envelope lying flat on the ground "
    "beneath it", ()),

(9, 'noobj', (), "one single flat hourglass standing upright, its frame WARM TERRACOTTA with a wobbly "
    "black outline and its sand BRIGHT MARIGOLD, almost all of the sand already run into the bottom "
    "half, with a small GOLDEN AMBER paper tag tied to its frame by a string, the tag reading 05",
    ("05",)),

(10, 'noobj', (), LIST_SHEET + ", the heading reading TO REPLACE, the clipboard standing upright alone "
     "in the middle of the frame", ("TO REPLACE",)),

(12, 'noobj', (), "three flat square cards standing upright in a neat row, each card SOFT IVORY with a "
     "wobbly black outline and one large black tick mark beside its label: the first card reads "
     "LOYAL FANS, the second reads CLOSE MEMBERS, the third reads BIG HIT",
     ("LOYAL FANS", "CLOSE MEMBERS", "BIG HIT")),

(13, 'noobj', (), "three small flat stage fronts standing side by side, each with its two WARM CORAL "
     "curtains drawn fully closed, and a small flat SOFT IVORY sign hanging on the front of each "
     "closed curtain reading THE END - the same two words on all three signs", ("THE END",)),

(14, 'noobj', (), "one single flat film clapperboard standing upright in the middle of the frame, its "
     "board SOFT PERIWINKLE and its hinged top striped in black and SOFT IVORY, the words THE START "
     "written on the board", ("THE START",)),

(15, 'nocast', (), TWOROWS("twelve", "six", "six", "Above the two rows hangs one wide flat GOLDEN "
     "AMBER banner with a wobbly black outline, the words SUPER JUNIOR 05 written across it."),
     ("SUPER JUNIOR 05",)),

(16, 'nocast', (), "one single flat open doorway standing on its own in the middle of the frame, its "
     "frame SOFT MOSS GREEN, the word GRADUATION written on a small sign above it: exactly TWO figures "
     "walking away out of the doorway toward the left edge of the frame, and exactly TWO slightly "
     "smaller figures walking in toward the doorway from the right - " + countphrase("four") + " in "
     "total", ("GRADUATION",)),

(17, 'noobj', (), "two " + PLAQUE.replace("a flat", "flat", 1).replace("plaque, GOLDEN AMBER",
     "plaques, both GOLDEN AMBER") + ", side by side: the left plaque solid and clearly drawn, reading "
     "SUPER JUNIOR 05; the right plaque drawn with a dashed outline only, as if not built yet, reading "
     "SUPER JUNIOR 06", ("SUPER JUNIOR 05", "SUPER JUNIOR 06")),

(18, 'noobj', (), "one single flat cork noticeboard, WARM TERRACOTTA with a wobbly black outline, the "
     "large label 06 pinned at its top, and below it a grid of small empty SOFT IVORY name cards "
     "pinned in rows with nothing written on them, and one GOLDEN AMBER rubber stamp lying beside the "
     "board", ("06",)),

(19, 'nocast', (), "one single figure standing alone in the middle of the frame, looking down at one "
     "large flat SOFT IVORY luggage tag hanging from a string tied around its wrist, the tag reading "
     "EXPIRES", ("EXPIRES",)),

(20, 'noobj', (), "one single flat round lifebuoy ring, striped WARM CORAL and SOFT IVORY with a "
     "wobbly black outline, floating on its own in the middle of the frame", ()),

(21, 'nocast', (), "exactly SIX figures standing in one row facing the viewer - " + countphrase("six")
     + " - each holding up one flat SOFT IVORY placard on a stick with both hands, every placard "
     "reading KEEP ALL 12 - the same words on all six placards", ("KEEP ALL 12",)),

(22, 'res', (TEAL,), KYUHYUN + ", standing alone in the middle of the frame, holding up one single "
     "flat GOLDEN AMBER trophy cup with both hands, a small flat plaque on the trophy's base reading "
     "1ST WIN", ("1ST WIN",)),

(23, 'res', (TEAL,), TWOROWS("thirteen", "seven", "six", "In the front row, at the centre, stands "
     + KYUHYUN + "; every other figure wears a free colour. Above the rows hangs one wide flat "
     "BRIGHT MARIGOLD banner reading SUPER JUNIOR, and lying on the ground in front of the rows is "
     "one small fallen GOLDEN AMBER tag reading 05."), ("SUPER JUNIOR", "05")),

(24, 'noobj', (), "one single flat sheet of SOFT IVORY paper lying flat, its writing completely rubbed "
     "away, with one WARM CORAL pencil eraser resting on it - but a faint dotted WARM CORAL outline of a "
     "large square shape still shows on the paper where something used to be", ()),

(25, 'nocast', (), "exactly THREE figures standing side by side facing the viewer - "
     + countphrase("three") + " - the first holding a small black microphone, the second holding up "
     "a flat WARM CORAL theatre comedy mask, the third holding a small flat SOFT PERIWINKLE TV camera",
     ()),

(26, 'res', (MAG,), HEECHUL + " and one second figure in a free-colour jacket, standing side by side "
     "facing each other as if acting a scene, " + countphrase("two") + ", with one flat film "
     "clapperboard held up between them, its board BRIGHT MARIGOLD with the word ACTION written on it",
     ("ACTION",)),

(27, 'noobj', (), "one single small flat treasure chest, WARM TERRACOTTA with GOLDEN AMBER corner "
     "bands and a wobbly black outline, its lid opened just a crack and a soft GOLDEN AMBER glow "
     "showing from inside", ()),

(28, 'noobj', (), "one single large flat round pie seen from above, its crust GOLDEN AMBER, cut into "
     "many thin equal slices like a fan, with one small SOFT IVORY flag on a toothpick stuck in its "
     "centre reading 13 WAYS", ("13 WAYS",)),

(29, 'nocast', (), "a small flat SOFT MOSS GREEN house in the centre of the frame, and exactly FOUR "
     "figures walking away from it along four separate thin paths that lead outward in four "
     "different directions, " + countphrase("four") + ", each path ending in its own small round "
     "BRIGHT MARIGOLD spotlight circle on the ground", ()),

(30, 'nocast', (), "exactly TWO figures sitting side by side behind one flat WARM TERRACOTTA desk, "
     + countphrase("two") + ", each speaking into its own small black microphone on a stand, with one "
     "flat rectangular sign glowing WARM CORAL on the wall above them reading ON AIR", ("ON AIR",)),

(31, 'noobj', (), "two small flat stage signs standing side by side on short posts, each a flat "
     "rectangle with a wobbly black outline: the left sign BRIGHT MARIGOLD reading TROT, the right "
     "sign SOFT PERIWINKLE reading MANDARIN, with a few small black music notes floating between them",
     ("TROT", "MANDARIN")),

(32, 'res', (MAG,), HEECHUL + ", standing alone on a small flat TV studio stage in front of one "
     "flat studio camera, mouth drawn as a wide happy curve mid-laugh, with one flat rectangular "
     "WARM CORAL sign above him reading LAUGH", ("LAUGH",)),

(33, 'res', (MAG,), HEECHUL + ", standing beside one single flat balance scale, its frame WARM "
     "TERRACOTTA: the left pan, sunk low, holds one big round GOLDEN AMBER coin bag with the word TV "
     "on it; the right pan, raised high, holds one tiny thin GOLDEN AMBER sliver of a coin with a "
     "small tag reading 1/13", ("TV", "1/13")),

(34, 'nocast', (), "one large flat BRIGHT MARIGOLD house with an open front door in the centre of the "
     "frame, and around it in a wide ring four small flat houses each a different free colour; "
     "exactly FOUR figures, one walking from each small house back toward the big house's open "
     "door, " + countphrase("four"), ()),

(35, 'noobj', (), "one single old boxy flat TV set, SOFT PERIWINKLE with a wobbly black outline and "
     "two thin black antennae, with one small green sprout and a single BRIGHT MARIGOLD flower "
     "growing up out of its top", ()),

(36, 'nocast', (), "one single figure in the middle of the frame doing a dance move with both mitten "
     "hands pressed flat together in front of its chest, as if rubbing its palms together, and "
     "behind it one large flat round vinyl record, black with a WARM CORAL centre label reading "
     "SORRY, SORRY", ("SORRY, SORRY",)),

(37, 'nocast', (), "three small flat islands drawn as simple rounded SOFT MOSS GREEN shapes sitting "
     "in a row across the frame, each with one flat SOFT IVORY sign on a post: the left sign reads "
     "MALAYSIA, the middle reads INDONESIA, the right reads PHILIPPINES; on each island stand exactly "
     "TWO figures, both with hands pressed together in front of their chests, mid-dance - "
     + countphrase("six") + " in total, two per island", ("MALAYSIA", "INDONESIA", "PHILIPPINES")),

(38, 'nocast', (), "one single figure sitting on a small flat WARM TERRACOTTA sofa, seen from the "
     "side, watching one flat SOFT PERIWINKLE TV set whose screen shows one simple smiling circle "
     "face, with one small WARM CORAL heart floating in the air between the figure and the TV", ()),

(39, 'nocast', (), "exactly FIVE figures standing in one row facing the viewer, "
     + countphrase("five") + ", each holding up " + LIGHTSTICK + ", all five smiling and cheering, "
     "with one small flat radio on the ground in front of them, its body GOLDEN AMBER", ()),

(40, 'noobj', (), "one single flat front door standing on its own, SOFT MOSS GREEN with a wobbly "
     "black outline, standing slightly open, with one small flat WARM CORAL suitcase with a handle "
     "waiting on the ground just beside it", ()),

(41, 'noobj', (), "one single long flat WARM TERRACOTTA wooden rail mounted across the middle of the "
     "frame with exactly THIRTEEN small black coat hooks evenly spaced along it - "
     + countphrase("thirteen", "hooks") + ". Exactly TEN of the hooks each hold one small flat jacket "
     "hanging from it, the jackets in varied colours from this list only: warm coral, soft moss "
     "green, bright marigold. Exactly THREE "
     "hooks are EMPTY, and under each empty hook hangs one small SOFT IVORY tag: the three tags read "
     "2011, 2015 and 2019", ("2011", "2015", "2019")),

(42, 'noobj', (), "one single flat signpost standing at a crossroads where three thin paths split "
     "apart and lead off in three different directions toward the edges of the frame, the signpost's "
     "three arrow boards WARM CORAL and completely blank", ()),

(43, 'noobj', (), "one single flat tear-off wall calendar page, SOFT IVORY with a wobbly black "
     "outline, showing the large number 2023, with one flat SOFT PERIWINKLE storm cloud "
     "hanging directly over it dropping a few short black rain lines", ("2023",)),

(44, 'noobj', (), "exactly SIX " + CONTRACT.replace("a flat ", "flat ", 1).replace("sheet,", "sheets,")
     + ", laid out side by side in one neat row on a flat WARM TERRACOTTA table - "
     + countphrase("six", "contracts") + " - each sheet with one small round GOLDEN AMBER seal stamp "
     "on it, and one flat BRIGHT MARIGOLD banner above the row reading RENEWED", ("RENEWED",)),

(45, 'res', (TEAL,), "exactly THREE figures walking side by side out of the open doorway of "
     + SM_BUILDING + ", away from the building toward the right edge of the frame - "
     + countphrase("three") + " - the one in the middle is " + KYUHYUN + ", and the two beside him "
     "wear free colours", ("SM",)),

(46, 'noobj', (), "one single flat folded newspaper lying flat, its pages CHARCOAL GRAPHITE GREY paper "
     "with a wobbly black outline and a few short blank black lines standing in for small print, the "
     "big headline across its top reading THREE LEAVE SM", ("THREE LEAVE SM",)),

(47, 'res', (TEAL,), "exactly THREE figures standing side by side facing the viewer - "
     + countphrase("three") + " - the one in the middle is " + KYUHYUN + " and the two beside him "
     "wear free colours, all three holding up together one long flat BRIGHT MARIGOLD banner reading "
     "SUPER JUNIOR; small and far behind them stands " + SM_BUILDING.replace("one CHARCOAL", "a small "
     "CHARCOAL", 1), ("SUPER JUNIOR", "SM")),

(48, 'noobj', (), "the same clipboard list from earlier, drawn exactly as before: " + LIST_SHEET +
     ", the heading reading TO REPLACE - but now lying flat on the ground, with one "
     "small dry brown leaf resting on top of it", ("TO REPLACE",)),

(49, 'res', (TEAL,), "one single flat warm BRIGHT MARIGOLD house with its front door wide open and "
     "warm light spilling out, and exactly THREE figures stepping back in through the open door, "
     + countphrase("three") + " - the last of the three, still in the doorway, is " + KYUHYUN
     + ", and the other two wear free colours; one small WARM CORAL heart floats above the door", ()),

(50, 'noobj', (), "one single flat square gift box, SOFT PERIWINKLE with a BRIGHT MARIGOLD ribbon tied "
     "in a bow on top, still closed, with one large black question mark floating just above it", ()),

(51, 'res', (MAG, TEAL), "EXACTLY NINE small figures standing in TWO SHORT ROWS facing the viewer: a "
     "back row of exactly FIVE and a front row of exactly FOUR, every figure fully visible - "
     + countphrase("nine") + ". In the front row stand " + HEECHUL + " and " + KYUHYUN + "; the other "
     "seven wear free colours. Floating above them is one big flat BRIGHT MARIGOLD balloon shaped like "
     "the number 20", ("20",)),

(52, 'noobj', (), "one wide flat concert arena seen from the front, a simple curved WARM TERRACOTTA "
     "outline, filled with dozens of tiny round SOFT PERIWINKLE lightstick dots and no people drawn, "
     "and above the arena one long flat BRIGHT MARIGOLD marquee board reading 3 NIGHTS and below it "
     "a smaller WARM CORAL board reading SOLD OUT", ("3 NIGHTS", "SOLD OUT")),

(53, 'noobj', (), "one single flat square package wrapped in SOFT PERIWINKLE paper with a WARM CORAL "
     "ribbon, standing upright alone, its front still covered so nothing on it can be seen", ()),

(54, 'noobj', (), "one single large flat square album cover standing upright in the middle of the "
     "frame, GOLDEN AMBER with a wobbly black outline, the words SUPER JUNIOR25 written large across "
     "its centre", ("SUPER JUNIOR25",)),

(55, 'noobj', (), "the old " + PLAQUE.replace("a flat ", "flat ", 1) + ", reading SUPER JUNIOR 05, "
     "with one small SOFT IVORY paper tag tied to its corner by a string, the tag reading "
     "EXPIRES 2006", ("SUPER JUNIOR 05", "EXPIRES 2006")),

(56, 'noobj', (), "two " + PLAQUE.replace("a flat", "flat", 1).replace("plaque, GOLDEN AMBER",
     "plaques, both GOLDEN AMBER") + ", side by side: the left one small, reading 05, with a torn "
     "string hanging where a tag used to be; the right one larger, reading 25, with a few small "
     "BRIGHT MARIGOLD sparkle marks around it", ("05", "25")),

(57, 'nocast', (), "exactly NINE figures standing in a wide circle holding hands, seen from slightly "
     "above, " + countphrase("nine") + ", around one small glowing BRIGHT MARIGOLD lantern on the "
     "ground at the centre of the circle, and behind the circle one flat SOFT MOSS GREEN garden gate "
     "standing wide open with nobody walking through it", ()),

(59, 'nocast', (), "one single figure standing in the middle of the frame, holding " + LIGHTSTICK
     + " in one hand and, in the other, one big flat WARM CORAL heart-shaped sign reading MY BIAS?",
     ("MY BIAS?",)),
]

# ---- recurring-object registry, for the motif cap in gen_scenes.py ----
MOTIFS = {
    "name plaque": ["name plaque"],
    "clipboard list": ["clipboard"],
    "SM building": ["SM written large"],
    "contract": ["paper contract"],
    "banner": ["banner"],
    "lightstick": ["lightstick"],
    "TV set": ["TV set"],
    "house": ["house"],
    "doorway": ["doorway", "front door"],
}

# ---- composition -----------------------------------------------------------
_DRAWN_CANDIDATES = [c.upper() for c in FREE_LIST] + CAST_COLOURS


def _colours_in(body):
    up = body.upper()
    return [c for c in _DRAWN_CANDIDATES if c in up]


def _clean(g, drawn):
    bad = [x.upper() for x in CLASH.get(g, [])]
    return not any(c in bad for c in drawn)


def bgof(body, pos):
    drawn = _colours_in(body)
    for k in range(len(GROUNDS)):
        g = GROUNDS[(pos + k) % len(GROUNDS)]
        if _clean(g, drawn):
            return g
    raise AssertionError(f"no clean ground for {drawn!r}")


def guard(mode, cast):
    if mode == 'res':
        return RES(*cast)
    if mode == 'nocast':
        return NOCAST()
    return NOOBJ()


def compose(n, mode, cast, body, words, pos):
    bg = bgof(body, pos)
    people = mode in ('res', 'nocast')
    art = "an" if bg[0] in "aeiou" else "a"
    lead = f"A plain scene on {art} {bg.upper()} background"
    lead += "." if people else " with no people in it at all."
    b = body if body.endswith(('.', ')')) else body + "."
    parts = [lead, b[0].upper() + b[1:]]
    if people:
        parts.append(FIG)
    parts.append(SPARSE)
    parts.append(guard(mode, cast))
    parts.append(FB(bg))
    parts.append(WORDS(*words) if words else NOWORDS)
    return bg, " ".join(" ".join(parts).split())


BUILT = [(n, mode, cast, body, words, *compose(n, mode, cast, body, words, pos))
         for pos, (n, mode, cast, body, words) in enumerate(SCENES)]

# bin/check_frames.py reads scenes.S as (n, ..., text).
S = [(n, text) for n, mode, cast, body, words, bg, text in BUILT]
