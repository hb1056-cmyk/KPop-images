# -*- coding: utf-8 -*-
"""The 76 scenes. Edit here; 03-scenes.md is generated and must not be hand-edited.

Fixed grid, 10s. Frame N starts at (N-1)*10s.

The spine is ONE CIRCLE ON THE GROUND AND WHO IS STANDING IN IT. The script's
argument is that the protest was defending an unwritten rule - a ticket buys a
stage on which only the members are worth looking at - so the thing being
rationed is attention, and the device is attention drawn as a place: a large
flat ochre circle, and the question of whose feet are inside it.

Four states, in the order the script earns them: the member alone in the circle
(the old arrangement, and the protest's demand), the dancer alone in it (what
the competition shows did), both of them in it together (the industry change),
and the circle empty (the last act, where the fans turn on the people they said
they were defending).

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
STATE_NAMES = {MEMBER_IN: 'MEMBER_IN', DANCER_IN: 'DANCER_IN',
               BOTH_IN: 'BOTH_IN', EMPTY: 'EMPTY'}

def CIRCLEOF(state):
    """The circle, always with its invariant attached, always with its state
    stated, and always with the no-straddling rule - which is the one way the
    drawing could fail to answer the question the frame is asking."""
    return f"{CIRCLE}. {state}. {EDGE}. {CIRCLE_FIXED}."

def addcircle(n, bg, layout, state, who=None):
    """A device frame. Records WHICH layout and WHICH state were used, so the
    audit reads the facts instead of trying to recover them from the prose,
    where the circle, the state, the figures and the edge rule are all clause
    constants and subtract to the same skeleton."""
    LAYOUT[n] = layout.__name__
    STATE[n] = STATE_NAMES[state]
    named = state is not EMPTY       # the three occupied states name figures
    add(n, bg, layout(CIRCLEOF(state), who), people=named or who is not None)

# ---- the nine circle layouts ----
#
# The rule is bts-not-everyone-can's, not jennie-borrowed-cool's, and for the
# same reason: this device is rich enough that consecutive frames do not blur,
# and the script's best pair is two consecutive circle frames with the occupancy
# changed. So ALL NINE LAYOUTS GET USED, and no two consecutive circle frames
# share BOTH their layout and their state.

def T1(h, w):
    assert w is None
    return (f"Lying in the CENTRE of the frame, with clear empty space on both sides, is {h} "
            f"{FIG if 'jacket' in h else ''} {RES() if 'jacket' in h else NOOBJ(True)}")

def T2(h, w):
    assert w is None
    return (f"Lying in the CENTRE of the frame is {h} Standing well BEHIND the circle, clear of it, "
            f"is {BUILDING}. {FIG if 'jacket' in h else ''} "
            f"{RES() if 'jacket' in h else NOOBJ(True)}")

def T3(h, w):
    return (f"Lying on the RIGHT of the frame is {h} Standing at the FAR LEFT of the frame, well "
            f"clear of the circle with a wide gap between, is {w}. {FIG} {RES()}")

def T4(h, w):
    assert w is None
    return (f"Lying in the CENTRE of the frame is {h} Standing in a line well BEHIND the circle and "
            f"clear of it is {CROWD()}. {FIG} {RES()}")

def T5(h, w):
    return (f"Lying on the LEFT of the frame is {h} Standing on the RIGHT of the frame, well clear "
            f"of the circle with a wide gap between, is {w}. {FIG} {RES()}")

def T6(h, w):
    assert w is None
    return (f"Lying in the LOWER CENTRE of the frame is {h} Floating in the upper part of the frame, "
            f"well above the circle and touching nothing, is {BUBBLE}. "
            f"{FIG if 'jacket' in h else ''} {RES() if 'jacket' in h else NOOBJ(True)}")

def T7(h, w):
    assert w is None
    return (f"Lying on the LEFT of the frame is {h} Standing on the RIGHT of the frame, well clear "
            f"of the circle, is {SLOTS('three')}. {FIG if 'jacket' in h else ''} "
            f"{RES() if 'jacket' in h else NOOBJ(True)}")

def T8(h, w):
    assert w is None
    return (f"Lying in the CENTRE of the frame is {h} Standing in a row well BEHIND the circle and "
            f"clear of it is {BUILDINGS('two')}. {FIG} {RES()}")

def T9(h, w):
    """The thesis frame: the circle, the truck that came to object to who is in
    it, and the building the truck was parked outside. The only frame in the set
    that puts all three of them together."""
    assert w is None
    return (f"Lying in the CENTRE of the frame is {h} Standing at the FAR LEFT of the frame is "
            f"{TRUCK}. Standing at the FAR RIGHT of the frame is {BUILDING}. {FIG} {RES()}")


# ---- the bookend ----
#
# The grid decides the cut points, so a bookend has to be written in
# deliberately; a cut-point doc would have produced one naturally. Scenes 1 and
# 74 are the same picture twelve minutes apart: the truck, parked outside the
# building, with nobody there. gen_scenes.py asserts the two bodies are
# byte-identical and that no OTHER pair is, which proves the prompt matches and
# nothing more - the second one still gets read by eye.
def BOOKEND():
    return (f"Standing on the LEFT of the frame is {TRUCK}. Standing on the RIGHT of the frame, "
            f"behind the truck, is {BUILDING}, with one straight horizontal CHARCOAL GRAPHITE GREY "
            f"ground line running the full width of the frame beneath both of them. {SAME_TRUCK}. "
            f"{NOOBJ()}")


# ---- backgrounds ----
#
# Six free colours on a fixed rotation, with one measured exception.
#
# THE CIRCLE IS BARRED FROM WARM TAUPE AND FROM SAND BEIGE. Warm taupe is barred
# on bts-not-everyone-can's measurement: of the six free colours it is the only
# one that renders as a mid-tone (modal luminance 141-178 against 194-242 for
# the other five), which is why a pale prop on it measured as absent at 0.02% of
# frame while being plainly visible to a person. Sand beige is barred on hue:
# WARM OCHRE is a warm yellow-brown and the frame checker's ochre predicate
# needs r-g>40 and g-b>45, which a warm beige ground sits close enough to that a
# large ochre shape on it is the hue-adjacency case docs/prompting.md records.
# Both bars are enforced in gen_scenes.py over the frames addcircle actually
# built, not over this list.
FREE_LIST = ['warm cream', 'sand beige', 'oatmeal', 'warm taupe', 'soft ivory', 'pale stone']
DEVICE_SAFE = 'pale stone'
DEVICE_BARRED = ('warm taupe', 'sand beige')

# Declared by hand because bg(n) runs as an ARGUMENT to addcircle(), so LAYOUT
# is still empty when it is called. gen_scenes.py asserts this set equals the
# frames addcircle actually built and names both differences, so a hand-declared
# constant is fine as long as something refuses to build when it drifts.
DEVICE_FRAMES = {22, 23, 24, 26, 28, 29, 30, 31, 33, 34, 35, 38, 39, 48, 49, 50,
                 51, 52, 56, 58, 66, 69, 71, 72, 73}

def _rot(n):
    c = FREE_LIST[(n - 1) % 6]
    if c in DEVICE_BARRED and n in DEVICE_FRAMES:
        return DEVICE_SAFE
    return c

# TWO OVERRIDES, AND BOTH ARE FORCED BY THE BOOKEND.
#
# Scene 74 must carry scene 1's background, because the two bodies have to be
# byte-identical. The rotation gives scene 73 WARM CREAM as well - (73-1) % 6 is
# 0, the same index as scene 1 - so the bookend would have sat next to a frame
# of its own colour, which the no-two-adjacent-backgrounds audit refuses. Scene
# 73 is therefore moved to SOFT IVORY, which differs from scene 72's PALE STONE
# on one side and from the bookend's WARM CREAM on the other.
BG_OVERRIDE = {73: 'soft ivory', 74: _rot(1)}

def bg(n):
    return BG_OVERRIDE.get(n, _rot(n))


# ============================ THE SCENES ============================

# --- the hook: the truck, the demand, and the turn (1-5) ---
add(1, bg(1), BOOKEND(), people=False)

add(2, bg(2), f"Standing on the LEFT of the frame is {TRUCK}. Standing at the FAR RIGHT of the "
              f"frame, well clear of the truck, is {DANCER}, turned away from the truck and facing "
              f"the right-hand edge of the picture. {FIG} {RES()}")

add(3, bg(3), f"Standing in a single row across the middle of the frame is {DANCERS('four')}. "
              f"{FIG} {RES()}")

add(4, bg(4), f"Standing on the LEFT of the frame is {TRUCK}. Standing on the RIGHT of the frame, "
              f"side by side and the same height as one another, are {MEMBER} and, next to it, "
              f"{DANCER}. {FIG} {RES()}")

add(5, bg(5), f"Standing along the LEFT of the frame is {TRUCKS('two')}. Standing on the RIGHT of "
              f"the frame, clear of the trucks, is {MEMBERS('three')}. {FIG} {RES()}")

# --- the branded intro. Slotted anyway: a grid with holes in it stops being
#     addressable by arithmetic, which is the only thing it is for. The editor
#     discards this frame rather than the doc omitting it. (6) ---
add(6, bg(6), f"Standing in the CENTRE of the frame is {BUILDING}. Floating in the upper part of "
              f"the frame, well above the building and touching nothing, is {BUBBLE}. {NOOBJ()}",
    people=False)

# --- what happened: the posts, the hashtag, the screens (7-11) ---
add(7, bg(7), f"Standing in a line across the BACK of the frame is {CROWD()}. Standing alone in "
              f"the FOREGROUND in front of them, facing the viewer, is {DANCER}. {FIG} {RES()}")

add(8, bg(8), f"Standing in a single row across the middle of the frame is {DANCERS('three')}. "
              f"{FIG} {RES()}")

add(9, bg(9), f"Standing on the RIGHT of the frame is {TRUCK}. Standing in a line on the LEFT of "
              f"the frame, clear of the truck, is {CROWD()}. {FIG} {NOCAST()}")

add(10, bg(10), f"Standing in the CENTRE of the frame is {TRUCK}. Standing on the RIGHT of the "
                f"frame, clear of the truck and facing it, is {FANS('three')}. {FIG} {RES()}")

add(11, bg(11), f"Standing on the LEFT of the frame is {MEMBER}. Standing on the RIGHT of the "
                f"frame, with one clear wide gap between the two of them and nothing in the gap, "
                f"is {DANCER}. {FIG} {RES()}")

# --- the generous reading, and why it does not explain the ask (12-21) ---
add(12, bg(12), f"Standing in the CENTRE of the frame is {TRUCK}. Standing at the FAR LEFT of the "
                f"frame, well clear of the truck, is {FANS('one')}. {FIG} {RES()}")

add(13, bg(13), f"Standing at the FAR LEFT of the frame is {FANS('one')}. Standing at the FAR "
                f"RIGHT of the frame, with a wide empty gap across the middle of the picture "
                f"between them, is {MEMBER}. {FIG} {RES()}")

add(14, bg(14), f"Standing in the CENTRE of the frame, nearer the viewer and squarely in front of "
                f"the other figure so that it partly blocks the view of it, is {DANCER}. Standing "
                f"BEHIND that figure, further from the viewer and partly hidden by it, is {MEMBER}. "
                f"{FIG} {RES()}")

add(15, bg(15), f"Standing in a line across the middle of the frame is {CROWD()}. {FIG} {NOCAST()}")

add(16, bg(16), f"Standing on the LEFT of the frame is {DANCERS('two')}. Standing on the RIGHT of "
                f"the frame, clear of them, is {MEMBERS('two')}. {FIG} {RES()}")

add(17, bg(17), f"Standing on the LEFT of the frame is {BUILDING}. Floating on the RIGHT of the "
                f"frame, touching nothing, is {BUBBLE}. {NOOBJ()}", people=False)

add(18, bg(18), f"Standing in a single row across the middle of the frame is {PLAIN('four')} "
                f"{FIG} {NOCAST()}")

add(19, bg(19), f"Standing on the RIGHT of the frame is {TRUCK}. Standing at the FAR LEFT of the "
                f"frame, walking away from the truck and facing the left-hand edge of the picture, "
                f"is {DANCER}. {FIG} {RES()}")

add(20, bg(20), f"Standing in the CENTRE of the frame, nearer the viewer, is {MEMBER}. Standing "
                f"well BEHIND that figure, further from the viewer and smaller because of it, is "
                f"{DANCER}. {FIG} {RES()}")

add(21, bg(21), f"Standing on the LEFT of the frame is {TRUCK}. Standing on the RIGHT of the "
                f"frame, behind the truck, is {BUILDING}. {NOOBJ()}", people=False)

# --- THE RULE IS NAMED, AND THE CIRCLE APPEARS (22-29) ---
addcircle(22, bg(22), T1, MEMBER_IN)
addcircle(23, bg(23), T5, MEMBER_IN, FANS('three'))
addcircle(24, bg(24), T2, MEMBER_IN)

add(25, bg(25), f"Standing on the LEFT of the frame is {TRUCK}. Standing on the RIGHT of the "
                f"frame, facing the truck, is {FANS('two')}. {FIG} {RES()}")

addcircle(26, bg(26), T7, MEMBER_IN)

add(27, bg(27), f"Standing in a row across the middle of the frame is "
                f"{SLOTS('three', 'the right-hand bar')}. {NOOBJ()}", people=False)

addcircle(28, bg(28), T4, MEMBER_IN)
addcircle(29, bg(29), T1, MEMBER_IN)

# --- the dancers changed. DANCER_IN lives here and nowhere else (30-35) ---
addcircle(30, bg(30), T3, DANCER_IN, MEMBER)
addcircle(31, bg(31), T6, DANCER_IN)

add(32, bg(32), f"Standing in a single row across the middle of the frame is {MEMBERS('five')}. "
                f"Standing in that same row, at the right-hand end of it and at exactly the same "
                f"height as the others so that it is plainly one of the row, is {DANCER}. "
                f"{FIG} {RES()}")

addcircle(33, bg(33), T1, BOTH_IN)
addcircle(34, bg(34), T4, BOTH_IN)
addcircle(35, bg(35), T2, BOTH_IN)

# --- the group makes its own work (36-39) ---
add(36, bg(36), f"Standing in a single row across the middle of the frame is {MEMBERS('five')}. "
                f"{FIG} {RES()}")

add(37, bg(37), f"Standing on the LEFT of the frame is {BUILDING}. Floating above the building and "
                f"touching nothing is {BUBBLE}. Standing at the FAR RIGHT of the frame, clear of "
                f"the building, is {MEMBER}. {FIG} {RES()}")

addcircle(38, bg(38), T8, BOTH_IN)
addcircle(39, bg(39), T9, BOTH_IN)

# --- the same week: the shield truck and the weapon truck (40-47) ---
add(40, bg(40), f"Standing in a row across the middle of the frame is {TRUCKS('two')}. {NOOBJ()}",
    people=False)

add(41, bg(41), f"Standing on the LEFT of the frame is {TRUCKS('two')}. Standing on the RIGHT of "
                f"the frame, behind the trucks, is {BUILDING}. {NOOBJ()}", people=False)

add(42, bg(42), f"Standing on the LEFT of the frame is {TRUCK}. Standing on the RIGHT of the "
                f"frame, behind it, is {BUILDING}. Standing in front of the truck, facing it, is "
                f"{FANS('two')}. {FIG} {RES()}")

add(43, bg(43), f"Standing on the LEFT of the frame, facing the left-hand edge of the picture, is "
                f"{TRUCK}. Standing on the RIGHT of the frame, turned the opposite way from the first one and "
                f"facing the right-hand edge of the picture, is {TRUCK_SECOND}. "
                f"The two trucks are back to back with a wide empty gap between them. {NOOBJ()}",
    people=False)

add(44, bg(44), f"Standing on the LEFT of the frame is {BUILDING}. Standing at the FAR RIGHT of "
                f"the frame, as far from the building as the picture allows and facing away from "
                f"it, is {MEMBER}. {FIG} {RES()}")

add(45, bg(45), f"Standing in the CENTRE of the frame is {TRUCK}. Standing behind it on the RIGHT "
                f"of the frame is {BUILDING}. {NOOBJ()}", people=False)

add(46, bg(46), f"Standing on the LEFT of the frame is {TRUCK}. Standing on the RIGHT of the "
                f"frame is {TRUCK_SECOND}. Standing in the CENTRE of the frame, "
                f"between the two trucks, is {MEMBER}. {FIG} {RES()}")

add(47, bg(47), f"Standing on the RIGHT of the frame is {TRUCK}. Standing in a line on the LEFT of "
                f"the frame, clear of it, is {CROWD()}. {FIG} {NOCAST()}")

# --- the protest turns on the group. THE CIRCLE EMPTIES (48-52) ---
addcircle(48, bg(48), T1, EMPTY)
addcircle(49, bg(49), T5, EMPTY, FANS('three'))
addcircle(50, bg(50), T7, EMPTY)
addcircle(51, bg(51), T3, EMPTY, MEMBER)
addcircle(52, bg(52), T5, EMPTY, FANS('three'))

# --- who is allowed to stand close (53-55) ---
add(53, bg(53), f"Standing on the LEFT of the frame is {DANCERS('three')}. Standing on the RIGHT "
                f"of the frame, facing them across a wide empty gap, is {FANS('three')}. "
                f"{FIG} {RES()}")

add(54, bg(54), f"Standing on the RIGHT of the frame is {BUILDING}. Floating on the LEFT of the "
                f"frame, touching nothing, is {BUBBLE}. {NOOBJ()}", people=False)

add(55, bg(55), f"Floating in the CENTRE of the frame, touching nothing and with clear empty space "
                f"all round it, is {BUBBLE}. {NOOBJ()}", people=False)

# --- the counter-fandom, and the doubt about who spoke (56-59) ---
addcircle(56, bg(56), T1, BOTH_IN)

add(57, bg(57), f"Standing in a single row across the middle of the frame is {FANS('four')}, and "
                f"THE ROW IS SPLIT DOWN THE MIDDLE BY WHICH WAY THE FIGURES FACE: the two figures "
                f"on the left of the row are turned to face the left-hand edge of the picture and "
                f"the two figures on the right of the row are turned to face the right-hand edge, "
                f"so that the row plainly looks two opposite ways. {FIG} {RES()}")

addcircle(58, bg(58), T2, BOTH_IN)

add(59, bg(59), f"Standing on the LEFT of the frame is {TRUCK}. Standing in a line on the RIGHT of "
                f"the frame is {CROWD(', and about half of the figures in the row are turned to '
                'face the truck while the other half are turned away from it toward the '
                'right-hand edge of the picture')}. {FIG} {NOCAST()}")

# --- it is not a Seventeen story (60-63) ---
add(60, bg(60), f"Standing on the RIGHT of the frame is {TRUCK}. Standing on the LEFT of the "
                f"frame, behind nothing and clear of the truck, is {BUILDING}. {NOOBJ()}",
    people=False)

add(61, bg(61), f"Standing in a single row across the middle of the frame is {MEMBERS('six')}. "
                f"Standing at the FAR RIGHT of the frame, well clear of the row with a wide gap "
                f"between, is {DANCER}. {FIG} {RES()}")

add(62, bg(62), f"Standing in a row across the middle of the frame is {TRUCKS('three')}. "
                f"{NOOBJ()}", people=False)

add(63, bg(63), f"Standing along the LEFT of the frame is {TRUCKS('three')}. Standing at the FAR "
                f"RIGHT of the frame, clear of the trucks, is {MEMBERS('two')}. {FIG} {RES()}")

# --- the company answers the other truck (64-66) ---
add(64, bg(64), f"Standing in the CENTRE of the frame is {BUILDING}. Floating above it and "
                f"touching nothing is {BUBBLE}. {NOOBJ()}", people=False)

add(65, bg(65), f"Standing in a row across the middle of the frame is {BUILDINGS('two')}. "
                f"Floating above them and touching nothing is {BUBBLE}. {NOOBJ()}", people=False)

addcircle(66, bg(66), T6, EMPTY)

# --- the price (67-70) ---
add(67, bg(67), f"Standing on the LEFT of the frame is {TRUCK}. Standing on the RIGHT of the "
                f"frame, facing it, is {FANS('one')}. {FIG} {RES()}")

add(68, bg(68), f"Standing in the CENTRE of the frame is {TRUCK}. Standing immediately beside it "
                f"on the RIGHT, facing the viewer, is {FANS('one')}. Standing at the FAR LEFT of "
                f"the frame, small and far away, is {BUILDING}. {FIG} {RES()}")

addcircle(69, bg(69), T3, EMPTY, FANS('one'))

add(70, bg(70), f"Standing alone on the LEFT of the frame is {FANS('one')}. Standing in a long "
                f"line across the RIGHT of the frame, clear of that figure, is {CROWD()}. "
                f"{FIG} {RES()}")

# --- bottom line (71-74) ---
addcircle(71, bg(71), T4, MEMBER_IN)
addcircle(72, bg(72), T5, MEMBER_IN, FANS('three'))
addcircle(73, bg(73), T1, BOTH_IN)

add(74, BG_OVERRIDE[74], BOOKEND(), people=False)

# --- the sign-off. Slotted for the same arithmetic reason as scene 6. (75-76) ---
add(75, bg(75), f"Standing in a single row across the middle of the frame is {PLAIN('six')} "
                f"{FIG} {NOCAST()}")

add(76, bg(76), f"Standing on the RIGHT of the frame is {BUILDING}. Floating on the LEFT of "
                f"the frame, well clear of the building and touching nothing, is {BUBBLE}. "
                f"{NOOBJ()}", people=False)
