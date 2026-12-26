# -*- coding: utf-8 -*-
# 67 fixed-grid scenes, one per 10s window (docs/fixed-grid-mode.md).
# Frame N starts at (N-1)*10s; the filename stems come from the chunker.
from clauses import *

S = []
def add(n, t, body): S.append((n, t, " ".join(body.split())))

TWO = "count them carefully, two figures, not one and not three."
THREE = "count them carefully, three figures, not two and not four."
FOUR = "count them carefully, four figures, not three and not five."
FIVE = "count them carefully, five figures, not four and not six."

# ---------- 1. BTS survives every solo era because they made leaving safe ----------
add(1, "0:00", f"""A plain scene on a WARM CREAM background with no people in it at all. Standing alone in the centre of the frame is {HOME}. {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 2. every time members split up they were saving it, not drifting away ----------
add(2, "0:10", f"""A plain scene on a SAND BEIGE background with no named cast in it at all. {SEVENROW("All seven figures wear plain SAND BEIGE jackets.")} {FIG} {NOCAST()} {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 3. the solo eras were never the threat; sounds simple, why do other groups fail ----------
add(3, "0:20", f"""A plain scene on a PALE STONE background with no people in it at all. Standing alone in the centre of the frame is {QMARK}. {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 4. why did BTS almost end it at the peak / welcome to Kpop All Day (span) ----------
add(4, "0:30", f"""A plain scene on an OATMEAL background with no people in it at all. Standing alone in the centre of the frame is one single large solid CHARCOAL GRAPHITE GREY mountain-peak triangle shape with a plain wobbly black outline and no detail inside it. {SPARSE} {FB("oatmeal")} {NOWORDS}""")

# ---------- 5. (intro span continues) four reasons, counting down ----------
add(5, "0:40", f"""A plain scene on a WARM GREY background with no people in it at all. One small plain WARM CREAM figure stands alone in the centre of the frame, {BUBBLE("completely blank inside, with no writing of any kind")} floating above it. {FIG} {NOCAST()} {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 6. starting with the one everybody believes, ending with the one nobody talks about ----------
add(6, "0:50", f"""A plain diagram on a PALE STONE background with no people in it at all. In a single horizontal row stand exactly FOUR small identical WARM CREAM rectangles side by side, all the same size, evenly spaced. {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 7. remember 2018, it changes how you see reason one ----------
add(7, "1:00", f"""A plain scene on a CHOCOLATE BROWN background with no people in it at all. Standing alone in the centre of the frame is {CONTRACT}. {SPARSE} {FB("chocolate brown")} {NOWORDS}""")

# ---------- 8. the night everybody thought it was over ----------
add(8, "1:10", f"""A dim plain scene on a WARM GREY background with no people in it at all. {TABLE.replace("resting at the bottom of the frame", "resting empty at the bottom of the frame")}, with no figures seated at it. {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 9. June 14 2022, seven members around a dinner table, anniversary ----------
add(9, "1:20", f"""A plain scene on a WARM CREAM background. {SEVENROW("All seven figures wear plain SAND BEIGE jackets.")} {TABLE} runs along the bottom of the frame beneath their feet. {FIG} {NOCAST()} {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 10. then RM says it: the idol system never let them grow ----------
add(10, "1:30", f"""A plain scene on a SAND BEIGE background. {RM} stands alone in the centre of the frame. {FIG} {RES()} {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 11. hiatus everywhere; HYBE stock dropped 25 percent, a billion gone ----------
add(11, "1:40", f"""A plain diagram on a PALE STONE background with no people in it at all. {CHART} stands in the centre of the frame, made of exactly FOUR bars in a descending row from tall on the left to very short on the right, the shortest bar on the far right. {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 12. nobody could agree what happened; HYBE rushed a statement ----------
add(12, "1:50", f"""A plain scene on an OATMEAL background with no people in it at all. Standing alone in the centre of the frame is {BUBBLE("completely blank inside, with no writing of any kind")}. {SPARSE} {FB("oatmeal")} {NOWORDS}""")

# ---------- 13. members only exploring solo projects; Jungkook went live ----------
add(13, "2:00", f"""A plain scene on a PALE STONE background. {JUNGKOOK} stands alone in the centre of the frame. {FIG} {RES()} {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 14. break, breakup, or business as usual? nobody knew ----------
add(14, "2:10", f"""A plain scene on a WARM GREY background with no people in it at all. {QMARK} stands alone in the centre of the frame. {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 15. fans and investors didn't know, maybe the members didn't either ----------
add(15, "2:20", f"""A plain scene on a PALE STONE background with no named cast in it at all. {SEVENROW("All seven figures wear plain WARM GREY jackets, each one slightly turned away from the next, facing a different direction.")} {FIG} {NOCAST()} {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 16. what we know: seven solo careers, military service, years apart, then the tour ----------
add(16, "2:30", f"""A plain scene on a CHOCOLATE BROWN background with no people in it at all. Standing alone in the centre of the frame is one single flat CHARCOAL GRAPHITE GREY arrow shape, drawn as a straight horizontal line ending in a simple triangular arrowhead pointing toward the right edge of the frame. {SPARSE} {FB("chocolate brown")} {NOWORDS}""")

# ---------- 17. from a dinner that wiped out a billion to that; reason four is the money ----------
add(17, "2:40", f"""A plain diagram on a SAND BEIGE background with no people in it at all. Standing alone in the centre of the frame is one single large solid CHARCOAL GRAPHITE GREY coin shape, a plain flat circle with a thin black ring drawn just inside its outer edge, with no numbers and no symbol on its face. {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 18. HYBE needed BTS badly, about two-thirds of its revenue ----------
add(18, "2:50", f"""A plain diagram on a PALE STONE background with no people in it at all. {CHART} stands in the centre of the frame, made of exactly THREE bars side by side: the LEFT two bars are tall and the same height as each other, the RIGHT bar is clearly shorter than the other two. {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 19. so that settles it, money kept them together? not even close ----------
add(19, "3:00", f"""A plain scene on a CHOCOLATE BROWN background with no people in it at all. Standing alone in the centre of the frame is one large solid WARM CREAM X shape, two thick straight crossing lines with wobbly black outlines. {SPARSE} {FB("chocolate brown")} {NOWORDS}""")

# ---------- 20. money explains HYBE, not why seven guys who could go solo stayed ----------
add(20, "3:10", f"""A plain scene on a WARM CREAM background. {SEVENROW("All seven figures wear plain SAND BEIGE jackets and stand close together with almost no gap between them, closer together than an ordinary row.")} {FIG} {NOCAST()} {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 21. the seven-year curse: groups falling apart at contract expiry ----------
add(21, "3:20", f"""A plain scene on an OATMEAL background with no people in it at all. Standing alone in the centre of the frame is {CAGE}, drawn cracked: one short jagged break line running across two of its vertical bars. {SPARSE} {FB("oatmeal")} {NOWORDS}""")

# ---------- 22. a lot of those groups made money too; did it save them? no ----------
add(22, "3:30", f"""A plain scene on a PALE STONE background with no people in it at all. Standing alone in the centre of the frame is one large solid CHARCOAL GRAPHITE GREY coin shape with one short jagged crack line running straight across its middle. {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 23. bottom line money / so what was? reason three is the release valve ----------
add(23, "3:40", f"""A plain scene on a SAND BEIGE background with no people in it at all. Standing alone in the centre of the frame is {VALVE}. {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 24. back to the dinner, RM complaining about the schedule ----------
add(24, "3:50", f"""A plain scene on a WARM GREY background. {RM} stands alone in the centre of the frame, {TABLE} along the bottom edge beneath him. {FIG} {RES()} {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 25. release, promote, tour, repeat - the machine grinding them down ----------
add(25, "4:00", f"""A plain diagram on a PALE STONE background with no people in it at all. Standing alone in the centre of the frame is one single flat CHARCOAL GRAPHITE GREY circle made of a thick ring with wobbly black outlines and one small gap cut into the ring, drawn to look like a loop or cycle shape, with no arrows and no detail inside it. {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 26. BTS did the terrifying thing: let everybody leave, on purpose ----------
add(26, "4:10", f"""A plain scene on a WARM CREAM background with no named cast in it at all. {ROW("Three small plain SAND BEIGE figures stand on the ground line, each with one sleeve raised and pointing toward a different edge of the frame - the first toward the left edge, the second straight up, the third toward the right edge. " + THREE)} {FIG} {NOCAST()} {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 27. the leave-to-stay rule: step out of the schedule, not the group ----------
add(27, "4:20", f"""A plain scene on an OATMEAL background with no people in it at all. Standing alone in the centre of the frame is {HOME}. {SPARSE} {FB("oatmeal")} {NOWORDS}""")

# ---------- 28. sounds smart, but how dangerous is it actually ----------
add(28, "4:30", f"""A plain scene on a WARM GREY background with no people in it at all. Standing alone in the centre of the frame is {QMARK}. {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 29. best case: every member grows, finds their sound, brings it back ----------
add(29, "4:40", f"""A plain scene on a WARM CREAM background with no named cast in it at all. {ROW("Three small plain SAND BEIGE figures stand on the ground line, spread apart with wider gaps than an ordinary row, each facing slightly outward away from the centre. " + THREE)} {FIG} {NOCAST()} {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 30. worst case: one solo career gets so big the group looks optional ----------
add(30, "4:50", f"""A plain scene on a CHOCOLATE BROWN background. {JUNGKOOK}, drawn larger and closer to the viewer than usual, filling more of the frame than a single figure normally would. {FIG} {RES()} {SPARSE} {FB("chocolate brown")} {NOWORDS}""")

# ---------- 31. that's how groups die, one member outgrows the name, no reunion ----------
add(31, "5:00", f"""A plain scene on a WARM GREY background with no people in it at all. Standing alone in the centre of the frame is {HOME.replace("standing open and no windows", "no windows")}. The doorway is drawn standing completely SHUT, with no gap, no opening and no dark interior visible in it at all. {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 32. did BTS hit the worst case? Jungkook's "Seven" hit number one ----------
add(32, "5:10", f"""A plain scene on a SAND BEIGE background with no people in it at all. Standing alone in the centre of the frame is one single large solid CHARCOAL GRAPHITE GREY trophy cup, drawn as a simple flat rounded bowl on a short stem and a square base, with wobbly black outlines and no detail on it at all. {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 33. Suga toured solo, so did Jin, real massive careers ----------
add(33, "5:20", f"""A plain scene on a PALE STONE background. On the LEFT stands {SUGA}. On the RIGHT stands {JIN}. A clear gap separates them, with no other figures between them. {FIG} {RES()} {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 34. why didn't the group become optional? J-Hope went to Suga for advice ----------
add(34, "5:30", f"""A plain scene on an OATMEAL background. On the LEFT stands {HOPE}, one sleeve raised and pointing toward the right, at {SUGA}, who stands still with both sleeves straight down. A clear gap separates them. {FIG} {RES()} {SPARSE} {FB("oatmeal")} {NOWORDS}""")

# ---------- 35. Jin said performing without his members felt strange; running everything through each other ----------
add(35, "5:40", f"""A plain scene on a WARM CREAM background. {JIN} stands alone in the centre of the frame, {TABLE} along the bottom edge beneath him, empty, with no other figures seated at it. {FIG} {RES()} {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 36. solo careers weren't exits; seven rooms in the same house / the valve has a problem ----------
add(36, "5:50", f"""A plain scene on a SAND BEIGE background with no people in it at all. Standing alone in the centre of the frame is a wide flat WARM CREAM house shape with a triangular roof, divided along its body into exactly SEVEN narrow equal sections by thin vertical black lines, each section holding one small plain rectangular doorway, with wobbly black outlines throughout. {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 37. letting pressure out is easy, getting back in the room is hard / reason two: the return ticket ----------
add(37, "6:00", f"""A plain scene on a PALE STONE background with no people in it at all. Standing alone in the centre of the frame is {TICKET}. {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 38. "someday" turns into never ----------
add(38, "6:10", f"""A plain scene on a PALE STONE background with no people in it at all. Standing alone in the centre of the frame is {BUBBLE("completely blank inside, with no writing of any kind")}. {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 39. BTS had a date, not a someday; military service and the countdown home ----------
add(39, "6:20", f"""A plain scene on a WARM CREAM background with no people in it at all. Standing alone in the centre of the frame is one large plain CHARCOAL GRAPHITE GREY calendar block drawn as a simple flat rectangle with wobbly black outlines, divided by thin black lines into seven columns and five rows of small empty cells, with no numbers and no writing in any cell, with one single small WARM CREAM circle marking one cell near the bottom right corner. {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 40. September 2023, two already in uniform, all seven renewed ----------
add(40, "6:30", f"""A plain scene on a SAND BEIGE background with no people in it at all. Standing alone in the centre of the frame is {CONTRACT}, drawn larger than usual, filling most of the frame. {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 41. they booked the reunion before they finished leaving ----------
add(41, "6:40", f"""A plain scene on an OATMEAL background with no people in it at all. Standing alone in the centre of the frame is {TICKET}. {SPARSE} {FB("oatmeal")} {NOWORDS}""")

# ---------- 42. June 2025 discharged, all seven live together again ----------
add(42, "6:50", f"""A plain scene on a WARM CREAM background. {SEVENROW("All seven figures wear plain SAND BEIGE jackets and stand close together with almost no gap between them.")} {FIG} {NOCAST()} {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 43. March 20 2026, Arirang, a folk song about love and separation ----------
add(43, "7:00", f"""A plain scene on a PALE STONE background with no people in it at all. Standing alone in the centre of the frame is one single large solid CHARCOAL GRAPHITE GREY music note, one filled oval with one short straight stem. {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 44. named the comeback after separation; do you think that's an accident? then the tour ----------
add(44, "7:10", f"""A plain scene on a CHOCOLATE BROWN background with no people in it at all. Standing alone in the centre of the frame is one single flat WARM CREAM circle with wobbly black outlines and one small plain circular hole at its exact centre, drawn as a simple flat record with no grooves, no rings, no texture and no writing on it anywhere. {SPARSE} {FB("chocolate brown")} {NOWORDS}""")

# ---------- 45. eighty shows, 34 cities, 23 countries, largest world tour by a Korean act ----------
add(45, "7:20", f"""A plain scene on a WARM GREY background with no people in it at all. Standing alone in the centre of the frame is {STAGE}, drawn larger than usual, filling most of the frame. {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 46. the question nobody asks: why were they so sure ----------
add(46, "7:30", f"""A plain scene on a SAND BEIGE background with no people in it at all. Standing alone in the centre of the frame is {QMARK}. {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 47. scattered across the world / reason one is the vote ----------
add(47, "7:40", f"""A plain scene on a WARM CREAM background with no named cast in it at all. {SEVENROW("All seven figures wear plain SAND BEIGE jackets, each one spread far apart from the next with visibly wide gaps between them, much wider than an ordinary row.")} {FIG} {NOCAST()} {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 48. how a contract works: a business deal, sit down, do the math ----------
add(48, "7:50", f"""A plain diagram on a SAND BEIGE background with no people in it at all. Standing alone in the centre of the frame is {CONTRACT}. {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 49. nothing emotional about it / 2018, BTS exploding with global awards ----------
add(49, "8:00", f"""A plain scene on a PALE STONE background with no people in it at all. Standing alone in the centre of the frame is one large solid CHARCOAL GRAPHITE GREY trophy cup, drawn as a simple flat rounded bowl on a short stem and a square base, with wobbly black outlines and no detail on it at all, drawn larger than usual, filling most of the frame. {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 50. American TV, biggest numbers, and that was the exact year they almost quit ----------
add(50, "8:10", f"""A plain scene on an OATMEAL background with no people in it at all. Standing alone in the centre of the frame is one large solid CHARCOAL GRAPHITE GREY mountain-peak triangle shape with a plain wobbly black outline, with one short jagged crack line running straight through its peak. {SPARSE} {FB("oatmeal")} {NOWORDS}""")

# ---------- 51. MAMA awards, Jin said it on stage, struggling, talked about disbanding ----------
add(51, "8:20", f"""A plain scene on a WARM GREY background. {JIN} stands alone in the centre of the frame, {BUBBLE("completely blank inside, with no writing of any kind")} floating above him. {FIG} {RES()} {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 52. happened at the peak, not after a flop or scandal, the very top ----------
add(52, "8:30", f"""A plain scene on an OATMEAL background with no people in it at all. Standing alone in the centre of the frame is one large solid CHARCOAL GRAPHITE GREY mountain-peak triangle shape with a plain wobbly black outline and no detail inside it, drawn large, filling most of the frame. {SPARSE} {FB("oatmeal")} {NOWORDS}""")

# ---------- 53. October 2018, before contracts ran out, they renewed early ----------
add(53, "8:40", f"""A plain scene on a SAND BEIGE background with no people in it at all. Standing alone in the centre of the frame is {VOTE}. {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 54. they knew what walking away looked like, and signed anyway. that's a vote ----------
add(54, "8:50", f"""A plain scene on a WARM CREAM background with no named cast in it at all. {SEVENROW("All seven figures wear plain SAND BEIGE jackets, each one with its single sleeve raised toward the centre of the row, pointing inward toward each other.")} {FIG} {NOCAST()} {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 55. 2023 they voted again, from military bases and solo tours ----------
add(55, "9:00", f"""A plain scene on a PALE STONE background with no people in it at all. {VOTE} stands on the LEFT of the frame and {TICKET} stands on the RIGHT of the frame, a clear gap between them. {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 56. why the ticket worked and the valve didn't blow it apart ----------
add(56, "9:10", f"""A plain scene on an OATMEAL background with no people in it at all. {VALVE} stands on the LEFT of the frame and {TICKET} stands on the RIGHT of the frame, a clear gap between them. {SPARSE} {FB("oatmeal")} {NOWORDS}""")

# ---------- 57. BTS had already faced the end together and chose not to take it ----------
add(57, "9:20", f"""A plain scene on a WARM CREAM background. {SEVENROW("All seven figures wear plain SAND BEIGE jackets and stand close together with almost no gap between them, closer together than an ordinary row.")} {VOTE} stands on the ground line in front of the row, small, at their feet. {FIG} {NOCAST()} {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 58. chosen each other twice, publicly and in writing ----------
add(58, "9:30", f"""A plain scene on a SAND BEIGE background with no people in it at all. Standing alone in the centre of the frame is {VOTE}, with one single large solid WARM CREAM heart shape resting on top of it, small, with a plain wobbly black outline. {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 59. not a fairy tale; HYBE had every reason to make the reunion happen ----------
add(59, "9:40", f"""A plain diagram on a PALE STONE background with no people in it at all. {CHART} stands in the centre of the frame, made of exactly THREE bars side by side, all three the same tall height. {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 60. not pure friendship, money involved / what happens when the tour ends ----------
add(60, "9:50", f"""A plain scene on a CHOCOLATE BROWN background with no people in it at all. Standing alone in the centre of the frame is {QMARK}. {SPARSE} {FB("chocolate brown")} {NOWORDS}""")

# ---------- 61. another solo era, another vote? honestly nobody knows ----------
add(61, "10:00", f"""A plain scene on a WARM GREY background with no people in it at all. Standing alone in the centre of the frame is {QMARK}. {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 62. maybe that's the answer: they built a way to keep solving it ----------
add(62, "10:10", f"""A plain scene on a CHOCOLATE BROWN background with no people in it at all. Standing alone in the centre of the frame is {HOME}. {SPARSE} {FB("chocolate brown")} {NOWORDS}""")

# ---------- 63. K-pop treats solo work as a warning sign: a crack, the beginning of the end. groups built like cages ----------
add(63, "10:20", f"""A plain scene on a WARM CREAM background with no people in it at all. Standing alone in the centre of the frame is {CAGE}. {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 64. BTS flipped that: they didn't build a cage, they built a home ----------
add(64, "10:30", f"""A plain scene on a SAND BEIGE background with no people in it at all. {CAGE} stands on the LEFT of the frame and {HOME} stands on the RIGHT of the frame, a clear gap between them. {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 65. somewhere you can leave and know it will still be there when you return ----------
add(65, "10:40", f"""A plain scene on a WARM CREAM background with no named cast in it at all. {ROW("One small plain SAND BEIGE figure stands on the ground line, walking toward the left edge of the frame, away from " + HOME + ", which stands on the right of the frame.")} {FIG} {NOCAST()} {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 66. bottom line: not the money, not the contract; made leaving safe / back to the dinner, heard a goodbye ----------
add(66, "10:50", f"""A dim plain scene on a WARM GREY background. {SEVENROW("All seven figures wear plain SAND BEIGE jackets.")} {TABLE} runs along the bottom of the frame beneath their feet. {FIG} {NOCAST()} {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 67. it was never a goodbye; "see you later" with a date attached ----------
add(67, "11:00", f"""A plain scene on a WARM CREAM background with no people in it at all. {HOME} stands in the centre of the frame, {TICKET} resting small at the base of its open doorway. {SPARSE} {FB("warm cream")} {NOWORDS}""")
