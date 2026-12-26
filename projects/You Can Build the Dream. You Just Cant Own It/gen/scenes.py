# -*- coding: utf-8 -*-
"""The 72 scenes. Edit here; 03-scenes.md is generated and must not be hand-edited.

Fixed grid, 10s. Frame N starts at (N-1)*10s.

The spine is OWNERSHIP, drawn as the difference between two objects. The money
can be picked up. The group cannot be picked up by anyone except the company.
Everything else in the device follows from that one asymmetry.
"""
from clauses import *

S = []

def add(n, bg, body, people=True):
    """Compose one scene. The background is named ONCE and both the opening
    sentence and the full-bleed clause are derived from it, so the two cannot
    drift apart the way they can when the author types it twice."""
    art = "an" if bg[0] in "aeiou" else "a"
    lead = f"A plain scene on {art} {bg.upper()} background"
    lead += "." if people else " with no people in it at all."
    S.append((n, f"{(n-1)//6}:{(n-1)%6}", " ".join(
        f"{lead} {body} {SPARSE} {FB(bg)} {NOWORDS}".split())))

def T(extra=""):
    """The token, always with its invariant attached."""
    return f"{TOKEN}. {UNTOUCHED} {extra}".strip()

# ------------------------------------------------------------- the feud framing

add(1, "oatmeal", f"""Standing on the LEFT of the frame is {CREATOR}. Standing on the RIGHT of the frame, facing her across a wide clear gap of empty background, is {CHAIRMAN}. Nothing at all stands between them. {FIG} {RES()}""")

add(2, "warm taupe", f"""Standing on the far LEFT edge of the frame is {CREATOR}. Standing on the far RIGHT edge, facing her, is {CHAIRMAN}. The entire middle of the frame between them is empty background with nothing drawn in it at all. {FIG} {RES()}""")

add(3, "sand beige", f"""Standing upright in a row across the middle of the frame are exactly THREE copies of {PAPER}, evenly spaced with clear gaps between them. {COUNTED("three", "sheets of paper")}""", people=False)

add(4, "soft ivory", f"""{STACK} sits on the ground line on the LEFT of the frame. Standing together on the RIGHT of the frame are {FOUR()}. None of them is looking at the discs and none of them is near them. {FIG} {RES()}""")

add(5, "warm cream", f"""{SLAB} lies across the middle of the frame. Resting on top of it is {T()}""", people=False)

# BRANDED INTRO window. Generic by rule: nobody in particular.
add(6, "pale stone", f"""{ROW("There are exactly FIVE small plain figures in the row.")} {COUNTED("five", "figures")} {FIG} {NOCAST()}""")

# ------------------------------------------------------------ the press conference

add(7, "warm taupe", f"""Standing alone in the centre of the frame is {CREATOR}, with {MICS} {COUNTED("three", "microphones")} {FIG} {RES()}""")

add(8, "oatmeal", f"""Standing alone in the centre of the frame is {CREATOR}, with {MICS} Both of her sleeves are lifted slightly away from her sides. {FIG} {RES()}""")

add(9, "sand beige", f"""Standing on the LEFT of the frame is {CREATOR}. Standing on the RIGHT of the frame, well clear of her, is {BUILDING}. {FIG} {RES()}""")

add(10, "soft ivory", f"""{BUILDING} stands on the LEFT of the frame. Standing upright on the RIGHT of the frame is {PAPER}.""", people=False)

add(11, "warm cream", f"""{BUILDING} stands on the LEFT of the frame. On the RIGHT of the frame {SLAB} lies flat, with {T()} resting on top of it.""", people=False)

add(12, "pale stone", f"""Standing alone in the exact centre of the frame is {CREATOR}. She is the only figure in the whole image. {FIG} {RES()}""")

add(13, "warm taupe", f"""Standing on the LEFT of the frame is {CREATOR}, with one sleeve lifted and reaching out to her right, toward the centre of the frame. Floating in the centre of the frame, clear of her reaching hand, is {T()} {FIG} {RES()}""")

add(14, "oatmeal", f"""Standing on the LEFT of the frame is {CHAIRMAN}. Standing on the RIGHT of the frame, well clear of him, is {BUILDING}. {FIG} {RES()}""")

add(15, "sand beige", f"""{BUILDING} stands on the RIGHT of the frame, large and filling much of the height of the image. {SLAB} lies in front of it with {T()} Standing alone on the far LEFT of the frame, a long way from both, is {CREATOR} {FIG} {RES()}""")

add(16, "soft ivory", f"""Standing in one even row across the middle of the frame are {FOUR()}. {FIG} {RES()}""")

# -------------------------------------------------------------- the two stories

add(17, "warm cream", f"""Standing on the LEFT of the frame is {CREATOR}. {T()} floats in the centre of the frame. Running from the lozenge toward the left, pointing at her but stopping short of both her and the lozenge, is {ARROW} {FIG} {RES()}""")

add(18, "pale stone", f"""Standing on the LEFT of the frame is {CREATOR}. Standing upright on the RIGHT of the frame, clear of her, is {PAPER}. {FIG} {RES()}""")

add(19, "warm taupe", f"""Lying side by side in the middle of the frame, with a clear gap of background between them, are exactly TWO identical copies of {TOKEN}. The two are drawn exactly the same size and exactly the same shape as one another. {COUNTED("two", "lozenges")} {UNTOUCHED}""", people=False)

add(20, "oatmeal", f"""Standing upright side by side in the middle of the frame, with a clear gap between them, are exactly TWO identical copies of {PAPER}. {COUNTED("two", "sheets of paper")}""", people=False)

add(21, "sand beige", f"""{ROW("The row is divided into TWO separate clusters with a wide clear gap of empty background between them: a cluster of small plain figures on the left, and another cluster of small plain figures on the right, all of them facing the viewer.")} {FIG} {NOCAST()}""")

add(22, "soft ivory", f"""Standing on the far LEFT of the frame is {CREATOR}. Standing on the far RIGHT of the frame is {CHAIRMAN}. Standing together in the middle of the frame, between the two of them, are {FOUR()}. {FIG} {RES()}""")

# ------------------------------------------------------------------ the rulings

add(23, "warm cream", f"""Standing on the LEFT of the frame is {CREATOR}. {STACK} sits on the ground line on the RIGHT of the frame, well clear of her. {FIG} {RES()}""")

add(24, "pale stone", f"""{STACK} sits alone in the exact centre of the frame, large and filling much of the height of the image, with nothing else drawn anywhere. {COUNTED("three", "discs")}""", people=False)

add(25, "warm taupe", f"""Standing upright on the LEFT of the frame is {PAPER}. Standing on the RIGHT of the frame are exactly TWO small plain figures, side by side, facing the viewer. {COUNTED("two", "figures")} {FIG} {NOCAST()}""")

add(26, "oatmeal", f"""Standing in one even row on the LEFT of the frame are {FOUR()}. Standing upright on the RIGHT of the frame, well clear of them, is {PAPER}. {FIG} {RES()}""")

add(27, "sand beige", f"""The frame is split in two by a wide gap of empty background down the middle. On the LEFT stands {CREATOR}, with {STACK} on the ground line beside her. On the RIGHT stand {FOUR()}, and in front of them {SLAB} lies flat with {T()} {FIG} {RES()}""")

add(28, "soft ivory", f"""Standing in the centre of the frame is {CREATOR}, with both sleeves extended straight out to her right. {STACK} sits on the ground line to her right, clear of her hands, with a visible gap between her mitten hands and the discs. {FIG} {RES()}""")

add(29, "warm cream", f"""{STACK} sits alone in the centre of the frame with nothing else drawn anywhere.""", people=False)

# ------------------------------------------------------------------ the put option

add(30, "pale stone", f"""{STACK} sits on the LEFT of the frame. Running from it across to the right-hand edge of the frame is {ARROW}, its head pointing right.""", people=False)

add(31, "warm taupe", f"""Standing on the LEFT of the frame is {CREATOR}. On the RIGHT {SLAB} lies flat with {STACK} resting on top of it. {FIG} {RES()}""")

add(32, "oatmeal", f"""{T()} floats on the LEFT of the frame. {STACK} sits on the ground line on the RIGHT of the frame. Between them, pointing from the lozenge toward the discs, is {ARROW}""", people=False)

add(33, "sand beige", f"""Standing on the LEFT of the frame is {CREATOR}, with one sleeve lifted and reaching toward the centre of the frame. {T()} floats in the centre, clear of her reaching hand. {FIG} {RES()}""")

add(34, "soft ivory", f"""Standing on the LEFT of the frame is {CREATOR}. Standing upright in the middle of the frame is {PAPER}. {BUILDING} stands on the RIGHT of the frame. {FIG} {RES()}""")

add(35, "warm cream", f"""{BUILDING} stands on the RIGHT of the frame. {STACK} sits on the ground line on the LEFT. Between them is {ARROW}, pointing from the discs toward the building, and one single thick straight vertical black line stands across the arrow's path, blocking it.""", people=False)

add(36, "pale stone", f"""Standing upright alone in the centre of the frame is {PAPER}, large and filling much of the height of the image.""", people=False)

add(37, "warm taupe", f"""Standing upright on the LEFT of the frame is {PAPER}. The entire right half of the frame is completely empty background with nothing drawn in it at all.""", people=False)

add(38, "oatmeal", f"""Standing upright side by side in the middle of the frame, with a clear gap between them, are exactly TWO identical copies of {PAPER}. {COUNTED("two", "sheets of paper")}""", people=False)

add(39, "sand beige", f"""One single thick straight vertical black line runs from the top edge of the frame to the bottom edge, dividing the image into two equal halves. Standing alone in the LEFT half is {CREATOR}. The right half is completely empty background. {FIG} {RES()}""")

add(40, "soft ivory", f"""Standing in the centre of the frame is {CREATOR}, with {STACK} on the ground line beside her on her right. {FIG} {RES()}""")

# ---------------------------------------------------------------- why they lost

add(41, "warm cream", f"""Standing together on the RIGHT of the frame are {FOUR()}, with {BUILDING} standing immediately beside them on their right. Standing alone on the far LEFT of the frame, separated from them by a wide clear gap of empty background, is {CREATOR} {FIG} {RES()}""")

add(42, "pale stone", f"""Standing in one even row on the LEFT of the frame are {FOUR()}. Standing upright on the RIGHT, clear of them, is {PAPER}. {FIG} {RES()}""")

add(43, "warm taupe", f"""Standing in one even row across the middle of the frame are {FOUR()}. {FIG} {RES()}""")

add(44, "oatmeal", f"""{SLAB} lies across the middle of the frame, with {T()} resting on top of it. Nothing else is in the frame.""", people=False)

add(45, "sand beige", f"""Standing in one even row on the LEFT of the frame are {FOUR()}. Standing on the RIGHT of the frame is {BUILDING}. Between them, pointing from the four figures toward the building, is {ARROW} {FIG} {RES()}""")

add(46, "warm cream", f"""{SLAB} lies on the RIGHT of the frame with {T()} Standing on the far LEFT of the frame, with one sleeve lifted and reaching toward the lozenge but nowhere near it, is {CREATOR} {FIG} {RES()}""")

add(47, "pale stone", f"""{SLAB} lies on the RIGHT of the frame with {T()} Standing on the far LEFT of the frame, each with one sleeve lifted and reaching toward the lozenge but none of them anywhere near it, are {FOUR("standing shoulder to shoulder in a row facing the viewer")} {FIG} {RES()}""")

# THE THESIS FRAME. The money is HELD. The group is not, and cannot be.
add(48, "warm taupe", f"""Standing on the LEFT of the frame is {CREATOR}, except that instead of hanging at her sides both of her sleeves are bent up in front of her and her two tiny rounded white mitten hands are closed around {STACK}, holding the discs against her chest, clearly gripped and carried. On the RIGHT of the frame {SLAB} lies flat with {T()} {FIG} {RES()}""")

add(49, "soft ivory", f"""Standing alone on the far LEFT of the frame is {CREATOR}. Standing together on the far RIGHT of the frame are {FOUR()}. The whole middle of the frame between them is empty background. {FIG} {RES()}""")

# ------------------------------------------------------------- the members

add(50, "oatmeal", f"""Standing in one even row across the middle of the frame are {FOUR()}. {FIG} {RES()}""")

add(51, "sand beige", f"""Standing in one even row on the LEFT of the frame are {FOUR()}, all four facing to their right, toward {BUILDING}, which stands on the RIGHT of the frame. {FIG} {RES()}""")

add(52, "soft ivory", f"""Standing alone in the centre of the frame is {REMOVED}. She is the only figure in the whole image. Standing upright on the RIGHT of the frame, clear of her, is {PAPER}. {FIG} {RES()}""")

add(53, "warm cream", f"""Standing together on the LEFT of the frame are {FOUR()}. Standing alone on the far RIGHT of the frame, separated from them by a wide clear gap of empty background, is {REMOVED}. {FIG} {RES()}""")

add(54, "pale stone", f"""{STACK} sits on the LEFT of the frame. Standing upright on the RIGHT of the frame is {PAPER}.""", people=False)

add(55, "warm taupe", f"""{T()} floats on the LEFT of the frame. {STACK} sits on the ground line on the RIGHT. Between them is {ARROW}, pointing from the lozenge toward the discs. Standing alone on the far left edge, well clear of everything, is {CREATOR} {FIG} {RES()}""")

add(56, "oatmeal", f"""{SLAB} lies across the middle of the frame. Resting on top of it, side by side with a clear gap between them, are {T()} and {STACK}""", people=False)

add(57, "sand beige", f"""Standing on the LEFT of the frame is {CREATOR}. Standing on the RIGHT of the frame, both of them upright and facing the viewer, is {CHAIRMAN}. {FIG} {RES()}""")

add(58, "soft ivory", f"""Standing alone in the centre of the frame is {REMOVED}. She is the only figure in the whole image, and the rest of the frame is empty background. {FIG} {RES()}""")

# -------------------------------------------------------------- the ILLIT thread

add(59, "warm cream", f"""Standing on the LEFT of the frame is {CREATOR}. Standing upright on the RIGHT of the frame is {PAPER}. {FIG} {RES()}""")

add(60, "pale stone", f"""Standing upright alone in the centre of the frame is one single flat upright rectangular sheet of CHARCOAL GRAPHITE GREY paper with wobbly black outlines, its surface completely blank with no ruled lines and nothing drawn on it at all.""", people=False)

add(61, "warm taupe", f"""Standing upright on the LEFT of the frame are exactly TWO copies of {PAPER}, side by side with a clear gap between them. {BUILDING} stands on the RIGHT of the frame. {COUNTED("two", "sheets of paper")}""", people=False)

add(62, "oatmeal", f"""{BUILDING} stands on the LEFT of the frame. Standing upright on the RIGHT is {PAPER}.""", people=False)

add(63, "sand beige", f"""{SLAB} lies across the middle of the frame with {STACK} resting on top of it, and one single thick straight horizontal black line lies across the discs, holding them down.""", people=False)

# ------------------------------------------------------------------- the offer

add(64, "soft ivory", f"""Standing on the LEFT of the frame is {CREATOR}, with {STACK} on the ground line beside her. {FIG} {RES()}""")

add(65, "warm cream", f"""Standing on the LEFT of the frame is {CREATOR}, both of her sleeves extended straight out to her right. {STACK} sits on the ground line in the centre of the frame, clear of her hands with a visible gap between them. {BUILDING} stands on the RIGHT of the frame. {FIG} {RES()}""")

add(66, "pale stone", f"""Standing in the centre of the frame is {CREATOR}, with {STACK} on the ground line beside her on her left. {FIG} {RES()}""")

# the second thesis frame, and the last time both objects appear together
add(67, "warm taupe", f"""Standing on the LEFT of the frame is {CREATOR}, except that instead of hanging at her sides both of her sleeves are bent up in front of her and her two tiny rounded white mitten hands are closed around {STACK}, holding the discs against her chest, clearly gripped and carried. On the RIGHT of the frame {SLAB} lies flat with {T()} {FIG} {RES()}""")

# the bookend: scene 1's composition, on "looked like a feud between two powerful people"
add(68, "oatmeal", f"""Standing on the LEFT of the frame is {CREATOR}. Standing on the RIGHT of the frame, facing her across a wide clear gap of empty background, is {CHAIRMAN}. Nothing at all stands between them. {FIG} {RES()}""")

add(69, "sand beige", f"""Standing on the far LEFT of the frame is {CREATOR}. Standing together in the middle of the frame are {FOUR()}. Standing on the far RIGHT of the frame is {BUILDING}. {FIG} {RES()}""")

add(70, "warm cream", f"""{BUILDING} stands on the RIGHT of the frame. In front of it {SLAB} lies flat with {T()}""", people=False)

add(71, "pale stone", f"""{SLAB} lies on the RIGHT of the frame with {T()} Standing on the far LEFT, each with one sleeve lifted and reaching toward the lozenge but none of them near it, are {CREATOR} and, beside her, {FOUR("standing shoulder to shoulder in a row facing the viewer")} {FIG} {RES()}""")

# BRANDED SIGN-OFF window. Generic by rule.
add(72, "soft ivory", f"""{ROW("There are exactly FIVE small plain figures in the row.")} {COUNTED("five", "figures")} {FIG} {NOCAST()}""")
