# -*- coding: utf-8 -*-
# 62 fixed-grid scenes, one per 10s window (docs/fixed-grid-mode.md).
# Frame N starts at (N-1)*10s. Timestamps are DERIVED, not typed.
#
# THE DEVICE: POSTURE AND HEIGHT. The script's argument is that comfort in idol
# music arrives as an INSTRUCTION and his arrived as PERMISSION, so the frames
# carry the difference bodily:
#
#   INSTRUCTION = a figure RAISED on the platform, arms up, a speech bubble
#                 over it, people below looking up.
#   PERMISSION  = a figure SEATED on the low bench at ground level, no bubble,
#                 nobody raised, nothing above it.
#
# Neither composition is ever mixed with the other and the audit counts both,
# so the argument is readable off the pictures with the sound off.
#
# DELIBERATELY NOT THE SIBLINGS' STAGING. jonghyun-reply-songs (shipped
# YESTERDAY) is built on which direction an envelope travels between two
# standing figures; jonghyun-blue-night on a brick wall, a four-slot rack and a
# gold room outline. Those constants are not defined in clauses.py at all, so a
# scene reaching for one raises NameError. Three videos on one radio show have
# to look like three videos.
#
# THE SEATED FIGURE IS UPRIGHT. 01-factcheck.md carries the handling rules
# forward for the third time and the bench is the one new object that could
# break them: sitting here means rest, never collapse. The audit greps every
# scene for slump/hunch/curl vocabulary and refuses to build if any appears.
import re
from clauses import *

S = []
def mmss(n):
    s = (n - 1) * 10
    return f"{s // 60}:{s % 60:02d}"

_OPENERS = (r"Floating|Lying|Standing|Sitting|Seated|There is|There are no words|There are|"
            r"Count them|Mounted|Resting|Beneath|Above|The rest of|The entire space|The figure|"
            r"A plain|A second|One single|THE ROW|THIS IS|THE BENCH IS|EVERY FIGURE|EVERY OBJECT|"
            r"RESERVED COLOURS|This scene contains|THE [A-Z]+ BACKGROUND")
def _punctuate(t):
    return re.sub(r"(?<=[a-z0-9]) (?=(?:" + _OPENERS + r"))", ". ", t)

# NOT CAPITALISED ON PURPOSE. An object constant interpolated at the start of a
# sentence arrives lowercase ("one plain low flat bench stands..."). Lifting
# that first letter was tried and reverted: the audit matches the inherited
# constants BYTE-EXACTLY against jonghyun-reply-songs, and rewriting their first
# character breaks every one of those assertions. The byte-identity guarantee is
# worth far more than the capital - yesterday's video shipped 77 correct frames
# carrying the same wart, so it demonstrably does not affect what gets drawn.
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

WC, SB, OM, WT, SI, PS = ("WARM CREAM", "SAND BEIGE", "OATMEAL",
                          "WARM TAUPE", "SOFT IVORY", "PALE STONE")

# ---- the two invariant compositions, asserted byte-identical wherever used ----
INSTRUCT_FIXED = ("THIS IS AN INSTRUCTION PICTURE: the raised figure stands high on the platform with "
                  "both arms lifted above its head, everybody else stands on the ground below looking "
                  "up at it, and there is NO bench anywhere in this frame.")
PERMIT_FIXED = ("THIS IS A PERMISSION PICTURE: every figure is at ground level, nobody is raised above "
                "anybody else, there is NO speech bubble and NO platform anywhere in this frame, and "
                "nobody has their arms lifted.")

# ---------- 1. BOOKEND: a stage, and the thousands in front of it ----------
bg = B(WC); BOOKEND_BG = bg
add(1, f"""A plain scene on {art(bg)} {bg} background. {STAGE} sits across the upper middle of the frame with one single unnamed figure standing alone on top of it. Across the bottom of the frame, below and well clear of it, is {ROWOF("six", ", all of them facing the platform with their backs to the viewer")}. {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 2. one person, awake past midnight ----------
bg = B()
add(2, f"""A plain scene on {art(bg)} {bg} background. {BENCH} stands alone in the exact centre of the frame with one single unnamed figure {SEATED}. There is nothing else anywhere in the frame at all. {BENCH_FIXED} {PERMIT_FIXED} {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 3. the easy answer: a great voice ----------
bg = B("CORNFLOWER BLUE")
add(3, f"""A plain scene on {art(bg)} {bg} background. Standing alone in the exact centre of the frame is {HOST}, with {MIC} standing on the ground directly in front of him. {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 4. a ten year old ballad on a bad night ----------
bg = B(WC)
add(4, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. Lying flat in the middle of the frame is {DISC} Floating in the air above it, with a clear gap of background between them, is {NOTE} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 5. BRANDED INTRO window ----------
bg = B()
add(5, f"""A plain scene on {art(bg)} {bg} background. Across the middle of the frame is {ROWOF("four", ", all facing the viewer")}. {COUNTED("four", "small figures")} {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 6. where these songs came from ----------
bg = B()
add(6, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. Lying flat on the left of the frame is {ENVELOPE} Floating in the air on the right of the frame, with a wide clear gap of background between them, is {NOTE} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 7. hosting since February 2014 ----------
bg = B("CORNFLOWER BLUE")
add(7, f"""A plain scene on {art(bg)} {bg} background. Standing alone in the exact centre of the frame is {HOST}, with {MIC} on the ground in front of him and {LAMP_LIT} mounted on the wall directly above him. {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 8. then he changed the format ----------
bg = B("CORNFLOWER BLUE")
add(8, f"""A plain scene on {art(bg)} {bg} background. Standing on the left of the frame facing right is {HOST}. Lying on the ground on the right of the frame, with a clear gap of background between them, are three separate envelopes side by side, each one {ENVELOPE} {COUNTED("three", "envelopes")} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 9. treat the show like your diary ----------
bg = B()
add(9, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. Lying side by side in a single even row across the middle of the frame are five separate envelopes, each one {ENVELOPE} {MIC} stands on the ground directly behind the row. {COUNTED("five", "envelopes")} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 10. "Like You", 8 July 2014 ----------
bg = B()
add(10, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. Lying flat on the left of the frame is {ENVELOPE} Floating in the air on the right of the frame is {NOTE} {MIC} stands on the ground between the two of them. {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 11. you would expect his side of it ----------
bg = B()
add(11, f"""A plain scene on {art(bg)} {bg} background. One single unnamed figure stands on the left of the frame facing right, holding {ENVELOPE} in both hands in front of itself. The entire right half of the frame is completely empty background with nothing in it at all. {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 12. he reached for the other person ----------
bg = B("CORNFLOWER BLUE")
add(12, f"""A plain scene on {art(bg)} {bg} background. Standing on the left of the frame facing right is {HOST}. Standing in the middle of the frame facing him is one single unnamed figure holding {ENVELOPE} in both hands. Standing alone at the far right edge of the frame, facing the viewer and well apart from the other two, is a second unnamed figure with empty hands. {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 13. imagining the one who did not write ----------
bg = B()
add(13, f"""A plain scene on {art(bg)} {bg} background. One single unnamed figure stands alone on the right of the frame facing left with its arms at its sides. The whole left half of the frame is completely empty background. {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 14. the easy explanation: the group ----------
bg = B()
add(14, f"""A plain scene on {art(bg)} {bg} background. Across the middle of the frame is {ROWOF("five", ", all facing the viewer")}. {COUNTED("five", "small figures")} {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 15. two decades of listening ----------
bg = B(WC)
add(15, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. Lying side by side in a single even row across the middle of the frame are four separate flat circles, each one {DISC} {COUNTED("four", "flat circles")} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 16. THE DEATH SENTENCE. NO FIGURE, BY DESIGN ----------
# 01-factcheck.md: nothing depicts or alludes to his death, and this window
# carries that clause. It draws one record and nothing else - no person, no
# empty bench, no unlit lamp, nothing that would read as a memorial.
bg = B(WC)
add(16, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. Lying flat in the exact centre of the frame is {DISC} There is nothing else anywhere in the frame at all. {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 17. so isn't that the whole answer? ----------
bg = B()
add(17, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. Floating alone in the exact centre of the frame is {NOTE} There is nothing else anywhere in the frame at all. {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 18. Story Op One, September 2015 ----------
bg = B(WC)
add(18, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. Lying flat in the middle of the frame is {DISC} Lying beside it on the left, with a clear gap of background between them, is {ENVELOPE} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 19. received as comfort straight away ----------
bg = B()
add(19, f"""A plain scene on {art(bg)} {bg} background. {BENCH} stands across the middle of the frame with two single unnamed figures sitting side by side on it, each one {SEATED} {BENCH_FIXED} {PERMIT_FIXED} {COUNTED("two", "figures on the bench")} {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 20. the award, 29 December 2015 ----------
bg = B("CORNFLOWER BLUE")
add(20, f"""A plain scene on {art(bg)} {bg} background. Standing in the exact centre of the frame is {HOST}, with {MIC} on the ground in front of him. {BUILDING} stands on the far left of the frame, with a wide clear gap of background between it and him. {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 21. the comfort was the design ----------
bg = B("CORNFLOWER BLUE")
add(21, f"""A plain scene on {art(bg)} {bg} background. Standing alone in the exact centre of the frame is {HOST}, with {LAMP_LIT} mounted on the wall directly above him. {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 22. most idol songs start with a concept ----------
bg = B(WC)
add(22, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. {STAGE} sits across the middle of the frame and is completely bare, with nothing standing on it at all. Lying flat on the ground in front of it is {DISC} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 23. these started with a letter ----------
bg = B()
add(23, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. Lying flat in the exact centre of the frame is {ENVELOPE} There is nothing else anywhere in the frame at all. {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 24. personal to one stranger first ----------
bg = B()
add(24, f"""A plain scene on {art(bg)} {bg} background. One single unnamed figure stands in the exact centre of the frame holding {ENVELOPE} in both hands in front of itself. Floating in the air above its head is {NOTE} {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 25. writing toward whoever needed to hear it ----------
bg = B("CORNFLOWER BLUE")
add(25, f"""A plain scene on {art(bg)} {bg} background. Standing on the left of the frame facing right is {HOST}. Standing on the right of the frame facing left toward him is one single unnamed figure. Floating in the air in the gap between them is {NOTE} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 26. the songs began with the listener ----------
bg = B()
add(26, f"""A plain scene on {art(bg)} {bg} background. {BENCH} stands on the right of the frame with one single unnamed figure {SEATED} Lying flat on the ground on the far left of the frame, with a wide clear gap of background between them, is {ENVELOPE} {BENCH_FIXED} {PERMIT_FIXED} {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 27. why did they outlive the show ----------
bg = B()
add(27, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. {MIC} stands alone on the left of the frame with nobody at it. Floating in the air on the right of the frame, with a wide clear gap of background between them, is {NOTE} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 28. call them permission songs ----------
bg = B()
add(28, f"""A plain scene on {art(bg)} {bg} background. {BENCH} stands alone in the exact centre of the frame with one single unnamed figure {SEATED} There is nothing else anywhere in the frame at all. {BENCH_FIXED} {PERMIT_FIXED} {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 29. comfort arrives as an instruction ----------
bg = B(SI, WC)
add(29, f"""A plain scene on {art(bg)} {bg} background. {PLATFORM} stands in the middle of the frame with one single unnamed figure standing high on top of it with both arms lifted above its head. Above that figure is {BUBBLE(SI, "completely empty inside with nothing drawn in it at all")}. Across the bottom of the frame, on the ground below, is {ROWOF("four", ", all of them facing the platform with their backs to the viewer")}. {INSTRUCT_FIXED} {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 30. the key lifts, the drums come in ----------
bg = B(SI, WC)
add(30, f"""A plain scene on {art(bg)} {bg} background. {PLATFORM} stands in the middle of the frame with one single unnamed figure standing high on top of it with both arms lifted above its head. Above that figure is {BUBBLE(SI, "completely empty inside with nothing drawn in it at all")}. Across the bottom of the frame, on the ground below, is {ROWOF("five", ", all of them facing the platform with their backs to the viewer")}. {INSTRUCT_FIXED} {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 31. a group song needs energy ----------
bg = B(WC)
add(31, f"""A plain scene on {art(bg)} {bg} background. {STAGE} sits across the middle of the frame with {ROWOF("four", ", all standing together on top of it facing the viewer")}. {COUNTED("four", "figures on the platform")} {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 32. the whole form is built to lift ----------
bg = B(SI, WC)
add(32, f"""A plain scene on {art(bg)} {bg} background. {PLATFORM} stands in the middle of the frame with one single unnamed figure standing high on top of it with both arms lifted above its head. Above that figure is {BUBBLE(SI, "completely empty inside with nothing drawn in it at all")}. Across the bottom of the frame, on the ground below, is {ROWOF("six", ", all of them facing the platform with their backs to the viewer")}. {INSTRUCT_FIXED} {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 33. who is listening at two in the morning ----------
bg = B()
add(33, f"""A plain scene on {art(bg)} {bg} background. {BENCH} stands alone on the right of the frame with one single unnamed figure {SEATED} The whole left half of the frame is completely empty background with nothing in it at all. {BENCH_FIXED} {PERMIT_FIXED} {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 34. the song has handed them another task ----------
bg = B(SI, WC)
add(34, f"""A plain scene on {art(bg)} {bg} background. {PLATFORM} stands on the left of the frame with one single unnamed figure standing high on top of it with both arms lifted above its head. Above that figure is {BUBBLE(SI, "completely empty inside with nothing drawn in it at all")}. Standing alone on the ground at the far right of the frame is one more unnamed figure, facing the platform with its back to the viewer. {INSTRUCT_FIXED} {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 35. a permission song takes the task away ----------
bg = B()
add(35, f"""A plain scene on {art(bg)} {bg} background. {BENCH} stands across the middle of the frame with one single unnamed figure {SEATED} There is nothing above the figure and nothing else anywhere in the frame at all. {BENCH_FIXED} {PERMIT_FIXED} {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 36. giving up the ending ----------
bg = B(WC)
add(36, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. {STAGE} sits across the middle of the frame and is completely bare, with nothing standing on it at all. There is nothing else anywhere in the frame at all. {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 37. "End of a Day" ----------
bg = B(WC)
add(37, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. Lying flat in the middle of the frame is {DISC} Floating in the air above it, with a clear gap of background between them, is {NOTE} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 38. the day you got through was enough ----------
bg = B()
add(38, f"""A plain scene on {art(bg)} {bg} background. {BENCH} stands across the middle of the frame with two single unnamed figures sitting side by side on it, each one {SEATED} {BENCH_FIXED} {PERMIT_FIXED} {COUNTED("two", "figures on the bench")} {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 39. that one was not from a letter ----------
bg = B("CORNFLOWER BLUE")
add(39, f"""A plain scene on {art(bg)} {bg} background. {BENCH} stands in the exact centre of the frame with {HOST} sitting on it, {SEATED} There is nothing else anywhere in the frame at all. {BENCH_FIXED} {PERMIT_FIXED} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 40. he wrote it about coming home ----------
bg = B("CORNFLOWER BLUE")
add(40, f"""A plain scene on {art(bg)} {bg} background. {BENCH} stands on the left of the frame with {HOST} sitting on it, {SEATED} Floating in the air on the right of the frame, with a clear gap of background between them, is {NOTE} {BENCH_FIXED} {PERMIT_FIXED} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 41. extending it to himself too ----------
bg = B("CORNFLOWER BLUE")
add(41, f"""A plain scene on {art(bg)} {bg} background. {BENCH} stands across the middle of the frame with {HOST} sitting on one end of it, {SEATED}, and one single unnamed figure sitting on the other end in exactly the same posture. {BENCH_FIXED} {PERMIT_FIXED} {COUNTED("two", "figures on the bench")} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 42. isn't a lot of this projection? ----------
bg = B()
add(42, f"""A plain scene on {art(bg)} {bg} background. Across the middle of the frame is {ROWOF("three", ", all facing the viewer")}. Floating in the air above the row is {NOTE} {COUNTED("three", "small figures")} {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 43. a song that tells you what to feel ----------
bg = B(SI, WC)
add(43, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. Standing high in the middle of the frame is {BUBBLE(SI, "completely full of a solid flat block of colour that fills it entirely, with no shapes and no marks inside it")}. There is nothing else anywhere in the frame at all. {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 44. a song that just sits there has nothing but room ----------
bg = B()
add(44, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. {BENCH} stands alone in the exact centre of the frame with nobody sitting on it and nothing on it. There is nothing else anywhere in the frame at all. {BENCH_FIXED} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 45. Tablo asks, for another artist ----------
bg = B("CORNFLOWER BLUE", "DEEP TEAL")
add(45, f"""A plain scene on {art(bg)} {bg} background. Standing on the left of the frame facing right is {HOST}. Standing in the middle of the frame facing the viewer is one single unnamed figure. Standing on the right of the frame facing left is {SINGER} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 46. he wrote a pile of them ----------
bg = B()
add(46, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. Lying side by side in a single even row across the middle of the frame are six separate envelopes, each one {ENVELOPE} {COUNTED("six", "envelopes")} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 47. the one that survived ----------
bg = B()
add(47, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. Lying flat in the exact centre of the frame is one single envelope, {ENVELOPE} Floating in the air directly above it is {NOTE} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 48. permission to let a sigh out ----------
bg = B("DEEP TEAL")
add(48, f"""A plain scene on {art(bg)} {bg} background. {BENCH} stands in the exact centre of the frame with {SINGER} sitting on it, {SEATED} {BENCH_FIXED} {PERMIT_FIXED} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 49. somebody else's voice, somebody else's company ----------
bg = B("DEEP TEAL", WC)
add(49, f"""A plain scene on {art(bg)} {bg} background. Standing on the left of the frame is {SINGER}, facing right. {BUILDING} stands on the right of the frame, with a wide clear gap of background between them. {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 50. it worked with him out of the frame ----------
bg = B("DEEP TEAL", WC)
add(50, f"""A plain scene on {art(bg)} {bg} background. {STAGE} sits across the middle of the frame with {SINGER} standing alone on top of it. Floating in the air above her is {NOTE} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 51. he wanted to sing it himself one day ----------
bg = B("CORNFLOWER BLUE")
add(51, f"""A plain scene on {art(bg)} {bg} background. Standing alone on the left of the frame facing right is {HOST}. Floating in the air on the far right of the frame, with a wide clear gap of background between them, is {NOTE} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 52. they ask about yours ----------
bg = B()
add(52, f"""A plain scene on {art(bg)} {bg} background. {BENCH} stands across the middle of the frame with one single unnamed figure {SEATED} Floating in the air above the figure is {NOTE} {BENCH_FIXED} {PERMIT_FIXED} {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 53. tied to a feeling people keep having ----------
bg = B()
add(53, f"""A plain scene on {art(bg)} {bg} background. Three separate benches stand side by side across the frame, each one {BENCH}, with one single unnamed figure sitting on each of them, each figure {SEATED} {BENCH_FIXED} {PERMIT_FIXED} {COUNTED("three", "benches")} {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 54. the industry builds it around the idol ----------
bg = B(SI, WC)
add(54, f"""A plain scene on {art(bg)} {bg} background. {PLATFORM} stands in the middle of the frame with one single unnamed figure standing high on top of it with both arms lifted above its head. Above that figure is {BUBBLE(SI, "completely empty inside with nothing drawn in it at all")}. Across the bottom of the frame, on the ground below, is {ROWOF("five", ", all of them facing the platform with their backs to the viewer")}. {INSTRUCT_FIXED} {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 55. somebody sitting next to them ----------
bg = B("CORNFLOWER BLUE")
add(55, f"""A plain scene on {art(bg)} {bg} background. {BENCH} stands across the middle of the frame with {HOST} sitting on one end of it, {SEATED}, and one single unnamed figure sitting right beside him in exactly the same posture. {BENCH_FIXED} {PERMIT_FIXED} {COUNTED("two", "figures on the bench")} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 56. the foundation ----------
bg = B()
add(56, f"""A plain scene on {art(bg)} {bg} background. Standing side by side in the middle of the frame are two single unnamed figures, both facing the viewer. Floating in the air above them, with a clear gap of background between them, is {NOTE} {COUNTED("two", "figures")} {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 57. young artists with nothing behind them ----------
bg = B()
add(57, f"""A plain scene on {art(bg)} {bg} background. Across the middle of the frame is {ROWOF("four", ", all facing the viewer")}. The entire space behind and above the row is completely empty background with nothing standing in it at all. {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 58. care, pointed outward ----------
bg = B()
add(58, f"""A plain scene on {art(bg)} {bg} background. {BENCH} stands on the left of the frame with one single unnamed figure {SEATED} Standing on the right of the frame facing the bench is a second unnamed figure, offering {ENVELOPE} forward in both hands. {BENCH_FIXED} {PERMIT_FIXED} {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 59. not who he was, but who it was for ----------
bg = B()
add(59, f"""A plain scene on {art(bg)} {bg} background. {BENCH} stands alone in the exact centre of the frame with one single unnamed figure {SEATED} There is nothing else anywhere in the frame at all. {BENCH_FIXED} {PERMIT_FIXED} {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 60. somebody who never heard the show ----------
bg = B()
add(60, f"""A plain scene on {art(bg)} {bg} background. {BENCH} stands on the right of the frame with one single unnamed figure {SEATED} Floating in the air on the left of the frame, with a wide clear gap of background between them, is {NOTE} {BENCH_FIXED} {PERMIT_FIXED} {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 61. they will just feel like somebody understood ----------
bg = B()
add(61, f"""A plain scene on {art(bg)} {bg} background. {BENCH} stands across the middle of the frame with two single unnamed figures sitting side by side on it, each one {SEATED} Floating in the air above them is {NOTE} {BENCH_FIXED} {PERMIT_FIXED} {COUNTED("two", "figures on the bench")} {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 62. BOOKEND: the same picture as scene 1 ----------
# Pinned to scene 1's background so the two frames are the same composition in
# every respect. docs/fixed-grid-mode.md: read a bookend's second occurrence by
# eye regardless - a byte-identical prompt does not guarantee a matching render.
bg = BOOKEND_BG; _last[0] = bg
add(62, f"""A plain scene on {art(bg)} {bg} background. {STAGE} sits across the upper middle of the frame with one single unnamed figure standing alone on top of it. Across the bottom of the frame, below and well clear of it, is {ROWOF("six", ", all of them facing the platform with their backs to the viewer")}. {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")
