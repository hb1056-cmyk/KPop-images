# -*- coding: utf-8 -*-
# 70 fixed-grid scenes, one per 10s window (docs/fixed-grid-mode.md).
# Frame N starts at (N-1)*10s.
#
# Timestamps are DERIVED, not typed - mmss() computes the label and
# gen_scenes.py asserts it against the stems in 03-chunks.json.
#
# THE DEVICE, INHERITED DELIBERATELY. This video draws the same two objects as
# shinee-two-addresses: the SOLO ADDRESS (a plain upright doorway, no threshold,
# colour swappable - it changes hands) and the GROUP ADDRESS (warm cream, with a
# threshold slab, byte-identical in every scene that draws it). The standing
# rule is that if the same object appears in two videos it has to be the same
# object, and these are the same two contracts. clauses.py is inherited verbatim
# from that project for the same reason.
#
# WHAT THIS VIDEO ADDS: the CONTRACT itself as a drawn object. ONEDOC is the
# single sheet that covered both careers for sixteen years; SPLITDOC is that
# sheet cut in two. The cut is the whole argument, so it gets its own object
# rather than being implied by the doorways.
#
# THE GROUP DOOR NEVER CRACKS IN THIS VIDEO. CRACKEDGROUP is defined because
# gen_scenes.py's invariant audit requires the constant to exist, and is then
# used nowhere: the point of the script is that the thing that cracked was
# always the solo address. Every crack in these 70 scenes is on a solo door or
# on the contract.
from clauses import *

S = []
def mmss(n):
    s = (n - 1) * 10
    return f"{s // 60}:{s % 60:02d}"
def add(n, body): S.append((n, mmss(n), " ".join(body.split())))

# ---- required by gen_scenes.py's group-door invariant audit ----
CRACKEDGROUP = ("one single flat upright doorway, a plain WARM CREAM frame around an open gap, with "
                "one plain flat WARM CREAM threshold slab lying across its base, drawn with wobbly "
                "black outlines, with one single jagged black crack running down through the frame "
                "and across the threshold")
WHOLEGROUP = ("one single flat upright doorway, a plain WARM CREAM frame around an open gap, with one "
              "plain flat WARM CREAM threshold slab lying across its base, drawn with wobbly black "
              "outlines and no crack anywhere on it")

# ---- one-off objects, local to this doc ----
ONEDOC = ("one single large upright rectangular sheet of CHARCOAL GRAPHITE GREY paper with wobbly "
          "black outlines, its surface covered in short horizontal darker grey ruled lines standing "
          "in for text, with no readable writing on it anywhere")
CRACKEDDOC = ("one single large upright rectangular sheet of CHARCOAL GRAPHITE GREY paper with wobbly "
              "black outlines, its surface covered in short horizontal darker grey ruled lines "
              "standing in for text and no readable writing anywhere, with one single jagged black "
              "crack running down through it from top to bottom")
SPLITDOC = ("two upright rectangular half-sheets of CHARCOAL GRAPHITE GREY paper of the same size "
            "standing side by side with a clear straight gap of background between them, each with "
            "wobbly black outlines and short horizontal darker grey ruled lines standing in for "
            "text, and no readable writing on either of them")
CREDIT = ("one small plain flat rectangular card filled solid WARM CREAM with wobbly black outlines "
          "and nothing drawn on it")
SPLITLINE = ("THE DIVIDED FRAME: one single straight vertical black line runs from the top edge to "
             "the bottom edge, dividing the frame into two equal halves, with one simple object "
             "standing in each half and nothing else anywhere.")
EMPTYCAL = ("a large plain CHARCOAL GRAPHITE GREY calendar block drawn as a simple flat rectangle "
            "with wobbly black outlines, divided by thin black lines into seven columns and five "
            "rows of small empty cells, with every single cell left completely empty and no numbers "
            "and no writing anywhere on it")
MARKEDCAL = ("a large plain CHARCOAL GRAPHITE GREY calendar block drawn as a simple flat rectangle "
             "with wobbly black outlines, divided by thin black lines into seven columns and five "
             "rows of small empty cells, with no numbers and no writing in any cell, and ONE single "
             "cell filled solid WARM CREAM")
CRACKEDCAL = ("a large plain CHARCOAL GRAPHITE GREY calendar block drawn as a simple flat rectangle "
              "with wobbly black outlines, divided by thin black lines into seven columns and five "
              "rows of small empty cells with no numbers and no writing anywhere on it, with one "
              "single jagged black crack running down across the whole block from top to bottom")
TENANTS = ("three small plain figures standing in a single even row inside the building's outline, "
           "all the same height, all facing the viewer")

def CRACKEDSOLO(colour):
    return (f"one single flat upright doorway with a plain {colour} frame around an open gap and NO "
            f"threshold slab at its base, drawn with wobbly black outlines, with one single jagged "
            f"black crack running down through the frame from top to bottom")

def DISCROW(word):
    return (f"{word} flat WARM CREAM circles of the same size lying side by side in a single even "
            f"row, each with wobbly black outlines and one small plain circular hole at its exact "
            f"centre, drawn as simple flat records with no grooves, no rings and no writing on them")

# ---------- 1. the answer up front: he left the company, not the group ----------
add(1, f"""A plain scene on an OATMEAL background. {BUILDING} stands hard against the left edge of the frame. Standing apart from it on the right of the frame, with a wide clear gap of background between them, is {GROUPDOOR}. {GD_FIXED} Standing in the centre of the frame between the two is {TAEMIN}. {FIG} {RES()} {SPARSE} {FB("oatmeal")} {NOWORDS}""")

# ---------- 2. those had been the same thing ----------
add(2, f"""A plain diagram on a WARM GREY background with no people in it at all. Standing alone in the centre of the frame is {CRACKEDDOC}. There is nothing else anywhere in the frame. {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 3. it looks like paperwork ----------
add(3, f"""A plain diagram on a SAND BEIGE background with no people in it at all. Standing alone in the centre of the frame is {SPLITDOC}. {COUNTED("two", "half-sheets")} {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 4. a record he had a real hand in making ----------
add(4, f"""A plain scene on a SOFT KHAKI background with no people in it at all. {DISC} lies in the centre of the frame. Lying on the background beside it, with a clear gap between them, is {CREDIT}. {SPARSE} {FB("soft khaki")} {NOWORDS}""")

# ---------- 5. less than two years later that company was gone ----------
add(5, f"""A plain diagram on a DUSTY LAVENDER background with no people in it at all. Standing alone in the centre of the frame is {CRACKEDSOLO("SAND BEIGE")}. {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 6. branded intro window - generic, no named cast ----------
add(6, f"""A plain diagram on an OATMEAL background with no people in it at all. Standing alone in the centre of the frame is {GROUPDOOR}. {GD_FIXED} There is nothing else anywhere in the frame at all. {SPARSE} {FB("oatmeal")} {NOWORDS}""")

# ---------- 7. debuted in 2008, aged fourteen ----------
add(7, f"""A plain scene on a WARM GREY background with no named cast in it at all. Standing in the centre of the frame is {GROUPDOOR}. {GD_FIXED} Four small plain figures stand in a single even row in front of its threshold, all the same height, all facing the viewer. {COUNTED("four", "figures")} {FIG} {NOCAST()} {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 8. one Taemin, one company ----------
add(8, f"""A plain scene on a SAND BEIGE background with no named cast in it at all. Standing alone in the centre of the frame is {BUILDING}. Drawn inside its outline are {TENANTS}. {COUNTED("three", "figures")} {FIG} {NOCAST()} {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 9. one career, one roof / 2014, the first solo record ----------
add(9, f"""A plain diagram on a PALE STONE background with no people in it at all. {BUILDING} stands toward the left side of the frame. Lying on the right of the frame, with a clear gap of background between them, is {DISC}. {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 10. the solo work grows a shape of its own ----------
add(10, f"""A plain diagram on a SOFT KHAKI background with no people in it at all. Lying across the centre of the frame are {DISCROW("three")}. {COUNTED("three", "records")} {SPARSE} {FB("soft khaki")} {NOWORDS}""")

# ---------- 11. a decade of records, a reputation of his own ----------
add(11, f"""A plain diagram on an OATMEAL background with no people in it at all. Lying across the centre of the frame are {DISCROW("five")}. {COUNTED("five", "records")} {SPARSE} {FB("oatmeal")} {NOWORDS}""")

# ---------- 12. people came to it for him ----------
add(12, f"""A plain scene on a WARM GREY background. Running along the bottom of the frame is {STAGE}. Standing alone on top of it is {TAEMIN}. {FIG} {RES()} {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 13. two careers running side by side ----------
add(13, f"""A plain scene on a SAND BEIGE background. Standing in the centre of the frame is {TAEMIN}. On his left stands {GROUPDOOR}. {GD_FIXED} On his right stands {SOLODOOR("SOFT KHAKI")}. {FIG} {RES()} {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 14. but still only one contract ----------
add(14, f"""A plain diagram on an OATMEAL background with no people in it at all. Standing alone in the centre of the frame, drawn noticeably larger than usual so that it fills most of the frame, is {ONEDOC}. {SPARSE} {FB("oatmeal")} {NOWORDS}""")

# ---------- 15. March 2024, the contract ends ----------
add(15, f"""A plain diagram on a DUSTY LAVENDER background with no people in it at all. Standing alone in the centre of the frame is {MARKEDCAL}. {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 16. the company keeps the group, the solo career goes ----------
add(16, f"""A plain diagram on a WARM GREY background with no people in it at all. {BUILDING} stands toward the left side of the frame, and drawn directly inside its outline is {GROUPDOOR}. {GD_FIXED} Standing apart from the building on the right of the frame, with a wide clear gap of background between them, is {SOLODOOR("SAND BEIGE")}. {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 17. read it twice: the group stays ----------
add(17, f"""A plain diagram on a SAND BEIGE background with no people in it at all. Standing alone in the centre of the frame is {GROUPDOOR}. {GD_FIXED} There is nothing else anywhere in the frame at all. {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 18. one contract cut down the middle ----------
add(18, f"""A plain diagram on an OATMEAL background with no people in it at all. Standing alone in the centre of the frame is {SPLITDOC}. {COUNTED("two", "half-sheets")} {SPARSE} {FB("oatmeal")} {NOWORDS}""")

# ---------- 19. April 2024, the solo half leaves ----------
add(19, f"""A plain diagram on a WARM GREY background with no people in it at all. {BUILDING} stands hard against the left edge of the frame. Lying on the background and pointing away from it toward the right edge of the frame is {ARROW}. Standing at the right edge of the frame is {SOLODOOR("SAND BEIGE")}. {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 20. changed companies without changing groups ----------
add(20, f"""A plain scene on a DUSTY LAVENDER background. Standing in the centre of the frame is {GROUPDOOR}. {GD_FIXED} Standing on its threshold, facing the viewer, is {TAEMIN}. Standing apart on the right of the frame, with a clear gap of background between them, is {SOLODOOR("SAND BEIGE")}. {FIG} {RES()} {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 21. the interview ----------
add(21, f"""A plain scene on a SOFT KHAKI background. Standing on the left of the frame is {TAEMIN}. Floating on the right of the frame beside him is {BUBBLE("with nothing drawn inside it at all")}. {FIG} {RES()} {SPARSE} {FB("soft khaki")} {NOWORDS}""")

# ---------- 22. every artist says a version of that ----------
add(22, f"""A plain scene on an OATMEAL background with no named cast in it at all. Three small plain figures stand in a single even row across the centre of the frame, all the same height, all facing the viewer, and above each one floats one small plain WARM CREAM speech bubble with wobbly black outlines and a short pointed tail, with nothing drawn inside any of them. {COUNTED("three", "figures")} {FIG} {NOCAST()} {SPARSE} {FB("oatmeal")} {NOWORDS}""")

# ---------- 23. here is the evidence ----------
add(23, f"""A plain diagram on a WARM GREY background with no people in it at all. Lying alone in the centre of the frame is {DISC}. There is nothing else anywhere in the frame. {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 24. the first record under the new company ----------
add(24, f"""A plain diagram on a DUSTY LAVENDER background with no people in it at all. {SOLODOOR("SAND BEIGE")} stands on the left of the frame. Lying on the right of the frame, with a clear gap of background between them, is {DISC}. {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 25. he co-wrote two of its songs ----------
add(25, f"""A plain diagram on a SOFT KHAKI background with no people in it at all. {DISC} lies in the centre of the frame. Lying on the background beside it in a single even row, with clear gaps between them, are two small plain flat rectangular cards of the same size, each filled solid WARM CREAM with wobbly black outlines and nothing drawn on them. {COUNTED("two", "cards")} {SPARSE} {FB("soft khaki")} {NOWORDS}""")

# ---------- 26. ten years of solo records ----------
add(26, f"""A plain diagram on a WARM GREY background with no people in it at all. Lying across the centre of the frame are {DISCROW("five")}, and lying on the background below the row, apart from it, is {CREDIT}. {COUNTED("five", "records")} {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 27. the credit arrived four months after the move ----------
add(27, f"""A plain diagram on an OATMEAL background with no people in it at all. {SOLODOOR("SAND BEIGE")} stands on the left of the frame. Lying on the background and pointing away from it toward the right edge of the frame is {ARROW}. Lying at the right edge of the frame is {DISC}. {SPARSE} {FB("oatmeal")} {NOWORDS}""")

# ---------- 28. a writing credit, in year eleven ----------
add(28, f"""A plain diagram on a DUSTY LAVENDER background with no people in it at all. Lying in the centre of the frame is {DISC}, and lying directly on top of it is {CREDIT}. {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 29. why could he ask in 2024 ----------
add(29, f"""A plain scene on a SOFT KHAKI background. Standing alone in the centre of the frame is {TAEMIN}. There is nothing else anywhere in the frame. {FIG} {RES()} {SPARSE} {FB("soft khaki")} {NOWORDS}""")

# ---------- 30. a decade of releases behind him ----------
add(30, f"""A plain scene on a WARM GREY background. Standing on the left of the frame is {TAEMIN}. Lying across the right of the frame, with a clear gap of background between him and them, are {DISCROW("three")}. {COUNTED("three", "records")} {FIG} {RES()} {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 31. a company controls a great deal ----------
add(31, f"""A plain diagram on a SAND BEIGE background with no people in it at all. {BUILDING} stands hard against the left edge of the frame. Standing in a single even row across the right of the frame are {DOORS("three", "soft khaki, warm grey and dusty lavender")}. {COUNTED("three", "doorways")} {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 32. the audience he walked in carrying ----------
add(32, f"""A plain scene on an OATMEAL background. Standing on the left of the frame is {TAEMIN}. {ROW("Standing on the right half of the frame only, facing him, are exactly FIVE small plain figures.")} {COUNTED("five", "small figures")} {FIG} {RES()} {SPARSE} {FB("oatmeal")} {NOWORDS}""")

# ---------- 33. the one thing an agency cannot manufacture ----------
add(33, f"""A plain scene on a DUSTY LAVENDER background with no named cast in it at all. {BUILDING} stands hard against the left edge of the frame. Standing on the right half of the frame only, with a wide clear gap of background between them and the building, are five small plain figures in a single even row, all the same height, all facing the viewer. {COUNTED("five", "figures")} {FIG} {NOCAST()} {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 34. success versus leverage ----------
add(34, f"""A plain scene on a SOFT KHAKI background. Standing in the centre of the frame is {TAEMIN}. On his left, hard against the left edge of the frame, stands {BUILDING}. On his right, lying on the background, is {DISC}. {FIG} {RES()} {SPARSE} {FB("soft khaki")} {NOWORDS}""")

# ---------- 35. he asked for a term and got it ----------
add(35, f"""A plain scene on an OATMEAL background. Standing on the left of the frame is {TAEMIN}. Lying on the background on the right of the frame, with a clear gap between them, is {CREDIT}. {FIG} {RES()} {SPARSE} {FB("oatmeal")} {NOWORDS}""")

# ---------- 36. February 2026, the second contract ends ----------
add(36, f"""A plain diagram on a WARM GREY background with no people in it at all. Standing alone in the centre of the frame is {CRACKEDSOLO("SAND BEIGE")}. {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 37. the statement gave no reason ----------
add(37, f"""A plain diagram on a SAND BEIGE background with no people in it at all. Standing alone in the centre of the frame is {DOC}. {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 38. reporting, and the company's dispute of it ----------
add(38, f"""A plain diagram on an OATMEAL background with no people in it at all. Two separate upright sheets of paper of the same size stand in the frame, one on the left and one on the right, with a wide clear gap of background between them and nothing else anywhere in the frame. Each sheet is {DOC}. {COUNTED("two", "sheets")} {SPARSE} {FB("oatmeal")} {NOWORDS}""")

# ---------- 39. one year and ten months ----------
add(39, f"""A plain diagram on a DUSTY LAVENDER background with no people in it at all. Standing alone in the centre of the frame is {MARKEDCAL}. {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 40. March 2026, a third address ----------
add(40, f"""A plain diagram on a SOFT KHAKI background with no people in it at all. Standing alone in the centre of the frame is {SOLODOOR("WARM GREY")}. There is nothing else anywhere in the frame at all. {SPARSE} {FB("soft khaki")} {NOWORDS}""")

# ---------- 41. it lasted under two years ----------
add(41, f"""A plain diagram on a SAND BEIGE background with no people in it at all. Standing in a single even row across the centre of the frame are two separate solo doorways of the same size, each a plain flat upright frame around an open gap with NO threshold slab and wobbly black outlines. The left frame is WARM GREY. The right frame is SOFT KHAKI with one single jagged black crack running down through it from top to bottom. {COUNTED("two", "doorways")} {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 42. it delivers you into another business relationship ----------
add(42, f"""A plain diagram on an OATMEAL background with no people in it at all. {SOLODOOR("SAND BEIGE")} stands on the left of the frame. Lying on the background and pointing away from it toward the right edge of the frame is {ARROW}. Standing at the right edge of the frame is {SOLODOOR("WARM GREY")}. {SPARSE} {FB("oatmeal")} {NOWORDS}""")

# ---------- 43. a different set of terms ----------
add(43, f"""A plain diagram on a WARM GREY background with no people in it at all. Standing alone in the centre of the frame is {DOC}. There is nothing else anywhere in the frame. {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 44. what did not happen: the group did not move ----------
add(44, f"""A plain diagram on a SAND BEIGE background with no people in it at all. Standing alone in the centre of the frame is {WHOLEGROUP}. {GD_FIXED} There is nothing else anywhere in the frame at all. {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 45. the group was never inside that contract ----------
add(45, f"""A plain diagram on an OATMEAL background with no people in it at all. {CRACKEDSOLO("SAND BEIGE")} stands hard against the left edge of the frame. Standing in the centre of the frame, with a wide clear gap of empty background between the two, is {WHOLEGROUP}. {GD_FIXED} {SPARSE} {FB("oatmeal")} {NOWORDS}""")

# ---------- 46. a line drawn two years earlier ----------
add(46, f"""A plain diagram on a WARM GREY background with no people in it at all. {SPLITLINE} In the left half stands {CRACKEDSOLO("SAND BEIGE")}. In the right half stands {WHOLEGROUP}. {GD_FIXED} {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 47. only half of it was ever at risk ----------
add(47, f"""A plain scene on a SAND BEIGE background. {SPLITLINE} In the left half stands {TAEMIN}. In the right half stands {GROUPDOOR}. {GD_FIXED} {FIG} {RES()} {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 48. the other version: no split, one contract ----------
add(48, f"""A plain diagram on a SOFT KHAKI background with no people in it at all. Standing alone in the centre of the frame, drawn noticeably larger than usual so that it fills most of the frame, is {ONEDOC}. Drawn inside its outline, each one small against it, are {GROUPDOOR} and {SOLODOOR("SAND BEIGE")}. {GD_FIXED} {SPARSE} {FB("soft khaki")} {NOWORDS}""")

# ---------- 49. the group's bookings inside the contract being fought over ----------
add(49, f"""A plain diagram on an OATMEAL background with no people in it at all. Standing alone in the centre of the frame, drawn noticeably larger than usual so that it fills most of the frame, is {CRACKEDDOC}. Drawn inside its outline, small against it, is {GROUPDOOR}. {GD_FIXED} {SPARSE} {FB("oatmeal")} {NOWORDS}""")

# ---------- 50. every schedule becomes a bargaining chip ----------
add(50, f"""A plain diagram on a DUSTY LAVENDER background with no people in it at all. Standing alone in the centre of the frame is {CRACKEDCAL}. {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 51. a calendar that stops getting filled ----------
add(51, f"""A plain diagram on a WARM GREY background with no people in it at all. Standing alone in the centre of the frame is {EMPTYCAL}. There is nothing else anywhere in the frame. {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 52. none of that happened, because of one sentence ----------
add(52, f"""A plain diagram on a SAND BEIGE background with no people in it at all. {BUILDING} stands toward the left side of the frame. Standing apart from it on the right of the frame, with a clear gap of background between them, is {DOC}. {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 53. the group made independent of the solo career's worst months ----------
add(53, f"""A plain scene on an OATMEAL background with no named cast in it at all. {CRACKEDSOLO("SAND BEIGE")} stands hard against the left edge of the frame. Standing in the centre of the frame, with a wide clear gap of background between them, is {GROUPDOOR}. {GD_FIXED} Four small plain figures stand in a single even row in front of its threshold, all the same height, all facing the viewer. {COUNTED("four", "figures")} {FIG} {NOCAST()} {SPARSE} {FB("oatmeal")} {NOWORDS}""")

# ---------- 54. the assumption: one agency, one roof ----------
add(54, f"""A plain diagram on a SOFT KHAKI background with no people in it at all. Standing alone in the centre of the frame, drawn noticeably larger than usual so that it fills most of the frame, is {BUILDING}, and drawn directly inside its outline is {GROUPDOOR}. {GD_FIXED} {SPARSE} {FB("soft khaki")} {NOWORDS}""")

# ---------- 55. four men and eighteen years of shared work ----------
add(55, f"""A plain scene on a WARM GREY background with no named cast in it at all. Standing in the centre of the frame is {GROUPDOOR}. {GD_FIXED} Four small plain figures stand in a single even row in front of its threshold, all the same height, all facing the viewer. {COUNTED("four", "figures")} {FIG} {NOCAST()} {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 56. the paperwork describes the bookings, not the group ----------
add(56, f"""A plain diagram on a SAND BEIGE background with no people in it at all. {DOC} stands on the left of the frame. Standing on the right of the frame, with a wide clear gap of background between them, is {GROUPDOOR}. {GD_FIXED} {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 57. why it stays rare: the company has to agree ----------
add(57, f"""A plain diagram on a DUSTY LAVENDER background with no people in it at all. {BUILDING} stands toward the left side of the frame. Standing apart from it on the right of the frame, with a clear gap of background between them, is {ONEDOC}. {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 58. one contract gives the agency more to hold ----------
add(58, f"""A plain diagram on a SOFT KHAKI background with no people in it at all. Standing alone in the centre of the frame, drawn noticeably larger than usual so that it fills most of the frame, is {BUILDING}. Drawn inside its outline, each one small against it, are {GROUPDOOR} and {SOLODOOR("SAND BEIGE")}. {GD_FIXED} {SPARSE} {FB("soft khaki")} {NOWORDS}""")

# ---------- 59. a member without his own audience ----------
add(59, f"""A plain scene on an OATMEAL background with no named cast in it at all. Standing alone in the centre of the frame is one small plain figure, facing the viewer, with a wide empty background all around him and nothing else anywhere in the frame. {COUNTED("one", "figure")} {FIG} {NOCAST()} {SPARSE} {FB("oatmeal")} {NOWORDS}""")

# ---------- 60. a thing one artist had earned the standing to ask for ----------
add(60, f"""A plain scene on a WARM GREY background. Standing in the centre of the frame is {TAEMIN}. Standing beside him, with a clear gap of background between them, is {SOLODOOR("SAND BEIGE")}. {FIG} {RES()} {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 61. he didn't escape and he didn't find a perfect home ----------
add(61, f"""A plain scene on a SAND BEIGE background. Standing in the centre of the frame is {TAEMIN}. On his left stands {SOLODOOR("SOFT KHAKI")}. On his right stands {SOLODOOR("WARM GREY")}. {COUNTED("two", "doorways")} {FIG} {RES()} {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 62. a credit, and then a company that didn't last ----------
add(62, f"""A plain diagram on an OATMEAL background with no people in it at all. {CRACKEDSOLO("SAND BEIGE")} stands on the left of the frame. Lying on the background on the right of the frame, with a clear gap between them, is {CREDIT}. {SPARSE} {FB("oatmeal")} {NOWORDS}""")

# ---------- 63. two things separated, fused since he was fourteen ----------
add(63, f"""A plain diagram on a DUSTY LAVENDER background with no people in it at all. {SPLITLINE} In the left half stands {SOLODOOR("SAND BEIGE")}. In the right half stands {GROUPDOOR}. {GD_FIXED} {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 64. ten years of work, and an audience of his own ----------
add(64, f"""A plain scene on a SOFT KHAKI background. Standing on the left of the frame is {TAEMIN}. Lying across the right of the frame, with a clear gap of background between him and them, are {DISCROW("five")}. {COUNTED("five", "records")} {FIG} {RES()} {SPARSE} {FB("soft khaki")} {NOWORDS}""")

# ---------- 65. not one company good and another bad ----------
add(65, f"""A plain diagram on a WARM GREY background with no people in it at all. Standing in a single even row across the centre of the frame are two separate solo doorways of exactly the same size, each a plain flat upright frame around an open gap with NO threshold slab and wobbly black outlines, the left frame SAND BEIGE and the right frame SOFT KHAKI, with neither of them cracked or marked in any way. {COUNTED("two", "doorways")} {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 66. the machine wants you, versus the machine has to ask ----------
add(66, f"""A plain scene on a SAND BEIGE background. {BUILDING} stands hard against the left edge of the frame. Standing on the right of the frame, with a wide clear gap of background between them and turned to face the building, is {TAEMIN}. {FIG} {RES()} {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 67. he left one and not the other ----------
add(67, f"""A plain scene on an OATMEAL background. Standing small and far off against the left edge of the frame is {BUILDING}. Standing at full size in the centre of the frame is {GROUPDOOR}. {GD_FIXED} Standing on its threshold, facing the viewer, is {TAEMIN}. {FIG} {RES()} {SPARSE} {FB("oatmeal")} {NOWORDS}""")

# ---------- 68. enough of his own to decide which one he was leaving ----------
add(68, f"""A plain scene on a DUSTY LAVENDER background. Standing in the centre of the frame is {TAEMIN}. On his left stands {SOLODOOR("SAND BEIGE")}. On his right stands {GROUPDOOR}. {GD_FIXED} {FIG} {RES()} {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 69. branded sign-off window - generic, no named cast ----------
add(69, f"""A plain diagram on a SOFT KHAKI background with no people in it at all. {SOLODOOR("SAND BEIGE")} stands on the left of the frame. Standing on the right of the frame, with a wide clear gap of background between them, is {GROUPDOOR}. {GD_FIXED} {SPARSE} {FB("soft khaki")} {NOWORDS}""")

# ---------- 70. branded sign-off window - generic, no named cast ----------
add(70, f"""A plain diagram on a WARM GREY background with no people in it at all. Standing alone in the centre of the frame is {GROUPDOOR}. {GD_FIXED} There is nothing else anywhere in the frame at all. {SPARSE} {FB("warm grey")} {NOWORDS}""")
