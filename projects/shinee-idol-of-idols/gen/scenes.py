#!/usr/bin/env python3
"""The 45 scenes for shinee-idol-of-idols.

Beats 5, 31 and 48 are the branded intro, the mid-roll call to action and the
sign-off. They keep their place in the cut list so every later timestamp
stays true, but they get NO scene - they belong to the editor. BRANDED below
is asserted against 03-chunks.json at build time, in both directions.

Formalizes projects/shinee-idol-of-idols/03-scenes.md's hand-authored
editorial read (the "Suggested palette" section and the 47-row table) into
the audited clause/guard architecture bts-exo-doors introduced, following
viviz-the-receipt's gen_scenes.py closely, with the structural simplification
this video's content actually calls for: only ONE accent prop family (the
ranking/citation evidence devices), not three, and no COMPANY/agency-
building theme at all.

MODES
  res          a named role appears        -> RES()
  nocast       figures, but no role named  -> NOCAST()
  noobj        no figures at all           -> NOOBJ(present)

A "glowing silhouette" counts as a figure for mode purposes even when the
scene is otherwise abstract (a spotlight, a distant glow) - it is still
figure-shaped and still represents a person, so MUTED GOLD never ends up
doing double duty as an object colour. An inanimate prop (a trophy shelf, a
tree, a flagpole) never takes a reserved colour even when it is thematically
"about" SHINee - see clauses.py's module docstring.

`present`, the subset of {'evidence'} actually drawn, is NOT hand-tracked
per scene - derived from the body text itself via accents_in() below, the
mirror of drawn_colours(), same reasoning the two prior projects used
(hand-tracking produced real bugs there).

THE GROUND IS NOT HAND-PICKED either: compose() reads which reserved and
pinned colours a scene's prose actually names and takes the first ground in
that scene's own rotation that does not clash.

TEXT_LABELS is the table (see clauses.LABEL/WORDS and 03-scenes.md's own
quoted dates, nomination line and ranking terms): a beat listed here drops
NOWORDS and renders its named strings instead, verbatim, on the named
carrier. A beat NOT listed here keeps NOWORDS unchanged. Every label here is
lifted from a quoted word, a date, a ranking position or a company/forum
name already present in 03-scenes.md's editorial prose - none is invented
filler, and none is ever an individual's real name (identity stays carried
by jacket colour alone, per REAL_PEOPLE in gen_scenes.py). Ranking POSITIONS
(1ST/2ND/3RD) are rendered deliberately: 03-scenes.md's own beat 26 already
says the podium figures are "labeled by position, not likeness," so a
position label is the one piece of text this video's podium can safely
carry.
"""
import clauses as C

BRANDED = [5, 31, 48]

TEXT_LABELS = {
    3:  [("engraved plaque", "HARD TO COPY")],
    15: [("calendar page", "2010")],
    16: [("nomination certificate", "BEST DANCE PERFORMANCE - MAMA")],
    22: [("exam-clipboard shape", "EXAM")],
    25: [("small calendar tag beside the ranking board", "2021"),
         ("ranking board itself", "INSTIZ")],
    26: [("tallest, back podium step", "1ST"),
         ("podium step nearer the MUTED GOLD figure", "2ND"),
         ("remaining podium step", "3RD")],
    27: [("tallest, back podium step", "1ST"),
         ("podium step nearer the MUTED GOLD figure", "2ND"),
         ("remaining podium step", "3RD")],
    37: [("left company zone", "SM"), ("right company zone", "HYBE")],
    39: [("left company zone", "SM"), ("right company zone", "KQ ENTERTAINMENT")],
    41: [("calendar", "2008")],
    46: [("flagpole", "THE STANDARD")],
}

# A scene is (n, mode, body).
S_RAW = [

# ---- the gap, stated plainly ------------------------------------------------
(1, 'noobj',
 "One single flat WHITE trophy-shelf shape, small and modest, holds a few "
 "small flat trophy shapes. On either side of it stand two separate flat "
 "BLACK record-disc-stack shapes, each drawn far taller than the shelf, "
 "towering over it."),

(2, 'nocast',
 f"{C.ROWOF('five')}, all turned to face the same direction, looking past "
 "the two tall BLACK record-disc-stack shapes toward one single modest, "
 "warmly glowing flat WHITE stage shape in the distance."),

(3, 'noobj',
 "One single flat BLACK balance-scale shape: one pan piled high with small "
 "flat WHITE record-disc shapes; the other pan holds one single small flat "
 "WHITE engraved-plaque shape. The plaque's pan sits lower than the discs' "
 "pan."),

(4, 'noobj',
 f"One single hand unrolls {C.SCROLL} only partway, only its top few slots "
 "lit from within. One slot near the top glows brighter than the rest."),

# ---- the mirror, the exam --------------------------------------------------
(6, 'nocast',
 "One small plain figure stands spotlit on a small flat WHITE riser. Behind "
 "it, several faint, paler outlines of the exact same silhouette fan out "
 "like a rubber stamp repeated across the background."),

(7, 'noobj',
 "One single flat WHITE practice-room mirror shape stands upright, "
 "reflecting one single small flat WHITE screen mounted just behind it, "
 "the screen playing a bright stage clip."),

(8, 'nocast',
 "One small plain trainee figure points at one single flat BLACK "
 "chalkboard shape covered in short unreadable scribble-marks standing in "
 "for a list, with one single mark near the top circled twice."),

(9, 'nocast',
 "One small plain trainee figure holds up one single flat WHITE "
 "sign-board shape, blank except for one large flat BLACK question-mark "
 "shape in its centre."),

# ---- the citing idols, one at a time ---------------------------------------
(10, 'res',
 f"{C.CITE('one', ' holding open a flat WHITE magazine shape')}. Beside him "
 "floats one single small flat WHITE screen shape, replaying a stage "
 "silhouette."),

(11, 'res',
 f"{C.CITE('one', ', shrugging, standing in front of a shelf of blank flat WHITE poster-outline shapes')}, "
 "only one of which is lit and shown in colour."),

(12, 'res',
 f"{C.CITE('one', ' holding a small flat WHITE framed-sketch shape up at arm length')}. "
 "Small flat star shapes drift gently around the frame."),

(13, 'res',
 f"{C.CITE('five', ', standing together in a loose cluster, all pointing toward one shared flat WHITE screen shape')}."),

(14, 'nocast',
 "One small plain figure pushes aside two floating icon shapes - one flat "
 "BLACK trophy icon, one flat BLACK bar-chart icon - and steps toward one "
 "single flat WHITE glowing spotlight icon instead."),

(15, 'noobj',
 "One single flat WHITE calendar page turns, revealing a date. A small "
 "flat spark-shaped emblem sits stitched into a stage backdrop just behind "
 "it."),

(16, 'noobj',
 "One single flat WHITE nomination-certificate shape hangs pinned to a "
 "wall beside one single flat BLACK stylised music-awards trophy icon."),

(17, 'res',
 f"{C.SHINEE('one', ' mid-dance-move, one sharp angular hand shape held up')}. "
 "Several paler, identical angular hand-shape outlines radiate outward "
 "from the figure like freeze-frame echoes."),

(18, 'noobj',
 "Two separate flat WHITE record-disc shapes slide toward each other from "
 "opposite sides of the frame and fuse into one single spinning disc "
 "shape."),

(19, 'nocast',
 "One small plain choreographer figure sketches flat BLACK movement-arrow "
 "shapes on a flat WHITE whiteboard shape. Two small plain unlabeled "
 "silhouette-tag shapes are pinned beside the sketch, each left "
 "deliberately blank."),

(20, 'res',
 f"{C.SHINEE('one', ' mid-routine')}, one single small flat WHITE musical-note "
 "shape floating directly up from its open mouth."),

(21, 'nocast',
 "One small plain trainee figure stands at a flat WHITE mirror shape, its "
 "posture visibly straining, one single small flat WHITE bead-of-sweat "
 "shape on its brow."),

(22, 'noobj',
 "One single flat WHITE stage-spotlight shape, drawn in the outline of an "
 "open exam-clipboard shape."),

(23, 'res',
 f"{C.CROWD(', all turned to point toward one taller figure standing apart from them')}. "
 f"The taller figure is {C.SHINEE('one', ', glowing warmly, standing apart from the pointing crowd')}."),

(24, 'noobj',
 f"{C.SCROLL}, now fully unrolled, every one of its slots lit."),

(25, 'noobj',
 f"{C.BOARD}. Beside it floats one single small flat WHITE forum "
 "speech-bubble icon with one single thin BLACK upvote-arrow shape beside "
 "it."),

# ---- the podium -------------------------------------------------------------
(26, 'res',
 f"{C.PODIUM}. On the tallest, back step stands {C.CITE('one', ' glowing softly')}. "
 f"On the step nearer the viewer's left stands {C.SHINEE('one', ' glowing warmly')}. "
 f"On the remaining step stands {C.CITE('one', ' glowing softly')}, drawn distinctly apart "
 "from the other two, each figure on its own separate step."),

(27, 'res',
 f"The same {C.EVIDENCE_ACCENT} three-step podium as before, the same three "
 f"figures still on their steps - {C.CITE('one', '')}, {C.SHINEE('one', '')} "
 f"and {C.CITE('one', '')}, each on its own step - but now each figure's own "
 "single mitten hand is shown raised, casting a vote for itself. There is "
 "no crowd below the podium; the choosing happens on the podium itself."),

(28, 'noobj',
 "One single flat BLACK magnifying-glass shape hovers over one single flat "
 "WHITE dance-step diagram shape, a simple line of foot-position marks."),

(29, 'nocast',
 f"{C.ROWOF('five', ', watching one shared flat WHITE screen replaying a looping stage clip, posture shifting from slumped on the left to upright on the right across the row')}."),

(30, 'res',
 "One single small plain tired figure, shoulders low, walks toward - not "
 f"away from - {C.SHINEE('one', ', glowing on the horizon as a distant stage silhouette')}."),

# ---- SHINee is not the only one looked up to, but the loudest citations ----
(32, 'nocast',
 "One single flat WHITE crown icon floats above a small flat WHITE stage "
 "shape. Several faint, unnamed small plain figures reach toward it from "
 "below."),

(33, 'res',
 f"{C.PODIUM}, the same three figures from before still on their steps "
 f"({C.CITE('one', '')}, {C.SHINEE('one', '')}, {C.CITE('one', '')}). Standing just "
 f"beside the podium, {C.CITE('two', ', arms linked with the nearest podium figures')}."),

(34, 'res',
 f"{C.SHINEE('one', '')} stands linked arm-in-arm with {C.CITE('two', '')} in a casual, "
 "friendly group pose, all three facing the viewer shoulder to shoulder, "
 "nothing about the pose paired off or singled out between any two of "
 "them. Above them, one single flat WHITE crown icon dissolves into small "
 "flat confetti-fleck shapes rather than sitting on any one head."),

(35, 'res',
 f"{C.CROWD(', all cheering, facing toward one senior figure standing apart from them')}. "
 f"The senior figure is {C.SHINEE('one', ', spotlit, standing apart from the cheering row')}."),

(36, 'nocast',
 "One single flat BLACK question-mark shape hovers over one small plain "
 "figure, caught mid-bow, politely."),

(37, 'noobj',
 "One single flat stage-floor shape is split into two separate coloured "
 "zones, side by side. One single thin glowing path crosses from one zone "
 "toward the centre of the frame."),

(38, 'res',
 f"One single flat WHITE profile-card icon, no face drawn on it, sits for "
 f"{C.CITE('one', '')}. One single small flat star shape, pointed, drifts from "
 "the card toward a distant glowing figure. The distant figure is "
 f"{C.SHINEE('one', ', glowing warmly, drawn small and far away')}."),

(39, 'res',
 "One single flat stage-floor shape is split into two separate coloured "
 "zones, side by side, each sending one single thin glowing path toward "
 f"the same central point. {C.SHINEE('one', ', glowing warmly, standing at the central point where both paths meet')}."),

(40, 'noobj',
 "One single flat WHITE hourglass shape stands centred on an otherwise "
 "entirely empty flat WHITE stage."),

(41, 'noobj',
 "One single flat WHITE calendar shape flips rapidly through pages. "
 "Beside it, small flat BLACK tally-mark shapes accumulate, one at a time."),

(42, 'res',
 f"{C.SHINEE('four', ' standing together on a flat WHITE stage riser')}, with one "
 "single empty space left respectfully beside them, exactly wide enough "
 "for a fifth figure that is not drawn. One single soft warm light falls "
 "over the group. Nothing else is drawn in this frame."),

(43, 'noobj',
 "One single flat WHITE tree shape, simple and bare-branched, feeds "
 "several thin root-line shapes into a few smaller flat WHITE sapling "
 "shapes growing beside it."),

(44, 'res',
 "One single flat WHITE practice-room mirror shape stands upright, "
 f"reflecting one single small flat WHITE screen behind it, as before. {C.CITE('one', ' stands at the mirror')}, "
 "teaching one single small plain trainee figure standing beside it, "
 "noticeably smaller and younger."),

(45, 'res',
 f"{C.SHINEE('one', ', glowing warmly, spotlit on a small flat WHITE riser')}. Behind "
 "it, several faint, paler outlines of the same silhouette fan out as "
 "before, now bordered by one single glowing outline shaped like a "
 "measuring ruler, with other faint silhouette outlines held up against "
 "it for comparison."),

(46, 'noobj',
 "One single flat WHITE trophy-shelf shape, the same small, modest shelf "
 "as before, stands beside one single tall flat WHITE flagpole shape, "
 "glowing softly."),

(47, 'noobj',
 "One single flat WHITE chart-position-graphic shape fades in the "
 "background, its line trailing off. In the foreground, one single tall "
 "flat WHITE flagpole shape, the same one as before, stays lit."),
]


# ---------------------------------------------------------------------------
# GROUND SELECTION AND ACCENT-PRESENCE DERIVATION
# ---------------------------------------------------------------------------
PINNED = C.RESERVED_NAMES + list(C.ACCENTS.values())


def drawn_colours(body):
    return [c for c in PINNED if c in body]


def accents_in(body):
    """Which accent props this scene's prose actually draws - the mirror of
    drawn_colours(), and NOOBJ()'s only source of truth for `present`.

    Checked by ACCENT COLOUR NAME, not by the full SCROLL/BOARD/PODIUM shape
    string, the same reasoning viviz-the-receipt used for its COINS variants:
    beat 27 reuses a `.split()`-derived PODIUM fragment that would not match
    the full constant but always keeps the accent colour name, since the
    accent colour belongs to exactly one prop family and nothing else."""
    return {k for k, colour in C.ACCENTS.items() if colour in body}


def ground_for(n, body):
    drawn = drawn_colours(body)
    order = C.GROUNDS[(n - 1) % len(C.GROUNDS):] + C.GROUNDS[:(n - 1) % len(C.GROUNDS)]
    for g in order:
        if not set(C.CLASH.get(g, [])) & set(drawn):
            return g
    return None


def guard_for(mode, body):
    if mode == 'res':
        return C.RES()
    if mode == 'nocast':
        return C.NOCAST()
    if mode == 'noobj':
        return C.NOOBJ(accents_in(body))
    raise ValueError(mode)


def compose(n, mode, body):
    bg = ground_for(n, body)
    words = C.WORDS(TEXT_LABELS.get(n, []))
    return (f"{body} The background is a flat {bg} field with no texture and "
            f"no pattern. {C.SPARSE} {C.FIG} {guard_for(mode, body)} {words}")


BUILT = [(n, mode, body, accents_in(body) if mode == 'noobj' else set(),
          ground_for(n, body), compose(n, mode, body))
         for n, mode, body in S_RAW]

S = [(n, text) for n, mode, body, present, bg, text in BUILT]
