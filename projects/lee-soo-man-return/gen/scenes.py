# -*- coding: utf-8 -*-
"""The 168 scenes, one per cut point in 03-cuts.txt.

NOT A FIXED GRID. Every previous Kpop All Day project cut stage 3 on a 10-second
grid, so frame N always began at (N-1)*10 and the editor could find any frame by
arithmetic. The editor asked for this one to be cut on the AUDIO instead: one
image per content beat, each with its own timestamp, each about what is actually
being said at that moment. The timestamps therefore come from the rendered
alignment via bin/phrase_times.py and are MEASURED, not computed, and the frame
count falls out of the writing rather than out of the runtime.

Holds run from 1.2s to 18.8s, median 9.1s.

TWO SCENES HAVE NO FRAME. Beat 13 is the channel intro and beat 168 is the
sign-off; both are branded spans that belong to the editor, who drops the
channel's own visuals over them. They stay in the cut list so the timestamps
after them stay true, and they are listed in the scene doc header as deliberate
gaps - docs/prompting.md section 6b.
"""
from clauses import (FIG, FREE, NEAR, NOWORDS, SPARSE, BUILDING, COUNT_NEIGHBOURS,
                     FB, ROWOF, COUNTED, RESERVED, RESERVED_NAMES, COMPANY, ACCENT,
                     GROUNDS, CLASH, RES, NOCAST, NOOBJ, PLAIN, CROWD,
                     FOUNDER, YOUNGER, PERFORMERS, PERFORMER_GROUP,
                     BIGCO, SMALLCO, PIPE, COINS, SHEET, BOARD, STAGE, RISE,
                     LAND, CAMERAS, DOORWAY)

INDIGO, CRIMSON, GREEN = RESERVED_NAMES

BRANDED = (13, 168)

# The founder is white-haired in every scene from 1985 on, and that white hair is
# how the viewer finds him. Beats 14-24 are 1952-1985, where a white-haired pop
# singer would simply be wrong, so those scenes draw him with black hair and say
# outright that it is the same person younger. The INDIGO JACKET is what carries
# the identity across the switch, and it is also the only part of it that
# bin/check_frames.py can see.
YOUNG_FOUNDER = ("one adult figure in a " + INDIGO + " jacket with short flat solid "
                 "BLACK hair, drawn slightly taller than everybody else in the "
                 "frame. He is the same person as the white-haired founder in the "
                 "other drawings, shown as a young man, so his jacket is the same "
                 "colour and only his hair is different")


CHILD_FOUNDER = ("one CHILD-SIZED figure in a " + INDIGO + " jacket with short flat "
                 "solid BLACK hair, about two thirds the height of an adult figure. "
                 "He is the founder drawn as a boy, which is why his jacket is the "
                 "same colour as the white-haired founder's in the other drawings")

SCREEN = ("one single flat rectangular WHITE screen panel standing upright on a "
          "plain WARM BROWN stand, drawn with wobbly black outlines, with nothing "
          "written on it anywhere")

MIC = ("one single plain upright BLACK microphone stand, drawn as a simple thin "
       "vertical line with a small flat oval on top and a small flat base, and "
       "nothing else on it")

# Every entry is (number, guard, drawing). The guard picks which reserved-colour
# clause the prompt carries: 'res' where the scene names a cast figure, 'nocast'
# where there are figures but none of them is named, 'noobj' where there are no
# figures at all and no pipe or coins, and 'noobj+' where there are no figures but
# the pipe or the coins ARE drawn.
SCENES = [
 (1, 'res', STAGE + ", and standing on top of it in the middle of the frame " + FOUNDER
     + ". He stands alone on the platform with empty ground on both sides of him, "
     "facing the viewer"),
 (2, 'res', STAGE + " across the lower part of the frame with " + FOUNDER
     + " standing on it at the front left, and behind him, standing on the bare "
     "ground, TWO SEPARATE CLUSTERS with one clear wide gap between them: on the "
     "left " + PERFORMER_GROUP("LARGE", ", and this left cluster is clearly the "
     "bigger of the two") + ", and then after the gap, on the right, "
     + PERFORMER_GROUP("SMALLER", ", noticeably fewer figures than the left "
     "cluster and taking up less width")),
 (3, 'res', FOUNDER + ", standing alone in the middle of completely bare ground "
     "with nothing else in the frame at all, facing the viewer. There is nobody "
     "else in this drawing"),
 (4, 'res', SMALLCO + " standing on the ground on the left, with " + FOUNDER
     + " standing on the bare ground to the right of it, a clear gap between them, "
     "facing the building"),
 (5, 'nocast', BIGCO + " standing on the ground behind, and in front of it, lower in "
     "the frame, " + CROWD(", all of them child-sized figures about two thirds the "
     "height of an adult, standing in one wide row facing the viewer")),
 (6, 'res', BIGCO + " on the left with its doorway drawn as a plain closed "
     "rectangle, and " + FOUNDER + " on the right, walking toward the right edge of "
     "the frame with his back to the building, both feet on the ground"),
 (7, 'res', YOUNGER + ", standing in the middle of the frame holding up " + SCREEN
     + " beside him. His arm is a plain straight line with no hand and no fingers, "
     "ending where the stand begins"),
 (8, 'nocast', BOARD + " lying flat in the middle of the frame, with one plain "
     "figure standing on the left side of it and one plain figure standing on the "
     "right side of it, the two of them facing each other across the board. "
     + COUNTED("two", "figures")),
 (9, 'res', FOUNDER + " walking toward the right edge of the frame carrying "
     "nothing, with " + SHEET + " standing upright on the ground behind him on the "
     "left, and nothing else in the frame"),
 (10, 'noobj', SHEET + ", standing upright alone in the middle of completely bare "
      "ground, drawn large, with nothing else in the frame at all"),
 (11, 'res', RISE + " across the upper part of the frame, with " + FOUNDER
      + " standing on the ground below its low left end and "
      + PERFORMERS("two", ", standing together below its high right end")),
 (12, 'res', BIGCO + " standing on the ground at the left edge, " + STAGE
      + " on the ground at the right edge, and " + FOUNDER + " standing on the bare "
      "ground exactly between them in the middle of the frame, facing the viewer"),
 (14, 'res', YOUNG_FOUNDER + ", standing in the middle of the frame beside " + MIC
      + ". He is singing, and there is nobody else in the drawing"),
 (15, 'res', CHILD_FOUNDER + ", standing alone in the middle of completely bare "
      "ground with nothing else in the frame at all"),
 (16, 'res', BIGCO + " standing on the ground behind, and " + YOUNG_FOUNDER
      + " standing on the bare ground in front of it holding nothing, facing the "
      "viewer"),
 (17, 'res', YOUNG_FOUNDER + " standing beside " + MIC + " in the middle of the "
      "frame, with " + PLAIN("one", ", standing beside him on his left and also "
      "singing") + " The two of them stand side by side, both facing the viewer"),
 (18, 'res', YOUNG_FOUNDER + " standing alone in the middle of the frame facing the "
      "viewer, with " + SHEET + " standing upright on the ground beside him on the "
      "right"),
 (19, 'res', MIC + " lying flat on its side on the bare ground in the lower half of "
      "the frame, with " + YOUNG_FOUNDER + " standing well away from it on the "
      "right, facing the right edge of the frame and not touching it"),
 (20, 'res', LAND + " filling the middle of the frame, with " + YOUNG_FOUNDER
      + " standing on the bare ground at the right edge of the frame, well clear of "
      "the landmass and not touching it"),
 (21, 'res', YOUNG_FOUNDER + ", standing alone in the middle of completely bare "
      "ground facing the viewer, with nothing else in the frame at all"),
 (22, 'res', SCREEN + " standing on the ground on the left, with " + YOUNG_FOUNDER
      + " standing on the bare ground on the right facing it, a clear gap between "
      "them"),
 (23, 'res', SCREEN + " standing on the ground on the left with ONE plain small "
      "black silhouette of a dancing figure drawn flat on the white screen panel, "
      "and " + YOUNG_FOUNDER + " standing on the bare ground on the right facing "
      "it. The silhouette is a plain flat black shape with no features"),
 (24, 'res', LAND + " filling the left of the frame, with " + YOUNG_FOUNDER
      + " standing on the bare ground on the right of it, walking toward the right "
      "edge of the frame and well clear of the landmass"),
 (25, 'noobj+', COINS + ", sitting alone on completely bare ground in the middle of "
      "the frame, drawn large, with nothing else in the frame at all"),
 (26, 'res', SMALLCO + " standing on the ground in the middle of the frame, with "
      + FOUNDER + " standing on the bare ground beside it on the right, a clear gap "
      "between them, facing the viewer"),
 (27, 'res', SMALLCO + " standing on the ground behind on the left, with " + FOUNDER
      + " on the right and " + PERFORMERS("one", ", standing beside him") + ". The "
      "two figures stand side by side on the bare ground facing the viewer"),
 (28, 'res', BIGCO + " standing on the ground in the middle of the frame, with "
      + FOUNDER + " standing on the bare ground beside it on the right, facing the "
      "viewer"),
 (29, 'res', FOUNDER + " standing on the bare ground on the right of the frame "
      "facing LEFT toward " + BIGCO + " which stands on the ground on the left. He "
      "faces the building and the building is drawn large"),
 (30, 'res', PERFORMERS("four", ", standing in one evenly spaced row across the "
      "middle of the frame, all four facing the viewer and all four the same "
      "height") + ", with " + FOUNDER + " standing at the far left of the frame "
      "facing the row"),
 (31, 'res', PERFORMERS("four", ", standing in one evenly spaced row across the "
      "middle of the frame, all four facing the viewer") + ", with " + FOUNDER
      + " standing at the far right of the frame, his arm a plain straight line "
      "with no hand and no fingers raised toward the row"),
 (32, 'res', SHEET + " standing upright on the ground in the middle of the frame, "
      "with " + FOUNDER + " standing on the bare ground beside it on the left, "
      "facing the sheet"),
 (33, 'res', FOUNDER + " on the left, " + SHEET + " standing upright on the ground "
      "in the middle, and " + PERFORMERS("three", ", standing together in a small "
      "group on the right") + ". All of it sits in one row across the frame"),
 (34, 'res', "THREE SEPARATE SMALL GROUPS of child-sized figures standing in a wide "
      "row across the frame with two clear wide gaps between the groups: "
      + PERFORMERS("six", ", standing together as the leftmost group")
      + ", then a gap, then " + PERFORMERS("three", ", standing together as the "
      "middle group") + ", then a gap, then " + PERFORMERS("three", ", standing "
      "together as the rightmost group") + ". There is nobody else in the drawing"),
 (35, 'res', STAGE + " on the left with " + PERFORMERS("one", ", standing alone on "
      "top of it") + ", and " + LAND + " on the ground to the right of the stage, a "
      "clear gap between them"),
 (36, 'res', LAND + " filling most of the frame, with " + PERFORMERS("one", ", "
      "standing on the bare ground at the left edge of the frame, well clear of the "
      "landmass and not touching it")),
 (37, 'nocast', BIGCO + " standing on the ground behind on the left, and across the "
      "rest of the frame " + CROWD(", all of them child-sized figures about two "
      "thirds the height of an adult, standing in one long wide row facing the "
      "viewer")),
 (38, 'res', BIGCO + " on the left and " + SMALLCO + " on the right with a clear "
      "wide gap between them, and " + PERFORMERS("two", ", standing on the bare "
      "ground in the gap between the two buildings")),
 (39, 'noobj', BIGCO + " standing on the ground at the left of the frame, and to "
      "the right of it THREE separate copies of " + SMALLCO + ", standing in an "
      "evenly spaced row along the same ground line. Count them carefully: one "
      "large building and three small ones, four buildings in total"),
 (40, 'noobj', SHEET + " standing upright on the ground on the left of the frame, "
      "and " + BIGCO + " standing on the ground on the right, a clear wide gap "
      "between them and nothing else in the frame"),
]

SCENES += [
 (41, 'noobj', BIGCO + " standing on the ground on the left of the frame and "
      + SMALLCO + " standing on the ground on the right, a clear wide gap between "
      "them and nothing in the gap at all"),
 (42, 'res', BIGCO + " on the left and " + SMALLCO + " on the right, and "
      + FOUNDER + " standing on the bare ground directly beside the SMALL building "
      "on its right, clearly closer to the small building than to the large one"),
 (43, 'noobj+', BIGCO + " on the left, " + SMALLCO + " on the right, and joining "
      "them " + PIPE),
 (44, 'noobj+', BIGCO + " drawn large on the left, " + SMALLCO + " on the right, "
      + PIPE + ", and " + COINS + " sitting on the ground directly underneath the "
      "middle of the pipe"),
 (45, 'nocast', BIGCO + " standing on the ground behind, and in front of it "
      + ROWOF("five", ", every one of them facing the viewer and none of them "
      "touching the building") + ". " + COUNTED("five", "figures")),
 (46, 'noobj+', BIGCO + " on the left, " + SMALLCO + " on the right, " + PIPE
      + ", and " + COINS + " sitting on the ground at the FAR RIGHT of the frame "
      "beside the small building, well away from the large one"),
 (47, 'res', BIGCO + " standing on the ground on the left with " + FOUNDER
      + " standing on the bare ground OUTSIDE it to the right, a clear gap between "
      "him and the building, and " + SMALLCO + " standing on the ground at the far "
      "right of the frame"),
 (48, 'nocast', SHEET + " standing upright on the ground in the middle of the "
      "frame, with " + PLAIN("one", ", standing on the bare ground beside it on the "
      "left and facing it") + " " + BIGCO + " stands on the ground at the far right "
      "of the frame"),
 (49, 'noobj+', "TWO separate stacks of coin discs standing side by side on bare "
      "ground with a clear gap between them, both drawn as plain flat overlapping "
      + ACCENT + " circles with wobbly black outlines and no markings, no faces and "
      "no numbers on them: the stack on the LEFT is a tall stack of SIX discs and "
      "the stack on the RIGHT is a short stack of FIVE discs, so the two stacks are "
      "close to the same size. Count them carefully: six on the left, five on the "
      "right"),
 (50, 'noobj', BIGCO + " standing on the ground on the left and " + SMALLCO
      + " standing on the ground on the right, a clear wide gap between them, with "
      "NO pipe and nothing else at all in the gap. The two buildings are completely "
      "separate"),
 (51, 'nocast', ROWOF("three", ", all three facing the RIGHT of the frame rather "
      "than the viewer, standing on the left half of the frame") + ". "
      + COUNTED("three", "figures") + " " + SHEET + " stands upright on the ground "
      "on the right of the frame, and they are all facing it"),
 (52, 'noobj', SHEET + ", standing upright alone on bare ground, drawn large in the "
      "middle of the frame, and lying flat on the ground beside its foot ONE "
      "SECOND, SMALLER plain WHITE rectangular sheet about one quarter the size, "
      "drawn with a wobbly black outline and two plain abstract wavy lines on it "
      "and no readable writing of any kind"),
 (53, 'noobj+', SHEET + " standing upright on the ground on the left, and "
      + COINS + " sitting on the ground on the right, a clear gap between them"),
 (54, 'res', FOUNDER + " standing on the bare ground on the left of the frame, and "
      "stretching away to the right of him a long row of coin discs lying flat on "
      "the ground in a line, drawn as plain flat " + ACCENT + " circles with wobbly "
      "black outlines and no markings on them, the row running all the way to the "
      "right edge of the frame"),
 (55, 'nocast', BIGCO + " standing on the ground on the right of the frame, drawn "
      "large, with " + PLAIN("one", ", standing on the bare ground at the far LEFT "
      "of the frame, drawn small and facing the building across a wide empty gap")),
 (56, 'noobj', SHEET + " standing upright on the ground in the middle of the frame "
      "with ONE single thick BLACK diagonal line drawn straight across it from "
      "corner to corner. The black line is BROKEN, interrupted with a clear gap "
      "wherever it would cross one of the wavy marks, so every wavy mark stays "
      "complete"),
 (57, 'nocast', BOARD + " lying flat in the middle of the frame, with "
      + ROWOF("three", ", standing in a row along the LEFT edge of the frame facing "
      "right toward the board") + ". " + COUNTED("three", "figures")),
 (58, 'noobj', BIGCO + " standing on the ground in the middle of the frame with ONE "
      "single thick BLACK vertical line drawn straight down through the middle of "
      "it, splitting the building shape into two equal halves that still sit side "
      "by side and still touch"),
 (59, 'noobj', "THREE separate copies of " + SMALLCO + ", standing in an evenly "
      "spaced row along one straight horizontal black ground line that runs the "
      "full width of the frame, with clear gaps between them. Count them carefully: "
      "three small buildings, not two and not four. There is no large building in "
      "this drawing"),
 (60, 'nocast', BIGCO + " standing on the ground on the left, and " + PLAIN("one",
      ", standing on the bare ground on the right of the frame facing LEFT toward "
      "the building across a clear gap")),
 (61, 'noobj', BIGCO + " standing on the ground on the left of the frame and ONE "
      "flat rectangular WARM BROWN building shape of exactly the same height and "
      "width standing on the ground on the right, drawn with wobbly black outlines "
      "and no windows, no sign and no writing on it. The two buildings are the same "
      "size and stand a clear gap apart"),
 (62, 'res', BIGCO + " standing on the ground drawn large in the middle of the "
      "frame, with " + FOUNDER + " standing on the bare ground at the far right "
      "edge, drawn small and pushed out to the very edge of the frame"),
 (63, 'res', FOUNDER + ", standing alone on completely bare ground in the middle of "
      "the frame, facing the RIGHT edge of the frame with his back to the left, and "
      "nothing else in the drawing at all"),
 (64, 'res', FOUNDER + " on the left, and on the right ONE flat rectangular DEEP "
      "OLIVE building shape with a flat roofline and a small plain rectangular "
      "doorway, drawn with wobbly black outlines and no windows, no sign and no "
      "writing on it. He faces the olive building, and " + BIGCO + " stands on the "
      "ground far away at the left edge behind him"),
 (65, 'noobj', "ONE flat rectangular DEEP OLIVE building shape standing on the "
      "ground on the left of the frame and " + BIGCO + " standing on the ground on "
      "the right, both drawn the same height with wobbly black outlines and no "
      "windows, no sign and no writing on either of them, a clear wide gap between "
      "them"),
 (66, 'noobj+', COINS + " sitting on the ground on the left of the frame, and on "
      "the right a MUCH TALLER stack of the same plain flat " + ACCENT + " coin "
      "discs, drawn as a vertical column of TEN overlapping circles laid out as TWO "
      "GROUPS with one clear gap: a group of FIVE and a group of FIVE, five plus "
      "five is ten"),
 (67, 'nocast', BOARD + " lying flat in the middle of the frame with "
      + ROWOF("four", ", standing in a row along the top edge of the board facing "
      "the viewer") + ". " + COUNTED("four", "figures")),
 (68, 'res', BOARD + " lying flat in the middle of the frame, with "
      + PLAIN("two", ", standing together on the LEFT side of the board") + " and "
      + FOUNDER + " standing on the RIGHT side of the board on his own, facing them "
      "across it"),
 (69, 'nocast', SCREEN + " standing on the ground in the middle of the frame, with "
      + PLAIN("one", ", standing on the bare ground beside it on the right and "
      "facing the viewer rather than the screen")),
 (70, 'res', YOUNGER + " standing on the left of the frame beside " + SCREEN
      + " which stands on the ground in the middle, and " + FOUNDER
      + " standing on the bare ground at the far RIGHT of the frame, facing away "
      "toward the right edge with his back to both of them"),
 (71, 'res', YOUNGER + " standing in the middle of the frame facing the viewer, "
      "with " + SHEET + " standing upright on the ground beside him on the right, "
      "and nobody else in the drawing"),
 (72, 'noobj', SMALLCO + " standing on the ground on the right of the frame, drawn "
      "ON ITS OWN with no other building anywhere in the drawing, and reaching "
      "toward it from the left edge ONE single thick BLACK horizontal arrow line "
      "with a simple triangular head pointing at the building"),
 (73, 'noobj+', SMALLCO + " standing on the ground on the right of the frame with "
      "no other building in the drawing, and " + COINS + " sitting on the ground "
      "beside it on the left, with ONE single thick BLACK horizontal arrow line "
      "with a simple triangular head running from the coins to the building"),
 (74, 'noobj', "ONE single plain small TREE standing on bare ground in the middle of "
      "the frame, drawn as a simple flat WARM BROWN trunk with one plain rounded "
      "PALE SAGE shape on top for leaves, with a wobbly black outline and no "
      "branches, no texture and no detail. There is nothing else in the frame"),
 (75, 'res', FOUNDER + " standing on the bare ground on the left of the frame "
      "facing the viewer with both arms down at his sides, and " + SHEET
      + " standing upright on the ground on the right, a clear wide gap between him "
      "and the sheet so he is not touching it"),
 (76, 'nocast', BIGCO + " standing on the ground on the right of the frame, and "
      + PLAIN("two", ", standing together on the bare ground on the left facing the "
      "building across a clear gap")),
 (77, 'nocast', SCREEN + " standing on the ground in the middle of the frame, with "
      + CROWD(", standing in one wide row along the bottom of the frame in front of "
      "the screen, all of them facing the screen with their backs to the viewer, so "
      "none of their faces is visible")),
 (78, 'res', FOUNDER + " standing alone in the middle of the frame facing the "
      "viewer with one arm raised, his arm a plain straight line with no hand and "
      "no fingers, and nothing else in the drawing"),
 (79, 'nocast', ROWOF("four", ", standing in a row across the middle of the frame") +
      ". " + COUNTED("four", "figures") + " ONE single thick BLACK vertical line is "
      "drawn straight down between the SECOND and THIRD figures, separating the row "
      "into a pair on the left and a pair on the right"),
 (80, 'noobj', BIGCO + " standing on the ground on the left of the frame and ONE "
      "flat rectangular WARM BROWN building shape of the same size on the right, "
      "drawn with wobbly black outlines and no windows, no sign and no writing on "
      "it, with ONE thick BLACK X drawn over the BROWN building only. The two "
      "strokes of the X are BROKEN, interrupted with clear gaps wherever they would "
      "cross the building outline, so the building shape stays completely readable"),
]

SCENES += [
 (81, 'res', FOUNDER + " standing on top of " + STAGE + " in the middle of the "
      "frame with both arms down at his sides, facing the viewer, and nothing else "
      "in the drawing"),
 (82, 'noobj', RISE + " drawn large across the frame, with ONE single thin "
      "HORIZONTAL BLACK dashed line running the full width of the frame and "
      "crossing the climbing line about halfway up, so the climbing line starts "
      "below the dashed line on the left and finishes above it on the right"),
 (83, 'noobj+', "ONE single plain flat " + ACCENT + " coin disc lying alone on bare "
      "ground in the middle of the frame, drawn with a wobbly black outline and no "
      "markings, no face and no numbers on it, drawn SMALL against a large empty "
      "frame. Count it carefully: ONE disc, not two"),
 (84, 'nocast', BOARD + " lying flat in the middle of the frame with "
      + PLAIN("one", ", standing on the RIGHT side of the board on its own, facing "
      "left across it, with the whole left side of the board empty")),
 (85, 'noobj+', "TWO separate stacks of coin discs standing side by side on bare "
      "ground with a clear gap between them, both drawn as plain flat overlapping "
      + ACCENT + " circles with wobbly black outlines and no markings on them: the "
      "stack on the LEFT is FOUR discs tall and the stack on the RIGHT is FIVE "
      "discs tall, so the right stack is clearly the taller of the two"),
 (86, 'noobj+', "ONE very tall single column of plain flat " + ACCENT + " coin "
      "discs standing on bare ground in the middle of the frame, drawn as "
      "overlapping circles with wobbly black outlines and no markings on them, laid "
      "out as TWO GROUPS with one clear gap between the groups: a group of SIX at "
      "the bottom and a group of SIX above it, six plus six is twelve"),
 (87, 'noobj', RISE + " drawn across the frame, with ONE small plain BLACK filled "
      "circle drawn at the very top of its high right end to mark the highest "
      "point, and nothing else in the frame"),
 (88, 'nocast', PLAIN("one", ", standing alone in the middle of completely bare "
      "ground facing the viewer with both arms down at its sides") +
      " There is nothing else in this drawing at all"),
 (89, 'nocast', "ONE flat rectangular WARM BROWN building shape standing on the "
      "ground on the left of the frame and ONE flat rectangular DEEP OLIVE building "
      "shape standing on the ground on the right, both drawn the same height with "
      "wobbly black outlines and no windows, no sign and no writing on either, and "
      + PLAIN("one", ", standing on the bare ground in the gap between them facing "
      "the viewer")),
 (90, 'noobj+', "ONE flat rectangular DEEP OLIVE building shape on the left of the "
      "frame and ONE flat rectangular WARM BROWN building shape on the right, both "
      "the same height with wobbly black outlines and no windows and no writing on "
      "either, and running between them " + PIPE.replace("from the side of the "
      "large building across to the side of the small building",
      "from the side of the olive building across to the side of the brown "
      "building")),
 (91, 'noobj+', COINS + " sitting on bare ground on the left of the frame, and on "
      "the right a taller stack of the same plain flat " + ACCENT + " discs drawn as "
      "a column of SIX overlapping circles, with ONE single thick BLACK horizontal "
      "arrow line with a simple triangular head running from the small stack to the "
      "tall one"),
 (92, 'res', FOUNDER + " standing on the bare ground at the far LEFT of the frame "
      "with empty hands and both arms down, and at the far RIGHT of the frame "
      + COINS + " sitting on the ground, with a wide completely empty gap between "
      "him and the coins"),
 (93, 'res', YOUNGER + " standing on the left of the frame facing the viewer, and "
      + FOUNDER + " standing on the bare ground on the right of the frame facing "
      "AWAY toward the right edge with his back to the younger figure, a clear gap "
      "between them"),
 (94, 'res', FOUNDER + " standing on the bare ground in the middle of the frame "
      "holding nothing, with ONE single plain flat " + ACCENT + " coin disc lying on "
      "the ground close beside his feet and a much taller stack of SIX of the same "
      "plain flat " + ACCENT + " discs standing on the ground at the far right edge "
      "of the frame, well away from him"),
 (95, 'res', DOORWAY + " standing on the ground in the middle of the frame, with "
      + FOUNDER + " standing on the bare ground on the LEFT of it facing it, a "
      "clear gap between him and the frame so he is not touching it and not "
      "standing in it"),
 (96, 'noobj', BOARD + " lying flat alone on bare ground in the middle of the "
      "frame, drawn large, with nothing standing on it and nobody in the drawing"),
 (97, 'nocast', PLAIN("one", ", standing in the middle of the frame facing the "
      "viewer") + " " + RISE + " is drawn behind it across the upper part of the "
      "frame, and a single thin HORIZONTAL BLACK dashed line runs the full width of "
      "the frame below the climbing line"),
 (98, 'nocast', DOORWAY + " standing on the ground in the middle of the frame with "
      + PLAIN("one", ", standing on the bare ground directly BEHIND the open gap of "
      "the frame so the frame surrounds it, both feet on the ground")),
 (99, 'nocast', PLAIN("one", ", standing on the bare ground on the right of the "
      "frame facing the viewer") + " " + DOORWAY + " stands on the ground on the "
      "LEFT of the frame with its open gap completely empty, and the figure stands "
      "well clear of it"),
 (100, 'nocast', SHEET + " standing upright on the ground in the middle of the "
      "frame, with " + PLAIN("two", ", standing together on the bare ground on the "
      "left facing it") + " The sheet is drawn with its wavy marks only on the "
      "TOP HALF, and the bottom half of the sheet is left completely blank white"),
 (101, 'res', FOUNDER + " standing alone on the bare ground on the right of the "
      "frame facing LEFT across a wide completely empty frame, with nothing on the "
      "left side at all"),
 (102, 'res', FOUNDER + " standing on the bare ground in the middle of the frame "
      "facing the viewer, and drawn on the ground around his feet ONE single plain "
      "BLACK circle outline, drawn as a simple wobbly ring lying flat on the ground "
      "with him standing inside it"),
 (103, 'res', LAND + " filling the right of the frame, with " + FOUNDER
      + " standing on the bare ground at the far LEFT edge of the frame, well clear "
      "of the landmass and not touching it, facing the landmass across the gap"),
 (104, 'res', FOUNDER + " standing on the bare ground in the middle of the frame "
      "facing the viewer, with " + SHEET + " standing upright on the ground beside "
      "him on the right and ONE single plain BLACK circle outline drawn flat on the "
      "ground around his feet"),
 (105, 'res', LAND + " on the left of the frame and a SECOND, SEPARATE copy of the "
      "same plain rounded PALE SAGE landmass shape on the right, both with wobbly "
      "black outlines and no coastline detail and no writing on them, and "
      + FOUNDER + " standing on the bare ground in the gap between the two "
      "landmasses, touching neither"),
 (106, 'noobj', SHEET + " standing upright on the ground on the left of the frame "
      "and " + LAND + " on the right, a clear gap between them and nothing else in "
      "the frame"),
 (107, 'res', BIGCO + " standing on the ground on the LEFT of the frame with its "
      "doorway drawn as a plain closed rectangle, and " + FOUNDER + " standing on "
      "the bare ground on the far RIGHT holding " + SHEET.replace("one single large "
      "plain WHITE rectangular sheet of paper standing upright", "one small plain "
      "WHITE rectangular sheet of paper") + ". His arm is a plain straight line "
      "with no hand and no fingers, ending where the sheet begins"),
 (108, 'res', LAND + " filling the middle of the frame with " + FOUNDER
      + " standing on the bare ground at the right edge facing the landmass, and "
      "ONE single thick BLACK horizontal arrow line with a simple triangular head "
      "running from him OUT past the landmass toward the LEFT edge of the frame"),
 (109, 'res', FOUNDER + " standing alone on the bare ground on the left of the "
      "frame, facing the RIGHT edge, with nothing else in the drawing"),
 (110, 'res', LAND + " on the left and a SECOND, SEPARATE copy of the same plain "
      "rounded PALE SAGE landmass shape on the right, and " + FOUNDER
      + " standing on the bare ground in the gap between them, facing the RIGHT "
      "landmass, with ONE single thick BLACK arrow line with a simple triangular "
      "head running from him to that right landmass only"),
 (111, 'nocast', "ONE flat rectangular WARM CHOCOLATE building shape standing on "
      "the ground on the left of the frame and ONE flat rectangular DEEP OLIVE "
      "building shape standing on the ground on the right, both drawn with wobbly "
      "black outlines and no windows, no sign and no writing on either. The "
      "CHOCOLATE building is clearly the TALLER of the two. " + PLAIN("one", ", "
      "standing on the bare ground in the gap between them")),
 (112, 'noobj', LAND + " drawn large in the middle of the frame, with exactly FOUR "
      "small plain BLACK filled circles drawn on it, spaced well apart and not "
      "touching each other. Count them carefully: four circles, not three and not "
      "five"),
 (113, 'res', LAND + " on the left of the frame, and " + PERFORMERS("five", ", "
      "standing together in one small evenly spaced row on the bare ground to the "
      "RIGHT of the landmass, all five facing the viewer")),
 (114, 'nocast', DOORWAY + " standing on the ground on the right of the frame, with "
      + PLAIN("three", ", walking in a line toward the doorway from the left, all "
      "three facing RIGHT and all three in identical mid-stride poses, none of them "
      "touching the doorway")),
 (115, 'nocast', SHEET + " standing upright on the ground in the middle of the "
      "frame, with " + PLAIN("one", ", standing on the bare ground beside it on the "
      "right facing the viewer, one arm a plain straight line with no hand and no "
      "fingers reaching toward the sheet without touching it")),
 (116, 'nocast', "ONE flat rectangular DEEP OLIVE building shape standing on the "
      "ground on the right of the frame with wobbly black outlines and no windows "
      "and no writing on it, and " + PLAIN("one", ", standing on the bare ground on "
      "the left facing the olive building across a clear gap")),
 (117, 'nocast', ROWOF("two", ", standing side by side in the middle of the frame "
      "with the LEFT figure drawn slightly taller than the right one") + ". "
      + COUNTED("two", "figures")),
 (118, 'res', FOUNDER + " standing on the left of the frame and " + PLAIN("one",
      ", standing on the bare ground beside him on the right facing the viewer")
      + " They stand close together, and ONE single short thick BLACK horizontal "
      "line is drawn on the ground between their feet, joining them"),
 (119, 'res', FOUNDER + " standing in the MIDDLE of the frame facing the viewer, "
      "with " + YOUNGER + " standing on the bare ground at the far LEFT edge facing "
      "away toward the left, and " + PLAIN("one", ", standing on the bare ground "
      "close beside the founder on his RIGHT and facing the same way he does")
      + " ONE single thick BLACK vertical line is drawn straight down between the "
      "founder and the figure on the far left, separating them"),
 (120, 'nocast', PLAIN("one", ", standing alone on bare ground on the right of the "
      "frame facing LEFT across a wide empty frame") + " There is nothing on the "
      "left side of the frame at all"),
 (121, 'nocast', BIGCO + " standing on the ground on the left of the frame, and "
      + PLAIN("one", ", standing on the bare ground on the right, walking toward "
      "the RIGHT edge with its back to the building")),
 (122, 'nocast', BIGCO + " standing on the ground on the left with its doorway "
      "drawn as a plain closed rectangle, and " + PLAIN("one", ", standing alone on "
      "the bare ground on the right of the frame facing the viewer")),
 (123, 'nocast', "ONE flat rectangular SOFT LILAC building shape standing on the "
      "ground in the middle of the frame, drawn MUCH SMALLER than an adult figure "
      "is tall, with a flat roofline, a small plain rectangular doorway, wobbly "
      "black outlines and no windows, no sign and no writing on it, and "
      + PLAIN("one", ", standing on the bare ground beside it on the right")),
 (124, 'nocast', "ONE flat rectangular SOFT LILAC building shape standing on the "
      "ground in the MIDDLE of the frame, drawn small, with wobbly black outlines "
      "and no windows and no writing on it, and " + PLAIN("one", ", standing on the "
      "bare ground directly beside it") + " " + BIGCO + " stands on the ground at "
      "the far LEFT edge of the frame and ONE flat rectangular DEEP OLIVE building "
      "shape stands on the ground at the far RIGHT edge, both of them well away "
      "from the small lilac building, which sits alone between them"),
 (125, 'nocast', "ONE flat rectangular SOFT LILAC building shape standing alone on "
      "bare ground in the middle of the frame, drawn small, with wobbly black "
      "outlines and no windows and no writing on it, and " + PLAIN("one", ", "
      "standing on the bare ground beside it facing the viewer, both arms down at "
      "its sides") + " There is nothing else in the frame"),
]

SCENES += [
 (126, 'res', DOORWAY + " standing on the ground in the middle of the frame with "
      "its open gap completely empty, and " + FOUNDER + " standing on the bare "
      "ground on the RIGHT of it, having walked through, facing the right edge of "
      "the frame and not touching the frame"),
 (127, 'res', DOORWAY + " standing on the ground on the right of the frame with "
      + FOUNDER + " standing on the bare ground directly beside it on the right, "
      "and " + CROWD(", standing in one long row stretching away to the LEFT edge "
      "of the frame, every figure facing RIGHT toward the doorway rather than facing "
      "the viewer, all of them in identical standing poses")),
 (128, 'res', FOUNDER + " standing on the bare ground on the left of the frame, and "
      + PERFORMERS("three", ", standing together in a small group on the right "
      "facing him")),
 (129, 'res', DOORWAY + " standing on the ground in the middle of the frame, with "
      + FOUNDER + " standing on the bare ground directly beside its left edge "
      "facing the viewer, one arm a plain straight line with no hand and no fingers "
      "raised toward the open gap, and nobody else in the drawing"),
 (130, 'noobj', STAGE + " standing alone on bare ground in the middle of the frame, "
      "drawn large and completely empty with nothing standing on it and nobody in "
      "the drawing"),
 (131, 'res', STAGE + " across the lower part of the frame with TWO SEPARATE "
      "CLUSTERS standing on it and one clear wide gap between them: on the left "
      + PERFORMER_GROUP("LARGE", ", and this left cluster is clearly the bigger "
      "of the two") + ", and then after the gap, on the right, "
      + PERFORMER_GROUP("SMALLER", ", noticeably fewer figures than the left "
      "cluster and taking up less width")),
 (132, 'res', "ONE single large plain BLACK circle outline drawn high in the middle "
      "of the frame as a simple wobbly ring, standing for a planet, with nothing "
      "inside it, and below it on the bare ground " + PERFORMERS("four", ", "
      "standing together in one small row facing the viewer")),
 (133, 'res', CAMERAS + ", and standing on the bare ground in the middle of the "
      "ring " + FOUNDER + ", facing the viewer"),
 (134, 'res', CAMERAS + ", and standing on the bare ground in the middle of the "
      "ring " + PERFORMERS("one", ", facing the viewer with both arms out to the "
      "sides, each arm a plain straight line with no hand and no fingers")),
 (135, 'nocast', "THREE small plain WHITE rectangular picture panels standing "
      "upright in an evenly spaced row across the middle of the frame, each drawn "
      "with a wobbly black outline and no writing on it, and standing inside each "
      "panel ONE small plain figure, the SAME figure drawn three times in the same "
      "jacket colour but turned a different way in each panel: facing LEFT in the "
      "first panel, facing the VIEWER in the second, facing RIGHT in the third. "
      "Count them carefully: three panels and three figures, not two and not "
      "four"),
 (136, 'noobj', CAMERAS + ", with the middle of the ring left completely EMPTY and "
      "nobody in the drawing at all"),
 (137, 'nocast', SCREEN + " standing on the ground in the middle of the frame, "
      "with ONE single plain figure standing on the white panel drawn ENTIRELY "
      "WITH DOTTED BROKEN OUTLINES so it looks faint and not really there, with no "
      "solid outlines anywhere on it. It is the only figure in the drawing"),
 (138, 'res', STAGE + " with " + PERFORMERS("three", ", standing on it in a row "
      "facing the viewer, all three with their mouths drawn as a plain straight "
      "short horizontal black line rather than a curved one") + ", and nothing else "
      "in the frame"),
 (139, 'nocast', SCREEN + " standing on the ground on the right of the frame, and "
      + CROWD(", standing in one wide row along the left of the frame facing RIGHT "
      "toward the screen rather than facing the viewer")),
 (140, 'res', PERFORMERS("two", ", standing side by side in the middle of the frame "
      "facing the viewer, the two of them drawn exactly the same height and in "
      "identical poses") + ". There is nothing else in the drawing"),
 (141, 'res', "THREE SEPARATE GROUPS of child-sized figures standing in a wide row "
      "across the frame with two clear wide gaps between the groups: "
      + PERFORMERS("three", ", standing together as the LEFT group, drawn the "
      "SHORTEST of the three groups") + ", then a gap, then "
      + PERFORMERS("four", ", standing together as the MIDDLE group, drawn slightly "
      "taller than the left group") + ", then a gap, then "
      + PERFORMERS("two", ", standing together as the RIGHT group, drawn the "
      "tallest of the three groups")),
 (142, 'res', PERFORMERS("three", ", standing in one evenly spaced row across the "
      "middle of the frame, all three facing the viewer, with the LEFT figure drawn "
      "clearly the shortest of the three") + ". There is nothing else in the "
      "drawing"),
 (143, 'res', FOUNDER + " standing on the bare ground on the left of the frame "
      "facing right, and " + PERFORMERS("two", ", standing together on the right "
      "facing him, both drawn the same height") + ". ONE single short thick BLACK "
      "horizontal line is drawn on the ground between him and them"),
 (144, 'res', SHEET + " standing upright on the ground on the right of the frame, "
      "and " + FOUNDER + " standing on the bare ground on the left facing it across "
      "a clear gap, one arm a plain straight line with no hand and no fingers "
      "raised toward it without touching it"),
 (145, 'nocast', PLAIN("one", ", standing alone in the middle of the frame facing "
      "the viewer with both arms down at its sides") + " " + SHEET + " stands "
      "upright on the ground beside it on the right"),
 (146, 'res', PERFORMERS("one", ", standing on the bare ground on the LEFT of the "
      "frame") + ", and standing on the bare ground on the RIGHT of the frame ONE "
      "adult-height figure in a WARM BROWN jacket with short flat solid black hair, "
      "and between them a wide empty gap. The child figure and the adult figure are "
      "clearly different heights"),
 (147, 'res', PERFORMERS("two", ", standing side by side in the middle of the frame "
      "facing the viewer, drawn exactly the same height, the LEFT one with its arms "
      "down at its sides and the RIGHT one with both arms out to the sides, each "
      "arm a plain straight line with no hand and no fingers")),
 (148, 'nocast', STAGE + " standing empty on bare ground on the left of the frame "
      "with nothing on it, and " + PLAIN("one", ", standing on the bare ground on "
      "the right facing the viewer with both arms down at its sides")),
 (149, 'noobj', RISE + " drawn large across the whole frame, climbing steeply from "
      "the very bottom left corner to the very top right, with nothing else in the "
      "frame at all"),
 (150, 'res', RISE + " across the upper part of the frame, and standing on the bare "
      "ground below its high right end " + PERFORMERS("one", ", facing the viewer"))
      ,
 (151, 'noobj', "FOUR separate plain upright bars standing side by side in a row on "
      "one straight horizontal black ground line, drawn as simple flat WARM BROWN "
      "rectangles with wobbly black outlines and no writing on them, laid out as "
      "TWO GROUPS with one clear gap between the groups: a group of TWO on the left "
      "and a group of TWO on the right, two plus two is four. The LEFTMOST bar is "
      "clearly the TALLEST of the four"),
 (152, 'noobj', "TWO separate plain upright bars standing side by side with a clear "
      "gap between them on one straight horizontal black ground line, both drawn as "
      "simple flat WARM BROWN rectangles with wobbly black outlines and no writing "
      "on them. The bar on the LEFT is clearly TALLER than the bar on the right. "
      + COUNTED("two", "bars")),
 (153, 'res', PERFORMERS("nine", ", standing together on the LEFT half of the frame "
      "in one group laid out as a group of FIVE and a group of FOUR, five plus four "
      "is nine") + ", and " + FOUNDER + " standing on the bare ground at the far "
      "RIGHT edge of the frame facing them"),
 (154, 'nocast', ROWOF("many", ", every single figure drawn entirely with DOTTED "
      "BROKEN outlines so the whole row looks faint, with no solid outlines "
      "anywhere on any of them") + ". The row sits alone in the frame"),
 (155, 'res', FOUNDER + " standing alone in the middle of completely bare ground "
      "facing the viewer, and nothing else in the frame at all"),
 (156, 'res', FOUNDER + " standing on the left of the frame facing the viewer, with "
      + CAMERAS.replace("arranged evenly in a ring", "arranged evenly in a row "
      "along the right of the frame") + ", all of them well clear of him"),
 (157, 'res', FOUNDER + " standing on the bare ground in the middle of the frame "
      "facing the viewer, with " + BIGCO + " standing on the ground at the far LEFT "
      "edge and " + COINS + " sitting on the ground at the far RIGHT edge, both of "
      "them well away from him and a wide empty gap on either side of him"),
 (158, 'res', "ONE flat rectangular DEEP OLIVE building shape standing on the "
      "ground on the right of the frame with wobbly black outlines and no windows "
      "and no writing on it, with " + FOUNDER + " standing on the bare ground "
      "directly beside it, and " + PLAIN("two", ", standing together on the bare "
      "ground on his other side") + " " + BIGCO + " stands on the ground at the far "
      "LEFT edge of the frame, well away from all of them, on the same ground line"),
 (159, 'res', FOUNDER + " standing alone in the middle of the frame facing the "
      "viewer, his mouth drawn as a plain straight short horizontal black line "
      "rather than a curved one, and nothing else in the drawing"),
 (160, 'res', FOUNDER + " standing on the bare ground on the right of the frame "
      "facing LEFT, with ONE thick BLACK X drawn on the bare ground to his left. "
      "The two strokes of the X lie flat on the ground, well clear of his feet"),
 (161, 'res', SHEET + " standing upright on the ground on the left of the frame, "
      + FOUNDER + " standing on the bare ground in the middle facing the viewer, "
      "and " + PERFORMERS("one", ", standing on the bare ground on the right") +
      ". The three of them sit in one evenly spaced row across the frame"),
 (162, 'res', FOUNDER + " standing on the bare ground at the far RIGHT of the "
      "frame holding nothing, and on the LEFT " + BIGCO + " drawn entirely with "
      "DOTTED BROKEN outlines so it looks faint, with no solid outlines anywhere on "
      "it. He is drawn with normal solid outlines"),
 (163, 'res', FOUNDER + " standing on the bare ground on the left of the frame, and "
      + PERFORMERS("six", ", standing together on the right in one group laid out "
      "as a group of THREE and a group of THREE, three plus three is six, all of "
      "them facing the viewer")),
 (164, 'noobj', "ONE single plain upright bar standing alone on one straight "
      "horizontal black ground line in the middle of the frame, drawn as a simple "
      "flat WARM BROWN rectangle with a wobbly black outline and no writing on it, "
      "drawn TALL so its top reaches close to the top edge of the frame. Count it "
      "carefully: ONE bar, not two"),
 (165, 'res', BIGCO + " standing on the ground at the far LEFT edge of the frame "
      "drawn entirely with DOTTED BROKEN outlines so it looks faint, and "
      + FOUNDER + " standing on the bare ground at the far RIGHT edge drawn with "
      "normal solid outlines, with a wide completely empty gap between them"),
 (166, 'noobj', BIGCO + " standing alone on the ground in the middle of the frame, "
      "drawn entirely with DOTTED BROKEN outlines so the whole building looks "
      "faint, with no solid outlines anywhere on it and nothing else in the frame"),
 (167, 'nocast', SCREEN + " standing on the ground on the right of the frame with "
      "nothing on its panel, and " + CROWD(", standing in one wide row along the "
      "left of the frame facing RIGHT toward the screen rather than facing the "
      "viewer")),
]


# ---------------------------------------------------------------------------
# BACKGROUNDS
# ---------------------------------------------------------------------------
# Six grounds on rotation. Two rules, and the second one is why this is not a
# plain modulo:
#
#  1. A GROUND MUST NOT CLASH WITH A COLOUR THE SCENE DRAWS. CLASH in clauses.py
#     lists, for each ground, the reserved colours it could be confused with at
#     frame size. docs/prompting.md section 20 - a figure on its own colour cost
#     a reroll on a previous set, and it is findable in the doc before anything
#     is generated.
#  2. SUBSTITUTING A CLASHING GROUND MUST NOT COLLAPSE THE ROTATION. The naive
#     fix is one fixed substitute per slot, and on the previous project that
#     produced FOUR accidentally byte-identical scene pairs, because two scenes
#     with the same layout and the same substitute became the same prompt. So
#     each slot has a PAIR of substitutes and alternates between them on
#     successive passes through the rotation.

# Each slot keeps an ORDERED preference list of stand-ins rather than one fixed
# substitute. A fixed substitute is what collapsed the rotation on the previous
# project into four byte-identical scene pairs, and a FIXED PAIR is not enough
# either: scene 54 draws DEEP INDIGO and WARM OCHRE together, which rules out
# four of the six grounds at once, so a two-item pair can be entirely clashing.
# The rule below takes the first TWO grounds from the slot's preference list
# that are clean for this scene and alternates between them on successive
# passes through the rotation, so a scene always gets a clean ground and two
# scenes sharing a slot do not get the same one.
PREF = {
    0: ["pale primrose yellow", "pale aqua", "pale dusty rose", "pale apricot",
        "soft lavender"],
    1: ["soft sky blue", "pale aqua", "pale primrose yellow", "soft lavender",
        "pale apricot"],
    2: ["pale apricot", "pale primrose yellow", "pale aqua", "pale dusty rose",
        "soft sky blue"],
    3: ["pale dusty rose", "soft lavender", "soft sky blue",
        "pale primrose yellow", "pale apricot"],
    4: ["pale aqua", "pale dusty rose", "soft sky blue", "soft lavender",
        "pale apricot"],
    5: ["pale aqua", "soft sky blue", "pale dusty rose", "soft lavender",
        "pale primrose yellow"],
}


def _colours_in(body):
    """Which reserved or pinned colours this scene actually draws."""
    return [c for c in RESERVED_NAMES + [ACCENT] if c in body]


def _clean(g, drawn):
    return not any(c in CLASH[g] for c in drawn)


def bgof(n, body, pos):
    """The ground for scene n. `pos` is its index in the scene list, so the
    rotation steps once per FRAME rather than once per beat number - the two
    differ because the branded beats have no frame."""
    slot = pos % len(GROUNDS)
    drawn = _colours_in(body)
    g = GROUNDS[slot]
    if _clean(g, drawn):
        return g
    ok = [c for c in PREF[slot] if _clean(c, drawn)]
    if not ok:
        raise AssertionError(
            f"scene {n}: every ground in slot {slot}'s preference list clashes "
            f"with {drawn} - the palette needs a ground that is clean for that "
            "combination")
    if len(ok) == 1:
        return ok[0]
    return ok[(pos // len(GROUNDS)) % 2]


GUARDS = {'res': lambda: RES(), 'nocast': lambda: NOCAST(),
          'noobj': lambda: NOOBJ(False), 'noobj+': lambda: NOOBJ(True)}


def compose(n, mode, body, pos):
    """The full prompt for one frame, assembled in the house order.

    The anti-document preamble is added by the doc writer, not here, so it
    stays one verbatim block across every frame in the set.
    """
    bg = bgof(n, body, pos)
    people = mode in ('res', 'nocast')
    art = "an" if bg[0] in "aeiou" else "a"
    lead = f"A plain scene on {art} {bg.upper()} background"
    lead += "." if people else " with no people in it at all."
    parts = [lead, body + "."]
    if people:
        parts.append(FIG)
    parts.append(SPARSE)
    parts.append(GUARDS[mode]())
    parts.append(FB(bg))
    parts.append(NOWORDS)
    return bg, " ".join(" ".join(parts).split())


BUILT = [(n, mode, body, *compose(n, mode, body, pos))
         for pos, (n, mode, body) in enumerate(SCENES)]


# bin/check_frames.py reads `scenes.S` as (n, ..., body). BUILT carries more
# than that, so the alias is published rather than teaching the checker a second
# shape: the frame check is the only thing that catches a frame holding the
# WRONG scene's image, and it should not be the thing that needs porting every
# time a project's generator differs.
S = [(n, text) for n, mode, body, bg, text in BUILT]
