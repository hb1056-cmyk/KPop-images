# -*- coding: utf-8 -*-
# 82 fixed-grid scenes, one per 10s window (docs/fixed-grid-mode.md).
# Frame N starts at (N-1)*10s; the filename stems come from the chunker.
from clauses import *

S = []
def add(n, t, body): S.append((n, t, " ".join(body.split())))

# ---- one-off objects not worth promoting to clauses.py (used a handful of
# times each, all local to this doc) ----
CLOCK = ("one single flat round clock face shape, SOFT IVORY with wobbly black outlines, two plain "
         "black clock hands meeting at the centre, with no numbers anywhere on its face")
ALBUM = ("one single flat round disc shape lying face on, WARM TAUPE with wobbly black outlines and "
         "a small solid black circle at its exact centre standing for the spindle hole, with no other "
         "marks anywhere on its rim")
MAP_GONE = ("one single flat rectangle outline shape divided down the exact middle by one straight "
            "vertical black line into two equal halves, both halves left completely empty and blank "
            "with only their outlines drawn, drawn with wobbly black outlines around the whole shape")
CONTRACT_LONG = ("a single flat upright rectangular sheet of SAND BEIGE paper, drawn noticeably taller "
                 "and narrower than an ordinary sheet so it reaches almost to the top and bottom edges "
                 "of the frame, with wobbly black outlines, many short horizontal darker beige ruled "
                 "lines standing in for text running all the way down it, and no readable writing "
                 "anywhere on it")
CONTRACT_SIGNED = ("a single flat upright rectangular sheet of SAND BEIGE paper with wobbly black "
                   "outlines, a row of short horizontal darker beige ruled lines standing in for text "
                   "across its upper half, and one large solid black check mark drawn across its "
                   "lower half, with no readable writing anywhere on it")

# ---------- 1. on paper, SM Entertainment ----------
add(1, "0:00", f"""A plain scene on an OATMEAL background with no people in it at all. Standing alone in the centre of the frame is {BUILDING}. {SPARSE} {FB("oatmeal")} {NOWORDS}""")

# ---------- 2. they drew up a blueprint: twelve members, two subunits, two countries ----------
add(2, "0:10", f"""A plain diagram on a SOFT IVORY background with no people in it at all. Standing alone in the centre of the frame is {BLUEPRINT}. {SPARSE} {FB("soft ivory")} {NOWORDS}""")

# ---------- 3. a blueprint can't plan for real people ----------
add(3, "0:20", f"""A plain scene on a SAND BEIGE background with no named cast in it at all. {BLUEPRINT} sits toward one side of the frame, and one single small figure stands apart on the other side, turned away from the diagram, not touching it. {FIG} {NOCAST()} {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 4. the blueprint lost another piece ----------
add(4, "0:30", f"""A plain diagram on a PALE HONEY background with no people in it at all. Standing alone in the centre of the frame is {blueprint_gaps("one", "one")}. {SPARSE} {FB("pale honey")} {NOWORDS}""")

# ---------- 5. that answer creates a strange problem ----------
add(5, "0:40", f"""A plain scene on a WARM TAUPE background with no people in it at all. Standing alone in the centre of the frame is {QMARK}. {SPARSE} {FB("warm taupe")} {NOWORDS}""")

# ---------- 6. best-selling act Korea had seen in over a decade ----------
add(6, "0:50", f"""A plain diagram on a SOFT IVORY background with no people in it at all. {CHART} stands in the centre of the frame, made of exactly THREE bars side by side, all three reaching the same great height near the top of the frame. {SPARSE} {FB("soft ivory")} {NOWORDS}""")

# ---------- 7. EXO came back with a new album ----------
add(7, "1:00", f"""A plain scene on a SAND BEIGE background with no people in it at all. Standing alone in the centre of the frame is {ALBUM}. {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 8. six members appeared on it, fewer promoted, three weren't there ----------
add(8, "1:10", f"""A plain scene on an OATMEAL background with no people in it at all. Standing alone in the centre of the frame is {RECORD}. {SPARSE} {FB("oatmeal")} {NOWORDS}""")

# ---------- 9. (branded intro) welcome to Kpop All Day; four moments the blueprint broke ----------
add(9, "1:20", f"""A plain diagram on a PALE HONEY background with no people in it at all. Standing alone in the centre of the frame is {BLUEPRINT}. {SPARSE} {FB("pale honey")} {NOWORDS}""")

# ---------- 10. one member to keep an eye on: Lay ----------
add(10, "1:30", f"""A plain scene on a WARM CREAM background. {LAY} stands alone in the centre of the frame. {FIG} {RES()} {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 11. the most important piece of this whole story ----------
add(11, "1:40", f"""A plain scene on a SAND BEIGE background. {LAY} stands beside {BLUEPRINT}, which sits to one side of the frame. {FIG} {RES()} {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 12. April 8th 2012, same song debuts in two countries ----------
add(12, "1:50", f"""A plain diagram on an OATMEAL background with no people in it at all. Standing alone in the centre of the frame is {MAP}. {SPARSE} {FB("oatmeal")} {NOWORDS}""")

# ---------- 13. six members perform it as one team, six different members as the other ----------
add(13, "2:00", f"""A plain scene on a SOFT IVORY background with no named cast in it at all. {MAP} sits toward the back of the frame, and in front of it stands {ROW("exactly SIX small figures standing shoulder to shoulder, all in plain WARM CREAM jackets. " + countphrase("six"))} {FIG} {NOCAST()} {SPARSE} {FB("soft ivory")} {NOWORDS}""")

# ---------- 14. SM had spent months introducing the members ----------
add(14, "2:10", f"""A plain scene on a WARM TAUPE background with no people in it at all. {BUILDING} stands in the centre of the frame, with {BUBBLE("completely blank inside, with no writing of any kind")} floating above it. {SPARSE} {FB("warm taupe")} {NOWORDS}""")

# ---------- 15. more than twenty separate trailers ----------
add(15, "2:20", f"""A plain scene on a PALE HONEY background with no people in it at all. Scattered loosely across the frame is a cluster of many identical small flat SOFT IVORY rectangle cards, far more than a dozen of them, each with a wobbly black outline and nothing drawn inside it. {SPARSE} {FB("pale honey")} {NOWORDS}""")

# ---------- 16. why would a company build something this complicated ----------
add(16, "2:30", f"""A plain scene on a SAND BEIGE background with no people in it at all. Standing alone in the centre of the frame is {QMARK}. {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 17. Korea and China were the two markets, build one group in both places ----------
add(17, "2:40", f"""A plain diagram on a SOFT IVORY background with no people in it at all. Standing alone in the centre of the frame is {MAP}. {SPARSE} {FB("soft ivory")} {NOWORDS}""")

# ---------- 18. twelve members meant flexibility, clean and logical ----------
add(18, "2:50", f"""A plain diagram on an OATMEAL background with no people in it at all. Standing alone in the centre of the frame is {BLUEPRINT}. {SPARSE} {FB("oatmeal")} {NOWORDS}""")

# ---------- 19. first full album sold over a million ----------
add(19, "3:00", f"""A plain diagram on a WARM CREAM background with no people in it at all. {CHART} stands in the centre of the frame, made of exactly ONE single bar reaching almost to the top edge of the frame, by far the tallest bar this chart has shown. {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 20. did it again, and again ----------
add(20, "3:10", f"""A plain diagram on a SAND BEIGE background with no people in it at all. {CHART} stands in the centre of the frame, made of exactly THREE bars side by side, all three the same great height. {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 21. quadruple million sellers, ten million total ----------
add(21, "3:20", f"""A plain diagram on a PALE HONEY background with no people in it at all. {CHART} stands in the centre of the frame, made of exactly FOUR bars side by side, all four the same great height, filling more of the row than any chart shown before it. {SPARSE} {FB("pale honey")} {NOWORDS}""")

# ---------- 22. where's the problem? isn't that exactly what people expected ----------
add(22, "3:30", f"""A plain scene on a WARM TAUPE background with no people in it at all. Standing alone in the centre of the frame is {QMARK}. {SPARSE} {FB("warm taupe")} {NOWORDS}""")

# ---------- 23. crack number four is the fantasy ----------
add(23, "3:40", f"""A plain diagram on a SOFT IVORY background with no people in it at all. Standing alone in the centre of the frame is {blueprint_gaps("one", "one")}. {SPARSE} {FB("soft ivory")} {NOWORDS}""")

# ---------- 24. members weren't presented as ordinary young men ----------
add(24, "3:50", f"""A plain scene on a WARM CREAM background with no named cast in it at all. {ROW("Exactly FOUR identical small figures stand shoulder to shoulder in plain SAND BEIGE jackets, all facing the viewer in exactly the same stiff pose with no variation between them. " + countphrase("four"))} {FIG} {NOCAST()} {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 25. that fantasy works on day one, what happens later ----------
add(25, "4:00", f"""A plain scene on a SAND BEIGE background with no people in it at all. Standing alone in the centre of the frame is {BUBBLE("completely blank and empty inside, with no writing of any kind")}. {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 26. Chen's handwritten letter, getting married ----------
add(26, "4:10", f"""A plain scene on an OATMEAL background. {CHEN} stands in the centre of the frame, with {ENVELOPE} resting on the ground beside his feet. {FIG} {RES()} {SPARSE} {FB("oatmeal")} {NOWORDS}""")

# ---------- 27. fans gathered outside SM's building holding signs ----------
add(27, "4:20", f"""A plain scene on a PALE HONEY background with no named cast in it at all. {BUILDING} stands toward one side of the frame, and in front of it stands {ROW("exactly THREE small figures, each holding one small blank rectangular sign at chest height, facing the building. " + countphrase("three"))} {FIG} {NOCAST()} {SPARSE} {FB("pale honey")} {NOWORDS}""")

# ---------- 28. mailed albums and merchandise back to the company ----------
add(28, "4:30", f"""A plain scene on a WARM TAUPE background with no people in it at all. Resting together in the centre of the frame is a small tidy stack of exactly THREE identical flat rectangular envelope shapes, SAND BEIGE with wobbly black outlines, stacked neatly on top of one another. {SPARSE} {FB("warm taupe")} {NOWORDS}""")

# ---------- 29. plenty of fans pushed back and defended him ----------
add(29, "4:40", f"""A plain scene on a SOFT IVORY background with no named cast in it at all. {ROW("Exactly FOUR small figures stand shoulder to shoulder, the two on the left turned to face one direction and the two on the right turned to face the opposite direction. " + countphrase("four"))} {FIG} {NOCAST()} {SPARSE} {FB("soft ivory")} {NOWORDS}""")

# ---------- 30. Chen had broken the image the group was built on ----------
add(30, "4:50", f"""A plain scene on a WARM CREAM background. {CHEN} stands alone in the centre of the frame. {FIG} {RES()} {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 31. every real-life choice looks like a crack in the product ----------
add(31, "5:00", f"""A plain diagram on a SAND BEIGE background with no people in it at all. Standing alone in the centre of the frame is {blueprint_gaps("two", "two")}. {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 32. Chen was staying, no room for members to grow up ----------
add(32, "5:10", f"""A plain scene on an OATMEAL background. {CHEN} stands beside {BLUEPRINT}, which sits to one side of the frame. {FIG} {RES()} {SPARSE} {FB("oatmeal")} {NOWORDS}""")

# ---------- 33. bottom line: designed for characters, made of people ----------
add(33, "5:20", f"""A plain scene on a PALE HONEY background with no named cast in it at all. {blueprint_gaps("two", "two")} sits toward one side of the frame, and {ROW("exactly THREE small figures stand on the other side, facing the viewer, apart from the diagram. " + countphrase("three"))} {FIG} {NOCAST()} {SPARSE} {FB("pale honey")} {NOWORDS}""")

# ---------- 34. crack number three is the clock ----------
add(34, "5:30", f"""A plain scene on a WARM TAUPE background with no people in it at all. Standing alone in the centre of the frame is {CLOCK}. {SPARSE} {FB("warm taupe")} {NOWORDS}""")

# ---------- 35. members enlisted and returned on different timelines ----------
add(35, "5:40", f"""A plain scene on a SOFT IVORY background with no named cast in it at all. {ROW("Exactly FOUR small figures stand shoulder to shoulder, each one facing a different direction from the next - the first toward the left edge, the second toward the viewer, the third toward the right edge, the fourth with its back turned. " + countphrase("four"))} {FIG} {NOCAST()} {SPARSE} {FB("soft ivory")} {NOWORDS}""")

# ---------- 36. that's true, normal K-pop life ----------
add(36, "5:50", f"""A plain scene on a WARM CREAM background with no people in it at all. Standing alone in the centre of the frame is {CLOCK}. {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 37. best case: members return, the group reunites ----------
add(37, "6:00", f"""A plain scene on a SAND BEIGE background with no named cast in it at all. {ROW("Exactly FIVE small figures stand shoulder to shoulder, evenly spaced with ordinary gaps between them, all facing the viewer. " + countphrase("five"))} {FIG} {NOCAST()} {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 38. worst case: drifted into separate solo careers ----------
add(38, "6:10", f"""A plain scene on a PALE HONEY background with no named cast in it at all. {ROW("Exactly FIVE small figures stand facing the viewer, spread apart with much wider gaps between each one than an ordinary row. " + countphrase("five"))} {FIG} {NOCAST()} {SPARSE} {FB("pale honey")} {NOWORDS}""")

# ---------- 39. separate fanbases, separate plans; their seventh album ----------
add(39, "6:20", f"""A plain scene on a WARM TAUPE background with no people in it at all. Standing alone in the centre of the frame is {ALBUM}. {SPARSE} {FB("warm taupe")} {NOWORDS}""")

# ---------- 40. eight took part, seven promoted it, one still serving ----------
add(40, "6:30", f"""A plain scene on a SOFT IVORY background with no named cast in it at all. {STAGE} runs along the bottom of the frame, and standing on it is {ROW("exactly SEVEN small figures, shoulder to shoulder, facing the viewer. " + countphrase("seven"))} One additional single figure of the same design stands apart to the side, off the platform entirely, not touching it - count carefully: seven figures stand on the platform and one more stands apart from it, eight in total, not seven in total and not nine in total. {FIG} {NOCAST()} {SPARSE} {FB("soft ivory")} {NOWORDS}""")

# ---------- 41. bottom line: military service kept them from standing still ----------
add(41, "6:40", f"""A plain diagram on a WARM CREAM background with no people in it at all. Standing alone in the centre of the frame is {blueprint_gaps("three", "three")}. {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 42. the blueprint lost something it could never replace ----------
add(42, "6:50", f"""A plain diagram on a SAND BEIGE background with no people in it at all. {blueprint_gaps("three", "three")} sits toward one side of the frame, and {CLOCK} sits beside it. {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 43. crack number two is the map ----------
add(43, "7:00", f"""A plain diagram on a PALE HONEY background with no people in it at all. Standing alone in the centre of the frame is {MAP}. {SPARSE} {FB("pale honey")} {NOWORDS}""")

# ---------- 44. May 2014, a lawsuit filed to leave the group ----------
add(44, "7:10", f"""A plain scene on a WARM TAUPE background with no named cast in it at all. One single small figure stands beside {CONTRACT}, facing {DOORWAY} which stands to the other side of the frame. {FIG} {NOCAST()} {SPARSE} {FB("warm taupe")} {NOWORDS}""")

# ---------- 45. October, then 2015: three members of EXO-M ----------
add(45, "7:20", f"""A plain scene on a SOFT IVORY background with no named cast in it at all. {DOORWAY} stands to one side of the frame, and facing it stands {ROW("exactly THREE small figures, shoulder to shoulder, each one turned partway toward the doorway. " + countphrase("three"))} {FIG} {NOCAST()} {SPARSE} {FB("soft ivory")} {NOWORDS}""")

# ---------- 46. half of EXO-M disappeared ----------
add(46, "7:30", f"""A plain diagram on a WARM CREAM background with no people in it at all. Standing alone in the centre of the frame is {map_half_fading()}. {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 47. stopped promoting as two teams, started as one ----------
add(47, "7:40", f"""A plain scene on a SAND BEIGE background with no named cast in it at all. {ROW("Exactly SIX small figures stand shoulder to shoulder, close together with almost no gap between them, closer than an ordinary row. " + countphrase("six"))} {FIG} {NOCAST()} {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 48. the plan to conquer two countries quietly stopped existing ----------
add(48, "7:50", f"""A plain diagram on a PALE HONEY background with no people in it at all. Standing alone in the centre of the frame is {MAP_GONE}. {SPARSE} {FB("pale honey")} {NOWORDS}""")

# ---------- 49. three members made the same exit, same route, same company ----------
add(49, "8:00", f"""A plain scene on a WARM TAUPE background with no named cast in it at all. {ROW("Exactly THREE small figures stand shoulder to shoulder, all three facing the same single " + DOORWAY + " positioned to one side of the frame. " + countphrase("three"))} {FIG} {NOCAST()} {SPARSE} {FB("warm taupe")} {NOWORDS}""")

# ---------- 50. same company, same window, is it a pattern ----------
add(50, "8:10", f"""A plain scene on a SOFT IVORY background with no people in it at all. {BUILDING} stands in the centre of the frame, with {QMARK} floating beside it. {SPARSE} {FB("soft ivory")} {NOWORDS}""")

# ---------- 51. the blueprint problem: no room for anyone the paper didn't include ----------
add(51, "8:20", f"""A plain diagram on a WARM CREAM background with no named cast in it at all. {BLUEPRINT} sits toward one side of the frame, and one single small figure stands just outside its edge on the other side, not touching it, facing away from it. {FIG} {NOCAST()} {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 52. when the plan can't bend, people leave; remember Lay ----------
add(52, "8:30", f"""A plain scene on a SAND BEIGE background. {LAY} stands alone in the centre of the frame. {FIG} {RES()} {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 53. the last living piece of the two-country map ----------
add(53, "8:40", f"""A plain scene on a PALE HONEY background. {LAY} stands beside {MAP_GONE}, which sits to one side of the frame. {FIG} {RES()} {SPARSE} {FB("pale honey")} {NOWORDS}""")

# ---------- 54. bottom line: lost the half of its identity that made it EXO ----------
add(54, "8:50", f"""A plain diagram on a WARM TAUPE background with no people in it at all. Standing alone in the centre of the frame is {blueprint_gaps("six", "six")}. {SPARSE} {FB("warm taupe")} {NOWORDS}""")

# ---------- 55. crack number one is the contract ----------
add(55, "9:00", f"""A plain scene on a SOFT IVORY background with no people in it at all. Standing alone in the centre of the frame is {CONTRACT}. {SPARSE} {FB("soft ivory")} {NOWORDS}""")

# ---------- 56. three members, the CBX subunit, told SM they wanted out ----------
add(56, "9:10", f"""A plain scene on a WARM CREAM background. {CHEN} stands in the centre of the frame with one small plain SAND BEIGE figure on each side of him, three figures total, all facing the viewer, and {CONTRACT} lies flat at their feet. {FIG} {RES()} {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 57. contracts unfair and long, no transparent records ----------
add(57, "9:20", f"""A plain scene on an OATMEAL background with no people in it at all. Standing alone in the centre of the frame is {CONTRACT_LONG}. {SPARSE} {FB("oatmeal")} {NOWORDS}""")

# ---------- 58. SM's position: someone outside pulling the members away ----------
add(58, "9:30", f"""A plain scene on a PALE HONEY background with no people in it at all. {BUILDING} stands toward one side of the frame, and one single flat black arrow points away from it toward the opposite edge of the frame. {SPARSE} {FB("pale honey")} {NOWORDS}""")

# ---------- 59. under three weeks, both sides reached a deal ----------
add(59, "9:40", f"""A plain scene on a WARM TAUPE background with no people in it at all. Standing alone in the centre of the frame is {CONTRACT_SIGNED}. {SPARSE} {FB("warm taupe")} {NOWORDS}""")

# ---------- 60. why are they still fighting? the dispute exploded again ----------
add(60, "9:50", f"""A plain scene on a SOFT IVORY background with no people in it at all. {BUILDING} stands in the centre of the frame, with {QMARK} floating above it. {SPARSE} {FB("soft ivory")} {NOWORDS}""")

# ---------- 61. SM said the members had agreed to pay ten percent ----------
add(61, "10:00", f"""A plain diagram on a WARM CREAM background with no people in it at all. Standing alone in the centre of the frame is {SCALE}, drawn perfectly level with both pans at the exact same height. {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 62. both sides sued, mediation failed ----------
add(62, "10:10", f"""A plain scene on a SAND BEIGE background with no people in it at all. Standing alone in the centre of the frame is {GAVEL}. {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 63. the legal question is mostly answered, not in their favor ----------
add(63, "10:20", f"""A plain scene on a PALE HONEY background with no people in it at all. Standing alone in the centre of the frame is {GAVEL}, drawn noticeably larger than before, filling more of the frame. {SPARSE} {FB("pale honey")} {NOWORDS}""")

# ---------- 64. regulators found nothing to charge; was it fair ----------
add(64, "10:30", f"""A plain scene on a WARM TAUPE background with no people in it at all. {BUILDING} stands toward one side of the frame, and {SCALE} sits toward the other, drawn perfectly level. {SPARSE} {FB("warm taupe")} {NOWORDS}""")

# ---------- 65. the group's own members on opposite sides of a judgment ----------
add(65, "10:40", f"""A plain scene on a SOFT IVORY background with no named cast in it at all. {ROW("Exactly FOUR small figures stand on one ground line: the two on the left face toward the left edge of the frame, and the two on the right face toward the right edge of the frame, back to back in the middle. " + countphrase("four"))} {FIG} {NOCAST()} {SPARSE} {FB("soft ivory")} {NOWORDS}""")

# ---------- 66. eighth album, six members were on it ----------
add(66, "10:50", f"""A plain scene on a WARM CREAM background with no people in it at all. Standing alone in the centre of the frame is {RECORD}. {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 67. unavoidable circumstances, promoted by five ----------
add(67, "11:00", f"""A plain scene on a SAND BEIGE background. {STAGE} runs along the bottom of the frame, and standing on it is {ROW("exactly FIVE small plain OATMEAL figures, shoulder to shoulder, facing the viewer. " + countphrase("five"))} Apart from the platform, not standing on it, is {LAY}. {FIG} {RES()} {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 68. on the record, but not on the stage ----------
add(68, "11:10", f"""A plain scene on an OATMEAL background. {LAY} stands beside {MAP_GONE}, which sits to one side of the frame. {FIG} {RES()} {SPARSE} {FB("oatmeal")} {NOWORDS}""")

# ---------- 69. came back without its China half ----------
add(69, "11:20", f"""A plain diagram on a PALE HONEY background with no people in it at all. Standing alone in the centre of the frame is {map_half_fading()}. {SPARSE} {FB("pale honey")} {NOWORDS}""")

# ---------- 70. bottom line: the contract became the thing keeping EXO apart ----------
add(70, "11:30", f"""A plain diagram on a WARM TAUPE background with no people in it at all. Standing alone in the centre of the frame is {blueprint_gaps("eight", "eight")}. {SPARSE} {FB("warm taupe")} {NOWORDS}""")

# ---------- 71. the company deserves real scrutiny, lawsuits, a dispute ----------
add(71, "11:40", f"""A plain scene on a SOFT IVORY background with no people in it at all. {BUILDING} stands toward one side of the frame, and {GAVEL} rests toward the other. {SPARSE} {FB("soft ivory")} {NOWORDS}""")

# ---------- 72. fans demanded a member leave for getting married ----------
add(72, "11:50", f"""A plain scene on a WARM CREAM background with no named cast in it at all. {ROW("Exactly THREE small figures stand shoulder to shoulder, each holding one small blank rectangular sign at chest height, facing the viewer. " + countphrase("three"))} {FIG} {NOCAST()} {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 73. military service as a pause button on adult lives ----------
add(73, "12:00", f"""A plain scene on a SAND BEIGE background with no people in it at all. Standing alone in the centre of the frame is {CLOCK}. {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 74. broken by everyone expecting people to stay where the plan put them ----------
add(74, "12:10", f"""A plain diagram on a PALE HONEY background with no named cast in it at all. {blueprint_gaps("eight", "eight")} sits toward one side of the frame, and {ROW("exactly THREE small figures stand on the other side, facing the viewer, apart from the diagram. " + countphrase("three"))} {FIG} {NOCAST()} {SPARSE} {FB("pale honey")} {NOWORDS}""")

# ---------- 75. K-pop loves a perfect design ----------
add(75, "12:20", f"""A plain diagram on a WARM TAUPE background with no people in it at all. Standing alone in the centre of the frame is {BLUEPRINT}. {SPARSE} {FB("warm taupe")} {NOWORDS}""")

# ---------- 76. those designs can create massive success ----------
add(76, "12:30", f"""A plain diagram on a SOFT IVORY background with no people in it at all. {CHART} stands in the centre of the frame, made of exactly TWO bars side by side, both reaching the same great height near the top of the frame. {SPARSE} {FB("soft ivory")} {NOWORDS}""")

# ---------- 77. a design can't anticipate wanting to go home ----------
add(77, "12:40", f"""A plain scene on a WARM CREAM background with no people in it at all. Standing alone in the centre of the frame is {DOORWAY}. {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 78. best case: all nine members stand on one stage again ----------
add(78, "12:50", f"""A plain scene on a SAND BEIGE background with no named cast in it at all. {STAGE} runs along the bottom of the frame, and standing on it is {ROW("exactly NINE small figures, shoulder to shoulder, facing the viewer. " + countphrase("nine"))} {FIG} {NOCAST()} {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 79. worst case: partial EXO becomes the only EXO we ever get ----------
add(79, "13:00", f"""A plain diagram on a PALE HONEY background with no people in it at all. Standing alone in the centre of the frame is {blueprint_gaps("nine", "nine")}. {SPARSE} {FB("pale honey")} {NOWORDS}""")

# ---------- 80. bottom line: never built for real life ----------
add(80, "13:10", f"""A plain diagram on a WARM TAUPE background with no people in it at all. Standing alone in the centre of the frame is {BLUEPRINT}. {SPARSE} {FB("warm taupe")} {NOWORDS}""")

# ---------- 81. 2012 bookend: debuted in two countries on the same day ----------
add(81, "13:20", f"""A plain diagram on a SOFT IVORY background with no people in it at all. Standing alone in the centre of the frame is {MAP}. {SPARSE} {FB("soft ivory")} {NOWORDS}""")

# ---------- 82. closing line: they outlived it ----------
add(82, "13:30", f"""A plain scene on a WARM CREAM background with no named cast in it at all. {ROW("Exactly FIVE small figures stand shoulder to shoulder, facing the viewer, standing tall with nothing else drawn anywhere else in the frame. " + countphrase("five"))} {FIG} {NOCAST()} {SPARSE} {FB("warm cream")} {NOWORDS}""")
