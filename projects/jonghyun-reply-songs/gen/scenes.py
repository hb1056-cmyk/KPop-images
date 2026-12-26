# -*- coding: utf-8 -*-
# 77 fixed-grid scenes, one per 10s window (docs/fixed-grid-mode.md).
# Frame N starts at (N-1)*10s. Timestamps are DERIVED, not typed.
#
# THE DEVICE: WHICH WAY THE LETTER TRAVELS. The script names its own argument -
# the ONE WAY SONG against the REPLY SONG - so the pictures carry it literally.
#
#   A ONE-WAY scene  = the host at the microphone, a wide row of listeners
#                      facing him, and NO letter anywhere in the frame.
#   A REPLY scene    = the host and EXACTLY ONE listener, with one letter in
#                      the space between them.
#
# The two compositions are never mixed, and the audit below counts both, so the
# argument is readable off the frames alone with the sound off.
#
# WHAT IS DELIBERATELY ABSENT. projects/jonghyun-blue-night is the first video
# on this radio show and its spine was the industry's mental-health
# infrastructure. Its three argument-carrying motifs - THE WALL, THE TRAINING
# RACK and THE ROOM - are not defined in clauses.py at all, so a scene reaching
# for one raises NameError rather than shipping. See 01-factcheck.md.
#
# NO PAPER EVER STANDS ALONE. docs/fixed-grid-mode.md records three separate
# runs lost to safety refusals on an isolated sheet - torn in two of them and
# INTACT in the third - and a fourth lost to a paper object carrying simulated
# text. This project lost a fifth, to a blank sheet that had shipped eighty
# frames in the sibling video seven weeks earlier; see THE ENVELOPE below.
# Nothing that a listener sends is drawn as a sheet any more - it is a closed
# envelope, and the diary is a CLOSED BOOK. Neither is ever the only thing in
# a frame, and the audit proves it.
import re
from clauses import *

# ---- THE ENVELOPE. This replaces the inherited LETTER, which cannot be
# generated at all. LETTER is a plain WHITE FOLDED SHEET with nothing drawn on
# its surface, inherited from projects/jonghyun-blue-night/cast.json, where it
# shipped in a great many of that video's 80 frames in August 2026.
#
# On 2026-10-19 every scene containing it failed and every scene without it
# succeeded first time - scenes 15 and 13 rendered in 15s and 25s while scenes
# 1, 5 and 62 produced "I seem to be encountering an error" or never posted at
# all. A minimal control ("one plain orange circle") rendered in 15s in the
# same session, so the account and the service were healthy throughout.
#
# The sibling's EXACT cast.json wording was then tried, on the theory that this
# project's heavier phrasing was at fault. IT ALSO FAILED. So this is not a
# wording problem and softening it is not available: docs/fixed-grid-mode.md
# already records that "a prompt that worked once is not proven safe", and this
# is the clearest case of it yet - the identical object, in the identical
# words, shipped eighty frames seven weeks ago and will not render now.
#
# The documented remedy is to change the VISUAL IDEA. A blank sheet whose
# description is mostly a list of what is NOT on it becomes a closed envelope,
# which carries the same meaning - the thing a listener sends in - with no
# blank surface anywhere in it. It rendered in 10 seconds on the first send.
# THE COLOUR IS NAMED. The first version of this clause left it unstated, and a
# frame drawing THREE envelopes came back with one red, one blue and one ochre -
# red and blue being the lamp's and the host's reserved colours. An object that
# can appear more than once per frame must carry its own colour or the model
# will vary them to be decorative. White is used deliberately: it is not on the
# free list, so it can never collide with a background.
ENVELOPE = ("one small plain WHITE closed envelope, a simple flat rectangle with wobbly black outlines "
            "and one triangular flap line across its front, white and nothing else - never red, never "
            "blue, never any other colour")

S = []
def mmss(n):
    s = (n - 1) * 10
    return f"{s // 60}:{s % 60:02d}"
_OPENERS = (r"Floating|Lying|Standing|There is|There are no words|There are|There is nothing|"
            r"Count them|Mounted|Resting|Beneath|The rest of|The entire space|The figure|"
            r"A plain|A second|One single|THE ROW|THIS IS A|EVERY FIGURE|EVERY OBJECT|"
            r"RESERVED COLOURS|This scene contains|THE [A-Z]+ BACKGROUND")
def _punctuate(t):
    return re.sub(r"(?<=[a-z0-9]) (?=(?:" + _OPENERS + r"))", ". ", t)
def add(n, body): S.append((n, mmss(n), _punctuate(" ".join(body.split()))))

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

SB, SI, OM, WT, WC, PS = ("SAND BEIGE", "SOFT IVORY", "OATMEAL",
                          "WARM TAUPE", "WARM CREAM", "PALE STONE")

# ---- the two invariant compositions, asserted byte-identical wherever used ----
ONEWAY_FIXED = ("THIS IS A ONE-WAY PICTURE: every listener faces the host, the host faces them, and "
                "there is NO envelope and nothing being handed over anywhere in this frame at all.")
REPLY_FIXED = ("THIS IS A REPLY PICTURE: exactly two figures, facing each other across the frame, with "
               "one single envelope in the open space between them and nothing else between them.")

def ROWOF(word, extra=""):
    return (f"a single horizontal row of {word} small plain figures standing shoulder to shoulder "
            f"facing the viewer, evenly spaced, all exactly the same height, all standing on one "
            f"straight horizontal black ground line that runs the full width of the frame{extra}")

def STUDIO(lamp):
    # MIC lands at the start of a sentence here, so its first letter is lifted.
    # The constant itself is left alone - it is used mid-sentence elsewhere.
    return (f"{MIC[0].upper()}{MIC[1:]} stands in the middle of the frame, and mounted on the wall "
            f"directly above it is {lamp}")

# ---------- 1. BOOKEND: a letter, and what it becomes ----------
bg = B(SB); BOOKEND_BG = bg
add(1, f"""A plain scene on {art(bg)} {bg} background. One single unnamed figure stands in the exact centre of the frame holding {ENVELOPE} in both hands in front of itself. Floating in the air above the figure's head, with a clear gap of background between them, is {NOTE} {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 2. the radio plays it back ----------
bg = B()
add(2, f"""A plain scene on {art(bg)} {bg} background. One single unnamed figure stands on the left of the frame facing right with its arms at its sides. Floating in the air on the right of the frame, with a clear gap of background between them, is {NOTE} {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 3. 8 July 2014: a man writes in ----------
bg = B()
add(3, f"""A plain scene on {art(bg)} {bg} background. One single unnamed figure stands in the exact centre of the frame holding {ENVELOPE} out in front of itself in both hands, offering it forward toward the viewer. {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 4. the host takes the letter away ----------
bg = B("CORNFLOWER BLUE")
add(4, f"""A plain scene on {art(bg)} {bg} background. Standing alone in the exact centre of the frame is {HOST}, holding {ENVELOPE} in both hands in front of himself. {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 5. written back to someone ----------
bg = B("CORNFLOWER BLUE")
add(5, f"""A plain scene on {art(bg)} {bg} background. On the left of the frame is {HOST}, facing right. On the right of the frame, facing left toward him, is one single unnamed figure. In the open space between them is {ENVELOPE} {REPLY_FIXED} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 6. why would an idol do that? ----------
bg = B()
add(6, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. {BUILDING} stands on the left of the frame. Floating in the air on the right of the frame, with a clear gap of background between them, is {NOTE} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 7. BRANDED INTRO window + Feb 2014, he takes the chair ----------
bg = B("CORNFLOWER BLUE")
add(7, f"""A plain scene on {art(bg)} {bg} background. Standing alone in the exact centre of the frame is {HOST}, with {MIC} standing on the ground directly in front of him. {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 8. midnight to two in the morning ----------
bg = B()
add(8, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. {STUDIO(LAMP_LIT)}. There is nothing else anywhere in the frame at all. {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 9. he opens a corner ----------
bg = B("CORNFLOWER BLUE")
add(9, f"""A plain scene on {art(bg)} {bg} background. Standing on the left of the frame facing right is {HOST}, with {MIC} on the ground in front of him. On the right of the frame is {ROWOF("four", ", all of them facing left toward him")}. {ONEWAY_FIXED} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 10. listeners send in stories ----------
bg = B()
add(10, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. Lying side by side in a single even row across the middle of the frame are three separate envelopes, each one {ENVELOPE} {MIC} stands on the ground directly behind the row. {COUNTED("three", "envelopes")} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 11. a letter becomes a song, on air ----------
bg = B()
add(11, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. On the left of the frame lies {ENVELOPE} On the right of the frame, with a clear gap of background between them, floats {NOTE} {MIC} stands on the ground between the two of them. {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 12. one person's letter, broadcast to everybody ----------
bg = B()
add(12, f"""A plain scene on {art(bg)} {bg} background. Lying alone on the ground at the left of the frame is {ENVELOPE} On the right of the frame is {ROWOF("five", ", all facing the viewer")}. {COUNTED("five", "small figures")} {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 13. the easy explanation: talent ----------
bg = B("CORNFLOWER BLUE")
add(13, f"""A plain scene on {art(bg)} {bg} background. Standing alone in the exact centre of the frame is {HOST}. Floating in the air above his head, with a clear gap of background between them, is {NOTE} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 14. he was already giving songs away ----------
bg = B("CORNFLOWER BLUE")
add(14, f"""A plain scene on {art(bg)} {bg} background. Standing in the exact centre of the frame is {HOST}. Standing well apart from him, one at the far left edge and one at the far right edge, are two single unnamed figures, both facing him. Floating in the air between the host and each of them is one small musical note, each one {NOTE} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 15. the heavier explanation. NO FIGURE IN THIS FRAME, BY DESIGN ----------
# 01-factcheck.md: nothing depicts or alludes to his death, and this window is
# the one that carries that sentence. It draws the catalogue and nothing else -
# no person, no empty chair, no unlit lamp, nothing that would read as memorial.
bg = B(WC)
add(15, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. Lying flat in the middle of the frame is {DISC} Floating in the air above it, with a clear gap of background between them, is {NOTE} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 16. listeners were already calling them a comfort ----------
bg = B()
add(16, f"""A plain scene on {art(bg)} {bg} background. Across the middle of the frame is {ROWOF("four", ", all facing the viewer")}. Floating in the air above the row, with a clear gap of background between them, is {NOTE} {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 17. still in the studio at one in the morning ----------
bg = B("CORNFLOWER BLUE")
add(17, f"""A plain scene on {art(bg)} {bg} background. Standing alone in the exact centre of the frame is {HOST}, holding {ENVELOPE} in both hands in front of himself, with {MIC} standing on the ground beside him. {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 18. what idol music is built to do ----------
bg = B("CORNFLOWER BLUE")
add(18, f"""A plain scene on {art(bg)} {bg} background. Standing on the left of the frame facing right is {HOST}, with {MIC} on the ground in front of him. On the right of the frame is {ROWOF("six", ", all of them facing left toward him")}. {ONEWAY_FIXED} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 19. the "you" is a slot ----------
bg = B(SI)
add(19, f"""A plain scene on {art(bg)} {bg} background. Standing high in the middle of the frame is {BUBBLE(SI, "completely empty inside with nothing drawn in it at all")}. Beneath it, across the bottom of the frame, is {ROWOF("six", ", all facing the viewer")}. {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 20. and it exists for good reasons ----------
bg = B()
add(20, f"""A plain scene on {art(bg)} {bg} background. {BUILDING} stands on the left of the frame. On the right of the frame, with a clear gap of background between them, is {ROWOF("four", ", all facing the viewer")}. {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 21. the opposite of it: the reply song ----------
bg = B("CORNFLOWER BLUE")
add(21, f"""A plain scene on {art(bg)} {bg} background. On the left of the frame is {HOST}, facing right. On the right of the frame, facing left toward him, is one single unnamed figure. In the open space between them is {ENVELOPE} {REPLY_FIXED} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 22. the idealised version, and the ordinary one ----------
bg = B(WC)
add(22, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. Lying flat side by side with a clear gap of background between them are two separate flat circles, each one {DISC} {COUNTED("two", "flat circles")} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 23. hold on to this one thing ----------
bg = B("CORNFLOWER BLUE")
add(23, f"""A plain scene on {art(bg)} {bg} background. Standing alone in the exact centre of the frame is {HOST}. Lying flat on the ground at his feet is {DIARY} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 24. treat the show like your diary ----------
bg = B()
add(24, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. Lying flat in the middle of the frame is {DIARY} Lying beside it, with a clear gap of background between them, is {ENVELOPE} {MIC} stands on the ground directly behind the two of them. {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 25. "Like You", 8 July 2014 ----------
bg = B()
add(25, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. {MIC} stands in the middle of the frame. Lying on the ground to its left is {ENVELOPE} Floating in the air to its right is {NOTE} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 26. written from the listener's point of view ----------
bg = B("CORNFLOWER BLUE")
add(26, f"""A plain scene on {art(bg)} {bg} background. On the left of the frame is {HOST}, facing right. On the right of the frame, facing left toward him, is one single unnamed figure. In the open space between them is {ENVELOPE} {REPLY_FIXED} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 27. and he guessed at the third person ----------
bg = B("CORNFLOWER BLUE")
add(27, f"""A plain scene on {art(bg)} {bg} background. Standing on the left of the frame facing right is {HOST}. Standing in the middle of the frame facing left toward him is one single unnamed figure holding {ENVELOPE} in both hands. Standing alone at the far right edge of the frame, facing the viewer and well apart from the other two, is a second unnamed figure with empty hands. {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 28. 11 July: "U and I" ----------
bg = B()
add(28, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. Lying flat on the left of the frame is {ENVELOPE} Floating in the air on the right of the frame, with a clear gap of background between them, is {NOTE} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 29. that one answered the whole room ----------
bg = B("CORNFLOWER BLUE")
add(29, f"""A plain scene on {art(bg)} {bg} background. Standing on the left of the frame facing right is {HOST}, with {MIC} on the ground in front of him. On the right of the frame is {ROWOF("five", ", all of them facing left toward him")}. {ONEWAY_FIXED} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 30. the diary, on air ----------
bg = B()
add(30, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. Lying flat in the middle of the frame is {DIARY} {MIC} stands on the ground directly behind it. {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 31. one stranger, and the whole room ----------
bg = B()
add(31, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. Lying alone on the far left of the frame is one single envelope, {ENVELOPE} Lying in a tight group on the far right of the frame, with a wide clear gap of background between the two sides, are four more envelopes just like it. {MIC} stands on the ground in the middle of the gap between the two sides. {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 32. nine demos, collected ----------
bg = B()
add(32, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. Lying side by side in a single even row across the middle of the frame are nine separate envelopes, each one {ENVELOPE} Lying flat beneath the row, with a clear gap of background between them, is {DISC} {COUNTED("nine", "envelopes")} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 33. the album ----------
bg = B(WC)
add(33, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. Lying flat in the middle of the frame is {DISC} {MIC} stands on the ground directly behind it. {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 34. eight months earlier ----------
bg = B(WC)
add(34, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. Standing on the left of the frame is {PLINTH("tall", WC)}, with {DISC} resting flat on top of it. The right half of the frame is completely empty background with nothing in it at all. {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 35. Base goes to number one ----------
bg = B(WC)
add(35, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. Standing in the exact centre of the frame is {PLINTH("tall", WC)}, with {DISC} resting flat on top of it. There is nothing else anywhere in the frame at all. {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 36. proof you carry on your own ----------
bg = B("CORNFLOWER BLUE", WC)
add(36, f"""A plain scene on {art(bg)} {bg} background. Standing on the left of the frame is {HOST}, facing right. Standing on the right of the frame, with a clear gap of background between them, is {PLINTH("tall", WC)}, with {DISC} resting flat on top of it. {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 37. never promoted on music shows ----------
bg = B(WC)
add(37, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. {STAGE} sits across the middle of the frame and is completely bare, with nothing standing on it at all. Lying flat on the ground in front of it is {DISC} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 38. number one, and number three ----------
bg = B(WC)
add(38, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. Standing on the left of the frame is {PLINTH("tall", WC)}. Standing on the right of the frame, with a clear gap of background between them, is {PLINTH("short", WC)}. Resting flat on top of each one is a separate flat circle, each one {DISC} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 39. they had already been heard ----------
bg = B()
add(39, f"""A plain scene on {art(bg)} {bg} background. Across the middle of the frame is {ROWOF("three", ", all facing the viewer, each one holding one small plain WHITE closed envelope in both hands in front of itself, every envelope white and no other colour")}. {COUNTED("three", "small figures")} {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 40. the wrinkle: the lead single ----------
bg = B(WC)
add(40, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. Lying flat on the left of the frame is {DISC} Lying flat on the right of the frame, with a clear gap of background between them, is {ENVELOPE} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 41. he wrote that one about himself ----------
bg = B("CORNFLOWER BLUE")
add(41, f"""A plain scene on {art(bg)} {bg} background. Standing alone in the exact centre of the frame is {HOST}, holding {ENVELOPE} in both hands in front of himself and looking down at it. There is nobody else anywhere in the frame. {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 42. addressed to himself, same format ----------
bg = B("CORNFLOWER BLUE")
add(42, f"""A plain scene on {art(bg)} {bg} background. Standing alone in the exact centre of the frame is {HOST}, holding {ENVELOPE} in both hands. Floating in the air above his head, with a clear gap of background between them, is {NOTE} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 43. he was inside the correspondence ----------
bg = B("CORNFLOWER BLUE")
add(43, f"""A plain scene on {art(bg)} {bg} background. A single horizontal row of five figures stands shoulder to shoulder facing the viewer, evenly spaced across the middle of the frame, all exactly the same height, all standing on one straight horizontal black ground line that runs the full width of the frame. The figure standing in the exact middle of that row is {HOST}, and the four on either side of him are plain unnamed figures. {COUNTED("five", "figures in the row")} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 44. the strongest evidence has no voice in it ----------
bg = B()
add(44, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. {MIC} stands alone on the left of the frame with nobody at it. Floating in the air on the right of the frame, with a wide clear gap of background between them, is {NOTE} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 45. Tablo asks, for another artist ----------
bg = B("CORNFLOWER BLUE", "DEEP TEAL")
add(45, f"""A plain scene on {art(bg)} {bg} background. Standing on the left of the frame facing right is {HOST}. Standing in the middle of the frame is one single unnamed figure facing the viewer. Standing on the right of the frame facing left is {SINGER} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 46. a completely different company ----------
bg = B()
add(46, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. {BUILDING} stands on the left of the frame. A second building exactly like it stands on the right of the frame, with a wide clear gap of background between the two. Floating in the air in that gap, exactly halfway between them, is {NOTE} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 47. shaped around something specific about her ----------
bg = B("DEEP TEAL")
add(47, f"""A plain scene on {art(bg)} {bg} background. Standing alone in the exact centre of the frame is {SINGER} Floating in the air above her head, with a clear gap of background between them, is {NOTE} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 48. she did not know who wrote it ----------
bg = B("DEEP TEAL")
add(48, f"""A plain scene on {art(bg)} {bg} background. Standing alone in the exact centre of the frame is {SINGER}, holding {ENVELOPE} in both hands in front of herself. There is nobody else anywhere in the frame. {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 49. once she knew, he sent notes ----------
bg = B("CORNFLOWER BLUE", "DEEP TEAL")
add(49, f"""A plain scene on {art(bg)} {bg} background. On the left of the frame is {HOST}, facing right. On the right of the frame, facing left toward him, is {SINGER} In the open space between them is {ENVELOPE} {REPLY_FIXED} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 50. take all of it away ----------
bg = B("DEEP TEAL")
add(50, f"""A plain scene on {art(bg)} {bg} background. Standing alone on the right of the frame is {SINGER}, facing left. Floating in the air on the left of the frame, with a wide clear gap of background between them, is {NOTE} The rest of the frame is completely empty background. {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 51. number one everywhere at once ----------
bg = B("DEEP TEAL", WC)
add(51, f"""A plain scene on {art(bg)} {bg} background. {STAGE} sits across the middle of the frame, and standing alone on top of it is {SINGER} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 52. the test, and it passes ----------
bg = B("DEEP TEAL", WC)
add(52, f"""A plain scene on {art(bg)} {bg} background. Standing on the left of the frame is {SINGER}, facing right. Standing on the right of the frame, with a clear gap of background between them, is {PLINTH("tall", WC)}, with {DISC} resting flat on top of it. {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 53. the first objection ----------
bg = B(WC)
add(53, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. Lying flat in the middle of the frame is {DISC} Floating in the air above it, with a clear gap of background between them, is {NOTE} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 54. the catalogue charts again ----------
bg = B(WC)
add(54, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. Lying side by side in a single even row across the middle of the frame are four separate flat circles, each one {DISC} {COUNTED("four", "flat circles")} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 55. he was not doing it alone ----------
bg = B("CORNFLOWER BLUE")
add(55, f"""A plain scene on {art(bg)} {bg} background. Standing shoulder to shoulder in the middle of the frame are three figures in a single row, all facing the viewer. The figure in the middle is {HOST}, and the one on each side of him is a plain unnamed figure. Floating in the air above the three of them is {NOTE} {COUNTED("three", "figures")} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 56. his own company released both ----------
bg = B(WC)
add(56, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. {BUILDING} stands in the middle of the frame. Lying flat on the ground in front of it are two separate flat circles side by side, each one {DISC} {COUNTED("two", "flat circles")} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 57. the same machinery ----------
bg = B()
add(57, f"""A plain scene on {art(bg)} {bg} background. {BUILDING} stands on the left of the frame. On the right of the frame, with a wide clear gap of background between them, is {ROWOF("five", ", all facing the viewer")}. {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 58. it gave him the room and the airtime ----------
bg = B()
add(58, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. {BUILDING} stands on the left of the frame. On the right of the frame, with a clear gap of background between them, {STUDIO(LAMP_LIT)}. {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 59. addressed to somebody ----------
bg = B("CORNFLOWER BLUE")
add(59, f"""A plain scene on {art(bg)} {bg} background. On the left of the frame is {HOST}, facing right. On the right of the frame, facing left toward him, is one single unnamed figure. In the open space between them is {ENVELOPE} {REPLY_FIXED} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 60. close, and unreachable ----------
bg = B("CORNFLOWER BLUE")
add(60, f"""A plain scene on {art(bg)} {bg} background. Standing on the left of the frame facing right is {HOST}, with {MIC} on the ground in front of him. On the right of the frame is {ROWOF("six", ", all of them facing left toward him")}. {ONEWAY_FIXED} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 61. the empty "you", and the occupied one ----------
bg = B(SI)
add(61, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. On the left of the frame is {BUBBLE(SI, "completely empty inside with nothing drawn in it at all")}. On the right of the frame, with a wide clear gap of background between them, lies {ENVELOPE} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 62. a real person with a real letter ----------
bg = B()
add(62, f"""A plain scene on {art(bg)} {bg} background. One single unnamed figure stands in the exact centre of the frame holding {ENVELOPE} in both hands in front of itself. There is nothing else anywhere in the frame at all. {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 63. a fantasy needs the performer frozen ----------
bg = B("CORNFLOWER BLUE", WC)
add(63, f"""A plain scene on {art(bg)} {bg} background. Standing in the exact centre of the frame on top of {PLINTH("tall", WC)} is one single unnamed figure, standing very straight and square to the viewer. There is nothing else anywhere in the frame at all. {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 64. 2 April 2017: he leaves the show. THE LAMP GOES OUT ----------
# Inherited from projects/jonghyun-blue-night, which used the unlit lamp at its
# scene 49 for this same beat - his LEAVING, eight months before his death,
# which this video does not draw at all. The lamp is the only object in either
# video that changes state, and it changes it here and nowhere else.
bg = B()
add(64, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. {STUDIO(LAMP_OFF)}. There is nothing else anywhere in the frame at all. {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 65. the official reason was scheduling ----------
bg = B(WC)
add(65, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. {STAGE} sits across the middle of the frame and is completely bare, with nothing standing on it at all. {MIC} stands on the ground in front of it. {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 66. what the crew said afterwards ----------
bg = B("CORNFLOWER BLUE")
add(66, f"""A plain scene on {art(bg)} {bg} background. Standing in the exact centre of the frame is {HOST}, with {MIC} on the ground in front of him. Standing well apart from him, one at the far left edge and one at the far right edge of the frame, are two single unnamed figures, both facing him. {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 67. he recovered from his fatigue in that studio ----------
bg = B("CORNFLOWER BLUE")
add(67, f"""A plain scene on {art(bg)} {bg} background. Standing alone in the exact centre of the frame is {HOST}, with {MIC} on the ground in front of him and {LAMP_LIT} mounted on the wall directly above him. {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 68. he was using the room too ----------
bg = B("CORNFLOWER BLUE")
add(68, f"""A plain scene on {art(bg)} {bg} background. Standing alone in the exact centre of the frame is {HOST}, holding {ENVELOPE} in both hands in front of himself. Floating in the air above his head is {NOTE} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 69. the foundation ----------
bg = B()
add(69, f"""A plain scene on {art(bg)} {bg} background. Standing side by side in the middle of the frame are two single unnamed figures, both facing the viewer. Floating in the air above them, with a clear gap of background between them, is {NOTE} {COUNTED("two", "figures")} {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 70. young artists with no company behind them ----------
bg = B()
add(70, f"""A plain scene on {art(bg)} {bg} background. Across the middle of the frame is {ROWOF("four", ", all facing the viewer")}. The entire space behind and above the row is completely empty background with nothing standing in it at all. {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 71. the royalties pay for somewhere to be heard ----------
bg = B()
add(71, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. Lying flat on the left of the frame is {DIARY} Floating in the air on the right of the frame, with a clear gap of background between them, is {NOTE} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 72. a diary never writes back ----------
bg = B()
add(72, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. Lying flat in the exact centre of the frame is {DIARY} Lying flat beside it on the right, with a clear gap of background between them, is {ENVELOPE} Floating in the air above the envelope is {NOTE} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 73. he asked them to treat the show like one ----------
bg = B("CORNFLOWER BLUE")
add(73, f"""A plain scene on {art(bg)} {bg} background. Standing alone in the exact centre of the frame is {HOST}, with {DIARY} lying flat on the ground in front of him and {MIC} standing beside him. {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 74. and then he broke it ----------
bg = B()
add(74, f"""A plain diagram on {art(bg)} {bg} background with no people in it at all. Lying flat in the middle of the frame is {DIARY} Floating in the air directly above it, with a clear gap of background between them, is {NOTE} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 75. it was made as an answer ----------
bg = B("CORNFLOWER BLUE")
add(75, f"""A plain scene on {art(bg)} {bg} background. On the left of the frame is {HOST}, facing right. On the right of the frame, facing left toward him, is one single unnamed figure. In the open space between them is {ENVELOPE} {REPLY_FIXED} {FIG} {RES()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 76. as long as somebody is still writing in ----------
bg = B(BOOKEND_BG)
add(76, f"""A plain scene on {art(bg)} {bg} background. One single unnamed figure stands on the right of the frame facing left, holding {ENVELOPE} out in front of itself in both hands. Floating in the air on the left of the frame, with a clear gap of background between them, is {NOTE} {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")

# ---------- 77. BOOKEND: the same picture as scene 1 ----------
# Pinned to scene 1's background so the two frames are the same composition in
# every respect. docs/fixed-grid-mode.md: read the second half of a bookend by
# eye regardless, because a byte-identical prompt is not a guarantee of a
# matching render.
bg = BOOKEND_BG; _last[0] = bg
add(77, f"""A plain scene on {art(bg)} {bg} background. One single unnamed figure stands in the exact centre of the frame holding {ENVELOPE} in both hands in front of itself. Floating in the air above the figure's head, with a clear gap of background between them, is {NOTE} {FIG} {NOCAST()} {SPARSE} {FB(bg.lower())} {NOWORDS}""")
