# -*- coding: utf-8 -*-
# 67 fixed-grid scenes, one per 10s window (docs/fixed-grid-mode.md).
# Frame N starts at (N-1)*10s; the filename stems come from the chunker.
from clauses import *

S = []
def add(n, t, body): S.append((n, t, " ".join(body.split())))

TWO = "count them carefully, two figures, not one and not three."
THREE = "count them carefully, three figures, not two and not four."
FOUR = "count them carefully, four figures, not three and not five."

# ---------- 1. tickets on sale / SM announces ----------
add(1, "0:00", f"""A plain diagram on a WARM CREAM background with no people in it at all. {RANKROW(5, 5)} {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 2. leader not on stage / fourteen days / album finished ----------
add(2, "0:10", f"""A plain still-life on a SAND BEIGE background with no people in it at all, split into two halves by one thin straight vertical black line down the exact centre of the frame. In the LEFT half stands {STAGE}, small, empty. In the RIGHT half stands {DISC}, a similar size. {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 3. Onew out / tour he never got to start ----------
add(3, "0:20", f"""A plain scene on a DUSTY LAVENDER background. Standing alone in the centre of the frame is {ONEW}, standing well apart from {STAGE}, drawn small off to one side, with a wide empty gap between him and it. {FIG} {RES} {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 4. coming back a different way / already left the company ----------
add(4, "0:30", f"""A plain still-life on a WARM GREY background with no people in it at all, split into two halves by one thin straight vertical black line down the exact centre of the frame. In the LEFT half stands {SMBUILD}, small. In the RIGHT half stands {DOOR}, a similar size, standing shut. {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 5. why did it work / welcome ----------
add(5, "0:40", f"""A plain scene on a CHOCOLATE BROWN background with no people in it at all. Standing alone in the centre of the frame is {QMARK}. {SPARSE} {FB("chocolate brown")} {NOWORDS}""")

# ---------- 6. the notice / SM said hospital ----------
add(6, "0:50", f"""A plain scene on a PALE STONE background with no people in it at all. Standing alone in the centre of the frame is {DOC}, drawn large and upright. {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 7. doctors advised rest / Key Minho Taemin carry on ----------
add(7, "1:00", f"""A plain scene on a DEEP PLUM background. {ROW(THREE)} From left to right the three figures wear CORAL RED, OLIVE GREEN and DEEP INDIGO jackets, standing close together with almost no gap between them. {FIG} {RES} {SPARSE} {FB("deep plum")} {NOWORDS}""")

# ---------- 8. timing could not be worse / Taemin out of service ----------
add(8, "1:10", f"""A plain scene on a WARM CREAM background. Standing alone in the centre of the frame is {TAEMIN}, with one sleeve raised, pointing toward the top right corner of the frame. {FIG} {RES} {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 9. all four free at once / fortnight / record coming ----------
add(9, "1:20", f"""A plain diagram on a SOFT BUTTER YELLOW background with no people in it at all. {RANKROW(14, 14)} Beside the row stands {DISC}, drawn a similar size. {SPARSE} {FB("soft butter yellow")} {NOWORDS}""")

# ---------- 10. step away / Onew posts message ----------
add(10, "1:30", f"""A plain scene on a PALE DUSTY ROSE background. Standing alone in the centre of the frame is {ONEW}, with {BUBBLE("completely blank inside, with no writing of any kind")} floating above him. {FIG} {RES} {SPARSE} {FB("pale dusty rose")} {NOWORDS}""")

# ---------- 11. apologised / breather for the sake of SHINee ----------
add(11, "1:40", f"""A plain scene on a WARM GREY background with no named cast in it at all. {ROW(FOUR)} All four figures wear plain SAND BEIGE jackets, standing close together with almost no gap between them. {FIG} {NOCAST} {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 12. decided to protect / future more important ----------
add(12, "1:50", f"""A plain scene on a CHOCOLATE BROWN background with no people in it at all. Standing alone in the centre of the frame is one single large solid WARM CREAM heart shape with a plain wobbly black outline and no detail inside it. {SPARSE} {FB("chocolate brown")} {NOWORDS}""")

# ---------- 13. read that again / man too unwell to perform / apologise ----------
add(13, "2:00", f"""A plain scene on a DUSTY LAVENDER background. Standing alone in the centre of the frame is {ONEW}, with his head tilted slightly down. {FIG} {RES} {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 14. politeness / idols apologise for everything ----------
add(14, "2:10", f"""A plain diagram on a PALE STONE background with no named cast in it at all. {ROW(THREE)} All three figures wear plain FREE colours, no two the same, with their heads tilted down and sleeves hanging straight. {FIG} {NOCAST} {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 15. Onew always gentle / politeness does not explain ----------
add(15, "2:20", f"""A plain scene on a SAND BEIGE background with no people in it at all. Standing alone in the centre of the frame is {QMARK}, with one single thin straight black crack line running down through the middle of it from top to bottom. {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 16. most idols rest, return to same company, same schedule ----------
add(16, "2:30", f"""A plain still-life on a WARM CREAM background with no people in it at all, split into two halves by one thin straight vertical black line down the exact centre of the frame. In the LEFT half stands {SMBUILD}, small. In the RIGHT half stands {CAL}, a similar size, with exactly one cell filled solid WARM CREAM near the top left. {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 17. whole return sends one message, everything fine ----------
add(17, "2:40", f"""A plain scene on a DEEP PLUM background with no named cast in it at all. One small plain WARM GREY figure stands alone in the centre of the frame, {BUBBLE("completely blank inside, with no writing of any kind")} floating above it. {FIG} {NOCAST} {SPARSE} {FB("deep plum")} {NOWORDS}""")

# ---------- 18. did not send that message / standard return like a proof ----------
add(18, "2:50", f"""A plain diagram on a WARM GREY background with no people in it at all. {QMARK}, drawn small, at the centre, with one single thin straight black arrow curving from the bottom of the frame up and around to point back at it. {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 19. proof comeback / same company same schedule same intensity ----------
add(19, "3:00", f"""A plain scene on a PALE DUSTY ROSE background with no people in it at all. Standing alone in the centre of the frame is {SMBUILD}, drawn large. {SPARSE} {FB("pale dusty rose")} {NOWORDS}""")

# ---------- 20. faster and fuller / demonstrate nothing was wrong ----------
add(20, "3:10", f"""A plain diagram on a CHOCOLATE BROWN background with no people in it at all. {RANKROW(5, 5)} {SPARSE} {FB("chocolate brown")} {NOWORDS}""")

# ---------- 21. shared machine / choreography rearranged / vocal parts ----------
add(21, "3:20", f"""A plain scene on a PALE STONE background with no named cast in it at all. {ROW(THREE)} All three figures wear plain FREE colours, no two the same, standing on {STAGE}, drawn small beneath them. {FIG} {NOCAST} {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 22. contracts renegotiated / others carry weight / fans want reassurance ----------
add(22, "3:30", f"""A plain diagram on a SAND BEIGE background with no people in it at all. {TORNDOC}, drawn small, beside a whole {DOC}, drawn a similar size, with clear space between them. {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 23. company needs to plan / rewards fast and complete return ----------
add(23, "3:40", f"""A plain scene on a WARM GREY background with no people in it at all. Standing alone in the centre of the frame is {CAL}, with exactly five cells in a single row filled solid WARM CREAM, and every other cell empty. {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 24. what it does to the person recovering / rest feels like delay ----------
add(24, "3:50", f"""A plain scene on a DUSTY LAVENDER background. Standing alone in the centre of the frame is {ONEW}, standing very still, with both sleeves hanging straight down. {FIG} {RES} {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 25. owe people an apology / exactly what he did ----------
add(25, "4:00", f"""A plain diagram on a PALE DUSTY ROSE background with no people in it at all. {RANKROW(3, 1)} {SPARSE} {FB("pale dusty rose")} {NOWORDS}""")

# ---------- 26. what happens when / three things / SHINee went on without him ----------
add(26, "4:10", f"""A plain scene on a CHOCOLATE BROWN background. {ROW(THREE)} From left to right the three figures wear CORAL RED, OLIVE GREEN and DEEP INDIGO jackets. {STAGE} runs the width of the frame beneath their feet. {FIG} {RES} {SPARSE} {FB("chocolate brown")} {NOWORDS}""")

# ---------- 27. tour across Asia / Tokyo Dome, 100,000 ----------
add(27, "4:20", f"""A wide scene on a WARM CREAM background with no named cast in it at all. {DOME}, drawn large, filling most of the frame. In front of its doorway, {ROW("a tightly packed crowd of nine small figures seen from behind, as plain rounded shapes with black outlines, in a range of ordinary free colours.")} {FIG} {NOCAST} {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 28. without their leader / painful to watch ----------
add(28, "4:30", f"""A plain scene on a WARM GREY background with no named cast in it at all. {ROW(THREE)} All three figures wear plain FREE colours, no two the same, standing close together, with a wide empty gap at the end of the row where a fourth figure would stand. {FIG} {NOCAST} {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 29. what it removed / anniversary happened / tour happened / group safe ----------
add(29, "4:40", f"""A plain diagram on a PALE STONE background with no people in it at all. {RANKROW(3, 3)} {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 30. not because group could not survive, because he chose to ----------
add(30, "4:50", f"""A plain scene on a SAND BEIGE background with no people in it at all. Standing alone in the centre of the frame is {DOOR}, standing shut, with one single thin straight black path leading up to it from the bottom edge of the frame. {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 31. group carrying on took pressure off / choosing is one thing ----------
add(31, "5:00", f"""A plain still-life on a DUSTY LAVENDER background with no people in it at all, split into two halves by one thin straight vertical black line down the exact centre of the frame. In the LEFT half stands {STAGE}, small, empty. In the RIGHT half stands {DOOR}, a similar size, standing shut. {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 32. second part / came back through a door that did not exist yet ----------
add(32, "5:10", f"""A plain scene on a WARM CREAM background with no people in it at all. Standing alone in the centre of the frame is {DOOR}, drawn large, with a jagged dotted outline instead of a solid one, as though only half-built. {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 33. contract expired / signed with Griffin ----------
add(33, "5:20", f"""A plain still-life on a CHOCOLATE BROWN background with no people in it at all, split into two halves by one thin straight vertical black line down the exact centre of the frame. In the LEFT half stands {TORNDOC}, small. In the RIGHT half stands {GRIFFBUILD}, a similar size, standing whole and new. {SPARSE} {FB("chocolate brown")} {NOWORDS}""")

# ---------- 34. Griffin brand new / he was its first artist ----------
add(34, "5:30", f"""A plain scene on a PALE DUSTY ROSE background. Standing alone beside {GRIFFBUILD}, drawn large, is {ONEW}, small, facing the building, alone with no other figures anywhere in the frame. {FIG} {RES} {SPARSE} {FB("pale dusty rose")} {NOWORDS}""")

# ---------- 35. think about that / supposed to prove he could handle everything ----------
add(35, "5:40", f"""A plain diagram on a WARM GREY background with no people in it at all. Standing alone in the centre of the frame is {EMPTYSHELF}, drawn large, completely bare. {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 36. only name on the roster of a company with no releases ----------
add(36, "5:50", f"""A plain scene on a SAND BEIGE background. Standing alone in the centre of the frame is {ONEW}, standing beside {EMPTYSHELF}, drawn a similar size, with nothing resting on it. {FIG} {RES} {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 37. not easy decision / leaving decade-long company ----------
add(37, "6:00", f"""A plain scene on a DUSTY LAVENDER background with no named cast in it at all. One small plain WARM GREY figure stands alone in the centre of the frame, {BUBBLE("completely blank inside, with no writing of any kind")} floating above it, beside {SMBUILD}, drawn small, further behind. {FIG} {NOCAST} {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 38. taking on another challenge / artist who looks ahead ----------
add(38, "6:10", f"""A plain scene on a WARM CREAM background. Standing alone in the centre of the frame is {ONEW}, with one sleeve raised and pointing toward the top right corner of the frame. {FIG} {RES} {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 39. not the language of convalescence / sceptical viewer ----------
add(39, "6:20", f"""A plain scene on a PALE STONE background with no people in it at all. Standing alone in the centre of the frame is {DOOR}, drawn large, standing open only halfway. {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 40. contract ending on schedule / fair / cannot tell you hiatus caused it ----------
add(40, "6:30", f"""A plain scene on a CHOCOLATE BROWN background with no people in it at all. Standing alone in the centre of the frame is {GRIFFBUILD}, drawn large. {SPARSE} {FB("chocolate brown")} {NOWORDS}""")

# ---------- 41. timing changed what the return meant / best case worst case ----------
add(41, "6:40", f"""A plain still-life on a WARM GREY background with no people in it at all, split into two halves by one thin straight vertical black line down the exact centre of the frame. In the LEFT half stands {DOOR}, small, standing open. In the RIGHT half stands {DOOR}, a similar size, standing shut with one single thin straight black crack line down its middle. {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 42. worst case, walks back into same pressure, prove day one ----------
add(42, "6:50", f"""A plain scene on a DUSTY LAVENDER background. Standing alone in the centre of the frame is {ONEW}, standing very still, facing {SMBUILD}, drawn small, directly ahead of him. {FIG} {RES} {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 43. first public appearance / awards show Singapore / ten months / new agency ----------
add(43, "7:00", f"""A plain diagram on a SAND BEIGE background with no people in it at all. {RANKROW(10, 10)} Beside the row stands {TROPHY}, drawn a similar size. {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 44. learned to let go / more selective about what he takes on ----------
add(44, "7:10", f"""A plain scene on a PALE STONE background with no people in it at all. Standing alone in the centre of the frame is {EMPTYSHELF}, drawn large, with exactly one small flat WARM CREAM rectangle resting on it, far over to one side, and the rest of the shelf completely bare. {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 45. not a proof comeback / redesigning the road ----------
add(45, "7:20", f"""A plain scene on a WARM CREAM background with no people in it at all. Standing alone in the centre of the frame is {DOOR}, drawn large, standing open. {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 46. third part / returned as a choice not a repair ----------
add(46, "7:30", f"""A plain scene on a CHOCOLATE BROWN background with no people in it at all. Standing alone in the centre of the frame is {DOOR}, drawn large, standing open, with one single thin straight black path leading from it toward the bottom edge of the frame. {SPARSE} {FB("chocolate brown")} {NOWORDS}""")

# ---------- 47. encore announced / last stop of the tour ----------
add(47, "7:40", f"""A plain scene on a DUSTY LAVENDER background with no named cast in it at all. {ROW(FOUR)} All four figures wear plain SAND BEIGE jackets, standing close together with almost no gap between them, {STAGE} running the width of the frame beneath their feet. {FIG} {NOCAST} {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 48. three nights, thirty thousand / from the first night, not held back ----------
add(48, "7:50", f"""A plain scene on a PALE DUSTY ROSE background. {ROW(FOUR)} Their four jackets are, from left to right: WARM OCHRE, CORAL RED, OLIVE GREEN, DEEP INDIGO, standing close together with almost no gap between them. {FIG} {RES} {SPARSE} {FB("pale dusty rose")} {NOWORDS}""")

# ---------- 49. middle night, 16th anniversary ----------
add(49, "8:00", f"""A plain diagram on a WARM GREY background with no people in it at all. {RANKROW(16, 16)} {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 50. tour he could not start, he finished / different from recovery story ----------
add(50, "8:10", f"""A plain scene on a SAND BEIGE background. Standing alone in the centre of the frame is {ONEW}, standing on {STAGE}, which runs the width of the frame beneath his feet, both sleeves raised wide above his shoulders. {FIG} {RES} {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 51. did not disappear back / first solo record away from SM ----------
add(51, "8:20", f"""A plain scene on a CHOCOLATE BROWN background. Standing alone in the centre of the frame is {ONEW}. {DISC} rests on the ground line directly in front of him. {FIG} {RES} {SPARSE} {FB("chocolate brown")} {NOWORDS}""")

# ---------- 52. first tour outside Asia, eight cities / first world tour, 26 shows ----------
add(52, "8:30", f"""A plain diagram on a PALE STONE background with no people in it at all. {RANKROW(8, 8)} Below it, {RANKROW(26, 26)}, drawn smaller in scale. {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 53. Paris, sang Blue, French flag ----------
add(53, "8:40", f"""A plain scene on a DUSTY LAVENDER background. Standing alone in the centre of the frame is {ONEW}, standing on {STAGE}, lit by one single wide pale yellow circle of light that fills most of the frame behind him, with {NOTE3} rising from him toward the upper right corner. {FIG} {RES} {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 54. back on stage with SHINee again / did not come back smaller ----------
add(54, "8:50", f"""A plain scene on a WARM CREAM background. {ROW(FOUR)} Their four jackets are, from left to right: WARM OCHRE, CORAL RED, OLIVE GREEN, DEEP INDIGO. {STAGE} runs the width of the frame beneath their feet. {FIG} {RES} {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 55. have to be careful / tidier than the facts / SM villain ----------
add(55, "9:00", f"""A plain scene on a CHOCOLATE BROWN background with no people in it at all. Standing alone in the centre of the frame is {QMARK}. {SPARSE} {FB("chocolate brown")} {NOWORDS}""")

# ---------- 56. evidence does not support / SM statement, good health long time ----------
add(56, "9:10", f"""A plain scene on a WARM GREY background with no people in it at all. Standing alone in the centre of the frame is {SMBUILD}, drawn large, with {BUBBLE("completely blank inside, with no writing of any kind")} floating above it. {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 57. did not force him back early / let it take as long as it took ----------
add(57, "9:20", f"""A plain diagram on a WARM GREY background with no people in it at all. {CAL}, with exactly one single cell near the bottom right filled solid WARM CREAM, and every other cell empty, and the row containing it set noticeably further from the row above than the other rows are from each other. {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 58. do not know details of health / should not guess ----------
add(58, "9:30", f"""A plain scene on a SAND BEIGE background with no people in it at all. Standing alone in the centre of the frame is {QMARK}, drawn small and faint-looking, well off to one side, with the whole rest of the frame completely empty. {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 59. not every idol could take this route / 15 years, group strong, fandom waits ----------
add(59, "9:40", f"""A plain diagram on a DUSTY LAVENDER background with no people in it at all. {RANKROW(15, 15)} {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 60. newer idol gets none of that / longest way back only available if allowed ----------
add(60, "9:50", f"""A plain scene on a WARM CREAM background with no named cast in it at all. One small plain WARM GREY figure stands alone in the centre of the frame, well apart from {DOOR}, drawn small off to one side, with a wide empty gap between the figure and it. {FIG} {NOCAST} {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 61. bigger than one member / K-pop built return ritual around proof ----------
add(61, "10:00", f"""A plain scene on a CHOCOLATE BROWN background with no people in it at all. Standing alone in the centre of the frame is {SMBUILD}, drawn large. {SPARSE} {FB("chocolate brown")} {NOWORDS}""")

# ---------- 62. come back fast whole, show nothing wrong / showed another option ----------
add(62, "10:10", f"""A plain still-life on a PALE STONE background with no people in it at all, split into two halves by one thin straight vertical black line down the exact centre of the frame. In the LEFT half stands {SMBUILD}, small. In the RIGHT half stands {DOOR}, a similar size, standing open. {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 63. step away, let group stand, come back through door you chose ----------
add(63, "10:20", f"""A plain scene on a SAND BEIGE background with no people in it at all. Standing alone in the centre of the frame is {DOOR}, drawn large, standing open, with one single thin straight black path leading from its base toward the bottom edge of the frame. {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 64. should not only belong to veterans / June 2023 looked like worst timing ----------
add(64, "10:30", f"""A plain diagram on a WARM GREY background with no people in it at all. {CAL}, with exactly fourteen cells, two full rows, filled solid WARM CREAM, and every other cell empty. {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 65. not long because lost, long because rebuilding ----------
add(65, "10:40", f"""A plain still-life on a DUSTY LAVENDER background with no people in it at all, split into two halves by one thin straight vertical black line down the exact centre of the frame. In the LEFT half stands {DOOR}, small, standing shut with one single thin straight black crack line down its middle. In the RIGHT half stands {DOOR}, a similar size, standing open. {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 66. did not come back to prove / came back because ready ----------
add(66, "10:50", f"""A plain scene on a WARM CREAM background. Standing alone in the centre of the frame is {ONEW}, standing on {STAGE}, which runs the width of the frame beneath his feet, both sleeves raised in a simple open waving pose. {FIG} {RES} {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 67. thanks for watching / sign-off ----------
add(67, "11:00", f"""A plain scene on a PALE STONE background with no named cast in it at all. Standing alone in the centre of the frame is one small plain WARM GREY figure, facing the viewer with both sleeves raised in a simple open waving pose. {FIG} {NOCAST} {SPARSE} {FB("pale stone")} {NOWORDS}""")
