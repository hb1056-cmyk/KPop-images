# -*- coding: utf-8 -*-
# 76 fixed-grid scenes, one per 10s window (docs/fixed-grid-mode.md).
# Frame N starts at (N-1)*10s; the filename stems come from the chunker.
from clauses import *

S = []
def add(n, t, body): S.append((n, t, " ".join(body.split())))

FOUR = "count them carefully, four figures, not three and not five."
FIVE_PUZZLE_ORDER = ['grass green', 'deep indigo', 'warm ochre', 'dusty plum', 'scarlet red']
TICKS3 = "exactly THREE short straight vertical black tick marks in a row - count them carefully, three ticks, not two and not four."
TICKS8 = "exactly EIGHT short straight vertical black tick marks, laid out as two clear groups of four - count them carefully, eight ticks in total."
TICKS16 = "exactly SIXTEEN short straight vertical black tick marks, laid out as four clear groups of four - count them carefully, sixteen ticks in total."

# ---------- HOOK: he was the gap in the set ----------
add(1, "0:00", f"""A plain scene on an OATMEAL background with no people in it at all. In the centre of the frame stands {PUZZLEGAP}. {SPARSE} {FB("oatmeal")} {NOWORDS}""")

add(2, "0:10", f"""A plain scene on a WARM CREAM background. {ROW(FOUR)} Their four jackets are, from left to right: GRASS GREEN, DEEP INDIGO, WARM OCHRE, DUSTY PLUM. Standing well apart from them, close to the right edge of the frame, is one more figure in a plain SAND BEIGE jacket, facing away from the other four, toward the edge. {FIG} {NOCAST} {SPARSE} {FB("warm cream")} {NOWORDS}""")

add(3, "0:20", f"""A plain scene on a PALE DUSTY ROSE background. Standing alone in the centre of the frame is one figure in a plain SAND BEIGE jacket, with its head tilted down. The whole rest of the frame is completely empty background with nothing else drawn in it. {FIG} {NOCAST} {SPARSE} {FB("pale dusty rose")} {NOWORDS}""")

add(4, "0:30", f"""A plain diagram on a MUTED OLIVE GREEN background with no people in it at all. In the centre of the frame stands {CAL}. Exactly ONE single cell, near the top right of the grid, is filled solid with plain WARM CREAM. Every other cell is completely empty. {SPARSE} {FB("muted olive green")} {NOWORDS}""")

add(5, "0:40", f"""A plain scene on a DEEP TEAL background with no people in it at all. On the LEFT of the frame stands {CAL}, with exactly one cell filled solid with plain WARM CREAM. On the RIGHT of the frame is {DISC}, drawn a similar size. Between them is one thin straight black arrow pointing from the calendar to the disc. {SPARSE} {FB("deep teal")} {NOWORDS}""")

add(6, "0:50", f"""A plain scene on a DEEP TEAL background. Standing alone in the centre of the frame is {MINHO}, with his head tilted slightly up. {FIG} {RES} {SPARSE} {FB("deep teal")} {NOWORDS}""")

add(7, "1:00", f"""A plain scene on a PALE STONE background with no people in it at all. Standing in a single evenly spaced horizontal row are exactly THREE upright rectangular blocks of plain WARM CREAM with wobbly black outlines, all the same size, all blank - {TICKS3.replace('tick marks', 'blocks').replace('ticks', 'blocks')} {SPARSE} {FB("pale stone")} {NOWORDS}""")

add(8, "1:10", f"""A plain diagram on a SOFT BUTTER YELLOW background with no people in it at all. One long straight horizontal black line runs the full width of the frame. Standing on the line are {TICKS3} The middle tick is drawn noticeably taller than the other two. {SPARSE} {FB("soft butter yellow")} {NOWORDS}""")

add(9, "1:20", f"""A plain diagram on a PALE DUSTY ROSE background with no people in it at all. In the centre of the frame stands {CAL}. Exactly ONE single cell, near the top left of the grid, is filled solid with a much darker near-black colour. Every other cell is completely empty. {SPARSE} {FB("pale dusty rose")} {NOWORDS}""")

add(10, "1:30", f"""A plain scene on an OATMEAL background. Standing alone in the centre of the frame is {MINHO}. The whole rest of the frame is completely empty background, large and open around him. {FIG} {RES} {SPARSE} {FB("oatmeal")} {NOWORDS}""")

add(11, "1:40", f"""A plain scene on a DEEP PLUM background with no people in it at all. Standing alone in the centre of the frame is {MIC1}, drawn large, with {NOTE3} rising from its head toward the upper right corner. {SPARSE} {FB("deep plum")} {NOWORDS}""")

add(12, "1:50", f"""A plain scene on a WARM CREAM background with no people in it at all. In the centre of the frame stands {STAGE}, drawn small and plain, empty, with nobody standing on it. {SPARSE} {FB("warm cream")} {NOWORDS}""")

add(13, "2:00", f"""A plain scene on a CHOCOLATE BROWN background. Standing alone, small, close to the RIGHT edge of the frame is {MINHO}. The whole rest of the frame, the entire left and middle, is completely empty background with nothing drawn in it at all. {FIG} {RES} {SPARSE} {FB("chocolate brown")} {NOWORDS}""")

add(14, "2:10", f"""A plain scene on a GOLDEN YELLOW background with no people in it at all. Standing alone in the centre of the frame is {CLAPPER}, drawn large. {SPARSE} {FB("golden yellow")} {NOWORDS}""")

add(15, "2:20", f"""A plain still-life on a PALE STONE background with no people in it at all, split into two halves by one thin straight vertical black line down the exact centre of the frame. In the LEFT half stands {CLAPPER}, drawn small. In the RIGHT half stands one tall upright rectangular sheet of CHARCOAL GRAPHITE GREY paper with wobbly black outlines, its surface covered in short horizontal darker grey ruled lines standing in for text, with no readable writing on it anywhere. {SPARSE} {FB("pale stone")} {NOWORDS}""")

add(16, "2:30", f"""A plain scene on a WARM CREAM background. Standing alone in the centre of the frame is {MINHO}, except that both of his sleeves are lifted high and out to the sides above shoulder height in a wide open pose, each ending in its tiny rounded white mitten hand. {FIG} {RES} {SPARSE} {FB("warm cream")} {NOWORDS}""")

add(17, "2:40", f"""A plain scene on a MUTED OLIVE GREEN background. Standing alone in the centre of the frame is {MINHO}, with one leg bent forward at the knee as though mid-stride, and {BALL} resting on the ground line directly in front of his forward foot. {FIG} {RES} {SPARSE} {FB("muted olive green")} {NOWORDS}""")

add(18, "2:50", f"""A plain scene on a DEEP NAVY BLUE background. Standing alone in the centre of the frame is {MINHO}, with both sleeves held straight down at his sides and his feet planted apart, standing very upright and still. {FIG} {RES} {SPARSE} {FB("deep navy blue")} {NOWORDS}""")

add(19, "3:00", f"""A plain diagram on a MUTED OLIVE GREEN background with no people in it at all. In the centre of the frame stands {CAL}. Exactly TWO cells, side by side near the middle of the grid, are filled solid with plain WARM CREAM - count them, two filled cells and no others. {SPARSE} {FB("muted olive green")} {NOWORDS}""")

add(20, "3:10", f"""A plain scene on a PALE DUSTY ROSE background with no solid figure clearly centred - standing well over to the LEFT edge of the frame is one small plain SAND BEIGE upright rectangular sheet with wobbly black outlines and a completely blank surface. The whole rest of the frame, the wide middle and right, is completely empty background with nothing drawn in it. {SPARSE} {FB("pale dusty rose")} {NOWORDS}""")

add(21, "3:20", f"""A plain scene on a WARM CREAM background. Standing alone in the centre of the frame is {MINHO}. {CLAPPER}, {BALL} and {TVSCREEN} sit in a small evenly spaced row on the ground line well behind him, all three drawn smaller than he is, clearly in the background. {FIG} {RES} {SPARSE} {FB("warm cream")} {NOWORDS}""")

add(22, "3:30", f"""A plain scene on an OATMEAL background with no people in it at all. Standing alone in the centre of the frame is {TVSCREEN}, drawn large. {SPARSE} {FB("oatmeal")} {NOWORDS}""")

add(23, "3:40", f"""A plain scene on a DEEP TEAL background with no people in it at all. Standing alone in the centre of the frame is {RINGS}, drawn large. {SPARSE} {FB("deep teal")} {NOWORDS}""")

add(24, "3:50", f"""A plain scene on a WARM TERRACOTTA background with no solid people in it at all. Standing alone in the centre of the frame is {TORCH}, held upright, with a single small cream flame shape at its top. {SPARSE} {FB("warm terracotta")} {NOWORDS}""")

add(25, "4:00", f"""A plain still-life on a PALE STONE background with no people in it at all, split into two halves by one thin straight vertical black line down the exact centre of the frame. In the LEFT half stands {RINGS}, drawn small. In the RIGHT half stands {DISC}, drawn a similar size. {SPARSE} {FB("pale stone")} {NOWORDS}""")

add(26, "4:10", f"""A plain scene on a SOFT BUTTER YELLOW background with no people in it at all. Standing in the centre of the frame is {PUZZLEGAP}. {SPARSE} {FB("soft butter yellow")} {NOWORDS}""")

add(27, "4:20", f"""A plain scene on a WARM CREAM background with no people in it at all. {EPROW("The row holds exactly TWO sheets - count them, two sheets, not one and not three.")} The LEFT sheet has one small flat GRASS GREEN square in its lower corner. The RIGHT sheet has one small flat DEEP INDIGO square in its lower corner. {SPARSE} {FB("warm cream")} {NOWORDS}""")

add(28, "4:30", f"""A plain scene on a PALE DUSTY ROSE background. On the LEFT stands {TAEMIN}, with one sleeve bent in, pointing at a small upright sheet of warm cream paper that floats between him and the figure on the right. On the RIGHT stands {JONGHYUN}. {FIG} {RES} {SPARSE} {FB("pale dusty rose")} {NOWORDS}""")

add(29, "4:40", f"""A plain scene on a CHOCOLATE BROWN background. {ROW(FOUR)} Their four jackets are, from left to right: GRASS GREEN, DEEP INDIGO, WARM OCHRE, DUSTY PLUM. {FIG} {RES} {SPARSE} {FB("chocolate brown")} {NOWORDS}""")

add(30, "4:50", f"""A plain scene on a WARM CREAM background with no people in it at all. {EPROW("The row holds exactly FOUR sheets - count them carefully, four sheets, not three and not five.")} From left to right, each sheet has one small flat square in its lower corner, in this order: GRASS GREEN, DEEP INDIGO, WARM OCHRE, DUSTY PLUM. {SPARSE} {FB("warm cream")} {NOWORDS}""")

add(31, "5:00", f"""A plain diagram on a SOFT CORAL background with no people in it at all. {EPROW("The row holds exactly FOUR sheets - count them carefully, four sheets.")} From left to right, each sheet has one small flat square in its lower corner, in this order: GRASS GREEN, DEEP INDIGO, WARM OCHRE, DUSTY PLUM. Resting on the ground line beneath the whole row is one long thin straight black line connecting all four sheets together, like a single thread running through them. {SPARSE} {FB("soft coral")} {NOWORDS}""")

add(32, "5:10", f"""A plain scene on a DEEP NAVY BLUE background with no people in it at all. Standing alone in the centre of the frame is {PUZZLEGAP}. {SPARSE} {FB("deep navy blue")} {NOWORDS}""")

add(33, "5:20", f"""A plain scene on a WARM CREAM background. {EPROW("The row holds exactly FIVE sheets - count them carefully, five sheets, not four and not six.")} From left to right, each sheet has one small flat square in its lower corner, in this order: GRASS GREEN, DEEP INDIGO, WARM OCHRE, DUSTY PLUM, SCARLET RED. {SPARSE} {FB("warm cream")} {NOWORDS}""")

add(34, "5:30", f"""A plain still-life on a PALE STONE background with no people in it at all, split into two halves by one thin straight vertical black line down the exact centre of the frame. In the LEFT half stands one small plain SCARLET RED upright rectangular sheet with wobbly black outlines. In the RIGHT half stands {MIC1}, drawn a similar size. {SPARSE} {FB("pale stone")} {NOWORDS}""")

add(35, "5:40", f"""A plain scene on an OATMEAL background. Standing alone in the centre of the frame is {MINHO}. Floating in the upper right of the frame, clear of his head, is {NOTE3}. {FIG} {RES} {SPARSE} {FB("oatmeal")} {NOWORDS}""")

add(36, "5:50", f"""A plain scene on a DEEP TEAL background with no people in it at all. Standing alone in the exact centre of the frame is {PUZZLEGAP}, except the gap is now partly filled: a small plain SCARLET RED wedge, shaped like the missing corner of the piece, sits just outside it, not yet fitted in, clearly separate from the gap it belongs to. {SPARSE} {FB("deep teal")} {NOWORDS}""")

add(37, "6:00", f"""A plain scene on a PALE STONE background. {ROW(FOUR)} Their four jackets are, from left to right: GRASS GREEN, DEEP INDIGO, WARM OCHRE, DUSTY PLUM, and every one of them has both sleeves lifted out and up above shoulder height in a wide open pose. {FIG} {RES} {SPARSE} {FB("pale stone")} {NOWORDS}""")

add(38, "6:10", f"""A plain scene on a PALE DUSTY ROSE background. Standing in the centre-left of the frame is {MINHO}, with {MIC1} standing on the ground line directly in front of him. Floating in the upper right of the frame, clear of his head, is one large plain WARM CREAM speech bubble with wobbly black outlines and a short pointed tail, and the inside of the bubble is completely empty - nothing written in it, no letters, no marks and no dots. {FIG} {RES} {SPARSE} {FB("pale dusty rose")} {NOWORDS}""")

add(39, "6:20", f"""A plain scene on a WARM CREAM background with no people in it at all. {EPROW("The row holds exactly FIVE sheets - count them carefully, five sheets.")} From left to right, each sheet has one small flat square in its lower corner, in this order: GRASS GREEN, DEEP INDIGO, WARM OCHRE, DUSTY PLUM, SCARLET RED, and this time all five sheets are drawn EXACTLY the same size as one another, with no size differences at all. {SPARSE} {FB("warm cream")} {NOWORDS}""")

add(40, "6:30", f"""A plain scene on a PALE STONE background with no people in it at all. {SHELF}, drawn running the full width of the frame at about waist height. Standing upright on top of the shelf in a single evenly spaced row are exactly FIVE small sheets, each with one small flat square in its lower corner, in this order from left to right: GRASS GREEN, DEEP INDIGO, WARM OCHRE, DUSTY PLUM, SCARLET RED - count them carefully, five sheets, not four and not six. {SPARSE} {FB("pale stone")} {NOWORDS}""")

add(41, "6:40", f"""A plain still-life on an OATMEAL background with no people in it at all. Standing alone in the centre of the frame, drawn large, is one small plain SCARLET RED upright rectangular sheet with wobbly black outlines. {SPARSE} {FB("oatmeal")} {NOWORDS}""")

add(42, "6:50", f"""A plain diagram on a DEEP NAVY BLUE background with no people in it at all. In the centre of the frame stands {CAL}. Exactly ONE single cell, in the middle of the grid, is filled solid with plain SCARLET RED - the only coloured cell on the whole calendar, every other cell completely empty and uncoloured. {SPARSE} {FB("deep navy blue")} {NOWORDS}""")

add(43, "7:00", f"""A plain scene on a WARM CREAM background with no people in it at all. In the centre of the frame stands {CAL}, with one single SCARLET RED cell as in the previous scene. Resting against the foot of the calendar, small, leaning on it, is one small plain SAND BEIGE shape like a simplified building outline - four plain upright rectangles of slightly different heights standing side by side with wobbly black outlines, standing in for a generic group of people without drawing any figures at all. {SPARSE} {FB("warm cream")} {NOWORDS}""")

add(44, "7:10", f"""A plain scene on a PALE DUSTY ROSE background. On the LEFT stands {TAEMIN}, with one sleeve bent in toward {MIC1}, which stands on the ground line between him and the figure on the right. On the RIGHT stands {MINHO}. {FIG} {RES} {SPARSE} {FB("pale dusty rose")} {NOWORDS}""")

add(45, "7:20", f"""A plain scene on a CHOCOLATE BROWN background, split into two halves by one thin straight vertical black line running from the top edge of the frame to the bottom edge down the exact centre. In the LEFT half stand exactly TWO figures side by side facing the viewer, one in a GRASS GREEN jacket and one in a DUSTY PLUM jacket. In the RIGHT half stand exactly TWO more figures side by side facing the viewer, one in a WARM OCHRE jacket and one in a SCARLET RED jacket. That is four figures in total, two on each side of the line. {FIG} {RES} {SPARSE} {FB("chocolate brown")} {NOWORDS}""")

add(46, "7:30", f"""A plain scene on a WARM TERRACOTTA background with no people in it at all. In the centre of the frame stands {DOC}, drawn large and upright, with no readable writing on it anywhere. {SPARSE} {FB("warm terracotta")} {NOWORDS}""")

add(47, "7:40", f"""A plain scene on a PALE STONE background with no people in it at all. Standing alone in the exact centre of the frame is one small plain SCARLET RED upright rectangular sheet with wobbly black outlines, drawn large. {SPARSE} {FB("pale stone")} {NOWORDS}""")

add(48, "7:50", f"""A plain scene on an OATMEAL background. Standing in a single evenly spaced horizontal row are exactly THREE figures - count them carefully, three figures, not two and not four - in GRASS GREEN, WARM OCHRE and DUSTY PLUM jackets from left to right, all standing noticeably taller and drawn larger than usual. {FIG} {RES} {SPARSE} {FB("oatmeal")} {NOWORDS}""")

add(49, "8:00", f"""A plain scene on a DEEP TEAL background. Standing alone, small, close to the RIGHT edge of the frame is {MINHO}. Filling the whole left and middle of the frame, drawn much larger than him, is {SLAB}, hanging in the upper part of the frame and suspended from the top edge by two thin straight black lines, looming over the space where he stands. {FIG} {RES} {SPARSE} {FB("deep teal")} {NOWORDS}""")

add(50, "8:10", f"""A plain scene on a WARM CREAM background. Standing alone in the centre of the frame is {MINHO}, with his head tilted slightly down. {CRACK}, running from the top edge of the frame down to just above his head and stopping there, not touching him. {FIG} {RES} {SPARSE} {FB("warm cream")} {NOWORDS}""")

add(51, "8:20", f"""A plain scene on a PALE DUSTY ROSE background. Standing in the centre-left of the frame is {MINHO}, with {MIC1} standing on the ground line directly in front of him. Floating in the upper right of the frame, clear of his head, is one large plain WARM CREAM speech bubble with wobbly black outlines and a short pointed tail, and inside the bubble is one small flat solid CHARCOAL GRAPHITE GREY flame shape with wobbly black outlines and no detail. {FIG} {RES} {SPARSE} {FB("pale dusty rose")} {NOWORDS}""")

add(52, "8:30", f"""A plain scene on a MUTED OLIVE GREEN background with no people in it at all. Standing upright in the centre of the frame is one small plain SCARLET RED rectangular sheet with wobbly black outlines, drawn large. Running down across it from its top edge to its bottom edge is one single jagged black crack line with sharp angular turns and no curves, splitting the sheet cleanly into two halves. {SPARSE} {FB("muted olive green")} {NOWORDS}""")

add(53, "8:40", f"""A plain scene on a DEEP PLUM background with no people in it at all. Standing in a single evenly spaced horizontal row are exactly THREE upright rectangular blocks of plain CHARCOAL GRAPHITE GREY with wobbly black outlines, all the same size, with no readable writing on any of them. {SPARSE} {FB("deep plum")} {NOWORDS}""")

add(54, "8:50", f"""A plain scene on a SOFT BUTTER YELLOW background. Standing alone in the centre of the frame is {MINHO}, with both of his sleeves bent in toward his chest, and resting in front of him, held between his two mitten hands, is one small plain SCARLET RED upright rectangular sheet with wobbly black outlines. {FIG} {RES} {SPARSE} {FB("soft butter yellow")} {NOWORDS}""")

add(55, "9:00", f"""A plain scene on a PALE STONE background. Standing alone in the centre of the frame is {MINHO}, with {CLAPPER} resting on the ground line directly in front of him. {FIG} {RES} {SPARSE} {FB("pale stone")} {NOWORDS}""")

add(56, "9:10", f"""A plain scene on an OATMEAL background. Standing alone in the centre of the frame is {MINHO}, standing very upright with his chin slightly raised. {FIG} {RES} {SPARSE} {FB("oatmeal")} {NOWORDS}""")

add(57, "9:20", f"""A plain scene on a DEEP NAVY BLUE background with no people in it at all. Across the lower third of the frame lies {STAGE}, drawn wide, and standing alone in the exact middle of the platform is one small plain SCARLET RED upright rectangular sheet with wobbly black outlines. {SPARSE} {FB("deep navy blue")} {NOWORDS}""")

add(58, "9:30", f"""A plain scene on a DEEP PLUM background with no people in it at all. {EPROW("The row holds exactly TWO sheets - count them, two sheets, not one and not three.")} Both sheets have a small flat SCARLET RED square in their lower corner. The LEFT sheet is noticeably larger than the RIGHT one. {SPARSE} {FB("deep plum")} {NOWORDS}""")

add(59, "9:40", f"""A plain chart on a PALE STONE background with no people in it at all. One straight horizontal black baseline runs the full width of the frame near the bottom. Standing on that baseline are exactly TWO upright plain WARM CREAM bars with wobbly black outlines, side by side with a clear gap between them - count them, two bars. The RIGHT-hand bar is clearly taller than the LEFT one. Both surfaces are completely blank with no writing and no numbers on them. {SPARSE} {FB("pale stone")} {NOWORDS}""")

add(60, "9:50", f"""A plain scene on a DEEP PLUM background. Standing alone in the centre of the frame is {MINHO}, with both of his sleeves lifted up and out to the sides in a wide triumphant pose. {FIG} {RES} {SPARSE} {FB("deep plum")} {NOWORDS}""")

add(61, "10:00", f"""A plain scene on a CHOCOLATE BROWN background. {ROW("The row holds exactly TWO figures - count them, two figures, not one and not three.")} Both figures wear plain SAND BEIGE jackets, and both stand with one sleeve bent up toward their own face, as though waiting, facing the viewer but slightly turned toward each other. {FIG} {NOCAST} {SPARSE} {FB("chocolate brown")} {NOWORDS}""")

add(62, "10:10", f"""A plain still-life on a WARM CREAM background with no people in it at all, split into two halves by one thin straight vertical black line down the exact centre of the frame. In the LEFT half stands {TVSCREEN}, drawn small. In the RIGHT half stands {TROPHY}, drawn a similar size. {SPARSE} {FB("warm cream")} {NOWORDS}""")

add(63, "10:20", f"""A plain scene on a PALE DUSTY ROSE background. Standing in a close pair in the centre of the frame are exactly TWO figures, one in a SCARLET RED jacket and one in a plain SAND BEIGE jacket, standing shoulder to shoulder, both facing the viewer, with {TROPHY} resting on the ground line directly in front of them. {FIG} {RES} {SPARSE} {FB("pale dusty rose")} {NOWORDS}""")

add(64, "10:30", f"""A plain scene on an OATMEAL background. Standing alone in the centre of the frame is {MINHO}. Floating in the upper right of the frame, clear of his head, is one large plain WARM CREAM speech bubble with wobbly black outlines and a short pointed tail, and the inside of the bubble is completely empty - nothing written in it, no letters, no marks and no dots. {FIG} {RES} {SPARSE} {FB("oatmeal")} {NOWORDS}""")

add(65, "10:40", f"""A plain diagram on a DEEP TEAL background with no people in it at all. Standing alone in the centre of the frame is one small plain SCARLET RED upright rectangular sheet with wobbly black outlines, and it has no crack, no mark and no damage of any kind on it, perfectly clean. {SPARSE} {FB("deep teal")} {NOWORDS}""")

add(66, "10:50", f"""A plain scene on a WARM CREAM background. Standing alone in the centre of the frame is {MINHO}, with both sleeves lifted high and out in a wide open pose, surrounded on all sides by {NOTE3}, except there are three separate groups of three notes each, scattered at different heights around him, not just one group. {FIG} {RES} {SPARSE} {FB("warm cream")} {NOWORDS}""")

add(67, "11:00", f"""A plain diagram on a SOFT CORAL background with no people in it at all. {EPROW("The row holds exactly FIVE sheets - count them carefully, five sheets, not four and not six.")} All five sheets are drawn EXACTLY the same size, in a single straight evenly spaced row, each a plain blank warm cream with no coloured squares or marks of any kind. {SPARSE} {FB("soft coral")} {NOWORDS}""")

add(68, "11:10", f"""A plain scene on a DEEP NAVY BLUE background with no people in it at all. Standing alone in the exact centre of the frame is one small plain SCARLET RED upright rectangular sheet with wobbly black outlines, drawn exactly the same size as the others in the row from the previous scene. {SPARSE} {FB("deep navy blue")} {NOWORDS}""")

add(69, "11:20", f"""A plain scene on a CHOCOLATE BROWN background. Standing alone in the centre of the frame is {MINHO}, with {CLAPPER}, {BALL} and {TVSCREEN} arranged in a small evenly spaced row on the ground line in front of him, all three drawn smaller than he is. {FIG} {RES} {SPARSE} {FB("chocolate brown")} {NOWORDS}""")

add(70, "11:30", f"""A plain scene on a PALE STONE background. Standing alone in the centre of the frame is {MINHO}. {ROW(FOUR)} standing well behind him, smaller and more distant, in GRASS GREEN, DEEP INDIGO, WARM OCHRE and DUSTY PLUM jackets. {FIG} {RES} {SPARSE} {FB("pale stone")} {NOWORDS}""")

add(71, "11:40", f"""A plain scene on an OATMEAL background with no people in it at all. In the centre of the frame stands {PUZZLEGAP}. {SPARSE} {FB("oatmeal")} {NOWORDS}""")

add(72, "11:50", f"""A plain scene on a WARM CREAM background. Standing alone in the centre of the frame is {MINHO}. {FIG} {RES} {SPARSE} {FB("warm cream")} {NOWORDS}""")

add(73, "12:00", f"""A plain diagram on a DEEP TEAL background with no people in it at all. In the centre of the frame stands {CAL}. Exactly TEN cells, filling two whole rows across the middle of the grid, are filled solid with plain WARM CREAM - count them carefully, ten filled cells in two rows of five. {SPARSE} {FB("deep teal")} {NOWORDS}""")

add(74, "12:10", f"""A plain scene on a SOFT BUTTER YELLOW background. Standing alone in the exact centre of the frame is {MINHO}, with {STAGE} lying across the lower third of the frame beneath him. {FIG} {RES} {SPARSE} {FB("soft butter yellow")} {NOWORDS}""")

add(75, "12:20", f"""A plain scene on a WARM CREAM background with no solid figures in it. {PUZZLE(FIVE_PUZZLE_ORDER)} {SPARSE} {FB("warm cream")} {NOWORDS}""")

add(76, "12:30", f"""A plain scene on a PALE DUSTY ROSE background with no people in it at all. Standing in the centre of the frame is {MIC1}, with {NOTE3} rising from its head toward the upper right corner. {SPARSE} {FB("pale dusty rose")} {NOWORDS}""")
