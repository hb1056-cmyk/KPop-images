# -*- coding: utf-8 -*-
"""Scene bodies, one per 10s window of 03-chunks.json.

S = [(frame number, body), ...]. TIMESTAMPS ARE NOT WRITTEN HERE - the
generator reads them from the grid, so they cannot be wrong.

HOW TO WRITE ONE
  Read the window's words in 03-chunks.json and show the GIST, not a beat.
  Loose and general is correct in this mode; a frame that is merely broad is
  fine, a frame that contradicts its window is not.

EVERY BODY ENDS WITH THE SAME FOUR CLAUSES, in this order:
  FIG + (RES or NOCAST) + SPARSE + FB(background) + NOWORDS/WORDS(...)

BEFORE WRITING A BACKGROUND, check gen_scenes.py's CLASH table. A cast figure
must never stand on a background close to its own reserved colour - that audit
caught 17 scenes on the previous video, before a single frame was generated.

Run `ALLOW_PARTIAL=1 python3 gen/gen_scenes.py` while filling this in: the
audits run against what exists and nothing is written.
"""
from clauses import *

S = [

(1, f"A wide shot of a line of trainees waiting for a debut that may never come, "
    f"on a WARM CREAM background. "
    f"{ROW('The row has SIX positions in it. The five positions on the LEFT each hold a solid figure. The SIXTH position, at the far RIGHT end of the row, holds no figure at all and instead contains ' + ABSENT + '.')} "
    f"{FIG} {NOCAST} {SPARSE} {FB('warm cream')} {NOWORDS}"),

(2, f"One person walking away from the whole thing, empty-handed but free, "
    f"on a MUTED OLIVE GREEN background. "
    f"In the middle of the frame stands {DOOR} "
    f"To the RIGHT of the doorway, having just come through it and walking away "
    f"toward the right edge, is one single figure in a SAND BEIGE jacket seen "
    f"from behind, with its arms straight down at its sides. The frame contains "
    f"exactly ONE figure and nothing else. "
    f"{FIG} {NOCAST} {SPARSE} {FB('muted olive green')} {NOWORDS}"),

(3, f"The version nobody is warned about: you make it, and you still owe, "
    f"on a GOLDEN YELLOW background. "
    f"On the LEFT stands {TRAINEE} "
    f"On the RIGHT, standing on the same ground line and drawn clearly TALLER "
    f"than the figure, is {COINS} "
    f"The frame contains exactly ONE figure. "
    f"{FIG} {RES} {SPARSE} {FB('golden yellow')} {NOWORDS}"),

(4, f"Signing a contract with no real power to negotiate its terms, "
    f"on a MUTED OLIVE GREEN background. "
    f"On the LEFT stands {PRESIDENT} "
    f"On the RIGHT, facing him, stands {TRAINEE} "
    f"Between the two of them, held up in the air in the middle of the frame with "
    f"no hand holding it, is {CONTRACT} "
    f"The frame contains exactly TWO figures. "
    f"{FIG} {RES} {SPARSE} {FB('muted olive green')} {NOWORDS}"),

(5, f"A promise made from behind a lectern, "
    f"on a DEEP TEAL background. "
    f"On the LEFT stands {PRESIDENT} "
    f"Immediately in front of him and slightly to the right is {LECTERN} "
    f"Above and to the RIGHT of his head floats {BUBBLE('completely empty inside with nothing drawn in it at all')} "
    f"The frame contains exactly ONE figure. "
    f"{FIG} {RES} {SPARSE} {FB('deep teal')} {NOWORDS}"),


(6, f"Leaving the company he'd spent eight years inside, owing it money on the way out, "
    f"on a CHOCOLATE BROWN background. "
    f"On the LEFT, standing beside {DOOR} "
    f"is {TRAINEE} "
    f"On the RIGHT, standing separately on the same ground line, is {COINS} "
    f"The frame contains exactly ONE figure. "
    f"{FIG} {RES} {SPARSE} {FB('chocolate brown')} {NOWORDS}"),

(7, f"The shape of it is backwards from what everyone expects: debuting did not balance anything out, "
    f"on a PALE DUSTY ROSE background. "
    f"In the CENTRE stands {TRAINEE} "
    f"Beside him, resting on the ground line, is {SCALES}, its beam tilted clearly down on the side "
    f"away from him and clearly up on his own side, so the pan nearest him is empty and high in the air. "
    f"The frame contains exactly ONE figure. "
    f"{FIG} {RES} {SPARSE} {FB('pale dusty rose')} {NOWORDS}"),

(8, f"Debuting turning out to be a stop on the way to a bill rather than a finish line, "
    f"on a WARM CREAM background. "
    f"On the LEFT stands {STAGE} "
    f"On the RIGHT, drawn clearly TALLER than the platform, stands {COINS} "
    f"There are no figures anywhere in this scene. "
    f"{FIG} {NOCAST} {SPARSE} {FB('warm cream')} {NOWORDS}"),

(9, f"The one detail to hold onto: across eight years, no real training ever happened, "
    f"on a DEEP PLUM background. "
    f"In the exact CENTRE of the frame stands {TRAINEE}, alone, with a large amount of "
    f"completely empty space around him on every side. There is nothing else drawn anywhere in this "
    f"frame - no object, no second figure, no furniture. The frame contains exactly ONE figure. "
    f"{FIG} {RES} {SPARSE} {FB('deep plum')} {NOWORDS}"),

(10, f"The easy explanation everyone reaches for first, offered but not yet answered, "
     f"on a PALE DUSTY ROSE background. "
     f"On the LEFT stands {TRAINEE} "
     f"Above and to the RIGHT of his head floats {BUBBLE('completely empty inside with nothing drawn in it at all')} "
     f"The frame contains exactly ONE figure. "
     f"{FIG} {RES} {SPARSE} {FB('pale dusty rose')} {NOWORDS}"),

(11, f"Framing it as a simple gamble that didn't pay off, "
     f"on a MUTED OLIVE GREEN background. "
     f"In the CENTRE of the frame, resting side by side on the ground line, are {DICE} "
     f"There are no figures anywhere in this scene. "
     f"{FIG} {NOCAST} {SPARSE} {FB('muted olive green')} {NOWORDS}"),

(12, f"Two very different documents, because the rules are not the same for every trainee, "
     f"on a DEEP PLUM background. "
     f"On the LEFT stands {CONTRACT} "
     f"On the RIGHT, the same height, stands {DOC} "
     f"There are no figures anywhere in this scene. "
     f"{FIG} {NOCAST} {SPARSE} {FB('deep plum')} {NOWORDS}"),

(13, f"No real say in what he is signing, "
     f"on a GOLDEN YELLOW background. "
     f"In the CENTRE stands {TRAINEE} "
     f"Directly above him, drawn much LARGER than he is, taking up most of the upper half of the frame, "
     f"is {CONTRACT} "
     f"The frame contains exactly ONE figure. "
     f"{FIG} {RES} {SPARSE} {FB('golden yellow')} {NOWORDS}"),

(14, f"A comically one-sided negotiation, "
     f"on a CHOCOLATE BROWN background. "
     f"In the CENTRE of the frame stands one single small flat dog shape, a plain SAND BEIGE oval "
     f"body with two small triangular ears and a short tail, standing on its back legs at "
     f"{LECTERN} with one small rounded white mitten paw resting flat on top of {CONTRACT}, "
     f"which sits on the lectern beside it. There are no human figures anywhere in this scene. "
     f"{FIG} {NOCAST} {SPARSE} {FB('chocolate brown')} {NOWORDS}"),

(15, f"Training framed as a bet the two sides are supposedly taking together, "
     f"on a DEEP PLUM background. "
     f"On the LEFT stands {PRESIDENT} "
     f"On the RIGHT stands {TRAINEE} "
     f"Between them, resting on the ground line, is {SCALES}, its beam drawn perfectly level. "
     f"The frame contains exactly TWO figures. "
     f"{FIG} {RES} {SPARSE} {FB('deep plum')} {NOWORDS}"),

(16, f"The partnership that only looks even, "
     f"on a WARM CREAM background. "
     f"On the LEFT stands {PRESIDENT}, drawn clearly TALLER than the figure on the right. "
     f"On the RIGHT stands {TRAINEE}, drawn clearly SHORTER than the figure on the left. "
     f"The frame contains exactly TWO figures. "
     f"{FIG} {RES} {SPARSE} {FB('warm cream')} {NOWORDS}"),

(17, f"Recoupment: the company recovering what it spent, out of the trainee's own future earnings, "
     f"on a PALE DUSTY ROSE background. "
     f"On the LEFT stands {STAGE} "
     f"On the RIGHT stands {PRESIDENT}, with {COINS} resting on the ground line immediately beside him. "
     f"The frame contains exactly ONE figure. "
     f"{FIG} {RES} {SPARSE} {FB('pale dusty rose')} {NOWORDS}"),

(18, f"A cruder arrangement than ordinary recoupment: a contract written by hand, "
     f"on a DEEP PLUM background. "
     f"On the LEFT stands {TRAINEE} "
     f"On the RIGHT, drawn large, is {CONTRACT} "
     f"The frame contains exactly ONE figure. "
     f"{FIG} {RES} {SPARSE} {FB('deep plum')} {NOWORDS}"),

(19, f"A penalty clause, and a figure attached to it before he had even started, "
     f"on a CHOCOLATE BROWN background. "
     f"On the LEFT stands {PRESIDENT} "
     f"On the RIGHT stand {CONTRACT} and, beside it, {COINS} "
     f"The frame contains exactly ONE figure. "
     f"{FIG} {RES} {SPARSE} {FB('chocolate brown')} {NOWORDS}"),

(20, f"Investment costs that turn out to include the company's own overhead, "
     f"on a WARM CREAM background. "
     f"On the LEFT stands {LECTERN} "
     f"On the RIGHT stands {HOUSE} "
     f"There are no figures anywhere in this scene. "
     f"{FIG} {NOCAST} {SPARSE} {FB('warm cream')} {NOWORDS}"),

(21, f"Repaying somebody else's rent instead of his own opportunity, "
     f"on a PALE DUSTY ROSE background. "
     f"On the LEFT stands {TRAINEE} "
     f"On the RIGHT stand {HOUSE} and, beside it, {COINS} "
     f"The frame contains exactly ONE figure. "
     f"{FIG} {RES} {SPARSE} {FB('pale dusty rose')} {NOWORDS}"),

(22, f"A toll the money can't fully account for, "
     f"on a DEEP PLUM background. "
     f"In the exact CENTRE stands {TRAINEE}, small, with a large amount of completely empty space "
     f"around him on every side. Running down through that empty space, from the top edge of the frame "
     f"to the bottom edge, well clear of the figure, is {CRACK} "
     f"The frame contains exactly ONE figure. "
     f"{FIG} {RES} {SPARSE} {FB('deep plum')} {NOWORDS}"),

(23, f"Being told exactly which parts of himself needed fixing, "
     f"on a CHOCOLATE BROWN background. "
     f"In the CENTRE stands {TRAINEE} "
     f"Directly in front of his face, close to his head but not touching it, floats {GLASSES} "
     f"The frame contains exactly ONE figure. "
     f"{FIG} {RES} {SPARSE} {FB('chocolate brown')} {NOWORDS}"),

(24, f"The part of it that can be put into a number, sitting on top of everything that can't, "
     f"on a WARM TERRACOTTA background. "
     f"In the CENTRE of the frame stands one single {COINS} "
     f"There are no figures anywhere in this scene. "
     f"{FIG} {NOCAST} {SPARSE} {FB('warm terracotta')} {NOWORDS}"),

(25, f"An agency signing far more trainees than it will ever put into a group, "
     f"on a PALE DUSTY ROSE background. "
     f"{ROW('The row has SIX positions in it. Only ONE of the six positions, in the middle, holds a solid figure in a SAND BEIGE jacket. The other FIVE positions each hold no solid figure and instead contain ' + ABSENT + '.')} "
     f"{FIG} {NOCAST} {SPARSE} {FB('pale dusty rose')} {NOWORDS}"),

(26, f"The venture-fund logic underneath the whole system: a lot of small losses, one enormous win, "
     f"on a GOLDEN YELLOW background. "
     f"In the CENTRE of the frame is {BARS('The chart has SIX bars. The five bars on the LEFT are all short and the same low height, in SAND BEIGE. The sixth bar, on the far RIGHT, is drawn dramatically taller than the other five, reaching nearly to the top edge of the frame, in WARM CREAM.')} "
     f"There are no figures anywhere in this scene. "
     f"{FIG} {NOCAST} {SPARSE} {FB('golden yellow')} {NOWORDS}"),

(27, f"A great model for the fund, considerably less fun for the one who is just a short bar on the chart, "
     f"on a PALE DUSTY ROSE background. "
     f"In the CENTRE of the frame stands {TRAINEE}, small, directly beneath one of the short bars in "
     f"{BARS('The chart has SIX bars, all the same low height, arranged in a row above the figure, in a mix of SAND BEIGE and WARM CREAM.')} "
     f"The frame contains exactly ONE figure. "
     f"{FIG} {RES} {SPARSE} {FB('pale dusty rose')} {NOWORDS}"),

(28, f"Eight years that cannot be given back, a debut that came too late, a lawsuit, and a very large debt, "
     f"on a DEEP PLUM background. "
     f"On the LEFT stands {TRAINEE} "
     f"On the RIGHT stand {COINS}, drawn very tall, and beside it {DOC} "
     f"The frame contains exactly ONE figure. "
     f"{FIG} {RES} {SPARSE} {FB('deep plum')} {NOWORDS}"),

(29, f"The company's own lawsuit, filed only after he spoke about what happened, "
     f"on a CHOCOLATE BROWN background. "
     f"On the LEFT stands {DOC} "
     f"On the RIGHT stands {GAVEL} "
     f"There are no figures anywhere in this scene. "
     f"{FIG} {NOCAST} {SPARSE} {FB('chocolate brown')} {NOWORDS}"),

(30, f"A complication worth sitting with before writing the whole industry off, "
     f"on a WARM CREAM background. "
     f"In the exact CENTRE of the frame floats {QMARK} "
     f"There are no figures anywhere in this scene. "
     f"{FIG} {NOCAST} {SPARSE} {FB('warm cream')} {NOWORDS}"),

(31, f"Bigger agencies more often treating training as an investment rather than a personal debt, "
     f"on a PALE DUSTY ROSE background. "
     f"On the LEFT stands {STAGE}, drawn large. "
     f"On the RIGHT stands {DOC}, with no coins anywhere near it. "
     f"There are no figures anywhere in this scene. "
     f"{FIG} {NOCAST} {SPARSE} {FB('pale dusty rose')} {NOWORDS}"),

(32, f"His own situation sitting much closer to the small end of that spectrum, "
     f"on a CHOCOLATE BROWN background. "
     f"On the LEFT stands {TRAINEE} "
     f"On the RIGHT stands one single small flat STAGE, drawn clearly SMALLER than an ordinary "
     f"platform would be, about half the usual size, with wobbly black outlines. "
     f"The frame contains exactly ONE figure. "
     f"{FIG} {RES} {SPARSE} {FB('chocolate brown')} {NOWORDS}"),

(33, f"Less oversight, more room for a contract to go badly for one person specifically, "
     f"on a DEEP PLUM background. "
     f"In the CENTRE of the frame stands {CONTRACT} "
     f"Running down through the empty space beside it, from the top edge of the frame to the bottom "
     f"edge, is {CRACK} "
     f"There are no figures anywhere in this scene. "
     f"{FIG} {NOCAST} {SPARSE} {FB('deep plum')} {NOWORDS}"),

(34, f"A ceiling the system eventually put on how long a contract could run, "
     f"on a WARM TERRACOTTA background. "
     f"In the CENTRE of the frame stands {ARCH} "
     f"There are no figures anywhere in this scene. "
     f"{FIG} {NOCAST} {SPARSE} {FB('warm terracotta')} {NOWORDS}"),

(35, f"A group of artists taking a much longer contract to court, and winning, "
     f"on a MUTED OLIVE GREEN background. "
     f"{ROW('The row has THREE positions in it, each holding a solid figure: one in a SAND BEIGE jacket, one in a WARM CREAM jacket and one in an OATMEAL jacket, all facing the viewer.')} "
     f"In front of the row, resting on the ground line, is {GAVEL} "
     f"{FIG} {NOCAST} {SPARSE} {FB('muted olive green')} {NOWORDS}"),

(36, f"A ruling that led regulators to put a limit on how long any contract could run, "
     f"on a GOLDEN YELLOW background. "
     f"On the LEFT stands {GAVEL} "
     f"On the RIGHT stands {DOC} "
     f"There are no figures anywhere in this scene. "
     f"{FIG} {NOCAST} {SPARSE} {FB('golden yellow')} {NOWORDS}"),

(37, f"A protection that only ever started once a debut had already happened, "
     f"on a GOLDEN YELLOW background. "
     f"On the LEFT, standing on {STAGE}, is one single figure in a SAND BEIGE jacket. "
     f"On the RIGHT, standing on the bare ground line with no platform under it, is {ABSENT} "
     f"The frame contains exactly ONE solid figure. "
     f"{FIG} {NOCAST} {SPARSE} {FB('golden yellow')} {NOWORDS}"),

(38, f"The exact years the protection never reached, "
     f"on a DEEP PLUM background. "
     f"In the CENTRE of the frame, standing inside {GAP}, is {TRAINEE} "
     f"The frame contains exactly ONE figure. "
     f"{FIG} {RES} {SPARSE} {FB('deep plum')} {NOWORDS}"),

(39, f"A different regulator, much later, finally aiming a new set of rules at trainees themselves, "
     f"on a WARM CREAM background. "
     f"On the LEFT stands {CAL} "
     f"On the RIGHT stands {DOC} "
     f"There are no figures anywhere in this scene. "
     f"{FIG} {NOCAST} {SPARSE} {FB('warm cream')} {NOWORDS}"),

(40, f"New protections with an actual deadline attached, instead of a vague promise, "
     f"on a PALE DUSTY ROSE background. "
     f"On the LEFT stands {DOC} "
     f"On the RIGHT stands {CLOCK} "
     f"There are no figures anywhere in this scene. "
     f"{FIG} {NOCAST} {SPARSE} {FB('pale dusty rose')} {NOWORDS}"),

(41, f"A trainee's right to stay in school, and a required officer to watch over it, "
     f"on a CHOCOLATE BROWN background. "
     f"On the LEFT stands {DESK} "
     f"On the RIGHT stands {BADGE} "
     f"There are no figures anywhere in this scene. "
     f"{FIG} {NOCAST} {SPARSE} {FB('chocolate brown')} {NOWORDS}"),

(42, f"A list of new protections that reads like a direct answer to one specific story, "
     f"on a DEEP PLUM background. "
     f"On the LEFT stands {DOC} "
     f"On the RIGHT, the same height, stands {CONTRACT} "
     f"There are no figures anywhere in this scene. "
     f"{FIG} {NOCAST} {SPARSE} {FB('deep plum')} {NOWORDS}"),

(43, f"Common enough, across a great many trainees, to become a policy problem, "
     f"on a WARM TERRACOTTA background. "
     f"{ROW('The row has SIX positions in it, each holding a solid figure in a different colour from this list: SAND BEIGE, WARM CREAM, OATMEAL, PALE STONE, SOFT KHAKI and DUSTY LAVENDER, all facing the viewer.')} "
     f"Above the row, centred, floats {CONTRACT} "
     f"{FIG} {NOCAST} {SPARSE} {FB('warm terracotta')} {NOWORDS}"),

(44, f"A recommended template rather than a binding law, with nothing forcing anyone to use it, "
     f"on a MUTED OLIVE GREEN background. "
     f"On the LEFT stands {DOC} "
     f"On the RIGHT, drawn small and resting flat on its side on the ground line rather than standing "
     f"upright, is {GAVEL} "
     f"There are no figures anywhere in this scene. "
     f"{FIG} {NOCAST} {SPARSE} {FB('muted olive green')} {NOWORDS}"),

(45, f"Exactly the gap that let one handwritten penalty clause happen in the first place, "
     f"on a GOLDEN YELLOW background. "
     f"On the LEFT stands {CONTRACT} "
     f"On the RIGHT stands {COINS} "
     f"There are no figures anywhere in this scene. "
     f"{FIG} {NOCAST} {SPARSE} {FB('golden yellow')} {NOWORDS}"),

(46, f"The far more common ending: no debt, and no redemption story either, "
     f"on a CHOCOLATE BROWN background. "
     f"In the CENTRE of the frame stands {COACH}, alone. "
     f"The frame contains exactly ONE figure. "
     f"{FIG} {RES} {SPARSE} {FB('chocolate brown')} {NOWORDS}"),

(47, f"Years of full-time training at one of the country's largest agencies, on the team considered ready to debut, "
     f"on a PALE DUSTY ROSE background. "
     f"On the LEFT stands {COACH} "
     f"On the RIGHT stands {STAGE} "
     f"The frame contains exactly ONE figure. "
     f"{FIG} {RES} {SPARSE} {FB('pale dusty rose')} {NOWORDS}"),

(48, f"Choosing to leave, deliberately, rather than the plan collapsing around him, "
     f"on a WARM CREAM background. "
     f"In the CENTRE of the frame, standing beside {DOOR}, is {COACH} "
     f"The frame contains exactly ONE figure. "
     f"{FIG} {RES} {SPARSE} {FB('warm cream')} {NOWORDS}"),

(49, f"The industry favouring a particular type each year, more than it favours raw talent, "
     f"on a CHOCOLATE BROWN background. "
     f"{ROW('The row has FIVE positions in it. FOUR of the five positions, evenly spaced across the row, each hold a solid figure wearing an identical SAND BEIGE jacket. The fifth position, standing apart and slightly forward of the row rather than in line with it, holds ' + COACH + '.')} "
     f"{FIG} {RES} {SPARSE} {FB('chocolate brown')} {NOWORDS}"),

(50, f"Moving on before it was too late, and going back to an ordinary classroom instead, "
     f"on a DEEP PLUM background. "
     f"On the LEFT stands {DESK} "
     f"On the RIGHT, walking away from it toward the right edge of the frame, is {COACH} "
     f"The frame contains exactly ONE figure. "
     f"{FIG} {RES} {SPARSE} {FB('deep plum')} {NOWORDS}"),

(51, f"A few years spent coaching other people's trainees, then an entirely ordinary job, "
     f"on a PALE DUSTY ROSE background. "
     f"On the LEFT stands {COACH} "
     f"On the RIGHT stands {BOX} "
     f"The frame contains exactly ONE figure. "
     f"{FIG} {RES} {SPARSE} {FB('pale dusty rose')} {NOWORDS}"),

(52, f"A completely ordinary life that nobody ever makes a video about, "
     f"on a WARM CREAM background. "
     f"In the exact CENTRE of the frame stands {COACH}, alone, with a large amount of completely "
     f"empty space around him on every side and nothing else drawn anywhere in the frame. "
     f"The frame contains exactly ONE figure. "
     f"{FIG} {RES} {SPARSE} {FB('warm cream')} {NOWORDS}"),

(53, f"Coming back to the one detail worth holding onto: across eight full years, no real training, "
     f"on a DEEP PLUM background. "
     f"In the exact CENTRE of the frame stands {TRAINEE}, alone, with a large amount of "
     f"completely empty space around him on every side and nothing else drawn anywhere in the frame. "
     f"The frame contains exactly ONE figure. "
     f"{FIG} {RES} {SPARSE} {FB('deep plum')} {NOWORDS}"),

(54, f"What he was actually being billed for: the president's own preaching, "
     f"on a CHOCOLATE BROWN background. "
     f"On the LEFT stands {PRESIDENT}, standing behind {LECTERN} "
     f"Above and to the RIGHT of his head floats {BUBBLE('completely empty inside with nothing drawn in it at all')} "
     f"The frame contains exactly ONE figure. "
     f"{FIG} {RES} {SPARSE} {FB('chocolate brown')} {NOWORDS}"),

(55, f"Charging a steep hourly rate for lectures, and delivering a great many hours of them, "
     f"on a PALE DUSTY ROSE background. "
     f"On the LEFT stands {PRESIDENT}, standing behind {LECTERN} "
     f"On the RIGHT stands {CLOCK} "
     f"The frame contains exactly ONE figure. "
     f"{FIG} {RES} {SPARSE} {FB('pale dusty rose')} {NOWORDS}"),

(56, f"The arithmetic of billing trainees that same rate, week after week, for eight years, "
     f"on a WARM CREAM background. "
     f"On the LEFT stands {PRESIDENT}, standing behind {LECTERN} "
     f"On the RIGHT stand {COINS}, drawn very tall, with {CAL} resting beside it on the ground line. "
     f"The frame contains exactly ONE figure. "
     f"{FIG} {RES} {SPARSE} {FB('warm cream')} {NOWORDS}"),

(57, f"Not the price of an opportunity, and not the price of coaching that failed, "
     f"on a DEEP PLUM background. "
     f"On the LEFT stands {COINS}, drawn very tall. "
     f"On the RIGHT stands one single small flat STAGE, drawn clearly SMALLER than the stack of "
     f"coins beside it. "
     f"There are no figures anywhere in this scene. "
     f"{FIG} {NOCAST} {SPARSE} {FB('deep plum')} {NOWORDS}"),

(58, f"Kept on the roster just in case, for eight years, with no obligation on the other side, "
     f"on a WARM CREAM background. "
     f"On the LEFT stands {TRAINEE} "
     f"On the RIGHT, the same height, stands {ABSENT} "
     f"The frame contains exactly ONE figure. "
     f"{FIG} {RES} {SPARSE} {FB('warm cream')} {NOWORDS}"),

(59, f"A bill, in the end, for the privilege of being lectured at, "
     f"on a PALE DUSTY ROSE background. "
     f"On the LEFT stands {TRAINEE}, drawn small. "
     f"On the RIGHT stand {COINS} and {LECTERN}, both drawn clearly LARGER than the figure. "
     f"The frame contains exactly ONE figure. "
     f"{FIG} {RES} {SPARSE} {FB('pale dusty rose')} {NOWORDS}"),

(60, f"Nobody sitting him down to explain the different ways this could end, "
     f"on a WARM CREAM background. "
     f"In the CENTRE stands {TRAINEE} "
     f"Directly above him, drawn much LARGER than he is, is {CONTRACT} "
     f"The frame contains exactly ONE figure. "
     f"{FIG} {RES} {SPARSE} {FB('warm cream')} {NOWORDS}"),

(61, f"Two very different endings to the same basic deal, standing side by side, "
     f"on a CHOCOLATE BROWN background. "
     f"On the LEFT stands {TRAINEE} "
     f"On the RIGHT stands {COACH} "
     f"The frame contains exactly TWO figures. "
     f"{FIG} {RES} {SPARSE} {FB('chocolate brown')} {NOWORDS}"),

(62, f"A third ending, and a much younger start, "
     f"on a DEEP PLUM background. "
     f"In the CENTRE of the frame stands {WRITER} "
     f"On either side of her, evenly spaced, stand two unnamed figures in DUSTY LAVENDER "
     f"jackets, representing the size of the agency around her. "
     f"The frame contains exactly THREE figures. "
     f"{FIG} {RES} {SPARSE} {FB('deep plum')} {NOWORDS}"),

(63, f"A decade of hearing the same thing, then a contract that simply expired, "
     f"on a PALE DUSTY ROSE background. "
     f"On the LEFT stands {WRITER} "
     f"Above and to the RIGHT of her head floats {BUBBLE('completely empty inside with nothing drawn in it at all')} "
     f"The frame contains exactly ONE figure. "
     f"{FIG} {RES} {SPARSE} {FB('pale dusty rose')} {NOWORDS}"),

(64, f"Years later, the ending the industry loves most of all, "
     f"on a WARM CREAM background. "
     f"On the LEFT stands {WRITER} "
     f"On the RIGHT stands {TROPHY} "
     f"The frame contains exactly ONE figure. "
     f"{FIG} {RES} {SPARSE} {FB('warm cream')} {NOWORDS}"),

]
