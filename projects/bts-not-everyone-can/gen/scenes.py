# -*- coding: utf-8 -*-
"""The 79 scenes. Edit here; 03-scenes.md is generated and must not be hand-edited.

Fixed grid, 10s. Frame N starts at (N-1)*10s.

The spine is TWO TRAYS, ONE DISC, AND WHICH TRAY THE DISC IS IN. The Grammys'
entry system limits a track to one performance category, so the new Asian Pop
category and Best Pop Duo or Group Performance are mutually exclusive for the
same song. That line is the whole argument of the script, so it is the whole
device: two identical trays, and a disc that can be in one of them or in
neither, but never in both. Two discs appear exactly once, in the section about
the two groups that entered, because entering two songs in two categories is
the rule working rather than a loophole.

gen_scenes.py refuses to build if the drawing could ever contradict that rule.
"""
from clauses import *

S = []

def add(n, bg, body, people=True):
    art = "an" if bg[0] in "aeiou" else "a"
    lead = f"A plain scene on {art} {bg.upper()} background"
    lead += "." if people else " with no people in it at all."
    S.append((n, " ".join(f"{lead} {body} {SPARSE} {FB(bg)} {NOWORDS}".split())))

LAYOUT = {}
STATE = {}

# Keyed by the clause text itself, so a state can only be recorded under a name
# the clauses module actually defines.
STATE_NAMES = {IN_LEFT: 'IN_LEFT', IN_RIGHT: 'IN_RIGHT',
               OUTSIDE: 'OUTSIDE', BOTH: 'BOTH'}

def TRAYSOF(state):
    """The pair, always with its invariant attached, always with its state stated."""
    disc = DISCS_TWO if state == BOTH else DISC
    return f"{TRAYS}. ALSO IN THIS DRAWING: {disc}. {state}. {TRAYS_FIXED}."

def addtray(n, bg, layout, state, who=None):
    """A device frame. Records WHICH layout and WHICH state were used, so the
    audit reads the facts instead of trying to recover them from prose - where
    the trays, the disc, the state and the figure are all clause constants and
    subtract to the same skeleton."""
    LAYOUT[n] = layout.__name__
    STATE[n] = STATE_NAMES[state]
    add(n, bg, layout(TRAYSOF(state), who), people=who is not None)

# ---- the nine tray layouts ----
#
# NOT THE PREVIOUS PROJECT'S RULE. jennie-borrowed-cool required each of its six
# layouts to be used once before any repeat and refused two device frames in a
# row, because its device was one figure and one object and eighteen such frames
# would have drifted into one another. This device is richer - two trays, a disc,
# sometimes a building, sometimes a figure - and the rule section genuinely needs
# consecutive device frames, because the clearest statement of "one song, one
# slot" is the same trays twice with the disc moved. So the rule here is that
# ALL NINE LAYOUTS GET USED, and that no two consecutive device frames share BOTH
# their layout and their state. Scenes 27 and 28 are exactly that pair.

def T1(h, w):
    assert w is None
    return f"Standing in the CENTRE of the frame, with clear empty space on both sides, are {h} {NOOBJ()}"

def T2(h, w):
    return (f"Standing on the LEFT of the frame are {h} Standing on the RIGHT of the frame, clear of "
            f"the trays with a wide gap between, is {w} {FIG} {RES()}")

def T3(h, w):
    return (f"Standing on the RIGHT of the frame are {h} Standing on the LEFT of the frame, clear of "
            f"the trays with a wide gap between, is {w} {FIG} {RES()}")

def T4(h, w):
    return (f"Standing in the CENTRE of the frame are {h} Standing immediately to the LEFT of the "
            f"trays is {w} {FIG} {RES()}")

def T5(h, w):
    return (f"Standing in the CENTRE of the frame are {h} Standing immediately to the RIGHT of the "
            f"trays is {w} {FIG} {RES()}")

def T6(h, w):
    assert w is None
    return (f"Standing on the LEFT of the frame is {BUILDING}. Standing on the RIGHT of the frame, "
            f"clear of the building, are {h} {NOOBJ()}")

def T7(h, w):
    assert w is None
    return (f"Standing on the LEFT of the frame are {h} Standing well clear of the trays on the "
            f"RIGHT of the frame is {SLOTS('three')}. {NOOBJ()}")

def T8(h, w):
    assert w is None
    return (f"Standing along the LEFT of the frame is {BUILDINGS('four')}. Standing on the RIGHT of "
            f"the frame, clear of the buildings, are {h} {NOOBJ()}")

def T9(h, w):
    """The thesis frame: the same two trays, and the two acts on either side of
    them. The only frame in the set that puts both reserved colours beside the
    device."""
    return (f"Standing in the CENTRE of the frame are {h} Standing at the FAR LEFT of the frame is "
            f"{ACT}. Standing at the FAR RIGHT of the frame is {w} {FIG} {RES()}")


# ---- backgrounds ----
#
# Six free colours cycled, which guarantees no scene shares a background with
# the next. Two overrides: scene 77 is the closing half of the bookend and must
# match scene 1 byte for byte, and scene 76 is moved off its cycle colour
# because without that it would have been byte-identical to scene 58 - a
# duplicate pair the bookend assertion would then have had to tolerate. None of
# the object colours - charcoal, gold, white, deep indigo, grass green - is on
# the free list, so a figure or object can never land on its own background.
FREE_LIST = [c.strip() for c in FREE.split(',')]
BG_OVERRIDE = {76: 'soft ivory', 77: 'warm cream'}

# THE DEVICE NEVER SITS ON WARM TAUPE, and this is a measured rule rather than
# a taste. The gold disc is small and warm, and warm taupe is the ONLY free
# colour that renders as a mid-tone: across the first pass the six backgrounds
# measured 194-242 in modal luminance and warm taupe measured 141-178. On the
# one device frame where the model happened to draw the disc pale, that
# combination put its gold at 0.02% of the frame - the frame checker read it as
# ABSENT, correctly, while the disc is plainly visible to a person. That is
# docs/prompting.md 28 exactly: a pale reserved colour drowning against a
# background close to it in tone, found by pixel sampling and not by eye.
#
# Four other device frames on warm taupe measured 0.8-2.6% and would have
# passed, so this costs four regenerations that were not strictly necessary.
# They were done anyway, because a rule the shipped frames do not obey is not a
# rule - the doc and the images have to agree.
# Declared rather than read from LAYOUT, because bg(n) is evaluated as an
# ARGUMENT to addtray(n, ...) and LAYOUT is therefore still empty when it runs.
# gen_scenes.py asserts this set equals the frames addtray actually built, so
# the declaration cannot drift from the scenes.
DEVICE_FRAMES = {1, 18, 27, 28, 29, 30, 34, 35, 36, 37, 40, 42, 43, 45, 46, 50,
                 60, 61, 62, 69, 70, 71, 72, 73, 74, 77}
DEVICE_SAFE = 'pale stone'
def bg(n):
    if n in BG_OVERRIDE:
        return BG_OVERRIDE[n]
    c = FREE_LIST[(n - 1) % 6]
    if c == 'warm taupe' and n in DEVICE_FRAMES:
        return DEVICE_SAFE
    return c

# =========================================================== the cold open
# The device opens the video in its OUTSIDE state - both trays empty, the disc
# on the ground between them - because that is literally the news: the award
# exists, and the act it looked built for is not in it. Nothing is placed in a
# tray until scene 27, where the script explains that placing it is a choice.

addtray(1, bg(1), T3, OUTSIDE, ACT)

add(2, bg(2), f"""Standing at the FAR LEFT of the frame is {BUILDING}. Standing at the FAR RIGHT of the frame, with a wide clear gap between them and turned to face away from the building, is {ACT}. {FIG} {RES()}""")

add(3, bg(3), f"""Standing at the FAR LEFT of the frame is {ACT}. Standing along the RIGHT of the frame, clear of the figure, is {BUILDINGS("four")}. {FIG} {RES()}""")

add(4, bg(4), f"""Lying in the CENTRE of the frame, drawn large with clear empty space all around it, is {BOOK}. {NOOBJ()}""", people=False)

# Scene 5 holds the channel intro. docs/prompting.md 6b says the branded spans
# get no scene of their own, and docs/fixed-grid-mode.md says every window gets
# a slot anyway - so this window gets a neutral institutional frame carrying no
# named cast and no device, and the editor drops the channel's own visuals over
# it. The window straddles: the second half of it is the June announcement.
add(5, bg(5), f"""Standing in the CENTRE of the frame, drawn large with clear empty space on both sides, is {BUILDING}. {NOOBJ()}""", people=False)

add(6, bg(6), f"""Standing in the CENTRE of the frame is {SLOTS("five", "the FIFTH bar from the left")}. {NOOBJ()}""", people=False)

add(7, bg(7), f"""Standing on the LEFT of the frame is {BUILDING}. Filling the RIGHT of the frame, clear of the building, is {CROWD()}. {FIG} {NOCAST()}""")

add(8, bg(8), f"""Lying in the CENTRE of the frame is {BOOK}. Standing immediately to the RIGHT of it is {PLAIN("one")} {FIG} {NOCAST()}""")

add(9, bg(9), f"""Standing in the CENTRE of the frame is {BARS("one", "one")}. {NOOBJ()}""", people=False)

add(10, bg(10), f"""Standing on the LEFT of the frame is {BUILDING}. Standing on the RIGHT of the frame, with a wide clear gap between them, is {ONEBAR}. {NOOBJ()}""", people=False)

add(11, bg(11), f"""Standing in the CENTRE of the frame is {BUILDING}. Standing in a row along the LEFT of the frame, clear of the building, are {PLAIN("three", " standing shoulder to shoulder and all exactly the same height")} {FIG} {NOCAST()}""")

# The one window where the row of seven is unavoidable: the script says all
# seven posted. Kept to the LEFT of the frame rather than spread across it,
# because docs/prompting.md records a symmetric arrangement beating an explicit
# count line, and seven is the number the narration speaks.
add(12, bg(12), f"""Occupying the LEFT-HAND SIDE of the frame is {SEVEN()} Standing on the RIGHT of the frame, clear of the row, is {BUILDING}. {FIG} {RES()}""")

add(13, bg(13), f"""Standing alone in the exact CENTRE of the frame, drawn large, is {ACT}. It is the only figure in the whole image and the rest of the frame is empty. {FIG} {RES()}""")

add(14, bg(14), f"""Standing at the FAR LEFT of the frame is {ACT}. Standing at the FAR RIGHT of the frame, with a wide clear gap between them, is {BUILDING}. {FIG} {RES()}""")

add(15, bg(15), f"""Standing along the LEFT of the frame is {SLOTS("five")}. Standing at the FAR RIGHT of the frame, well clear of the bars and not touching any of them, is {ACT}. {FIG} {RES()}""")

add(16, bg(16), f"""Standing at the FAR LEFT of the frame is {ACT}. Standing in a row along the RIGHT of the frame are {PLAIN("three", " standing shoulder to shoulder and all exactly the same height")} {FIG} {RES()}""")

add(17, bg(17), f"""Filling the LEFT of the frame is {CROWD()}. Standing by itself at the FAR RIGHT of the frame, separated from the row by a wide clear gap, is {ACT}. {FIG} {RES()}""")

addtray(18, bg(18), T2, OUTSIDE, ACT)

# ================================================ why categories like this exist
add(19, bg(19), f"""Standing in the CENTRE of the frame is {BUILDING}. Standing in front of it, lower in the frame, is {CROWD()}. {FIG} {NOCAST()}""")

add(20, bg(20), f"""Standing on the LEFT of the frame is {BUILDING}. Standing on the RIGHT of the frame is {ONEBAR}. Standing immediately to the RIGHT of that bar is {PLAIN("one")} {FIG} {NOCAST()}""")

add(21, bg(21), f"""Filling the whole width of the frame is {CROWD()}. {FIG} {NOCAST()}""")

add(22, bg(22), f"""Filling the LEFT of the frame is {CROWD()}. Standing by itself at the FAR RIGHT of the frame, separated from the row by a wide clear gap, is {PLAIN("one")} {FIG} {NOCAST()}""")

add(23, bg(23), f"""Standing on the LEFT of the frame is {BUILDING}. Standing in the CENTRE of the frame is {ONEBAR}. Standing on the RIGHT of the frame is {PLAIN("one")} {FIG} {NOCAST()}""")

add(24, bg(24), f"""Standing in the CENTRE of the frame is {BUILDING}. Floating clear above the building is {BUBBLE}. Standing immediately to the LEFT of the building is {PLAIN("one")} {FIG} {NOCAST()}""")

add(25, bg(25), f"""Standing on the LEFT of the frame is {BUILDING}. Standing on the RIGHT of the frame, clear of the building, is {SLOTS("five")}. {NOOBJ()}""", people=False)

add(26, bg(26), f"""Standing at the FAR RIGHT of the frame is {BUILDING}. Filling the LEFT of the frame is {CROWD(", and EVERY ONE OF THESE FIGURES IS FACING AND WALKING TOWARD THE RIGHT of the frame, in the same direction as one another, toward the building")}. {FIG} {NOCAST()}""")

# ================================================================== THE RULE
# Scenes 27 and 28 are the same picture with the disc moved, which is the whole
# argument in two frames. docs/prompting.md 8 applies: generate 28 from 27 in
# the same thread, back to back, rather than from scratch.
addtray(27, bg(27), T1, IN_LEFT)
addtray(28, bg(28), T1, IN_RIGHT)
addtray(29, bg(29), T6, IN_LEFT)
addtray(30, bg(30), T2, IN_RIGHT, ACT)

add(31, bg(31), f"""Standing in the CENTRE of the frame is {SLOTS("three")}. {NOOBJ()}""", people=False)

add(32, bg(32), f"""Standing at the FAR LEFT of the frame is {ACT}. Standing on the RIGHT of the frame, clear of the figure, is {SLOTS("three")}. {FIG} {RES()}""")

add(33, bg(33), f"""Standing at the FAR LEFT of the frame is {ACT}. Standing in the CENTRE of the frame is {ONEBAR}. Standing at the FAR RIGHT of the frame is {BUILDING}. {FIG} {RES()}""")

addtray(34, bg(34), T3, IN_RIGHT, ACT)
addtray(35, bg(35), T4, IN_RIGHT, ACT)
addtray(36, bg(36), T5, IN_LEFT, ACT)
addtray(37, bg(37), T6, IN_RIGHT)

# ================================================ the Academy's half-right answer
add(38, bg(38), f"""Standing on the LEFT of the frame is {BUILDING}. Floating clear above it is {BUBBLE}. {NOOBJ()}""", people=False)

add(39, bg(39), f"""Lying on the LEFT of the frame is {BOOK}. Floating clear of it on the RIGHT of the frame is {BUBBLE}. {NOOBJ()}""", people=False)

addtray(40, bg(40), T7, IN_LEFT)

add(41, bg(41), f"""Standing in the CENTRE of the frame, drawn large with clear empty space on both sides, is {SLOTS("three")}. {NOOBJ()}""", people=False)

addtray(42, bg(42), T2, IN_LEFT, ACT)
addtray(43, bg(43), T5, OUTSIDE, ACT)

# ============================================================ and not only them
add(44, bg(44), f"""Standing at the FAR LEFT of the frame is {ACT}. Standing at the FAR RIGHT of the frame is {BUILDING}. Standing immediately to the LEFT of that building is {PLAIN("one")} {FIG} {RES()}""")

addtray(45, bg(45), T2, OUTSIDE, ACT)
addtray(46, bg(46), T8, OUTSIDE)

add(47, bg(47), f"""Standing in a single row across the CENTRE of the frame is {BUILDINGS("four")}. {NOOBJ()}""", people=False)

add(48, bg(48), f"""Standing in a single row across the lower half of the frame is {BUILDINGS("four")}. Floating clear above the LEFTMOST building only is {BUBBLE}. {NOOBJ()}""", people=False)

add(49, bg(49), f"""Standing along the LEFT of the frame is {BUILDINGS("four")}. Standing at the FAR RIGHT of the frame, clear of the buildings, is {ACT}. {FIG} {RES()}""")

addtray(50, bg(50), T8, OUTSIDE)

# ================================================================= the numbers
add(51, bg(51), f"""Standing in the CENTRE of the frame is {BARS("one", "one", "MORE THAN FOUR TIMES")}. {NOOBJ()}""", people=False)

add(52, bg(52), f"""Filling the whole width of the frame is {CROWD()}. {FIG} {NOCAST()}""")

add(53, bg(53), f"""Lying in the CENTRE of the frame is {BOOK}. {NOOBJ()}""", people=False)

add(54, bg(54), f"""Standing in the CENTRE of the frame is {LADDER}. {NOOBJ()}""", people=False)

add(55, bg(55), f"""Standing in the CENTRE of the frame is {SLOTS("three", "the LEFT-HAND bar in the row")}. {NOOBJ()}""", people=False)

add(56, bg(56), f"""Standing at the FAR LEFT of the frame is {BUILDING}. Standing at the FAR RIGHT of the frame, separated from it by a wide empty gap that fills the middle of the picture, are {PLAIN("two", " standing shoulder to shoulder and both exactly the same height")} {FIG} {NOCAST()}""")

add(57, bg(57), f"""Standing in the CENTRE of the frame is {BUILDING}. Standing in a row on the LEFT of the frame, all of them turned to face the building, are {PLAIN("three", " standing shoulder to shoulder and all exactly the same height")} {FIG} {NOCAST()}""")

add(58, bg(58), f"""Standing in the CENTRE of the frame is {SLOTS("five", "the FIFTH bar from the left")}. {NOOBJ()}""", people=False)

# ======================================================== not everyone stayed away
add(59, bg(59), f"""Standing together in the CENTRE of the frame, drawn large, are {ENTRANTS("two")} {FIG} {RES()}""")

# The only three frames with two discs, and they arrive here rather than
# earlier, because two songs in two categories is the rule working exactly as
# written - which is the point of this section and would have read as a
# contradiction anywhere before it.
addtray(60, bg(60), T4, BOTH, ENTRANTS("two"))
addtray(61, bg(61), T1, BOTH)
addtray(62, bg(62), T5, BOTH, ENTRANTS("two"))

add(63, bg(63), f"""Standing on the LEFT of the frame are {ENTRANTS("two")} Filling the RIGHT of the frame, clear of them, is {CROWD()}. {FIG} {RES()}""")

# ============================================================= where you stand
add(64, bg(64), f"""Standing at the FAR LEFT of the frame is {ACT}. Standing at the FAR RIGHT of the frame, with a wide clear gap between them, are {ENTRANTS("two")} {FIG} {RES()}""")

add(65, bg(65), f"""Standing at the FAR LEFT of the frame is {ACT}. Filling the RIGHT of the frame, clear of the figure, is {CROWD()}. {FIG} {RES()}""")

add(66, bg(66), f"""Standing at the FAR LEFT of the frame is {ACT}. Standing at the FAR RIGHT of the frame is {BUILDING}. Floating clear above that building is {BUBBLE}. {FIG} {RES()}""")

add(67, bg(67), f"""Standing in the CENTRE of the frame is {PLAIN("one")} Floating clear above and to the RIGHT of that figure is {BUBBLE}. {FIG} {NOCAST()}""")

add(68, bg(68), f"""Standing on the LEFT of the frame is {ENTRANTS("one")} Standing on the RIGHT of the frame, clear of the figure, is {ONEBAR}. {FIG} {RES()}""")

addtray(69, bg(69), T3, OUTSIDE, ENTRANTS("one"))
addtray(70, bg(70), T2, OUTSIDE, ENTRANTS("three"))
addtray(71, bg(71), T4, IN_RIGHT, ENTRANTS("two"))
addtray(72, bg(72), T9, IN_LEFT, ENTRANTS("two"))

# ================================================================== the close
addtray(73, bg(73), T1, IN_LEFT)
addtray(74, bg(74), T7, IN_LEFT)

add(75, bg(75), f"""Standing in the CENTRE of the frame is {BUILDING}. Standing in front of it, lower in the frame, is {CROWD()}. {FIG} {NOCAST()}""")

add(76, bg(76), f"""Standing in the CENTRE of the frame is {SLOTS("five", "the FIFTH bar from the left")}. {NOOBJ()}""", people=False)

# The bookend. Byte-identical to scene 1 by construction, and read by eye on
# both occurrences, because a byte-identical bookend has needed four attempts to
# render the same way before now.
addtray(77, bg(77), T3, OUTSIDE, ACT)

# The sign-off, two windows of it. Branded: no named cast, no device.
add(78, bg(78), f"""Standing in the CENTRE of the frame, drawn large with clear empty space on both sides, is {BUILDING}. {NOOBJ()}""", people=False)

add(79, bg(79), f"""Filling the whole width of the frame is {CROWD()}. {FIG} {NOCAST()}""")
