# -*- coding: utf-8 -*-
# 60 fixed-grid scenes, one per 10s window (docs/fixed-grid-mode.md).
# Frame N starts at (N-1)*10s. Timestamps are DERIVED, not typed.
#
# THE DEVICE: TWO STACKED PLATFORMS. The script names them - the FIRST STAGE is
# the group, the SECOND STAGE is everything built outside it - so the frames
# stack them literally, and which of three pictures a frame is carries the arc:
#
#   SEPARATE  the smaller platform ALONE, soloist on it, nothing underneath.
#             What everyone thought was true. Used BEFORE the collapse.
#   GONE      the wide platform ONLY, soloist on it beside the other three,
#             the smaller platform absent. Used AFTER the collapse.
#   RESTING   the smaller platform sitting ON the wide one. The reveal: it was
#             never free-standing. Used only at the end.
#
# The three are mutually exclusive and RESTING may not appear before the
# reveal; gen_scenes.py asserts both, so the argument is readable off the
# frames in order with the sound off.
#
# DELIBERATELY NOT THE SIBLING'S SPINE. projects/key-six-month-tariff is built
# on THE SIX-SQUARE BAR - six equal squares standing for the six-month tariff,
# drawn identically for two people because that identity was its argument. It
# is not defined in clauses.py and a scene reaching for it raises NameError.
#
# THIS VIDEO TOUCHES AN OPEN CRIMINAL INVESTIGATION. Nothing here depicts the
# medical matter, a courtroom, a verdict, handcuffs, police, or any person in
# distress. The investigation beat is drawn as a company building and a closed
# door and nothing else, and the audit greps every scene for that vocabulary.
import re
from clauses import *

S = []
def mmss(n):
    s = (n - 1) * 10
    return f"{s // 60}:{s % 60:02d}"
_OPENERS = (r"Floating|Lying|Standing|Resting|Sitting|There is|There are no words|There are|"
            r"Count them|Above|Below|The rest of|The entire|The wide|The smaller|The three|"
            r"A plain|A second|One single|THE ROW|THIS IS|THE TWO PLATFORMS|EVERY FIGURE|"
            r"EVERY OBJECT|RESERVED COLOURS|This scene contains|THE [A-Z]+ BACKGROUND")
def _punctuate(t):
    return re.sub(r"(?<=[a-z0-9]) (?=(?:" + _OPENERS + r"))", ". ", t)
def add(n, body): S.append((n, mmss(n), _punctuate(" ".join(body.split()))))

PALETTE = ["WARM CREAM", "SAND BEIGE", "OATMEAL", "WARM TAUPE", "SOFT IVORY", "PALE STONE"]
_i = [0]; _last = [None]
def B(*avoid):
    for _ in range(len(PALETTE) * 2):
        c = PALETTE[_i[0] % len(PALETTE)]; _i[0] += 1
        if c not in avoid and c != _last[0]:
            _last[0] = c; return c
    raise RuntimeError("no background available")
def art(c): return "an" if c[0] in "AEIOU" else "a"
WC = "WARM CREAM"

# ---- the three invariant pictures, asserted byte-identical wherever used ----
SEPARATE_FIXED = ("THIS IS A SEPARATE PICTURE: the smaller platform stands on its own with nothing "
                  "underneath it and no wide floor platform anywhere in this frame.")
GONE_FIXED = ("THIS IS A GROUND PICTURE: there is only the wide low platform, standing flat on the "
              "ground, and NO smaller platform anywhere in this frame at all.")
RESTING_FIXED = ("THIS IS A STACKED PICTURE: the smaller platform sits directly on top of the wide low "
                 "platform, touching it, with the wide one carrying its whole weight.")

# ---------- 1. BOOKEND: the soloist up on his own stage ----------
bg = B(WC); BOOKEND_BG = bg
add(1, f"""A plain scene on {art(bg)} {bg} background. {UPPER} stands in the middle of the frame with {SOLOIST} standing alone on top of it. There is nothing underneath it and nothing else anywhere in the frame. {SEPARATE_FIXED} {STAGES_FIXED} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 2. the weekly show, the flat, the breakfast ----------
bg = B()
add(2, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. {SCREEN} stands on the left of the frame. {GARMENT} hangs on the right of the frame, with a clear gap of background between them. {NOOBJ()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 3. build a career outside the group ----------
bg = B(WC)
add(3, f"""A plain scene on {art(bg)} {bg} background. {UPPER} stands on the right of the frame with {SOLOIST} standing alone on top of it. The whole left half of the frame is completely empty background with nothing in it at all. {SEPARATE_FIXED} {STAGES_FIXED} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 4. seventeen years, and then December ----------
bg = B()
add(4, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. {SCREEN} stands on the left of the frame, {GARMENT} hangs in the middle, and lying flat on the right is {DISC} {COUNTED("three", "objects in a row")} {NOOBJ()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 5. all of it gone inside two weeks ----------
bg = B()
add(5, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. Lying flat alone in the exact centre of the frame is {DISC} The rest of the frame is completely empty background with nothing else in it at all. {NOOBJ()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 6. BRANDED INTRO window ----------
bg = B()
add(6, f"""A plain scene on {art(bg)} {bg} background. Across the middle of the frame is {ROWOF("four", ", all facing the viewer")}. {COUNTED("four", "small figures")} {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 7. the first stage: the group's own schedule ----------
bg = B(WC)
add(7, f"""A plain scene on {art(bg)} {bg} background. {STAGE} sits across the middle of the frame with {MEMBERS("all three standing together on top of it facing the viewer")}. {GONE_FIXED} {STAGES_FIXED} {COUNTED("three", "figures on the platform")} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 8. the second stage is everything else ----------
bg = B(WC)
add(8, f"""A plain scene on {art(bg)} {bg} background. {UPPER} stands in the middle of the frame with {SOLOIST} standing alone on top of it. There is nothing underneath it at all. {SEPARATE_FIXED} {STAGES_FIXED} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 9. very few end up with one that holds weight ----------
bg = B(WC)
add(9, f"""A plain scene on {art(bg)} {bg} background. {UPPER} stands on the left of the frame with one single unnamed figure standing on top of it. A second platform exactly like it stands on the right of the frame with nobody on it and nothing on it. {SEPARATE_FIXED} {STAGES_FIXED} {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 10. guest spots and a brand deal, and it evaporates ----------
bg = B()
add(10, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. {GARMENT} hangs alone on the far left of the frame. The rest of the frame is completely empty background with nothing in it at all. {NOOBJ()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 11. part one: built from inside the group ----------
bg = B(WC)
add(11, f"""A plain scene on {art(bg)} {bg} background. {STAGE} sits across the middle of the frame. Standing together on top of it are {MEMBERS("all three standing shoulder to shoulder facing the viewer")}, and {SOLOIST} standing beside them on the same platform. {GONE_FIXED} {STAGES_FIXED} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 12. debut 2008, first acting work 2012 ----------
bg = B(WC)
add(12, f"""A plain scene on {art(bg)} {bg} background. {STAGE} sits across the middle of the frame with {MEMBERS("all three standing on top of it facing the viewer")}, and {SOLOIST} standing on the same platform at one end of the row. {GONE_FIXED} {STAGES_FIXED} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 13. the musicals, one after another ----------
bg = B()
add(13, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. Standing side by side in a single even row across the middle of the frame are three separate screens, each one {SCREEN} {COUNTED("three", "screens")} {NOOBJ()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 14. 2015: he starts designing ----------
bg = B("CORAL RED")
add(14, f"""A plain scene on {art(bg)} {bg} background. Standing on the left of the frame is {SOLOIST}, facing right. {GARMENT} hangs on the right of the frame, with a clear gap of background between them. {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 15. he designed the group's own costumes ----------
bg = B("CORAL RED", "MUTED TEAL")
add(15, f"""A plain scene on {art(bg)} {bg} background. Standing on the left of the frame is {SOLOIST}, facing right. On the right of the frame are {MEMBERS("all three standing shoulder to shoulder facing him")}. {GARMENT} hangs in the gap between them. {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 16. not separate from the group - a job inside it ----------
bg = B(WC, "CORAL RED", "MUTED TEAL")
add(16, f"""A plain scene on {art(bg)} {bg} background. {STAGE} sits across the middle of the frame. Standing on top of it are {MEMBERS("all three standing shoulder to shoulder facing the viewer")}, with {SOLOIST} standing beside them on the same platform, and {GARMENT} hanging on the platform at the far end. {GONE_FIXED} {STAGES_FIXED} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 17. an extension of the first, not an escape ----------
bg = B(WC)
add(17, f"""A plain scene on {art(bg)} {bg} background. {STAGE} sits across the middle of the frame with {SOLOIST} standing alone on top of it. {GONE_FIXED} {STAGES_FIXED} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 18. part two: television ----------
bg = B()
add(18, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. {SCREEN} stands alone in the exact centre of the frame. There is nothing else anywhere in the frame at all. {NOOBJ()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 19. the military, and then rebuilding ----------
bg = B("CORAL RED")
add(19, f"""A plain scene on {art(bg)} {bg} background. Standing alone on the left of the frame is {SOLOIST}, facing right. {SCREEN} stands on the far right of the frame, with a wide clear gap of background between them. {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 20. discharged, and back on the show ----------
bg = B("CORAL RED")
add(20, f"""A plain scene on {art(bg)} {bg} background. Standing in the exact centre of the frame is {SOLOIST}, with {SCREEN} standing on the ground directly beside him. {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 21. the second show, cameras in the flat ----------
bg = B()
add(21, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. Standing side by side in the middle of the frame are two separate screens, each one {SCREEN} {COUNTED("two", "screens")} {NOOBJ()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 22. he stopped being a member and became just Key ----------
bg = B(WC)
add(22, f"""A plain scene on {art(bg)} {bg} background. {UPPER} stands in the middle of the frame with {SOLOIST} standing alone on top of it, and {SCREEN} standing on the platform beside him. There is nothing underneath the platform at all. {SEPARATE_FIXED} {STAGES_FIXED} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 23. best case: it survives any schedule ----------
bg = B(WC)
add(23, f"""A plain scene on {art(bg)} {bg} background. {UPPER} stands on the left of the frame with {SOLOIST} standing alone on top of it. The right half of the frame is completely empty background. {SEPARATE_FIXED} {STAGES_FIXED} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 24. worst case: it lives inside things you do not own ----------
bg = B()
add(24, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. {BUILDING} stands on the left of the frame. {SCREEN} stands on the right of the frame, with a clear gap of background between them. {NOOBJ()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 25. part three: the records ----------
bg = B(WC)
add(25, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. Lying flat in the middle of the frame is {DISC} Floating in the air above it is {NOTE} {NOOBJ()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 26. one a year, short records and full ones ----------
bg = B(WC)
add(26, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. Lying side by side in a single even row across the middle of the frame are five separate flat circles, each one {DISC} {COUNTED("five", "flat circles")} {NOOBJ()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 27. touring on his own name ----------
bg = B(WC)
add(27, f"""A plain scene on {art(bg)} {bg} background. {UPPER} stands in the middle of the frame with {SOLOIST} standing alone on top of it. Floating in the air above him is {NOTE} There is nothing underneath the platform. {SEPARATE_FIXED} {STAGES_FIXED} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 28. six cities he had never toured ----------
bg = B()
add(28, f"""A plain scene on {art(bg)} {bg} background. Across the middle of the frame is {ROWOF("six", ", all facing the viewer")}. {COUNTED("six", "small figures")} {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 29. three pillars, all standing ----------
bg = B(WC)
add(29, f"""A plain scene on {art(bg)} {bg} background. {UPPER} stands in the middle of the frame with {SOLOIST} standing alone on top of it. Standing on the platform beside him is {SCREEN}, and hanging beside that is {GARMENT}, and lying flat at his feet is {DISC} {SEPARATE_FIXED} {STAGES_FIXED} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 30. this is the thing idols are told to build ----------
bg = B(WC)
add(30, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. {UPPER} stands in the middle of the frame with nobody on it. Standing on top of it are {SCREEN} and {GARMENT} side by side, with {DISC} lying flat between them. {SEPARATE_FIXED} {STAGES_FIXED} {NOOBJ()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 31. December 2025: the other name comes up first ----------
bg = B()
add(31, f"""A plain scene on {art(bg)} {bg} background. Standing alone on the left of the frame is one single unnamed figure, facing right. The whole right half of the frame is completely empty background with nothing in it at all. {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 32. his name follows, through the company ----------
bg = B("CORAL RED")
add(32, f"""A plain scene on {art(bg)} {bg} background. {BUILDING} stands on the left of the frame. Standing on the right of the frame, with a clear gap of background between them, is {SOLOIST}, facing the building. {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 33. he said he had not known ----------
bg = B("CORAL RED")
add(33, f"""A plain scene on {art(bg)} {bg} background. Standing alone in the exact centre of the frame is {SOLOIST}. There is nothing else anywhere in the frame at all. {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 34. he finished the tour, then he was gone ----------
bg = B(WC)
add(34, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. {UPPER} stands in the middle of the frame with nobody on it and nothing on it at all. There is nothing underneath it. {SEPARATE_FIXED} {STAGES_FIXED} {NOOBJ()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 35. both shows, and an investigation ----------
bg = B()
add(35, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. Standing side by side in the middle of the frame are two separate screens, each one {SCREEN}, and both of their faces are completely blank. {BUILDING} stands on the far right of the frame. {NOOBJ()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 36. THE INVESTIGATION. A building and a closed door, nothing else.
# 01-factcheck.md: this is an open criminal matter. No courtroom, no verdict,
# no police, no handcuffs, nobody in distress.
bg = B()
add(36, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. {BUILDING} stands alone in the exact centre of the frame. There is nothing else anywhere in the frame at all. {NOOBJ()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 37. the question is what they knew ----------
bg = B()
add(37, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. {BUILDING} stands on the left of the frame. {SCREEN} stands on the right of the frame with its face completely blank, with a wide clear gap of background between them. {NOOBJ()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 38. nothing has been proven ----------
bg = B("CORAL RED")
add(38, f"""A plain scene on {art(bg)} {bg} background. Standing alone in the exact centre of the frame is {SOLOIST}, square to the viewer. The whole rest of the frame is completely empty background. {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 39. the show lists him as a former member ----------
bg = B()
add(39, f"""A plain scene on {art(bg)} {bg} background. {SCREEN} stands on the left of the frame. On the right of the frame is {ROWOF("three", ", all facing the viewer")}, with a clear gap of background between the screen and the row. {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 40. the programme carries on ----------
bg = B()
add(40, f"""A plain scene on {art(bg)} {bg} background. {SCREEN} stands in the middle of the frame. Standing on either side of it are two single unnamed figures, both facing the viewer. {COUNTED("two", "figures")} {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 41. a seat is a seat ----------
bg = B()
add(41, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. {SCREEN} stands alone in the exact centre of the frame with its face completely blank. There is nothing else anywhere in the frame at all. {NOOBJ()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 42. the format survives the people in it ----------
bg = B()
add(42, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. Standing side by side in a single even row across the middle of the frame are three separate screens, each one {SCREEN} {COUNTED("three", "screens")} {NOOBJ()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 43. six months later, he came back ----------
bg = B(WC)
add(43, f"""A plain scene on {art(bg)} {bg} background. {STAGE} sits across the middle of the frame with {SOLOIST} standing alone on top of it. {GONE_FIXED} {STAGES_FIXED} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 44. not a variety show, not a single - the group ----------
bg = B(WC, "CORAL RED", "MUTED TEAL")
add(44, f"""A plain scene on {art(bg)} {bg} background. {STAGE} sits across the middle of the frame. Standing on top of it are {MEMBERS("all three standing shoulder to shoulder facing the viewer")}, with {SOLOIST} standing beside them on the same platform. {GONE_FIXED} {STAGES_FIXED} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 45. the weathercaster, reading out the dates ----------
bg = B("CORAL RED")
add(45, f"""A plain scene on {art(bg)} {bg} background. Standing in the exact centre of the frame is {SOLOIST}, with {SCREEN} standing on the ground directly behind him. {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 46. the reaction was split ----------
bg = B()
add(46, f"""A plain scene on {art(bg)} {bg} background. Standing in a tight group on the far left of the frame are three single unnamed figures facing right. Standing in a second tight group on the far right are three more unnamed figures facing left, with a wide clear gap of empty background between the two groups. {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 47. doesn't that prove the opposite? ----------
bg = B(WC)
add(47, f"""A plain scene on {art(bg)} {bg} background. {UPPER} stands in the middle of the frame with {SOLOIST} standing alone on top of it, and nothing underneath it at all. {SEPARATE_FIXED} {STAGES_FIXED} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 48. remember part one ----------
bg = B(WC, "CORAL RED", "MUTED TEAL")
add(48, f"""A plain scene on {art(bg)} {bg} background. {STAGE} sits across the middle of the frame with {MEMBERS("all three standing on top of it facing the viewer")}, and {SOLOIST} standing beside them on the same platform. {GONE_FIXED} {STAGES_FIXED} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 49. it was built OUT of the group. THE REVEAL BEGINS ----------
bg = B(WC, "CORAL RED")
add(49, f"""A plain scene on {art(bg)} {bg} background. {STAGE} sits across the middle of the frame, and {UPPER} sits directly on top of it, resting on it and touching it. {SOLOIST} stands on top of the smaller platform. {RESTING_FIXED} {STAGES_FIXED} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 50. the costumes, the camera, the audience ----------
bg = B(WC)
add(50, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. {STAGE} sits across the middle of the frame, and {UPPER} sits directly on top of it, touching it. Standing on the smaller platform are {SCREEN} and {GARMENT} side by side. {RESTING_FIXED} {STAGES_FIXED} {NOOBJ()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 51. the audience had been following him for years ----------
bg = B(WC, "CORAL RED")
add(51, f"""A plain scene on {art(bg)} {bg} background. {STAGE} sits across the middle of the frame with {UPPER} sitting directly on top of it and touching it, and {SOLOIST} standing on the smaller platform. Across the bottom of the frame, on the ground below and well clear of both, is {ROWOF("four", ", all of them facing the platforms with their backs to the viewer")}. {RESTING_FIXED} {STAGES_FIXED} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 52. the first stage was still standing underneath ----------
bg = B(WC, "CORAL RED", "MUTED TEAL")
add(52, f"""A plain scene on {art(bg)} {bg} background. {STAGE} sits across the middle of the frame with {MEMBERS("all three standing on top of it facing the viewer")}, and {SOLOIST} standing beside them on the same platform. The smaller platform is gone and nothing stands above them. {GONE_FIXED} {STAGES_FIXED} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 53. idols are told to build a brand as insurance ----------
bg = B(WC)
add(53, f"""A plain scene on {art(bg)} {bg} background. {UPPER} stands on the left of the frame with one single unnamed figure standing on top of it and nothing underneath. A second platform exactly like it stands on the right with another unnamed figure on top of it and nothing underneath. {SEPARATE_FIXED} {STAGES_FIXED} {COUNTED("two", "figures")} {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 54. the group gets treated as the temporary thing ----------
bg = B(WC)
add(54, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. {STAGE} sits across the middle of the frame with nobody on it and nothing on it at all. {GONE_FIXED} {STAGES_FIXED} {NOOBJ()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 55. his story turns that upside down ----------
bg = B(WC, "CORAL RED")
add(55, f"""A plain scene on {art(bg)} {bg} background. {STAGE} sits across the middle of the frame with {UPPER} sitting directly on top of it and touching it, and {SOLOIST} standing on the smaller platform. {RESTING_FIXED} {STAGES_FIXED} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 56. the brand went in two weeks. the group held ----------
bg = B(WC, "CORAL RED", "MUTED TEAL")
add(56, f"""A plain scene on {art(bg)} {bg} background. {STAGE} sits across the middle of the frame with {MEMBERS("all three standing on top of it facing the viewer")}, and {SOLOIST} standing beside them on the same platform. {GONE_FIXED} {STAGES_FIXED} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 57. the second stage has not come back ----------
bg = B(WC)
add(57, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. {STAGE} sits across the middle of the frame with nothing on top of it. Lying flat on the ground in front of it is {DISC} {GONE_FIXED} {STAGES_FIXED} {NOOBJ()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 58. an idol who outgrew his group ----------
bg = B(WC)
add(58, f"""A plain scene on {art(bg)} {bg} background. {UPPER} stands in the middle of the frame with {SOLOIST} standing alone on top of it and nothing underneath it. {SEPARATE_FIXED} {STAGES_FIXED} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 59. the group was the reason the rest was possible ----------
bg = B(WC, "CORAL RED", "MUTED TEAL", BOOKEND_BG)
add(59, f"""A plain scene on {art(bg)} {bg} background. {STAGE} sits across the middle of the frame with {MEMBERS("all three standing on top of it facing the viewer")}, and {UPPER} sitting directly on top of the wide platform beside them, touching it, with {SOLOIST} standing on the smaller one. {RESTING_FIXED} {STAGES_FIXED} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 60. BOOKEND: the same picture as scene 1 ----------
# Pinned to scene 1's background. docs/fixed-grid-mode.md: read a bookend's
# second occurrence by eye regardless - a byte-identical prompt does not
# guarantee a matching render.
bg = BOOKEND_BG; _last[0] = bg
add(60, f"""A plain scene on {art(bg)} {bg} background. {UPPER} stands in the middle of the frame with {SOLOIST} standing alone on top of it. There is nothing underneath it and nothing else anywhere in the frame. {SEPARATE_FIXED} {STAGES_FIXED} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")
