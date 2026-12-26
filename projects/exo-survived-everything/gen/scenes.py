# -*- coding: utf-8 -*-
"""The 50 scenes, one per cut point in 03-cuts.txt (phrase-driven, not a fixed
grid - matching lee-soo-man-return and newjeans-optional-floor). Beats 5 and
31 are branded spans (channel intro, mid-roll like/subscribe CTA) and have no
frame; they stay in the cut list below so later timestamps stay true.

THE VESSEL (a tall urn, whole -> hairline cracks -> one crack down the
middle, but it never breaks apart) is the throughline image for "what
survives is the thing fans belong to." THE ROW (a line of small figures,
twelve -> nine -> six) is EXO's own headcount, counted exactly at every beat
that draws it. THE TALLY (a climbing pole) is the sales-record throughline.
None of these three objects is reused from either EXO sibling - see
clauses.py's header for exactly what is deliberately absent.

D.O. is the one cast member who clears the "tracked across multiple beats"
bar (enlists in 21's background, anchors the six-figure reveal in 37, and
gets his own dedicated beat in 44) and so is the only one who gets SLATE
BLUE. Everyone else named in the narration (Kris, Luhan, Tao, Xiumin, Chen,
Baekhyun, Lay, Suho, Chanyeol, Kai, Sehun) is named once or twice but never
drawn as an individually distinguished figure, so none of them earns a
colour.
"""
from clauses import (FIG, FREE, NOWORDS, WORDS, SPARSE, FB, RES, NOCAST, NOOBJ,
                      RESERVED_NAMES, GROUNDS, CLASH, COUNT_NEIGHBOURS,
                      countphrase, ROW, COUNTROW, DO,
                      VESSEL_WHOLE, VESSEL_HAIRLINE, VESSEL_CRACKED,
                      GATE, CALENDAR, calendar_fewer_pages, TALLY, tally_to,
                      HOURGLASS, TROPHY_SHELF, RIBBON, QMARK,
                      SETTLEMENT_DOC, settlement_doc_cracked, FLAG,
                      BUILDING_SMALL, BUILDING_SM, SKY_OPEN, BANNER, SHADOW)

BRANDED = (5, 31)

# ---- one-off objects used once or twice, not worth promoting to clauses.py ----
NUMBER_FACEDOWN = ("one single flat rectangular plaque shape, lying face-down flat on the ground, "
                    "SOFT IVORY with wobbly black outlines, completely blank on its visible back with "
                    "nothing drawn or written on it")
NUMBER_FACEUP_EIGHT = ("the same rectangular plaque shape from the previous painting, now turned face-up, "
                       "standing upright, SOFT IVORY with wobbly black outlines, showing one single large "
                       "flat black numeral on its front face")
ALBUM_ICON = ("one single flat round disc shape, GOLDEN AMBER with wobbly black outlines, standing "
              "upright on its edge beside the pole, with a small solid black circle at its centre "
              "standing for the spindle hole")
TIMELINE = ("one single thin straight black horizontal line running the full width of the frame near "
            "its base, marked along its length with several small evenly spaced tick marks, with no "
            "numbers or writing anywhere on it")

SIX = RESERVED_NAMES  # unused placeholder guard import check


def PLATFORM_TALL(desc):
    return ("a single narrow tall flat platform block, WARM TERRACOTTA with wobbly black outlines, "
            "noticeably taller than an ordinary low stage, and standing on top of it " + desc)


# Each entry: (n, mode, body). mode is 'res' (names D.O.), 'nocast' (figures
# present, none named) or 'noobj' (no figures at all).
SCENES = [

(1, 'noobj', VESSEL_WHOLE + ", standing alone in the centre of the frame, completely smooth and "
    "unmarked"),

(2, 'nocast', COUNTROW("TWELVE", "twelve", "All twelve figures stand facing the viewer, whole and "
    "forward-facing, and behind them, smaller and to one side, stands " + VESSEL_WHOLE + ".")),

(3, 'noobj', VESSEL_HAIRLINE + ", standing alone in the centre of the frame."),

(4, 'noobj', NUMBER_FACEDOWN + ", lying alone in the centre of the frame, small and distant."),

(6, 'nocast', COUNTROW("TWELVE", "twelve", "All twelve figures stand facing the viewer, and " + QMARK
    + " floats in the air above the row, not touching it.")),

(7, 'nocast', "THE ROW: a single horizontal row of exactly TWELVE small figures standing shoulder to "
    "shoulder facing the viewer, all exactly the same height, all standing on one straight horizontal "
    "black ground line that runs the full width of the frame, split into two separate even clusters of "
    "exactly six figures each, with one clear gap between the two clusters and a single thin vertical "
    "black line drawn through the middle of that gap - count them carefully, twelve figures total, six "
    "in each cluster, not eleven and not thirteen total."),

(8, 'noobj', "a single wide flat stage platform, SAND-TONE WARM TAUPE with wobbly black outlines, split "
    "down the exact middle by one thin vertical beam of light, with one single small spotlight circle "
    "shining on each half of the platform, the two spotlights equally bright."),

(9, 'noobj', tally_to("about one third") + ", with " + CALENDAR + " standing apart to one side,  "
    "representing a long stretch of years since the last climb this high."),

(10, 'nocast', COUNTROW("TWELVE", "twelve", "Three of the figures, at one end of the row, have turned "
    "away from the others and are walking toward " + SETTLEMENT_DOC + " standing at the frame's edge; "
    "the other nine still face the viewer.")),

(11, 'nocast', COUNTROW("NINE", "nine", "with three empty gaps left along the row where figures used "
    "to stand, each gap a bare patch of the ground line with nothing drawn in it.")),

(12, 'nocast', COUNTROW("NINE", "nine", "and " + QMARK + " floats in the air above the row, not "
    "touching it.")),

(13, 'noobj', "a row of exactly THREE flat vertical GOLDEN AMBER bars standing side by side on a plain "
    "black baseline, all three reaching the same great height near the top of the frame - count them "
    "carefully, three bars, not two and not four."),

(14, 'noobj', TROPHY_SHELF + ", and standing apart from it, not touching it, " + RIBBON + "."),

(15, 'nocast', PLATFORM_TALL("the row of exactly NINE small figures standing shoulder to shoulder on "
    "top of it, facing the viewer, all exactly the same height - count them carefully, nine figures, "
    "not eight and not ten.")),

(16, 'noobj', GATE + ", small and distant in the frame, with wide empty space all around it."),

(17, 'noobj', GATE + ", large and centred in the frame, its two leaves shut tight."),

(18, 'nocast', COUNTROW("NINE", "nine", "standing facing " + GATE + ", which stands shut in front of "
    "them, with empty space between the row and the gate.")),

(19, 'nocast', COUNTROW("NINE", "nine", "standing at one side of the frame, with a wide open, "
    "completely empty space stretching out ahead of them toward the opposite edge.")),

(20, 'noobj', HOURGLASS + ", standing alone in the centre of the frame, nothing else in the frame at "
    "all."),

(21, 'nocast', COUNTROW("NINE", "nine", "with exactly TWO of the nine figures, side by side, turned "
    "away from the viewer to face the background instead, as if about to depart, while the other "
    "seven still face the viewer; and " + CALENDAR + " stands to one side.")),

(22, 'nocast', "one single figure stands alone, turned to face the viewer, and beside it stands "
    + calendar_fewer_pages("one", "one") + ", the very last page remaining."),

(23, 'nocast', COUNTROW("NINE", "nine", "glowing only faintly, dim and faded; and at the far edge of "
    "the frame, clearly separate from the row, a loose small cluster of different, unfamiliar figures "
    "is gathered - no particular number is intended for that distant cluster.")),

(24, 'nocast', COUNTROW("NINE", "nine", "all nine figures standing under noticeably brighter, more "
    "colourful light than in the previous painting.")),

(25, 'noobj', tally_to("nearly the full height") + ", and " + FLAG + " planted upright beside it."),

(26, 'noobj', NUMBER_FACEDOWN + ", larger and closer to the viewer than in the previous painting, but "
    "still lying face-down, still unrevealed."),

(27, 'noobj', tally_to("the full height for the first time") + ", and " + ALBUM_ICON + "."),

(28, 'noobj', NUMBER_FACEUP_EIGHT + ". " + WORDS("8")),

(29, 'noobj', NUMBER_FACEUP_EIGHT + ", large and centred, standing above " + TIMELINE + " near the "
    "base of the frame. " + WORDS("8")),

(30, 'noobj', VESSEL_CRACKED + ", standing alone in the centre of the frame."),

(32, 'noobj', VESSEL_CRACKED + ", and " + FLAG + " planted upright beside it."),

(33, 'nocast', COUNTROW("NINE", "nine", "with one single thin black crack-line running straight down "
    "through the exact middle of the row itself, from top to bottom, splitting it visually into two "
    "sides without removing anyone from it.")),

(34, 'nocast', COUNTROW("NINE", "nine", "with three of the figures, at one end, enclosed together by a "
    "single thin dotted black line drawn loosely around just the three of them, stepping away from the "
    "row toward " + SETTLEMENT_DOC + " standing at the frame's edge.")),

(35, 'nocast', "THE THREE: exactly three small figures standing apart together on one side of the "
    "frame, and " + SETTLEMENT_DOC + " standing closed and whole on the other side, with clear empty "
    "space between the three figures and the row they stepped away from - count them carefully, three "
    "figures, not two and not four."),

(36, 'noobj', settlement_doc_cracked() + ", and " + FLAG + " landing upright beside it, tilted toward "
    "it."),

(37, 'res', COUNTROW("SIX", "six", "no two of the six figures share the same hairstyle or pose, so "
    "each one reads as a visibly distinct individual, and one of the six is " + DO + ".")),

(38, 'nocast', COUNTROW("SIX", "six", "with one additional figure, separate from the row, walking "
    "toward it from a small gap at the frame's edge; and at the opposite edge, three other figures "
    "stand apart together, facing away from the row, not part of it.")),

(39, 'nocast', COUNTROW("SIX", "six", "standing in uneven light, noticeably brighter on one side of "
    "the frame and dimmer on the other.")),

(40, 'noobj', tally_to("about three fifths of the height, visibly lower than its tallest previous "
    "climb")),

(41, 'noobj', BANNER + ", standing on one side of the frame, and on the other side, " + SHADOW
    + ", with clear space between them."),

(42, 'nocast', COUNTROW("SIX", "six", "with one single thin black line still running through the "
    "middle of the row, but all six figures stand together on one unbroken ground line, all facing the "
    "same direction.")),

(43, 'nocast', COUNTROW("SIX", "six", "each of the six figures connected by its own short thin black "
    "line to a separate small distant " + BUILDING_SMALL + " behind it, and one single thicker black "
    "line still running along the ground, connecting all six figures to the centre of the frame.")),

(44, 'res', DO + " stands with one foot already inside the doorway of " + BUILDING_SMALL + ", the rest "
    "of his body still turned back over his shoulder toward the row of five other small figures, "
    "visible small and distant behind him."),

(45, 'nocast', COUNTROW("SIX", "six", "standing together, and above and behind them is " + SKY_OPEN
    + ".")),

(46, 'nocast', "Standing apart from a row of six figures, with a clear gap between them, is a second, "
    "separate row of exactly FIVE figures - count them carefully, five figures, not four and not six - "
    "each of the five also connected by its own short thin black line to a separate small distant "
    + BUILDING_SMALL + " behind it, with one thicker black line running beneath all five, the same as "
    "the row of six beside it."),

(47, 'nocast', "Two separate rows of small figures stand near each other, one of exactly SIX and one of "
    "exactly FIVE - count them carefully - with " + BUILDING_SM + " drifting past in the background "
    "behind both of them, rendered pale and faint rather than solid, as though passing through rather "
    "than standing fixed."),

(48, 'noobj', VESSEL_CRACKED + ", standing alone in the centre of the frame, whole and still standing."),

(49, 'noobj', GATE + ", shut, with one single small bright circle glowing steadily just beyond it, "
    "visible through the narrow gap between the gate's two leaves."),

(50, 'nocast', COUNTROW("SIX", "six", "with one single thin black line still running through the "
    "middle of the row, and behind the row stands " + tally_to("nearly the full height") + ".")),

(51, 'noobj', "two large flat black words stacked one above the other, filling most of the frame, "
    "standing above " + TIMELINE + " near the base of the frame."),

(52, 'nocast', COUNTROW("SIX", "six", "all six figures turned slightly outward, toward the viewer, "
    "with open empty space left in the foreground of the composition.")),

]

# Per-scene override of the word-whitelist clause: default is NOWORDS; a few
# beats pin an exact, deliberate exception instead.
WORDS_OVERRIDE = {
    28: WORDS("8"),
    29: WORDS("8"),
    51: WORDS("WE ARE ONE"),
}


def _colours_in(body):
    return [c for c in RESERVED_NAMES if c in body]


def _clean(g, drawn):
    return not any(c in CLASH.get(g, []) for c in drawn)


def bgof(body, pos):
    slot = pos % len(GROUNDS)
    drawn = _colours_in(body)
    g = GROUNDS[slot]
    if _clean(g, drawn):
        return g
    for alt in GROUNDS:
        if _clean(alt, drawn):
            return alt
    raise AssertionError(f"no clean ground for {drawn!r}")


GUARDS = {'res': lambda: RES(), 'nocast': lambda: NOCAST(), 'noobj': lambda: NOOBJ()}


def compose(n, mode, body, pos):
    bg = bgof(body, pos)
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


BUILT = [(n, mode, body, *compose(n, mode, body, pos))
         for pos, (n, mode, body) in enumerate(SCENES)]

# bin/check_frames.py reads scenes.S as (n, ..., body-or-text).
S = [(n, text) for n, mode, body, bg, text in BUILT]
