# -*- coding: utf-8 -*-
"""Scene bodies for The Fit Test, fixed-grid mode (65 windows of 10s).

Each entry is (window number, body). The body names its own background, places
its objects, then closes with the same four clauses in this order:

    FIG + (RES or NOCAST) + SPARSE + FB(background) + NOWORDS

A frame shows THE GIST of its window, not a specific beat. Loose and general is
correct here; see docs/fixed-grid-mode.md.

Backgrounds are varied deliberately across the set. Two hard constraints, both
enforced by gen_scenes.py rather than trusted to the author:
  * the singer's WARM OCHRE never sits on golden yellow, warm terracotta or
    sand beige;
  * the pale aqua dotted outline only ever sits on a LIGHT ground, because on a
    mid or dark one it renders as near-white and vanishes.
"""
from clauses import *

# Long arguments to ROW(), SORTER(), BARS() and BUBBLE() are named here rather
# than written inline: a nested quoted string cannot span the line break of an
# implicitly concatenated f-string, which is a syntax error rather than a
# silent bug, but naming them also makes the counted groups easy to audit.
R8  = ("There are exactly seven figures in the row. Six of them are ordinary trainees. The seventh, "
       "standing fourth from the left, is the singer.")
R11 = ("There are exactly five figures in the row, all ordinary trainees, all walking together toward "
       "the right edge of the frame.")
R27 = ("There are exactly five figures in the row, all ordinary trainees, all standing still and evenly "
       "spaced, none of them singled out in any way.")
R33 = ("There are exactly four ordinary trainee figures in the row, two on the left and two on the "
       "right, with a clear gap between the second and third.")
# "singers" pulled the model off-style twice in a row on frame 37 - brown hair,
# pink blush and a more naturalistic rendering, both of which FIG forbids. Every
# row that rendered correctly (8, 11, 27, 33) says "trainees". Two identical
# sends failing is a pattern, not variance, so the wording changed rather than
# the dice being rolled a third time.
R37 = ("There are exactly five ordinary trainee figures in the row, each one standing upright facing "
       "the viewer. EVERY ONE of these figures has SHORT FLAT SOLID BLACK HAIR and a plain white circle "
       "head with NO blush and NO pink cheeks.")
R40 = ("There are exactly four ordinary trainee figures in the row, standing across the middle of the "
       "frame. EVERY ONE of these figures has SHORT FLAT SOLID BLACK HAIR and a plain white circle head "
       "with NO blush and NO pink cheeks.")
R57 = ("There are exactly four figures in the row, all ordinary people, standing on the right half of "
       "the frame and all facing left.")
HOLE_EMPTY = "The hole is empty and nothing is passing through it."
HOLE_EMPTY2 = "The hole is empty."
HOLE_FULL = ("A plain flat SOFT KHAKI circular disc with wobbly black outlines is sitting inside the "
             "round hole, passing cleanly through it. That disc is NOT red, NOT scarlet, NOT ochre and "
             "NOT green.")
B45 = ("There are exactly four bars. The three on the left are short and all the same height as each "
       "other, drawn in warm grey. The single bar on the right is very tall, at least three times the "
       "height of the short ones, drawn in warm cream.")
EMPTY_BUBBLE = "completely empty inside with nothing drawn in it at all"


S = [

# ---- HOOK: the stadium, then the rejection ----

(1, f"A singer standing alone at a microphone at the centre of an enormous stadium, singing to a vast "
    f"crowd, on a DEEP NAVY BLUE background. {SINGER} stands in the lower middle of the frame with "
    f"{MIC1} directly in front of her. Filling the whole upper half of the frame behind her, much "
    f"larger than she is, {STADIUM} "
    f"{FIG} {RES} {SPARSE} {FB('deep navy blue')} {NOWORDS}"),

(2, f"An enormous stadium full of people, seen as a single vast shape with nobody important in it, on a "
    f"COOL SLATE BLUE background. Filling almost the entire frame, {STADIUM} No named cast member appears in this "
    f"scene and no full-size figure stands in it - the only people are the tiny dots of the crowd "
    f"inside the bowl itself. "
    f"{FIG} {NOCAST} {SPARSE} {FB('cool slate blue')} {NOWORDS}"),

(3, f"A singer standing beside the empty place where her debut should have been, on a WARM CREAM "
    f"background. {SINGER} stands left of centre. Immediately to her right, standing on the same ground "
    f"line at exactly her height, {ABSENT} "
    f"{FIG} {RES} {SPARSE} {FB('warm cream')} {NOWORDS}"),

(4, f"A single rough voice drawn as a jagged line, alone in an empty frame, on a PALE DUSTY ROSE "
    f"background. Across the middle of the frame, {WAVE_ROUGH} There are no figures anywhere in this "
    f"scene. "
    f"{FIG} {NOCAST} {SPARSE} {FB('pale dusty rose')} {NOWORDS}"),

(5, f"A singer standing beside her own voice, on a MUTED OLIVE GREEN background. {SINGER} stands on the "
    f"left of the frame. Running across the frame to her right at about the height of her shoulders, "
    f"{WAVE_ROUGH} "
    f"{FIG} {RES} {SPARSE} {FB('muted olive green')} {NOWORDS}"),

(6, f"A rough voice and an open question, on a WARM TERRACOTTA background. On the left of the frame, "
    f"{WAVE_ROUGH} On the right of the frame, well clear of it, {QMARK} There are no figures anywhere "
    f"in this scene. "
    f"{FIG} {NOCAST} {SPARSE} {FB('warm terracotta')} {NOWORDS}"),

# ---- THE MOMENT: twelve years inside the building ----

(7, f"A singer standing outside the doorway of a company she is about to join, on a SOFT CORAL "
    f"background. {DOOR} stands on the right of the frame. {SINGER} stands on the left of the frame, "
    f"well clear of the doorway, facing it. "
    f"{FIG} {RES} {SPARSE} {FB('soft coral')} {NOWORDS}"),

(8, f"A singer standing in a long row of other trainees, indistinguishable from them except by colour, "
    f"on a PALE STONE background. {ROW(R8)} One of the seven "
    f"figures in that row is {SINGER} "
    f"{FIG} {RES} {SPARSE} {FB('pale stone')} {NOWORDS}"),

(9, f"A singer alone in a practice room before anyone else has arrived, switching the light on, on a "
    f"DEEP NAVY BLUE background. {LAMP} hangs from the top of the frame slightly left of centre. "
    f"{SINGER} stands on the ground line directly beneath it. On the right of the frame, well clear of "
    f"her, {CLOCK} "
    f"{FIG} {RES} {SPARSE} {FB('deep navy blue')} {NOWORDS}"),

(10, f"A singer dancing by herself in a completely empty room for hours, on a CHOCOLATE BROWN "
     f"background. {SINGER} stands alone in the middle of the frame, the only figure in it. On the far "
     f"right of the frame, {CLOCK} The rest of the frame is entirely empty. "
     f"{FIG} {RES} {SPARSE} {FB('chocolate brown')} {NOWORDS}"),

(11, f"A singer watching a row of other people leave to debut without her, on a PALE DUSTY ROSE "
     f"background. {ROW(R11)} Standing apart from the row on the far left of "
     f"the frame, not moving with them, is {SINGER} "
     f"{FIG} {RES} {SPARSE} {FB('pale dusty rose')} {NOWORDS}"),

(12, f"A singer standing next to the empty place in a line-up that was never filled, on a WARM CREAM "
     f"background. {SINGER} stands left of centre. To her right on the same ground line, {ABSENT} On "
     f"the far right of the frame, {CAL} "
     f"{FIG} {RES} {SPARSE} {FB('warm cream')} {NOWORDS}"),

# ---- THE EASY EXPLANATION ----

(13, f"A company man holding the verdict, on a COOL SLATE BLUE background. {COMPANY} stands right of "
     f"centre. On the left of the frame, standing upright on the ground line and about as tall as he "
     f"is, {DOC} "
     f"{FIG} {RES} {SPARSE} {FB('cool slate blue')} {NOWORDS}"),

(14, f"A singer standing in front of the person judging her, with nothing between them, on a MUTED "
     f"OLIVE GREEN background. {SINGER} stands on the left of the frame facing right. {COMPANY} stands "
     f"on the right of the frame facing her. The space between them is completely empty. "
     f"{FIG} {RES} {SPARSE} {FB('muted olive green')} {NOWORDS}"),

(15, f"A singer saying something modest about twelve years of work, on a WARM CREAM background. "
     f"{SINGER} stands on the left of the frame. Above and to her right, {BUBBLE(EMPTY_BUBBLE)} "
     f"{FIG} {RES} {SPARSE} {FB('warm cream')} {NOWORDS}"),

(16, f"A singer beside a blank sheet with nothing written on it, on a PALE STONE background. {SINGER} "
     f"stands on the left of the frame. On the right of the frame, {DOC} "
     f"{FIG} {RES} {SPARSE} {FB('pale stone')} {NOWORDS}"),

# ---- THE TWO SOUNDS ----

(17, f"Two different voices drawn as two lines, one jagged and one smooth, on a DUSTY PLUM background. "
     f"In the upper half of the frame, {WAVE_ROUGH} In the lower half of the frame, directly beneath it "
     f"and the same width, {WAVE_CLEAN} There are no figures anywhere in this scene. "
     f"{FIG} {NOCAST} {SPARSE} {FB('dusty plum')} {NOWORDS}"),

(18, f"One low rough voice, drawn large and alone, on a BURNT ORANGE background. Filling the middle of "
     f"the frame from edge to edge, much larger than in any other frame, {WAVE_ROUGH} There are no "
     f"figures anywhere in this scene. "
     f"{FIG} {NOCAST} {SPARSE} {FB('burnt orange')} {NOWORDS}"),

(19, f"The house sound, drawn as three identical smooth lines stacked one above another, on a SAGE "
     f"GREEN background. Three copies of the following, stacked evenly one above the other in the "
     f"middle of the frame, all exactly the same width and all identical to each other: {WAVE_CLEAN} "
     f"There are no figures anywhere in this scene. "
     f"{FIG} {NOCAST} {SPARSE} {FB('sage green')} {NOWORDS}"),

(20, f"A clean line above and a rough line below, the same kind of object drawn two ways, on a COOL "
     f"SLATE BLUE background. In the upper half of the frame, {WAVE_CLEAN} In the lower half of the "
     f"frame, directly beneath it, {WAVE_ROUGH} There are no figures anywhere in this scene. "
     f"{FIG} {NOCAST} {SPARSE} {FB('cool slate blue')} {NOWORDS}"),

(21, f"A jagged shape being pushed at a round hole it cannot pass through, on a WARM TERRACOTTA "
     f"background. {SORTER(HOLE_EMPTY)} Beside the panel on "
     f"the left of the frame, held in the air in front of the hole, {STARSHAPE} There are no figures "
     f"anywhere in this scene. "
     f"{FIG} {NOCAST} {SPARSE} {FB('warm terracotta')} {NOWORDS}"),

(22, f"A voice snapped cleanly in half, on a CHOCOLATE BROWN background. Across the middle of the "
     f"frame, {WAVE_BROKEN} There are no figures anywhere in this scene. "
     f"{FIG} {NOCAST} {SPARSE} {FB('chocolate brown')} {NOWORDS}"),

(23, f"A singer standing beside her own broken voice, on a DEEP NAVY BLUE background. {SINGER} stands "
     f"on the left of the frame. Running across the frame to her right, {WAVE_BROKEN} "
     f"{FIG} {RES} {SPARSE} {FB('deep navy blue')} {NOWORDS}"),

# ---- THE FIT TEST, NAMED ----

(24, f"A round hole with two shapes beside it, one that fits and one that does not, on a PALE DUSTY "
     f"ROSE background. {SORTER(HOLE_EMPTY2)} On the left of the frame, {ROUNDSHAPE} On the "
     f"right of the frame, {STARSHAPE} There are no figures anywhere in this scene. "
     f"{FIG} {NOCAST} {SPARSE} {FB('pale dusty rose')} {NOWORDS}"),

(25, f"A singer watching a round disc drop neatly through a hole she cannot pass, on a MUTED OLIVE "
     f"GREEN background. {SORTER(HOLE_FULL)} {SINGER} stands on the left of the frame, "
     f"well clear of the panel, watching it. "
     f"{FIG} {RES} {SPARSE} {FB('muted olive green')} {NOWORDS}"),

(26, f"The things a company is actually measuring, laid out as three plain objects, on a SOFT CORAL "
     f"background. Three objects stand evenly spaced in a single row across the middle of the frame and "
     f"nothing else is in the frame at all. On the left, {WAVE_CLEAN} In the middle, {CLOCK} On the "
     f"right, {NOTES} There are no figures anywhere in this scene. "
     f"{FIG} {NOCAST} {SPARSE} {FB('soft coral')} {NOWORDS}"),

(27, f"A row of ordinary trainees standing evenly together, matching one another, on a GOLDEN YELLOW "
     f"background. {ROW(R27)} "
     f"{FIG} {NOCAST} {SPARSE} {FB('golden yellow')} {NOWORDS}"),

(28, f"A singer standing at a low archway she has grown too tall to walk under, on a PALE STONE "
     f"background. {ARCH} stands right of centre. {SINGER} stands immediately to its left on the same "
     f"ground line, clearly taller than the curved beam across the top of it. "
     f"{FIG} {RES} {SPARSE} {FB('pale stone')} {NOWORDS}"),

(29, f"A singer stopped at a low archway, on a DUSTY PLUM background. {ARCH} stands in the middle of "
     f"the frame. {SINGER} stands on the left of the frame facing it, clearly taller than its beam, "
     f"with the open space under the arch completely empty. "
     f"{FIG} {RES} {SPARSE} {FB('dusty plum')} {NOWORDS}"),

(30, f"A singer between a clock and a calendar, with time itself having been the disqualification, on a "
     f"DEEP TEAL background. {SINGER} stands in the middle of the frame. On the left of the frame, "
     f"{CLOCK} On the right of the frame, {CAL} "
     f"{FIG} {RES} {SPARSE} {FB('deep teal')} {NOWORDS}"),

(31, f"A singer alone in a practice room under a single lamp, on a CHOCOLATE BROWN background. {LAMP} "
     f"hangs from the top of the frame in the middle. {SINGER} stands alone on the ground line "
     f"directly beneath it and is the only figure in the frame. The rest of the frame is entirely "
     f"empty. "
     f"{FIG} {RES} {SPARSE} {FB('chocolate brown')} {NOWORDS}"),

(32, f"Two identical grey notices side by side, impossible to tell apart, on a COOL SLATE BLUE "
     f"background. Two copies of the following stand upright side by side in the middle of the frame, "
     f"exactly the same size and identical to each other: {DOC} There are no figures anywhere in this "
     f"scene. "
     f"{FIG} {NOCAST} {SPARSE} {FB('cool slate blue')} {NOWORDS}"),

(33, f"A row of trainees with one place in it left empty, on a WARM CREAM background. {ROW(R33)} Standing in that gap, on the same ground line and at "
     f"exactly the same height as the figures, {ABSENT} "
     f"{FIG} {NOCAST} {SPARSE} {FB('warm cream')} {NOWORDS}"),

(34, f"A whole row of empty places where people used to stand, on a PALE DUSTY ROSE background. Five "
     f"copies of the following stand evenly spaced in a single horizontal row across the middle of the "
     f"frame, all the same height, all on one straight horizontal black ground line running the full "
     f"width of the frame: {ABSENT} There are no figures anywhere in this scene. "
     f"{FIG} {NOCAST} {SPARSE} {FB('pale dusty rose')} {NOWORDS}"),

# ---- PROOF ONE: the songwriter ----

(35, f"A singer walking out through a doorway, on a BURNT ORANGE background. {DOOR} stands right of "
     f"centre. {SINGER} stands immediately to its left, facing the opening. "
     f"{FIG} {RES} {SPARSE} {FB('burnt orange')} {NOWORDS}"),

(36, f"A singer beside three plain musical notes, on a SAGE GREEN background. {SINGER} stands on the "
     f"left of the frame. To her right at about the height of her head, {NOTES} "
     f"{FIG} {RES} {SPARSE} {FB('sage green')} {NOWORDS}"),

(37, f"A singer's melodies being sung by a row of other people, on a DUSTY PLUM background. {ROW(R37)} Above the row, {NOTES} Standing well apart from the row on the far left of the frame, "
     f"not part of it, is {SINGER} "
     f"{FIG} {RES} {SPARSE} {FB('dusty plum')} {NOWORDS}"),

(38, f"A melody handed over on company paperwork, on a WARM TERRACOTTA background. On the left of the "
     f"frame, {DOC} On the right of the frame, well clear of it, {NOTES} There are no figures anywhere "
     f"in this scene. "
     f"{FIG} {NOCAST} {SPARSE} {FB('warm terracotta')} {NOWORDS}"),

(39, f"A company trophy standing next to somebody else's melody, on a DEEP NAVY BLUE background. On "
     f"the left of the frame, {TROPHY} On the right of the frame, {NOTES} There are no figures anywhere "
     f"in this scene. "
     f"{FIG} {NOCAST} {SPARSE} {FB('deep navy blue')} {NOWORDS}"),

(40, f"Other people singing at the microphone while the singer stands behind them, on a COOL SLATE BLUE "
     f"background. {ROW(R40)} In front of the row, {MIC1} Standing well behind and to the "
     f"far left, smaller and clearly apart from the row, is {SINGER} "
     f"{FIG} {RES} {SPARSE} {FB('cool slate blue')} {NOWORDS}"),

# ---- PROOF TWO: the cartoon ----

(41, f"A blank screen standing alone in an empty room, on a CHOCOLATE BROWN background. In the middle "
     f"of the frame, {SCREEN} There are no figures anywhere in this scene. "
     f"{FIG} {NOCAST} {SPARSE} {FB('chocolate brown')} {NOWORDS}"),

(42, f"A screen calling for exactly the rough voice that was rejected, on a DEEP TEAL background. On "
     f"the left of the frame, {SCREEN} On the right of the frame, {WAVE_ROUGH} There are no figures "
     f"anywhere in this scene. "
     f"{FIG} {NOCAST} {SPARSE} {FB('deep teal')} {NOWORDS}"),

(43, f"A singer writing for a screen at last, on a PALE DUSTY ROSE background. {SINGER} stands on the "
     f"left of the frame. In the middle of the frame, {NOTES} On the right of the frame, {SCREEN} "
     f"{FIG} {RES} {SPARSE} {FB('pale dusty rose')} {NOWORDS}"),

(44, f"One rough voice drawn enormous and reaching the top of the frame, on a GOLDEN YELLOW background. "
     f"Filling the frame from side to side and with its tallest spikes reaching well into the upper "
     f"third of the image, drawn larger than in any other frame, {WAVE_ROUGH} There are no figures "
     f"anywhere in this scene. "
     f"{FIG} {NOCAST} {SPARSE} {FB('golden yellow')} {NOWORDS}"),

(45, f"One tall bar standing far above three short ones, on a SOFT CORAL background. {BARS(B45)} There are no figures anywhere in this scene. "
     f"{FIG} {NOCAST} {SPARSE} {FB('soft coral')} {NOWORDS}"),

(46, f"Two awards standing side by side, on a DEEP NAVY BLUE background. On the left of the frame, "
     f"{TROPHY} On the right of the frame, well clear of it, {STATUE} There are no figures anywhere in "
     f"this scene. "
     f"{FIG} {NOCAST} {SPARSE} {FB('deep navy blue')} {NOWORDS}"),

(47, f"The same rough voice, unchanged, in a bright open frame, on a PALE STONE background. {SINGER} "
     f"stands on the left of the frame. Running across the frame to her right, exactly as jagged and "
     f"uneven as before, {WAVE_ROUGH} "
     f"{FIG} {RES} {SPARSE} {FB('pale stone')} {NOWORDS}"),

# ---- COMPLICATION ----

(48, f"A company man beside the shape that would not go through the hole, on a MUTED OLIVE GREEN "
     f"background. {SORTER(HOLE_EMPTY2)} On the left of the frame, in front of the hole, "
     f"{STARSHAPE} {COMPANY} stands on the far right of the frame, well clear of the panel. "
     f"{FIG} {RES} {SPARSE} {FB('muted olive green')} {NOWORDS}"),

(49, f"A round hole and a question it cannot answer, on a DUSTY PLUM background. {SORTER(HOLE_EMPTY2)} On the right of the frame, well clear of the panel, {QMARK} There are no figures "
     f"anywhere in this scene. "
     f"{FIG} {NOCAST} {SPARSE} {FB('dusty plum')} {NOWORDS}"),

(50, f"An empty lectern in an empty room, on a CHOCOLATE BROWN background. In the middle of the frame, "
     f"{LECTERN} There are no figures anywhere in this scene. "
     f"{FIG} {NOCAST} {SPARSE} {FB('chocolate brown')} {NOWORDS}"),

(51, f"A lectern facing a row of empty places where people used to be, on a WARM CREAM background. On "
     f"the far left of the frame, {LECTERN} Facing it across the frame, four copies of the following "
     f"stand evenly spaced in a horizontal row on one straight horizontal black ground line, all the "
     f"same height: {ABSENT} There are no figures anywhere in this scene. "
     f"{FIG} {NOCAST} {SPARSE} {FB('warm cream')} {NOWORDS}"),

(52, f"One solid figure standing in a row of empty outlines, on a PALE DUSTY ROSE background. Four "
     f"copies of the following stand evenly spaced across the frame on one straight horizontal black "
     f"ground line, all the same height: {ABSENT} Standing among them on the same ground line, in the "
     f"second position from the left and at the same height, is the one solid figure in the row: "
     f"{SINGER} "
     f"{FIG} {RES} {SPARSE} {FB('pale dusty rose')} {NOWORDS}"),

(53, f"A singer standing in an open doorway with no panel and no test to pass, on a SAGE GREEN "
     f"background. {DOOR} stands in the middle of the frame. {SINGER} stands directly inside the "
     f"opening, framed by it, with the rest of the frame completely empty. "
     f"{FIG} {RES} {SPARSE} {FB('sage green')} {NOWORDS}"),

# ---- THE COST ----

(54, f"A singer stepping onto a low empty stage of her own, on a BURNT ORANGE background. {STAGE} sits "
     f"in the lower middle of the frame. {SINGER} stands on top of it, alone, with nothing else on the "
     f"platform. "
     f"{FIG} {RES} {SPARSE} {FB('burnt orange')} {NOWORDS}"),

(55, f"A singer saying she never saw herself as an artist, on a COOL SLATE BLUE background. {SINGER} "
     f"stands on the left of the frame. Above and to her right, {BUBBLE(EMPTY_BUBBLE)} "
     f"{FIG} {RES} {SPARSE} {FB('cool slate blue')} {NOWORDS}"),

(56, f"A singer standing beside the empty outline of the star she never believed she was, on a WARM "
     f"CREAM background. {SINGER} stands left of centre. Directly to her right on the same ground line "
     f"and at exactly her height, {ABSENT} "
     f"{FIG} {RES} {SPARSE} {FB('warm cream')} {NOWORDS}"),

(57, f"A row of ordinary people asking a singer for more of her songs, on a PALE DUSTY ROSE background. "
     f"{ROW(R57)} Above the row, {NOTES} Standing on the far left of the "
     f"frame facing them is {SINGER} "
     f"{FIG} {RES} {SPARSE} {FB('pale dusty rose')} {NOWORDS}"),

(58, f"Three musical notes beside a small house they never got into, on a DEEP TEAL background. On the "
     f"left of the frame, {NOTES} On the right of the frame, well clear of them, {HOUSE} There are no "
     f"figures anywhere in this scene. "
     f"{FIG} {NOCAST} {SPARSE} {FB('deep teal')} {NOWORDS}"),

(59, f"A singer beside a single large question, on a DEEP NAVY BLUE background. {SINGER} stands on the "
     f"left of the frame. On the right of the frame, well clear of her, {QMARK} "
     f"{FIG} {RES} {SPARSE} {FB('deep navy blue')} {NOWORDS}"),

# ---- FINAL TAKEAWAY: the three endings ----

(60, f"A disc dropping through the hole while a jagged shape lies discarded on the ground, on a MUTED "
     f"OLIVE GREEN background. {SORTER(HOLE_FULL)} Lying flat on the ground line at "
     f"the foot of the panel on the left, {STARSHAPE} There are no figures anywhere in this scene. "
     f"{FIG} {NOCAST} {SPARSE} {FB('muted olive green')} {NOWORDS}"),

(61, f"A trainee standing on his own, the worst of the three endings, on a WARM TERRACOTTA background. "
     f"{TRAINEE} stands alone in the middle of the frame and is the only figure in it. The rest of the "
     f"frame is entirely empty. "
     f"{FIG} {RES} {SPARSE} {FB('warm terracotta')} {NOWORDS}"),

(62, f"The ordinary ending and the best case standing side by side, on a PALE STONE background. On the "
     f"left of the frame, {COACH} Beside him on the ground line, {BOX} On the right of the frame, well "
     f"clear of them both, {SINGER} "
     f"{FIG} {RES} {SPARSE} {FB('pale stone')} {NOWORDS}"),

(63, f"A long row of empty outlines standing for everyone who was never counted, on a WARM CREAM "
     f"background. Six copies of the following stand evenly spaced in a single horizontal row across "
     f"the full width of the frame, all exactly the same height, all on one straight horizontal black "
     f"ground line: {ABSENT} There are no figures anywhere in this scene. "
     f"{FIG} {NOCAST} {SPARSE} {FB('warm cream')} {NOWORDS}"),

(64, f"A singer walking out through a doorway with her own voice beside her, on a SOFT CORAL "
     f"background. {DOOR} stands on the right of the frame. {SINGER} stands immediately to its left, "
     f"facing the opening. Running across the left of the frame behind her, {WAVE_ROUGH} "
     f"{FIG} {RES} {SPARSE} {FB('soft coral')} {NOWORDS}"),

(65, f"A singer singing to an enormous stadium, the same picture the video opened on, on a DEEP NAVY "
     f"BLUE background. {SINGER} stands in the lower middle of the frame with {MIC1} directly in front "
     f"of her. Filling the whole upper half of the frame behind her, much larger than she is, {STADIUM} "
     f"{FIG} {RES} {SPARSE} {FB('deep navy blue')} {NOWORDS}"),

]
