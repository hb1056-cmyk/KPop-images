# -*- coding: utf-8 -*-
# 73 fixed-grid scenes, one per 10s window (docs/fixed-grid-mode.md).
# Frame N starts at (N-1)*10s.
#
# Timestamps are DERIVED, not typed. Every earlier project typed them by hand
# next to a hand-typed scene number, which is two chances to drift from the
# chunker's filenames. Here mmss() computes the label and gen_scenes.py asserts
# it against the stems in 03-chunks.json, so the doc and the frame filenames
# come from one source and cannot disagree.
#
# PROSE RULE, learned on the first draft of this file: every constant is a NOUN
# PHRASE and every scene body is made of complete sentences. The first draft
# dropped a count clause into the middle of a sentence and followed a constant
# that ended without a full stop with a capitalised word, producing run-ons a
# model has to guess its way through. Counts now go last, as their own
# sentence, via COUNTED(), and the group door's invariant is its own sentence
# (GD_FIXED) so the noun phrase can sit anywhere in a sentence.
from clauses import *

S = []
def mmss(n):
    s = (n - 1) * 10
    return f"{s // 60}:{s % 60:02d}"
def add(n, body): S.append((n, mmss(n), " ".join(body.split())))

# ---- one-off objects, local to this doc ----
TENANTS = ("three small plain figures standing in a single even row inside the building's outline, all "
           "the same height, all facing the viewer")
SQUEEZE = ("two tall plain CHARCOAL GRAPHITE GREY blocks, one standing hard against the left edge of "
           "the frame and one hard against the right, with only a narrow gap of background left "
           "between them")
MARKEDCAL = ("a large plain CHARCOAL GRAPHITE GREY calendar block drawn as a simple flat rectangle "
             "with wobbly black outlines, divided by thin black lines into seven columns and five "
             "rows of small empty cells, with no numbers and no writing in any cell, and ONE single "
             "cell filled solid WARM CREAM")
QUEUE4 = ("four small plain flat rectangular cards of the same size standing in a single upright "
          "stack one above another, evenly spaced with clear gaps between them, the THIRD card from "
          "the top filled solid WARM CREAM and the other three left empty with only their outlines "
          "drawn")
TORNDOOR = ("one single flat upright doorway with a plain SAND BEIGE frame around an open gap and NO "
            "threshold slab at its base, drawn with wobbly black outlines, with one single jagged "
            "black crack running down through the frame from top to bottom")
KEYSHAPE = ("one single small flat key shape lying on its side, a plain SAND BEIGE shaft with a simple "
            "round bow at one end and two small square teeth at the other, drawn with wobbly black "
            "outlines and no detail")

EMPTYCAL = ("a large plain CHARCOAL GRAPHITE GREY calendar block drawn as a simple flat rectangle "
            "with wobbly black outlines, divided by thin black lines into seven columns and five "
            "rows of small empty cells, with every single cell left empty and no numbers and no "
            "writing anywhere on it")
CRACKEDGROUP = ("one single flat upright doorway, a plain WARM CREAM frame around an open gap, with "
                "one plain flat WARM CREAM threshold slab lying across its base, drawn with wobbly "
                "black outlines, with one single jagged black crack running down through the frame "
                "and across the threshold")
WHOLEGROUP = ("one single flat upright doorway, a plain WARM CREAM frame around an open gap, with one "
              "plain flat WARM CREAM threshold slab lying across its base, drawn with wobbly black "
              "outlines and no crack anywhere on it")
FOLDER = ("one single closed rectangular CHARCOAL GRAPHITE GREY folder shape with a flat straight top "
          "edge, drawn with wobbly black outlines, with nothing visible inside it and no writing "
          "anywhere on it")
def BLOCKS3(desc):
    return ("exactly THREE small flat upright rectangular blocks standing in a single even row across "
            "the centre of the frame, " + desc + ", each drawn with wobbly black outlines and nothing "
            "inside it")

# ---------- 1. the answer up front: split across three companies ----------
add(1, f"""A plain diagram on an OATMEAL background with no people in it at all. Across the upper half of the frame stand {DOORS("three", "sand beige, pale stone and soft khaki")}. Below them, standing alone in the centre of the frame, is {GROUPDOOR}. {GD_FIXED} {COUNTED("three", "solo doorways above the centre one")} {SPARSE} {FB("oatmeal")} {NOWORDS}""")

# ---------- 2. the company isn't the group ----------
add(2, f"""A plain diagram on a WARM GREY background with no people in it at all. {BUILDING} stands toward the left side of the frame. Standing apart from it in the centre of the frame, with a clear gap of background between the two and not touching it, is {GROUPDOOR}. {GD_FIXED} {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 3. leaving the company never meant leaving the group / too simple ----------
add(3, f"""A plain scene on a SAND BEIGE background with no named cast in it at all. Standing in the centre of the frame is {GROUPDOOR}. {GD_FIXED} Four small plain figures stand in a single even row in front of its threshold, all the same height, all facing the viewer. {COUNTED("four", "figures")} {FIG} {NOCAST()} {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 4. another group tried it and it tore them apart ----------
add(4, f"""A plain diagram on a PALE STONE background with no people in it at all. Standing alone in the centre of the frame is {TORNDOOR}. {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 5. watch this member: two company changes, the second not friendly ----------
add(5, f"""A plain scene on a DUSTY LAVENDER background. Standing alone in the centre of the frame is {TAEMIN}. Behind him stand two separate solo doorways, each a plain flat upright frame around an open gap with NO threshold slab, one frame SAND BEIGE and one frame SOFT KHAKI. {COUNTED("two", "doorways behind him")} {FIG} {RES()} {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 6. by the end you'll see why / BRANDED INTRO ----------
add(6, f"""A plain scene on a WARM GREY background with no named cast in it at all. Standing in the centre of the frame is {GROUPDOOR}. {GD_FIXED} One single small plain figure stands squarely in front of its threshold, facing the viewer. {FIG} {NOCAST()} {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 7. three parts: a quiet exit, a shared calendar, a rule ----------
add(7, f"""A plain diagram on an OATMEAL background with no people in it at all. In the frame are {BLOCKS3("the left one SAND BEIGE, the middle one PALE STONE and the right one SOFT KHAKI")}. {COUNTED("three", "blocks")} {SPARSE} {FB("oatmeal")} {NOWORDS}""")

# ---------- 8. smallest first / the day it looked like it was ending ----------
add(8, f"""A plain diagram on a SOFT KHAKI background with no people in it at all. In the frame are {BLOCKS3("all three SAND BEIGE but of clearly different heights, the left one short, the middle one taller and the right one tallest")}. {COUNTED("three", "blocks")} {SPARSE} {FB("soft khaki")} {NOWORDS}""")

# ---------- 9. March 2024: two members are leaving the company ----------
add(9, f"""A plain scene on a WARM CREAM background. {BUILDING} stands toward the left side of the frame. Standing together on the right side of the frame, both turned away from the building, are {TAEMIN} and {ONEW}. {COUNTED("two", "figures")} {FIG} {RES()} {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 10. the only company they'd known since 2008 / contract ends this month ----------
add(10, f"""A plain scene on a PALE STONE background with no people in it at all. Standing alone in the centre of the frame is {BUILDING}. {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 11. leaving the company comes right before leaving the group ----------
add(11, f"""A plain diagram on a SAND BEIGE background with no people in it at all. {BUILDING} stands on the left of the frame, and {GROUPDOOR} stands on the right. {GD_FIXED} Lying on the background between them is {ARROW}, pointing from the building toward the doorway. {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 12. four-member group since 2017 / two of the four walking out ----------
add(12, f"""A plain scene on a DUSTY LAVENDER background with no named cast in it at all. {ROW("exactly FOUR small plain figures stand shoulder to shoulder, the two on the left facing the viewer and the two on the right turned to face the right edge of the frame instead.")} {COUNTED("four", "figures")} {FIG} {NOCAST()} {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 13. the company's statement: group activities continue unchanged ----------
add(13, f"""A plain scene on an OATMEAL background with no people in it at all. {DOC} stands toward the left side of the frame, and {GROUPDOOR} stands in the centre of the frame. {GD_FIXED} {SPARSE} {FB("oatmeal")} {NOWORDS}""")

# ---------- 14. April 1: one signs with a new company, two days later the other ----------
add(14, f"""A plain scene on a WARM CREAM background. On the left of the frame, {TAEMIN} stands beside {SOLODOOR("SAND BEIGE")}. On the right of the frame, {ONEW} stands beside {SOLODOOR("SOFT KHAKI")}. {COUNTED("two", "figures")} {FIG} {RES()} {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 15. a company only just created / the other two renewed ----------
add(15, f"""A plain scene on a WARM GREY background. Standing together directly in front of {BUILDING} are {KEY} and {MINHO}. {COUNTED("two", "figures")} {FIG} {RES()} {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 16. one group, members at different companies / why didn't it fall apart ----------
add(16, f"""A plain diagram on a DUSTY LAVENDER background with no people in it at all. Across the upper half of the frame stand {DOORS("three", "sand beige, soft khaki and warm grey")}. Below them, standing alone in the centre of the frame, is {GROUPDOOR}. {GD_FIXED} {COUNTED("three", "solo doorways above the centre one")} {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 17. the easy answer: the company still holds the group contract ----------
add(17, f"""A plain scene on a SOFT KHAKI background with no people in it at all. {BUILDING} stands in the centre of the frame, and {DOC} leans against its front wall. {SPARSE} {FB("soft khaki")} {NOWORDS}""")

# ---------- 18. not a new invention: other groups at the same company ----------
add(18, f"""A plain scene on a SAND BEIGE background with no named cast in it at all. {BUILDING} stands toward the left side of the frame. Filling the rest of the frame is {ROW("exactly NINE small plain figures stand shoulder to shoulder facing the viewer.")} {COUNTED("nine", "figures")} {FIG} {NOCAST()} {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 19. members going elsewhere for solo work, group stayed ----------
add(19, f"""A plain diagram on an OATMEAL background with no people in it at all. {BUILDING} stands toward the left side of the frame. On the right of it stand {DOORS("three", "pale stone, soft khaki and dusty lavender")}. {COUNTED("three", "doorways")} {SPARSE} {FB("oatmeal")} {NOWORDS}""")

# ---------- 20. three members, a years-long fight, not on the album ----------
add(20, f"""A plain scene on a WARM GREY background with no people in it at all. Lying alone in the centre of the frame is {GAVEL}. {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 21. and here's what their settlement actually said ----------
add(21, f"""A plain scene on a PALE STONE background with no named cast in it at all. {DOC} stands toward the left side of the frame. Standing together on the right side of the frame, all facing the viewer, with a clear gap of background between them and the paperwork, are three small plain figures. {COUNTED("three", "figures")} {FIG} {NOCAST()} {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 22. the group at one address, the solo work at another ----------
add(22, f"""A plain diagram on a DUSTY LAVENDER background with no people in it at all. {BUILDING} stands on the left of the frame, and immediately beside it stands {GROUPDOOR}. {GD_FIXED} Standing on the far right of the frame, well away from both, is {SOLODOOR("SAND BEIGE")}. {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 23. they had the structure and lost the group anyway ----------
add(23, f"""A plain diagram on a SOFT KHAKI background with no people in it at all. Standing alone in the centre of the frame is {CRACKEDGROUP}. {SPARSE} {FB("soft khaki")} {NOWORDS}""")

# ---------- 24. so the paperwork isn't the answer / PART THREE: the quiet exit ----------
add(24, f"""A plain diagram on an OATMEAL background with no people in it at all. Standing alone in the centre of the frame is one single small flat upright rectangular block, SAND BEIGE with wobbly black outlines and nothing inside it, drawn small against a large empty background. {SPARSE} {FB("oatmeal")} {NOWORDS}""")

# ---------- 25. no press conferences, no accusations, no lawsuits ----------
add(25, f"""A plain scene on a WARM CREAM background with no people in it at all. Standing alone in the centre of the frame is {DOC}. {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 26. one contract reached its end, one expired, two chose to stay ----------
add(26, f"""A plain scene on a SAND BEIGE background. On the left of the frame, {KEY} and {MINHO} stand together in front of {BUILDING}. On the right of the frame, apart from the building and not touching it, stand {TAEMIN} and {ONEW}. {COUNTED("four", "figures")} {FIG} {RES()} {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 27. compare it: a public dispute over contracts and money ----------
add(27, f"""A plain scene on a WARM GREY background with no named cast in it at all. {DOC} stands in the centre of the frame. One small plain figure stands at the left edge of the frame and one small plain figure stands at the right edge, both facing the paperwork, each with a clear gap of background between himself and it. {COUNTED("two", "figures")} {FIG} {NOCAST()} {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 28. both sides sued, mediation failed, in front of the fans ----------
add(28, f"""A plain scene on a PALE STONE background with no people in it at all. {GAVEL} lies in the centre of the frame. Standing upright behind it is {DOC}, with {CRACK} running down through the sheet. {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 29. when an exit is quiet there's nothing to fight over / BOTTOM LINE ----------
add(29, f"""A plain diagram on a DUSTY LAVENDER background with no people in it at all. Standing alone in the centre of the frame is {SOLODOOR("SAND BEIGE")}, with nothing else anywhere in the frame. {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 30. nobody had to burn a bridge / how do four at different companies keep going ----------
add(30, f"""A plain scene on a SOFT KHAKI background with no named cast in it at all. {ROW("exactly FOUR small plain figures stand evenly spaced across the frame, all facing the viewer, with a wide clear gap of background between each one and the next.")} {COUNTED("four", "figures")} {FIG} {NOCAST()} {SPARSE} {FB("soft khaki")} {NOWORDS}""")

# ---------- 31. PART TWO: the shared calendar / here's what should have happened ----------
add(31, f"""A plain scene on an OATMEAL background with no people in it at all. Standing alone in the centre of the frame is {CAL}. {SPARSE} {FB("oatmeal")} {NOWORDS}""")

# ---------- 32. each member has a separate company with its own priorities ----------
add(32, f"""A plain diagram on a WARM CREAM background with no people in it at all. Across the centre of the frame stand {DOORS("four", "sand beige, pale stone, soft khaki and warm grey")}, with a wide clear gap of background between each doorway and the next. {COUNTED("four", "doorways")} {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 33. every company wants its artist's time / the group gets squeezed ----------
add(33, f"""A plain diagram on a SAND BEIGE background with no people in it at all. In the frame are {SQUEEZE}. Standing in the narrow gap between them, drawn small enough to fit that gap, is {GROUPDOOR}. {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 34. the calendar never lines up again / the best case ----------
add(34, f"""A plain scene on a WARM GREY background with no people in it at all. Standing alone in the centre of the frame is {EMPTYCAL}. {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 35. so which happened? / February 2025, at another company now ----------
add(35, f"""A plain scene on a PALE STONE background. Standing alone in the centre of the frame, beside {SOLODOOR("SAND BEIGE")}, is {TAEMIN}. {FIG} {RES()} {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 36. sat down for an interview in the middle of his first American tour ----------
add(36, f"""A plain scene on a DUSTY LAVENDER background. {TAEMIN} stands on the left of the frame. Floating beside him is {BUBBLE("with nothing drawn inside it at all")}. {FIG} {RES()} {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 37. he gave it in order: tour, encore, then the group's music, then the group's show ----------
add(37, f"""A plain diagram on a SOFT KHAKI background with no people in it at all. Standing alone in the centre of the frame is {QUEUE4}. {COUNTED("four", "cards in the stack")} {SPARSE} {FB("soft khaki")} {NOWORDS}""")

# ---------- 38. a member at another company putting the group in his own queue ----------
add(38, f"""A plain scene on an OATMEAL background. {TAEMIN} stands on the left of the frame. Standing on the right of the frame, with a clear gap of background between him and it, is {QUEUE4}. {FIG} {RES()} {SPARSE} {FB("oatmeal")} {NOWORDS}""")

# ---------- 39. his tour closed at the end of April / four weeks later, the anniversary ----------
add(39, f"""A plain scene on a PALE STONE background with no people in it at all. Standing alone in the centre of the frame is {MARKEDCAL}. {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 40. a new single album, and three nights, the last on the anniversary ----------
add(40, f"""A plain scene on a SAND BEIGE background with no people in it at all. {DISC} lies in the upper half of the frame. Running along the bottom of the frame, with nothing standing on it, is {STAGE}. {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 41. remember him? / February 2026, that contract ended early ----------
add(41, f"""A plain scene on a WARM GREY background. Standing alone in the centre of the frame is {TAEMIN}. Standing beside him is {TORNDOOR}. {FIG} {RES()} {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 42. and that one was not quiet / he asked to get out over money owed ----------
add(42, f"""A plain scene on a PALE STONE background with no people in it at all. Standing alone in the centre of the frame is {TORNDOOR}. {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 43. the company couldn't confirm it / ended by agreement / nobody sued ----------
add(43, f"""A plain scene on a DUSTY LAVENDER background with no people in it at all. Two separate upright sheets of paper of the same size stand in the frame, one on the left and one on the right, with a wide clear gap of background between them and nothing else anywhere in the frame. Each sheet is {DOC}. {COUNTED("two", "sheets")} {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 44. a mess, in public, at a company about to lose other artists ----------
add(44, f"""A plain scene on a SOFT KHAKI background with no named cast in it at all. {TORNDOOR} stands toward the left side of the frame. Standing on the right side of the frame, each one turned away from the doorway and facing the right edge, are three small plain figures. {COUNTED("three", "figures")} {FIG} {NOCAST()} {SPARSE} {FB("soft khaki")} {NOWORDS}""")

# ---------- 45. March 11: he signed with a new company, the same one as another soloist ----------
add(45, f"""A plain scene on an OATMEAL background. Standing in the centre of the frame, beside {SOLODOOR("WARM GREY")}, is {TAEMIN}. {FIG} {RES()} {SPARSE} {FB("oatmeal")} {NOWORDS}""")

# ---------- 46. two changes in two years, the second out of a dispute / the real test ----------
add(46, f"""A plain diagram on a WARM CREAM background with no people in it at all. Standing in a single even row across the centre of the frame are three separate solo doorways, each a plain flat upright frame around an open gap with NO threshold slab and wobbly black outlines. The left frame is SAND BEIGE. The middle frame is SAND BEIGE with {CRACK} running down through it. The right frame is WARM GREY. {COUNTED("three", "doorways")} {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 47. a solo career coming apart three months before the group was due ----------
add(47, f"""A plain diagram on an OATMEAL background with no people in it at all. {TORNDOOR} stands on the left of the frame. Standing in the centre of the frame is {WHOLEGROUP}. {GD_FIXED} {SPARSE} {FB("oatmeal")} {NOWORDS}""")

# ---------- 48. June 1 2026: a new mini album, with all four members on it ----------
add(48, f"""A plain scene on a WARM GREY background. {DISC} lies on the left of the frame. Standing together on the right of the frame, all facing the viewer, are {TAEMIN}, {ONEW}, {KEY} and {MINHO}. {COUNTED("four", "figures")} {FIG} {RES()} {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 49. the fight was at his address, it never reached the group's / BOTTOM LINE ----------
add(49, f"""A plain diagram on a SOFT KHAKI background with no people in it at all. {TORNDOOR} stands hard against the left edge of the frame. Standing in the centre of the frame, with a wide clear gap of empty background between the two, is {WHOLEGROUP}. {GD_FIXED} {SPARSE} {FB("soft khaki")} {NOWORDS}""")

# ---------- 50. a date every company works around / why would they keep protecting it ----------
add(50, f"""A plain diagram on a DUSTY LAVENDER background with no people in it at all. {MARKEDCAL} stands in the upper half of the frame. Along the bottom of the frame beneath it stand {DOORS("three", "sand beige, soft khaki and warm grey")}. {COUNTED("three", "doorways")} {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 51. PART ONE: the rule / a group lives inside a company ----------
add(51, f"""A plain scene on a SOFT KHAKI background with no named cast in it at all. Standing alone in the centre of the frame is {BUILDING}. Drawn inside its outline are {TENANTS}. {COUNTED("three", "figures")} {FIG} {NOCAST()} {SPARSE} {FB("soft khaki")} {NOWORDS}""")

# ---------- 52. the company is the building and the members are tenants ----------
add(52, f"""A plain scene on an OATMEAL background with no named cast in it at all. Standing alone in the centre of the frame is {BUILDING}, drawn noticeably larger than usual so that it fills most of the frame. Drawn inside its outline, each one small against it, are {TENANTS}. {COUNTED("three", "figures")} {FIG} {NOCAST()} {SPARSE} {FB("oatmeal")} {NOWORDS}""")

# ---------- 53. moving out of the company looks like moving out of the group / name the rule ----------
add(53, f"""A plain diagram on a WARM CREAM background with no people in it at all. {BUILDING} stands toward the left side of the frame. Lying on the background and pointing away from it toward the right edge of the frame is {ARROW}. There is nothing else anywhere in the frame. {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 54. one solo address that can change, one group address that never moves ----------
add(54, f"""A plain diagram on a SAND BEIGE background with no people in it at all. Standing in the upper left of the frame is {SOLODOOR("SOFT KHAKI")}. Standing in the centre of the frame is {GROUPDOOR}. {GD_FIXED} {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 55. the roll call: one at a new company, one changed twice, two still here ----------
add(55, f"""A plain scene on a DUSTY LAVENDER background. Four figures stand in a single even row across the frame, all facing the viewer, and each one stands beside his own separate solo doorway. Each doorway is a plain flat upright frame around an open gap with NO threshold slab, drawn with wobbly black outlines. First in the row is {ONEW}, beside a doorway with a SOFT KHAKI frame. Second is {TAEMIN}, beside a doorway with a WARM GREY frame. Third is {KEY}, beside a doorway with a SAND BEIGE frame. Fourth is {MINHO}, beside a doorway with a PALE STONE frame. {COUNTED("four", "figures")} {FIG} {RES()} {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 56. the group address hasn't moved once / his moves stop looking scary ----------
add(56, f"""A plain diagram on a WARM GREY background with no people in it at all. Standing alone in the centre of the frame is {GROUPDOOR}. {GD_FIXED} There is nothing else anywhere in the frame at all. {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 57. he was changing his solo address / the sceptic's objection ----------
add(57, f"""A plain scene on a DUSTY LAVENDER background. Standing in the centre of the frame is {TAEMIN}. On his left stands a doorway with a plain SAND BEIGE frame, and on his right stands a doorway with a plain WARM GREY frame, each a plain flat upright frame around an open gap with NO threshold slab. {COUNTED("two", "doorways")} {FIG} {RES()} {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 58. of course the company wants the group to continue / that's fair ----------
add(58, f"""A plain scene on a SOFT KHAKI background with no people in it at all. {BUILDING} stands toward the left side of the frame, and {GROUPDOOR} stands in the centre of the frame. {GD_FIXED} {SPARSE} {FB("soft khaki")} {NOWORDS}""")

# ---------- 59. it can't make four people show up / they had the same arrangement on paper ----------
add(59, f"""A plain diagram on an OATMEAL background with no people in it at all. {BUILDING} stands toward the left side of the frame, and {GROUPDOOR} stands in the centre of the frame. {GD_FIXED} There is no figure anywhere in the frame and nothing standing on the threshold. {SPARSE} {FB("oatmeal")} {NOWORDS}""")

# ---------- 60. they kept choosing the group address on their own ----------
add(60, f"""A plain scene on a DUSTY LAVENDER background. Standing in the centre of the frame is {GROUPDOOR}. {GD_FIXED} Standing together in front of its threshold, all facing the viewer, are {TAEMIN}, {ONEW}, {KEY} and {MINHO}. {COUNTED("four", "figures")} {FIG} {RES()} {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 61. nobody was forced back into the room / BOTTOM LINE ----------
add(61, f"""A plain scene on a SOFT KHAKI background with no people in it at all. Standing in the centre of the frame is {GROUPDOOR}. {GD_FIXED} Lying on the background in front of its threshold is {KEYSHAPE}. {SPARSE} {FB("soft khaki")} {NOWORDS}""")

# ---------- 62. not where they work, where they agree to meet / now, honestly ----------
add(62, f"""A plain diagram on a WARM GREY background with no people in it at all. Across the upper half of the frame stand {DOORS("four", "sand beige, pale stone, soft khaki and dusty lavender")}. Below them, standing alone in the centre of the frame, is {GROUPDOOR}. {GD_FIXED} {COUNTED("four", "solo doorways above the centre one")} {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 63. we haven't seen the contracts / whether money moved between companies ----------
add(63, f"""A plain scene on a PALE STONE background with no people in it at all. Standing alone in the centre of the frame is {FOLDER}. {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 64. maybe they just got a better deal / a simpler factor: four, not nine ----------
add(64, f"""A plain scene on a DUSTY LAVENDER background with no named cast in it at all. {ROW("exactly FOUR small plain figures stand shoulder to shoulder facing the viewer on the left half of the frame only, leaving the right half of the frame completely empty.")} {COUNTED("four", "figures")} {FIG} {NOCAST()} {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 65. fewer members, fewer schedules, fewer interests to balance ----------
add(65, f"""A plain scene on a SOFT KHAKI background with no named cast in it at all. {ROW("exactly NINE small plain figures stand shoulder to shoulder facing the viewer, filling the full width of the frame.")} {COUNTED("nine", "figures")} {FIG} {NOCAST()} {SPARSE} {FB("soft khaki")} {NOWORDS}""")

# ---------- 66. nobody knows what happens next / every solo address keeps growing ----------
add(66, f"""A plain diagram on an OATMEAL background with no people in it at all. Across the centre of the frame stand {DOORS("three", "sand beige, soft khaki and warm grey")}, each one drawn noticeably larger than an ordinary doorway. There is nothing else anywhere in the frame. {COUNTED("three", "doorways")} {SPARSE} {FB("oatmeal")} {NOWORDS}""")

# ---------- 67. it only works as long as all four keep choosing it / what this reveals ----------
add(67, f"""A plain scene on a WARM GREY background with no named cast in it at all. Standing in the centre of the frame is {WHOLEGROUP}. {GD_FIXED} Four small plain figures stand in a single even row in front of its threshold, all the same height, all facing the viewer. {COUNTED("four", "figures")} {FIG} {NOCAST()} {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 68. the industry treats the company and the group as the same thing ----------
add(68, f"""A plain diagram on a SAND BEIGE background with no people in it at all. Standing alone in the centre of the frame is {BUILDING}, and drawn directly inside its outline is one single flat upright doorway with a plain WARM CREAM frame around an open gap and one plain flat WARM CREAM threshold slab across its base. {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 69. three stories, three ways: one stayed, one fought, one left and held ----------
add(69, f"""A plain diagram on a WARM GREY background with no people in it at all. {PANEL3(WHOLEGROUP, CRACKEDGROUP, WHOLEGROUP)}. {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 70. they left the company and stayed together anyway / BOTTOM LINE ----------
add(70, f"""A plain scene on a SOFT KHAKI background with no named cast in it at all. Standing in the centre of the frame is {GROUPDOOR}. {GD_FIXED} Four small plain figures stand in a single even row in front of its threshold, all the same height, all facing the viewer. Standing small and far off against the left edge of the frame behind them is {BUILDING}. {COUNTED("four", "figures")} {FIG} {NOCAST()} {SPARSE} {FB("soft khaki")} {NOWORDS}""")

# ---------- 71. a company can host a group but can't hold one together / back in March 2024 ----------
add(71, f"""A plain scene on a DUSTY LAVENDER background with no people in it at all. Standing small against the left edge of the frame is {BUILDING}. Standing in the centre of the frame at full size, so that it is clearly the larger of the two, is {GROUPDOOR}. {GD_FIXED} {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 72. two years later: three companies, two more records ----------
add(72, f"""A plain diagram on a SOFT KHAKI background with no people in it at all. Across the upper half of the frame stand {DOORS("three", "sand beige, pale stone and warm grey")}. Lying below them are two flat WARM CREAM circles side by side, each with wobbly black outlines and one small plain circular hole at its exact centre, drawn as simple flat records with no grooves and no writing on them. {COUNTED("two", "circles")} {SPARSE} {FB("soft khaki")} {NOWORDS}""")

# ---------- 73. they needed one place to meet, and they kept showing up to it ----------
add(73, f"""A plain scene on a SAND BEIGE background. Standing in the centre of the frame is {GROUPDOOR}. {GD_FIXED} Standing together in front of its threshold, all facing the viewer, are {TAEMIN}, {ONEW}, {KEY} and {MINHO}. There is nothing else anywhere in the frame. {COUNTED("four", "figures")} {FIG} {RES()} {SPARSE} {FB("sand beige")} {NOWORDS}""")

