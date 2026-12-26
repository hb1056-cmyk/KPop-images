#!/usr/bin/env python3
"""Generate 03-scenes.md for key-six-month-tariff.

Every style-holding clause is appended identically to every scene, so a scene
body only ever carries what is unique to it. The repetition is the point: a
shorthand the builder expands is what lets a long run drift.
"""
import re, os

PROJ = "/path/to/Kpop/projects/key-six-month-tariff"

# ---------------------------------------------------------------- clauses
FIG = ("EVERY FIGURE IS BUILT THE SAME WAY: a plain white circle head with two small black dot eyes "
       "and one small curved black mouth line and NOTHING ELSE on the face — no nose, NO BLUSH, NO PINK "
       "CHEEKS, NO ROSY SPOTS, and never any skin tone anywhere. Full sleeves in the same colour as the "
       "jacket, each ending in a tiny rounded white mitten hand with no fingers and no thumbs. Narrow "
       "full-length trousers in a flat colour with black outlines, and small simple shoes. Never bare "
       "black stick-figure arms, never bare legs. ")

RESERVED = ("RESERVED COLOURS, do not break these: CORAL RED belongs ONLY to the figure this scene "
            "explicitly names as wearing it; GRASS GREEN belongs ONLY to the figure this scene explicitly "
            "names as wearing it; MUTED TEAL belongs ONLY to the figures this scene explicitly names as "
            "wearing it; CHARCOAL GRAPHITE GREY belongs ONLY to the company's building and the company's "
            "cards. No crowd or background figure may wear coral red, grass green or muted teal — they "
            "wear ordinary free colours such as blue, olive, mustard, plum or brown, and a crowd should "
            "be visibly varied rather than all one colour. This applies to EVERY GARMENT, not just "
            "jackets: no crowd or background figure may have coral red, grass green or muted teal on "
            "its jacket, on its trousers or on its shoes. ")

COLOUR = ("COLOUR PRECISION: coral red is a warm clear red-orange, not pink and not crimson. Grass green "
          "is a clear mid green, not teal and not olive. Muted teal is a soft blue-green, clearly not "
          "green and clearly not blue. Where a colour is named grey, draw it as a TRUE NEUTRAL GREY with "
          "no blue in it at all, so it never reads as blue. ")

TIDY = ("THE BACKGROUND RUNS FULL BLEED: the background colour reaches all four edges of the picture with "
        "NO drawn border, no dark outline around the picture, no frame line, no rectangle enclosing the "
        "scene and no visible paper edge. "
        "Everything sits well inside the frame with clear margins on all four sides, nothing touching or "
        "running off any edge. Keep the composition sparse and mostly empty: add no scenery, buildings, "
        "trees, hills, clouds, crowds or landscape detail this scene has not asked for. ")

def words(w):
    if not w:
        return "There are no words anywhere in this drawing, no writing of any kind, no letters and no numbers."
    return f"The only words in the drawing are {w}."

# ---------------------------------------------------------------- scenes
# (first transcript line of the group, has_people, whitelist, body)
S = [
(1, True, "SEATTLE",
 "A wide, mostly empty stage seen from the back of a dark theatre on a deep indigo background. One figure "
 "in a CORAL RED jacket, a young man with short flat solid black hair, stands alone in the middle of the "
 "stage inside a single warm yellow circle of stage light. The rows of seats in front of the stage are "
 "drawn as plain empty curved black lines with nobody sitting in them. A small cream banner along the top "
 "edge of the stage reads SEATTLE. He is the only figure and the only coral red thing in the frame."),

(2, False, "",
 "A cream calendar page drawn as a plain grid of small squares with black outlines on a warm ochre "
 "background. Two squares near the left are marked: the first with a small solid black dot, and the "
 "second, immediately beside it, with a small charcoal graphite grey card bearing three even ruled black "
 "lines. To the right of those two squares, exactly six squares in a row are filled solid CORAL RED and "
 "read as one continuous band. Count them carefully: six red squares, not five and not seven."),

(4, True, "",
 "A crowd of eight small figures in varied ordinary colours stands on the left of a warm cream frame, all "
 "turned to the right, all pointing with plain straight sleeve-arms ending in tiny white mitten hands "
 "toward a single large CHARCOAL GRAPHITE GREY rectangular card on the right. The card is filled with "
 "even, perfectly regular ruled black lines."),

(5, False, "",
 "Three simple cream objects in a row across a flat olive green background, each with a thin red X drawn "
 "over it. The two red lines of every X are BROKEN, interrupted with clear gaps wherever they would cross "
 "anything underneath, so what is beneath stays completely readable. On the left, a small television set "
 "drawn as a rectangle with two short antenna lines. In the middle, a concert ticket with a torn "
 "perforated edge. On the right, a small speech bubble that is completely empty inside."),

(7, False, "",
 "Two horizontal bars, one directly above the other, centred on a warm cream background. Each bar is made "
 "of exactly six equal squares in a row with black outlines. Count them carefully: six squares in the top "
 "bar and six squares in the bottom bar, not five and not seven in either. The top bar's squares are "
 "filled solid CORAL RED. The bottom bar's squares are filled solid GRASS GREEN. The two bars are exactly "
 "the same length and their left ends and right ends line up precisely."),

(8, False, "",
 "A single large cream folder lying OPEN and flat in the middle of a deep indigo background, drawn as two "
 "open rectangular halves with a visible crease down the middle. Both halves are completely blank and "
 "empty, with nothing written inside."),

(9, True, "",
 "A tall CHARCOAL GRAPHITE GREY office building fills the right half of a flat pale blue frame, drawn with "
 "rows of small even square windows and a plain flat roof. Standing small in front of it on the left is "
 "one figure in a CORAL RED jacket, a young man with short flat solid black hair. Between them, a single "
 "charcoal graphite grey rectangular card filled with even regular ruled black lines is raised on a plain "
 "thin post. The building and the card are the only charcoal grey things and he is the only coral red "
 "thing in the frame."),

(10, False, "",
 "A plain white doctor's coat hangs alone on a simple cream coat stand in the middle of a flat warm ochre "
 "background. The coat is completely empty — there is no person inside it, no head, no hands, nobody "
 "wearing it. On its chest is a small blank rectangular badge outlined in black with absolutely nothing "
 "written or drawn inside it."),

(12, False, "",
 "Two small simple buildings side by side on a flat grass green background, both drawn in cream with "
 "wobbly black outlines. On the left, a clinic: a plain square building with a small black cross above its "
 "door. On the right, a house: a plain square building with a simple triangular roof. A black dotted line "
 "runs along the ground from the clinic door to the house door."),

(13, False, "",
 "A flat pale blue background. Exactly seven small cream newspaper sheets are pinned in an even row across "
 "the frame, each drawn as a plain rectangle with a few short uneven black lines standing in for text. "
 "Count them carefully: seven sheets, not six and not eight. They are identical and evenly spaced."),

(14, True, "",
 "On a deep indigo background, one figure in a CORAL RED jacket, a young man with short flat solid black "
 "hair, stands on a small lit stage on the right with his back turned to the left of the frame. Crowded at "
 "the far left edge are five small cream newspaper sheets, each a plain rectangle with short uneven black "
 "lines for text, leaning toward him but not touching him. He is the only figure and the only coral red "
 "thing in the frame."),

(15, False, "SEATTLE",
 "A flat pale blue background, completely plain and empty, with NO MAP of any kind: no landmass, no "
 "coastline, no country outline, no continent, no borders, nothing geographical anywhere in the frame. "
 "Exactly six small solid CORAL RED dots sit in a gentle horizontal row across the middle of the empty "
 "background, joined in order left to right by a thin black dotted line. Count them carefully: six dots, "
 "not five and not seven. The last dot on the right is slightly larger than the others and has a small "
 "cream label beside it reading SEATTLE."),

(16, False, "",
 "A single large CHARCOAL GRAPHITE GREY rectangular card filled with even, perfectly regular ruled black "
 "lines stands upright in the centre of a flat warm ochre background. It is large and completely alone."),

(17, False, "",
 "A flat cream background with one horizontal black line running across the middle like a timeline. Two "
 "small solid black dots sit on the line with a clearly visible empty gap between them. The gap is spanned "
 "beneath the line by a thin black double-headed arrow. Nothing else is in the frame."),

(19, False, "",
 "A flat deep indigo background. On the left, a small cream stage with a warm yellow circle of light on "
 "it, now completely empty with nobody standing in the light. On the right, a CHARCOAL GRAPHITE GREY "
 "rectangular card filled with even regular ruled black lines. A thin black arrow curves from the empty "
 "stage to the card."),

(21, False, "",
 "Two cream television sets side by side on a flat plum background, each drawn as a rectangle with two "
 "short antenna lines on top and a blank empty screen. In front of each television stands a small cream "
 "chair, and both chairs are empty. A thin red X is drawn over each television; the two red lines of each "
 "X are BROKEN, interrupted with clear gaps wherever they would cross the television outline, so both "
 "televisions stay fully readable."),

(23, False, "",
 "A small cream podium with a thin black microphone stands empty in the centre of a flat warm ochre "
 "background, with a plain cream banner above it bearing one simple black star shape and no lettering. "
 "Nobody stands at the podium. A thin red X is drawn over the podium, its two red lines BROKEN with clear "
 "gaps wherever they would cross the podium, the microphone or the banner, so all three stay fully "
 "readable."),

(24, False, "",
 "On a flat pale blue background, exactly ten small cream concert tickets are laid out in two even rows of "
 "five. Count them carefully: ten tickets, not nine and not eleven. Every single one of the ten has a thin "
 "red X drawn over it, and the two red lines of each X are BROKEN, interrupted with clear gaps wherever "
 "they would cross a ticket outline, so every ticket stays fully readable."),

(25, False, "",
 "A single large cream concert ticket sits alone in the middle of a flat olive green background, drawn "
 "with a torn perforated edge down one side. A thin red X is drawn over it, its two red lines BROKEN with "
 "clear gaps wherever they would cross the ticket outline."),

(26, True, "",
 "A simple cream Christmas tree drawn as a plain triangle with a small star on top stands on a flat deep "
 "indigo background. Around it stand exactly three small figures in ordinary varied colours — one blue, "
 "one olive, one mustard — each a young man with short flat solid black hair. To the right of the tree, "
 "clearly separate from the group, stands a plain black DASHED OUTLINE of a figure, exactly the same size "
 "as the others, with nothing at all inside it. Count carefully: three coloured figures and one dashed "
 "empty outline."),

(27, False, "",
 "Two very small cream objects sit alone and far apart in the middle of a large flat warm cream frame, "
 "both drawn small so most of the frame stays empty. On the left, a tiny Christmas tree drawn as a plain "
 "triangle with a small star on top. On the right, a tiny speech bubble that is completely empty inside."),

(30, True, "",
 "On a flat plum background, a crowd of seven small figures in varied ordinary colours stands together on "
 "the left, all turned to the right and looking toward a plain black DASHED OUTLINE of a figure standing "
 "alone on the right with nothing at all inside it. The dashed outline is exactly the same size as the "
 "crowd figures."),

(31, True, "",
 "On a flat pale blue background, a crowd of eight small figures in varied ordinary colours stands across "
 "the middle of the frame. The four on the left point with plain straight sleeve-arms ending in tiny white "
 "mitten hands toward a CHARCOAL GRAPHITE GREY card filled with even regular ruled black lines at the far "
 "left. The four on the right have turned the opposite way and point away from it. Count carefully: four "
 "figures facing left and four facing right, eight in total."),

(32, True, "",
 "On a flat warm ochre background, a large CHARCOAL GRAPHITE GREY rectangular card filled with even "
 "regular ruled black lines stands on the left. Six small figures in varied ordinary colours stand grouped "
 "on the right, all facing the card, and from the group rise exactly three plain white speech bubbles "
 "filled with uneven wavy hand-drawn black lines. Count them carefully: three white speech bubbles, not "
 "two and not four."),

(33, True, "",
 "On a flat cream background, a plain white doctor's coat with a small blank badge on its chest hangs "
 "empty on a cream coat stand on the left, with no person inside it and nobody wearing it. On the right "
 "stands one figure in a CORAL RED jacket, a young man with short flat solid black hair, facing the coat. "
 "A thin black arrow points from the empty coat toward him. He is the only figure and the only coral red "
 "thing in the frame."),

(34, False, "",
 "On a flat olive green background, a plain white doctor's coat hangs empty on a cream coat stand in the "
 "centre with no person inside it and a small blank badge on its chest. A single thin red X is drawn over "
 "the coat, its two red lines BROKEN with clear gaps wherever they would cross the coat outline or the "
 "badge, so both stay fully readable."),

(36, False, "",
 "A tiny cream Christmas tree drawn as a plain triangle with a small star on top stands alone in the lower "
 "middle of a large flat deep indigo frame. Above it and to the right floats one plain white speech bubble "
 "filled with uneven wavy hand-drawn black lines, drawn much larger than the tree. Nothing else is in the "
 "frame."),

(37, True, "",
 "A flat warm cream background split down the middle by a thin vertical black line. On the left half, a "
 "cream courtroom gavel lying flat on its side and unused, with a thin red X drawn over it whose two red "
 "lines are BROKEN with clear gaps wherever they would cross the gavel, so it stays fully readable. On the "
 "right half, a tiny cream Christmas tree drawn as a plain triangle with a small star on top, and beside "
 "it a plain black DASHED OUTLINE of a figure with nothing at all inside it. That dashed outline is the "
 "only figure-shape in the drawing."),

(39, False, "",
 "On a flat pale blue background, a horizontal black timeline runs across the middle carrying a band of "
 "exactly six equal squares filled solid CORAL RED. Count them carefully: six red squares, not five and "
 "not seven. One large black question mark is drawn above the band and a second large black question mark "
 "is drawn below it."),

(40, False, "",
 "A single large cream card bearing one simple black line-drawn lightbulb sits in the centre of a flat "
 "plum background. Nothing else is in the frame."),

(41, True, "",
 "On a flat warm ochre background, three plain cream rectangular panels with black outlines are drawn side "
 "by side. In the left panel, one small figure in a CORAL RED jacket, a young man with short flat solid "
 "black hair, stands upright. In the middle panel, in exactly the same position, there is a plain black "
 "DASHED OUTLINE of a figure with nothing at all inside it. In the right panel, the coral red figure "
 "stands again in exactly the same position as in the left panel. He is the only coral red thing in the "
 "frame."),

(42, False, "",
 "A flat olive green background. On the left, a cream balance scale drawn as a simple triangle with a "
 "horizontal beam and two hanging pans, with a thin red X over it whose two red lines are BROKEN with "
 "clear gaps wherever they would cross the scale, so it stays fully readable. On the right, a cream "
 "calendar page drawn as a plain grid of small squares with black outlines and no X on it. A thin black "
 "arrow points from the scale to the calendar."),

(44, False, "",
 "On a flat cream background, exactly three plain CHARCOAL GRAPHITE GREY rectangular cards hang in a row, "
 "each filled with even, perfectly regular ruled black lines. Count them carefully: three grey cards, not "
 "two and not four. They are drawn identically to one another."),

(45, False, "",
 "A single large cream calendar page fills the middle of a flat deep indigo background, drawn as a grid of "
 "small squares with black outlines. One square near the lower right is filled solid CORAL RED and has a "
 "thick black ring drawn around it. A small black anchor shape hangs just below that square, tethered to "
 "it by a short black line."),

(47, False, "18",
 "On a flat warm ochre background, a long horizontal black line runs across the frame with a small solid "
 "black dot at its far left end and a large cream circle at its far right end. Inside the circle is the "
 "numeral 18 in plain handwritten black. Nothing else is in the frame."),

(49, False, "",
 "On a flat plum background, a wide cream dome-shaped arena building with a curved roof sits in the middle "
 "of the frame. In front of it stand exactly three small cream tickets in a row. Count them carefully: "
 "three tickets, not two and not four."),

(50, False, "",
 "On a flat pale blue background, a cream square album sleeve stands in the centre of the frame with a "
 "simple black cloud and a few short black rain lines drawn on its front. Above it float three small cream "
 "clouds."),

(51, True, "",
 "On a flat warm cream background, four figures stand in a row facing forward: exactly one figure in a "
 "CORAL RED jacket and exactly three figures in MUTED TEAL jackets. Count them carefully: one coral red "
 "figure and three teal figures, four figures in total, not three and not five. Every figure is a young "
 "man with short flat solid black hair. He is the only coral red thing in the frame."),

(53, True, "",
 "On a flat olive green background, a large cream calendar page with a grid of small squares sits on the "
 "left with one square ringed thickly in black. On the right stand four figures in a row: exactly one "
 "figure in a CORAL RED jacket and exactly three figures in MUTED TEAL jackets. Count them carefully: four "
 "figures in total, one coral red and three teal, not two teal and not four teal. A thick black arrow "
 "points from the ringed calendar square to the group. Every figure is a young man with short flat solid "
 "black hair."),

(54, False, "",
 "A large cream folder lies CLOSED in the middle of a flat deep indigo background, drawn as a plain "
 "rectangle with a visible flap. A thick jagged black crack line runs across the closed folder from one "
 "edge to the other."),

(56, False, "",
 "A large cream calendar page fills a flat warm ochre background, drawn as a grid of small squares with "
 "black outlines. Exactly two separate squares in the middle of the grid are each filled solid CORAL RED "
 "and ringed thickly in black. Count them carefully: exactly two red ringed squares, not one and not "
 "three."),

(58, False, "",
 "A flat pale blue background with a long horizontal black timeline across the middle. At the far left of "
 "the line sits a small CHARCOAL GRAPHITE GREY card filled with even regular ruled black lines. Well to "
 "the right of it sit exactly two small solid CORAL RED squares. Count them carefully: two red squares, "
 "not one and not three. A thin black arrow along the line points from the grey card rightward to the two "
 "red squares."),

(59, False, "",
 "A flat cream background carrying a horizontal band of exactly six equal squares in a row, all outlined "
 "in black and all left unfilled and empty. Count them carefully: six squares, not five and not seven. One "
 "thin black arrow points down at the third square from the left, and a second thin black arrow points "
 "down at the fifth square from the left."),

(60, False, "",
 "On a flat plum background, a large cream padlock hangs alone in the middle of the frame, drawn with its "
 "shackle clearly swung wide open and unhooked. Nothing else is in the frame."),

(62, False, "",
 "On a flat warm ochre background, a cream calendar page is drawn entirely with DOTTED BROKEN OUTLINES so "
 "it looks faint and not really there, including the grid of small squares inside it. Nothing else is in "
 "the frame."),

(64, True, "",
 "On a flat pale blue background, one figure in a GRASS GREEN jacket stands alone in the middle of the "
 "frame. THIS FIGURE IS A YOUNG WOMAN with flat solid black hair falling straight to her shoulders. In "
 "front of her sits a small cream table with one simple bowl on it, and a tiny cream camera on a short "
 "tripod is pointed at her. She is the only figure in the frame and the only grass green thing in it."),

(65, False, "",
 "On a flat warm cream background, a horizontal band of exactly six equal squares in a row, all filled "
 "solid GRASS GREEN with black outlines. Count them carefully: six green squares, not five and not seven. "
 "A small solid black dot sits just to the left of the first square and another small solid black dot sits "
 "just to the right of the last square."),

(67, False, "",
 "Two horizontal bars sit one directly above the other on a flat deep indigo background, each made of "
 "exactly six equal squares with black outlines. Count them carefully: six squares in the top bar and six "
 "in the bottom bar. The top bar is filled solid CORAL RED and the bottom bar is filled solid GRASS GREEN. "
 "The two bars are exactly the same length and their left ends and right ends line up precisely. A thin "
 "black double-headed arrow runs vertically between them."),

(68, False, "",
 "On a flat olive green background, exactly five small cream cards are laid out in a row and every single "
 "one of the five is completely blank and empty inside. Count them carefully: five blank cards, not four "
 "and not six. Each card has a thin red X drawn over it whose two red lines are BROKEN, interrupted with "
 "clear gaps wherever they would cross a card outline, so every card stays clearly readable as an empty "
 "card."),

(73, True, "",
 "On a flat warm cream background, two horizontal bars sit one directly above the other, each made of "
 "exactly six equal squares with black outlines. Count them carefully: six squares in each bar. The top "
 "bar is filled solid CORAL RED, and standing just to its left is one small figure in a CORAL RED jacket, "
 "a young man with short flat solid black hair. The bottom bar is filled solid GRASS GREEN, and standing "
 "just to its left is one small figure in a GRASS GREEN jacket, A YOUNG WOMAN with flat solid black hair "
 "falling straight to her shoulders. The two bars are exactly the same length. There are exactly two "
 "figures in the frame and no others."),

(74, False, "",
 "On a flat plum background, a plain cream price tag hangs alone in the middle of the frame, drawn as a "
 "rectangle with one angled corner and a small hole with a short black string. Printed on the tag is a "
 "horizontal row of exactly six small solid black squares. Count them carefully: six black squares, not "
 "five and not seven."),

(76, True, "",
 "On a flat pale blue background, a cream shop counter runs across the lower middle of the frame with "
 "nobody at all behind it — the space behind the counter is completely empty. In front of the counter "
 "stands one figure in a CORAL RED jacket, a young man with short flat solid black hair, laying a small "
 "cream price tag down on the counter with a plain straight sleeve-arm ending in a tiny white mitten hand. "
 "He is the only figure and the only coral red thing in the frame."),

(77, False, "",
 "A flat warm cream background split down the middle by a thin vertical black line. On the left half, a "
 "plain thick horizontal black line drawn like a ceiling, with a thin red X over it whose two red lines "
 "are BROKEN with clear gaps wherever they would cross the black line, so it stays fully readable. On the "
 "right half, a cream price tag carrying a row of exactly six small solid black squares. Count them "
 "carefully: six black squares, not five and not seven."),

(79, False, "",
 "A large cream calendar page fills a flat deep indigo background, drawn as a grid of small squares with "
 "black outlines. One large thin red X is drawn over the whole calendar; its two red lines are BROKEN, "
 "interrupted with clear gaps wherever they would cross the calendar's black grid lines, so the grid stays "
 "completely readable."),

(80, False, "",
 "A large cream calendar page sits on the left of a flat warm ochre background, drawn as a grid of small "
 "squares with black outlines. From it a single thick black arrow curves rightward and points at a small "
 "cream stage carrying a warm yellow circle of light. Nothing else is in the frame."),

(81, False, "",
 "On a flat olive green background, three cream objects sit in a row, each with a thin red X drawn over it "
 "whose two red lines are BROKEN with clear gaps wherever they would cross what is underneath, so "
 "everything stays fully readable. On the left, a microphone on a short stand. In the middle, two small "
 "empty chairs facing each other. On the right, a plain white speech bubble filled with uneven wavy "
 "hand-drawn black lines."),

(83, True, "",
 "On a flat pale blue background, one figure in a CORAL RED jacket, a young man with short flat solid "
 "black hair, stands smiling on the right beside a large cream weather board. Drawn on the board are a "
 "simple black sun with short straight rays, a small black cloud, and a few short black rain lines. His "
 "plain straight sleeve-arm ends in a tiny rounded white mitten hand touching the edge of the board, with "
 "no fingers and no thumbs anywhere. He is the only figure and the only coral red thing in the frame."),

(84, False, "",
 "On a flat warm cream background, a wide upward-curving arc rising from the lower left to the upper right "
 "is drawn entirely with DOTTED BROKEN OUTLINES so it looks faint and not really there. Nothing else is in "
 "the frame."),

(85, True, "",
 "On a flat plum background, a large cream machine is drawn as a plain rectangular box with three simple "
 "black cogwheels on its front and a short chute on its right side. One figure in a CORAL RED jacket, a "
 "young man with short flat solid black hair, is emerging upright from the chute, drawn whole and standing "
 "normally. The machine is cream, not grey. He is the only figure and the only coral red thing in the "
 "frame."),

(86, False, "",
 "A large cream calendar page sits alone in the centre of a flat deep indigo background, drawn as a grid "
 "of small squares with black outlines and drawn noticeably large in the frame. One short thick black "
 "arrow points up at it from below."),

(87, False, "",
 "On a flat warm ochre background, a horizontal band of exactly six equal squares filled solid CORAL RED "
 "sits across the middle of the frame. Count them carefully: six red squares, not five and not seven. "
 "Strung above the band is a line of simple triangular cream and blue bunting flags, and a few small black "
 "confetti marks fall around it."),

(88, False, "18",
 "On a flat pale blue background, a large cream circle containing the numeral 18 in plain handwritten "
 "black sits in the middle of the frame. Beneath the circle a short thick black line is drawn like a "
 "plinth supporting it."),

(89, False, "18",
 "On a flat olive green background, a large cream circle containing the numeral 18 in plain handwritten "
 "black sits in the middle, resting on a short thick black plinth. To its left a small CHARCOAL GRAPHITE "
 "GREY card filled with even regular ruled black lines lies flat on the ground, clearly not touching the "
 "circle and clearly not holding it up."),

(90, False, "18",
 "On a flat warm cream background, a large cream circle containing the numeral 18 in plain handwritten "
 "black sits on the right. On the left, a horizontal band of exactly six equal squares filled solid CORAL "
 "RED ends precisely where the circle begins, its last square just touching the circle's edge. Count them "
 "carefully: six red squares, not five and not seven."),

(92, False, "18",
 "On a flat deep indigo background, a large cream circle containing the numeral 18 in plain handwritten "
 "black sits on the right. On the left stands a tall CHARCOAL GRAPHITE GREY office building with rows of "
 "small even square windows. From the building a thick black arrow curves across and points directly at "
 "the circle."),

(94, True, "",
 "On a flat plum background, a crowd of eight small figures in varied ordinary colours stands along the "
 "lower edge of the frame with their backs to the viewer, all facing a large cream weather board above "
 "them. Drawn on the board are a simple black sun with short straight rays and a small black cloud."),

(95, True, "",
 "On a flat pale blue background, one figure in a CORAL RED jacket, a young man with short flat solid "
 "black hair, stands alone beside a large cream weather board bearing a simple black sun with short "
 "straight rays. His plain straight sleeve-arm ends in a tiny rounded white mitten hand touching the "
 "board, with no fingers and no thumbs. The rest of the frame is completely empty. He is the only figure "
 "and the only coral red thing in it."),

(96, False, "",
 "A flat warm cream background split down the middle by a thin vertical black line. On the left half, a "
 "horizontal band of exactly six equal squares filled solid CORAL RED. On the right half, exactly three "
 "cream tickets, each with a thin red X over it whose two red lines are BROKEN with clear gaps wherever "
 "they would cross a ticket outline. Count carefully: six red squares on the left and three tickets on "
 "the right."),

(99, False, "",
 "On a flat olive green background, exactly ten small cream tickets are laid out in two rows of five on "
 "the left, and exactly three small cream television sets stand in a row on the right. Count them "
 "carefully: ten tickets on the left and three televisions on the right. Every one of the ten tickets and "
 "every one of the three televisions carries a thin red X, and the two red lines of each X are BROKEN with "
 "clear gaps wherever they would cross what is underneath, so every object stays fully readable."),

(101, False, "",
 "On a flat deep indigo background, a cream rubbish bin stands on the right with a few small cream tickets "
 "clearly inside it. On the left, a cream pause symbol drawn as two short thick vertical black bars has a "
 "thin red X over it whose two red lines are BROKEN with clear gaps wherever they would cross the bars, so "
 "the pause symbol stays fully readable."),

(102, False, "",
 "A large cream folder lies OPEN and flat in the middle of a flat warm ochre background, drawn as two open "
 "rectangular halves with a crease down the middle and a few short even black ruled lines inside. It is "
 "clearly open and clearly not closed."),

(104, False, "",
 "On a flat pale blue background, a single large cream newspaper sheet fills the middle of the frame, "
 "drawn as a plain rectangle with a thick solid black horizontal bar across the top standing in for a "
 "headline and several short uneven black lines below it standing in for text. Beside it on the right "
 "sits one small cream ticket."),

(105, True, "",
 "On a flat plum background, a cream table stands in the middle with a single simple cream chair on the "
 "far side of it and a small CHARCOAL GRAPHITE GREY card filled with even regular ruled black lines lying "
 "on the tabletop. One figure in a CORAL RED jacket, a young man with short flat solid black hair, sits at "
 "the near side of the table. He is the only figure and the only coral red thing in the frame."),

(106, False, "",
 "On a flat warm cream background, a plain white doctor's coat with a small blank badge on its chest hangs "
 "empty on a cream coat stand on the left, with no person inside it. On the right, one large black "
 "question mark. A thin black line joins the coat to the question mark."),

(107, False, "",
 "On a flat olive green background, exactly three plain cream cards sit in a row and every one of the "
 "three is completely blank and empty, with nothing written or drawn on any of them. Count them carefully: "
 "three blank cards, not two and not four."),

(110, True, "",
 "On a flat pale blue background, a cream table stands in the middle with a simple cream chair on the far "
 "side and a small CHARCOAL GRAPHITE GREY card filled with even regular ruled black lines lying on the "
 "tabletop. At the near side sits one figure in a MUTED TEAL jacket, a young man with short flat solid "
 "black hair. He is the only figure in the frame, and no coral red appears anywhere in it."),

(112, True, "",
 "On a flat warm ochre background, one figure in a MUTED TEAL jacket, a young man with short flat solid "
 "black hair, stands on the left facing right. Above and to the right of him floats one plain white speech "
 "bubble filled with uneven wavy hand-drawn black lines. He is the only figure in the frame, and no coral "
 "red appears anywhere in it."),

(113, True, "",
 "A flat cream background split down the middle by a thin vertical black line. On the left half, one "
 "figure in a MUTED TEAL jacket, a young man with short flat solid black hair, stands upright and normally "
 "with nothing drawn over him. On the right half, a horizontal band of exactly six equal squares filled "
 "solid CORAL RED. Count them carefully: six red squares, not five and not seven. There is no figure at "
 "all on the right half."),

(114, False, "",
 "On a flat plum background, two plain cream cards stand side by side separated by a wide clear gap. The "
 "card on the left carries a few short EVEN RULED black lines; the card on the right carries a few short "
 "UNEVEN WAVY hand-drawn black lines. The two cards are visibly different from one another and nothing "
 "connects them."),

(115, False, "",
 "On a flat deep indigo background, a long horizontal black timeline runs across the frame. On the left "
 "sits a horizontal band of exactly six equal squares filled solid CORAL RED. Count them carefully: six "
 "red squares, not five and not seven. Further right along the line sits a small cream table with a simple "
 "cream chair beside it. A thin black arrow along the line points from the band rightward to the table."),

(117, True, "",
 "On a flat warm ochre background, four figures stand in a row on a small cream stage: exactly one figure "
 "in a CORAL RED jacket and exactly three figures in MUTED TEAL jackets. Count them carefully: one coral "
 "red figure and three teal figures, four in total, not three and not five. Every figure is a young man "
 "with short flat solid black hair. Beside the stage on the right lies a large cream folder drawn OPEN, "
 "with a crease down the middle and a few short even black ruled lines inside it. He is the only coral red "
 "thing in the frame."),

(118, True, "",
 "On a flat pale blue background, a crowd of eight small figures in varied ordinary colours stands across "
 "the middle of the frame, divided by a clear vertical gap down the centre: four figures on the left all "
 "facing left, and four figures on the right all facing right. Count them carefully: four figures on each "
 "side, eight in total."),

(120, True, "",
 "A flat warm cream background split down the middle by a thin vertical black line. On the left half, "
 "exactly three small figures in varied ordinary colours stand with plain straight sleeve-arms raised in "
 "welcome, each ending in a tiny white mitten hand. On the right half, exactly three small figures in "
 "varied ordinary colours stand with their backs turned away. Count carefully: three figures on each side, "
 "six in total. Above the right-hand group hangs a small cream television set with a blank empty screen."),

(122, False, "SOLD OUT",
 "On a flat plum background, a wide cream dome-shaped arena with a curved roof sits on the left with a "
 "small cream sign in front of it reading SOLD OUT. On the right, a simple black bar chart of exactly "
 "three rising bars drawn on a cream card. Count them carefully: three bars, not two and not four."),

(124, False, "",
 "On a flat olive green background, one large black question mark stands firmly in the middle of the "
 "frame, drawn solid and completely unchanged. Around it several small cream newspaper sheets drift away "
 "toward the edges of the frame, each a plain rectangle with short uneven black lines for text."),

(126, False, "",
 "A flat warm cream background split down the middle by a thin vertical black line. On each half sits a "
 "cream balance scale drawn as a simple triangle with a horizontal beam and two hanging pans, and the two "
 "scales are drawn identically to each other. Above each scale hangs a small cream card that is completely "
 "blank and empty. Count carefully: exactly two scales, one on each side."),

(129, False, "",
 "On a flat deep indigo background, a cream price tag hangs on the left carrying a horizontal row of "
 "exactly six small solid black squares. Count them carefully: six black squares, not five and not seven. "
 "On the right, a cream calendar page drawn entirely with DOTTED BROKEN OUTLINES so it looks faint and not "
 "really there. A thin black arrow points from the price tag to the faint calendar."),

(131, False, "18",
 "On a flat pale blue background, a large cream circle containing the numeral 18 in plain handwritten "
 "black stands on a short thick black plinth in the middle of the frame. A horizontal band of exactly six "
 "equal squares filled solid CORAL RED lies to the left of the plinth, and the band's right-hand end comes "
 "to rest just touching the plinth. THE WHOLE BAND SITS FULLY INSIDE THE FRAME: its left-hand end stops "
 "well short of the left edge with a clear wide margin of background beyond it, and the band must never "
 "touch or run off the left edge of the picture. Count them carefully: six red squares, not five and not "
 "seven, and every one of the six is complete and fully visible."),

(132, False, "",
 "On a flat warm ochre background, a large cream calendar page sits in the middle drawn as a grid of small "
 "squares, with a thin red X over it whose two red lines are BROKEN with clear gaps wherever they would "
 "cross the black grid lines, so the grid stays fully readable. Above the calendar floats one large black "
 "question mark."),

(133, False, "",
 "A flat warm cream background split down the middle by a thin vertical black line. On the left half, a "
 "cream courtroom gavel lying flat on its side beneath a small CHARCOAL GRAPHITE GREY card filled with "
 "even regular ruled black lines. On the right half, exactly the same gavel lying flat on its side in "
 "exactly the same position, but with a line of simple triangular cream and blue bunting flags strung "
 "above it and a few small black confetti marks falling around it. The two gavels are drawn identically."),
]

# ---------------------------------------------------------------- assemble
lines = open(os.path.join(PROJ, "02-transcript-timed.txt")).read().splitlines()
ts = {}
for i, ln in enumerate(lines, 1):
    m = re.match(r'\[(\d+):([\d.]+)\]', ln)
    ts[i] = (int(m.group(1)), float(m.group(2)))

out, nopeople = [], []
for n, (ln, people, wl, body) in enumerate(S, 1):
    mm, ss = ts[ln]
    text = " ".join((body + " " + (FIG + RESERVED if people else "") + COLOUR + TIDY + words(wl)).split())
    out.append((n, mm, ss, text))
    if not people:
        nopeople.append(str(n))

hdr = f"""# Scene doc — Key Was Gone Six Months. So Was Someone With No Album To Come Back To.

**Style:** [Style 3](../../styles/style-3.md) — full-colour storybook
**Palette:** Full warm picture-book range. Reserved, one colour per role: **Key** warm **coral red**; **the YouTuber caught in the same scandal** **grass green**; **the other three members** **muted teal**; **the company** **charcoal graphite grey**.
**Runtime:** 10:05.1 (605.1s) · **{len(out)} scenes** · average hold {605.1/len(out):.1f}s

Numbering runs 1–{len(out)} with no inserted frames. Filenames are `NN_m-ss.png`.

Paste the anti-document preamble and the STYLE BLOCK ahead of every scene.

**There is no `cast.json` for this project, deliberately.** Every motif is written
out in full in every scene that uses it. The repetition is what holds the style;
a shorthand the builder expands is what lets it drift.

---

## THE TWO BRANDED SPANS HAVE NO SCENES

| Span | Narration |
|---|---|
| **0:13.79 – 0:20.62** | "Welcome to Kpop All Day, where we go beyond what happened…" |
| **9:53.64 – end** | "Thanks for watching Kpop All Day. Please support the channel…" |

Scene 2 (0:08) holds through the intro span and cuts at 0:20.62 to scene 3.
Scene {len(out)} (9:47) is the last frame and holds to 9:53.64.

---

## CAST AND MOTIFS — the wording below is what every scene repeats verbatim

**RESERVED COLOURS.** These carry the argument and no other figure may wear them:

| Role | Colour | Notes |
|---|---|---|
| **Key** | **coral red** | the only coral red figure in the video |
| **The YouTuber in the same scandal** | **grass green** | the only grass green figure; **the only woman** |
| **The other three members** | **muted teal** | exactly three, never individuated |
| **The company** | **charcoal graphite grey** | buildings and notices only, never a jacket |

**THE SIX-SQUARE BAR — the spine of the whole video.** A horizontal band of
**exactly six equal squares** in a row. It is the six-month tariff. It appears
filled coral red for Key and filled grass green for the YouTuber, and the two
bars are **always drawn exactly the same length with their ends aligned** —
that identity is the argument, so it must never be drawn approximately.

**THE OPEN FOLDER — the second spine.** The investigation. Drawn as a cream
folder lying **open**, never closed, in every scene it appears — including the
last time we see it, beside a stage. It closes exactly once, in scene 40, and
that frame is the *false* ending the script then knocks down: the folder is
closed and **cracked across**.

**THE WHITE COAT.** An empty white doctor's coat on a stand with a **blank
badge** and **nobody inside it**. It stands in for the unlicensed practitioner
throughout — she is never drawn as a person. She is a private individual under
active investigation and drawing her would be both unfair and unnecessary: the
point the script makes is about a credential that was not there, and an empty
coat with an empty badge says exactly that.

**THE DASHED EMPTY OUTLINE.** Where Key has been taken out, a **plain black
dashed outline of a figure** stands in his place, exactly figure-sized, with
nothing inside. Never faded, never shrinking.

**TWO KINDS OF STATEMENT.** The distinction the script turns on:

| Object | Drawing | Whose voice |
|---|---|---|
| **The notice** | a **charcoal graphite grey** card filled with **even ruled black lines**, perfectly regular | the company |
| **The message** | a **plain white** speech bubble filled with **uneven wavy hand-drawn black lines** | a person's own words |

**ON THE THIRD MEMBER WHO WAS QUESTIONED.** Scenes 76–78 cover the beat where
police also questioned another member of the group. He is drawn as **one of the
muted teal figures**, with no name label and nothing that marks him out as an
individual, and those frames carry **no coral red at all**. The script is
careful that his situation may differ on the facts; the frames are careful the
same way. Scene 78 is the load-bearing one — a teal figure standing untouched
beside a six-square coral bar — and it must not editorialise beyond that.

---

## NOTES

Scenes {', '.join(nopeople)} have no people.

---

## SCENES

"""

body_md = "\n\n".join(f"**{n}. ({mm}:{int(ss):02d})**\n{t}" for n, mm, ss, t in out)
open(os.path.join(PROJ, "03-scenes.md"), "w").write(hdr + body_md + "\n\n---\n")
print(f"{len(out)} scenes, {len(nopeople)} people-free, {len(out)-len(nopeople)} with people")
print("avg hold %.1fs" % (605.1/len(out)))
