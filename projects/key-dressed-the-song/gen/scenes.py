# -*- coding: utf-8 -*-
"""The 55 scenes. Edit here; 03-scenes.md is generated and must not be hand-edited.

Fixed grid, 10s. Frame N starts at (N-1)*10s.

The spine is WHOSE HAND IS ON THE HOOK. One hanger, one white jacket, and the
only thing that changes across the video is which figure is holding it: the
other figure early, the named figure from the moment the script dates the
permission. gen_scenes.py asserts the hand never goes back.
"""
from clauses import *

S = []

def add(n, bg, body, people=True):
    art = "an" if bg[0] in "aeiou" else "a"
    lead = f"A plain scene on {art} {bg.upper()} background"
    lead += "." if people else " with no people in it at all."
    S.append((n, " ".join(f"{lead} {body} {SPARSE} {FB(bg)} {NOWORDS}".split())))

def HANG(held):
    """The hanger, always with its invariant attached, always in a hand."""
    return f"{HANGER}, {held}. {HANGER_FIXED}"

def BEFORE(desc="held out toward him at arm's length"):
    return HANG(HELD_BY_OTHER(desc))

def AFTER(desc="held out away from him at arm's length"):
    return HANG(HELD_BY_NAMED(desc))

ARROWS = ("exactly THREE small plain solid black arrows of the same size, evenly spaced one above "
          "another, all pointing left toward him")

# ---------------------------------------------------------------- the cold open
# No hanger anywhere in the opening. The device is introduced with the history
# at scene 8, so the cold open cannot accidentally show the named figure holding
# the hook before the script has earned it.

add(1, "warm cream", f"""{UNIFORM_ROW}. {COUNTED("five", "figures")} There are exactly five figures in the row and they all wear the SAME single jacket colour as one another. {FIG} {NOCAST()}""")

add(2, "sand beige", f"""Standing in one row across the centre of the frame are {SOLOIST} and, beside him, {MEMBERS("four")}. There are exactly five figures in the whole image. {COUNTED("five", "figures")} {FIG} {RES()}""")

add(3, "oatmeal", f"""Standing alone on the LEFT of the frame is {SOLOIST}. Floating clear of him on the RIGHT of the frame is {ARROWS}. {COUNTED("three", "arrows")} {FIG} {RES()}""")

add(4, "warm taupe", f"""Standing one clear step forward in the centre of the frame is {SOLOIST}. Standing in a row behind him, further back and smaller, is {MEMBERS("four")}. There are exactly five figures in the whole image. {FIG} {RES()}""")

add(5, "pale stone", f"""Standing in one long row across the frame are many small plain figures, evenly spaced and all exactly the same height, all standing on one straight horizontal black ground line. Standing among them, in the row and at the same height as the rest, is {SOLOIST}. {FIG} {RES()}""")

add(6, "soft ivory", f"""Standing alone on the LEFT of the frame is one small plain figure. Standing in a close row on the RIGHT of the frame, facing him, are exactly FOUR small plain figures, all wearing the SAME single jacket colour as one another. {COUNTED("four", "figures")} {FIG} {NOCAST()}""")

# BRANDED INTRO window. Generic by rule: no named cast.
add(7, "warm cream", f"""{ROWOF("three")} {COUNTED("three", "figures")} {FIG} {NOCAST()}""")

# ------------------------------------------------------- 2008: he is handed it

add(8, "sand beige", f"""Standing on the RIGHT of the frame is {SOLOIST}. Standing on the LEFT of the frame, facing him, is one small plain figure. Between them is {BEFORE()} {FIG} {RES()}""")

add(9, "oatmeal", f"""Standing alone on the LEFT of the frame is {SOLOIST}. Standing in one row on the RIGHT of the frame, all facing him, are many small plain figures, evenly spaced and all exactly the same height. {FIG} {RES()}""")

add(10, "warm taupe", f"""{UNIFORM_ROW}. There are many figures in the row and they all wear the SAME single jacket colour as one another, so the row reads as one repeated look. {FIG} {NOCAST()}""")

add(11, "pale stone", f"""Standing alone in the centre of the frame is one small plain figure. He is the only figure in the whole image. In front of him is {BEFORE("held upright in front of him at arm's length")} {FIG} {NOCAST()}""")

add(12, "warm cream", f"""Standing on the LEFT of the frame is {BUILDING}. Standing on the RIGHT of the frame, clear of it, is one small plain figure, and in front of him is {BEFORE("held upright in front of him at arm's length")} {FIG} {NOCAST()}""")

add(13, "soft ivory", f"""Standing on the RIGHT of the frame is {SOLOIST}. Standing on the LEFT of the frame, facing him, is one small plain figure. Between them is {BEFORE()} {FIG} {RES()}""")

# ------------------------------------------------------------- the easy answer

add(14, "sand beige", f"""Standing alone on the LEFT of the frame is {SOLOIST}. Stacked on the RIGHT of the frame, clear of him, is one tall neat vertical stack of many plain WHITE folded rectangles of the same size, one on top of another, drawn flat with wobbly black outlines and no pattern and no detail. {FIG} {RES()}""")

add(15, "oatmeal", f"""Standing side by side across the centre of the frame are exactly TWO plain upright rectangular room shapes drawn with wobbly black outlines. The LEFT one is much the larger of the two and is filled with many small plain WHITE folded rectangles stacked in neat rows. The RIGHT one is much the smaller and is completely empty inside. {COUNTED("two", "room shapes")} {NOOBJ()}""", people=False)

add(16, "warm taupe", f"""Standing alone on the RIGHT of the frame is {SOLOIST}. Standing on the LEFT of the frame, clear of him, is one plain upright rectangular room shape drawn with wobbly black outlines, filled with many small plain WHITE folded rectangles stacked in neat rows. {FIG} {RES()}""")

add(17, "pale stone", f"""{ROWOF("five", ", and each one of the five is holding one small plain WHITE jacket shape in front of itself, drawn flat with wobbly black outlines")} {COUNTED("five", "figures")} {FIG} {NOCAST()}""")

add(18, "warm cream", f"""Standing on the LEFT of the frame is {BUILDING}. Standing on the RIGHT of the frame, clear of it, is one small plain figure, and in front of him is {BEFORE("held upright in front of him at arm's length")} {FIG} {NOCAST()}""")

add(19, "soft ivory", f"""Standing in one row across the RIGHT of the frame are {SOLOIST} and, beside him, {MEMBERS("four")}. Standing alone on the LEFT of the frame, facing them, is one small plain figure, and in front of him is {BEFORE("held upright in front of him at arm's length")} {FIG} {RES()}""")

add(20, "sand beige", f"""Standing on the RIGHT of the frame is {SOLOIST}, with both of his mitten hands straight down at his sides and touching nothing at all. Standing on the LEFT of the frame, facing him, is one small plain figure. Between them is {BEFORE()} {FIG} {RES()}""")

# --------------------------------------------- 2021: he dates it himself, 2015

add(21, "oatmeal", f"""Standing on the LEFT of the frame is {BUILDING}. Standing in one row on the RIGHT of the frame, clear of it, are {SOLOIST} and, beside him, {MEMBERS("four")}. There are exactly five figures in the whole image. {FIG} {RES()}""")

add(22, "warm taupe", f"""Standing on the RIGHT of the frame is {SOLOIST}. Standing on the LEFT of the frame, facing him, is one small plain figure. Held level between the two of them is {BEFORE("held out level between the two of them at arm's length")} {FIG} {RES()}""")

add(23, "pale stone", f"""Standing on the RIGHT of the frame is {SOLOIST}, with one of his mitten hands raised toward the hanger but NOT touching it, a clear gap of empty background between his hand and the hook. Standing on the LEFT of the frame, facing him, is one small plain figure. Between them is {BEFORE("held out toward him at arm's length")} {FIG} {RES()}""")

# ===================== THE TURN. From here the hook is in his own hand. =======

add(24, "warm cream", f"""Standing in the centre of the frame is {SOLOIST}, and in front of him is {AFTER("held upright in front of him at arm's length")} He is the only figure in the whole image. {FIG} {RES()}""")

add(25, "soft ivory", f"""Standing alone in the centre of the frame is {SOLOIST}. He is the only figure in the whole image, and his mitten hands are straight down at his sides. {FIG} {RES()}""")

add(26, "sand beige", f"""Standing on the RIGHT of the frame is {SOLOIST}, and in front of him is {AFTER("held upright in front of him at arm's length")} Standing in a close row on the LEFT of the frame, facing him, are exactly FOUR small plain figures, all wearing the SAME single jacket colour as one another. {COUNTED("four", "figures")} {FIG} {RES()}""")

add(27, "oatmeal", f"""Standing in the centre of the frame is {SOLOIST}, and in front of him is {AFTER("held upright in front of him at arm's length")} He is the only figure in the whole image. {FIG} {RES()}""")

add(28, "warm taupe", f"""Standing on the LEFT of the frame is {SOLOIST}, and in front of him is {AFTER()} Standing in one row on the RIGHT of the frame, facing him, is {MEMBERS("four")}. {FIG} {RES()}""")

add(29, "pale stone", f"""Standing alone in the centre of the frame is {SOLOIST}, and in front of him is {AFTER("held upright in front of him at arm's length")} He is the only figure in the whole image. {FIG} {RES()}""")

add(30, "warm cream", f"""Standing on the LEFT of the frame is {SOLOIST}, and in front of him is {AFTER("held upright in front of him at arm's length")} Floating clear of him on the RIGHT of the frame is {ARROWS}. {COUNTED("three", "arrows")} {FIG} {RES()}""")

add(31, "soft ivory", f"""Standing square to the viewer in the centre of the frame is {SOLOIST}, and in front of him is {AFTER("held upright in front of him at arm's length")} He is the only figure in the whole image. {FIG} {RES()}""")

add(32, "sand beige", f"""Standing in the centre of the frame is one tall neat vertical stack of many plain WARM CREAM flat rectangles of the same size, one on top of another, drawn flat with wobbly black outlines and no pattern and no detail. {NOOBJ()}""", people=False)

add(33, "oatmeal", f"""Standing in one long horizontal row across the centre of the frame are many small plain flat WARM CREAM rectangles of the same size, evenly spaced and all standing upright on one straight horizontal black ground line. Exactly ONE of them, well inside the row and not at either end, is drawn taller than all the others. {COUNTED("one", "taller rectangle")} {NOOBJ()}""", people=False)

add(34, "warm taupe", f"""Standing on the RIGHT of the frame is {BUILDING}. Standing on the LEFT of the frame, clear of it, is {SOLOIST}, and in front of him is {AFTER("held upright in front of him at arm's length")} {FIG} {RES()}""")

add(35, "pale stone", f"""Standing on the LEFT of the frame is {SOLOIST}, and in front of him is {AFTER()} Standing in one row on the RIGHT of the frame, facing him, is {MEMBERS("four")}. {FIG} {RES()}""")

add(36, "warm cream", f"""Standing in the centre of the frame is {SOLOIST}, and in front of him is {AFTER("held upright in front of him at arm's length")} He is the only figure in the whole image. {FIG} {RES()}""")

# ------------------------------------------------------------------ the armour

add(37, "sand beige", f"""Standing on the LEFT of the frame is {SOLOIST}. Floating clear of him on the RIGHT of the frame, arranged in one neat vertical column with a clear gap between each, are exactly THREE copies of {PLATE}. {COUNTED("three", "shoulder plate shapes")} {FIG} {RES()}""")

add(38, "oatmeal", f"""Arranged in one neat vertical column in the centre of the frame, with a clear gap between each, are exactly THREE copies of {PLATE}. {COUNTED("three", "shoulder plate shapes")} {NOOBJ()}""", people=False)

add(39, "warm taupe", f"""Standing in the centre of the frame is {SOLOIST}, and in front of him is {AFTER("held upright in front of him at arm's length")} He is the only figure in the whole image. {FIG} {RES()}""")

add(40, "soft ivory", f"""Standing on the LEFT of the frame is {SOLOIST}, and in front of him is {AFTER("held out away from him at full arm's length, as far from his body as his arm reaches")} He is the only figure in the whole image. {FIG} {RES()}""")

add(41, "pale stone", f"""Standing in the centre of the frame is {SOLOIST}, and in front of him is {AFTER("held upright in front of him at arm's length")} He is the only figure in the whole image. {FIG} {RES()}""")

add(42, "warm cream", f"""Standing on the RIGHT of the frame is {SOLOIST}, and in front of him is {AFTER("held upright in front of him at arm's length")} Standing in a close row on the LEFT of the frame, facing him, are exactly FOUR small plain figures, all wearing the SAME single jacket colour as one another. {COUNTED("four", "figures")} {FIG} {RES()}""")

add(43, "sand beige", f"""Arranged in one descending diagonal line across the centre of the frame, from upper left to lower right with a clear gap between each, are exactly THREE copies of {PLATE}. {COUNTED("three", "shoulder plate shapes")} {NOOBJ()}""", people=False)

# ------------------------------------------------------------ ours, not his

add(44, "oatmeal", f"""{ROWOF("five")} {COUNTED("five", "figures")} {FIG} {NOCAST()}""")

add(45, "warm taupe", f"""Standing one above the other across the frame are exactly TWO separate horizontal rows of small plain figures, each row evenly spaced on its own straight horizontal black ground line. In the UPPER row every figure wears the SAME single jacket colour as every other. In the LOWER row the figures wear visibly DIFFERENT colours from one another. {COUNTED("two", "rows")} {FIG} {NOCAST()}""")

add(46, "soft ivory", f"""{UNIFORM_ROW}. There are many figures in the row and they all wear the SAME single jacket colour as one another. {FIG} {NOCAST()}""")

add(47, "pale stone", f"""{UNIFORM_ROW}. There are exactly five figures in the row and they all wear the SAME single jacket colour as one another. {COUNTED("five", "figures")} {FIG} {NOCAST()}""")

# ---------------------------- the before and after, in one frame --------------

add(48, "warm cream", f"""Standing side by side across the centre of the frame, with a clear wide gap of empty background between them, are exactly TWO hangers. On the LEFT, one small plain figure stands beside {BEFORE("held out toward the right at arm's length")} On the RIGHT stands {SOLOIST}, and beside him is {AFTER("held out toward the left at arm's length")} {COUNTED("two", "hangers")} {SAME_HAIR} {FIG} {RES()}""")

add(49, "sand beige", f"""Standing in one long horizontal row across the centre of the frame are many small plain WHITE jacket shapes of the same size, evenly spaced, drawn flat with wobbly black outlines and no pattern and no detail. {NOOBJ()}""", people=False)

add(50, "oatmeal", f"""Standing on the LEFT of the frame is {SOLOIST}, and in front of him is {AFTER("held upright in front of him at arm's length")} Standing in one row on the RIGHT of the frame, facing him, are many small plain figures with their mitten hands straight down at their sides, none of them touching the hanger and all of them clear of it. {FIG} {RES()}""")

# -------------------------------------------------------------- back to 2015

add(51, "warm taupe", f"""Standing in one row across the centre of the frame are {SOLOIST} and, beside him, {MEMBERS("four")}. There are exactly five figures in the whole image. {COUNTED("five", "figures")} {FIG} {RES()}""")

add(52, "soft ivory", f"""Standing in one row on the LEFT of the frame are {SOLOIST} and, beside him, {MEMBERS("four")}. Floating clear of them on the RIGHT of the frame is {ARROWS}. {COUNTED("three", "arrows")} {FIG} {RES()}""")

add(53, "pale stone", f"""Standing on the LEFT of the frame is {SOLOIST}, and in front of him is {AFTER("held upright in front of him at arm's length")} Standing in one row beside him on the RIGHT of the frame is {MEMBERS("four")}. There are exactly five figures in the whole image. {FIG} {RES()}""")

# BRANDED SIGN-OFF windows. Generic by rule: no named cast.
add(54, "warm cream", f"""{ROWOF("five")} {COUNTED("five", "figures")} {FIG} {NOCAST()}""")

add(55, "sand beige", f"""{ROWOF("three")} {COUNTED("three", "figures")} {FIG} {NOCAST()}""")
