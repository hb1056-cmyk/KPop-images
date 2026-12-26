# -*- coding: utf-8 -*-
# 80 fixed-grid scenes, one per 10s window (docs/fixed-grid-mode.md).
# Frame N starts at (N-1)*10s; the filename stems come from the chunker.
# No cast colours are reserved anywhere in this project - see clauses.py header.
from clauses import *

S = []
def add(n, t, body): S.append((n, t, " ".join(body.split())))

TWO = "count them carefully, two figures, not one and not three."
THREE = "count them carefully, three figures, not two and not four."
FOUR = "count them carefully, four figures, not three and not five."
FIVE = "count them carefully, five figures, not four and not six."

# ---------- 1. RIIZE sits across from Lee Hyo-ri ----------
add(1, "0:00", f"""A plain scene on a SAND BEIGE background with no named cast in it at all. On the left, {ROW("a row of three small figures standing shoulder to shoulder, " + THREE)} On the right, set a little apart, stands one single larger figure facing them, {WOMAN}. {FIG} {NOCAST} {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 2. Lee Hyo-ri was famous since before most of them were born ----------
add(2, "0:10", f"""A plain scene on a PALE STONE background with no named cast in it at all. One single figure, {WOMAN}, stands alone on the right side of the frame. Beside it on the left stands {CAL}, much taller than the figure, filling most of the remaining space. {FIG} {NOCAST} {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 3. she told them she was about their parents' age ----------
add(3, "0:20", f"""A plain scene on a WARM GREY background with no named cast in it at all. One single figure, {WOMAN}, stands alone in the centre of the frame, {BUBBLE("completely blank inside, with no writing of any kind")} floating above it. {FIG} {NOCAST} {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 4. they picked SHINee's Replay, a song from 2008 ----------
add(4, "0:30", f"""A plain still-life on an OATMEAL background with no people in it at all. Standing alone in the centre of the frame is {DISC}, drawn large. {SPARSE} {FB("oatmeal")} {NOWORDS}""")

# ---------- 5. ZEROBASEONE did the same on Weekly Idol ----------
add(5, "0:40", f"""A plain scene on a DUSTY LAVENDER background. {ROW(THREE)} All three figures wear plain free-palette jackets. In front of the row stands {MIC1}. {FIG} {NOCAST} {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 6. TXT performed Sherlock at the year-end show ----------
add(6, "0:50", f"""A plain scene on a SOFT KHAKI background. {ROW(THREE)} All three figures wear plain free-palette jackets. Behind them, {STAGE} runs the width of the frame beneath their feet. {FIG} {NOCAST} {SPARSE} {FB("soft khaki")} {NOWORDS}""")

# ---------- 7. the easy answer is nostalgia / channel intro span ----------
add(7, "1:00", f"""A plain scene on a WARM CREAM background with no named cast in it at all. One single figure stands alone in the centre of the frame, looking down at {DISC} held in front of it at waist height. {FIG} {NOCAST} {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 8. channel intro continues / start with the RIIZE moment ----------
add(8, "1:10", f"""A plain scene on a SAND BEIGE background with no named cast in it at all. {ROW(THREE)} All three figures wear plain free-palette jackets and face one single larger figure standing apart on the right, {WOMAN}. {FIG} {NOCAST} {SPARSE} {FB("sand beige")} {NOWORDS}""")

# ---------- 9. Replay's Korean title translates to noona, you're so pretty ----------
add(9, "1:20", f"""A plain scene on a PALE STONE background with no named cast in it at all. One single figure stands alone in the centre of the frame, {BUBBLE("with one small plain heart shape drawn inside it and no writing of any kind")} floating above it. {FIG} {NOCAST} {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 10. a rookie group sings Replay to a senior star - compliment, joke, bow ----------
add(10, "1:30", f"""A plain scene on a WARM GREY background with no named cast in it at all. {ROW(THREE)} All three figures are bent forward at the waist in a small bow, facing one single figure standing apart on the right, {WOMAN}. {FIG} {NOCAST} {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 11. fans ask ZEROBASEONE to say noona I love you, then they go into Replay ----------
add(11, "1:40", f"""A plain scene on a DUSTY LAVENDER background with no named cast in it at all. {ROW(THREE)} All three figures wear plain free-palette jackets. In front of the row stands {MIC1}, and above the row floats {BUBBLE("with one small plain heart shape drawn inside it and no writing of any kind")}. {FIG} {NOCAST} {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 12. a debut single turned into a ritual ----------
add(12, "1:50", f"""A plain still-life on a SOFT KHAKI background with no people in it at all. Three identical flat records are stacked loosely on top of one another in the centre of the frame, each one a {DISC}. {SPARSE} {FB("soft khaki")} {NOWORDS}""")

# ---------- 13. what gives one 2008 song that kind of power? still nostalgia ----------
add(13, "2:00", f"""A plain still-life on a WARM CREAM background with no people in it at all. Standing alone in the centre of the frame is {DISC}, drawn large. {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 14. fans grew up, old footage is a time capsule ----------
add(14, "2:10", f"""A plain scene on a PALE STONE background with no named cast in it at all. Standing alone in the centre of the frame is {SCREEN}, drawn large, with three faint horizontal darker-grey lines across its blank face standing in for old video static. {FIG} {NOCAST} {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 15. haircuts, oversized clothes, grainy footage from a different era ----------
add(15, "2:20", f"""A plain scene on a OATMEAL background with no named cast in it at all. Standing alone in the centre of the frame is {SCREEN}, drawn large, with three faint horizontal darker-grey lines across its blank face standing in for old video static. {FIG} {NOCAST} {SPARSE} {FB("oatmeal")} {NOWORDS}""")

# ---------- 16. original recordings have all five members, including Jonghyun, who died in 2017 ----------
add(16, "2:30", f"""A plain scene on a WARM GREY background with no named cast in it at all. {ROW(FIVE)} All five figures wear plain free-palette jackets, standing close together with no gap between them. {FIG} {NOCAST} {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 17. nostalgia is part of it, that is fair ----------
add(17, "2:40", f"""A plain scene on a DUSTY LAVENDER background with no named cast in it at all. One single figure stands alone in the centre of the frame, {BUBBLE("with one small plain heart shape drawn inside it and no writing of any kind")} floating above it. {FIG} {NOCAST} {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 18. toddlers in 2008 cannot explain a hook under a cartoon edit ----------
add(18, "2:50", f"""A plain scene on a SOFT KHAKI background with no people in it at all. Standing alone in the centre of the frame is {SCREEN}, drawn large, with {CRITTER} standing in front of its blank face. {SPARSE} {FB("soft khaki")} {NOWORDS}""")

# ---------- 19. something else is keeping these songs alive ----------
add(19, "3:00", f"""A plain still-life on a WARM CREAM background with no people in it at all. Standing alone in the centre of the frame is {QMARK}. {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 20. songs are built to expire - call it the expiration rule ----------
add(20, "3:10", f"""A plain still-life on a PALE STONE background with no people in it at all. Standing alone in the centre of the frame is {CAL}, drawn large, with its top-right corner torn away along a jagged diagonal line, leaving a ragged gap. {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 21. the industry runs on comebacks, promoted hard on music shows ----------
add(21, "3:20", f"""A plain scene on a OATMEAL background. {ROW(THREE)} All three figures wear plain free-palette jackets. In front of the row stands {MIC1}. {FIG} {NOCAST} {SPARSE} {FB("oatmeal")} {NOWORDS}""")

# ---------- 22. that rhythm gives an album a clean sales window ----------
add(22, "3:30", f"""A plain still-life on a WARM GREY background with no people in it at all. Standing alone in the centre of the frame is {CAL}, drawn large. {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 23. dozens of acts competing every month ----------
add(23, "3:40", f"""A plain scene on a DUSTY LAVENDER background. {ROW("a crowded row of five small figures standing shoulder to shoulder, count them carefully, five figures, not four and not six.")} All five figures wear plain free-palette jackets, visibly varied in colour. {FIG} {NOCAST} {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 24. designed for a window, not a decade - the song's job is finished ----------
add(24, "3:50", f"""A plain still-life on a SOFT KHAKI background with no people in it at all. Standing alone in the centre of the frame is {CAL}, drawn large, with one single cell near its centre filled solid WARM GREY and every other cell left empty. {SPARSE} {FB("soft khaki")} {NOWORDS}""")

# ---------- 25. the next one replaces it; why didn't SHINee's songs expire? ----------
add(25, "4:00", f"""A plain still-life on a WARM CREAM background with no people in it at all. On the left stands {CAL}, drawn large. On the right, set a little apart, stands {QMARK}. {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 26. first reason: SHINee's songs became tests ----------
add(26, "4:10", f"""A plain still-life on a PALE STONE background with no people in it at all. Standing alone in the centre of the frame is {TROPHY}, drawn large. {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 27. Replay, Sherlock, Lucifer - not easy songs ----------
add(27, "4:20", f"""A plain still-life on a WARM GREY background with no people in it at all. Three identical flat records sit in a single horizontal row, evenly spaced, each one a {DISC}. {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 28. Sherlock, Clue plus Note - two tracks taken apart and rebuilt ----------
add(28, "4:30", f"""A plain still-life on a DUSTY LAVENDER background with no people in it at all. Standing alone in the centre of the frame is {TORNDOC}, drawn large. {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 29. new jack swing instrumental, vocal chorus, full speed - hybrid remix ----------
add(29, "4:40", f"""A plain still-life on a SOFT KHAKI background with no people in it at all. Two small flat records sit close together side by side in the centre of the frame, each one a {DISC}, almost touching. {SPARSE} {FB("soft khaki")} {NOWORDS}""")

# ---------- 30. Rolling Stone named it one of the greatest boy band songs twice ----------
add(30, "4:50", f"""A plain still-life on a WARM CREAM background with no people in it at all. Two identical small trophies stand side by side in the centre of the frame, each one a {TROPHY}. {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 31. Lucifer, a famous second-generation dance ----------
add(31, "5:00", f"""A plain scene on a PALE STONE background. {ROW(THREE)} All three figures wear plain free-palette jackets, evenly spaced. {FIG} {NOCAST} {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 32. fan compilations still show SM's younger boy groups throwing themselves at it ----------
add(32, "5:10", f"""A plain scene on a WARM GREY background. {ROW(THREE)} All three figures wear plain free-palette jackets. Behind them, set smaller in the background, stands {SMBUILD}. {FIG} {NOCAST} {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 33. a detail about Lucifer almost nobody knows: Bebe Rexha co-wrote it ----------
add(33, "5:20", f"""A plain scene on a DUSTY LAVENDER background with no named cast in it at all. One single figure, {WOMAN}, stands alone in the centre of the frame. Above it floats {NOTE3}. {FIG} {NOCAST} {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 34. not after she was famous, before - she said so herself in 2025 ----------
add(34, "5:30", f"""A plain scene on a SOFT KHAKI background with no named cast in it at all. One single figure, {WOMAN}, stands alone in the centre of the frame, {BUBBLE("completely blank inside, with no writing of any kind")} floating above it. {FIG} {NOCAST} {SPARSE} {FB("soft khaki")} {NOWORDS}""")

# ---------- 35. her first songwriting credit, written at seventeen or eighteen ----------
add(35, "5:40", f"""A plain scene on a WARM CREAM background with no named cast in it at all. One single figure, {WOMAN}, stands alone on the left of the frame, facing {DOC}, which stands upright on the right. {FIG} {NOCAST} {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 36. a SHINee B-side single was the first thing an American pop star got her name on ----------
add(36, "5:50", f"""A plain scene on a PALE STONE background with no named cast in it at all. One single figure, {WOMAN}, stands alone on the left of the frame, facing {DISC}, which stands upright on the right. {FIG} {NOCAST} {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 37. TXT chose Sherlock for a year-end stage - not only tribute, a flex ----------
add(37, "6:00", f"""A plain scene on a WARM GREY background. {ROW(THREE)} All three figures wear plain free-palette jackets. Above the row floats {TROPHY}. {FIG} {NOCAST} {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 38. covering SHINee says we can handle the hard material ----------
add(38, "6:10", f"""A plain still-life on a DUSTY LAVENDER background with no people in it at all. Standing alone in the centre of the frame is {TROPHY}, drawn large. {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 39. second reason: some songs escaped the fandom - Ring Ding Dong, 2009 ----------
add(39, "6:20", f"""A plain still-life on a SOFT KHAKI background with no people in it at all. Standing alone in the centre of the frame is {DISC}, drawn large. {SPARSE} {FB("soft khaki")} {NOWORDS}""")

# ---------- 40. written, composed and produced by Yoo Young-jin ----------
add(40, "6:30", f"""A plain scene on a WARM CREAM background with no named cast in it at all. One single figure stands alone in the centre of the frame, facing {DOC}, which stands upright beside it. {FIG} {NOCAST} {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 41. the repetitive hook - afro-electro, congo drums against an electro synth ----------
add(41, "6:40", f"""A plain still-life on a PALE STONE background with no people in it at all. Standing alone in the centre of the frame is {DRUM}, drawn large, with {NOTE3} floating above it. {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 42. Yoo built the melody from a bongo sound ----------
add(42, "6:50", f"""A plain scene on a WARM GREY background with no named cast in it at all. One single figure stands alone on the left of the frame, facing {DRUM}, which stands on the right. {FIG} {NOCAST} {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 43. that hook had one job: stuck in heads for a few weeks of promotion ----------
add(43, "7:00", f"""A plain still-life on a DUSTY LAVENDER background with no people in it at all. On the left stands {NOTE3}. On the right, set a little apart, stands {CAL}. {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 44. short-form video loves a sound you recognise in two seconds ----------
add(44, "7:10", f"""A plain still-life on a SOFT KHAKI background with no people in it at all. Standing alone in the centre of the frame is {PHONE}, drawn large, with {NOTE3} floating above it. {SPARSE} {FB("soft khaki")} {NOWORDS}""")

# ---------- 45. today that hook turns up under cartoon edits and joke clips ----------
add(45, "7:20", f"""A plain scene on a WARM CREAM background with no people in it at all. Standing alone in the centre of the frame is {SCREEN}, drawn large, with {CRITTER} standing in front of its blank face. {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 46. best case, the meme is a door ----------
add(46, "7:30", f"""A plain still-life on a PALE STONE background with no people in it at all. Standing alone in the centre of the frame is {DOOR}, drawn large, standing open. {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 47. worst case, the song becomes a joke with no artist attached ----------
add(47, "7:40", f"""A plain still-life on a WARM GREY background with no people in it at all. Standing alone in the centre of the frame is {QMARK}, drawn large. {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 48. it lives somewhere between the two; the timing matters ----------
add(48, "7:50", f"""A plain still-life on a DUSTY LAVENDER background with no people in it at all. Standing alone in the centre of the frame is {DOOR}, drawn large, standing open only halfway. {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 49. TikTok's songs of the summer, 2026 - the entire top three were old ----------
add(49, "8:00", f"""A plain still-life on a SOFT KHAKI background with no people in it at all. Standing alone in the centre of the frame is {RANKROW(3, 1)}. {SPARSE} {FB("soft khaki")} {NOWORDS}""")

# ---------- 50. Katy Perry 2011, forty-two million videos; Lenny Kravitz 1991 ----------
add(50, "8:10", f"""A plain still-life on a WARM CREAM background with no people in it at all. Standing alone in the centre of the frame is {PHONE}, drawn large, with {SOUNDWAVE} beside it. {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 51. a 1991 song outranked seven releases from 2026 ----------
add(51, "8:20", f"""A plain still-life on a PALE STONE background with no people in it at all. Standing alone in the centre of the frame is {RANKROW(8, 1)}. {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 52. platforms let old songs compete with new ones again ----------
add(52, "8:30", f"""A plain still-life on a WARM GREY background with no people in it at all. On the left stands {DISC}. On the right, set a little apart, stands {SOUNDWAVE}. {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 53. Yoo Young-jin wrote Ring Ding Dong; he also co-wrote Lucifer ----------
add(53, "8:40", f"""A plain scene on a DUSTY LAVENDER background with no named cast in it at all. One single figure stands alone in the centre of the frame. On its left stands {DRUM}, and on its right stands {DISC}. {FIG} {NOCAST} {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 54. two different afterlives for the same workshop ----------
add(54, "8:50", f"""A plain still-life on a SOFT KHAKI background with no people in it at all. On the left stands {DRUM}. On the right, set a little apart, stands {TROPHY}. {SPARSE} {FB("soft khaki")} {NOWORDS}""")

# ---------- 55. some songs survive on respect, some on repetition ----------
add(55, "9:00", f"""A plain still-life on a WARM CREAM background with no people in it at all. On the left stands {TROPHY}. On the right, set a little apart, stands {DRUM}. {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 56. the third reason people miss most: SHINee doing it themselves ----------
add(56, "9:10", f"""A plain scene on a PALE STONE background. {ROW(THREE)} All three figures wear plain free-palette jackets, standing close together. {FIG} {NOCAST} {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 57. a toolkit, not a museum - the proof is Sherlock dismantling two songs ----------
add(57, "9:20", f"""A plain still-life on a WARM GREY background with no people in it at all. Standing alone in the centre of the frame is {TORNDOC}, drawn large. {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 58. not curation after the fact - how they built the hit, fourteen years ago ----------
add(58, "9:30", f"""A plain still-life on a DUSTY LAVENDER background with no people in it at all. Standing alone in the centre of the frame is {DISC}, drawn large. {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 59. a whispered phrase in the intros of Sherlock and Dream Girl ----------
add(59, "9:40", f"""A plain still-life on a SOFT KHAKI background with no people in it at all. Standing alone in the centre of the frame is {BUBBLE("completely blank inside, with no writing of any kind")}. {SPARSE} {FB("soft khaki")} {NOWORDS}""")

# ---------- 60. fans chanted it at concerts; the four of them finished their tour ----------
add(60, "9:50", f"""A plain scene on a WARM CREAM background. {ROW(FOUR)} All four figures wear plain free-palette jackets. Behind them, {STAGE} runs the width of the frame beneath their feet. {FIG} {NOCAST} {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 61. the encore shows had a name: SHINee's Back ----------
add(61, "10:00", f"""A plain still-life on a PALE STONE background with no people in it at all. Standing alone in the centre of the frame is {BUBBLE("completely blank inside, with no writing of any kind")}, drawn large. {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 62. 2026's Atmos went back to deep house ----------
add(62, "10:10", f"""A plain still-life on a WARM GREY background with no people in it at all. Standing alone in the centre of the frame is {SOUNDWAVE}, drawn large, with {DISC} beside it. {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 63. a sound SHINee helped make normal with View, back in 2015 ----------
add(63, "10:20", f"""A plain still-life on a DUSTY LAVENDER background with no people in it at all. Standing alone in the centre of the frame is {DISC}, drawn large. {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 64. not a copy - glitchy modern synths, new rather than recycled ----------
add(64, "10:30", f"""A plain still-life on a SOFT KHAKI background with no people in it at all. Standing alone in the centre of the frame is {DISC}, drawn large, with {SOUNDWAVE} rising from behind it. {SPARSE} {FB("soft khaki")} {NOWORDS}""")

# ---------- 65. reworking its own catalogue gives new reasons to be heard ----------
add(65, "10:40", f"""A plain still-life on a WARM CREAM background with no people in it at all. Standing alone in the centre of the frame is {DISC}, drawn large, with {NOTE3} floating above it. {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 66. SHINee never stopped bringing them back; now it gets less tidy ----------
add(66, "10:50", f"""A plain still-life on a PALE STONE background with no people in it at all. Standing alone in the centre of the frame is {DISC}, drawn large. {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 67. not every song comes back; most of the catalogue lives with existing fans ----------
add(67, "11:00", f"""A plain scene on a WARM GREY background with no named cast in it at all. {ROW(THREE)} All three figures wear plain free-palette jackets. In front of the row stands {DISC}, smaller than the figures. {FIG} {NOCAST} {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 68. not a story about everything being timeless; some of this isn't organic ----------
add(68, "11:10", f"""A plain still-life on a DUSTY LAVENDER background with no people in it at all. On the left stands {DISC}. On the right, set a little apart, stands {SMBUILD}. {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 69. RIIZE and NCT are SHINee's juniors at the same company ----------
add(69, "11:20", f"""A plain scene on a SOFT KHAKI background. {ROW(THREE)} All three figures wear plain free-palette jackets. Behind them, set smaller in the background, stands {SMBUILD}. {FIG} {NOCAST} {SPARSE} {FB("soft khaki")} {NOWORDS}""")

# ---------- 70. a company builds a sense of lineage - not a scandal, it's branding ----------
add(70, "11:30", f"""A plain still-life on a WARM CREAM background with no people in it at all. Standing alone in the centre of the frame is {SMBUILD}, drawn large. {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 71. TXT and ZEROBASEONE are not SM groups; nobody made them choose SHINee ----------
add(71, "11:40", f"""A plain scene on a PALE STONE background with no named cast in it at all. {ROW(THREE)} All three figures wear plain free-palette jackets, standing apart from any building, with open space on both sides. {FIG} {NOCAST} {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 72. a meme isn't a legacy; views don't mean understanding ----------
add(72, "11:50", f"""A plain still-life on a WARM GREY background with no people in it at all. Standing alone in the centre of the frame is {PHONE}, drawn large, with {QMARK} floating above it, smaller than the phone. {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 73. the honest version: several ways, not equally meaningful ----------
add(73, "12:00", f"""A plain still-life on a DUSTY LAVENDER background with no people in it at all. On the left stands {DISC}. On the right, set a little apart, stands {QMARK}, smaller than the disc. {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 74. bigger than one group; the expiration rule is weakening ----------
add(74, "12:10", f"""A plain still-life on a SOFT KHAKI background with no people in it at all. Standing alone in the centre of the frame is {CAL}, drawn large, with its top-right corner torn away along a jagged diagonal line, leaving a ragged gap. {SPARSE} {FB("soft khaki")} {NOWORDS}""")

# ---------- 75. survival shows and short-form video keep old catalogues moving ----------
add(75, "12:20", f"""A plain still-life on a WARM CREAM background with no people in it at all. Standing alone in the centre of the frame is {PHONE}, drawn large, with {DISC} beside it, smaller than the phone. {SPARSE} {FB("warm cream")} {NOWORDS}""")

# ---------- 76. the real question changes: not just how big it was at the time ----------
add(76, "12:30", f"""A plain still-life on a PALE STONE background with no people in it at all. Standing alone in the centre of the frame is {CAL}, drawn large. {SPARSE} {FB("pale stone")} {NOWORDS}""")

# ---------- 77. can it still do a job years later - a test, a sound, a starting point ----------
add(77, "12:40", f"""A plain still-life on a WARM GREY background with no people in it at all. On the left stands {TROPHY}. On the right, set a little apart, stands {NOTE3}. {SPARSE} {FB("warm grey")} {NOWORDS}""")

# ---------- 78. a rookie group singing Replay to Lee Hyo-ri looks like nostalgia ----------
add(78, "12:50", f"""A plain scene on a DUSTY LAVENDER background with no named cast in it at all. On the left, {ROW("a row of three small figures standing shoulder to shoulder, " + THREE)} On the right, set a little apart, stands one single larger figure facing them, {WOMAN}. {FIG} {NOCAST} {SPARSE} {FB("dusty lavender")} {NOWORDS}""")

# ---------- 79. it's about songs that found new work after the comeback was over ----------
add(79, "13:00", f"""A plain still-life on a SOFT KHAKI background with no people in it at all. Standing alone in the centre of the frame is {DISC}, drawn large. {SPARSE} {FB("soft khaki")} {NOWORDS}""")

# ---------- 80. useful to idols, to strangers, to SHINee - sign-off span ----------
add(80, "13:10", f"""A plain still-life on a WARM CREAM background with no people in it at all. Standing alone in the centre of the frame is {DISC}, drawn large, with {NOTE3} floating above it. {SPARSE} {FB("warm cream")} {NOWORDS}""")
