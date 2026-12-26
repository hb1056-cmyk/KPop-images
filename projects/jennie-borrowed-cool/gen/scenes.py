# -*- coding: utf-8 -*-
"""The 54 scenes. Edit here; 03-scenes.md is generated and must not be hand-edited.

Fixed grid, 10s. Frame N starts at (N-1)*10s.

The spine is WHICH OF THE TWO IS TALLER. One charcoal slab for the fashion
house, one figure for her, and the only thing that changes across the video is
which of them is the larger object in the frame: the slab at more than twice her
height before the handover, no more than half her height after it.
gen_scenes.py asserts the height never goes back.
"""
from clauses import *

S = []

def add(n, bg, body, people=True):
    art = "an" if bg[0] in "aeiou" else "a"
    lead = f"A plain scene on {art} {bg.upper()} background"
    lead += "." if people else " with no people in it at all."
    S.append((n, " ".join(f"{lead} {body} {SPARSE} {FB(bg)} {NOWORDS}".split())))

LAYOUT = {}

def addslab(n, bg, layout, height):
    """A device frame. Records WHICH of the six layouts was used, so the audit
    reads the fact instead of trying to recover it from the prose - where LEAD
    and the slab are both clause constants and subtract to the same skeleton."""
    LAYOUT[n] = layout.__name__
    add(n, bg, f"""{layout(height())}. {FIG} {RES()}""")


def SLABOF(state):
    """The slab, always with its invariant attached, always with its height stated."""
    return f"{SLAB}. {state}. {SLAB_FIXED}"

def BEFORE():
    return SLABOF(TALL)

def AFTER():
    return SLABOF(SHORT)

# The six slab layouts. The device frames are deliberately austere - one figure,
# one slab, nothing else - because TALL and SHORT both say "the larger of the two
# objects in this drawing", and a third object would make that sentence false.
# Eighteen austere frames would drift into one another if they were also
# composed alike, so each layout is used once before any is used twice, and the
# audit refuses two slab frames in a row.
def L1(h):
    return (f"Standing at the FAR LEFT of the frame is {LEAD}. Standing at the FAR RIGHT of the "
            f"frame, with a wide clear gap between them, is {h}")

def L2(h):
    return (f"Standing at the FAR LEFT of the frame is {h}. Standing at the FAR RIGHT of the frame, "
            f"with a wide clear gap between them, is {LEAD}")

def L3(h):
    return (f"Standing in the CENTRE of the frame is {h}. Standing immediately to its LEFT is {LEAD}")

def L4(h):
    return (f"Standing in the CENTRE of the frame is {h}. Standing immediately to its RIGHT is {LEAD}")

def L5(h):
    return (f"Standing in the CENTRE of the frame is {LEAD}. Standing immediately to her LEFT is {h}")

def L6(h):
    return (f"Standing in the CENTRE of the frame is {LEAD}. Standing immediately to her RIGHT is {h}")

THREE_EMBLEMS = ("exactly THREE emblems of the same size, each one a single neat CHARCOAL GRAPHITE "
                 "GREY ring with a smaller solid CHARCOAL GRAPHITE GREY disc centred inside it, "
                 "evenly spaced and clear of one another, and none of them carrying any letters, "
                 "words or numbers. Count them carefully: three emblems, not two and not four")

UNIFORM_ROW = ("a single horizontal row of exactly FIVE small plain figures standing shoulder to "
               "shoulder facing the viewer, evenly spaced, all exactly the same height, all wearing "
               "jackets of ONE SINGLE identical colour as one another so the row reads as a uniform, "
               "all standing on one straight horizontal black ground line that runs the full width of "
               "the frame. Count them carefully: five figures, not four and not six")

LONGROW = ("a long single horizontal row of MANY small plain figures standing shoulder to shoulder "
           "facing the viewer, evenly spaced and all exactly the same height, all standing on one "
           "straight horizontal black ground line that runs the full width of the frame")

# ------------------------------------------------------------- the cold open
# No slab anywhere in the opening. Scenes 1 to 6 preview the 2023 answer, and
# the device's AFTER state is that answer, so putting a short slab here would
# give the ending away fifteen frames before the video has earned it. The device
# is introduced with the history at scene 9 instead.

add(1, "warm cream", f"""Standing alone on the LEFT of the frame is {LEAD}. Floating clear of her on the RIGHT of the frame is {EMBLEM}. {FIG} {RES()}""")

add(2, "sand beige", f"""Standing alone on the RIGHT of the frame is {LEAD}. Floating clear of her on the LEFT of the frame, level with her head, is {EMBLEM_HAND}. {FIG} {RES()}""")

add(3, "oatmeal", f"""Standing on the LEFT of the frame is {BUILDING}. Floating clear of it on the RIGHT of the frame is {EMBLEM}. {NOOBJ()}""", people=False)

add(4, "warm taupe", f"""Standing one clear step forward in the CENTRE of the frame is {LEAD}. Standing in a row behind her, further back and drawn smaller, are {PLAIN("three", " standing shoulder to shoulder, evenly spaced and all exactly the same height")} {FIG} {RES()}""")

add(5, "pale stone", f"""Standing alone on the LEFT of the frame is {LEAD}. Filling the RIGHT of the frame, clear of her, is {LONGROW}. {FIG} {RES()}""")

add(6, "soft ivory", f"""Standing alone in the exact CENTRE of the frame, drawn large, is {LEAD}. She is the only figure in the whole image and the rest of the frame is empty. {FIG} {RES()}""")

# BRANDED INTRO window. Generic by rule: no named cast, no device.
add(7, "warm cream", f"""{ROWOF("three")} {COUNTED("three", "figures")} {FIG} {NOCAST()}""")

# ------------------------------------------- 2016 to 2023: the house is larger

add(8, "sand beige", f"""Standing in one row across the centre of the frame are {LEAD} and, beside her, {MEMBERS("three")}. There are exactly four figures in the whole image. {COUNTED("four", "figures")} {FIG} {RES()}""")

addslab(9, "oatmeal", L1, BEFORE)

add(10, "warm taupe", f"""Standing in the CENTRE of the frame is {LEAD}. Floating clear above her head is {EMBLEM}. {FIG} {RES()}""")

addslab(11, "pale stone", L2, BEFORE)

add(12, "soft ivory", f"""Standing alone on the LEFT of the frame is {LEAD}. Arranged in one vertical column on the RIGHT of the frame, clear of her, is {THREE_EMBLEMS}. {FIG} {RES()}""")

addslab(13, "warm cream", L3, BEFORE)

add(14, "sand beige", f"""Standing on the RIGHT of the frame is {LEAD}. Standing in one row on the LEFT of the frame, all facing her, are {PLAIN("three", " standing shoulder to shoulder, evenly spaced and all exactly the same height")} {FIG} {RES()}""")

addslab(15, "oatmeal", L4, BEFORE)

add(16, "warm taupe", f"""Standing in one row on the LEFT of the frame are {PLAIN("three", " shoulder to shoulder and all exactly the same height")}. Floating clear of them on the RIGHT of the frame is {EMBLEM}. {COUNTED("three", "figures")} {FIG} {NOCAST()}""")

addslab(17, "pale stone", L5, BEFORE)

add(18, "soft ivory", f"""Standing alone on the LEFT of the frame is {LEAD}. Laid out in one neat row on the RIGHT of the frame, clear of her, is {GARMENTS("three")}. {FIG} {RES()}""")

# The last tall slab, in the window immediately before the handover.
addslab(19, "warm cream", L6, BEFORE)

add(20, "sand beige", f"""Laid out in one neat row across the centre of the frame is {GARMENTS("three")}. {NOOBJ()}""", people=False)

# ------------------------------------------------ THE TURN: she becomes larger
# Scene 21 is the window in which the logo is redrawn in her handwriting. The
# audit refuses to build if the first short slab lands anywhere else.

addslab(21, "oatmeal", L1, AFTER)

add(22, "warm taupe", f"""Standing on the RIGHT of the frame is {LEAD}. Floating clear of her on the LEFT of the frame is {EMBLEM_HAND}. {FIG} {RES()}""")

addslab(23, "pale stone", L2, AFTER)

add(24, "soft ivory", f"""Standing alone in the CENTRE of the frame is {LEAD}. Floating clear of her on the RIGHT of the frame is {GARMENT}. {FIG} {RES()}""")

addslab(25, "warm cream", L3, AFTER)

add(26, "sand beige", f"""Standing on the LEFT of the frame is {LEAD}. Standing on the RIGHT of the frame, clear of her, is {BUILDING}. {FIG} {RES()}""")

add(27, "oatmeal", f"""Standing in the CENTRE of the frame is {BUILDING}. Standing in one row in front of it, lower down and drawn smaller, are {PLAIN("three", " standing shoulder to shoulder, evenly spaced and all exactly the same height")} {FIG} {NOCAST()}""")

add(28, "warm taupe", f"""Standing in one row on the LEFT of the frame is {MEMBERS("three")}. Standing apart from them on the RIGHT of the frame, with a clear gap between, is {LEAD}. There are exactly four figures in the whole image. {FIG} {RES()}""")

addslab(29, "pale stone", L4, AFTER)

add(30, "soft ivory", f"""Standing on the LEFT of the frame is {LEAD}. Standing on the RIGHT of the frame, facing her, is {PLAIN("one")}. There are exactly two figures in the whole image. {FIG} {RES()}""")

add(31, "warm cream", f"""Standing alone on the LEFT of the frame is {LEAD}. Floating clear of her on the RIGHT of the frame is {NOTES}. {FIG} {RES()}""")

addslab(32, "sand beige", L5, AFTER)

add(33, "oatmeal", f"""Standing one clear step forward in the CENTRE of the frame is {LEAD}. Filling the space behind her, further back and drawn smaller, is {LONGROW}. {FIG} {RES()}""")

add(34, "warm taupe", f"""{ROWOF("three")} {COUNTED("three", "figures")} {FIG} {NOCAST()}""")

addslab(35, "pale stone", L6, AFTER)

add(36, "soft ivory", f"""Standing in one row across the centre of the frame are {LEAD} and, beside her, {MEMBERS("three")}. There are exactly four figures in the whole image. {COUNTED("four", "figures")} {FIG} {RES()}""")

addslab(37, "warm cream", L1, AFTER)

add(38, "sand beige", f"""Standing alone in the CENTRE of the frame, drawn large, is {LEAD}. Floating clear above her head is {EMBLEM_HAND}. {FIG} {RES()}""")

addslab(39, "oatmeal", L2, AFTER)

add(40, "warm taupe", f"""Filling the centre of the frame is {LONGROW}. {FIG} {NOCAST()}""")

add(41, "pale stone", f"""Standing on the LEFT of the frame is {BUILDING}. Filling the RIGHT of the frame, clear of it, is {LONGROW}. {FIG} {NOCAST()}""")

addslab(42, "soft ivory", L3, AFTER)

add(43, "warm cream", f"""Standing in the CENTRE of the frame is {LEAD}. Standing in a row with her, TWO on her LEFT and TWO on her RIGHT, are {PLAIN("four", ", all of them turned to face her")} {FIG} {RES()}""")

add(44, "sand beige", f"""Standing alone at the FAR RIGHT of the frame is {LEAD}. She is the only figure in the whole image and the whole LEFT of the frame is empty. {FIG} {RES()}""")

addslab(45, "oatmeal", L4, AFTER)

add(46, "warm taupe", f"""{UNIFORM_ROW}. {FIG} {NOCAST()}""")

add(47, "pale stone", f"""Standing on the LEFT of the frame is {BUILDING}. Standing alone on the RIGHT of the frame, clear of it, is {PLAIN("one")}. That is the only figure in the whole image. {FIG} {NOCAST()}""")

# THE COMPARISON FRAME. The before and the after in one image, so the reversal
# exists inside a single picture and not only across the edit. Excluded from the
# monotonic walk and checked separately.
add(48, "soft ivory", f"""The frame is divided into two halves, side by side, with a clear gap down the middle and nothing drawn in the gap. In the LEFT half: {SLAB}, and {TALL}, with {LEAD} standing beside it. In the RIGHT half: a second slab identical to the first in every respect except its height, and {SHORT}, with a second figure in a DEEP MAGENTA jacket standing beside it, identical to the first. There are exactly TWO slabs and exactly TWO figures in the whole image. {COUNTED("two", "slabs")} {SLAB_FIXED} {SAME_FIGURE} {FIG} {RES()}""")

add(49, "sand beige", f"""Laid out in one neat row on the LEFT of the frame is {GARMENTS("three")}. Standing alone on the RIGHT of the frame, clear of them, is {LEAD}. {FIG} {RES()}""")

# THE BOOKEND. Byte-identical to scene 1, which the audit asserts. The grid
# decides the cut points, so a bookend only exists here if it is written in.
add(50, "warm cream", f"""Standing alone on the LEFT of the frame is {LEAD}. Floating clear of her on the RIGHT of the frame is {EMBLEM}. {FIG} {RES()}""")

add(51, "oatmeal", f"""Standing on the LEFT of the frame is {EMBLEM}. Standing on the RIGHT of the frame, clear of it and drawn at the same size, is {EMBLEM_HAND}. {NOOBJ()}""", people=False)

addslab(52, "warm taupe", L5, AFTER)

# BRANDED SIGN-OFF windows. Generic by rule: no named cast, no device.
add(53, "pale stone", f"""{ROWOF("three")} {COUNTED("three", "figures")} {FIG} {NOCAST()}""")

add(54, "soft ivory", f"""Filling the centre of the frame is {LONGROW}. {FIG} {NOCAST()}""")
