# -*- coding: utf-8 -*-
# 67 fixed-grid scenes, one per 10s window (docs/fixed-grid-mode.md).
# Frame N starts at (N-1)*10s. Timestamps are DERIVED, not typed.
#
# THE DEVICE: THE TABLE. This script is about two hearings that went opposite
# ways, and the thing that separated them was who turned up. So the recurring
# object is a hearing table - drawn with people on both sides when the matter
# was contested, and with one empty chair when it was not. Taken from the
# script's own words: "when the hearing came, it did not send anyone to argue",
# "the hearing was over in under ten minutes".
#
# TWO BUILDINGS, and telling them apart is the argument. BUILDING is the first
# company, CHARCOAL GRAPHITE GREY, inherited byte-identically from
# exo-blueprint-problem. BUILDING2 is the second company, FOREST GREEN, new
# here. A viewer who cannot tell the two companies apart cannot follow this
# video, so they never share a colour and never share a frame without a clear
# gap between them.
#
# WHAT IS DELIBERATELY ABSENT: the brick wall, the long scroll, the balance
# scale and the locked box (prompts/05-exo-cbx.md), and the twelve-slot
# blueprint sheet and the two-way map (exo-blueprint-problem). Those constants
# are not defined in clauses.py at all, so a scene reaching for one raises
# NameError rather than shipping. See 01-factcheck.md.
#
# NO TORN OR CRACKED PAPER ANYWHERE. docs/fixed-grid-mode.md records two
# separate runs lost to safety refusals on isolated damaged-paper frames, and
# one on an isolated INTACT sheet. Every sheet in this doc is whole and every
# sheet shares its frame with something else.
from clauses import *

S = []
def mmss(n):
    s = (n - 1) * 10
    return f"{s // 60}:{s % 60:02d}"
def add(n, body): S.append((n, mmss(n), " ".join(body.split())))

# ---- backgrounds are PICKED, not typed: never the same as an object in the
# frame (it would vanish) and never the same as the previous scene (the frames
# are seen back to back). gen_scenes.py asserts both independently.
PALETTE = ["WARM CREAM", "SAND BEIGE", "OATMEAL", "WARM TAUPE", "SOFT IVORY", "PALE STONE"]
_i = [0]; _last = [None]
def B(*avoid):
    for _ in range(len(PALETTE) * 2):
        c = PALETTE[_i[0] % len(PALETTE)]; _i[0] += 1
        if c not in avoid and c != _last[0]:
            _last[0] = c; return c
    raise RuntimeError("no background available")
def art(c): return "an" if c[0] in "AEIOU" else "a"

def COUNTED(word, noun):
    a, b = COUNT_NEIGHBOURS[word]
    return f"There are exactly {word} {noun} in the frame - count them carefully, {word} {noun}, not {a} and not {b}."

# ---- the invariant sentence, asserted byte-identical wherever the table appears
TABLE_FIXED = ("THE TABLE IS THE SAME OBJECT EVERY TIME IT APPEARS: the same long low flat side-on "
               "table, the same plain top on the same two straight legs, the same size and the same "
               "colour, never redrawn as a desk, a bench, a counter or a podium.")

# ---- THE AGREEMENT. This replaces the inherited CONTRACT object, which could
# not be generated at all. That object is a sheet of SAND BEIGE paper carrying a
# row of ruled lines standing in for text and a squiggle standing in for a
# signature. Twenty scenes used it and every single one failed, while seven
# scenes without it succeeded; a control send of a known-good scene in the same
# fresh thread succeeded immediately afterwards, which rules out both the
# account and the thread. docs/fixed-grid-mode.md records the same class of
# failure on isolated paper and says the remedy is to change the VISUAL IDEA
# rather than soften the words, so the ruled lines and the signature are gone
# rather than reworded. The replacement shape is modelled on
# taemin-left-without-leaving's CREDIT card, which rendered without trouble.
AGREEMENT = ("one single plain flat rectangular card lying flat, SAND BEIGE with wobbly black "
             "outlines and nothing at all drawn on its surface")

# ---- local compositions ----
def ROWOF(word, extra=""):
    return (f"a single horizontal row of {word} small plain figures standing shoulder to shoulder "
            f"facing the viewer, evenly spaced, all exactly the same height, all standing on one "
            f"straight horizontal black ground line that runs the full width of the frame{extra}")

SB, SI, OM, WT, WC = "SAND BEIGE", "SOFT IVORY", "OATMEAL", "WARM TAUPE", "WARM CREAM"

# ---------- 1. BOOKEND: three men, two rulings ----------
bg = B(SB, "DEEP PLUM"); BOOKEND_BG = bg
add(1, f"""A plain scene on {art(bg)} {bg} background. Standing together in the exact centre of the frame is {TRIO} {TABLE} stands on the far left of the frame, and a second table exactly like it stands on the far right, with a clear gap of background between each table and the figures. {TABLE_FIXED} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 2. Oct 2025: the court declined to open the books ----------
bg = B(SB)
add(2, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. {BUILDING} stands on the left of the frame. Lying on the right of the frame, with a clear gap of background between them, is {AGREEMENT} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 3. Sept 2026: a different court, the other way ----------
bg = B()
add(3, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. {BUILDING2} stands on the right of the frame. Lying on the left of the frame, with a clear gap of background between them, is {GAVEL} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 4. that label did not send anyone to argue ----------
bg = B(SB, OM)
add(4, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. {TABLE} stands across the centre of the frame. Standing behind it on one side only is {CHAIR} The other side of the table is completely empty background with nothing standing there at all. {TABLE_FIXED} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 5. same three artists, opposite results ----------
bg = B("DEEP PLUM")
add(5, f"""A plain scene on {art(bg)} {bg} background. Standing alone in the exact centre of the frame is {TRIO} There is nothing else anywhere in the frame at all. {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 6. the difference is not who was right / branded intro window ----------
bg = B(SI)
add(6, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. Standing alone in the centre of the frame is {QMARK}. There is nothing else anywhere in the frame at all. {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 7. start with the thing both fights grew out of ----------
bg = B(SB)
add(7, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. {BUILDING} stands in the centre of the frame. Lying on the background in front of it, with a clear gap between them, is {AGREEMENT} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 8. June 2023: the three give notice ----------
bg = B("DEEP PLUM")
add(8, f"""A plain scene on {art(bg)} {bg} background. {BUILDING} stands on the right of the frame. Standing on the left of the frame, facing it across a clear gap of background, is {TRIO} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 9. two grievances: the terms, and whether they could look ----------
bg = B(SB, SI)
add(9, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. Lying on the left of the frame is {AGREEMENT} Standing on the right of the frame, with a clear gap of background between them, is {QMARK}. {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 10. what a settlement record actually is ----------
bg = B(SB)
add(10, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. Lying on the left of the frame is {AGREEMENT} Standing on the right of the frame, with a clear gap of background between them, is {CHART} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 11. told what you earned rather than shown it ----------
bg = B(SB, "DEEP PLUM")
add(11, f"""A plain scene on {art(bg)} {bg} background. Standing in the centre of the frame is {TRIO} Lying on the background in front of them, with a clear gap between, is {ENVELOPE} with its flap still closed. {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 12. the company disputes their account ----------
bg = B(SI)
add(12, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. {BUILDING} stands on the left of the frame. Floating on the right of the frame, with a clear gap of background between them, is {BUBBLE("empty inside with nothing drawn in it")}. {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 13. eighteen days later, a settlement ----------
bg = B(SB)
add(13, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. {GAVEL} lies on the left of the frame. Lying on the right of the frame, with a clear gap of background between them, is {AGREEMENT} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 14. the group stays at the first company ----------
bg = B()
add(14, f"""A plain scene on {art(bg)} {bg} background with no named cast in it at all. {BUILDING} stands in the centre of the frame. Standing in front of it is {ROWOF("six")}. {COUNTED("six", "figures")} {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 15. the solo work goes somewhere else ----------
bg = B()
add(15, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. Standing alone in the centre of the frame is {BUILDING2} There is nothing else anywhere in the frame at all. {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 16. one career, two roofs ----------
bg = B()
add(16, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. {BUILDING} stands on the far left of the frame and {BUILDING2} stands on the far right of the frame, with a wide clear gap of empty background between the two of them and nothing in that gap. {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 17. read as a headline, it looks like a win ----------
bg = B(SB, "DEEP PLUM")
add(17, f"""A plain scene on {art(bg)} {bg} background. Running along the bottom of the frame is {STAGE} Standing together on top of it is {TRIO} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 18. read as a structure: two counterparties ----------
bg = B("DEEP PLUM")
add(18, f"""A plain scene on {art(bg)} {bg} background. Standing in the exact centre of the frame is {TRIO} {BUILDING} stands on the far left of the frame and {BUILDING2} stands on the far right, each separated from the figures by a clear gap of background. {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 19. a second counterparty is a second way to lose ----------
bg = B(SB)
add(19, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. Lying side by side across the centre of the frame, with a clear straight gap of background between them, are two cards exactly alike, each one {AGREEMENT} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 20. written up as a template others would follow ----------
bg = B(SB)
add(20, f"""A plain scene on {art(bg)} {bg} background with no named cast in it at all. Lying in the centre of the frame is {AGREEMENT} Standing behind it, with a clear gap of background between, is {ROWOF("three")}. {COUNTED("three", "figures")} {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 21. almost nobody followed it / the first crack ----------
bg = B(SB, OM)
add(21, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. {TABLE} stands across the centre of the frame with {CHAIR} standing on each of its two sides, one left and one right. {TABLE_FIXED} {COUNTED("two", "chairs")} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 22. June 2024: the trio go public again ----------
bg = B("DEEP PLUM")
add(22, f"""A plain scene on {art(bg)} {bg} background. Standing on the left of the frame is {TRIO} {BUILDING} stands on the right of the frame, separated from them by a clear gap of background. {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 23. the distribution commission they say was promised ----------
bg = B()
add(23, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. Standing alone in the centre of the frame is {CHART} There is nothing else anywhere in the frame at all. {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 24. the company rejects that reading ----------
bg = B(SI)
add(24, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. {BUILDING} stands on the right of the frame. Floating on the left of the frame, with a clear gap of background between them, is {BUBBLE("empty inside with nothing drawn in it")}. {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 25. the clause had been taken out before signing ----------
bg = B(SB)
add(25, f"""A plain scene on {art(bg)} {bg} background with no named cast in it at all. Lying in the centre of the frame is {AGREEMENT} One single plain figure stands beside it on the right, facing the viewer, with a clear gap of background between the figure and the card. {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 26. which version of the document counted ----------
bg = B(SB, SI)
add(26, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. Two cards exactly alike lie side by side across the centre of the frame with a clear straight gap of background between them, each one {AGREEMENT} Standing above the gap between them is {QMARK}. {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 27. the question goes to a hearing ----------
bg = B(SB, OM)
add(27, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. {TABLE} stands across the centre of the frame. Lying on top of it is {GAVEL} {TABLE_FIXED} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 28. the ledgers stay shut ----------
bg = B(SB)
add(28, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. {BUILDING} stands in the centre of the frame, drawn noticeably larger than usual. Lying small on the background in front of it is {AGREEMENT} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 29. two regulators look, and look away ----------
bg = B(SB)
add(29, f"""A plain scene on {art(bg)} {bg} background with no named cast in it at all. Standing across the centre of the frame is {ROWOF("two")}. Lying on the background in front of them is {AGREEMENT} {COUNTED("two", "figures")} {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 30. dismissed without charges ----------
bg = B()
add(30, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. Standing alone in the centre of the frame is {GAVEL} There is nothing else anywhere in the frame at all. {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 31. no court found the numbers fair. it was never tested ----------
bg = B(SI, SB)
add(31, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. Standing on the left of the frame is {QMARK}. Lying on the right of the frame, with a clear gap of background between them, is {AGREEMENT} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 32. they had not shown enough to open thirteen years ----------
bg = B("DEEP PLUM")
add(32, f"""A plain scene on {art(bg)} {bg} background. Standing on the left of the frame is {TRIO} {BUILDING} stands on the right of the frame, drawn noticeably larger than the figures, separated from them by a clear gap of background. {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 33. the first verdict. they lost ----------
bg = B("DEEP PLUM")
add(33, f"""A plain scene on {art(bg)} {bg} background. Standing on the right of the frame is {TRIO} Lying on the left of the frame, with a clear gap of background between them, is {GAVEL} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 34. the consequences land on nine other people ----------
bg = B()
add(34, f"""A plain scene on {art(bg)} {bg} background with no named cast in it at all. Running across the centre of the frame is {ROWOF("nine")}. {COUNTED("nine", "figures")} {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 35. mediation fails ----------
bg = B(SB, OM)
add(35, f"""A plain scene on {art(bg)} {bg} background with no named cast in it at all. {TABLE} stands across the centre of the frame. One single plain figure stands at the left end of it and one single plain figure stands at the right end of it, both facing the viewer. {TABLE_FIXED} {COUNTED("two", "figures")} {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 36. October 2025: we accept the conditions ----------
bg = B("DEEP PLUM")
add(36, f"""A plain scene on {art(bg)} {bg} background. {BUILDING2} stands on the left of the frame. Standing on the right of the frame, facing it across a clear gap of background, is {TRIO} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 37. December 2025: the fan events run with six ----------
bg = B(SB)
add(37, f"""A plain scene on {art(bg)} {bg} background with no named cast in it at all. Running along the bottom of the frame is {STAGE} Standing on top of it is {ROWOF("six")}. {COUNTED("six", "figures")} {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 38. January 2026: the eighth album, with six ----------
bg = B(SI)
add(38, f"""A plain scene on {art(bg)} {bg} background with no named cast in it at all. Lying in the centre of the frame is {RECORD} Standing behind it, with a clear gap of background between, is {ROWOF("six")}. {COUNTED("six", "figures")} {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 39. the group went ahead without a third of itself ----------
bg = B(SB, "DEEP PLUM")
add(39, f"""A plain scene on {art(bg)} {bg} background. Running along the bottom of the frame is {STAGE} with nothing standing on top of it at all. Standing on the background beside it, off to one side and clearly not on the platform, is {TRIO} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 40. it was not his label in any meaningful sense ----------
bg = B()
add(40, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. Standing alone in the centre of the frame, drawn noticeably larger than usual, is {BUILDING2} There is nothing else anywhere in the frame at all. {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 41. May 2024: absorbed, and a new largest shareholder ----------
bg = B()
add(41, f"""A plain scene on {art(bg)} {bg} background with no named cast in it at all. {BUILDING2} stands on the left of the frame. One single plain figure stands on the right of the frame facing the viewer, separated from the building by a clear gap of background. {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 42. somebody else is holding the controls ----------
bg = B("DEEP PLUM")
add(42, f"""A plain scene on {art(bg)} {bg} background. {BUILDING2} stands on the far left of the frame, drawn noticeably larger than usual. Standing on the far right of the frame, well away from it across a wide clear gap of empty background, is {TRIO} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 43. April 2026: notice of termination ----------
bg = B(SB)
add(43, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. {BUILDING2} stands on the right of the frame. Lying on the left of the frame, with a clear gap of background between them, is {ENVELOPE} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 44. September: they go to court ----------
bg = B("DEEP PLUM")
add(44, f"""A plain scene on {art(bg)} {bg} background. Standing in the centre of the frame is {TRIO} Lying on the background in front of them, with a clear gap between, is {GAVEL} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 45. 15 September 2026: the contracts are suspended ----------
bg = B(SB)
add(45, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. {GAVEL} lies on the left of the frame. Lying on the right of the frame, with a clear gap of background between them, is {AGREEMENT} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 46. revenue generated, nothing paid ----------
bg = B()
add(46, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. Standing alone in the centre of the frame, drawn noticeably larger than usual, is {CHART} There is nothing else anywhere in the frame at all. {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 47. the detail that separates the two verdicts ----------
bg = B(SB, OM, "DEEP PLUM")
add(47, f"""A plain scene on {art(bg)} {bg} background. {TABLE} stands across the centre of the frame. Standing behind it on the left side is {TRIO} Standing on the right side of the table is {CHAIR} with nobody on it and no figure anywhere near it. {TABLE_FIXED} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 48. over in under ten minutes ----------
bg = B(SB, OM)
add(48, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. {TABLE} stands across the centre of the frame with {CHAIR} standing empty on one side of it and nothing at all standing on the other side. {TABLE_FIXED} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 49. a separate matter: the indictment ----------
bg = B()
add(49, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. {BUILDING2} stands on the left of the frame. Lying on the right of the frame, with a clear gap of background between them, is {GAVEL} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 50. she denied all of the charges ----------
bg = B(SI)
add(50, f"""A plain scene on {art(bg)} {bg} background with no named cast in it at all. One single plain figure stands on the left of the frame facing the viewer. Floating on the right of the frame, with a clear gap of background between them, is {BUBBLE("empty inside with nothing drawn in it")}. {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 51. an indictment is not a verdict ----------
bg = B(SI)
add(51, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. Standing on the left of the frame is {QMARK}. Lying on the right of the frame, with a clear gap of background between them, is {GAVEL} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 52. two rulings, side by side ----------
bg = B(SB, OM)
add(52, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. {TABLE} stands on the left half of the frame with {CHAIR} standing on each of its two sides. A second table exactly like it stands on the right half of the frame with one single chair exactly like those on one side only and nothing at all on its other side. {TABLE_FIXED} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 53. the proof sat where they could not reach it ----------
bg = B(SB)
add(53, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. {BUILDING} stands in the centre of the frame, drawn noticeably larger than usual, with {AGREEMENT} lying small on the background close beside it. {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 54. nobody contested it ----------
bg = B(OM)
add(54, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. Standing alone in the exact centre of the frame is {CHAIR} There is nothing else anywhere in the frame at all. {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 55. who held the paperwork and who turned up ----------
bg = B(SB, OM)
add(55, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. {TABLE} stands across the centre of the frame with {AGREEMENT} lying flat on top of it. {TABLE_FIXED} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 56. the evidence lives with the company ----------
bg = B(SB)
add(56, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. {BUILDING} stands on the right of the frame. Lying on the background directly beneath it is {AGREEMENT} tucked close against the base of the building with no gap between them. {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 57. usually filed as a victory ----------
bg = B(SB, "DEEP PLUM")
add(57, f"""A plain scene on {art(bg)} {bg} background. Running along the bottom of the frame is {STAGE} Standing together on top of it is {TRIO} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 58. a second contract, with a second company ----------
bg = B(SB)
add(58, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. {BUILDING2} stands on the left of the frame. Lying on the right of the frame, with a clear gap of background between them, is {AGREEMENT} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 59. independence meant more holders, not fewer ----------
bg = B("DEEP PLUM")
add(59, f"""A plain scene on {art(bg)} {bg} background. Standing in the exact centre of the frame is {TRIO} {BUILDING} stands close on their left and {BUILDING2} stands close on their right, both drawn noticeably larger than the figures and both pressing in toward them with only a narrow gap of background on either side. {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 60. free to work, and still shut out ----------
bg = B(WT, "DEEP PLUM")
add(60, f"""A plain scene on {art(bg)} {bg} background. Standing on the left of the frame is {TRIO} Standing on the right of the frame, with a clear gap of background between them, is {DOORWAY} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 61. back on a stage with the other six ----------
bg = B(SB)
add(61, f"""A plain scene on {art(bg)} {bg} background with no named cast in it at all. Running along the bottom of the frame is {STAGE} Standing on top of it is {ROWOF("six")}, leaving a clear empty space at one end of the platform with nobody standing in it. {COUNTED("six", "figures")} {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 62. a judge can void a contract ----------
bg = B(SB)
add(62, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. {GAVEL} lies on the left of the frame. Lying on the right of the frame, with a clear gap of background between them, is {AGREEMENT} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 63. only one party can give the group back ----------
bg = B()
add(63, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. Standing alone in the exact centre of the frame, drawn noticeably larger than usual, is {BUILDING} There is nothing else anywhere in the frame at all. {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 64. a group cannot assemble without the signatures ----------
bg = B(SB)
add(64, f"""A plain scene on {art(bg)} {bg} background with no named cast in it at all. Standing across the centre of the frame is {ROWOF("nine")}. Lying on the background in front of them is {AGREEMENT} {COUNTED("nine", "figures")} {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 65. eighteen years, decided by a document about percentages ----------
bg = B(SB, "DEEP PLUM")
add(65, f"""A plain scene on {art(bg)} {bg} background. Standing on the left of the frame is {TRIO} Lying on the right of the frame, with a clear gap of background between them, is {AGREEMENT} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 66. the question to the audience ----------
bg = B(SI)
add(66, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. Standing alone in the centre of the frame, drawn noticeably larger than usual, is {QMARK}. There is nothing else anywhere in the frame at all. {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 67. BOOKEND: the same picture as frame 1 / sign-off window ----------
# Pinned to scene 1's background, not picked. docs/fixed-grid-mode.md: a grid
# will not produce a bookend unless it is written as one. The audit asserts
# scene 1 and this scene are the same composition.
bg = BOOKEND_BG; _last[0] = bg
assert bg != S[-1][2], "bookend must differ from the preceding frame's ground"
add(67, f"""A plain scene on {art(bg)} {bg} background. Standing together in the exact centre of the frame is {TRIO} {TABLE} stands on the far left of the frame, and a second table exactly like it stands on the far right, with a clear gap of background between each table and the figures. {TABLE_FIXED} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")
