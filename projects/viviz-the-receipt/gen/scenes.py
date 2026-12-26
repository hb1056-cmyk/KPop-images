#!/usr/bin/env python3
"""The 66 scenes for viviz-the-receipt.

Beats 5, 42 and 69 are the branded intro, the mid-roll call to action and the
sign-off. They keep their place in the cut list so every later timestamp
stays true, but they get NO scene - they belong to the editor. BRANDED below
is asserted against 03-chunks.json at build time, in both directions.

Formalizes projects/viviz-the-receipt/03-scenes.md's hand-authored editorial
read (the "Recurring visual vocabulary" section and the 68-row table) into
the audited clause/guard architecture bts-exo-doors introduced, following
that project's gen_scenes.py almost exactly, with one structural swap: the
three "present/absent" props NOOBJ() tracks are the receipt, the gavel-and-
scale, and the won coins (this video's own recurring vocabulary), not a set
of three doors.

MODES
  res          a named role appears        -> RES()
  nocast       figures, but no role named  -> NOCAST()
  noobj        no figures at all           -> NOOBJ(present)

`present`, the subset of {'receipt','gavelscale','coins'} actually drawn, is
NOT hand-tracked per scene - derived from the body text itself via
accents_in() below, the mirror of drawn_colours(), same reasoning
bts-exo-doors used for its gates (hand-tracking produced real bugs there).

THE GROUND IS NOT HAND-PICKED either: compose() reads which reserved and
pinned colours a scene's prose actually names and takes the first ground in
that scene's own rotation that does not clash.

TEXT_LABELS is the table (see clauses.LABEL/WORDS and 03-scenes.md's own
quoted stamps, plaques and dates): a beat listed here drops NOWORDS and
renders its named strings instead, verbatim, on the named carrier. A beat NOT
listed here keeps NOWORDS unchanged - forcing text onto an abstract beat
would be the same mistake in reverse. Every label here is lifted from a
quoted word, a named plaque/sign, or a specific date/amount already present
in 03-scenes.md's editorial prose - none is invented filler.
"""
import clauses as C

BRANDED = [5, 42, 69]

TEXT_LABELS = {
    1:  [("calendar page in the corner", "NOVEMBER")],
    3:  [("receipt, the only one left unmarked", "UNPAID")],
    8:  [("speech bubble", "I AM UNHAPPY")],
    9:  [("lit half of the ledger page", "PAID")],
    11: [("calendar turned to a single date", "MARCH 4"),
         ("dark corporate building's plaque", "BIG PLANET MADE")],
    12: [("calendar square", "Q4 2025")],
    14: [("contract frozen mid-air", "SUSPENDED"),
         ("each of the three coin stacks", "100M+")],
    15: [("calendar's highlighted date", "MARCH 4"),
         ("rising arrow beside the coin stack", "+INTEREST")],
    16: [("indictment paper", "ALLEGED"),
         ("towering coin stack", "30B WON")],
    17: [("stamp beside the level scale", "PENDING")],
    20: [("countdown strip", "14 DAYS")],
    21: [("toppling coin stack", "PENALTY")],
    25: [("short calendar strip", "UNDER 2 YEARS"),
         ("blank announcement page", "MUTUAL AGREEMENT")],
    29: [("sealed envelope", "PRIVATE TERMS")],
    31: [("calendar", "MAY 2021")],
    32: [("small calendar counting down", "1 MONTH")],
    38: [("termination notice", "NO EFFECT")],
    40: [("stack of receipts on the scale", "UNPAID")],
    43: [("fanned deck of contract pages", "UNPAID")],
    44: [("nested smaller building's doorway plaque", "BIG PLANET MADE"),
         ("larger umbrella structure's plaque", "ONE HUNDRED")],
    46: [("locked filing cabinet", "RECORDS - ACCESS DENIED")],
    48: [("coin stack sealed behind glass", "2B WON")],
    49: [("small sign", "INB100")],
    51: [("calendar ribbon trailing behind her", "14 YEARS")],
    52: [("glowing stamp above each small building", "UNPAID")],
    53: [("gavel's stamp", "WIN")],
    54: [("court order", "PAY 338.7M WON")],
    55: [("still-open door at the side", "APPEAL")],
    57: [("locked door", "PROOF")],
    58: [("central gear driving all the others", "MONEY")],
    62: [("single receipt under the gavel", "UNPAID")],
    65: [("glowing ledger line", "APPROVED")],
    67: [("newspaper headline", "UNPAID SETTLEMENT")],
}

# A scene is (n, mode, body).
S_RAW = [

# ---- VIVIZ wins ------------------------------------------------------------
(1, 'res',
 f"{C.VIVIZ('three', ' standing just outside a plain WHITE courthouse facade with a triangular pediment roof and plain columns, no windows')} "
 f"stand beside {C.SCALE}, its two pans tipped so the pan nearer the trio sits "
 "lower, tipping in their favour. A calendar page sits in the corner."),

(2, 'res',
 f"{C.VIVIZ('three', ' walking away from a tall plain WHITE contract-document shape looming behind them, drawn larger than the trio')}. "
 "A plain WHITE door shape swings open ahead of them, its opening dark."),

(3, 'noobj',
 "Three small vignettes stand in a row: on the left, a plain WHITE crossed-out "
 "sad-face icon with one thick BLACK diagonal line struck across it; in the "
 f"middle, a plain WHITE crossed-out icon the same way; on the right, {C.RECEIPT}, "
 "stamped, with no cross-line over it at all - the only one of the three left "
 "unmarked."),

(4, 'nocast',
 "A row of six small plain BLACK silhouette figures walks away from a small "
 f"flat {C.COMPANY} agency building, evenly spaced on the ground line. One "
 "figure near the edge of the row is lit by a soft warm glow and marked with "
 "one small flat star shape above its head, set apart from the rest as a "
 "teaser, but it is not yet given any reserved colour."),

(6, 'noobj',
 f"{C.SCALE} stands centred on the ground line: on one pan sits "
 f"{C.COINS}, stacked heavy; on the other pan sits one single small flat "
 "WHITE wisp-of-cloud shape with a tiny crossed sad-face mark on it. The "
 "scale tips hard toward the coins."),

(7, 'noobj',
 "Two plain WHITE contract-document shapes stand side by side. The left one "
 "is sealed shut by one single flat BLACK padlock shape that will not open. "
 f"The right one is held open by {C.COINS.replace('a short stack of', 'one single')} "
 "shaped like a key rather than a disc."),

(8, 'nocast',
 "One small plain figure stands at the edge of a low flat WHITE stage shape. "
 "Beside it floats one single flat WHITE speech-bubble shape, struck through "
 f"by one thick BLACK diagonal gavel-stamp mark. Beside that glows {C.RECEIPT}, "
 "lit warmly as though just approved."),

(9, 'noobj',
 "One single large flat WHITE ledger-page shape fills most of the frame, "
 "split exactly down its centre by a straight BLACK line: the left half sits "
 "in warm light; the right half sits in flat grey shadow with nothing "
 "written on it."),

(10, 'res',
 f"{C.VIVIZ('three', ' standing together at the foot of a staircase')} stand "
 "at the base of one single tall flat WHITE staircase built from stacked "
 "plain document-page shapes instead of ordinary steps, leading up toward a "
 "plain WHITE courthouse facade with a triangular pediment roof."),

(11, 'res',
 f"{C.VIVIZ('three', ', one holding a plain WHITE envelope shape stretched out toward a dark building in the distance')} "
 f"stand near a calendar turned to a single date. Far across the frame stands "
 f"{C.BPM_BUILDING}, dim and distant, with a plaque fixed beside its "
 "doorway."),

(12, 'noobj',
 "One single flat WHITE ledger-line shape sits with the space where a "
 "won-amount should be written left completely blank. Above it, one single "
 "flat red zero-shape stamp is pressed over a calendar square."),

(13, 'noobj',
 "One single flat WHITE poster shape, only half finished, with one large "
 "flat red stop-sign octagon slapped squarely across its centre. No hand "
 "touches it from either side."),

(14, 'res',
 f"{C.VIVIZ('three', ' standing beside three short coin stacks, one stack per figure')}. "
 f"Between the trio and the stacks, one plain WHITE contract-document shape "
 f"hangs frozen in mid-air, pinned there by {C.GAVEL} pressed flat against "
 f"it. {C.COINS} stand beside the trio, in three separate short stacks."),

(15, 'noobj',
 f"{C.GAVEL} strikes down on one single flat WHITE ruling-page shape. Beside "
 "it, a calendar page flips from one date back to a second, highlighted "
 f"date. Beside that, {C.COINS} stands with one single thin BLACK arrow "
 "rising from its top, curving upward."),

(16, 'nocast',
 "One single dark plain BLACK silhouette figure stands behind a tall flat "
 "WHITE courtroom-bench shape. Beside the bench, one single flat WHITE "
 f"indictment-paper shape bears a stamp. Behind the figure looms {C.COINS.replace('a short stack', 'one towering stack')}, "
 "drawn far taller than the silhouette, with a stamp of its own."),

(17, 'noobj',
 f"{C.SCALE}, held level, carries a stamp beside it. Off to one side stands "
 "a single thin flat WHITE folder shape, set clearly apart from a second, "
 "thicker WHITE folder shape nearby."),

(18, 'noobj',
 f"{C.COINS.replace('a short stack of', 'one single large')} is shaped like a "
 "key rather than a disc. Behind it, several plain WHITE locked-door shapes "
 "fade into the distance, each the same simple rectangle with a BLACK "
 "lock-shape fixed across it, except the nearest one, which glows softly."),

(19, 'noobj',
 "One single flat WHITE contract-document shape, wrapped twice over in a "
 "thick plain BLACK chain with a BLACK lock fixed at the wrap. Beside it, "
 "one single flat WHITE formal-letter shape lies on the ground, half "
 "written, with a plain BLACK quill resting across it."),

(20, 'noobj',
 "One single flat WHITE countdown-strip shape stretches across the frame, "
 "ending in a fork: one path curves back to a plain WHITE locked-door shape; "
 "the other opens onto a plain glowing doorway shape, brighter than the "
 "rest of the frame."),

(21, 'nocast',
 "One small plain figure walks away from a plain WHITE contract-document "
 f"shape as {C.COINS.replace('a short stack of', 'one tall toppling stack')} "
 "tips toward it from behind. Beneath the figure's feet, one single thin "
 "jagged BLACK crack line runs along the ground."),

(22, 'nocast',
 "One small plain lawyer figure holds one single flat BLACK magnifying-glass "
 "shape over a plain WHITE contract-document page. Above the page floats "
 "one single large flat BLACK question-mark shape, built from several torn "
 "paper-fragment shapes arranged to form its curve."),

# ---- Taemin's door ----------------------------------------------------------
(23, 'res',
 f"{C.TAEMIN(' stepping forward out of a loose group of small plain silhouette figures standing behind it')}. "
 "Above the stepping figure glows one single soft flat star shape, five "
 "points, drawn plain and gentle."),

(24, 'res',
 f"{C.TAEMIN(' walking forward, mid-stride')} walks from one single tall flat "
 f"{C.COMPANY} tower shape toward a second, smaller flat {C.COMPANY} "
 "building shape ahead of it. Behind the walking figure trails a calendar "
 "ribbon."),

(25, 'noobj',
 "One single short flat WHITE calendar-strip shape, noticeably shorter than "
 "a full-length one, ends abruptly. Beside it, one single flat WHITE "
 "announcement-page shape, otherwise blank, carries a stamp."),

(26, 'res',
 f"{C.TAEMIN(' pushing with both mitten hands against a plain WHITE door shape that is slowly swinging closed')}. "
 "A small scatter of plain WHITE paper-scrap shapes lies at its feet."),

(27, 'res',
 f"{C.TAEMIN(' signing a plain WHITE contract-document shape resting on a stand')} "
 "stands beneath one single flat stylised galaxy-and-star logo shape, drawn "
 "plain with a few small dot-stars around a crescent. A second, unrelated "
 "small plain silhouette figure stands well apart on the far side of the "
 "frame, facing away, with clear open space between the two figures so "
 "neither reads as paired with the other."),

(28, 'res',
 "The frame is split exactly down the middle by one thin vertical BLACK "
 f"line. On the left half, {C.TAEMIN(' walking calmly through a plain WHITE open doorway')}. "
 f"On the right half, {C.VIVIZ('three', ' standing together before one single tall flat WHITE judge-s-bench shape')}, "
 "entirely separate from the left half."),

(29, 'noobj',
 "One single flat WHITE sealed-envelope shape sits beside a single open "
 f"path leading toward {C.GAVEL} and one single flat BLACK magnifying-glass "
 f"shape held over {C.RECEIPT}."),

# ---- the 2021 flashback -----------------------------------------------------
(30, 'res',
 f"{C.VIVIZ('three', ' standing beside a faded, translucent afterimage of a larger lineup of the same group, drawn ghostly and pale')}. "
 f"{C.VIVIZ('six', ' drawn faint and ghostly, as a translucent afterimage standing just behind the solid trio')}. "
 "One plain WHITE contract-document page overlaps both groups."),

(31, 'res',
 f"{C.VIVIZ('six', ' standing in fading light')} stand as a plain WHITE "
 "contract-document shape between them crumbles into small dust-fleck "
 "shapes. A calendar sits to one side."),

(32, 'res',
 "One single figure in a DEEP MAGENTA jacket, one of the group, stands "
 "alone, holding a plain WHITE letter shape close to its chest. Its "
 "trousers and shoes are quiet neutral colours from the closed free list "
 "and are NOT " + C.NEAR + ". It has the same plain white circle head as "
 "every other figure, and is not labelled with a name. Beside it, a small "
 "calendar counts down in shadow before a burst of soft warm light along "
 "one edge of the frame."),

(33, 'res',
 "The frame is split exactly down the middle by one thin vertical BLACK "
 f"line. On the left half, {C.VIVIZ('six', ', hands bound together by a thin BLACK cord, standing beside a plain WHITE contract shape that frays and ends on its own')}. "
 f"On the right half, {C.VIVIZ('three', ' actively signing a plain WHITE termination-notice shape beneath')} "
 f"{C.GAVEL}, lowered in approval."),

(34, 'res',
 f"One single flat WHITE contract-document page is shown twice, front and "
 f"back, side by side. {C.VIVIZ('three', ' drawn as plain solid BLACK silhouettes, mirrored the same way on each half of the page')}."),

(35, 'noobj',
 "One single flat WHITE heart-shaped speech-bubble shape is pushed aside by "
 f"{C.GAVEL}. In its place settles {C.RECEIPT}, glowing, resting on one pan "
 f"of {C.SCALE}."),

(36, 'nocast',
 "One small plain figure pushes with both mitten hands against a plain "
 "WHITE locked-door shape, holding only one single empty flat WHITE "
 "speech-bubble shape as its only tool. The door does not move."),

(37, 'nocast',
 "A row of five small plain figures stands before one single tall flat "
 f"{C.COMPANY} corporate-tower shape, holding up a plain WHITE "
 "termination-notice shape between them. A single flat cracked-heart icon "
 "sits between the row and the tower."),

(38, 'noobj',
 "The same plain WHITE termination-notice shape as before, now struck by "
 f"{C.GAVEL} falling toward it, drifts back down toward a flat "
 f"{C.COMPANY} tower shape in the distance."),

(39, 'noobj',
 "One single flat BLACK cracked-mask shape lies over a plain WHITE "
 "contract-document page. Behind it, one faint open-doorway shape is "
 "sketched loosely, like a loophole. Over the whole scene sits one single "
 "flat BLACK warning-triangle stamp shape."),

(40, 'noobj',
 "Two small scenes sit side by side: on the left, one single flat "
 "cracked-heart icon; on the right, one single flat BLACK ruler shape laid "
 f"against a tall stack of receipts on {C.SCALE}, the stack outweighing the "
 "ruler's own pan."),

(41, 'noobj',
 f"{C.GAVEL} appears twice, side by side: the left one striking down, the "
 f"right one striking up. Between them, balanced as the fulcrum, rests "
 f"{C.RECEIPT}, glowing softly."),

(43, 'noobj',
 "A fanned-out deck of overlapping plain WHITE contract-page shapes spreads "
 "across the frame, each page carrying the faint same stamp bleeding "
 "through it."),

# ---- Big Planet Made / One Hundred -----------------------------------------
(44, 'nocast',
 f"{C.BPM_BUILDING} sits nested fully inside the outline of {C.ONEHUNDRED_BUILDING}, "
 "small enough that the larger structure's walls visibly surround it on "
 "every side. Two small plain BLACK silhouette figures stand at its base."),

(45, 'nocast',
 f"A row of small plain BLACK silhouette figures files into {C.ONEHUNDRED_BUILDING}'s "
 "doorway on the left half of the frame, beside one calendar page; a "
 "matching row of figures files back out of the same doorway on the right "
 "half of the frame, beside a second, later calendar page."),

(46, 'res',
 f"{C.BOYZ(' holding up a plain WHITE termination-notice shape together, standing outside')} "
 f"{C.ONEHUNDRED_BUILDING}. Behind them stands one single flat BLACK "
 "filing-cabinet shape with a BLACK lock across its drawer."),

(47, 'nocast',
 "The same flat BLACK filing-cabinet shape as before, now with one single "
 "small flat WHITE clock-face shape overlaid on its drawer. One small plain "
 "silhouette figure stands beside it, one mitten hand gesturing toward the "
 "cabinet."),

(48, 'res',
 f"{C.MUJIN(' holding a plain WHITE lawsuit-page shape')} stands beside "
 f"{C.COINS.replace('a short stack of', 'one tall stack of')} sealed behind "
 "a single flat clear-glass panel shape, just out of reach."),

(49, 'res',
 f"{C.CBX(' standing together before a small sign')}. A single thin BLACK "
 f"dotted line runs from the sign back toward {C.ONEHUNDRED_BUILDING}, "
 "drawn small in the distance behind them."),

(50, 'res',
 f"{C.GAVEL} suspends a plain WHITE contract-document shape in mid-air "
 f"above {C.VIVIZ('three', ' standing beneath it')}. In one corner, a small "
 "flat WHITE film-reel icon sits apart, nodding to an earlier, separate "
 "dispute."),

(51, 'res',
 f"{C.YOUNHA(' walking away from a single separate building, drawn alone and at a distance from any other structure in this frame')} "
 "trails a long calendar ribbon behind her, the ribbon stretching the full "
 "width of the frame."),

(52, 'noobj',
 f"Three small flat {C.COMPANY} buildings stand side by side on the ground "
 "line, each drawn a slightly different height and roofline from the "
 "others, but the same colour. Above each one glows the same stamp, "
 "floating just above its roofline."),

(53, 'noobj',
 f"{C.GAVEL} strikes down on a stamp. Around it, small flat confetti-fleck "
 "shapes in varied colours from the closed free list hang frozen in "
 "mid-fall."),

(54, 'noobj',
 "One single flat WHITE court-order page, carrying a stamp, is held out "
 "toward one single flat BLACK vault shape with a circular door, standing "
 "empty and open."),

(55, 'noobj',
 "The same flat BLACK vault shape as before cracks open on nothing inside "
 f"it. {C.GAVEL} reaches toward the crack uselessly, not quite touching it. "
 "Off to one side, a plain WHITE door shape still stands open, carrying a "
 "sign."),

(56, 'res',
 f"{C.VIVIZ('three', ' stepping through a plain glowing doorway shape into bright light')}. "
 f"Behind them trails {C.COINS.replace('a short stack of', 'one small disconnected stack of')}, "
 "with a question-mark shape floating above it."),

(57, 'noobj',
 "One single flat WHITE locked-door shape carries a label. Behind it "
 "stretches a strip of small flat calendar-month squares, each crossed off "
 "and empty."),

(58, 'noobj',
 "A zoomed-out machine of several flat BLACK interlocking gear shapes fills "
 "the frame. One single gear near the centre, larger than the rest, drives "
 "all the others and carries a label."),

(59, 'nocast',
 "One large flat WHITE umbrella shape shelters one small plain trainee "
 "figure standing beneath it, drawn through three small stages side by "
 "side under the same umbrella: training, debut, and production, each "
 "stage a simple flat vignette."),

(60, 'nocast',
 "The same flat WHITE umbrella shape as before grips one single long plain "
 "BLACK chain, the chain's far end connected to one small plain idol "
 "figure. Beside them, two small mitten hands meet in a plain handshake "
 "shape."),

(61, 'noobj',
 "The same plain BLACK chain as before cracks at the end nearest a small "
 f"flat {C.COMPANY} building shape, where {C.COINS.replace('a short stack of', 'a thin trickling stream of')} "
 "feeding into the chain has run dry, the stream thinning to nothing."),

(62, 'noobj',
 f"{C.GAVEL}, drawn larger and heavier than usual, presses down on "
 f"{C.RECEIPT}, which carries a label. Beside it sits a smaller, ordinary "
 "flat WHITE stack of bill-paper shapes for comparison."),

(63, 'nocast',
 "One single large flat WHITE closed-ledger shape fills most of the frame, "
 "with one small lit window cut into its cover. Nine small plain figures "
 "peer through the window from outside, evenly spaced."),

(64, 'res',
 "The frame is split exactly down the middle by one thin vertical BLACK "
 f"line, mirroring an earlier split. On the left half, {C.VIVIZ('six', ' standing beneath a plain WHITE contract shape looming over them')}. "
 f"On the right half, {C.VIVIZ('three', ' standing above a plain WHITE contract shape, pointing down at it')}."),

(65, 'noobj',
 "One single flat BLACK crossed-out bruised-icon shape sits beside one "
 "single flat WHITE ledger-line shape, glowing softly and carrying a "
 "label."),

(66, 'noobj',
 f"One single flat BLACK courtroom-abacus shape sits centred on the ground "
 f"line, its beads clicking through {C.COINS.replace('a short stack of', 'a line of')}. "
 "In the background, several other small flat WHITE icon shapes stand "
 "faded and unused."),

(67, 'noobj',
 "One single flat WHITE newspaper-page shape carries a headline. Over part "
 "of it rests one single flat BLACK magnifying-glass shape, revealing a "
 "second, much larger story shape beneath, mostly left blurred and "
 "obscured."),

(68, 'noobj',
 "One single flat WHITE comment-bubble icon floats beside a simple fork in "
 "a plain BLACK road-line: one path marked by a small flat heart icon, the "
 f"other marked by {C.RECEIPT}, inviting a choice."),
]


# ---------------------------------------------------------------------------
# GROUND SELECTION AND ACCENT-PRESENCE DERIVATION
# ---------------------------------------------------------------------------
PINNED = C.RESERVED_NAMES + [C.COMPANY] + list(C.ACCENTS.values())


def drawn_colours(body):
    return [c for c in PINNED if c in body]


def accents_in(body):
    """Which accent props this scene's prose actually draws - the mirror of
    drawn_colours(), and NOOBJ()'s only source of truth for `present`.

    Checked by ACCENT COLOUR NAME, not by the full RECEIPT/GAVEL/SCALE/COINS
    shape string: several beats build a COINS variant with `.replace()` to
    swap its leading phrase ("a short stack of" -> "one towering stack of",
    etc.), which would not match the full constant but always keeps the
    accent colour name, since each accent colour belongs to exactly one prop
    category and nothing else (clauses.py's ACCENTS)."""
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
