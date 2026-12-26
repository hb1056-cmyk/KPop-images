#!/usr/bin/env python3
"""The 93 scenes for bts-exo-doors.

Beats 9, 57 and 96 are the branded intro, the mid-roll call to action and the
sign-off. They keep their place in the cut list so every later timestamp
stays true, but they get NO scene - they belong to the editor. BRANDED below
is asserted against 03-chunks.json at build time, in both directions.

MODES
  res          a named group appears      -> RES()
  nocast       figures, but no group named -> NOCAST()
  noobj        no figures at all           -> NOOBJ(present)

`present`, the subset of {'torii','moongate','btsdoor'} actually drawn, is
NOT hand-tracked per scene - that was tried first and produced real bugs
(scenes marked as drawing a gate that a later edit removed, and vice versa).
It is derived from the body text itself, the same way the ground is: see
gates_in() below, the mirror of drawn_colours().

THE GROUND IS NOT HAND-PICKED either, same as every prior project: compose()
reads which reserved and pinned colours a scene's prose actually names and
takes the first ground in that scene's own rotation that does not clash.

TEXT_LABELS is the new table (see clauses.LABEL/WORDS and 03-scenes.md's
"Text to render" section): editor feedback on newjeans-optional-floor was
that the frames read as "just shapes". A beat listed here drops NOWORDS and
renders its named strings instead, verbatim, on the named carrier. A beat NOT
listed here keeps NOWORDS unchanged - forcing text onto an abstract beat
would be the same mistake in reverse.
"""
import clauses as C

BRANDED = [9, 57, 96]

TEXT_LABELS = {
    1:  [("left half of the bet-board scoreboard", "EXO"),
         ("right half of the bet-board scoreboard", "BTS"),
         ("small plaque standing on the ground beneath the scoreboard", "2013")],
    4:  [("sign hanging beside the small building's doorway", "CLOSING SOON")],
    6:  [("first door's small plaque", "TALENT"),
         ("second door's small plaque", "FANS")],
    10: [("marquee above the Tokyo Dome entrance", "MARCH 2015")],
    12: [("tag tied to the stacked suitcases", "2011")],
    21: [("left half of the moon-gate's low wall", "EXO-K"),
         ("right half of the moon-gate's low wall", "EXO-M")],
    24: [("small chart board beside the record shelf", "129")],
    25: [("marker at the top of the tallest bar", "129")],
    26: [("left half of the bet-board scoreboard", "EXO"),
         ("right half of the bet-board scoreboard", "BTS"),
         ("small plaque standing on the ground beneath the scoreboard", "2014")],
    29: [("stamp across the papers the three departing figures carry", "FILED")],
    32: [("label fixed to the radar-dish icon", "THAAD")],
    33: [("sign stretched across the moon-gate's circular opening", "CLOSED")],
    34: [("tag hanging from the lock", "LOCKED")],
    37: [("stamp across the stack of bill papers", "OVERDUE")],
    38: [("sign above the small dorm building's doorway", "DORM")],
    40: [("first crossed-out door's small plaque", "JAPAN"),
         ("second crossed-out door's small plaque", "CHINA"),
         ("third crossed-out door's small plaque", "PLATFORMS")],
    44: [("laptop's screen", "BANGTAN TV")],
    46: [("word scrawled on the chalkboard", "EXAMS")],
    48: [("laptop's screen", "BANGTAN TV")],
    58: [("small plaque at the beam's far end", "2016")],
    59: [("chart board", "WINGS #26")],
    60: [("left-hand chart marker", "129"), ("right-hand chart marker", "26")],
    61: [("marker at the ladder's top rung", "100+")],
    62: [("engraving on the trophy's cup", "TOP SOCIAL ARTIST"),
         ("small date plaque beside the trophy", "2017")],
    63: [("name plate fixed to the tally board", "JUSTIN BIEBER")],
    64: [("same name plate on the tally board, now swapped", "BTS")],
    65: [("engraving on the trophy's cup", "TOP SOCIAL ARTIST")],
    67: [("sign on the established company building", "JYP")],
    68: [("small tag on the single banner", "JP SINGLE")],
    69: [("engraving on the trophy's cup", "TOP SOCIAL ARTIST"),
         ("label on the ballot box", "FAN VOTE")],
    76: [("chart board", "#1"), ("plaque on the podium", "UN"),
         ("label beneath the stadium outline", "WEMBLEY")],
    77: [("base of the left trophy", "DYNAMITE"),
         ("base of the right trophy", "BUTTER"),
         ("tally marker beneath both trophies", "10 WEEKS")],
    79: [("album sleeve", "ARIRANG"),
         ("number plaque beside the album sleeve", "641,000"),
         ("small date plaque", "2026")],
    80: [("label on the breakdown bar's larger segment", "532,000 SALES"),
         ("small comparison marker", "ONE DIRECTION 2013")],
    81: [("counter beside the play-icon", "18.4M"),
         ("label on the smaller trophy", "GRAMMYS")],
    82: [("ticking total above the tour map", "$465.8M"),
         ("label on the rival tour banner", "COWBOY CARTER")],
    85: [("tag hanging from the lock", "LOCKED")],
    87: [("left half of the bet-board scoreboard", "EXO"),
         ("right half of the bet-board scoreboard", "BTS"),
         ("small plaque standing on the ground beneath the scoreboard", "2013")],
    92: [("small plaque beneath the torii gate", "JAPAN"),
         ("small plaque beneath the moon-gate", "CHINA")],
}

# EXO_GROUP() is reserved for beats whose point is "a large pre-2014 group",
# not a specific number (twelve is not an achievable exact count).
GROUP_OK = {3, 23, 24}

# A scene is (n, mode, body).
S_RAW = [

# ---- the bet ---------------------------------------------------------------
(1, 'noobj',
 f"Centred on the ground line stands {C.SCOREBOARD}, drawn large, its left "
 "half tilted slightly lower than its right half as though weighted down. A "
 "small plaque stands on the ground just beneath it. Nothing else is in the "
 "frame."),

(2, 'noobj',
 f"Centred on the ground line stands {C.SCOREBOARD}, tilted with its left "
 "half lower. From off-frame on the left, one single thick BLACK arrow with "
 "a simple triangular head points directly at the lowered left half."),

(3, 'res',
 f"On the left is {C.EXO_GROUP(', standing in a tight cluster')}, with "
 "a tall stack of plain WHITE rectangular album sleeves beside them, "
 "stacked taller than the figures. On the right stand "
 f"{C.SHINEE(' standing in a tight cluster')}, with one small flat PALE "
 "SAGE triangular banner on a short pole beside them, drawn with wobbly "
 "black outlines and no markings."),

(4, 'res',
 f"{C.BTS(' standing together, drawn plainly')} stand on the ground line "
 f"beside {C.BIGHIT}, drawn small and dim. A sign hangs beside the "
 "building's doorway."),

(5, 'noobj',
 f"Centred on the ground line stands {C.SCOREBOARD}, tilted exactly as "
 "before. Above it floats one single soft WHITE wavering halo shape, drawn "
 "as a loose wobbly ring with nothing inside it, suggesting uncertainty "
 "without any mark or symbol."),

(6, 'noobj',
 "Three plain flat rectangular doorway shapes stand side by side on the "
 "ground line, evenly spaced, each a simple BLACK-outlined opening with "
 "nothing visible through it. The first has a small plaque; the second has "
 "a small plaque; the third has empty space where a plaque would go and no "
 "plaque at all, and is drawn with a soft glow inside its opening that the "
 "other two lack."),

(7, 'noobj',
 f"Centred on the ground line is {C.GLOBE}, drawn large, with one single "
 "thin BLACK looping line drawn across it from side to side like a tour "
 "route, passing near many points along the loop. One small patch along "
 "the loop's path is shaded a flat darker grey instead of being touched by "
 "the line, standing out as skipped."),

(8, 'noobj',
 "Centred on the ground line stands one single tall plain WHITE rectangular "
 "doorway shape with wobbly black outlines, its door leaf shown shut, with "
 "one thin warm-toned sliver of light drawn along the bottom edge where the "
 "door meets the ground."),

# beat 9: branded, no scene

# ---- SHINee's door ----------------------------------------------------------
(10, 'noobj',
 f"Centred on the ground line stands {C.SMTOWER}, drawn tall, with a "
 "marquee sign fixed above its doorway. The sky behind it is drawn plain "
 "and dark."),

(11, 'res',
 f"{C.SHINEE(' standing in a row, performing with arms raised')} stand on a "
 "low flat stage shape drawn beneath them. Behind them, filling the rest of "
 f"the frame, is {C.CROWD(' standing in several packed rows facing the stage')}."),

(12, 'res',
 f"{C.SHINEE(' standing together beside a stack of plain WHITE suitcase shapes')} "
 f"stand on the ground line in front of {C.TORII}, drawn small behind "
 f"them. A tag is tied to the suitcases."),

(13, 'noobj',
 f"Centred on the ground line is {C.GLOBE}, drawn as a simple map shape, "
 "with several small flat BLACK dot markers connected one to the next by "
 "thin straight BLACK lines, tracing a path from marker to marker across "
 "it."),

(14, 'noobj',
 f"Centred on the ground line is {C.GLOBE}. One single small patch on it "
 "glows a brighter warm tone than the rest of its flat surface, standing "
 "out clearly against the plain remainder of the shape."),

(15, 'noobj',
 f"Centred on the ground line stands {C.TORII}, drawn being built: its two "
 "posts stand complete but its upper crossbar is only half in place, with a "
 "plain flat BLACK musical-note shape resting against one post. Beside it "
 "stands one single flat WARM CHOCOLATE bus shape, drawn as a plain "
 "rounded rectangle on two small circles, with wobbly black outlines."),

(16, 'noobj',
 f"On the left is a short stack of plain WHITE round coin-shaped discs. On "
 f"the right stands {C.TORII}, drawn with its base resting at ground level. "
 "One single thin BLACK line of small dots runs from the coin stack toward "
 "the base of the gate, like money trickling toward it."),

(17, 'nocast',
 f"Centred on the ground line stands {C.TORII}. In front of it, between "
 "the viewer and the gate, stand three small flat silhouette shapes in "
 "plain solid BLACK, each a simple rounded-figure outline with no "
 "features, evenly spaced and facing the gate as though already standing "
 "there."),

(18, 'res',
 f"{C.SHINEE(' standing together, facing forward, mid-stride')} are shown "
 f"stepping fully through {C.TORII}, drawn so the gate's two posts frame "
 "them cleanly on either side with open space beyond."),

(19, 'noobj',
 f"Centred on the ground line stands {C.TORII}, shown from the side so "
 "its two posts and its circular opening-space are visible in profile. "
 "Through the gap between the posts, filling the space beyond, is one "
 "single flat PALE SAGE rectangle shape standing for the room beyond, with "
 "no further doorway or opening drawn inside it."),

(20, 'noobj',
 f"Centred on the ground line stands {C.SMTOWER}, drawn tall, casting one "
 "single flat solid BLACK shadow shape stretching away from it toward a "
 "second, much larger version of itself being built in the distance, "
 "shown smaller with scaffolding lines around its outline."),

# ---- EXO's door --------------------------------------------------------------
(21, 'res',
 f"Centred on the ground line stands {C.MOONGATE}, split down the middle "
 f"by its own straight BLACK dividing line. On the left half stand "
 f"exactly six figures in {C.RESERVED[1][0]} jackets, quiet neutral "
 "trousers and shoes, same plain heads as every other figure. On the right "
 "half stand the remaining six figures in the same jackets, trousers and "
 "shoes, same plain heads. Twelve figures in total, six per half, and not "
 "one of them is labelled with a name."),

(22, 'res',
 f"On the right half of {C.MOONGATE} stand six figures in "
 f"{C.RESERVED[1][0]} jackets, quiet neutral trousers and shoes, same "
 "plain heads as every other figure, performing with arms raised. Two "
 "small flat WHITE banner shapes on short poles stand among them, drawn "
 "plain with wobbly black outlines and no markings."),

(23, 'res',
 f"{C.EXO_GROUP(', standing in a tight cluster')} stand beside a stack "
 "of plain WHITE rectangular album sleeves, stacked taller than the "
 "figures themselves."),

(24, 'res',
 f"On the left stands one single flat WARM CHOCOLATE record-store shelf "
 "shape, drawn as a plain tall rectangle divided by several straight "
 "horizontal shelf lines, with one plain WHITE square album sleeve sitting "
 "at the very top shelf. Beside it stands a small chart board with a "
 f"single marker near its top. {C.EXO_GROUP(', standing to the right of the shelf, small in scale')}."),

(25, 'noobj',
 f"Centred on the ground line is {C.CHARTBOARD}, drawn with its tallest "
 "bar clearly higher than the others, with a marker sitting at the very "
 "top of that tallest bar."),

(26, 'noobj',
 f"Centred on the ground line stands {C.SCOREBOARD}, now tilted even "
 "further toward its left half than before. A small plaque stands on the "
 "ground just beneath it. Nothing else is in the frame."),

(27, 'noobj',
 f"Centred on the ground line stands {C.MOONGATE}, drawn whole, with one "
 "single thin jagged BLACK crack line running down its middle from top to "
 "bottom."),

(28, 'noobj',
 f"Centred on the ground line stands {C.MOONGATE}. The jagged crack from "
 "its middle is drawn wider and deeper than before, with small flat BLACK "
 "fragment shapes breaking away from its edges."),

(29, 'res',
 f"On the right half of {C.MOONGATE} stand exactly three figures in "
 f"{C.RESERVED[1][0]} jackets, quiet neutral trousers and shoes, same "
 "plain heads as every other figure, shown stepping backward away from "
 "the gate, each holding one single small flat WHITE paper rectangle. A "
 "stamp is pressed across each paper."),

(30, 'res',
 f"{C.EXO('three', ' standing together, apart from any gate, building a small flat stage shape of their own beneath them')}."),

(31, 'noobj',
 f"Centred on the ground line stands {C.MOONGATE}, drawn whole again, with "
 "one single new jagged BLACK crack line running across it at a different "
 "angle from the first crack, the two cracks unconnected to each other."),

(32, 'noobj',
 f"Centred on the ground line is {C.GLOBE}, drawn as a simple map of one "
 "region. On it sits one single small flat WARM CHOCOLATE radar-dish "
 "shape, drawn as a plain curved dish on a short post, with a label fixed "
 "beside it. One single thin BLACK dotted line reaches toward the dish "
 "from the map's edge, drawn as a loose broken line of short dashes."),

(33, 'noobj',
 f"Centred on the ground line stands {C.MOONGATE}. Across its circular "
 "opening is stretched one single flat WHITE sign shape, drawn as a plain "
 "rectangle covering the gap completely, with wobbly black outlines."),

(34, 'noobj',
 f"Centred on the ground line stands {C.MOONGATE}, its circular opening "
 "now fitted with one single large flat BLACK lock shape, drawn as a plain "
 "rounded rectangle with a curved loop on top, fixed squarely across the "
 "gap. A tag hangs from the lock."),

(35, 'noobj',
 f"Centred on the ground line stands {C.SMTOWER}, drawn tall, looking "
 "toward its own moon-gate. In the far corner of the frame, small and dim, "
 f"stands {C.BIGHIT}, drawn noticeably smaller than the tower."),

(36, 'noobj',
 f"Centred on the ground line stands {C.BIGHIT}, drawn alone, with no "
 "doorway opening cut into its front wall at all - a plain flat closed "
 "rectangle with no gap of any kind."),

# ---- Big Hit's starting point ------------------------------------------------
(37, 'nocast',
 f"Beside {C.BIGHIT} stands one single stack of plain WHITE paper "
 "rectangles leaning against the entrance, with a stamp pressed across "
 "the stack, and one single small plain figure in a WARM CHOCOLATE jacket "
 "standing at the door with both arms down."),

(38, 'res',
 f"{C.BTS(' standing together outside a small building, drawn plainly')} "
 f"stand beside {C.BIGHIT}. A sign hangs above the building's doorway. One "
 "single small plain figure in a WARM CHOCOLATE jacket stands at the door "
 "with one arm raised, gesturing for them to leave."),

(39, 'noobj',
 f"Centred on the ground line stands {C.BIGHIT}. From its doorway, one "
 "single thin BLACK path line runs along the ground and off the right "
 "edge of the frame."),

(40, 'noobj',
 f"Standing in a row on the ground line, evenly spaced in front of "
 f"{C.BIGHIT}, are three plain flat rectangular doorway shapes, each a "
 "simple BLACK-outlined opening with one single thick BLACK diagonal "
 "cross-line drawn over its opening. Each has a small plaque."),

(41, 'noobj',
 "Standing in a row on the ground line are three plain flat rectangular "
 "doorway shapes, each with a thick BLACK cross-line over its opening, "
 "exactly as before. One more, a fourth, identical crossed-out doorway "
 "stands beside them."),

(42, 'res',
 f"{C.BTS(' standing together, drawn plainly')} stand at the end of a row "
 "of four crossed-out doorway shapes, with open empty ground on either "
 "side of them and no further doorway anywhere in the frame."),

(43, 'res',
 f"One single figure in a {C.RESERVED[2][0]} jacket, one of BTS's seven, "
 "stands alone with one arm raised, drawing one single thin BLACK wobbly "
 "rectangle outline directly onto a plain flat WHITE wall shape behind it, "
 "the outline left open on one side like a doorway sketched mid-stroke."),

(44, 'res',
 f"{C.BTS(' standing loosely together, drawn plainly, one holding a small flat BLACK handheld-camera shape')} "
 f"stand beside {C.LAPTOP}, drawn open with its screen glowing."),

(45, 'noobj',
 f"{C.LAPTOP} stands centred on the ground line, its screen glowing "
 "brightly, with one single thin BLACK arrow running from the screen "
 "outward past the edge of the frame, bypassing one single small flat "
 "CHARCOAL GRAPHITE GREY building shape drawn dim and off to one side."),

(46, 'res',
 f"{C.BTS(' standing together behind a tall flat WHITE chalkboard shape')}. "
 "On the chalkboard is one single word scrawled in plain BLACK hand-drawn "
 "lettering. Beside the chalkboard, one single flat WHITE heart-and-stars "
 "shape typical of a glossy love song is drawn with one thick BLACK "
 "diagonal line struck across it."),

(47, 'noobj',
 "In a row stand several identical small flat WHITE laptop-screen shapes, "
 "each the same simple rectangle, evenly spaced. Above the last one in the "
 "row floats one single soft WHITE wavering halo shape, drawn as a loose "
 "wobbly ring with nothing inside it."),

(48, 'noobj',
 f"{C.LAPTOP}, drawn large and close, fills most of the frame, its screen "
 "glowing brighter than before."),

(49, 'noobj',
 f"On the left stands {C.SMTOWER}, with one single small flat WHITE "
 "rectangle shape set in front of it like a preview screen, drawn clearly "
 "smaller than a much larger flat stage-and-lights shape standing behind "
 "the tower."),

(50, 'noobj',
 f"Centred on the ground line stands {C.BIGHIT}, drawn so that one single "
 "flat WHITE rectangle shape exactly fills its entire doorway opening, "
 "indistinguishable from the building's own front wall - nothing stands "
 "behind it."),

(51, 'noobj',
 f"On the left stands {C.TORII}, with one single thin BLACK beam line "
 "reaching from it a short distance before fading into the ground. On the "
 f"right stands {C.MOONGATE}, with a matching short beam line of its own "
 "fading out the same way, well short of the frame's edge."),

(52, 'noobj',
 f"{C.LAPTOP}, drawn centred on the ground line, with one single soft "
 "WHITE light shape spreading outward from its screen across the full "
 "width of the frame, with no line, border or shape stopping it anywhere."),

(53, 'nocast',
 f"{C.CROWD(' standing in a loose arc around a central point')}. Above "
 "them, several small soft WHITE light shapes drift outward from the "
 "centre, each the same simple glowing patch."),

(54, 'noobj',
 f"Centred on the frame is {C.BTSDOOR}, drawn with no flag, banner or "
 "border marking anywhere on it, unlike the torii gate and the moon-gate "
 "elsewhere in this series."),

(55, 'noobj',
 "Centred on the ground line stands one single small flat WHITE "
 "government-building silhouette shape, drawn as a plain rectangle with a "
 "triangular roof pediment, with one single thin BLACK curved arc reaching "
 "toward a soft glowing patch beside it and failing to close around it, "
 "leaving a visible gap in the arc."),

(56, 'res',
 f"{C.BTS(' standing together, no longer drawn plainly but at ease, slightly larger in scale')} "
 f"stand firmly in front of {C.BTSDOOR}."),

# beat 57: branded, no scene

# ---- the door that reaches everywhere ---------------------------------------
(58, 'noobj',
 f"Centred on the ground line is {C.BTSDOOR}, with one single thin beam "
 "of its own light reaching toward one single flat PALE SAGE landmass "
 "shape drawn in the distance. A small plaque sits at the beam's far end."),

(59, 'noobj',
 f"Centred on the ground line is {C.CHARTBOARD}, drawn with a single tall "
 "marker standing well above the others."),

(60, 'noobj',
 f"Centred on the ground line is {C.CHARTBOARD}. Two markers stand side by "
 "side near its top, one clearly lower than the other, with clear space "
 "between them for comparison."),

(61, 'noobj',
 f"On the left stands {C.BIGHIT}, drawn taller than before. Beside it "
 "stands one single flat BLACK ladder shape, drawn as two long parallel "
 "lines crossed by many short evenly spaced rungs, with a marker fixed at "
 "its topmost rung."),

(62, 'noobj',
 f"Centred on the ground line is {C.TROPHY}, drawn large, standing on a "
 "simple low flat stage shape beneath it. A small date plaque stands "
 "beside it."),

(63, 'noobj',
 f"Centred on the ground line is {C.TALLYBOARD}, with a name plate fixed "
 "near its top and six short identical tally-mark lines stacked beneath "
 "the name plate."),

(64, 'noobj',
 f"Centred on the ground line is {C.TALLYBOARD}, with the same name plate "
 "position as before, now carrying a different name, and the same six "
 "tally marks still stacked beneath it."),

(65, 'noobj',
 f"Centred on the ground line is {C.TROPHY}, with one single small flat "
 "BLACK rounded shape beside it standing for a phone/social icon rather "
 "than a radio or television shape."),

(66, 'noobj',
 "Centred on the ground line is one single flat WHITE storybook-page "
 "shape, drawn as a plain tall rectangle with one soft torn edge along "
 "one side, revealing a second, messier page shape just visible beneath "
 "the tear."),

(67, 'nocast',
 "On the left stands one single flat WARM CHOCOLATE building shape with a "
 "sign on it, drawn at the same scale as the small cramped building on "
 "the right, which has no sign on it at all. One single small plain "
 "figure in a WARM CHOCOLATE jacket stands between the two, closer to the "
 "building on the right."),

(68, 'noobj',
 f"{C.BTSDOOR} stands beside one small flat WHITE banner on a short pole, "
 "drawn as a plain rectangle with a tag fixed to it and wobbly black "
 "outlines, standing apart from the glow with clear space between them."),

(69, 'noobj',
 f"Centred on the ground line is {C.TROPHY}. Beside it stands one single "
 "flat WARM CHOCOLATE ballot-box shape, drawn as a plain rectangle with a "
 "narrow slot cut into its top, with a label on it."),

(70, 'noobj',
 f"Centred on the frame, several small soft WHITE light-wave shapes rise "
 f"in the background, each a simple curved band, just as {C.BTSDOOR} "
 "beside them brightens noticeably."),

(71, 'noobj',
 f"Centred on the ground line stands {C.SMTOWER}, drawn under a plain even "
 "light with no shadow shape cast from it at all."),

(72, 'res',
 f"On the left stand {C.SHINEE(' performing with arms raised, standing on top of')} "
 f"{C.TORII}, drawn small enough to stand above the gate's crossbar. On "
 f"the right stand {C.EXO('nine', ' performing with arms raised, standing on top of')} "
 f"{C.MOONGATE}, drawn small enough to stand above its curved wall."),

(73, 'noobj',
 f"Centred on the ground line stands {C.SMTOWER}. One single thin straight "
 "BLACK horizontal line is drawn just above its roofline, running the full "
 "width of the frame, with one single thin beam of soft light passing "
 "straight through that line without bending or stopping."),

(74, 'noobj',
 f"Centred on the frame is {C.BTSDOOR}, fully open, with nothing drawn "
 "anywhere near it that could close around it."),

(75, 'noobj',
 f"Centred on the frame is {C.BTSDOOR}, unchanged, with nothing moving "
 "toward it and nothing drawn obstructing it."),

(76, 'noobj',
 f"On the left is {C.CHARTBOARD}, with a marker at the very top. In the "
 "middle stands one single flat WARM CHOCOLATE podium shape, drawn as a "
 "plain narrow upright block, with a plaque on it. On the right stands "
 "one single flat PALE SAGE stadium-outline shape, drawn as a plain wide "
 "curved oval seen from above, with a label beneath it."),

(77, 'noobj',
 f"Centred on the ground line is {C.CHARTBOARD}. On top of it stand two "
 "small identical trophy shapes side by side, each a plain cup on a "
 "stem with a base, with a tally marker beneath both of them."),

(78, 'res',
 f"{C.BTS(' standing together in plain solid dark silhouette, no jacket colour visible, standing stiffly at attention')} "
 f"stand on the left. On the right stands {C.CROWD(' standing patiently, facing the silhouettes')}."),

(79, 'res',
 f"{C.BTS(' standing together, at ease, in ordinary stage clothes rather than silhouette')} "
 f"stand beside {C.ALBUM}. A number plaque and a small date plaque stand "
 "beside the album sleeve."),

(80, 'noobj',
 "Centred on the ground line is one single flat WARM CHOCOLATE "
 "breakdown-bar shape, drawn as a plain horizontal bar split into one "
 "larger segment and one smaller segment by a straight vertical line, "
 "with a label on the larger segment. Beside it stands one single small "
 "flat PALE SAGE marker shape with a comparison label on it."),

(81, 'nocast',
 f"Centred on the ground line is {C.CROWD(' standing in several packed rows, facing the viewer, drawn small and dense to suggest a huge outdoor crowd')}. "
 "Above the crowd floats one single flat WHITE triangular play-icon "
 "shape, with a counter beside it. Off to one side, drawn smaller, stands "
 "one single flat WARM BROWN trophy shape with a label on it."),

(82, 'noobj',
 f"Centred on the ground line is {C.GLOBE}, with one single thin rising "
 "BLACK line climbing above it like a ticking total, with a ticking-total "
 "label at its topmost point. Below that line, drawn smaller, is one "
 "single flat WARM CHOCOLATE banner shape on a short pole with a label on "
 "it."),

(83, 'noobj',
 f"Centred on the ground line is {C.GLOBE}, with several small patches "
 "across its surface glowing a brighter warm tone than the rest, spread "
 "across different areas of the shape rather than gathered in one place."),

(84, 'noobj',
 f"Centred on the ground line is {C.GLOBE}, with one single patch left a "
 "flat darker grey while the rest of the shape glows warmly, standing out "
 "clearly as the one area left untouched."),

(85, 'noobj',
 f"On the left stands {C.MOONGATE}, its circular opening still fitted with "
 f"the same large flat BLACK lock shape as before, with a tag hanging from "
 f"it. On the right is {C.GLOBE}, glowing warmly across most of its "
 "surface, drawn clearly apart from the locked gate with space between "
 "them."),

(86, 'noobj',
 f"Centred on the frame stands {C.BTSDOOR}, drawn taller and larger than "
 "two small flat pale grey gate-silhouette shapes drawn faintly in the "
 "background on either side of it, with no line connecting it to a single "
 "dark unlit patch drawn in the far corner of the frame."),

(87, 'noobj',
 f"Centred on the ground line stands {C.SCOREBOARD}, tilted exactly as in "
 "the very first scene of this series. A small plaque stands on the "
 "ground beneath it."),

(88, 'res',
 f"Side by side on the ground line stand three small scenes: on the left, "
 "a short stack of plain WHITE album sleeves; in the middle, "
 f"{C.TORII}, drawn small; on the right, {C.BIGHIT}, drawn small. Above "
 f"the album sleeves stand a few figures in {C.RESERVED[1][0]}; above the "
 f"gate stand a few figures in {C.RESERVED[0][0]}; above the building "
 f"stand a few figures in {C.RESERVED[2][0]}, each small group drawn the "
 "same size as the others."),

(89, 'noobj',
 f"{C.SCOREBOARD} stands centred on the ground line, with one single flat "
 f"shape of {C.TORII}, one of {C.MOONGATE}, and one of {C.BTSDOOR}, each "
 "drawn small, dissolving out from the scoreboard's edges as though "
 "forming from it."),

(90, 'res',
 f"On the left stand {C.SHINEE(' walking through')} {C.TORII}, drawn "
 "intact and standing, with a few more SHINee figures drawn smaller and "
 "further away beyond the gate, still performing. On the right stand "
 f"{C.EXO('nine', ' walking through')} {C.MOONGATE}, drawn intact and "
 "standing."),

(91, 'res',
 f"{C.BTS(' building a glowing rectangular patch of light out of several thin loose BLACK signal lines and small scraps of WHITE paper with no legible writing on them, drawn mid-construction')}. "
 "A few small plain figures stand apart from the group, each helping "
 "carry one of the loose scraps across a single thin BLACK dotted line "
 "drawn across the ground representing a border."),

(92, 'noobj',
 f"On the left stands {C.TORII}, with one single thin beam of its own "
 "light reaching toward a small plaque. On the right stands "
 f"{C.MOONGATE}, with a matching beam reaching toward its own small "
 "plaque."),

(93, 'noobj',
 f"Centred on the frame is {C.BTSDOOR}, with its soft light spreading "
 "outward to fill the entire frame edge to edge."),

(94, 'noobj',
 f"Centred on the ground line stands {C.BIGHIT}, drawn glowing warmly "
 "from within, its doorway opening filled with a steady soft light rather "
 "than shadow."),

(95, 'noobj',
 f"On the left stands {C.TORII}, drawn small. In the middle stands "
 f"{C.MOONGATE}, drawn small. On the right is {C.BTSDOOR}, drawn small. "
 "Beside them floats one single flat WHITE speech-bubble shape, drawn as "
 "a plain rounded blob with one small triangular tail pointing down, with "
 "no writing or marks inside it."),

# beat 96: branded, no scene
]


# ---------------------------------------------------------------------------
# GROUND SELECTION AND GATE DERIVATION
# ---------------------------------------------------------------------------
PINNED = C.RESERVED_NAMES + [C.COMPANY] + list(C.ACCENTS.values())
GATE_CONST = {"torii": C.TORII, "moongate": C.MOONGATE, "btsdoor": C.BTSDOOR}


def drawn_colours(body):
    return [c for c in PINNED if c in body]


def gates_in(body):
    """Which gate motifs this scene's prose actually draws - the mirror of
    drawn_colours(), and NOOBJ()'s only source of truth for `present`."""
    return {k for k, v in GATE_CONST.items() if v in body}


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
        return C.NOOBJ(gates_in(body))
    raise ValueError(mode)


def compose(n, mode, body):
    bg = ground_for(n, body)
    words = C.WORDS(TEXT_LABELS.get(n, []))
    return (f"{body} The background is a flat {bg} field with no texture and "
            f"no pattern. {C.SPARSE} {C.FIG} {guard_for(mode, body)} {words}")


BUILT = [(n, mode, body, gates_in(body) if mode == 'noobj' else set(),
          ground_for(n, body), compose(n, mode, body))
         for n, mode, body in S_RAW]

S = [(n, text) for n, mode, body, present, bg, text in BUILT]
