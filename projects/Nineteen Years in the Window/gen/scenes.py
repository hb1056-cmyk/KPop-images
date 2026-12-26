# -*- coding: utf-8 -*-
"""The 67 scenes. Edit here; 03-scenes.md is generated and must not be hand-edited.

Fixed grid, 10s. Frame N starts at (N-1)*10s.

The spine is ACCUMULATION. One window, and what is standing in it changes over
the video: the figure alone at the start, the figure plus three things he put
there by the end. The count only ever goes up, and gen_scenes.py asserts that.
"""
from clauses import *

S = []

def add(n, bg, body, people=True):
    art = "an" if bg[0] in "aeiou" else "a"
    lead = f"A plain scene on {art} {bg.upper()} background"
    lead += "." if people else " with no people in it at all."
    S.append((n, " ".join(f"{lead} {body} {SPARSE} {FB(bg)} {NOWORDS}".split())))

def WIN(contents):
    """The window, always with its invariant attached."""
    return f"{WINDOW}. {WINDOW_FIXED} {contents}".strip()

def W0(who="him"):
    return WIN(f"Standing inside the window opening, behind the sill, is {who}, and NOTHING ELSE "
               f"at all is inside the window with him. The rest of the opening is empty background.")

def W3(who="him"):
    return WIN(f"Standing inside the window opening, behind the sill, is {who}. Standing in the "
               f"opening beside him are exactly THREE other things, evenly spaced and clear of one "
               f"another: {SHEET}, then {SCREEN}, then {FLAME}. "
               + COUNTED("three", "objects beside him"))

# ---------------------------------------------------------------- the hook

add(1, "oatmeal", f"""{W0(MINHO)} {FIG} {RES()}""")

add(2, "dusty lavender", f"""Standing alone in the centre of the frame is {MINHO}. He is the only figure in the whole image. {FIG} {RES()}""")

add(3, "warm grey", f"""Standing alone on the LEFT of the frame is {MINHO}. Standing in a close row on the RIGHT of the frame, all facing him, are exactly FIVE small plain figures. {COUNTED("five", "figures")} {FIG} {RES()}""")

add(4, "sand beige", f"""{WIN("Nothing at all is inside the window opening. It is completely empty background.")}""", people=False)

add(5, "pale stone", f"""{W0(MINHO)} {FIG} {RES()}""")

# BRANDED INTRO window. Generic by rule.
add(6, "soft khaki", f"""{ROWOF("five")} {COUNTED("five", "figures")} {FIG} {NOCAST()}""")

# ------------------------------------------------------------ the position chart

add(7, "warm cream", f"""{ROWOF("five", ", with a clear even gap between each figure and the next")} {COUNTED("five", "figures")} {FIG} {NOCAST()}""")

add(8, "oatmeal", f"""Standing alone in the centre of the frame is {MINHO}. Floating in a vertical stack above him, clear of his head, are exactly THREE small plain WARM GREY rectangles of the same size, one above another with a clear gap between each. {COUNTED("three", "rectangles")} {FIG} {RES()}""")

add(9, "dusty lavender", f"""Floating in a vertical stack in the centre of the frame are exactly THREE small plain WARM CREAM rectangles of the same size, one above another. The lowest of the three is drawn with a THIN BROKEN BLACK DOTTED outline instead of a solid one. {COUNTED("three", "rectangles")}""", people=False)

add(10, "warm grey", f"""Standing alone on the LEFT of the frame is {MINHO}. Running from him across to the right-hand edge of the frame, clear of him, is one long straight horizontal black arrow with a plain triangular head at its right end. {FIG} {RES()}""")

add(11, "sand beige", f"""A low wide flat WARM CREAM platform runs across the lower part of the frame like a straight narrow walkway. Standing on it, alone, is {MINHO}. {FIG} {RES()}""")

add(12, "pale stone", f"""{W0(MINHO)} {FIG} {RES()}""")

add(13, "soft khaki", f"""Standing alone in the centre of the frame is {MINHO}. He is the only figure in the whole image. {FIG} {RES()}""")

add(14, "warm cream", f"""Standing in one even row across the middle of the frame are exactly FOUR small plain figures facing the viewer. {COUNTED("four", "figures")} {FIG} {NOCAST()}""")

add(15, "oatmeal", f"""Standing in one even row are exactly THREE small plain figures facing the viewer. Above the first floats {SHEET}. Above the second floats one small plain black musical note, a filled oval with one straight stem. Above the third, the space is completely empty background with nothing in it at all. {COUNTED("three", "figures")} {FIG} {NOCAST()}""")

add(16, "dusty lavender", f"""Standing alone in the centre of the frame is one small plain figure facing the viewer, with nothing at all in his hands and nothing floating above him. The rest of the frame is empty background. {FIG} {NOCAST()}""")

add(17, "warm grey", f"""{WIN("Nothing at all is inside the window opening. It is completely empty background.")}""", people=False)

# ---------------------------------------------------------------- the window

add(18, "sand beige", f"""{ROWOF("many", ", the row running the entire width of the frame")} {FIG} {NOCAST()}""")

add(19, "pale stone", f"""{W0(MINHO)} Standing outside the window on the ground in front of it, with their backs to the viewer and facing the window, are exactly THREE small plain figures. {COUNTED("three", "figures")} {FIG} {RES()}""")

add(20, "soft khaki", f"""{W0(MINHO)} {FIG} {RES()}""")

add(21, "warm cream", f"""{W0(MINHO)} Standing outside the window on the ground in front of it, facing it, is one small plain figure. {FIG} {RES()}""")

add(22, "oatmeal", f"""{WIN("Nothing at all is inside the window opening.")} Standing beside the window, outside it and facing it, is one small plain figure with one sleeve lifted and reaching toward the opening, as though arranging it. {FIG} {NOCAST()}""")

add(23, "dusty lavender", f"""{W0(MINHO)} Standing immediately beside the window on the right is {BUILDING}. {FIG} {RES()}""")

add(24, "warm grey", f"""Standing side by side across the middle of the frame are exactly THREE identical copies of {WINDOW}. {WINDOW_FIXED} All three openings are completely empty. {COUNTED("three", "windows")}""", people=False)

add(25, "sand beige", f"""Standing in one even row are exactly THREE small plain figures facing the viewer, each one drawn slightly smaller than the one to its left. {COUNTED("three", "figures")} {FIG} {NOCAST()}""")

add(26, "pale stone", f"""One long straight horizontal black arrow runs the full width of the frame, its plain triangular head at the right end. Standing on it at the left end is one small plain figure, and standing on it at the right end is a second small plain figure drawn noticeably smaller. {COUNTED("two", "figures")} {FIG} {NOCAST()}""")

add(27, "soft khaki", f"""Two plain simple block shapes stand side by side in the middle of the frame with a clear gap between them. The one on the LEFT is a tall narrow WARM CREAM column built of four stacked blocks. The one on the RIGHT is a short WARM GREY column of one block only.""", people=False)

add(28, "warm cream", f"""{W0(MINHO)} Running from the window toward the right-hand edge of the frame are exactly THREE short straight black arrows, one above another, all pointing away from the window. {COUNTED("three", "arrows")} {FIG} {RES()}""")

add(29, "oatmeal", f"""{W0(MINHO)} {FIG} {RES()}""")

add(30, "dusty lavender", f"""{W0(MINHO)} Standing outside the window, walking past it from left to right with their backs to it, are exactly THREE small plain figures, none of them facing the window. {COUNTED("three", "figures")} {FIG} {RES()}""")

add(31, "warm grey", f"""Standing side by side in the middle of the frame are exactly TWO identical copies of {WINDOW}. {WINDOW_FIXED} The LEFT one is completely empty. Standing inside the RIGHT one is one small plain figure. {COUNTED("two", "windows")} {FIG} {NOCAST()}""")

add(32, "sand beige", f"""{W0(MINHO)} {FIG} {RES()}""")

add(33, "pale stone", f"""Standing in one even row across the middle of the frame are exactly FIVE small plain figures. {COUNTED("five", "figures")} {FIG} {NOCAST()}""")

add(34, "soft khaki", f"""{WIN("Nothing at all is inside the window opening.")} The ground line in front of the window is completely empty, with nobody standing anywhere near it.""", people=False)

add(35, "warm cream", f"""{WIN("Nothing at all is inside the window opening.")}""", people=False)

add(36, "oatmeal", f"""{W0(MINHO)} {FIG} {RES()}""")

# --------------------------------------------------- what he put in the window

add(37, "dusty lavender", f"""A low wide flat WARM CREAM platform runs across the lower part of the frame like a straight narrow walkway. Standing on it, alone, is {MINHO}. {FIG} {RES()}""")

add(38, "warm grey", f"""{WIN(f"Standing inside the window opening, behind the sill, is {MINHO}. Standing in the opening beside him is exactly ONE other thing: " + SHEET + ". " + COUNTED("one", "object beside him"))} {FIG} {RES()}""")

add(39, "sand beige", f"""Standing alone on the LEFT of the frame is {MINHO}. Standing upright on the RIGHT of the frame, clear of him, is {SCREEN}. {FIG} {RES()}""")

add(40, "pale stone", f"""{WIN(f"Standing inside the window opening, behind the sill, is {MINHO}. Standing in the opening beside him are exactly TWO other things, clear of one another: " + SHEET + ", then " + SCREEN + ". " + COUNTED("two", "objects beside him"))} {FIG} {RES()}""")

add(41, "soft khaki", f"""Standing upright alone in the centre of the frame is {SCREEN}, large and filling much of the height of the image.""", people=False)

add(42, "warm cream", f"""{FLAME} floats alone in the centre of the frame, drawn large and filling much of the height of the image, with nothing else drawn anywhere.""", people=False)

add(43, "oatmeal", f"""Standing alone in the centre of the frame is {MINHO}, with both sleeves bent up in front of him and his two tiny rounded white mitten hands held together. Floating clear above his hands is {FLAME}. {FIG} {RES()}""")

add(44, "dusty lavender", f"""Standing alone in the centre of the frame is {MINHO}. He is the only figure in the whole image. {FIG} {RES()}""")

add(45, "warm grey", f"""Standing upright alone in the centre of the frame is {SHEET}.""", people=False)

add(46, "sand beige", f"""Standing alone on the LEFT of the frame is {MINHO}. The entire right half of the frame is completely empty background with nothing drawn in it at all. {FIG} {RES()}""")

add(47, "pale stone", f"""One long straight horizontal black arrow runs across the middle of the frame with its plain triangular head at the LEFT end, pointing backwards.""", people=False)

add(48, "soft khaki", f"""{W3(MINHO)} {FIG} {RES()}""")

add(49, "oatmeal", f"""{W3(MINHO)} {FIG} {RES()}""")

add(50, "dusty lavender", f"""{W3(MINHO)} Standing outside the window on the ground in front of it, facing it, are exactly TWO small plain figures. {COUNTED("two", "figures")} {FIG} {RES()}""")

# ------------------------------------------------------------- the comeback

add(51, "warm cream", f"""Standing alone in the centre of the frame is {MINHO}. He is the only figure in the whole image. {FIG} {RES()}""")

add(52, "warm grey", f"""Standing alone in the centre of the frame is {MINHO}, with both sleeves bent up in front of him and his two tiny rounded white mitten hands held together, shaping {FLAME} between them. {FIG} {RES()}""")

add(53, "sand beige", f"""{FLAME} floats alone in the centre of the frame, with nothing else drawn anywhere.""", people=False)

add(54, "pale stone", f"""{W3(MINHO)} {FIG} {RES()}""")

add(55, "soft khaki", f"""Standing side by side across the middle of the frame are exactly TWO identical copies of {WINDOW}. {WINDOW_FIXED} The LEFT one holds one small plain figure and nothing else. The RIGHT one holds one small plain figure and, beside him, exactly THREE other things: {SHEET}, then {SCREEN}, then {FLAME}. {COUNTED("two", "windows")} {FIG} {NOCAST()}""")

add(56, "oatmeal", f"""{W3(MINHO)} {FIG} {RES()}""")

add(57, "dusty lavender", f"""{ROWOF("five", ", with a clear even gap between each figure and the next")} {COUNTED("five", "figures")} {FIG} {NOCAST()}""")

add(58, "warm cream", f"""{WIN("Nothing at all is inside the window opening.")} Standing outside it, facing it, is one small plain figure. {FIG} {NOCAST()}""")

add(59, "warm grey", f"""Standing side by side are exactly THREE identical copies of {WINDOW}. {WINDOW_FIXED} All three openings are completely empty. {COUNTED("three", "windows")}""", people=False)

add(60, "sand beige", f"""{W3(MINHO)} {FIG} {RES()}""")

add(61, "pale stone", f"""Floating in a vertical stack in the centre of the frame are exactly THREE small plain WARM CREAM rectangles of the same size, one above another. The lowest of the three is drawn with a THIN BROKEN BLACK DOTTED outline instead of a solid one. {COUNTED("three", "rectangles")}""", people=False)

add(62, "soft khaki", f"""{ROWOF("many", ", the row running the entire width of the frame")} Floating above the row, clear of every head, is one small plain WARM CREAM rectangle drawn with a THIN BROKEN BLACK DOTTED outline. {FIG} {NOCAST()}""")

add(63, "oatmeal", f"""{W3(MINHO)} {FIG} {RES()}""")

add(64, "dusty lavender", f"""{WIN("Nothing at all is inside the window opening.")}""", people=False)

add(65, "warm grey", f"""{W3(MINHO)} {FIG} {RES()}""")

add(66, "sand beige", f"""{W3(MINHO)} {FIG} {RES()}""")

# BRANDED SIGN-OFF window. Generic by rule.
add(67, "warm cream", f"""{ROWOF("five")} {COUNTED("five", "figures")} {FIG} {NOCAST()}""")
