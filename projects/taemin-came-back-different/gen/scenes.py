# -*- coding: utf-8 -*-
# 81 fixed-grid scenes, one per 10s window (docs/fixed-grid-mode.md).
# Frame N starts at (N-1)*10s; the filename stems come from the chunker.
#
# Scenes 1 and 80 are a deliberate bookend: the same stage, the same figure,
# thirteen minutes apart - crowded with microphones at the start, alone with one
# at the end, facing the dotted outline of the man he had not met yet. A grid
# will not produce that on its own, so it is written by hand.
from clauses import *

S = []
def add(n, t, body): S.append((n, t, " ".join(body.split())))

# Long nested-call arguments are hoisted to constants: a quoted string cannot
# span an implicitly-concatenated f-string line break.
BLANK = "and the inside of the bubble is completely empty - nothing written in it, no letters, no marks and no dots"
QMARK = "and inside the bubble sits one single large plain black question mark and nothing else at all - no letters, no words and no other marks"
THREEPOS = "The row holds exactly THREE evenly spaced standing positions - count them carefully, three positions."
TWOPOS = "The row holds exactly TWO evenly spaced standing positions - count them carefully, two positions."

# ---------- HOOK: everywhere, and then not ----------
add(1, "0:00", f"""A plain scene on a WARM CREAM background. Across the lower third of the frame lies {STAGE}. Standing alone in the exact centre of that platform is {SUBJECT}. Surrounding him, standing on the platform, are exactly THREE identical tall thin straight black vertical microphone stands, each on a small flat black round base with one small rounded black microphone head on top - one to his left, one to his right and one directly in front of him - count them carefully, three stands. Floating in the empty background above him is {NOTE3}. {FIG} {RES} {SPARSE} {FB("warm cream")} {NOWORDS}""")

add(2, "0:10", f"""A plain scene on a DEEP PLUM background with no people in it at all. Standing in a single evenly spaced horizontal row across the middle of the frame are exactly THREE identical low wide flat WARM CREAM platforms with wobbly black outlines, all the same size, all sitting on one straight horizontal black ground line that runs the full width of the frame - count them carefully, three platforms. Directly above each platform floats one small solid black musical note drawn as one filled oval with one short straight stem - three platforms and three notes, one note each. {SPARSE} {FB("deep plum")} {NOWORDS}""")

add(3, "0:20", f"""A plain scene on a PALE STONE background with no people in it at all. In the centre of the frame stands {CAL}. Exactly ONE single cell of the calendar, in the middle of the grid, is filled solid with a much darker near-black colour - one filled cell and no others anywhere in the grid. Every other cell is completely empty. {SPARSE} {FB("pale stone")} {NOWORDS}""")

add(4, "0:30", f"""A plain scene on a CHOCOLATE BROWN background. Standing alone, very small, close to the far RIGHT edge of the frame is {SUBJECT}, with his head tilted slightly down. The whole rest of the frame, the entire left side and the whole middle, is completely empty background with nothing drawn in it at all. {FIG} {RES} {SPARSE} {FB("chocolate brown")} {NOWORDS}""")

add(5, "0:40", f"""A plain diagram on an OATMEAL background with no people in it at all. One long straight horizontal black line runs across the middle of the frame, starting hard at the LEFT edge. Sitting on the line, crowded together along its left half, are exactly EIGHT short vertical black tick marks, evenly spaced - count them in two groups of four, four ticks and then four more ticks, eight in total. The line STOPS dead at the middle of the frame with one short thick vertical black bar across its end, and the whole right half of the frame beyond that bar is completely empty background with nothing drawn in it at all. {SPARSE} {FB("oatmeal")} {NOWORDS}""")

add(6, "0:50", f"""A plain scene on a PALE DUSTY ROSE background. {ROW(TWOPOS)}
Counting from the left: position 1 holds {SUBJECT}. Position 2 holds no solid figure at all: it holds {UNKNOWN}. That is one solid figure and one dotted outline, two positions in total, and the ochre figure has his head turned toward the dotted outline beside him. {FIG} {RES} {SPARSE} {FB("pale dusty rose")} {NOWORDS}""")

add(7, "1:00", f"""A plain scene on a MUTED OLIVE GREEN background. On the left stands {SUBJECT}. Floating beside him at head height on the right is {BUBBLE(QMARK)}. {FIG} {RES} {SPARSE} {FB("muted olive green")} {NOWORDS}""")

add(8, "1:10", f"""A plain scene on a SOFT BUTTER YELLOW background with no people in it at all. In the centre of the frame lies {STAGE}, completely bare with nothing standing on it. Resting on the platform in its exact middle is {GLOW}. The whole rest of the frame is empty background. {SPARSE} {FB("soft butter yellow")} {NOWORDS}""")

# ---------- THE BREAK: the band, and the desk ----------
add(9, "1:20", f"""A plain scene on a DEEP NAVY BLUE background with no people in it at all. In the centre of the frame stands {CAL}. Exactly ONE single cell in the bottom right corner of the grid is filled solid with a much darker near-black colour - one filled cell and no others. Every other cell is completely empty. {SPARSE} {FB("deep navy blue")} {NOWORDS}""")

add(10, "1:30", f"""A plain scene on a PALE DUSTY ROSE background. In the centre stands {SUBJECT}. Both of his sleeves are bent up in front of him and their two tiny rounded white mitten hands hold {HORN} at chest height. Standing on the ground line to his right is {DRUM}. {FIG} {RES} {SPARSE} {FB("pale dusty rose")} {NOWORDS}""")

add(11, "1:40", f"""A plain scene on a PALE STONE background with no people in it at all. Standing in a single evenly spaced horizontal row across the middle of the frame are exactly FOUR identical plain CHARCOAL GRAPHITE GREY rectangles with wobbly black outlines, all exactly the same size, all sitting on one straight horizontal black ground line - count them carefully, four rectangles. The first three are upright and level. The FOURTH one, at the far right, is tipped over and lying flat on its side on the ground line. {SPARSE} {FB("pale stone")} {NOWORDS}""")

add(12, "1:50", f"""A plain scene on a CHOCOLATE BROWN background. On the right side of the frame stands {DESK}, and standing behind it facing the viewer is {SUBJECT}. Standing to the left of the desk, facing him, is {OFFICER}. Lying abandoned on the ground line over on the far LEFT of the frame, well away from them both, is {HORN}. {FIG} {RES} {SPARSE} {FB("chocolate brown")} {NOWORDS}""")

add(13, "2:00", f"""A plain scene on a WARM CREAM background with no people in it at all. Standing upright in the exact centre of the frame is {DOC}. The whole rest of the frame around it is completely empty background. {SPARSE} {FB("warm cream")} {NOWORDS}""")

add(14, "2:10", f"""A plain scene on a DEEP PLUM background with no people in it at all. Standing side by side in the middle of the frame are exactly TWO identical tall upright rectangular sheets of CHARCOAL GRAPHITE GREY paper with wobbly black outlines, the same size, each covered in short horizontal darker grey ruled lines standing in for text with no readable writing anywhere - count them carefully, two sheets. A clear gap separates them. {SPARSE} {FB("deep plum")} {NOWORDS}""")

add(15, "2:20", f"""A plain diagram on an OATMEAL background with no people in it at all. One long straight horizontal black line runs the full width of the frame across the middle. Sitting on the line at its exact centre is one short thick vertical black bar. To the RIGHT of that bar, on the line, sit exactly THREE small solid CHARCOAL GRAPHITE GREY squares with wobbly black outlines, evenly spaced. To the LEFT of the bar, on the line, sit exactly THREE more identical small solid CHARCOAL GRAPHITE GREY squares, also evenly spaced - three squares on each side of the bar, six squares in total. {SPARSE} {FB("oatmeal")} {NOWORDS}""")

add(16, "2:30", f"""A plain scene on a MUTED OLIVE GREEN background with no people in it at all. In the centre of the frame stands {CAL}. Exactly TWO single cells are filled solid with a much darker near-black colour: one cell in the top left corner of the grid and one cell in the bottom right corner - two filled cells and no others. Every other cell is completely empty. {SPARSE} {FB("muted olive green")} {NOWORDS}""")

add(17, "2:40", f"""A plain scene on a PALE DUSTY ROSE background with no people in it at all. Lying alone flat on its side on one straight horizontal black ground line, in the exact centre of the frame, is {HORN}. Resting on the ground line around it is {GLOW}. The whole rest of the frame is completely empty background with nothing else drawn in it at all. {SPARSE} {FB("pale dusty rose")} {NOWORDS}""")

add(18, "2:50", f"""A plain scene on a DEEP NAVY BLUE background with no people in it at all. In the centre of the frame stands {CAL}, and every single cell of the grid is completely empty - not one cell is filled, not one cell is marked, and there is nothing written or drawn in any of them. {SPARSE} {FB("deep navy blue")} {NOWORDS}""")

add(19, "3:00", f"""A plain scene on a SOFT BUTTER YELLOW background. In the exact centre of the frame stands {SUBJECT}, alone, with his arms straight down at his sides. Resting on the ground line directly beneath him is {GLOW}. The whole rest of the frame, left and right, is completely empty background with nothing drawn in it at all. {FIG} {RES} {SPARSE} {FB("soft butter yellow")} {NOWORDS}""")

add(20, "3:10", f"""A plain scene on a WARM CREAM background. On the left stands {SUBJECT}, facing right. On the right stands {INTERVIEWER}, facing him. Between them at chest height, clearly separate from both, floats {MIC1}. {FIG} {RES} {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- WHAT HE FOUND: the hobbies he could not name ----------
add(21, "3:20", f"""A plain scene on a CHOCOLATE BROWN background. On the right stands {SUBJECT}. Floating beside him at head height on the left is {BUBBLE(BLANK)}. {FIG} {RES} {SPARSE} {FB("chocolate brown")} {NOWORDS}""")

add(22, "3:30", f"""A plain scene on a PALE STONE background with no people in it at all. Standing in a single evenly spaced horizontal row across the middle of the frame are exactly THREE identical plain WARM CREAM speech bubbles with wobbly black outlines and short pointed tails, all the same size, all sitting on one invisible level line - count them carefully, three bubbles. EVERY ONE of the three is completely empty inside - nothing written in any of them, no letters, no marks and no dots. {SPARSE} {FB("pale stone")} {NOWORDS}""")

add(23, "3:40", f"""A plain scene on a DEEP PLUM background. Standing at the far LEFT edge of the frame is {SUBJECT}, leaning forward from the waist as though moving fast to the right, with both sleeves swept back behind him. Trailing behind him to the left are exactly THREE short straight horizontal black speed lines, evenly spaced - count them carefully, three lines. The whole rest of the frame ahead of him is completely empty background. {FIG} {RES} {SPARSE} {FB("deep plum")} {NOWORDS}""")

add(24, "3:50", f"""A plain scene on a MUTED OLIVE GREEN background. In the centre foreground, large and close to the viewer, stands {SUBJECT}. Well behind him and clearly smaller, a short horizontal row of exactly FOUR figures in ordinary free colours stands evenly spaced, all facing the viewer, all in exactly the same pose with their arms straight down at their sides - count them carefully, four figures. The ochre figure stands between that row and the viewer. {FIG} {RES} {SPARSE} {FB("muted olive green")} {NOWORDS}""")

add(25, "4:00", f"""A plain scene on an OATMEAL background. In the centre of the frame stands {SUBJECT}, and floating in a single evenly spaced horizontal row above his head are exactly FOUR identical small plain WARM CREAM speech bubbles with wobbly black outlines and short pointed tails - count them carefully, four bubbles. Every one of the four is completely empty inside - nothing written in any of them, no letters and no marks. {FIG} {RES} {SPARSE} {FB("oatmeal")} {NOWORDS}""")

add(26, "4:10", f"""A plain scene on a SOFT BUTTER YELLOW background. In the centre of the frame stands {SUBJECT}, with his mouth drawn as a clear curved black line turned UP at the corners. Floating in the empty background above him is {NOTE3}. {FIG} {RES} {SPARSE} {FB("soft butter yellow")} {NOWORDS}""")

add(27, "4:20", f"""A plain scene on a WARM CREAM background. {ROW(TWOPOS)}
Counting from the left: position 1 holds {SUBJECT}, standing on the platform of {STAGE} which lies under that position only. Position 2 holds another figure in a WARM OCHRE jacket, a young man with short flat solid black hair, standing directly on the plain ground line with no platform under him at all. THIS IS THE ONE SCENE WHERE TWO OCHRE FIGURES ARE CORRECT: they are the same man twice, one on the platform and one off it. {FIG} {SPARSE} {FB("warm cream")} {NOWORDS}""")

add(28, "4:30", f"""A plain scene on a PALE DUSTY ROSE background with no people in it at all. The frame is split into two halves by one thin straight vertical black line down its exact centre. In the LEFT half stands {MIC1}. In the RIGHT half stands {UNKNOWN}. Nothing else is drawn in either half. {SPARSE} {FB("pale dusty rose")} {NOWORDS}""")

add(29, "4:40", f"""A plain scene on a DEEP NAVY BLUE background. {ROW(THREEPOS)}
Counting from the left: position 1 holds a figure in a plain WARM GREY jacket, position 2 holds {SUBJECT}, and position 3 holds a figure in a plain SAND BEIGE jacket. All three stand in exactly the same pose, facing the viewer, and all three are drawn exactly the same height. {FIG} {RES} {SPARSE} {FB("deep navy blue")} {NOWORDS}""")

add(30, "4:50", f"""A plain scene on a SOFT BUTTER YELLOW background. In the exact centre of the frame stands {UNKNOWN}, alone. Resting on the ground line directly beneath it is {GLOW}. The whole rest of the frame is completely empty background with nothing else drawn in it at all, and there is no solid figure anywhere in this drawing. {SPARSE} {FB("soft butter yellow")} {NOWORDS}""")

# ---------- THE PATTERN THE ARMY INTERRUPTED ----------
add(31, "5:00", f"""A plain diagram on a CHOCOLATE BROWN background with no people in it at all. One long straight horizontal black line runs the full width of the frame across the middle. Sitting on the line are exactly EIGHT short vertical black tick marks - count them in two groups of four, four ticks and then four more ticks, eight in total. They are evenly spaced across the whole width of the line, and one single much thicker and taller vertical black bar cuts across the line between the fourth tick and the fifth tick. {SPARSE} {FB("chocolate brown")} {NOWORDS}""")

add(32, "5:10", f"""A plain scene on a PALE STONE background with no people in it at all. Standing in a single evenly spaced horizontal row across the middle of the frame are exactly FIVE identical low wide flat WARM CREAM platforms with wobbly black outlines, all the same size, all sitting on one straight horizontal black ground line that runs the full width of the frame - count them carefully, five platforms, not four and not six. Directly above each platform floats one small solid black musical note drawn as one filled oval with one short straight stem - five platforms and five notes, one note each. {SPARSE} {FB("pale stone")} {NOWORDS}""")

add(33, "5:20", f"""A plain scene on a DEEP PLUM background. Standing in a single evenly spaced horizontal row across the middle of the frame, all facing the viewer and all exactly the same height, are exactly THREE figures in WARM OCHRE jackets, each a young man with short flat solid black hair and his arms straight down at his sides - count them carefully, three figures. THIS IS ONE OF TWO SCENES WHERE SEVERAL OCHRE FIGURES ARE CORRECT: they are the same man three times over, one for each version of himself he had to prepare. {FIG} {SPARSE} {FB("deep plum")} {NOWORDS}""")

add(34, "5:30", f"""A plain diagram on an OATMEAL background with no people in it at all. One long straight horizontal black line runs the full width of the frame across the middle. Sitting on the line well to the LEFT of centre is one small solid PEARL AQUA BLUE circle. Sitting on the line well to the RIGHT of centre is one short thick vertical black bar. Nothing else is drawn on the line anywhere, and the rest of the frame is completely empty background. {SPARSE} {FB("oatmeal")} {NOWORDS}""")

add(35, "5:40", f"""A plain scene on a PALE STONE background. On the left stands {SUBJECT}. Floating beside him at head height on the right is {BUBBLE(BLANK)}, and sitting on the ground line in front of him, between him and the viewer, is one small flat round blob of solid WARM OCHRE colour with wobbly black outlines, like a spill of paint. {FIG} {RES} {SPARSE} {FB("pale stone")} {NOWORDS}""")

add(36, "5:50", f"""A plain scene on a MUTED OLIVE GREEN background. In the centre of the frame stands {SUBJECT}. Well behind him and clearly smaller stands a short horizontal row of exactly THREE figures in ordinary free colours, evenly spaced, all facing the viewer, and every one of the three has its mouth drawn as a clear curved black line turned UP at the corners - count them carefully, three figures. {FIG} {RES} {SPARSE} {FB("muted olive green")} {NOWORDS}""")

add(37, "6:00", f"""A plain scene on a WARM CREAM background with no people in it at all. In the lower half of the frame runs one straight horizontal black ground line the full width of the frame. Sitting on the line in the exact centre is one small solid PEARL AQUA BLUE circle, and rising from it are exactly TWO short thin straight black lines angled apart like the first shoots of a plant - count them carefully, two shoots. The whole rest of the frame is completely empty background. {SPARSE} {FB("warm cream")} {NOWORDS}""")

add(38, "6:10", f"""A plain scene on a DEEP NAVY BLUE background. Across the lower third of the frame lies {STAGE}. Standing alone in the exact centre of that platform is {SUBJECT}, and standing on the platform directly in front of him is {MIC1}. The whole rest of the frame above and around him is completely empty background. {FIG} {RES} {SPARSE} {FB("deep navy blue")} {NOWORDS}""")

add(39, "6:20", f"""A plain scene on a CHOCOLATE BROWN background. In the centre of the frame stands {SUBJECT}, with one sleeve raised straight up above his head, its tiny rounded white mitten hand at the top, and the other sleeve straight down at his side. {FIG} {RES} {SPARSE} {FB("chocolate brown")} {NOWORDS}""")

add(40, "6:30", f"""A plain scene on a PALE DUSTY ROSE background with no people in it at all. In the exact centre of the frame sits one plain simple flat WARM CREAM square with wobbly black outlines, drawn level and straight. Sitting on top of it, balanced on one of its corners so that it leans clearly off true, is one smaller plain flat WARM CREAM square with wobbly black outlines - two squares in total, the lower one level and the upper one tilted. The rest of the frame is completely empty background. {SPARSE} {FB("pale dusty rose")} {NOWORDS}""")

add(41, "6:40", f"""A plain scene on a PALE STONE background. On the left stands {SUBJECT}, facing right. On the right stands {INTERVIEWER}, facing him, with a small plain WARM CREAM rectangular notepad with wobbly black outlines and a completely blank empty surface held at chest height between his two mitten hands. {FIG} {RES} {SPARSE} {FB("pale stone")} {NOWORDS}""")

add(42, "6:50", f"""A plain scene on an OATMEAL background with no people in it at all. Standing alone in the exact centre of the frame is {TV}. The whole rest of the frame around it is completely empty background with nothing else drawn in it at all. {SPARSE} {FB("oatmeal")} {NOWORDS}""")

add(43, "7:00", f"""A plain scene on a DEEP PLUM background. Standing on the LEFT of the frame is {TV}. Standing on the RIGHT of the frame, facing the television, is {SUBJECT}. Between them nothing at all is drawn. {FIG} {RES} {SPARSE} {FB("deep plum")} {NOWORDS}""")

add(44, "7:10", f"""A plain scene on a MUTED OLIVE GREEN background. In the centre of the frame stands {SUBJECT}. Arranged in a wide arc around him, all clearly smaller than he is and all facing him rather than the viewer, stand exactly FIVE figures in ordinary free colours - count them carefully, five figures, not four and not six. {FIG} {RES} {SPARSE} {FB("muted olive green")} {NOWORDS}""")

add(45, "7:20", f"""A plain scene on a WARM CREAM background. {ROW(TWOPOS)}
Counting from the left: position 1 holds {SUBJECT}, with his mouth drawn as a clear curved black line turned UP at the corners. Position 2 holds another figure in a WARM OCHRE jacket, a young man with short flat solid black hair, with his mouth drawn as a small perfectly straight flat black horizontal line. THIS IS THE SECOND SCENE WHERE TWO OCHRE FIGURES ARE CORRECT: they are the same man twice, the performer and the person. {FIG} {SPARSE} {FB("warm cream")} {NOWORDS}""")

add(46, "7:30", f"""A plain scene on a SOFT BUTTER YELLOW background. In the centre of the frame stands {SUBJECT}, with both sleeves raised out to the sides and his mouth drawn as a clear curved black line turned UP at the corners. Resting on the ground line beside him is one small plain WARM CREAM ball drawn as a simple flat circle with wobbly black outlines and nothing on it. {FIG} {RES} {SPARSE} {FB("soft butter yellow")} {NOWORDS}""")

add(47, "7:40", f"""A plain scene on a DEEP NAVY BLUE background. On the left stands {SUBJECT}, facing right, and on the right stands {COMPANY}, facing him. They are drawn exactly the same height and they stand level with each other, neither one leaning over the other. Between them at chest height, clearly separate from both, floats {DOC}. {FIG} {RES} {SPARSE} {FB("deep navy blue")} {NOWORDS}""")

add(48, "7:50", f"""A plain diagram on a CHOCOLATE BROWN background with no people in it at all. One single long straight black arrow runs left to right across the middle of the frame, with one plain triangular arrowhead at its right end and nothing else along its length. The whole rest of the frame is completely empty background. {SPARSE} {FB("chocolate brown")} {NOWORDS}""")

add(49, "8:00", f"""A plain scene on a PALE STONE background with no people in it at all. The frame is split into two halves by one thin straight vertical black line down its exact centre. In the LEFT half stands {PHONE}. In the RIGHT half stands {DOC}, and over the grey sheet lies a thin red X made of two straight lines; the two red lines are BROKEN, interrupted with clear gaps wherever they would touch the sheet, so the whole sheet stays completely clean and fully visible. {SPARSE} {FB("pale stone")} {NOWORDS}""")

add(50, "8:10", f"""A plain scene on an OATMEAL background. In the centre stands {SUBJECT}. Both of his sleeves are bent up in front of him and their two tiny rounded white mitten hands hold {PHONE} upright at chest height. {FIG} {RES} {SPARSE} {FB("oatmeal")} {NOWORDS}""")

# ---------- THE FENCE ----------
add(51, "8:20", f"""A plain scene on a WARM CREAM background with no people in it at all. Running straight across the middle of the frame, from the left edge to the right edge, is {FENCE}. Nothing stands on either side of it and the rest of the frame is completely empty background. {SPARSE} {FB("warm cream")} {NOWORDS}""")

add(52, "8:30", f"""A plain scene on a SOFT BUTTER YELLOW background. Running straight across the frame, from the left edge to the right edge, is {FENCE}. Standing behind the fence, on the far side of it from the viewer, is {SUBJECT}, visible from the chest up above the planks. He stands square to the viewer and his mouth is drawn as a small perfectly straight flat black horizontal line. {FIG} {RES} {SPARSE} {FB("soft butter yellow")} {NOWORDS}""")

add(53, "8:40", f"""A plain scene on a PALE DUSTY ROSE background. Running across the LEFT half of the frame only, stopping well short of the right edge, is {FENCE}. Standing behind that fence is {SUBJECT}, visible from the chest up above the planks. To the RIGHT of where the fence ends, the frame is completely empty background with nothing drawn in it at all. {FIG} {RES} {SPARSE} {FB("pale dusty rose")} {NOWORDS}""")

add(54, "8:50", f"""A plain scene on a WARM CREAM background. Standing upright on the LEFT of the frame, on its own with no wall around it, is {DOOR}, drawn standing clearly open with its edge swung toward the viewer. Standing on the RIGHT of the frame, having walked away from the door, is {SUBJECT}, and held between his two tiny rounded white mitten hands at waist height is {BOX}. {FIG} {RES} {SPARSE} {FB("warm cream")} {NOWORDS}""")

add(55, "9:00", f"""A plain scene on a DEEP PLUM background with no people in it at all. Standing upright in the exact centre of the frame, on its own with no wall around it, is {DOOR}, drawn standing clearly open. Sitting on the ground line to the right of it is {BOX}. The rest of the frame is completely empty background. {SPARSE} {FB("deep plum")} {NOWORDS}""")

add(56, "9:10", f"""A plain scene on a MUTED OLIVE GREEN background. In the centre stands {SUBJECT}. Both of his sleeves are bent up in front of him and their two tiny rounded white mitten hands hold {MIC1} upright at chest height, the microphone clearly held by him rather than standing on the ground. Floating in the empty background above him is {NOTE3}. {FIG} {RES} {SPARSE} {FB("muted olive green")} {NOWORDS}""")

add(57, "9:20", f"""A plain diagram on a PALE STONE background with no people in it at all. One long straight horizontal black line runs the full width of the frame across the middle. Sitting on the line, evenly spaced from left to right, are exactly FOUR short vertical black tick marks - count them carefully, four ticks, not three and not five. The SECOND tick from the left is drawn much thicker and taller than the other three, which are all the same small size as each other. {SPARSE} {FB("pale stone")} {NOWORDS}""")

add(58, "9:30", f"""A plain scene on a CHOCOLATE BROWN background with no people in it at all. In the exact centre of the frame sits one large plain black question mark, drawn as a single simple flat shape, and nothing else at all is drawn anywhere in the frame - no letters, no words, no numbers and no other marks. {SPARSE} {FB("chocolate brown")} {NOWORDS}""")

add(59, "9:40", f"""A plain scene on a DEEP NAVY BLUE background. In the centre stands {SUBJECT}, and both of his sleeves are bent up in front of him with their two tiny rounded white mitten hands closed on one plain simple WARM CREAM steering wheel drawn as a flat ring with wobbly black outlines and one straight horizontal black bar across its middle, held upright at chest height. {FIG} {RES} {SPARSE} {FB("deep navy blue")} {NOWORDS}""")

add(60, "9:50", f"""A plain scene on an OATMEAL background with no people in it at all. Standing side by side in the middle of the frame are exactly TWO plain simple WARM CREAM measuring rulers, each drawn as one tall upright flat rectangle with wobbly black outlines and a row of short horizontal black tick lines down one long edge - count them carefully, two rulers. They are clearly DIFFERENT heights, the left one noticeably shorter than the right one. {SPARSE} {FB("oatmeal")} {NOWORDS}""")

# ---------- THE MEASUREMENT CHANGED ----------
add(61, "10:00", f"""A plain scene on a WARM CREAM background with no people in it at all. Standing in the exact centre of the frame is {TROPHY}, and standing on the ground line on either side of it is one small plain WARM GREY trophy cup drawn the same simple way but clearly SMALLER - three cups in total, the grey one, the larger grey central one and the other small grey one, with the central cup the tallest. {SPARSE} {FB("warm cream")} {NOWORDS}""")

add(62, "10:10", f"""A plain scene on a SOFT BUTTER YELLOW background. In the centre of the frame stands {SUBJECT}, with both sleeves raised out to the sides, his mouth drawn as a clear curved black line turned UP at the corners. Floating in the empty background above him is {NOTE3}. Lying tipped over on its side on the ground line behind him, clearly fallen, is {TROPHY}. {FIG} {RES} {SPARSE} {FB("soft butter yellow")} {NOWORDS}""")

add(63, "10:20", f"""A plain scene on a DEEP PLUM background. {ROW(TWOPOS)}
Counting from the left: position 1 holds {SUBJECT} with his mouth drawn as a small perfectly straight flat black horizontal line and his head tilted slightly down. Position 2 holds another figure in a WARM OCHRE jacket, a young man with short flat solid black hair, standing upright with his head level and his mouth drawn as a clear curved black line turned UP at the corners. THIS IS THE THIRD AND LAST SCENE WHERE TWO OCHRE FIGURES ARE CORRECT: the same man then and now. {FIG} {SPARSE} {FB("deep plum")} {NOWORDS}""")

add(64, "10:30", f"""A plain scene on a SOFT BUTTER YELLOW background. In the exact centre of the frame stands {SUBJECT}, alone, with both sleeves raised out to the sides and his mouth drawn as a clear curved black line turned UP at the corners. The whole rest of the frame around him is completely empty background with nothing drawn in it at all. {FIG} {RES} {SPARSE} {FB("soft butter yellow")} {NOWORDS}""")

add(65, "10:40", f"""A plain diagram on a MUTED OLIVE GREEN background with no people in it at all. One long straight horizontal black line runs the full width of the frame across the middle. Sitting on the line are exactly THREE short thick vertical black bars - one close to the left edge, one at the exact centre and one close to the right edge, evenly spaced, three bars in total. Between the centre bar and the right bar the line is drawn as a row of short dashes with gaps between them instead of one solid line. {SPARSE} {FB("muted olive green")} {NOWORDS}""")

add(66, "10:50", f"""A plain scene on a PALE STONE background with no people in it at all. Standing in the exact centre of the frame is one plain flat upright WARM CREAM square record sleeve with wobbly black outlines and a completely blank empty surface - nothing printed on it, no letters, no title and no picture. Floating in the empty background above it is {NOTE3}. {SPARSE} {FB("pale stone")} {NOWORDS}""")

add(67, "11:00", f"""A plain scene on a CHOCOLATE BROWN background with no people in it at all. Standing in a row across the lower half of the frame are exactly THREE plain vertical WARM CREAM chart bars with wobbly black outlines, all sitting on one straight horizontal black ground line that runs the full width of the frame, evenly spaced - count them carefully, three bars. The bars rise in height from left to right, and the TALLEST one is the rightmost. Nothing else is drawn in the frame. {SPARSE} {FB("chocolate brown")} {NOWORDS}""")

add(68, "11:10", f"""A plain scene on a DEEP NAVY BLUE background. On the right stands {SUBJECT}, facing left. Floating beside him at head height on the left is {BUBBLE(BLANK)}. {FIG} {RES} {SPARSE} {FB("deep navy blue")} {NOWORDS}""")

add(69, "11:20", f"""A plain scene on an OATMEAL background. Standing alone in the exact centre of the frame is {SUBJECT}, square to the viewer, with both sleeves straight down at his sides, his head level and his mouth drawn as a clear curved black line turned UP at the corners. Nothing else at all is drawn anywhere in the frame. {FIG} {RES} {SPARSE} {FB("oatmeal")} {NOWORDS}""")

add(70, "11:30", f"""A plain scene on a PALE DUSTY ROSE background with no people in it at all. In the centre of the frame stands {CAL}, and every single cell of the grid is completely empty. Resting on the ground line in front of the calendar is {GLOW}. {SPARSE} {FB("pale dusty rose")} {NOWORDS}""")

# ---------- WHY THE QUIET MATTERED ----------
add(71, "11:40", f"""A plain diagram on a DEEP PLUM background with no people in it at all. One long straight horizontal black line runs the full width of the frame across the middle. Sitting on the line, crowded tightly together with almost no space between them along the LEFT half only, are exactly SIX short vertical black tick marks - count them in two groups of three, three ticks and then three more ticks, six in total. The whole right half of the line is completely plain and unmarked. {SPARSE} {FB("deep plum")} {NOWORDS}""")

add(72, "11:50", f"""A plain scene on a WARM CREAM background. The frame is split into two halves by one thin straight vertical black line down its exact centre. In the LEFT half, standing on the platform of {STAGE}, is {SUBJECT} with both sleeves raised out to the sides. In the RIGHT half, standing on the plain ground line with no platform under him at all, is {UNKNOWN}. {FIG} {RES} {SPARSE} {FB("warm cream")} {NOWORDS}""")

add(73, "12:00", f"""A plain scene on a GOLDEN YELLOW background with no people in it at all. The frame is split into two halves by one thin straight vertical black line down its exact centre. In the LEFT half stands {MIC1}. In the RIGHT half stands one plain simple WARM CREAM chair drawn as a flat square seat on two straight vertical legs with one upright flat back, with wobbly black outlines and nothing sitting on it. {SPARSE} {FB("golden yellow")} {NOWORDS}""")

add(74, "12:10", f"""A plain scene on a MUTED OLIVE GREEN background. On the left stands {SUBJECT}, facing right. On the right stands {COMPANY}, facing left. A clear wide empty gap separates them, and they are drawn exactly the same height, standing level with each other. Nothing is drawn in the gap between them. {FIG} {RES} {SPARSE} {FB("muted olive green")} {NOWORDS}""")

add(75, "12:20", f"""A plain scene on a SOFT BUTTER YELLOW background. In the exact centre of the frame stands {SUBJECT}, alone, and floating beside him at head height on the right is {BUBBLE(QMARK)}. Resting on the ground line directly beneath him is {GLOW}. {FIG} {RES} {SPARSE} {FB("soft butter yellow")} {NOWORDS}""")

add(76, "12:30", f"""A plain scene on a DEEP NAVY BLUE background with no people in it at all. Standing in a row across the lower half of the frame are exactly FOUR plain vertical WARM CREAM chart bars with wobbly black outlines, all sitting on one straight horizontal black ground line that runs the full width of the frame, evenly spaced and all exactly the same height as each other - count them carefully, four bars. Nothing else is drawn in the frame. {SPARSE} {FB("deep navy blue")} {NOWORDS}""")

add(77, "12:40", f"""A plain scene on a PALE STONE background with no people in it at all. The whole frame is empty background except for one single small solid PEARL AQUA BLUE circle sitting exactly at the centre of the frame. Nothing else at all is drawn anywhere - no line, no ground, no object and no figure. {SPARSE} {FB("pale stone")} {NOWORDS}""")

add(78, "12:50", f"""A plain scene on an OATMEAL background. In the centre of the frame stands {SUBJECT}, and floating in the empty background above him is {NOTE3}. Resting on the ground line directly beneath him is {GLOW}. {FIG} {RES} {SPARSE} {FB("oatmeal")} {NOWORDS}""")

add(79, "13:00", f"""A plain scene on a PALE DUSTY ROSE background. {ROW(TWOPOS)}
Counting from the left: position 1 holds {SUBJECT}, with his head turned toward position 2. Position 2 holds no solid figure at all: it holds {UNKNOWN}. That is one solid figure and one dotted outline, two positions in total. {FIG} {RES} {SPARSE} {FB("pale dusty rose")} {NOWORDS}""")

# The other half of the bookend written for frame 1: the same stage, alone.
add(80, "13:10", f"""A plain scene on a WARM CREAM background. Across the lower third of the frame lies {STAGE}. Standing alone in the exact centre of that platform is {SUBJECT}, with his head turned to his right. Standing on the platform to his right is exactly ONE tall thin straight black vertical microphone stand on a small flat black round base with one small rounded black microphone head on top - one stand only, and no others anywhere. Standing on the platform on his other side is {UNKNOWN}, and he is turned to face it. {FIG} {RES} {SPARSE} {FB("warm cream")} {NOWORDS}""")

add(81, "13:20", f"""A plain scene on a GOLDEN YELLOW background with no people in it at all. Standing in the exact centre of the frame is one plain flat upright WARM CREAM square record sleeve with wobbly black outlines and a completely blank empty surface - nothing printed on it, no letters and no picture. Floating in the empty background above it is {NOTE3}. {SPARSE} {FB("golden yellow")} {NOWORDS}""")
