# -*- coding: utf-8 -*-
"""The 64 scenes. Edit here; 03-scenes.md is generated and must not be hand-edited.

Fixed grid, 10s. Frame N starts at (N-1)*10s.

The spine is SEQUENCE. Nothing in this video turns on who stands where - the
closest sibling already argued that and owns the SLOT motif. This one turns on
which of three rectangles carries the mark, so the mark's POSITION is load
bearing and gen_scenes.py audits it directly.
"""
from clauses import *

S = []

def add(n, t, bg, body, people=True):
    """Compose one scene.

    The background is named ONCE, here, and both the opening sentence and the
    full-bleed clause are derived from it. An earlier version had the author
    type it twice; the two can disagree, and nothing downstream would notice
    because the audit reads the FB() clause and the model reads both.
    """
    lead = f"A plain scene on a{'n' if bg[0] in 'aeiou' else ''} {bg.upper()} background"
    lead += "." if people else " with no people in it at all."
    S.append((n, t, " ".join(f"{lead} {body} {SPARSE} {FB(bg)} {NOWORDS}".split())))

# the four, written out together wherever the script says "the four members"
def FOUR(desc="standing shoulder to shoulder in a row facing the viewer"):
    return (f"{LEADER}, {SPEAKER}, {VISITOR} and {YOUNGEST}, exactly four figures, "
            f"{desc}")

# the opening image, and the bookend. The stage, the four of them, and the
# fifth place left standing in the middle of it.
def OPENING():
    return (f"A low wide stage fills the lower half of the frame: {STAGE}. Standing on it, two to the "
            f"left of centre and two to the right of centre, are {FOUR('all four facing the viewer')}. "
            f"In the gap between the second and third of them, standing on the stage where a fifth "
            f"figure would be, is {MICSTAND}, with {ROSE} attached to it just below the microphone "
            f"head, and {GLOW} on the stage directly beneath it. No fifth figure is drawn anywhere.")

# ---------------------------------------------------------------- the opening

add(1, "0:00", "pale stone", f"""{OPENING()} {FIG} {RES}""")

add(2, "0:10", "deep plum", f"""In the left half of the frame stands {CAL}. Running from the right-hand edge of the calendar across to the right-hand side of the frame, clear of it, is {ARROW}, so the arrow continues past the calendar rather than stopping at it.""", people=False)

add(3, "0:20", "pale dusty rose", f"""{SEQ("last")} {SEQ_FIXED}""", people=False)

# BRANDED INTRO window. Generic by rule: no named cast, nothing specific.
add(4, "0:30", "deep teal", f"""Standing in one even row across the middle of the frame are exactly FIVE small plain figures facing the viewer, evenly spaced, all the same height, all standing on one straight horizontal black ground line that runs the full width of the frame. Count them carefully: five figures, not four and not six. {FIG} {NOCAST}""")

# ------------------------------------------------------------- what happened

add(5, "0:40", "chocolate brown", f"""Standing alone in the centre of the frame, on one straight horizontal black ground line, is {MICSTAND}. Standing immediately to its right, on the same ground line, is {ABSENT}. Nothing else is in the frame.""", people=False)

add(6, "0:50", "soft butter yellow", f"""{FULLROW("The row is made of many small figures and runs the entire width of the frame.")} Floating in the upper left of the frame, well clear of the row, is {CAL}. {FIG} {NOCAST}""")

add(7, "1:00", "pale dusty rose", f"""Standing in one even row across the middle of the frame are {FOUR()}. Each one of the four has both sleeves bent up in front of him, and each pair of tiny rounded white mitten hands holds up one copy of {LETTER}, so there are exactly four sheets of paper, one in front of each figure. {FIG} {RES}""")

add(8, "1:10", "muted olive green", f"""Standing upright in the left half of the frame is {DOC}. Standing upright in the right half of the frame, clear of it, is {CAL}. Nothing else is in the frame.""", people=False)

add(9, "1:20", "oatmeal", f"""A low wide stage fills the lower half of the frame: {STAGE}. Standing on it in one even row are {FOUR("all four facing the viewer")}. {FIG} {RES}""")

add(10, "1:30", "deep navy blue", f"""{FULLROW("There are exactly FOUR small figures in the row and they stand close together in the middle of the frame, touching, with clear empty background on either side of them. Count them carefully: four figures, not three and not five.")} {FIG} {NOCAST}""")

add(11, "1:40", "warm cream", f"""Standing in one even row across the lower middle of the frame are {FOUR()}. Floating in the upper part of the frame, well clear of their heads, is {NOTE3}. {FIG} {RES}""")

add(12, "1:50", "deep plum", f"""Standing in one even row across the middle of the frame, evenly spaced on one straight horizontal black ground line, are exactly FIVE copies of {MICSTAND}. Count them carefully: five microphone stands, not four and not six. {ROSE} is attached to the middle one of the five, just below its microphone head, and to no other stand in the row.""", people=False)

add(13, "2:00", "chocolate brown", f"""Standing alone in the centre of the frame is {MICSTAND}, with {ROSE} attached to it just below the microphone head and {GLOW} on the ground directly beneath it. Nothing else is in the frame.""", people=False)

# --------------------------------------------------------- the full-frame rule

add(14, "2:10", "soft coral", f"""{FULLROW("The row is made of many small figures and runs the entire width of the frame.")} {FIG} {NOCAST}""")

add(15, "2:20", "pale stone", f"""{GAPROW("The row is made of many small figures and runs the entire width of the frame.")} Floating above the open space, clear of every head, are exactly TWO short straight black arrows angled inward toward that space, one from the left and one from the right. Count them carefully: two arrows, not one and not three. {FIG} {NOCAST}""")

add(16, "2:30", "muted olive green", f"""{FULLROW("The row is made of many small figures and runs the entire width of the frame.")} {FIG} {NOCAST}""")

add(17, "2:40", "warm cream", f"""Standing in one even row across the middle of the frame, on one straight horizontal black ground line, are {FOUR("two of them to the left of centre and two of them to the right of centre, all four facing the viewer")}. Between the second and the third of them is {GAP}. Nothing at all is drawn in that space. {FIG} {RES}""")

add(18, "2:50", "golden yellow", f"""{FULLROW("The row is made of many small figures and runs the entire width of the frame, and every one of them has both sleeves bent upward above its head.")} Standing upright above the row, one above each figure and evenly spaced, is a line of small copies of {LIGHTSTICK}. {FIG} {NOCAST}""")

# ------------------------------------------------------------- the calendar

add(19, "3:00", "pale dusty rose", f"""{CAL} stands alone in the centre of the frame, large and filling much of the height of the image, with nothing else drawn anywhere.""", people=False)

add(20, "3:10", "oatmeal", f"""{CAL} stands in the left half of the frame. Standing upright on the ground line in the right half of the frame, clear of it, is {DISC}.""", people=False)

add(21, "3:20", "soft butter yellow", f"""A low wide stage fills the lower part of the frame: {STAGE}. Standing on the stage toward its left end is {MIC1}. Standing upright on the stage toward its right end is {DISC}. Floating above the stage between them is {NOTE3}.""", people=False)

add(22, "3:30", "chocolate brown", f"""Standing in one even row in the middle of the frame are {FOUR()}. {FIG} {RES}""")

add(23, "3:40", "warm terracotta", f"""Standing on the ground line in the left half of the frame is {ABSENT}. Standing upright on the ground line in the right half of the frame is {DISC}. Between them, one above the other, are exactly TWO long straight black arrows pointing in OPPOSITE directions: the upper arrow points from the centre toward the left, and the lower arrow points from the centre toward the right. Count them carefully: two arrows, not one and not three.""", people=False)

add(24, "3:50", "chocolate brown", f"""Standing alone on the LEFT of the frame is one small plain figure facing to the right, toward the rest of the frame. Standing on the ground line in the centre of the frame, in front of him, is {ABSENT}. Standing upright on the ground line on the RIGHT of the frame is {DISC}. {FIG} {NOCAST}""")

# ------------------------------------------------------------- THE ORDER

add(25, "4:00", "pale stone", f"""{SEQ("last")} {SEQ_FIXED}""", people=False)

add(26, "4:10", "deep plum", f"""{SEQ("last")} {SEQ_FIXED} Floating in the upper left of the frame, well clear of the row, is {CAL}.""", people=False)

add(27, "4:20", "golden yellow", f"""{SEQ("last")} {SEQ_FIXED} Standing upright on the ground line below the row, beneath the left-hand rectangle, is {DISC}.""", people=False)

add(28, "4:30", "oatmeal", f"""{SEQ("last")} {SEQ_FIXED}""", people=False)

# THE COUNTERFACTUAL, and the only two frames where the mark moves.
add(29, "4:40", "soft coral", f"""{SEQ("first")} {SEQ_FIXED}""", people=False)

add(30, "4:50", "muted olive green", f"""{SEQ("first")} {SEQ_FIXED} Standing on the ground line directly beneath the row, centred under all three rectangles, is {PLINTH}.""", people=False)

add(31, "5:00", "soft coral", f"""{SEQ("last")} {SEQ_FIXED}""", people=False)

add(32, "5:10", "oatmeal", f"""A low wide stage fills the lower half of the frame: {STAGE}. Standing on it in one even row are {FOUR("all four facing the viewer")}. Floating above them, clear of their heads, is {NOTE3}. {FIG} {RES}""")

add(33, "5:20", "chocolate brown", f"""{SEQ("last")} {SEQ_FIXED}""", people=False)

add(34, "5:30", "pale dusty rose", f"""Standing in one even row in the middle of the frame are {FOUR()}. {FIG} {RES}""")

# ------------------------------------------------------------ the memorial trap

add(35, "5:40", "warm cream", f"""{PLINTH} stands in the centre of the frame. Standing on top of it is {ABSENT}. Nothing else is in the frame.""", people=False)

add(36, "5:50", "warm terracotta", f"""A low wide stage fills the lower half of the frame: {STAGE}. Resting on the stage, in its exact centre, is {GLOW}. Nothing else is on the stage and nothing else is in the frame.""", people=False)

add(37, "6:00", "warm cream", f"""{PLINTH} stands in the centre of the frame. Standing on top of it, close together in one short row, are {FOUR("all four facing the viewer and all four standing on the flat top of the pedestal")}. {FIG} {RES}""")

add(38, "6:10", "soft butter yellow", f"""{PLINTH} stands alone in the centre of the frame, large and filling much of the height of the image, with nothing on top of it and nothing else drawn anywhere.""", people=False)

add(39, "6:20", "deep plum", f"""{PLINTH} stands on the LEFT of the frame with nothing on top of it. Standing in a close row on the RIGHT of the frame, all facing it, are exactly THREE small plain figures. Count them carefully: three figures, not two and not four. {FIG} {NOCAST}""")

# ------------------------------------------------------------- the video

add(40, "6:30", "warm cream", f"""Standing on one straight horizontal black ground line are {FOUR("spaced widely apart across the full width of the frame with a large clear gap of empty background between each one and the next, each one on his own with nobody beside him")}. {FIG} {RES}""")

add(41, "6:40", "pale stone", f"""{STAIRS} rises from the lower left of the frame to the upper right. Standing together on the topmost step are {FOUR("all four facing the viewer, standing close together in one short row on the top step")}. {FIG} {RES}""")

add(42, "6:50", "golden yellow", f"""{STAIRS} rises from the lower left of the frame to the upper right. Standing alone on the topmost step is {MICSTAND}, with {GLOW} on the step directly beneath it. Nothing else is in the frame.""", people=False)

add(43, "7:00", "chocolate brown", f"""Standing alone and SMALL in the lower right corner area of the frame is {MICSTAND}, with {ROSE} attached to it just below the microphone head. It occupies only a small part of the image and the whole of the rest of the frame is empty background.""", people=False)

add(44, "7:10", "pale dusty rose", f"""{FULLROW("The row is made of many small figures and runs the entire width of the frame, and every one of them has both sleeves bent upward above its head.")} Standing upright above the row, one above each figure and evenly spaced, is a line of small copies of {LIGHTSTICK}. {FIG} {NOCAST}""")

add(45, "7:20", "oatmeal", f"""Standing in one even row in the middle of the frame are {FOUR()}. Floating in the upper right of the frame, well clear of their heads, is {DOC}. {FIG} {RES}""")

add(46, "7:30", "muted olive green", f"""Standing alone in the centre of the frame is {LEADER}, with {MIC1} standing on the ground line directly in front of him. He is the only figure in the whole image. {FIG} {RES}""")

add(47, "7:40", "warm cream", f"""Standing in one even row in the middle of the frame are {FOUR()}. Running from the right-hand end of the row across to the right-hand edge of the frame, clear of every figure, is {ARROW}. {FIG} {RES}""")

# ------------------------------------------------------------- the coda

add(48, "7:50", "pale stone", f"""A low wide stage fills the lower half of the frame: {STAGE}. Standing on it in one even row are {FOUR("all four facing the viewer")}. Standing upright on the stage at its right-hand end, clear of them, is {DISC}. {FIG} {RES}""")

add(49, "8:00", "warm terracotta", f"""{SEQ("last")} {SEQ_FIXED}""", people=False)

add(50, "8:10", "pale stone", f"""Standing upright on the ground line on the LEFT of the frame is {DISC}. Running from it across to the right-hand edge of the frame is {ARROW}.""", people=False)

add(51, "8:20", "deep plum", f"""{FULLROW("The row is made of many small figures and runs the entire width of the frame.")} {FIG} {NOCAST}""")

add(52, "8:30", "soft butter yellow", f"""{PLINTH} stands alone in the centre of the frame with nothing on top of it. Nothing else is in the frame.""", people=False)

add(53, "8:40", "warm cream", f"""Standing alone in the centre of the frame is {MICSTAND}, with {ROSE} attached to it just below the microphone head. Nothing else is in the frame.""", people=False)

add(54, "8:50", "soft coral", f"""{SEQ("last")} {SEQ_FIXED} Running beneath the row from the left-hand edge of the frame across to the right-hand edge, clear of all three rectangles, is {ARROW}.""", people=False)

add(55, "9:00", "chocolate brown", f"""{DOC} stands alone in the centre of the frame, large and upright, with nothing else drawn anywhere.""", people=False)

add(56, "9:10", "golden yellow", f"""{SEQ("last")} {SEQ_FIXED}""", people=False)

add(57, "9:20", "pale dusty rose", f"""{SEQ("last")} {SEQ_FIXED} Standing alone on the ground line on the far LEFT of the frame, clear of the row and facing it, is one small plain figure. He is the only figure in the whole image. {FIG} {NOCAST}""")

add(58, "9:30", "oatmeal", f"""A low wide stage fills the lower half of the frame: {STAGE}. Standing on it in one even row are {FOUR("all four facing the viewer")}. {FIG} {RES}""")

add(59, "9:40", "deep teal", f"""Standing on the ground line in the left third of the frame is {MIC1}. Standing upright on the ground line in the middle of the frame is {DISC}. Standing in the right third of the frame is {CAL}.""", people=False)

add(60, "9:50", "muted olive green", f"""Standing alone in the centre of the frame is {MICSTAND}, with {ROSE} attached to it just below the microphone head and {GLOW} on the ground directly beneath it. Nothing else is in the frame.""", people=False)

add(61, "10:00", "soft coral", f"""{GAPROW("The row is made of many small figures and runs the entire width of the frame.")} {FIG} {NOCAST}""")

add(62, "10:10", "warm terracotta", f"""{GAPROW("The row is made of many small figures and runs the entire width of the frame.")} Running above the row from the left-hand edge of the frame across to the right-hand edge, well clear of every head, is {ARROW}. {FIG} {NOCAST}""")

# the bookend: scene 1's composition, returning on "they are still a group"
add(63, "10:20", "pale stone", f"""{OPENING()} {FIG} {RES}""")

# BRANDED SIGN-OFF window. Generic by rule: no named cast, nothing specific.
add(64, "10:30", "golden yellow", f"""Standing in one even row across the middle of the frame are exactly FIVE small plain figures facing the viewer, evenly spaced, all the same height, all standing on one straight horizontal black ground line that runs the full width of the frame. Count them carefully: five figures, not four and not six. {FIG} {NOCAST}""")
