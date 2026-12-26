#!/usr/bin/env python3
"""The 90 scenes for newjeans-optional-floor.

Beats 5, 44 and 93 are the branded intro, the mid-roll call to action and the
sign-off. They keep their place in the cut list so every later timestamp stays
true, but they get NO scene: they belong to the editor, who covers them with
channel furniture. BRANDED below is asserted against 03-chunks.json at build
time, in both directions.

MODES
  res          a named cast member appears      -> RES()
  nocast       figures, but nobody named        -> NOCAST()
  noobj        no figures at all, no money      -> NOOBJ(False)
  noobj_accent no figures at all, money drawn   -> NOOBJ(True)

THE GROUND IS NOT HAND-PICKED. compose() reads which reserved and pinned
colours a scene's prose actually names and takes the first ground in that
scene's own rotation that does not clash with any of them. Hand-assigning a
ground is how a clash ships: on lee-soo-man-return scene 54 drew two pinned
colours at once and ruled out four of the six grounds, which a fixed assignment
could not see. Rotating by scene number also keeps the backgrounds varied
across the video rather than running to one colour.
"""
import clauses as C

BRANDED = [5, 44, 93]

# A scene is (n, mode, body). The ground is derived, never typed.
S_RAW = [

# ---- the cold open: what was taken out ----------------------------------
(1, 'noobj',
 f"Centred on the ground line stands {C.SHEET}. {C.BARS('seven', missing=3)}. "
 "The three empty positions are spread through the column rather than grouped, "
 "so the stack reads as a form with pieces lifted out of it. Nothing else is in "
 "the frame."),

(2, 'noobj',
 f"On the left stands {C.SHEET}. {C.BARS('six')}. To the right of the sheet, "
 f"arranged in a simple vertical column with clear space between them, are "
 f"{C.CLOCK}, and below it {C.BOOK}, and below that one single flat SOFT LILAC "
 "heart shape drawn as a plain rounded symmetrical heart with wobbly black "
 "outlines. The three objects sit beside the sheet as a short list of what it "
 "covers."),

(3, 'res',
 f"On the left stands {C.SHEET}. {C.BARS('six', missing=3)}. On the right, "
 f"standing on the ground line facing the sheet, is {C.PERFORMERS('five', ' standing in a simple row, evenly spaced')}. "
 "The row of five is clearly shorter than the sheet is tall."),

(4, 'noobj',
 f"Centred on the ground line stands {C.SHEET}. {C.BARS('five')}. From the "
 "lowest bar, one single thick BLACK arrow runs horizontally to the right, past "
 "the edge of the sheet and off beyond it, drawn as a plain straight line with "
 "a simple triangular head. The arrow is clearly longer than the sheet is wide, "
 "and nothing stands at its far end."),

# ---- how a protection goes missing --------------------------------------
(6, 'noobj',
 f"Centred on the ground line stands {C.SHEET}. {C.BARS('six', missing=1)}. "
 "The single empty position sits in the middle of the column, with bars above "
 "and below it, so the gap is unmistakable. Nothing else is in the frame."),

(7, 'nocast',
 f"On the left stands {C.SHEET}. {C.BARS('six')}. On the right stands "
 f"{C.PLAIN('three', ' standing in a simple row facing the sheet')}. One of the "
 "three has one arm raised toward the sheet in a plain open gesture."),

(8, 'noobj',
 f"Two upright sheets of paper stand side by side on the ground line with clear "
 f"space between them, each one {C.SHEET}. On the LEFT sheet, "
 f"{C.BARS('six')}. On the RIGHT sheet, {C.BARS('six', missing=3)}. The two "
 "sheets are exactly the same size and shape as each other, so the only "
 "difference between them is which positions are filled."),

(9, 'noobj',
 f"Centred on the ground line stands {C.SHEET}. {C.BARS('six', missing=2)}. "
 f"Lying flat on the ground line in front of the sheet is {C.SLAB}, drawn wide "
 "enough that the sheet stands entirely above it. The slab is clearly "
 "underneath the sheet rather than beside it."),

(10, 'noobj',
 f"Lying flat across the ground line is {C.SLAB}, drawn large and wide and "
 f"taking up most of the width of the frame. Standing upright on top of the "
 f"slab, in a simple evenly spaced row, are {C.CLOCK}, then {C.BOOK}, then one "
 "single flat SOFT LILAC heart shape drawn as a plain rounded symmetrical heart "
 "with wobbly black outlines, then one single flat PALE SAGE crescent shape "
 "drawn as a plain curved sliver with wobbly black outlines. All four objects "
 "stand on the slab, and the slab carries them."),

(11, 'noobj',
 f"Lying flat across the ground line is {C.SLAB}. Standing upright on top of "
 f"the slab is {C.SHEET}. {C.BARS('five')}. Every position in the column is "
 "filled. The sheet stands squarely in the centre of the slab."),

(12, 'noobj',
 f"Lying flat across the ground line, taking up the full width of the frame, is "
 f"{C.SLAB}. Standing on top of the slab, near its left end, is {C.SHEET}. "
 f"{C.BARS('six', missing=2)}. The right two thirds of the slab is empty, with "
 "nothing standing on it at all."),

(13, 'noobj',
 f"Lying flat across the ground line is {C.SLAB}. Standing on top of it is "
 f"{C.SHEET}. {C.BARS('six', missing=2)}. One single thick BLACK circle outline "
 "is drawn around the sheet and the slab together, enclosing both, drawn as a "
 "plain wobbly ring with nothing inside it but those two objects."),

# ---- what the Times found ------------------------------------------------
(14, 'nocast',
 f"Centred on the ground line stands {C.SHEET}. {C.BARS('six', missing=2)}. "
 f"Standing on the ground line to the left of the sheet is "
 f"{C.PLAIN('one', ' leaning slightly toward the sheet with one arm raised toward it')}."),

(15, 'res',
 f"On the left stands {C.BIGCO}. Standing on the ground line to the right of "
 f"the building, in a simple row, is {C.PERFORMERS('five', ' evenly spaced')}. "
 f"Between the building and the row stands {C.SHEET}, drawn smaller than the "
 f"building. {C.BARS('six', missing=2)}."),

(16, 'nocast',
 f"Centred on the ground line stands {C.SHEET}. {C.BARS('six', missing=2)}. "
 f"Arranged in a simple arc around the sheet, all facing it, is "
 f"{C.PLAIN('five', ' evenly spaced along the arc')}. Each of the five has one "
 "arm raised toward the sheet."),

(17, 'noobj',
 f"Centred on the ground line stands {C.SHEET}. {C.BARS('six')}. Every position "
 "is filled, and the bars are drawn noticeably thicker and heavier than usual, "
 "so the column reads as dense. Nothing else is in the frame."),

(18, 'nocast',
 f"On the left, lying flat on the ground line, is {C.SLAB}. On the right stands "
 f"{C.PLAIN('three', ' standing close together in a simple row facing the slab')}. "
 f"Between them stands {C.SHEET}, drawn unusually TALL - clearly taller than the "
 f"figures beside it. {C.BARS('nine')}."),

(19, 'noobj',
 f"Lying flat across the ground line is {C.SLAB}. Standing on top of it is "
 f"{C.SHEET}. {C.BARS('six')}. To the right of the sheet, standing on the same "
 f"slab, is one single flat WARM BROWN upright post drawn as a plain narrow "
 "rectangle with wobbly black outlines, drawn clearly SHORTER than the sheet, "
 "with no writing and no numbers on it."),

(20, 'noobj_accent',
 f"Centred on the ground line stands {C.SHEET}. {C.BARS('six', missing=2)}. "
 f"Lying on the ground line to the right of the sheet is {C.COINS}. The stack "
 "of coins is drawn plainly and at an ordinary size, neither large nor small."),

(21, 'noobj_accent',
 f"Lying on the ground line on the left is {C.COINS}. Lying on the ground line "
 "on the right is a second, identical stack of the same four " + C.ACCENT +
 " round coin discs, drawn exactly the same size and shape as the first. The "
 "two stacks are plainly equal to each other, with clear empty space between "
 "them and nothing else in the frame."),

(22, 'noobj',
 f"Centred on the ground line stands {C.SHEET}. {C.BARS('four', missing=4)}. "
 "The four filled bars and the four empty positions alternate down the column, "
 "filled and empty and filled and empty, so the sheet reads as half a form."),

# ---- clause one: behaviour -----------------------------------------------
(23, 'noobj',
 f"Centred on the ground line stands {C.SHEET}. {C.BARS('three')}. Each of the "
 "three bars is drawn with a SOFT WAVY blurred edge rather than a crisp one, so "
 "the bars look indistinct at their boundaries while still being plainly solid "
 "bars. Nothing else is in the frame."),

(24, 'nocast',
 f"On the left stands {C.SHEET}. {C.BARS('three')}, and each bar is drawn with "
 f"a SOFT WAVY blurred edge. On the right stands "
 f"{C.PLAIN('two', ' standing side by side facing the sheet, both with their arms down')}."),

(25, 'noobj',
 f"Centred on the ground line stands {C.SHEET}. {C.BARS('three')}. Below the "
 "lowest bar, one single thick BLACK question-mark-free marker is NOT drawn; "
 "instead the lower third of the sheet is left completely blank white, with "
 "nothing in it at all. The three bars sit high on the sheet and the space "
 "beneath them is plainly empty."),

# ---- clause two: the protections for minors ------------------------------
(26, 'res',
 f"Centred on the ground line is {C.PERFORMERS('five', ' standing in a simple row, evenly spaced, all facing forward with their arms down')}. "
 "Nothing else is in the frame, and the five are drawn small against a lot of "
 "empty space."),

(27, 'noobj',
 f"Lying flat across the ground line is {C.SLAB}. Standing upright on top of "
 f"the slab in a simple evenly spaced row are {C.CLOCK}, then {C.BOOK}, then "
 "one single flat SOFT LILAC heart shape drawn as a plain rounded symmetrical "
 "heart with wobbly black outlines. All three stand on the slab."),

(28, 'noobj',
 f"Centred on the ground line stands {C.SHEET}. {C.BARS('six', missing=3)}. On "
 f"the ground line to the right of the sheet, lying flat and fallen over on "
 f"their sides rather than standing, are {C.CLOCK}, {C.BOOK}, and one single "
 "flat SOFT LILAC heart shape drawn as a plain rounded symmetrical heart with "
 "wobbly black outlines. All three objects lie flat on the ground, none of them "
 "upright, and none of them is on the sheet."),

(29, 'res',
 f"On the left stands {C.EXEC}, with one arm raised and pointing away to the "
 f"right. On the right, standing apart from the executive with clear space "
 f"between, is one small second sheet: {C.SHEET}, drawn clearly SMALLER than a "
 f"figure is tall. {C.BARS('three')}. The small sheet stands by itself."),

(30, 'res',
 f"Centred on the ground line is {C.PERFORMERS('five', ' standing in a simple row, evenly spaced, all facing forward')}. "
 "Each of the five figures has the same plain white circle head as every other "
 "figure in this series, with the same two dot eyes and the same single curved "
 "mouth line, and they are drawn identical to one another."),

# ---- clause three: the cost of their appearance --------------------------
(31, 'noobj_accent',
 f"Centred on the ground line stands {C.SHEET}. {C.BARS('five', missing=1)}. "
 f"Lying on the ground line directly beneath the sheet is {C.COINS}."),

(32, 'res',
 f"On the left stands {C.BIGCO}. On the right is "
 f"{C.PERFORMERS('five', ' standing in a simple row')}. Running horizontally "
 f"between the building and the row, at about the height of the row, is "
 f"{C.PIPE}. The pipe runs FROM the row of five TOWARD the building, and its "
 "open end meets the building wall."),

(33, 'res',
 f"Centred on the ground line is {C.PERFORMERS('three', ' standing in a simple row, evenly spaced')}. "
 "Around each of the three figures, following the outline of its body at a "
 "small distance, is one single thin BLACK DOTTED outline drawn as a loose "
 "broken line of short dashes, so each figure appears to have a faint second "
 "edge traced around it. The dotted outlines are plainly dashed and never "
 "solid."),

(34, 'res',
 f"On the left stands {C.EXEC}, both arms held down at its sides and flat "
 f"against its body. On the right is "
 f"{C.PERFORMERS('three', ' standing in a simple row')}. Clear empty space "
 "separates the executive from the row, and nothing passes between them."),

(35, 'res',
 f"On the left stands {C.EXEC}, with one arm raised and pointing toward the "
 f"right. On the right is {C.PERFORMERS('three', ' standing in a simple row')}. "
 "The executive's pointing arm is extended toward the row of three."),

(36, 'noobj',
 f"Two upright sheets stand side by side on the ground line, each one "
 f"{C.SHEET}, and the two are drawn the same size as each other. On the LEFT "
 f"sheet, {C.BARS('three')}. On the RIGHT sheet, {C.BARS('three')}. Between the "
 "two sheets, one single thick BLACK zigzag line runs from the ground line "
 "straight up the full height of the sheets, drawn as a sharp jagged crack "
 "separating them."),

(37, 'res',
 f"On the left stands {C.PARENT}. On the right is "
 f"{C.PERFORMERS('two', ' standing side by side')}. Between the parent and the "
 f"two performers stands {C.SHEET}, drawn smaller than an adult figure is tall. "
 f"{C.BARS('four')}. The parent has one arm raised toward the sheet."),

# ---- clause four: past the end -------------------------------------------
(38, 'noobj',
 f"Centred on the ground line stands {C.SHEET}. {C.BARS('five')}. From the "
 "lowest bar one single thick BLACK arrow runs horizontally to the right, "
 "clearly past the right edge of the sheet and continuing to the very edge of "
 "the frame, drawn as a plain straight line with a simple triangular head."),

(39, 'noobj',
 f"On the left stands {C.SHEET}. {C.BARS('five')}. To the right of the sheet, "
 "standing upright on the ground line, is one single thick BLACK vertical line "
 "drawn as a plain straight post from the ground to full sheet height, with no "
 "head and no markings. One thick BLACK horizontal arrow runs from the lowest "
 "bar of the sheet rightward and STOPS at that vertical line, its triangular "
 "head touching the line and not passing it."),

(40, 'noobj',
 f"On the left stands {C.SHEET}. {C.BARS('five')}. To the right stands one "
 "single thick BLACK vertical line drawn as a plain straight post from the "
 "ground to full sheet height. One thick BLACK horizontal arrow runs from the "
 "lowest bar of the sheet rightward, CROSSES straight through that vertical "
 "line, and continues past it to the edge of the frame, its triangular head "
 "well beyond the line."),

(41, 'noobj',
 f"Centred on the ground line is {C.SPEAKER}, drawn large and taking up most of "
 "the height of the frame, with its three curved black arcs spreading to the "
 "right. Nothing else is in the frame."),

(42, 'noobj',
 f"On the left stands {C.SHEET}. {C.BARS('five')}. On the right is "
 f"{C.SPEAKER}, drawn at about the same height as the sheet, with its arcs "
 f"spreading to the right and off the edge of the frame. One thick BLACK arrow "
 "runs horizontally from the sheet to the speaker."),

(43, 'res',
 f"On the left is {C.PERFORMERS('one', '')}. On the right is {C.SPEAKER}, "
 "drawn at about the same height as the performer figure, with its arcs "
 "spreading away to the right. Between the two, one single thin BLACK DOTTED "
 "line runs horizontally, drawn as a loose broken line of short dashes and "
 "never a solid line."),

# ---- HYBE's answer --------------------------------------------------------
(45, 'res',
 f"Centred on the ground line stands {C.EXEC}, drawn alone with one arm raised "
 "in a plain open gesture. There is a great deal of empty space around the "
 "figure and nothing else in the frame."),

(46, 'noobj',
 f"Centred on the ground line stands {C.SHEET}. {C.BARS('six')}. Every position "
 "in the column is filled, and each bar is drawn crisp and even. Lying flat on "
 f"the ground line in front of the sheet is {C.SLAB}."),

(47, 'res',
 f"On the left stands {C.EXEC}. On the right stands {C.PARENT}. Between them, "
 f"standing on the ground line, is {C.SHEET}, drawn smaller than either figure "
 f"is tall. {C.BARS('four')}. Both figures have one arm raised toward the sheet "
 "between them."),

(48, 'noobj',
 f"On the left stands one large upright sheet: {C.SHEET}. {C.BARS('six', missing=3)}. "
 "On the right stand TWO small upright sheets side by side, each one a plain "
 "WHITE rectangular sheet of paper standing upright with wobbly black outlines "
 "and no writing on it, each drawn clearly SMALLER than the large sheet - about "
 "half its height. Across each small sheet are exactly two short horizontal " +
 C.COMPANY + " bars, stacked one above the other, each a plain flat rounded "
 "rectangle. The small sheets stand apart from the large one with clear space "
 "between."),

(49, 'noobj',
 f"Centred on the ground line stands {C.SHEET}. {C.BARS('four')}. The sheet is "
 "drawn plainly and squarely in the middle of the frame with a great deal of "
 "empty space around it and nothing else at all in the frame."),

(50, 'noobj_accent',
 f"On the left stands {C.BIGCO}. On the right stands {C.SMALLCO}. Running "
 f"horizontally between the two buildings is {C.PIPE}, its open ends meeting "
 "each building. The pipe runs FROM the large building on the left TOWARD the "
 "small building on the right."),

(51, 'noobj',
 f"Centred on the ground line stands {C.SHEET}. {C.BARS('five')}. One of the "
 "five bars, the middle one, has one single thin BLACK DOTTED rectangle outline "
 "drawn around it as a loose broken line of short dashes. The bar inside the "
 "dotted outline is plainly still a solid bar."),

(52, 'nocast',
 f"On the left stands {C.SHEET}. {C.BARS('five')}. On the right stands "
 f"{C.PLAIN('one', ' standing with both arms down at its sides, facing the sheet')}. "
 "Clear empty space separates the figure from the sheet and nothing passes "
 "between them."),

(53, 'noobj_accent',
 f"Two upright sheets stand side by side on the ground line, each one "
 f"{C.SHEET} and both the same size. On the LEFT sheet, {C.BARS('four')}, and "
 f"nothing lies on the ground beneath it. On the RIGHT sheet, {C.BARS('four')}, "
 f"and lying on the ground line directly beneath the right sheet is {C.COINS}."),

# ---- the industry bodies --------------------------------------------------
(54, 'nocast',
 f"On the left stands {C.BIGCO}. On the right stands "
 f"{C.PLAIN('four', ' standing close together in a simple row facing left toward the building')}. "
 "Two of the four have one arm raised toward the building."),

(55, 'noobj',
 f"Centred on the ground line lies {C.SLAB}. Standing on top of the slab, at "
 f"its left end, is {C.SHEET}. {C.BARS('five')}. One single thick BLACK circle "
 "outline is drawn around the sheet alone, enclosing it and not the slab, drawn "
 "as a plain wobbly ring."),

(56, 'nocast',
 f"On the left stands {C.SMALLCO}. On the right stands a second building shape "
 "identical to it: one single small flat rectangular " + C.COMPANY + " building "
 "shape, short and narrow, with a flat roofline and a plain doorway opening cut "
 "into the front, drawn with wobbly black outlines and no windows and no "
 f"writing on it. Between the two buildings stands "
 f"{C.PLAIN('two', ' standing side by side')}."),

(57, 'noobj',
 f"Centred on the ground line is {C.SCALES}, drawn large and taking up most of "
 "the height of the frame. Both of its pans hang level with each other at the "
 "same height, and both pans are empty with nothing in them."),

(58, 'noobj_accent',
 f"On the left stands {C.BIGCO}. Running horizontally from the building toward "
 f"the right is {C.PIPE}. At the right end of the pipe, lying on the ground "
 f"line beneath its open end, is {C.COINS}. The pipe runs out of the building "
 "and the coins sit under its far end."),

# ---- being enforced right now ---------------------------------------------
(59, 'noobj',
 f"Centred on the ground line is {C.SCALES}. Both pans hang level and empty. "
 f"Standing on the ground line to the left of the balance is {C.SHEET}, drawn "
 f"clearly smaller than the balance is tall. {C.BARS('four')}."),

(60, 'noobj',
 f"Centred on the ground line stands {C.SHEET}. {C.BARS('five')}. The sheet is "
 "drawn large, taking up most of the height of the frame. One single thick "
 "BLACK circle outline is drawn around the sheet, enclosing it, drawn as a "
 "plain wobbly ring."),

(61, 'res',
 f"On the left is {C.PERFORMERS('five', ' standing in a simple row')}, and each "
 f"of the five has both arms raised straight up above its head. On the right "
 f"stands {C.SHEET}, drawn taller than the row of five. {C.BARS('five')}. Every "
 "position in the column is filled."),

(62, 'noobj',
 f"Lying flat across the ground line is {C.SLAB}, drawn large and wide. "
 f"Standing squarely on top of the slab is {C.SHEET}. {C.BARS('five')}. Every "
 "position is filled, and the bars are drawn thick and heavy."),

(63, 'noobj_accent',
 f"On the left stands {C.SHEET}. {C.BARS('five')}. Lying on the ground line to "
 f"the right of the sheet is {C.COINS}, drawn LARGE - the stack is clearly "
 "taller than half the height of the sheet beside it."),

(64, 'res',
 f"Centred on the ground line is {C.PERFORMERS('five', ' standing in a simple row, evenly spaced')}. "
 "The two performers at the LEFT end of the row stand close together and "
 "slightly forward of the others; the remaining three stand slightly further "
 "back. All five are drawn the same size as each other and the row stays a "
 "single row."),

(65, 'res',
 f"On the left is {C.PERFORMERS('four', ' standing in a simple row, evenly spaced')}. "
 "Standing well apart from the row, over on the right with a wide clear gap "
 "between, is one single figure drawn exactly like the others in the row - the "
 "same " + C.RESERVED[2][0] + " jacket, the same plain white circle head, the "
 "same height clearly shorter than an adult - but standing by itself. Around "
 "that single separated figure is one thin BLACK DOTTED outline drawn as a "
 "loose broken line of short dashes."),

(66, 'res',
 f"Centred on the ground line is {C.PERFORMERS('one', '')}, standing alone with "
 "both arms down at its sides. There is a great deal of empty space all around "
 "the figure and nothing else at all in the frame."),

(67, 'res',
 f"On the left stands {C.EXEC}. On the right, standing in a simple row with "
 f"clear space between each, are {C.PERFORMERS('one', '')}, then {C.PARENT}, "
 "then one further adult figure in a WARM CHOCOLATE jacket drawn at full adult "
 "height with the same plain white circle head and quiet neutral trousers. The "
 "executive on the left has one arm raised and pointing toward the row of "
 "three."),

(68, 'noobj_accent',
 f"On the left, lying on the ground line, is {C.COINS}, drawn LARGE with its "
 "four discs stacked tall. On the right, lying on the ground line, is a second "
 "stack of the same four " + C.ACCENT + " round coin discs, drawn clearly "
 "SMALLER than the left stack - about two thirds its height. The two stacks sit "
 "apart with clear space between them and the size difference between them is "
 "obvious."),

(69, 'noobj',
 f"Centred on the ground line is {C.SCALES}. Both pans hang level with each "
 "other and both are empty. The balance is drawn plainly in the middle of the "
 "frame with empty space around it."),

(70, 'noobj',
 f"Centred on the ground line is {C.SCALES}, with both pans hanging level and "
 f"empty. Standing on the ground line to the right of the balance is {C.CLOCK}, "
 "drawn smaller than the balance is tall."),

(71, 'res',
 f"On the left is {C.PERFORMERS('one', '')}. On the right stands one single "
 "adult figure in a WARM CHOCOLATE jacket at full adult height, with the same "
 "plain white circle head and quiet neutral trousers. Between the two figures "
 f"stands {C.SHEET}, drawn smaller than the adult figure is tall. "
 f"{C.BARS('four')}. One thick BLACK arrow runs along the ground line from the "
 "short figure on the left to the adult figure on the right, passing beneath "
 "the sheet."),

# ---- negotiating power ----------------------------------------------------
(72, 'noobj',
 f"Lying flat across the ground line is {C.SLAB}. Standing on top of the slab "
 f"is {C.SHEET}. {C.BARS('six', missing=2)}. To the right of the sheet, "
 "standing on the same slab, is one single thick BLACK vertical line drawn as a "
 "plain straight post, and nothing is attached to it."),

(73, 'noobj',
 f"Centred on the ground line is {C.ENVELOPE}, drawn LARGE and taking up most "
 "of the height of the frame. Nothing else is in the frame."),

(74, 'res',
 f"On the left stands {C.PARENT}, with one arm raised and extended toward the "
 f"right. On the right stands {C.EXEC}, with both arms down at its sides. "
 f"Between them, held at the height of their raised arms, is {C.ENVELOPE}, "
 "drawn small and sitting closer to the parent than to the executive."),

(75, 'res',
 f"On the left stands {C.PARENT}, both arms down at its sides. On the right "
 f"stands {C.EXEC}, with one arm raised and pointing to the side, away from the "
 f"parent. Between the two figures stands {C.DOORWAY}, drawn tall enough that "
 "both figures could pass through it, with nothing in the opening."),

(76, 'res',
 f"On the left stands {C.PARENT}, with one arm raised toward the right. On the "
 f"right stands {C.DOORWAY}. Standing in the ground line beyond the doorway, on "
 f"its far side, is {C.SHEET}, drawn small enough to be seen through the "
 f"opening. {C.BARS('four')}. There is no executive figure in this frame."),

(77, 'noobj',
 f"Centred on the ground line stands {C.SHEET}. {C.BARS('four')}. Around the "
 "whole sheet, following its rectangular outline at a small distance, is one "
 "single thick BLACK solid rectangle outline drawn as a plain closed wobbly "
 "line with no gaps and no breaks anywhere in it."),

(78, 'res',
 f"On the left stands {C.EXEC}, with one arm raised and pointing to the RIGHT. "
 "On the right stands one single adult figure in a WARM CHOCOLATE jacket at "
 "full adult height with the same plain white circle head and quiet neutral "
 "trousers, with one arm raised and pointing to the LEFT. The two pointing arms "
 f"are extended toward each other. Between the two figures stands {C.SHEET}, "
 f"drawn smaller than either figure is tall. {C.BARS('four')}."),

(79, 'res',
 f"On the left stands one single adult figure in a WARM CHOCOLATE jacket at "
 "full adult height with the same plain white circle head and quiet neutral "
 "trousers, with one arm raised and pointing to the RIGHT. On the right stands "
 f"{C.EXEC}, with one arm raised and pointing to the LEFT. Between them stands "
 f"{C.SHEET}. {C.BARS('four')}. The two pointing arms are extended toward each "
 "other across the sheet."),

(80, 'res',
 f"On the left is {C.PERFORMERS('one', '')}, with both arms down at its sides. "
 f"Beside the performer, to its right, stands {C.PARENT}, with both arms down "
 f"at its sides. On the far right of the frame, well apart from both with a "
 f"wide clear gap, stands {C.SHEET}. {C.BARS('four')}. Neither figure is "
 "touching or reaching toward the sheet."),

(81, 'nocast',
 f"On the left stands {C.CROWD(' standing along the ground line facing right')}. "
 f"On the right, lying flat on the ground line, is {C.SLAB}. Standing upright "
 f"on the slab is {C.SHEET}, drawn small. {C.BARS('four')}. Around the sheet "
 "alone is one thick BLACK solid rectangle outline drawn as a plain closed "
 "wobbly line, enclosing it and separating it from the crowd."),

# ---- the government moves -------------------------------------------------
(82, 'noobj',
 f"Centred on the ground line stands {C.DOORWAY}, with nothing in its opening. "
 "Through the opening, standing on the ground line beyond it, is one single "
 "small flat PALE SAGE crescent shape drawn as a plain curved sliver with "
 "wobbly black outlines. Nothing else is in the frame."),

(83, 'noobj',
 f"Centred on the ground line stands {C.BIGCO}, drawn large and wide. Lying "
 f"flat on the ground line in front of the building is {C.SLAB}. Standing "
 f"upright on the slab, in a simple evenly spaced row, are {C.CLOCK} and "
 f"{C.BOOK}."),

(84, 'nocast',
 f"On the left stands {C.BIGCO}. On the right stands "
 f"{C.CROWD(' standing along the ground line in a single row facing left toward the building')}. "
 "One thick BLACK arrow runs along the ground line from the building toward the "
 "row of figures."),

(85, 'noobj',
 f"Two upright sheets stand side by side on the ground line, each one "
 f"{C.SHEET} and both drawn the same size. On the LEFT sheet, "
 f"{C.BARS('six')}. On the RIGHT sheet, {C.BARS('six')}. Between the two "
 "sheets, one single thick BLACK arrow runs horizontally from the left sheet to "
 "the right sheet, drawn as a plain straight line with a simple triangular "
 "head."),

(86, 'noobj',
 f"Centred on the ground line stands {C.BIGCO}. Lying on the ground line in "
 f"front of the building, flat and fallen over on its side rather than "
 f"standing, is {C.ENVELOPE}. One thick BLACK arrow runs along the ground line "
 "from the envelope to the building."),

# ---- the thesis -----------------------------------------------------------
(87, 'noobj',
 f"Centred on the ground line stands {C.SHEET}. {C.BARS('six', missing=3)}. The "
 "sheet is drawn large and squarely in the centre of the frame, and the three "
 "empty positions are spread through the column. Nothing else is in the frame."),

(88, 'noobj',
 f"Lying flat across the ground line is {C.SLAB}, drawn so that its LEFT half "
 f"is a solid unbroken slab and its RIGHT half is missing entirely, ending in a "
 f"plain vertical break, with nothing beyond it but empty ground line. Standing "
 f"on the solid left half is {C.SHEET}. {C.BARS('five')}."),

(89, 'res',
 f"On the left stands {C.EXEC}. On the right stand two figures side by side: "
 f"{C.PARENT}, and beside it {C.PERFORMERS('one', '')}. Between the executive "
 f"on one side and the pair on the other, lying flat on the ground line, is "
 f"{C.SLAB}, drawn as a low wide table-like slab with the executive at one end "
 "of it and the pair at the other."),

(90, 'noobj',
 f"Two upright sheets stand side by side on the ground line, each one "
 f"{C.SHEET} and both the same size. On the LEFT sheet, {C.BARS('six')}. On the "
 f"RIGHT sheet, {C.BARS('six', missing=4)}. The two sheets are plainly "
 "identical in size and shape, and the only difference between them is how many "
 "positions are filled."),

(91, 'nocast',
 f"Centred on the ground line stands "
 f"{C.CROWD(' standing along the ground line in a single row facing forward')}. "
 "Above the row, one single flat SOFT LILAC speech-bubble shape is drawn as a "
 "plain rounded blob with one small triangular tail pointing down toward the "
 "row, with wobbly black outlines and NO writing and NO marks inside it at all."),

(92, 'noobj',
 "Centred on the frame are exactly three flat SOFT LILAC speech-bubble shapes, "
 "each drawn as a plain rounded blob with one small triangular tail pointing "
 "downward, arranged in a simple row with clear space between them, each with "
 "wobbly black outlines and NO writing and NO marks inside it at all. Nothing "
 "else is in the frame."),
]


# ---------------------------------------------------------------------------
# GROUND SELECTION
# ---------------------------------------------------------------------------
# Derived from what the prose actually names, never typed per scene.

PINNED = C.RESERVED_NAMES + [C.COMPANY, C.ACCENT]


def drawn_colours(body):
    """Which pinned colours this scene's prose actually puts in the frame."""
    return [c for c in PINNED if c in body]


def ground_for(n, body):
    """First ground in this scene's rotation that clashes with nothing drawn."""
    drawn = drawn_colours(body)
    order = C.GROUNDS[(n - 1) % len(C.GROUNDS):] + C.GROUNDS[:(n - 1) % len(C.GROUNDS)]
    for g in order:
        if not set(C.CLASH.get(g, [])) & set(drawn):
            return g
    return None


def guard_for(mode):
    return {'res': C.RES, 'nocast': C.NOCAST,
            'noobj': lambda: C.NOOBJ(False),
            'noobj_accent': lambda: C.NOOBJ(True)}[mode]()


def compose(n, mode, body):
    bg = ground_for(n, body)
    return (f"{body} The background is a flat {bg} field with no texture and no "
            f"pattern. {C.SPARSE} {C.FIG} {guard_for(mode)} {C.NOWORDS}")


BUILT = [(n, mode, body, ground_for(n, body), compose(n, mode, body))
         for n, mode, body in S_RAW]

# What bin/check_frames.py reads.
S = [(n, text) for n, mode, body, bg, text in BUILT]
