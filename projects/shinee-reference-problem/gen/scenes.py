# -*- coding: utf-8 -*-
"""The 93 scenes. Edit here; 03-scenes.md is generated and must not be hand-edited.

Fixed grid, 10s. Frame N starts at (N-1)*10s.

The spine is ONE TALL UPRIGHT MARKER POST AND WHO IS STANDING BESIDE IT. The
script's argument is that there are two different positions at the top of this
industry: the top spot, which is decided by numbers and is therefore always
beatable, and the reference spot, which is what other performers measure
themselves against and which cannot change hands, because measuring yourself
against it is the one move that confirms it. So the device is a fixed thing
people come and stand next to.

Four states, in the order the script earns them: the senior beside the post
(the position as it stands), the junior beside it (the person who studied them),
both of them beside it at once (the thesis frame, where the junior who tried
hardest ends up performing beside the man he studied), and the post with nobody
beside it (the fate of every other reference point, whose influence outlived the
group).

gen_scenes.py refuses to build if any of those states appears before the
narration has earned it.
"""
from clauses import *

S = []

def add(n, bg, body, people=True):
    art = "an" if bg[0] in "aeiou" else "a"
    lead = f"A plain scene on {art} {bg.upper()} background"
    lead += "." if people else " with no people in it at all."
    S.append((n, " ".join(f"{lead} {body} {SPARSE} {FB(bg)} {NOWORDS}".split())))

LAYOUT = {}
STATE = {}

# Keyed by the clause text itself, so a state can only be recorded under a name
# the clauses module actually defines.
STATE_NAMES = {SENIOR_AT: 'SENIOR_AT', JUNIOR_AT: 'JUNIOR_AT',
               BOTH_AT: 'BOTH_AT', EMPTY: 'EMPTY'}

def POSTOF(state):
    """The post, always with its invariant attached, always with its state
    stated, and always with the no-touching rule - which is the one way the
    drawing could contradict the argument the frame is making, because the whole
    point is that the post is not a thing anybody can take hold of."""
    return f"{MARKER}. {state}. {TOUCH}. {MARKER_FIXED}."

def addpost(n, bg, layout, state, who=None):
    """A device frame. Records WHICH layout and WHICH state were used, so the
    audit reads the facts instead of trying to recover them from the prose,
    where the post, the state, the figures and the no-touching rule are all
    clause constants and subtract to the same skeleton."""
    LAYOUT[n] = layout.__name__
    STATE[n] = STATE_NAMES[state]
    named = state is not EMPTY       # the three occupied states name figures
    add(n, bg, layout(POSTOF(state), who), people=named or who is not None)

# ---- the nine post layouts ----
#
# The drift rule is bts-not-everyone-can's, not jennie-borrowed-cool's, and for
# the same reason: this device is rich enough that consecutive frames do not
# blur, and the script's best pair is two consecutive post frames with the
# occupancy changed. So ALL NINE LAYOUTS GET USED, and no two consecutive post
# frames share BOTH their layout and their state.

def T1(h, w):
    assert w is None
    return (f"Standing in the CENTRE of the frame, with clear empty space on both sides, is {h} "
            f"{FIG if 'jacket' in h else ''} {RES() if 'jacket' in h else NOOBJ(True)}")

def T2(h, w):
    assert w is None
    return (f"Standing in the CENTRE of the frame is {h} Standing well BEHIND the post, clear of it, "
            f"is {BUILDING}. {FIG if 'jacket' in h else ''} "
            f"{RES() if 'jacket' in h else NOOBJ(True)}")

def T3(h, w):
    return (f"Standing on the RIGHT of the frame is {h} Standing at the FAR LEFT of the frame, well "
            f"clear of the post with a wide gap between, is {w}. {FIG} {RES()}")

def T4(h, w):
    assert w is None
    return (f"Standing in the CENTRE of the frame is {h} Standing in a line well BEHIND the post and "
            f"clear of it is {CROWD()}. {FIG} {RES()}")

def T5(h, w):
    return (f"Standing on the LEFT of the frame is {h} Standing on the RIGHT of the frame, well clear "
            f"of the post with a wide gap between, is {w}. {FIG} {RES()}")

def T6(h, w):
    assert w is None
    return (f"Standing in the LOWER CENTRE of the frame is {h} Floating in the upper part of the "
            f"frame, to one side of the top of the post and touching nothing, is {BUBBLE}. "
            f"{FIG if 'jacket' in h else ''} {RES() if 'jacket' in h else NOOBJ(True)}")

def T7(h, w):
    assert w is None
    return (f"Standing on the LEFT of the frame is {h} Standing on the RIGHT of the frame, well clear "
            f"of the post, is {BARS('three')}. {FIG if 'jacket' in h else ''} "
            f"{RES() if 'jacket' in h else NOOBJ(True)}")

def T8(h, w):
    assert w is None
    return (f"Standing in the CENTRE of the frame is {h} Standing in a row well BEHIND the post and "
            f"clear of it is {BUILDINGS('two')}. {FIG} {RES()}")

def T9(h, w):
    """The one layout that puts the post, the institution and the numbers in the
    same frame: the whole argument's furniture at once."""
    assert w is None
    return (f"Standing in the CENTRE of the frame is {h} Standing at the FAR LEFT of the frame is "
            f"{BUILDING}. Standing at the FAR RIGHT of the frame is {BARS('two')}. {FIG} {RES()}")


# ---- the bookend ----
#
# The grid decides the cut points, so a bookend has to be written in
# deliberately; a cut-point doc would have produced one naturally. Scenes 1 and
# 88 are the same picture fourteen and a half minutes apart, and the script
# chose the pairing itself: window 1 opens on the students circulating the list
# and window 88 is "the song students still avoid in November". gen_scenes.py
# asserts the two bodies are byte-identical and that no OTHER pair is, which
# proves the prompt matches and nothing more - the second one still gets read by
# eye, because a byte-identical bookend has needed four attempts to render the
# same way before now.
#
# THE LIST ITSELF IS NEVER DRAWN, in this frame or any other. A list is a sheet
# of paper covered in lines standing in for text, which is two of the three
# generation failures docs/fixed-grid-mode.md records, at once. It is drawn as
# the people who make it, which is also the better picture: the script's point
# about that list is that nobody administers it.
def BOOKEND():
    return f"Standing in a single row across the middle of the frame is {STUDENTS('five')}. " \
           f"{SAME_STUDENTS}. {FIG} {RES()}"


# ---- backgrounds ----
#
# Six free colours on a fixed rotation, with one measured exception.
#
# THE POST IS BARRED FROM WARM TAUPE AND FROM SAND BEIGE, both inherited
# measurements rather than new judgements. Warm taupe is barred on
# bts-not-everyone-can's measurement: of the six free colours it is the only one
# that renders as a mid-tone (modal luminance 141-178 against 194-242 for the
# other five), which is why a pale prop on it measured as absent at 0.02% of
# frame while being plainly visible to a person. Sand beige is barred on hue:
# WARM OCHRE is a warm yellow-brown and the frame checker's ochre predicate
# needs r-g>40 and g-b>45, which a warm beige ground sits close enough to that a
# large ochre shape on it is the hue-adjacency case docs/prompting.md records.
# Both bars are enforced in gen_scenes.py over the frames addpost actually
# built, not over this list.
FREE_LIST = ['warm cream', 'sand beige', 'oatmeal', 'warm taupe', 'soft ivory', 'pale stone']
DEVICE_BARRED = ('warm taupe', 'sand beige')

# THE SUBSTITUTE ALTERNATES, AND THAT IS NOT DECORATION. The previous project
# substituted ONE colour - pale stone - for both barred slots, and with 31
# device frames here that collapsed the rotation: four pairs of scenes came out
# BYTE-IDENTICAL by accident, because the same layout and the same state landed
# on the same substituted background twice. The build refused, which is what
# the no-accidental-duplicates audit is for.
#
# So each barred slot has TWO substitutes and alternates between them, and the
# pair for each slot is chosen so that NEITHER can ever collide with the
# rotation's own neighbours:
#
#   sand beige sits at index 1, between WARM CREAM and OATMEAL, so its
#   substitutes are SOFT IVORY and PALE STONE;
#   warm taupe sits at index 3, between OATMEAL and SOFT IVORY, so its
#   substitutes are PALE STONE and WARM CREAM.
#
# Both halves are enforced downstream anyway by the no-two-adjacent-backgrounds
# audit, which is what proves the reasoning above rather than this comment.
DEVICE_SUBSTITUTES = {1: ('soft ivory', 'pale stone'),
                      3: ('pale stone', 'warm cream')}

# Declared by hand because bg(n) runs as an ARGUMENT to addpost(), so LAYOUT is
# still empty when it is called. gen_scenes.py asserts this set equals the
# frames addpost actually built and names both differences, so a hand-declared
# constant is fine as long as something refuses to build when it drifts.
DEVICE_FRAMES = {24, 25, 27, 28, 32, 33, 36, 38, 41, 42, 43, 44, 46, 47, 48, 50,
                 53, 56, 58, 61, 64, 71, 78, 79, 80, 82, 85, 86, 89, 90, 92}

def _rot(n):
    i = (n - 1) % 6
    c = FREE_LIST[i]
    if c in DEVICE_BARRED and n in DEVICE_FRAMES:
        pair = DEVICE_SUBSTITUTES[i]
        return pair[((n - 1) // 6) % 2]
    return c

# ONE OVERRIDE, AND IT IS FORCED BY THE BOOKEND. Scene 88 must carry scene 1's
# background, because the two bodies have to be byte-identical. The rotation
# would have given it WARM TAUPE; WARM CREAM differs from scene 87's OATMEAL on
# one side and from scene 89's SOFT IVORY on the other, so the
# no-two-adjacent-backgrounds audit is satisfied without moving anything else.
BG_OVERRIDE = {88: _rot(1)}

def bg(n):
    return BG_OVERRIDE.get(n, _rot(n))


# ============================ THE SCENES ============================

# --- the cold open: the list nobody administers (1-7) ---
add(1, bg(1), BOOKEND())

add(2, bg(2), f"Standing on the LEFT of the frame is {STUDENTS('four')}. Standing on the RIGHT of "
              f"the frame, well clear of them, is {BUILDING}. {FIG} {RES()}")

add(3, bg(3), f"Standing in a line across the middle of the frame is {CROWD()}. {FIG} {NOCAST()}")

add(4, bg(4), f"Standing in a single row across the middle of the frame is {STUDENTS('six')}. "
              f"{FIG} {RES()}")

add(5, bg(5), f"Standing on the LEFT of the frame is {STUDENTS('three')}. Standing on the RIGHT of "
              f"the frame, clear of them, is {BARS('two')}. {FIG} {RES()}")

add(6, bg(6), f"Standing in a row across the middle of the frame is "
              f"{BARS('three', 'the left-hand bar')}. {NOOBJ()}", people=False)

_SPACED = 'standing evenly spaced facing the viewer with a clear gap between each one and the next'
add(7, bg(7), f"Standing in a single row across the middle of the frame is "
              f"{STUDENTS('five', _SPACED)}. {FIG} {RES()}")

# --- the numbers, measured rather than asserted (8-13) ---
add(8, bg(8), f"Standing in a single row across the middle of the frame is {SENIORS('four')}. "
              f"{FIG} {RES()}")

add(9, bg(9), f"Standing in a row across the middle of the frame is "
              f"{BARS('two', 'the right-hand bar')}. {NOOBJ()}", people=False)

add(10, bg(10), f"Standing on the LEFT of the frame is {BUILDING}. Standing on the RIGHT of the "
                f"frame, clear of the building, is {JUNIORS('three')}. {FIG} {RES()}")

add(11, bg(11), f"Standing on the LEFT of the frame is {JUNIORS('four')}. Standing at the FAR "
                f"RIGHT of the frame, with a wide empty gap between them, is {SENIOR}. "
                f"{FIG} {RES()}")

add(12, bg(12), f"Standing at the FAR LEFT of the frame is {SENIOR}. Standing on the RIGHT of the "
                f"frame, clear of it, is {JUNIORS('three')}. {FIG} {RES()}")

add(13, bg(13), f"Standing in the CENTRE of the frame, nearer the viewer, is {SENIOR}. Standing "
                f"well BEHIND that figure, further from the viewer and smaller because of it, is "
                f"{JUNIORS('two')}. {FIG} {RES()}")

# --- the branded intro. Slotted anyway: a grid with holes in it stops being
#     addressable by arithmetic, which is the only thing it is for. The editor
#     discards this frame rather than the doc omitting it. (14) ---
add(14, bg(14), f"Standing in the CENTRE of the frame is {BUILDING}. Floating in the upper part of "
                f"the frame, well above the building and touching nothing, is {BUBBLE}. {NOOBJ()}",
    people=False)

# --- talent is true and insufficient (15-19) ---
add(15, bg(15), f"Standing in a single row across the middle of the frame is {SENIORS('three')}. "
                f"{FIG} {RES()}")

add(16, bg(16), f"Standing on the RIGHT of the frame is {SENIORS('two')}. Standing at the FAR LEFT "
                f"of the frame, well clear of them, is {BUILDING}. {FIG} {RES()}")

add(17, bg(17), f"Standing in a line across the BACK of the frame is {CROWD()}. {FIG} {NOCAST()}")

add(18, bg(18), f"Standing in a line across the middle of the frame is {PLAIN('four')} "
                f"{FIG} {NOCAST()}")

add(19, bg(19), f"Standing in a single row across the middle of the frame is {SENIORS('five')}. "
                f"{FIG} {RES()}")

# --- the two kinds of spot. The top spot is drawn as a chart, because that is
#     what it is, and the reference spot has no chart at all (20-23) ---
add(20, bg(20), f"Standing alone in the CENTRE of the frame, facing the viewer, with clear empty "
                f"space on both sides of it, is {SENIOR}. {FIG} {RES()}")

add(21, bg(21), f"Standing in a row across the middle of the frame is "
                f"{BARS('four', 'the right-hand bar')}. {NOOBJ()}", people=False)

add(22, bg(22), f"Standing in a row across the middle of the frame is "
                f"{BARS('three', 'the middle bar')}. {NOOBJ()}", people=False)

add(23, bg(23), f"Standing in a row across the LOWER part of the frame, with a wide band of empty "
                f"space above them, is {BARS('two')}. {NOOBJ()}", people=False)

# --- THE REFERENCE SPOT IS NAMED, AND THE POST APPEARS (24-28) ---
addpost(24, bg(24), T1, SENIOR_AT)
addpost(25, bg(25), T2, SENIOR_AT)

_SAME_WAY = ', and every figure in the row is turned the same way as every other, all of them facing the left-hand edge of the picture'
add(26, bg(26), f"Standing in a line across the middle of the frame is {CROWD(_SAME_WAY)}. "
                f"{FIG} {NOCAST()}")

addpost(27, bg(27), T4, SENIOR_AT)
addpost(28, bg(28), T5, SENIOR_AT, PLAIN('three'))

# --- back to the list, now that the mechanism has a name (29-35) ---
add(29, bg(29), f"Standing in a single row across the middle of the frame is {STUDENTS('five')}. "
                f"{FIG} {RES()}")

add(30, bg(30), f"Standing on the RIGHT of the frame is {STUDENTS('four')}. Standing at the FAR "
                f"LEFT of the frame, well clear of them, is {BUILDING}. {FIG} {RES()}")

add(31, bg(31), f"Standing on the LEFT of the frame is {BARS('four')}. Standing on the RIGHT of "
                f"the frame, clear of the bars, is {STUDENTS('two')}. {FIG} {RES()}")

addpost(32, bg(32), T7, SENIOR_AT)
addpost(33, bg(33), T8, SENIOR_AT)

add(34, bg(34), f"Standing in a single row across the middle of the frame, shoulder to shoulder, is "
                f"{SENIORS('five')}. {FIG} {RES()}")

add(35, bg(35), f"Standing on the LEFT of the frame is {SENIORS('four')}. Standing at the FAR "
                f"RIGHT of the frame, well clear of them, is {BUILDING}. {FIG} {RES()}")

# --- the evidence has to come from somebody else (36-37) ---
addpost(36, bg(36), T9, SENIOR_AT)

add(37, bg(37), f"Standing in a line across the middle of the frame is {CROWD()}. {FIG} {NOCAST()}")

# --- THE JUNIOR. JUNIOR_AT lives here and nowhere before it (38-42) ---
addpost(38, bg(38), T3, JUNIOR_AT, SENIOR)

add(39, bg(39), f"Standing at the FAR LEFT of the frame is {JUNIOR}. Standing on the RIGHT of the "
                f"frame, with a wide empty gap between them, is {SENIORS('three')}. {FIG} {RES()}")

add(40, bg(40), f"Standing on the LEFT of the frame is {JUNIOR}. Standing on the RIGHT of the "
                f"frame, the same height as it and facing it, is {SENIOR}. {FIG} {RES()}")

# T4, NOT T5, AND THE REASON IS A COMPOSITION CONFLICT RATHER THAN A WORDING
# ONE. T5 puts its second group on the RIGHT of the frame, and JUNIOR_AT
# separately requires the indigo figure to stand "off at the far side of the
# frame on the bare ground". With three plain figures already occupying that
# far side there is nowhere for the indigo figure to go, and the model simply
# dropped it - twice, in two fresh threads, which is this repo's own signal to
# stop resending and change the picture. T4 puts its group BEHIND the post
# instead, which leaves both sides of the frame free, and it keeps the crowd
# that this window is about. Scene 28 is the same T5-plus-PLAIN shape with an
# occupied state and it rendered correctly, so this was luck rather than a
# rule - the conflict was latent in both.
addpost(41, bg(41), T4, JUNIOR_AT)
addpost(42, bg(42), T6, JUNIOR_AT)

# --- THE THESIS FRAME. BOTH_AT starts at the window where the junior ends up
#     performing beside the man he studied (43-48) ---
addpost(43, bg(43), T1, BOTH_AT)
addpost(44, bg(44), T4, BOTH_AT)

add(45, bg(45), f"Standing in the CENTRE of the frame is {JUNIOR}. Standing in a line well BEHIND "
                f"that figure, further from the viewer, is {SENIORS('two')}. {FIG} {RES()}")

addpost(46, bg(46), T8, BOTH_AT)
addpost(47, bg(47), T2, BOTH_AT)
addpost(48, bg(48), T9, BOTH_AT)

# --- the nickname, and the juniors who keep giving the answer (49-57) ---
add(49, bg(49), f"Standing on the LEFT of the frame is {JUNIORS('three')}. Standing at the FAR "
                f"RIGHT of the frame, well clear of them, is {SENIOR}. {FIG} {RES()}")

addpost(50, bg(50), T7, SENIOR_AT)

add(51, bg(51), f"Standing on the LEFT of the frame is {BARS('three')}. Standing on the RIGHT of "
                f"the frame, clear of the bars, is {PLAIN('two')} {FIG} {NOCAST()}")

_FACING_R = 'standing shoulder to shoulder and all of them facing the right-hand edge of the picture'
add(52, bg(52), f"Standing on the LEFT of the frame is {JUNIORS('four', _FACING_R)}. Standing "
                f"at the FAR RIGHT of the frame, facing them, is {SENIOR}. {FIG} {RES()}")

addpost(53, bg(53), T3, JUNIOR_AT, SENIORS('two'))

add(54, bg(54), f"Standing at the FAR LEFT of the frame is {JUNIORS('two')}. Standing on the RIGHT "
                f"of the frame, with a wide empty gap between them, is {SENIOR}. {FIG} {RES()}")

add(55, bg(55), f"Standing on the LEFT of the frame is {JUNIOR}. Floating on the RIGHT of the "
                f"frame, well clear of the figure and touching nothing, is {BUBBLE}. {FIG} {RES()}")

addpost(56, bg(56), T5, JUNIOR_AT, SENIORS('two'))

add(57, bg(57), f"Standing in the CENTRE of the frame, nearer the viewer and facing the viewer, is "
                f"{SENIOR}. Standing in a line well BEHIND that figure, further from the viewer, is "
                f"{CROWD()}. {FIG} {RES()}")

# --- the honest problem: being early is not paid at full price (58-64) ---
addpost(58, bg(58), T6, SENIOR_AT)

add(59, bg(59), f"Standing in a row across the middle of the frame is "
                f"{BARS('three', 'the right-hand bar')}. {NOOBJ()}", people=False)

_SAME_H = 'standing shoulder to shoulder facing the viewer, all of them the same height as the figure on the left'
add(60, bg(60), f"Standing at the FAR LEFT of the frame is {SENIOR}. Standing on the RIGHT of the "
                f"frame, clear of it, is {JUNIORS('three', _SAME_H)}. "
                f"{FIG} {RES()}")

addpost(61, bg(61), T3, JUNIOR_AT, SENIORS('three'))

_WIDE_ROW = ', and the row is drawn wider than it is tall so that it reaches most of the way across the frame'
add(62, bg(62), f"Standing in a line across the middle of the frame is {CROWD(_WIDE_ROW)}. "
                f"{FIG} {NOCAST()}")

add(63, bg(63), f"Standing on the LEFT of the frame is {BUILDINGS('two')}. Standing on the RIGHT "
                f"of the frame, clear of the buildings, is {JUNIORS('two')}. {FIG} {RES()}")

# T8 rather than T1, and the audit is why: scene 24 is also T1/SENIOR_AT and
# the rotation gives both of them PALE STONE, so the two prompts came out
# byte-identical. Differentiated rather than waived - the window is about the
# gap between respect and sales, so the institutions behind the post belong in
# it anyway.
addpost(64, bg(64), T8, SENIOR_AT)

# --- time. The regulator, the seven year mark, and the group that hit it (65-70) ---
add(65, bg(65), f"Standing on the LEFT of the frame is {BUILDING}. Floating on the RIGHT of the "
                f"frame, well clear of the building and touching nothing, is {BUBBLE}. {NOOBJ()}",
    people=False)

add(66, bg(66), f"Standing in a row in the LOWER part of the frame is {BUILDINGS('two')}. Floating "
                f"in the upper part of the frame, well above them and touching nothing, is "
                f"{BUBBLE}. {NOOBJ()}", people=False)

add(67, bg(67), f"Standing in a row across the middle of the frame is {BARS('six')}. {NOOBJ()}",
    people=False)

add(68, bg(68), f"Standing in a single row across the middle of the frame is {PLAIN('four')} "
                f"{FIG} {NOCAST()}")

add(69, bg(69), f"Standing in a line on the LEFT of the frame is {PLAIN('three')} Standing at the "
                f"FAR RIGHT of the frame, with a wide empty gap between, is {BARS('two')}. "
                f"{FIG} {NOCAST()}")

add(70, bg(70), f"Standing in the CENTRE of the frame is {BUILDING}. Standing at the FAR RIGHT of "
                f"the frame, clear of the building, is {BARS('three')}. {NOOBJ()}", people=False)

# --- and now the same clock, against the group that cleared it twice (71-75) ---
addpost(71, bg(71), T2, SENIOR_AT)

add(72, bg(72), f"Standing on the LEFT of the frame is {SENIORS('four')}. Standing at the FAR "
                f"RIGHT of the frame, behind them, is {BUILDING}. {FIG} {RES()}")

add(73, bg(73), f"Standing in a row across the middle of the frame is "
                f"{BARS('six', 'the right-hand bar')}. {NOOBJ()}", people=False)

add(74, bg(74), f"Standing spread far apart across the frame, each one well clear of the others "
                f"with a wide gap between every pair, is {SENIORS('four')}. {FIG} {RES()}")

add(75, bg(75), f"Standing in a single row in the LOWER part of the frame, shoulder to shoulder "
                f"and facing the viewer, is {SENIORS('four')}. {FIG} {RES()}")

# --- survival alone is not the rarity it was (76-78) ---
add(76, bg(76), f"Standing in a line across the middle of the frame is {CROWD()}. {FIG} {NOCAST()}")

add(77, bg(77), f"Standing in a single row across the middle of the frame is {PLAIN('five')} "
                f"{FIG} {NOCAST()}")

addpost(78, bg(78), T4, SENIOR_AT)

# --- EMPTY. The fate of every other reference point: the influence outlives the
#     group, so the post is still standing and nobody is beside it (79-85) ---
addpost(79, bg(79), T1, EMPTY)
addpost(80, bg(80), T6, EMPTY)

add(81, bg(81), f"Standing in a single row across the middle of the frame is {SENIORS('four')}, "
                f"with one straight horizontal CHARCOAL GRAPHITE GREY ground line running the full "
                f"width of the frame beneath them. {FIG} {RES()}")

addpost(82, bg(82), T9, SENIOR_AT)

add(83, bg(83), f"Standing in a row in the LOWER part of the frame is {BUILDINGS('three')}. "
                f"Standing in a line in the upper part of the frame, well above and behind them, is "
                f"{SENIORS('four')}. {FIG} {RES()}")

add(84, bg(84), f"Standing on the RIGHT of the frame is {SENIOR}. Standing at the FAR LEFT of the "
                f"frame, well clear of it, is {BUILDING}. {FIG} {RES()}")

addpost(85, bg(85), T7, EMPTY)

# --- bottom line (86-92) ---
addpost(86, bg(86), T5, SENIOR_AT, JUNIORS('two'))

add(87, bg(87), f"Standing in a row across the middle of the frame is "
                f"{BARS('four', 'the left-hand bar')}. {NOOBJ()}", people=False)

add(88, bg(88), BOOKEND())

addpost(89, bg(89), T3, SENIOR_AT, JUNIORS('three'))
addpost(90, bg(90), T2, BOTH_AT)

add(91, bg(91), f"Standing in a line across the middle of the frame is {CROWD(_WIDE_ROW)}. "
                f"{FIG} {NOCAST()}")

addpost(92, bg(92), T1, EMPTY)

# --- the branded sign-off (93) ---
add(93, bg(93), f"Standing on the LEFT of the frame is {BUILDING}. Floating on the RIGHT of the "
                f"frame, well above the ground and touching nothing, is {BUBBLE}. {NOOBJ()}",
    people=False)
