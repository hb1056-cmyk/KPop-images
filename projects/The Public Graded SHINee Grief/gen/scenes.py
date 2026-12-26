# -*- coding: utf-8 -*-
"""The 59 scenes. Edit here; 03-scenes.md is generated and must not be hand-edited.

Fixed grid, 10s. Frame N starts at (N-1)*10s.

The spine is THE VIEWFINDER: four corner brackets that are too small to hold
four people. Who is inside them and who is outside is the argument.

HANDLING. The first minute covers a funeral. Nothing in these frames depicts
it: no coffin, no hearse, no procession, no mourners, nobody weeping and
nobody in a posture of grief. The four stand as they stand everywhere else in
this video. The audit enforces that vocabulary ban over the authored text.
"""
from clauses import *

S = []

def add(n, bg, body, people=True):
    art = "an" if bg[0] in "aeiou" else "a"
    lead = f"A plain scene on {art} {bg.upper()} background"
    lead += "." if people else " with no people in it at all."
    S.append((n, " ".join(f"{lead} {body} {SPARSE} {FB(bg)} {NOWORDS}".split())))

def FOUR(desc="standing shoulder to shoulder in a row facing the viewer"):
    return (f"{LEADER}, {SPEAKER}, {VISITOR} and {YOUNGEST}, exactly four figures, {desc}")

def VF(extra=""):
    return f"{VIEWFINDER}. {FRAME_FIXED} {extra}".strip()

# --------------------------------------------------------------- what we expected

add(1, "oatmeal", f"""Standing in one even row across the middle of the frame are {FOUR()}. {FIG} {RES}""")

add(2, "chocolate brown", f"""Standing on one straight horizontal black ground line are {FOUR("spaced widely apart across the full width of the frame, with a large clear gap of empty background between each one and the next")}. {FIG} {RES}""")

add(3, "pale dusty rose", f"""Standing in one even row are {FOUR()}. Floating clear above the head of the figure in the SCARLET RED jacket is {BUBBLE(SQUIGGLE)}. Floating clear above the head of the figure in the DEEP INDIGO jacket is {EMPTYBUBBLE}. {FIG} {RES}""")

# BRANDED INTRO window. Generic by rule.
add(4, "deep teal", f"""{ROWOF("five")} {COUNTED("five", "figures")} {FIG} {NOCAST}""")

# ------------------------------------------------------------------ the funeral
# Abstract and restrained. No coffin, no procession, no mourning postures.

add(5, "chocolate brown", f"""Standing alone in the centre of the frame, on one straight horizontal black ground line, is {ABSENT}. Nothing else is in the frame. {SPARSE}""", people=False)

add(6, "pale stone", f"""Standing in one even row in the middle of the frame are {FOUR()}. Standing on the ground line immediately to their right, where a fifth figure would be, is {ABSENT}. {FIG} {RES}""")

add(7, "warm cream", f"""Standing in one even row in the middle of the frame are {FOUR()}. {FIG} {RES}""")

add(8, "warm terracotta", f"""{PLAQUE} stands upright alone in the centre of the frame, large and filling much of the height of the image, with nothing else drawn anywhere.""", people=False)

add(9, "pale dusty rose", f"""Standing alone in the centre of the frame is {SPEAKER}. He is the only figure in the whole image. {FIG} {RES}""")

add(10, "oatmeal", f"""Standing in one even row in the middle of the frame are {FOUR()}. {VF("The four corner brackets are drawn large, out near the edges of the image, with all four figures standing inside the space they mark out.")} {FIG} {RES}""")

add(11, "deep navy blue", f"""{VF()} Nothing at all stands inside the four brackets, and nothing else is drawn in the frame.""", people=False)

# ------------------------------------------------------------------ the concert

add(12, "chocolate brown", f"""A low wide stage fills the lower half of the frame: {STAGE}. Standing on it in one even row are {FOUR("all four facing the viewer")}. {FIG} {RES}""")

add(13, "pale stone", f"""A low wide stage fills the lower half of the frame: {STAGE}. Standing on it are {FOUR("two of them to the left of centre and two to the right of centre, all four facing the viewer")}, and between the second and the third of them is {GAP}. {FIG} {RES}""")

add(14, "oatmeal", f"""A low wide stage fills the lower half of the frame: {STAGE}. Standing on it in one even row are {FOUR("all four facing the viewer")}. Resting on the stage in front of them is {GLOW}. {FIG} {RES}""")

add(15, "pale dusty rose", f"""A low wide stage fills the lower half of the frame: {STAGE}. Standing on it in one even row are {FOUR("all four facing the viewer")}. {VF("The four corner brackets float in front of the stage, drawn small, marking out a space that holds only the two figures at the left-hand end of the row; the other two stand outside the brackets entirely.")} {FIG} {RES}""")

add(16, "warm cream", f"""{VF()} Standing INSIDE the four corner brackets is one small plain figure. Standing well OUTSIDE them, clear of every bracket, is one more small plain figure. {COUNTED("two", "figures")} {FIG} {NOCAST}""")

add(17, "deep teal", f"""{ROWOF("many", ", the row running the entire width of the frame")}. {VF("The four corner brackets float over the middle of the row, marking out a space that holds only two of the figures in it.")} {FIG} {NOCAST}""")

# --------------------------------------------------------------- the grief audit

add(18, "chocolate brown", f"""{VF()} Standing INSIDE the four corner brackets, in the middle of the space they mark out, is one small plain figure facing the viewer. Nothing else is in the frame. {FIG} {NOCAST}""")

add(19, "pale stone", f"""Standing alone in the centre of the frame is one small plain figure facing the viewer, with {MICS} {VF("The four corner brackets are drawn around him, marking out a space that holds him and the microphones.")} {FIG} {NOCAST}""")

add(20, "soft butter yellow", f"""{VF()} Standing INSIDE the four corner brackets is one small plain figure with both sleeves lifted high and out to the sides. Standing well OUTSIDE them, clear of every bracket, is one more small plain figure with his arms straight down at his sides. {COUNTED("two", "figures")} {FIG} {NOCAST}""")

add(21, "warm terracotta", f"""{VF()} Nothing at all stands inside the four brackets. The space they mark out is completely empty background.""", people=False)

add(22, "pale dusty rose", f"""{ROWOF("many", ", the row running the entire width of the frame")}. Standing upright above the row, one above each figure and evenly spaced, is a line of small copies of {LIGHTSTICK}. {FIG} {NOCAST}""")

add(23, "muted olive green", f"""{VF()} Standing INSIDE the four corner brackets are exactly TWO small plain figures standing close together. A long line of many more small plain figures stands OUTSIDE the brackets, stretching away to the right-hand edge of the frame. {COUNTED("two", "figures")} {FIG} {NOCAST}""")

add(24, "deep navy blue", f"""{VF()} Standing INSIDE the four corner brackets is one small plain figure. Floating clear above the brackets is {BUBBLE(SQUIGGLE)}. {FIG} {NOCAST}""")

# --------------------------------------------------------------------- the four

add(25, "golden yellow", f"""Standing alone in the centre of the frame is {SPEAKER}. He is the only figure in the whole image. {FIG} {RES}""")

add(26, "deep plum", f"""Standing on the LEFT of the frame is {SPEAKER}, with {MICS} {FIG} {RES}""")

add(27, "oatmeal", f"""Standing on the LEFT of the frame is {SPEAKER}. Floating in the upper right of the frame, clear of his head, is {BUBBLE(SQUIGGLE)}. {FIG} {RES}""")

add(28, "deep plum", f"""{INSIDE(SPEAKER)}. {VF()} Floating clear above the brackets is {BUBBLE(SQUIGGLE)}. {FIG} {RES}""")

add(29, "warm cream", f"""Standing alone in the centre of the frame is {LEADER}. He is the only figure in the whole image. {FIG} {RES}""")

add(30, "soft coral", f"""Standing on the LEFT of the frame is {LEADER}. Floating in the upper right of the frame, clear of his head, is {EMPTYBUBBLE}. {FIG} {RES}""")

add(31, "chocolate brown", f"""Standing on the LEFT of the frame is {LEADER}, with {EMPTYBUBBLE} floating clear above him. Standing on the RIGHT of the frame is {SPEAKER}, with {BUBBLE(SQUIGGLE)} floating clear above him. {FIG} {RES}""")

add(32, "pale stone", f"""{OUTSIDE(LEADER)}. {VF("Nothing at all stands inside the four brackets, and the space they mark out is completely empty background.")} {FIG} {RES}""")

add(33, "soft butter yellow", f"""{VF()} {INSIDE(SPEAKER)}. {OUTSIDE(LEADER)}. {FIG} {RES}""")

add(34, "warm terracotta", f"""Standing alone in the centre of the frame is {VISITOR}. He is the only figure in the whole image. {FIG} {RES}""")

add(35, "pale dusty rose", f"""{WINDKEY} floats alone in the centre of the frame, drawn large and filling much of the height of the image, with nothing else drawn anywhere.""", people=False)

add(36, "deep navy blue", f"""Standing on the LEFT of the frame is {VISITOR}, with one sleeve lifted and reaching out to his right. Standing in a close row on the RIGHT of the frame are exactly THREE small plain figures facing the viewer. Floating in the open space between his reaching hand and the row is {WINDKEY}. {COUNTED("three", "figures")} {FIG} {RES}""")

add(37, "golden yellow", f"""Standing alone in the lower centre of the frame is {VISITOR}, with his head tilted back to look upward and one sleeve lifted high above his head. {FIG} {RES}""")

add(38, "oatmeal", f"""Standing alone in the centre of the frame is {VISITOR}. He is the only figure in the whole image. {OUTSIDE("he, with the four corner brackets drawn small and far away on the right-hand side of the frame")}. {VF()} {FIG} {RES}""")

add(39, "soft coral", f"""{WINDKEY} floats on the LEFT of the frame. {VF("The four corner brackets stand on the RIGHT of the frame, marking out a completely empty space with nothing inside them.")}""", people=False)

add(40, "oatmeal", f"""Standing in one even row in the middle of the frame are exactly THREE small plain figures facing the viewer, and standing beside them at the left-hand end of the row is {VISITOR}, with one sleeve lifted toward them. {COUNTED("three", "figures")} {FIG} {RES}""")

add(41, "deep plum", f"""Standing alone in the centre of the frame is {YOUNGEST}. He is the only figure in the whole image. {FIG} {RES}""")

add(42, "chocolate brown", f"""Standing in one even row in the middle of the frame are {FOUR()}. Floating clear above the row, one above each of the four and evenly spaced, are exactly FOUR objects, each one different: {BUBBLE(SQUIGGLE)} above the first, {EMPTYBUBBLE} above the second, {WINDKEY} above the third, and one small plain black upward-pointing arrow above the fourth. {COUNTED("four", "objects")} {FIG} {RES}""")

# ---------------------------------------------------------------- the fair hearing

add(43, "deep teal", f"""{ROWOF("many", ", the row running the entire width of the frame")}. {FIG} {NOCAST}""")

add(44, "chocolate brown", f"""Standing upright in the centre of the frame is {DOC}.""", people=False)

add(45, "pale stone", f"""{VF()} Standing INSIDE the four corner brackets are {FOUR("crowded close together, all four crammed into the small space the brackets mark out, with their shoulders touching")}. {FIG} {RES}""")

add(46, "soft butter yellow", f"""{VF()} Standing INSIDE the four corner brackets is one small plain figure. Standing OUTSIDE them on the far left is one more small plain figure, and standing OUTSIDE them on the far right is a third. {COUNTED("three", "figures")} {FIG} {NOCAST}""")

add(47, "warm cream", f"""Standing in one even row in the middle of the frame are {FOUR()}. {VF("The four corner brackets float in front of them, drawn small, marking out a space that holds only the figure in the SCARLET RED jacket; the other three stand outside the brackets entirely.")} {FIG} {RES}""")

add(48, "pale dusty rose", f"""{VF()} {INSIDE(SPEAKER)}. {OUTSIDE(LEADER)}. {FIG} {RES}""")

add(49, "muted olive green", f"""Standing on the LEFT of the frame is {SPEAKER} and standing on the RIGHT of the frame is {LEADER}, with a wide clear gap of empty background between them. Nothing else is in the frame. {FIG} {RES}""")

add(50, "oatmeal", f"""{VF()} Nothing at all stands inside the four brackets. Standing in one even row well OUTSIDE them, along the bottom of the frame, are {FOUR()}. {FIG} {RES}""")

add(51, "golden yellow", f"""{VF()} Nothing at all stands inside the four brackets, and the space they mark out is completely empty background.""", people=False)

add(52, "soft coral", f"""{VF()} Standing INSIDE the four corner brackets is one small plain figure with both sleeves lifted high above his head. {FIG} {NOCAST}""")

add(53, "oatmeal", f"""Standing in one even row in the middle of the frame are {FOUR()}. {FIG} {RES}""")

add(54, "chocolate brown", f"""Standing in one even row are {FOUR()}. Floating clear above the row, one above each of the four and evenly spaced, are exactly FOUR objects, each one different: {BUBBLE(SQUIGGLE)} above the first, {EMPTYBUBBLE} above the second, {WINDKEY} above the third, and one small plain black upward-pointing arrow above the fourth. {COUNTED("four", "objects")} {FIG} {RES}""")

add(55, "warm cream", f"""Standing in one even row in the middle of the frame are {FOUR()}. {FIG} {RES}""")

add(56, "pale stone", f"""{VF()} Nothing at all stands inside the four brackets. Standing far OUTSIDE them, spread widely across the lower part of the frame, are {FOUR("spaced widely apart with a large clear gap of empty background between each one and the next")}. {FIG} {RES}""")

add(57, "chocolate brown", f"""{VF("The four corner brackets are drawn small and pushed right into the bottom left corner of the frame, taking up very little of the image.")} Standing well OUTSIDE them, filling the rest of the frame, are {FOUR("spread evenly across the frame")}. {FIG} {RES}""")

add(58, "pale stone", f"""Standing in one even row in the middle of the frame are {FOUR()}. Standing on the ground line immediately to their right, where a fifth figure would be, is {ABSENT}. {FIG} {RES}""")

# the bookend: scene 1's composition returning on the closing line
add(59, "pale dusty rose", f"""Standing in one even row across the middle of the frame are {FOUR()}. {FIG} {RES}""")
