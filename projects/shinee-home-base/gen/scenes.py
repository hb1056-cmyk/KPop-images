# -*- coding: utf-8 -*-
# 86 fixed-grid scenes, one per 10s window (docs/fixed-grid-mode.md).
# Frame N starts at (N-1)*10s; the filename stems come from the chunker.
from clauses import *

S = []
def add(n, t, body): S.append((n, t, " ".join(body.split())))

TWO = "count them carefully, two figures, not one and not three."
THREE = "count them carefully, three figures, not two and not four."
FOUR = "count them carefully, four figures, not three and not five."
QMARK = "one large black question mark, drawn with a thick wobbly hand-drawn outline and filled WARM CREAM"

# ---------- 1. Tokyo Dome, full ----------
add(1, "0:00", f"""A wide scene on a WARM CREAM background with no named cast in it at all. {DOME}, drawn large, filling most of the frame. In front of its doorway, {ROW("a tightly packed crowd of nine small figures seen from behind, as plain rounded shapes with black outlines, in a range of ordinary free colours.")} {FIG} {NOCAST} {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 2. ten days later, two leave ----------
add(2, "0:10", f"""A plain scene on an OATMEAL background with no named cast in it at all. {DOME} stands on the right of the frame. Walking away from its doorway toward the left edge are two small plain SAND BEIGE figures, side by side, facing away from the dome. {FIG} {NOCAST} {SPARSE} {FB("oatmeal")} {NOWORDS}""")

# ---------- 3. Taemin and Onew did not renew; Key and Minho did ----------
add(3, "0:20", f"""A plain still-life on a PALE STONE background with no people in it at all. In a single horizontal row stand exactly FOUR small upright sheets of CHARCOAL GRAPHITE GREY paper, each with wobbly black outlines and short ruled lines standing in for text. The LEFT two sheets are torn raggedly in half along a jagged diagonal line, with a visible gap in each. The RIGHT two sheets are whole and intact. {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 4. that announcement usually sounds like the beginning of the end ----------
add(4, "0:30", f"""A plain scene on a DEEP PLUM background with no people in it at all. Standing alone in the centre of the frame is {QMARK}. {SPARSE} {FB("deep plum")} {NOWORDS}""")

# ---------- 5. two years later, all four back on the same stage ----------
add(5, "0:40", f"""A plain scene on a CHOCOLATE BROWN background. {ROW(FOUR)} Their four jackets are, from left to right: DEEP INDIGO, WARM OCHRE, OLIVE GREEN, CORAL RED. Behind them, {STAGE} runs the width of the frame beneath their feet. {FIG} {RES} {SPARSE} {FB("chocolate brown")} {NOWORDS}""")

# ---------- 6. loyalty / Coachella / intro span ----------
add(6, "0:50", f"""A plain scene on a SAND BEIGE background with no named cast in it at all. One small plain WARM GREY figure stands alone in the centre of the frame, {BUBBLE("completely blank inside, with no writing of any kind")} floating above it. {FIG} {NOCAST} {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 7. a group that has just filled the dome twice is not a group in decline ----------
add(7, "1:00", f"""A wide scene on a WARM CREAM background with no named cast in it at all. {DOME}, drawn large and filling most of the frame, with its doorway standing wide and nothing drawn going in or out of it. {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 8. no scandal, no falling out, no drop in demand; and yet half of it walked ----------
add(8, "1:10", f"""A plain diagram on a PALE DUSTY ROSE background with no people in it at all. {RANKROW(4, 4)} {SPARSE} {FB("pale dusty rose")} {NOWORDS}""")

# ---------- 9. fans braced for the worst; the sequence ----------
add(9, "1:20", f"""A plain scene on a DUSTY LAVENDER background. {ROW(THREE)} All three figures wear plain SAND BEIGE jackets, and each stands slightly further from the next, left to right, with visibly wider gaps between them than a normal row. {FIG} {NOCAST} {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 10. a short, careful statement about cherishing the memories ----------
add(10, "1:30", f"""A plain scene on an OATMEAL background with no people in it at all. Standing alone in the centre of the frame is {BUBBLE("completely blank inside, with no writing of any kind")}. {SPARSE} {FB("oatmeal")} {NOWORDS}""")

# ---------- 11. group activities continue unchanged; solo work decided by what each wanted ----------
add(11, "1:40", f"""A plain still-life on a WARM GREY background with no people in it at all, split into two halves by one thin straight vertical black line down the exact centre of the frame. In the LEFT half stands {CONTAINER}. In the RIGHT half stand four small FREE-coloured upright rectangles side by side, each a different plain colour, none of them touching the others. {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 12. Taemin to Big Planet Made, Onew to Griffin; Key and Minho re-signed ----------
add(12, "1:50", f"""A plain scene on a SAND BEIGE background. On the LEFT stand {TAEMIN} and {ONEW}, side by side, each with one sleeve raised and pointing toward the left edge of the frame, away from the centre. On the RIGHT stand {KEY} and {MINHO}, side by side, each standing still with both sleeves straight down. {FIG} {RES} {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 13. four members, three companies, one group ----------
add(13, "2:00", f"""A plain diagram on a PALE STONE background with no people in it at all. {RANKROW(4, 1)} Below the row stands one single long thin straight black line connecting all four rectangles together, like a single thread running through them. {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 14. four-member group since Jonghyun died; four different arrangements ----------
add(14, "2:10", f"""A plain scene on a CHOCOLATE BROWN background. {ROW(FOUR)} Their four jackets are, from left to right, each a bold, strongly saturated colour: DEEP INDIGO, WARM OCHRE, OLIVE GREEN, CORAL RED. Each figure faces a different direction - the first figure faces left, the second faces the viewer, the third faces the viewer, and the fourth faces right. {FIG} {RES} {SPARSE} {FB("chocolate brown")} {NOWORDS}""")

# ---------- 15. what held them together? loyalty ----------
add(15, "2:20", f"""A plain scene on a DUSTY LAVENDER background with no people in it at all. Standing alone in the centre of the frame is one single large solid WARM CREAM heart shape with a plain wobbly black outline and no detail inside it. {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 16. these four have spent most of their lives in the same room ----------
add(16, "2:30", f"""A plain scene on a WARM CREAM background with no named cast in it at all. {ROW(FOUR)} All four figures wear plain SAND BEIGE jackets and stand close together with almost no gap between them, closer together than an ordinary row. {FIG} {NOCAST} {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 17. loyalty explains why they came back, not what happened while apart ----------
add(17, "2:40", f"""A plain diagram on a PALE DUSTY ROSE background with no people in it at all. {QMARK}, drawn small, sits at the centre, with one single thin straight black arrow curving from the bottom of the frame up and around to point back at it. {SPARSE} {FB("pale dusty rose")} {NOWORDS}""")

# ---------- 18. every single one did something he had never done before: a first full-length solo album ----------
add(18, "2:50", f"""A plain scene on a SAND BEIGE background. Standing alone in the centre of the frame is {MINHO}. {DISC} rests on the ground line directly in front of him. {FIG} {RES} {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 19. a first world tour, a first solo tour of North America, a first Coachella ----------
add(19, "3:00", f"""A plain diagram on a WARM GREY background with no people in it at all. {RANKROW(4, 4)} Above the row, {TRAIL("dusty lavender")} runs the full width of the frame, curving upward at the right-hand end toward the last rectangle. {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 20. SHINee did not sound watered down; it sounded more like itself ----------
add(20, "3:10", f"""A plain scene on a CHOCOLATE BROWN background. {ROW(FOUR)} Their four jackets are, from left to right: DEEP INDIGO, WARM OCHRE, OLIVE GREEN, CORAL RED. {NOTE3} float above the centre of the row. {FIG} {RES} {SPARSE} {FB("chocolate brown")} {NOWORDS}""")

# ---------- 21. if splitting the contracts was supposed to weaken the group, why the opposite ----------
add(21, "3:20", f"""A plain still-life on a PALE STONE background with no people in it at all, split into two halves by one thin straight vertical black line down the exact centre of the frame. In the LEFT half stands {TORNDOC}, drawn small. In the RIGHT half stands {DOME}, drawn a similar size, standing whole and tall. {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 22. what SM does with every senior group ----------
add(22, "3:30", f"""A plain diagram on a WARM GREY background with no people in it at all. Standing alone in the centre of the frame is {CONTAINER}, drawn large. {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 23. all ended up doing solo work outside while the group stayed; SHINee did not invent this ----------
add(23, "3:40", f"""A plain scene on a DUSTY LAVENDER background with no named cast in it at all. {ROW(THREE)} All three figures wear plain FREE colours, no two the same, and all three stand well apart from {CONTAINER}, drawn small off to the right edge of the frame. {FIG} {NOCAST} {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 24. the real question is why it worked this well; the rule it quietly broke ----------
add(24, "3:50", f"""A plain scene on a SAND BEIGE background with no people in it at all. Standing alone in the centre of the frame is {CONTAINER}, drawn large, with one single thin straight black crack line running down the middle of its front wall from top to bottom. {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 25. for most of K-pop history, the group was the container for an entire career ----------
add(25, "4:00", f"""A plain scene on a WARM CREAM background with no named cast in it at all. Standing alone in the centre of the frame is {CONTAINER}, drawn large and completely shut. Inside it, visible only as four small simple shapes pressed close together through its one thin outline, are four small figures. {FIG} {NOCAST} {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 26. companies spend years training people; the group name is the brand ----------
add(26, "4:10", f"""A plain diagram on a PALE STONE background with no people in it at all. {RANKROW(5, 5)} {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 27. attention, money, loyalty all flow into one place ----------
add(27, "4:20", f"""A plain scene on a CHOCOLATE BROWN background with no people in it at all. {CONTAINER}, drawn large, sits at the centre. {TRAIL("sand beige")}, {TRAIL("warm grey")} and {TRAIL("dusty lavender")} all run in from the three edges of the frame and converge on its base. {SPARSE} {FB("chocolate brown")} {NOWORDS}""")

# ---------- 28. keep everything under one roof; plan comebacks, tours, solo records on one calendar ----------
add(28, "4:30", f"""A plain diagram on a WARM GREY background with no people in it at all. {CAL}, with exactly three cells across the middle row filled solid WARM CREAM, and every other cell empty. {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 29. efficient, even protective for a young group ----------
add(29, "4:40", f"""A plain scene on a SAND BEIGE background with no people in it at all. Standing alone in the centre of the frame is {CONTAINER}, drawn small and neat, sitting on a short flat WARM CREAM shelf beneath it. {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 30. look what the container becomes after a decade; every solo project fits the schedule ----------
add(30, "4:50", f"""A plain scene on a DUSTY LAVENDER background with no people in it at all. Standing alone in the centre of the frame is {CONTAINER}, drawn large, now visibly too small, with {DISC} wedged half outside it, caught against its closed lid, unable to fit all the way in. {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 31. the only way to leave the container is to leave everything inside it, including the group ----------
add(31, "5:00", f"""A plain scene on a PALE STONE background with no people in it at all. Standing alone in the centre of the frame is {CONTAINER}, drawn large, with its lid now fully open and completely empty inside, nothing left in it at all. {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 32. leaving the company sounded exactly like leaving the group; turn the container into a home base ----------
add(32, "5:10", f"""A plain still-life on a WARM CREAM background with no people in it at all, split into two halves by one thin straight vertical black line down the exact centre of the frame. In the LEFT half stands {CONTAINER}, drawn small, with its lid shut. In the RIGHT half stands {HOMEBASE}, drawn a similar size, with its doorway open. {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 33. call it a home base; not the place you are stuck, the place you come back to ----------
add(33, "5:20", f"""A plain scene on a SAND BEIGE background with no people in it at all. Standing alone in the centre of the frame is {HOMEBASE}, drawn large, with one single thin straight black path leading from its doorway out toward the bottom edge of the frame. {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 34. how the two who stayed described it; a strong foundation of trust ----------
add(34, "5:30", f"""A plain scene on a DUSTY LAVENDER background. On the LEFT stands {KEY}. On the RIGHT stands {MINHO}. Between them, resting on the ground line, is one single large solid WARM CREAM heart shape with a plain wobbly black outline. {FIG} {RES} {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 35. Minho: not the best offer, the place that knew him; trust ----------
add(35, "5:40", f"""A plain scene on a WARM GREY background. Standing alone in the centre of the frame is {MINHO}, with {BUBBLE("completely blank inside, with no writing of any kind")} floating above him, and one single large solid WARM CREAM heart shape resting on the ground line beside his feet. {FIG} {RES} {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 36. three reasons; solo careers stopped being side projects ----------
add(36, "5:50", f"""A plain diagram on a PALE STONE background with no people in it at all. {RANKROW(3, 1)} {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 37. keep an eye on Minho, last to put out a full-length solo album ----------
add(37, "6:00", f"""A plain scene on a CHOCOLATE BROWN background. {ROW(FOUR)} Their four jackets are, from left to right: DEEP INDIGO, WARM OCHRE, CORAL RED, OLIVE GREEN. {DISC} rests on the ground line directly in front of the last figure on the right, well apart from the other three. {FIG} {RES} {SPARSE} {FB("chocolate brown")} {NOWORDS}""")

# ---------- 38. Call Back, sixteen years after debut; not embarrassed about going last ----------
add(38, "6:10", f"""A plain scene on a SAND BEIGE background. Standing alone in the centre of the frame is {MINHO}, with his chin lifted and one sleeve raised in a confident open gesture. {DISC} rests on the ground line in front of him. {FIG} {RES} {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 39. all the members had albums, last piece of the puzzle, happy and excited to be last ----------
add(39, "6:20", f"""A plain diagram on a WARM GREY background with no people in it at all. {RANKROW(5, 5)} The last rectangle on the right is drawn slightly larger than the other four. {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 40. asked about pressure, he said he quite liked it; original title track idea ----------
add(40, "6:30", f"""A plain scene on a DUSTY LAVENDER background. Standing alone in the centre of the frame is {MINHO}, with both sleeves raised wide above his shoulders in an open, easy pose. {FIG} {RES} {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 41. the company talked him out of it; build his own sound ----------
add(41, "6:40", f"""A plain still-life on a PALE STONE background with no people in it at all, split into two halves by one thin straight vertical black line down the exact centre of the frame. In the LEFT half stands one small solid near-black musical note, crossed through with a single thin diagonal black line. In the RIGHT half stands {DISC}. {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 42. Onew left SM, within a year did something new as a soloist ----------
add(42, "6:50", f"""A plain scene on a WARM CREAM background. Standing alone in the centre of the frame is {ONEW}, with one sleeve raised and pointing toward the top right corner of the frame. {FIG} {RES} {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 43. toured outside Asia; first solo run abroad, eight cities ----------
add(43, "7:00", f"""A plain diagram on a SAND BEIGE background with no people in it at all. {RANKROW(8, 1)} {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 44. first proper world tour, twenty-six shows across four regions ----------
add(44, "7:10", f"""A plain scene on a CHOCOLATE BROWN background. Standing alone in the centre of the frame is {ONEW}. {STAGE} runs the width of the frame beneath his feet, and four short {TRAIL("warm grey")} lines fan out from the stage toward the four corners of the frame. {FIG} {RES} {SPARSE} {FB("chocolate brown")} {NOWORDS}""")

# ---------- 45. he left the company, he did not leave the group; 26 nights on another budget ----------
add(45, "7:20", f"""A plain still-life on a DUSTY LAVENDER background with no people in it at all, split into two halves by one thin straight vertical black line down the exact centre of the frame. In the LEFT half stands {HOMEBASE}, small, with its door shut. In the RIGHT half stands {STAGE}, small, lit by one single pale yellow circle of light. {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 46. SHINee stayed exactly where it was; Key stayed with SM ----------
add(46, "7:30", f"""A plain scene on a WARM GREY background. Standing alone in the centre of the frame is {KEY}, standing very still beside {HOMEBASE}, drawn small, with its door open. {FIG} {RES} {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 47. Hunter, two first-place trophies ----------
add(47, "7:40", f"""A plain scene on a PALE STONE background. Standing alone in the centre of the frame is {KEY}. {DISC} rests on the ground line to his left, and {TROPHY} stands to his right, with a second identical {TROPHY}, drawn the same size, right beside the first. {FIG} {RES} {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 48. iTunes top ten in 27 countries; first time in North America, six cities ----------
add(48, "7:50", f"""A plain diagram on a SAND BEIGE background with no people in it at all. {RANKROW(10, 1)} Below the row, {RANKROW(6, 1)} sits as a second, shorter row. {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 49. Taemin left SM for Big Planet Made, first world tour, 37 shows ----------
add(49, "8:00", f"""A plain scene on a CHOCOLATE BROWN background. Standing alone in the centre of the frame is {TAEMIN}. {STAGE} runs the width of the frame beneath his feet. {FIG} {RES} {SPARSE} {FB("chocolate brown")} {NOWORDS}""")

# ---------- 50. four continents, North American and European dates sold fast, added seating ----------
add(50, "8:10", f"""A plain diagram on a WARM CREAM background with no people in it at all. {RANKROW(4, 4)} Above the last rectangle, one single small upward-pointing black arrow sits just above the row. {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 51. sold-out headline show; changed companies again, Galaxy Corporation ----------
add(51, "8:20", f"""A plain scene on a DUSTY LAVENDER background. Standing alone in the centre of the frame is {TAEMIN}, standing on {STAGE}, lit by one single pale yellow circle of light. {FIG} {RES} {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 52. Grammy Museum display devoted to him; tour outfits, stage microphone, note ----------
add(52, "8:30", f"""A plain scene on a WARM GREY background. {MUSEUM}, drawn large, filling most of the frame. In front of it stands {TAEMIN}, small, facing the building. {FIG} {RES} {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 53. first exhibit the museum gave a solo artist; extended its run ----------
add(53, "8:40", f"""A plain diagram on a PALE STONE background with no people in it at all. {MUSEUM}, drawn large. {CAL} sits small beside it, with a single row of three cells filled solid WARM CREAM in a line, standing in for an extended run. {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 54. ten days later, first male soloist to play Coachella; the old container could never ----------
add(54, "8:50", f"""A plain scene on a SAND BEIGE background. Standing alone in the centre of the frame is {TAEMIN}, standing on {STAGE}, both sleeves raised high above his shoulders, lit by one single wide pale yellow circle of light that fills most of the frame behind him. {FIG} {RES} {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 55. seven weeks later, back on a stage with SHINee, under SM ----------
add(55, "9:00", f"""A plain scene on a CHOCOLATE BROWN background. {ROW(FOUR)} Their four jackets are, from left to right: DEEP INDIGO, WARM OCHRE, OLIVE GREEN, CORAL RED. {STAGE} runs the width of the frame beneath their feet. {FIG} {RES} {SPARSE} {FB("chocolate brown")} {NOWORDS}""")

# ---------- 56. solo careers did not compete with the group; left the building, came back with more ----------
add(56, "9:10", f"""A plain still-life on a DUSTY LAVENDER background with no people in it at all, split into two halves by one thin straight vertical black line down the exact centre of the frame. In the LEFT half stands {HOMEBASE}, small, door open. In the RIGHT half stand four small FREE-coloured shapes, each slightly larger than it was before, standing close together. {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 57. why did growth not pull the group apart; picture how it could go wrong ----------
add(57, "9:20", f"""A plain scene on a WARM GREY background with no people in it at all. Standing alone in the centre of the frame is {QMARK}, with one single thin straight black crack line running down through the middle of it from top to bottom. {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 58. best case / worst case; anniversary obligation nobody really listens to ----------
add(58, "9:30", f"""A plain diagram on a PALE STONE background with no people in it at all. {CAL}, with exactly one single cell near the bottom right filled solid WARM CREAM, and every other cell empty, and the row containing it set noticeably further from the row above than the other rows are from each other. {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 59. a reunion every few years because the calendar says so; worst case is real ----------
add(59, "9:40", f"""A plain scene on a SAND BEIGE background with no named cast in it at all. {ROW(FOUR)} All four figures wear plain FREE colours, no two the same, standing with their heads tilted down and their sleeves hanging straight. {FIG} {NOCAST} {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 60. what kept SHINee out of it; the group stopped being the only place to be himself ----------
add(60, "9:50", f"""A plain scene on a CHOCOLATE BROWN background with no people in it at all. Standing alone in the centre of the frame is {HOMEBASE}, drawn large, door open, with four small FREE-coloured shapes standing well apart from each other and well apart from the house, scattered loosely around it. {SPARSE} {FB("chocolate brown")} {NOWORDS}""")

# ---------- 61. Minho does not need it to be his experiment; Key, horror concept; Taemin, Coachella ----------
add(61, "10:00", f"""A plain scene on a WARM GREY background. {ROW(THREE)} From left to right the three figures wear OLIVE GREEN, CORAL RED and DEEP INDIGO jackets, each standing well apart from the next with clear space between them. {FIG} {RES} {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 62. the group does not have to be everything; it only has to be SHINee ----------
add(62, "10:10", f"""A plain scene on a DUSTY LAVENDER background. {ROW(FOUR)} Their four jackets are, from left to right: DEEP INDIGO, WARM OCHRE, OLIVE GREEN, CORAL RED, standing close together with almost no gap between them. {FIG} {RES} {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 63. taking the pressure off the group kept the group intact ----------
add(63, "10:20", f"""A plain diagram on a PALE STONE background with no people in it at all. {HOMEBASE}, drawn large, with one single thin straight black line running from its roof peak straight down to the ground, perfectly upright and steady. {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 64. remember what the company told Minho: do not repeat the group's sound ----------
add(64, "10:30", f"""A plain scene on a SAND BEIGE background. Standing alone in the centre of the frame is {MINHO}, with {BUBBLE("completely blank inside, with no writing of any kind")} floating above him, and one small solid near-black musical note, crossed through with a thin diagonal black line, floating beside the bubble. {FIG} {RES} {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 65. three nights, then two more at a second dome; a new mini album ----------
add(65, "10:40", f"""A wide scene on a WARM CREAM background with no named cast in it at all. {DOME}, drawn large on the left. {DOME}, drawn a similar size, stands on the right, with clear empty space between the two domes. {DISC} rests on the ground line between them. {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 66. SM had pitched Hard as a new form; this record would be the most SHINee-like ----------
add(66, "10:50", f"""A plain still-life on a CHOCOLATE BROWN background with no people in it at all, split into two halves by one thin straight vertical black line down the exact centre of the frame. In the LEFT half stands {DISC}, drawn small, with one single thin black crack line across its surface. In the RIGHT half stands {DISC}, drawn a similar size, whole and uncracked. {SPARSE} {FB("chocolate brown")} {NOWORDS}""")

# ---------- 67. the title track goes back to house; lineage of two earlier songs ----------
add(67, "11:00", f"""A plain diagram on a DUSTY LAVENDER background with no people in it at all. {DISC}, drawn large, at the centre. Two short {TRAIL("warm grey")} lines run in from the bottom corners of the frame and meet directly beneath it. {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 68. two songs that helped bring that sound in, first place ----------
add(68, "11:10", f"""A plain still-life on a WARM GREY background with no people in it at all, split into two halves by one thin straight vertical black line down the exact centre of the frame. In the LEFT half stands {DISC}, small. In the RIGHT half stands {DISC}, a similar size. {NOTE3} float above both halves, spanning the dividing line. {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 69. it does not play like a throwback; it sounds like SHINee now ----------
add(69, "11:20", f"""A plain scene on a PALE STONE background with no named cast in it at all. {DISC}, drawn large, at the centre of the frame, with {NOTE3} rising from it toward the upper right corner. {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 70. the solo careers became the place to experiment; the group stayed to be SHINee ----------
add(70, "11:30", f"""A plain still-life on a SAND BEIGE background with no people in it at all, split into two halves by one thin straight vertical black line down the exact centre of the frame. In the LEFT half stand four small FREE-coloured shapes, each spaced well apart from the others. In the RIGHT half stands {HOMEBASE}, drawn a similar size, with its door open. {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 71. honest about the word bigger; Onew's hall capacity ----------
add(71, "11:40", f"""A plain diagram on a CHOCOLATE BROWN background with no people in it at all. {RANKROW(5, 5)} Beside the row stands {RANKROW(24, 24)}, drawn much smaller in scale, with noticeably tinier rectangles than the first row. {SPARSE} {FB("chocolate brown")} {NOWORDS}""")

# ---------- 72. Key's theatres; not one solo room close to the dome ----------
add(72, "11:50", f"""A plain still-life on a DUSTY LAVENDER background with no people in it at all, split into two halves by one thin straight vertical black line down the exact centre of the frame. In the LEFT half stands {STAGE}, small, inside a small WARM CREAM rectangle outline standing for a modest room. In the RIGHT half stands {DOME}, drawn much larger, filling most of its half of the frame. {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 73. did at the dome in a single night; if bigger means bigger crowds, no ----------
add(73, "12:00", f"""A wide scene on a WARM GREY background with no named cast in it at all. {DOME}, drawn large, filling most of the frame. {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 74. what got bigger is the footprint; careers reaching rooms the group never reached ----------
add(74, "12:10", f"""A plain diagram on a PALE STONE background with no people in it at all. Four small {TRAIL("dusty lavender")}, {TRAIL("warm grey")}, {TRAIL("sand beige")} and {TRAIL("soft khaki")} trails all run outward from the centre of the frame toward the four corners, each ending in a small WARM CREAM dot. {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 75. all pointing back at one name; a lot we do not know ----------
add(75, "12:20", f"""A plain diagram on a SAND BEIGE background with no people in it at all. Four small {TRAIL("dusty lavender")}, {TRAIL("warm grey")}, {TRAIL("sand beige")} and {TRAIL("soft khaki")} trails all run inward from the four corners of the frame and meet at {HOMEBASE}, drawn small, at the exact centre. {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 76. nobody knows how long three companies can coordinate; the trilogy ----------
add(76, "12:30", f"""A plain diagram on a CHOCOLATE BROWN background with no people in it at all. {RANKROW(3, 1)} {SPARSE} {FB("chocolate brown")} {NOWORDS}""")

# ---------- 77. two more records planned, nothing guaranteed; a member changed companies twice ----------
add(77, "12:40", f"""A plain scene on a WARM CREAM background. Standing alone in the centre of the frame is {TAEMIN}, with one sleeve raised, pointing first toward the left edge and then, drawn a second time slightly further right in the same pose, pointing toward the right edge of the frame. {FIG} {RES} {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 78. absorbed it both times; under the old model one such move ends a group ----------
add(78, "12:50", f"""A plain still-life on a DUSTY LAVENDER background with no people in it at all, split into two halves by one thin straight vertical black line down the exact centre of the frame. In the LEFT half stands {CONTAINER}, drawn small, with one single thin straight black crack line running all the way through it from top to bottom. In the RIGHT half stands {HOMEBASE}, drawn a similar size, whole and standing steady. {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 79. this one did not; depends on every company and member continuing to choose it ----------
add(79, "13:00", f"""A plain scene on a WARM GREY background with no people in it at all. Standing alone in the centre of the frame is {HOMEBASE}, drawn large, with four small FREE-coloured paths all leading toward its one doorway from different directions. {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 80. a home base only works if people want to come home ----------
add(80, "13:10", f"""A plain scene on a PALE STONE background with no people in it at all. Standing alone in the centre of the frame is {HOMEBASE}, drawn large, door open, with one single WARM CREAM figure-shaped silhouette standing just inside the doorway, facing out. {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 81. more long-running groups arriving at this moment; treated as the end of the story ----------
add(81, "13:20", f"""A plain diagram on a SAND BEIGE background with no people in it at all. {RANKROW(5, 5)} The last rectangle on the right has a single thin black crack line down its middle. {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 82. the evidence it can be a change of shape instead ----------
add(82, "13:30", f"""A plain still-life on a CHOCOLATE BROWN background with no people in it at all, split into two halves by one thin straight vertical black line down the exact centre of the frame. In the LEFT half stands {CONTAINER}, small, shut. In the RIGHT half stands {HOMEBASE}, a similar size, door open. {SPARSE} {FB("chocolate brown")} {NOWORDS}""")

# ---------- 83. only if the group stops acting like a container and starts acting like a home base ----------
add(83, "13:40", f"""A plain scene on a WARM CREAM background with no people in it at all. Standing alone in the centre of the frame is {HOMEBASE}, drawn large, with its doorway open. {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 84. SHINee did not survive because they refused to leave; they survived because leaving ----------
add(84, "13:50", f"""A plain scene on a DUSTY LAVENDER background. {ROW(FOUR)} Their four jackets are, from left to right: DEEP INDIGO, WARM OCHRE, OLIVE GREEN, CORAL RED, standing in front of {HOMEBASE}, drawn large behind them, with its doorway open. {FIG} {RES} {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 85. every time they come back now, it is because they chose to; thanks for watching ----------
add(85, "14:00", f"""A plain scene on a WARM GREY background with no named cast in it at all. {HOMEBASE}, drawn large, with one single WARM CREAM path leading up to its open doorway from the bottom edge of the frame. {FIG} {NOCAST} {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 86. subscribe; sign-off ----------
add(86, "14:10", f"""A plain scene on a PALE STONE background with no named cast in it at all. Standing alone in the centre of the frame is one small plain WARM GREY figure, facing the viewer with both sleeves raised in a simple open waving pose. {FIG} {NOCAST} {SPARSE} {FB("pale stone")} {NOWORDS}""")
