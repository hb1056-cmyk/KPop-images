# -*- coding: utf-8 -*-
"""Build 03-scenes.md, and refuse to build it if any audit fails."""
import sys, re, os, json, ast
sys.path.insert(0, sys.path[0] or '.')
import scenes, clauses
S = scenes.S
HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(PROJ))

_src = open(os.path.join(HERE, 'scenes.py')).read()
_doc = ast.get_docstring(ast.parse(_src))
if _doc:
    _src = _src.replace(_doc, "", 1)
SRC = "\n".join(l for l in _src.splitlines() if not l.lstrip().startswith('#'))
assert 'add(' in SRC

def norm(s):
    return " ".join(s.split())

# ---- structural ----
assert [n for n, _ in S] == list(range(1, len(S) + 1)), "scene numbers not contiguous"
chunks = json.load(open(os.path.join(PROJ, '03-chunks.json')))
assert chunks['count'] == len(S), f"chunker says {chunks['count']}, doc has {len(S)}"
assert chunks['step'] == 10.0
def mmss(n):
    s = (n - 1) * 10
    return f"{s//60}:{s%60:02d}"
LABEL = {n: mmss(n) for n, _ in S}
STEM = {w['n']: w['stem'] for w in chunks['windows']}
for n, _ in S:
    assert STEM[n].split('_', 1)[1] == LABEL[n].replace(':', '-'), f"scene {n} label mismatch"

# ---- inheritance ----
def extract(path, var):
    s = open(path).read()
    m = re.search(r'^(' + var + r' *=|def ' + var + r'\()', s, re.M)
    assert m, f"{var} not found in {path}"
    i = s.find("\n\n", m.start())
    return s[m.start(): i if i != -1 else len(s)].rstrip()

MINE = os.path.join(HERE, 'clauses.py')
INHERIT = ('FIG', 'FREE', 'NEAR', 'NOWORDS', 'SPARSE', 'FB', 'BUILDING',
           'ROWOF', 'COUNT_NEIGHBOURS', 'COUNTED')
# Spliced from bts-not-everyone-can, which carries them from jennie-borrowed-cool.
# Both ends are checked: "byte-identical" against one copy only means identical
# to one copy.
for parent in ('bts-not-everyone-can', 'jennie-borrowed-cool'):
    p = os.path.join(ROOT, 'projects', parent, 'gen', 'clauses.py')
    assert os.path.exists(p), f"the project the house clauses came from is missing: {parent}"
    for var in INHERIT:
        assert extract(MINE, var) == extract(p, var), f"{var} differs from {parent}"

house = 0
for other in ('minho-the-long-way-around', 'jonghyun-permission-songs',
              'ejae-the-fit-test', 'key-second-stage'):
    p = os.path.join(ROOT, 'projects', other, 'gen', 'clauses.py')
    if not os.path.exists(p):
        continue
    for var in ('FIG', 'SPARSE'):
        assert extract(MINE, var) == extract(p, var), f"{var} differs from {other}"
        house += 1
assert house >= 4, f"only {house} house-clause comparisons ran"

# ============================================================================
# THE MECHANISM SIBLING. This is the audit that matters most in this project.
#
# SEVENTEEN is new to this channel. PROTEST TRUCKS AT HYBE are not:
# projects/dating-silence-dividend is a shipped video that spends roughly a
# third of its runtime on them, reserves CORAL RED for the protest truck, and
# draws the LED panel alone filling most of the frame with rows of black lines
# standing in for text. This video is a different argument about the same
# object, which is legitimate - but "legitimate" is a judgement and judgements
# do not survive a rewrite, so the separation is mechanical in three directions.
# ============================================================================
SIB = os.path.join(ROOT, 'projects', 'dating-silence-dividend')
SIB_SCRIPT = os.path.join(SIB, '01-script.txt')
SIB_SCENES = os.path.join(SIB, '03-scenes.md')
assert os.path.exists(SIB_SCRIPT) and os.path.exists(SIB_SCENES), (
    "the mechanism sibling's files are missing, so this project's separation from "
    "it cannot be checked; do not build until they are back")
_sib = open(SIB_SCENES, errors='replace').read().lower()
assert 'coral red' in _sib and 'truck' in _sib, (
    "dating-silence-dividend no longer reserves coral red for a truck, so the "
    "comments in clauses.py and the separation below are describing a file that "
    "has changed; re-read it before trusting this audit")

# 1. THE ARGUMENT. The sibling's spine is the economics of silence around
#    dating. This one's is who is permitted to be looked at. If the narration
#    has drifted into reusing the sibling's evidence, the two videos are the
#    same video.
MY_SCRIPT = open(os.path.join(PROJ, '01-script.txt')).read().lower()
SIB_ARGUMENT = ('silence dividend', 'dating ban', 'cost center', 'cost centre',
                'renewable asset', 'karina', 'jae-wook', 'jungkook', 'winkook',
                'silence is cheaper', 'couple tattoo')
drift = [t for t in SIB_ARGUMENT if t in MY_SCRIPT]
assert not drift, ("01-script.txt reuses the shipped sibling video's argument: "
                   + repr(drift) + " - see 01-factcheck.md")

# 2. THE COLOUR. The sibling's truck is CORAL RED and it is the only coral thing
#    in that video. A second video with a red protest truck in it is the same
#    video, so coral is barred here outright - in the clauses, in the scene
#    prose and on the cast list.
assert not hasattr(clauses, 'CORAL'), "a CORAL constant is defined; that is the sibling's colour"
assert 'CORAL RED' not in clauses.RESERVED_NAMES
# THE COLOUR SCAN RUNS OVER AUTHORED() TEXT, FOR THE REASON THIS REPO KEEPS
# REDISCOVERING. The inherited NEAR list is the string "red, coral, salmon,
# scarlet, ..." and RES() and NOCAST() interpolate it IN ORDER TO FORBID every
# colour in it. A raw-body scan for 'coral' therefore fires on the clause whose
# whole job is keeping coral out of the frame, which it did on scene 2 the first
# time this audit ran. The scan is deferred to the AUTHORED() section below, and
# the constants are checked here instead - every clause this project defines,
# with the three that legitimately name the forbidden list excluded by name.
_NEAR_USERS = {'NEAR', 'RES', 'NOCAST'}
for _name, _v in vars(clauses).items():
    if _name.startswith('_') or _name in _NEAR_USERS or not isinstance(_v, str):
        continue
    assert 'coral' not in _v.lower(), f"clauses.{_name} names coral, the sibling video's colour"

# 3. THE COMPOSITION. The sibling's signature frame is the panel drawn ALONE,
#    filling most of the image. There is no clause in this project that draws
#    the panel on its own: the word exists only inside TRUCK, TRUCKS() and
#    TRUCK_SECOND. Asserted over AUTHORED() text below, once that exists,
#    because the inherited FB clause legitimately contains the word "panel" -
#    it forbids drawing the illustration as one - and a scan that fires on the
#    clause doing the enforcing is the mistake this repo has made four times.

# ---- THE REPEAT-SUBJECT DIFF, RE-RUN MECHANICALLY ON EVERY BUILD ----
# A subject term has to be one that only a video on THIS subject would contain.
# "truck" is deliberately NOT one: the sibling has it, which is the whole point
# of the audit above, and a term that fires on the thing being separated from
# carries no signal. "hybe" is not one either - it appears in fourteen other
# projects as a passing label mention.
SUBJECT_TERMS = ('seventeen fans', 'backup dancer', 'back-up dancer', 'carats',
                 'pledis', 'woozi', 'woojee', 'enhypen', 'badvillain',
                 'street woman fighter', 'paid-for gaze')
ALLOWED_PASSING = set()
leaks = []
projdir = os.path.join(ROOT, 'projects')
for other in sorted(os.listdir(projdir)):
    if other == os.path.basename(PROJ):
        continue
    blob = ""
    for p in (os.path.join(projdir, other, '01-script.txt'),
              os.path.join(projdir, other, 'gen', 'gen_scenes.py')):
        if os.path.exists(p):
            blob += open(p, errors='replace').read().lower()
    for t in SUBJECT_TERMS:
        # Word boundaries, not substrings: 'bini' was inside 'combining' in the
        # previous project and reported a false repeat.
        if re.search(r'\b' + re.escape(t) + r'\b', blob) and (other, t) not in ALLOWED_PASSING:
            leaks.append((other, t))
assert not leaks, ("another project already covers this subject; diff before writing "
                   "a word: " + repr(leaks))

# ---- OTHER PROJECTS' SPINES MUST NOT EXIST ----
BANNED_MOTIFS = {
    'bts-not-everyone-can':  ('TRAYS', 'TRAYS_FIXED', 'DISC', 'DISCS_TWO', 'IN_LEFT',
                              'IN_RIGHT', 'OUTSIDE', 'BOTH'),
    'jennie-borrowed-cool':  ('SLAB', 'SLAB_FIXED', 'TALL', 'SHORT', 'EMBLEM', 'EMBLEM_HAND'),
    'key-dressed-the-song':  ('HANGER', 'HANGER_FIXED', 'HELD_BY_OTHER', 'HELD_BY_NAMED'),
    'key-second-stage':      ('UPPER', 'STAGES_FIXED', 'SEPARATE', 'GONE', 'RESTING', 'STAGE'),
    'minho-shop-window':     ('WINDOW', 'PANE', 'GLASS'),
}
for owner, names in BANNED_MOTIFS.items():
    for banned in names:
        assert not hasattr(clauses, banned), f"{banned} is defined; {owner} owns that motif"
        # Scan for a REFERENCE, not for the English word: a clauses constant can
        # only reach the output through an f-string interpolation, and a loose
        # word-boundary version of this check fired on ordinary prose before.
        assert not re.search(r'\{[^{}]*\b' + banned + r'\b[^{}]*\}', SRC), \
            f"scenes.py interpolates {banned} ({owner})"

def composition(b):
    c = b.split('EVERY FIGURE IS BUILT')[0].split('EVERY OBJECT IS DRAWN')[0]
    return c.split('background.', 1)[-1].split('background with no people in it at all.', 1)[-1]

# PLAIN() AND CROWD() NAME ALL THREE RESERVED COLOURS IN ORDER TO FORBID THEM,
# so any test asking "does this composition name the cast?" fires on the clause
# that exists to keep the cast out of it. Cast detection therefore runs over the
# composition with every PLAIN() and CROWD() rendering subtracted first - and
# the subtraction is then CHECKED, below, because a subtraction that silences a
# real detection is worse than the bug it fixes.
_ANON = [clauses.PLAIN(w) for w in ('one', 'two', 'three', 'four', 'five', 'six')]
_ANON += [clauses.CROWD(e) for e in
          ('', ", and about half of the figures in the row are turned to face the truck while "
               "the other half are turned away from it toward the right-hand edge of the picture")]
_ANON = sorted((norm(a) for a in _ANON), key=len, reverse=True)
def cast_comp(b):
    c = composition(b)
    for a in _ANON:
        c = c.replace(a, " ")
    return c

# THE SUBTRACTION IS EXHAUSTIVE. If a PLAIN() or CROWD() variant used by a scene
# is missing from _ANON, its reserved-colour ban survives into cast_comp() and
# the scene is read as naming the cast. This catches that at build time.
for n, b in S:
    assert "anonymous background figures" not in cast_comp(b), (
        f"scene {n} uses a PLAIN()/CROWD() variant that _ANON does not list, so cast "
        f"detection is reading the clause that forbids the cast")

# ---- scanning scope ----
_CONSTS = sorted((norm(v) for v in vars(clauses).values()
                  if isinstance(v, str) and len(v) > 40), key=len, reverse=True)
def bgof(b):
    m = re.search(r'THE ([A-Z ]+?) BACKGROUND IS EDGE-TO-EDGE', b)
    assert m, "no parseable background"
    return m.group(1).strip()
bgs = [bgof(b) for _, b in S]
_GEN = [clauses.FB(c) for c in [b.lower() for b in set(bgs)]]
_GEN += [clauses.RES(), clauses.NOCAST(), clauses.NOOBJ(), clauses.NOOBJ(True), clauses.CIRCLE,
         clauses.CIRCLE_FIXED, clauses.EDGE, clauses.MEMBER_IN, clauses.DANCER_IN,
         clauses.BOTH_IN, clauses.EMPTY, clauses.TRUCK, clauses.TRUCK_SECOND,
         clauses.BUBBLE, clauses.MEMBER, clauses.DANCER, clauses.SAME_TRUCK,
         clauses.BUILDING]
_GEN += [clauses.BUILDINGS(w) for w in ('two', 'three', 'four')]
_GEN += [clauses.TRUCKS(w) for w in ('two', 'three', 'four')]
_GEN += [clauses.MEMBERS(w) for w in ('two', 'three', 'four', 'five', 'six')]
_GEN += [clauses.FANS(w) for w in ('one', 'two', 'three', 'four')]
_GEN += [clauses.DANCERS(w) for w in ('two', 'three', 'four')]
_GEN += [clauses.SLOTS(w, t) for w in ('two', 'three')
         for t in (None, 'the right-hand bar')]
_GEN += [clauses.ROWOF('many')] + _ANON
# LONGEST FIRST, AND THIS IS NOT A TIDY-UP. ROWOF('many') is a PREFIX of
# CROWD(), so subtracting the short one first leaves CROWD()'s tail behind - and
# that tail is the sentence "not one of them wears SLATE BLUE, DEEP MAGENTA or
# SCARLET RED", which says the words "dancer" and "member" in order to forbid
# them. Scene 7 was reported as leaking 'dancer' in its own prose on exactly
# that. Sorting by length makes every subtraction eat the largest clause that
# matches, so no clause can be left half-removed by another.
_SUBTRACT = sorted({norm(g) for g in _GEN} | set(_CONSTS), key=len, reverse=True)
def AUTHORED(b):
    for c in _SUBTRACT:
        b = b.replace(c, " ")
    return b
assert sum(len(AUTHORED(b).split()) for _, b in S) > 400, "AUTHORED() left almost nothing"

# THE SIBLING'S COMPOSITION, over the authored prose. The panel may only reach
# the output through a truck constant, so after subtraction the word must be
# gone entirely - which is what proves no scene rebuilds the panel-alone frame
# in its own words.
for n, b in S:
    scan = AUTHORED(b).lower()
    assert 'panel' not in scan, (
        f"scene {n} writes the panel in its own prose; the panel may only reach a "
        f"frame through TRUCK, TRUCKS() or TRUCK_SECOND, which is what keeps this "
        f"project clear of dating-silence-dividend's panel-alone frame")
    for w in ('led screen', 'billboard', 'screen'):
        assert w not in scan, f"scene {n} names a {w!r}; the panel is blank and unnamed here"
    # Deferred from the sibling-colour section above: coral may not appear in
    # any authored prose, now that the clauses that forbid it are subtracted.
    assert 'coral' not in scan, \
        f"scene {n} uses coral in its own prose, which is the sibling video's truck"
    for w in ('slab', 'hanger', 'hook', 'rail', 'platform', 'shop window', 'pane',
              'tray', 'trays', 'shelf', 'shelves'):
        assert not re.search(r'\b' + w + r'\b', scan), \
            f"scene {n} rebuilds another project's motif in prose ({w})"
# AND NO FRAME DRAWS THE PANEL LARGE. The sibling's frame is the panel filling
# the image; this checks the whole prompt, not just the authored part, because
# a constant could acquire the phrasing too.
for n, b in S:
    assert not re.search(r'panel[^.]{0,80}(drawn (very )?large|filling)', b, re.I), \
        f"scene {n} draws the panel large, which is the sibling video's frame"

# ---- the reserved-colour guard ----
RES, NOCAST, NOOBJ = clauses.RES(), clauses.NOCAST(), clauses.NOOBJ()
for colour in clauses.RESERVED_NAMES:
    assert colour in RES, f"RES() does not reserve {colour}"
    assert colour.lower() in NOCAST, f"NOCAST() does not ban {colour}"
    assert colour.lower() not in clauses.FREE.lower(), f"{colour} is on the free list"
for stale in ('CORAL RED', 'MUTED TEAL', 'DEEP INDIGO', 'GRASS GREEN', 'MUTED GOLD',
              'BURNT ORANGE', 'DUSTY PLUM', 'PEARL AQUA'):
    assert stale not in RES, f"RES() reserves {stale}, which nobody here wears"
# MUTED TEAL in particular: it was the first choice for the accent and was
# dropped because a slate blue at (110,130,170) satisfies the teal predicate, so
# the member's own colour would have been unchecked. If it ever comes back, read
# the comment in clauses.py first.
assert 'MUTED TEAL' not in " ".join(b for _, b in S), \
    "muted teal is back, and it matches the slate predicate; see clauses.py"

# EVERY CAST COLOUR AND EVERY OBJECT COLOUR MUST BE TESTABLE BY check_frames.py.
checker = open(os.path.join(ROOT, 'bin', 'check_frames.py')).read()
for colour in clauses.RESERVED_NAMES + [clauses.COMPANY, clauses.ACCENT]:
    assert f"'{colour}'" in checker, \
        f"bin/check_frames.py has no predicate for {colour}; the frame check would be blind to it"
assert "'CHARCOAL GRAPHITE GREY ground line'" in checker, \
    "check_frames.py does not know the ground line, so charcoal-only frames are unchecked"
# WARM OCHRE's MARKS entry is a JACKET, and nobody in this project wears ochre.
# Without an object entry the accent colour would be required in no frame and
# tested in none - the same hole as the missing coral predicate and the
# singular gold disc.
assert "'WARM OCHRE circle'" in checker, \
    ("check_frames.py has no object entry for the ochre circle, so the device's own "
     "colour would be unchecked in every frame; add it to OCHRE_OBJECTS")
assert clauses.ACCENT.replace('WARM OCHRE', 'WARM OCHRE') and \
    "SMALL_OBJECT_COLOURS = {'MUTED GOLD'}" in checker, \
    ("WARM OCHRE has been added to SMALL_OBJECT_COLOURS. The circle is a LARGE "
     "object and those thresholds were measured on a disc a hundredth of a frame "
     "wide, so it would be judged against the wrong bar in every frame")

body_of = dict(S)
FIG_HEAD = "EVERY FIGURE IS BUILT THE SAME WAY"

for n, b in S:
    comp = cast_comp(b)
    if "no people in it at all" not in b:
        assert FIG_HEAD in b, f"scene {n} has figures but no FIG"
        named = any(c in comp for c in clauses.RESERVED_NAMES)
        if named:
            assert "RESERVED COLOURS" in b, f"scene {n} names cast, no RES"
            assert "contains NO named cast member" not in b, f"scene {n} names cast and denies it"
        else:
            assert "contains NO named cast member" in b, f"scene {n} unnamed figures, no NOCAST"
    else:
        assert FIG_HEAD not in b, f"scene {n} says no people but carries FIG"
        assert "RESERVED COLOURS" not in b, f"scene {n} no people, carries RES"
        assert "There are no people in this drawing" in b, f"scene {n} has no people and no NOOBJ"
        for c in clauses.RESERVED_NAMES:
            assert c not in comp, f"scene {n} says no people but uses {c}"

for n, b in S:
    assert "EVERY OBJECT IS DRAWN FLAT AND SIMPLE" in b, f"scene {n} missing SPARSE"
    assert "BACKGROUND IS EDGE-TO-EDGE" in b, f"scene {n} missing FB"
    assert clauses.NOWORDS in b, f"scene {n} missing NOWORDS"

# ---- backgrounds ----
FREE_COLOURS = [c.strip().upper() for c in clauses.FREE.split(',')]
for n, b in S:
    bg = bgof(b)
    assert bg in FREE_COLOURS, f"scene {n} background {bg} is not on the free list"
    assert bg not in clauses.RESERVED_NAMES, f"scene {n} background {bg} is reserved"
    comp = composition(b)
    assert not re.search(r'\b' + re.escape(bg) + r'\b', comp), \
        f"scene {n}: an object is {bg} and so is the background"
same = [i + 1 for i in range(len(bgs) - 1) if bgs[i] == bgs[i + 1]]
assert not same, f"scenes {same} share a background with the next scene"

# ---- the no-circle ban ----
#
# AN "X BELONGS ONLY TO Y" SENTENCE NAMES Y, AND A FRAME WITH NO Y DRAWS ONE.
# NOOBJ() used to tell every people-free frame that WARM OCHRE belongs only to
# "the large flat circle on the ground", in order to keep the accent off
# everything else. In a scene with no circle that was the only mention of a
# circle in the prompt, and it read as a statement that one was there: scene 1
# and scene 76 each came back with a large ochre circle nothing had asked for,
# at 20.3% and 22.2% of frame. So NOOBJ() now takes the circle's presence as an
# argument, and which variant each frame gets is audited rather than trusted.
BAN = "THERE IS NO LARGE FLAT CIRCLE ON THE GROUND IN THIS DRAWING"
HAS = "which this scene does draw"
for n, b in S:
    people_free = "no people in it at all" in b
    device = norm(clauses.CIRCLE) in b   # derived from the prompt, not from the declared set
    assert not (BAN in b and HAS in b), f"scene {n} both denies and claims the circle"
    if people_free and not device:
        assert BAN in b, f"scene {n} is people-free with no device and does not ban the circle"
    if people_free and device:
        assert HAS in b, f"scene {n} is a people-free device frame and does not claim the circle"
        assert BAN not in b, f"scene {n} draws the circle and bans it in the same prompt"
    if not people_free:
        assert BAN not in b, f"scene {n} has figures and carries the people-free circle ban"
# And no frame that bans the circle may draw one.
for n, b in S:
    if BAN in b:
        assert norm(clauses.CIRCLE) not in b, f"scene {n} bans the circle and draws it"

# ============================================================================
# THE DEVICE: one circle, and who is standing in it
# ============================================================================
circ = [n for n, b in S if norm(clauses.CIRCLE) in b]
assert len(circ) >= 20, f"only {len(circ)} device frames; the spine is too thin"
for n in circ:
    b = body_of[n]
    assert norm(clauses.CIRCLE_FIXED) in b, f"scene {n} draws the circle without the invariant"
    # THE EDGE RULE IS THE ONE THAT MAKES THE DEVICE LEGIBLE. A figure straddling
    # the outline is the only way the drawing could fail to answer the question
    # the frame is asking, so it is required in every device frame, including the
    # ones with nobody in them - where it is what stops a bystander being drawn
    # on the rim.
    assert norm(clauses.EDGE) in b, f"scene {n} draws the circle without the no-straddling rule"
for n, b in S:
    if norm(clauses.CIRCLE_FIXED) in b:
        assert norm(clauses.CIRCLE) in b, f"scene {n} claims the circle invariant with no circle"
    # the circle lies flat on the ground; it is never held, hung or stood up
    assert not re.search(r'circle (is )?(held|hung|hanging|carried|standing upright|tilted)',
                         b, re.I), f"scene {n} lifts the circle off the ground"

STATES = {'MEMBER_IN': clauses.MEMBER_IN, 'DANCER_IN': clauses.DANCER_IN,
          'BOTH_IN': clauses.BOTH_IN, 'EMPTY': clauses.EMPTY}
def state(n):
    b = body_of[n]
    on = [k for k, v in STATES.items() if norm(v) in b]
    assert len(on) == 1, f"scene {n} states {len(on)} occupancies, not exactly one: {on}"
    return on[0]

assert set(scenes.LAYOUT) == set(circ), \
    "a device frame was built outside addcircle(), so its layout is unrecorded"
# DEVICE_FRAMES is declared by hand because bg() needs it before addcircle() has
# run. It is therefore the one thing in scenes.py that can silently drift, so it
# is checked against the frames addcircle actually built.
assert scenes.DEVICE_FRAMES == set(circ), \
    ("scenes.DEVICE_FRAMES disagrees with the frames addcircle built: "
     f"declared-not-built {sorted(scenes.DEVICE_FRAMES - set(circ))}, "
     f"built-not-declared {sorted(set(circ) - scenes.DEVICE_FRAMES)}")
assert set(scenes.STATE) == set(circ), "a device frame has no recorded state"
for n in circ:
    assert scenes.STATE[n] == state(n), \
        f"scene {n} records state {scenes.STATE[n]} but its prose says {state(n)}"

# THE MEASURED BACKGROUND RULE. Warm taupe is barred on bts-not-everyone-can's
# measurement - the only free colour that renders as a mid-tone, where a pale
# object measures as absent while being plainly visible. Sand beige is barred on
# hue: the ochre predicate needs r-g>40 and g-b>45, which a warm beige ground
# sits close enough to that a large ochre shape on it is the hue-adjacency case.
for n in circ:
    for barred in scenes.DEVICE_BARRED:
        assert barred.upper() not in body_of[n], \
            f"scene {n} puts the ochre circle on {barred}, which it is barred from"

# THE ORDERINGS. Each one says a state cannot appear before the narration has
# earned it, which is the only way the drawing could tell the viewer the answer
# early.
#
# 1. The circle itself. Scene 22 is the window where the narration names the
#    rule: "there is a rule. Let us call it the paid-for gaze."
DEVICE_FIRST = 22
assert min(circ) == DEVICE_FIRST, \
    f"the first circle frame is scene {min(circ)}, not the rule window ({DEVICE_FIRST})"

# 2. DANCER_IN. The dancer alone in the circle is what the competition shows
#    did, and nowhere else: drawn anywhere else it reads as the protest's
#    accusation stated as fact.
DANCER_WINDOW = range(30, 35)
di = sorted(n for n in circ if state(n) == 'DANCER_IN')
assert di, "the dancer is never alone in the circle; the industry change has no picture"
assert all(n in DANCER_WINDOW for n in di), \
    (f"DANCER_IN appears outside the windows where the narration says the show made "
     f"the dancers the subject ({DANCER_WINDOW.start}-{DANCER_WINDOW.stop - 1}): {di}")

# 3. BOTH_IN. Two figures sharing the circle is the industry change, so it
#    cannot appear before the window where the label drops the word backup.
ARTISTS = 33
both = sorted(n for n in circ if state(n) == 'BOTH_IN')
assert both, "the circle is never shared; the change the video is about has no picture"
assert min(both) >= ARTISTS, \
    f"BOTH_IN appears at scene {min(both)}, before the window it is argued at ({ARTISTS})"

# 4. EMPTY. The circle empties exactly when the protest turns on the people it
#    said it was defending. Earlier it would read as nobody caring.
THREAT = 48
empty = sorted(n for n in circ if state(n) == 'EMPTY')
assert empty, "the circle never empties; the last act has no picture"
assert min(empty) >= THREAT, \
    f"the circle empties at scene {min(empty)}, before the protest turns ({THREAT})"

for st in STATES:
    assert any(state(n) == st for n in circ), f"the {st} state is never drawn"

# A device frame with a figure must name the cast: the whole point of the frame
# is WHOSE feet are inside.
for n in circ:
    if FIG_HEAD in body_of[n]:
        assert any(c in cast_comp(body_of[n]) for c in clauses.RESERVED_NAMES), \
            f"scene {n} puts a figure at the circle with no reserved colour on it"

# ---- drift: nine layouts, and consecutive device frames must differ ----
LAY = scenes.LAYOUT
assert set(LAY.values()) == {f'T{i}' for i in range(1, 10)}, \
    f"the nine layouts are not all in use: {sorted(set(LAY.values()))}"
for a, b2 in zip(circ, circ[1:]):
    if b2 == a + 1:
        assert (LAY[a], state(a)) != (LAY[b2], state(b2)), \
            f"scenes {a} and {b2} are consecutive device frames with the same layout and state"
from collections import Counter
spread = Counter(LAY.values())
assert max(spread.values()) <= 6, f"one layout carries too much of the set: {spread}"

# ---- the bookend, and nothing else repeated ----
BOOKEND = (1, 74)
assert body_of[BOOKEND[0]] == body_of[BOOKEND[1]], \
    f"scenes {BOOKEND} are the bookend and their prompts are not byte-identical"
# Text identity is not visual identity: a repeated bookend has needed four
# attempts to render the same picture before now, so the second occurrence still
# gets read by eye like any other frame.
seen = {}
dupes = []
for n, b in S:
    if b in seen and (seen[b], n) != BOOKEND:
        dupes.append((seen[b], n))
    seen.setdefault(b, n)
assert not dupes, f"scenes are byte-identical by accident, not by design: {dupes}"

# ---- the branded windows ----
# Scene 6 holds the channel intro, scenes 75 and 76 the sign-off. Every window
# gets a slot on a fixed grid, but the branded spans are the editor's: no named
# cast and no device.
for n in (6, len(S) - 1, len(S)):
    b = body_of[n]
    assert ("contains NO named cast member" in b
            or "There are no people in this drawing" in b), \
        f"scene {n} is a branded window and must carry no named cast"
    assert norm(clauses.CIRCLE) not in b, f"scene {n} is branded and must not carry the device"

# ---- banned names ----
# TWO LISTS, AND THE SPLIT IS NOT COSMETIC. The first is scanned over the WHOLE
# prompt: proper nouns and event words that no house clause could contain, so a
# hit is always a real leak. The second is scanned over AUTHORED() text only,
# because the inherited clauses legitimately contain some of these words -
# SPARSE names a stage and a trophy as examples of how to draw an object, and FB
# uses the word panel in order to forbid it.
BANNED = [
    "Seventeen", "SEVENTEEN", "HYBE", "Pledis", "PLEDIS", "Carat", "Carats",
    "Woozi", "Woojee", "Joshua", "Mingyu", "ENHYPEN", "Enhypen", "Badvillain",
    "Gabee", "Gah-bee", "Emma", "La Chica", "Belift", "EXO", "SM", "Korea",
    "Korean", "Seoul", "Yongsan", "Incheon", "Herald", "Weverse", "Mnet",
    "K-pop", "Kpop", "idol", "idols", "fandom", "choreography", "backup",
    "backdancer", "comeback", "concert", "protest", "hashtag", "cyberbullying",
    "lawsuit", "military",
]
BANNED_PROSE = ["trophy", "song", "track", "album", "ticket", "stage", "dancer",
                "fan", "fans", "member", "members", "staff", "artist", "artists",
                "microphone", "calendar", "spotlight", "camera"]
for n, b in S:
    for w in BANNED:
        assert not re.search(r'\b' + re.escape(w) + r'\b', b), f"scene {n} leaks {w!r}"
    scan = AUTHORED(b)
    for w in BANNED_PROSE:
        assert not re.search(r'\b' + re.escape(w) + r'\b', scan, re.I), \
            f"scene {n} leaks {w!r} in its own prose"

for n, b in S:
    scan = AUTHORED(b)
    for w in ("child", "children", "kid", "boy", "girl", "teenager", "minor",
              "photograph", "likeness", "real person", "portrait", "face of", "mirror",
              "shirtless", "bare", "naked", "nude", "torso", "chest", "skin",
              "muscle", "physique", "pose", "posing", "sexy", "beautiful",
              "pretty", "attractive", "flag", "map", "weapon", "shield"):
        assert not re.search(r'\b' + w + r'\b', scan, re.I), f"scene {n} contains {w!r}"

for n, b in S:
    if "count them carefully" in b.lower():
        assert re.search(r'not \w+ and not \w+', b), f"scene {n} counts without naming neighbours"

print(f"AUDIT PASSED: {len(S)} scenes, {len(INHERIT)} clauses byte-identical against "
      f"two parents, {house} house-clause comparisons, "
      f"subject diff clean across {len(os.listdir(projdir)) - 1} other projects, "
      f"mechanism-sibling argument, colour and composition scans clean, "
      f"{len(circ)} device frames ({len(di)} DANCER_IN, {len(both)} BOTH_IN first at "
      f"{min(both)}, {len(empty)} EMPTY first at {min(empty)}), "
      f"{len(set(LAY.values()))} layouts, bookend {BOOKEND} identical and nothing else "
      f"repeated, {sum(len(v) for v in BANNED_MOTIFS.values())} foreign motifs absent, "
      f"{len(BANNED)} banned terms scanned")

# ---------------------------------------------------------------- the document
nopeople = [n for n, b in S if "no people in it at all" in b]
nocast_scenes = [n for n, b in S if "contains NO named cast member" in b]
slate = [n for n, b in S if 'SLATE BLUE' in cast_comp(b)]
mag = [n for n, b in S if 'DEEP MAGENTA' in cast_comp(b)]
scar = [n for n, b in S if 'SCARLET RED' in cast_comp(b)]
trucks = [n for n, b in S if norm(clauses.TRUCK) in b or 'box trucks' in b]
def oxford(ns):
    xs = [str(x) for x in ns]
    return ", ".join(xs[:-1]) + " and " + xs[-1] if len(xs) > 1 else (xs[0] if xs else "none")
st_count = {k: sorted(n for n in circ if state(n) == k) for k in STATES}

HEAD = f"""# Scene doc — Seventeen Fans Paid to Decide Who Gets Seen

**Style:** [Style 3](../../styles/style-3.md) — full-colour storybook
**Scene mode:** fixed grid, 10s (see [docs/fixed-grid-mode.md](../../docs/fixed-grid-mode.md))
**Runtime:** {chunks['duration_s']}s · **{len(S)} scenes** · one frame per fixed 10s window

Frame N starts at (N−1)×10 seconds, asserted against `03-chunks.json`.
Generated by `gen/gen_scenes.py`, which refuses to build if any audit fails.
Do not hand-edit; edit `gen/scenes.py`. Negative-tested by `gen/negtest.py`:
**41 of 41 perturbations caught.**

---

## READ THIS FIRST: the subject is new, the mechanism is not

SEVENTEEN has never been covered by this channel. The repeat-subject diff is
clean on the group, on the fandom and on the event, and the generator re-runs it
against all {len(os.listdir(projdir)) - 1} other projects on every build.

**But protest trucks at HYBE are the spine of a shipped video.**
`projects/dating-silence-dividend` ("K-pop's Dating Rule Was Never About
Morality", 81 scenes, August 2026) quotes Karina's truck and Jungkook's trucks
at length, reserves a cast colour — **CORAL RED** — for the protest truck
itself, and its signature frame is **the LED panel drawn alone, filling most of
the image, carrying rows of thick black lines standing in for text**. It also
already delivers this draft's closing observation, that the trucks were
"presented as coming from the whole fandom when they weren't".

That video's thesis is the economics of silence around dating and the trucks are
its evidence. This one's thesis is who is permitted to be looked at and the
trucks are the subject. That is a real difference. It is also a **judgement**,
and judgements do not survive a rewrite, so the separation is **mechanical in
three directions**:

1. **The argument.** The generator greps `01-script.txt` for the sibling's own
   evidence — *silence dividend*, *dating ban*, *cost centre*, *renewable
   asset*, Karina, Lee Jae-wook, Jungkook, *couple tattoo* — and refuses to
   build if this narration has drifted into any of it.
2. **The colour.** **Coral is barred outright**, in the clauses and in the
   prose. A second video with a red protest truck in it is the same video. The
   truck here is **white**. That scan runs over `AUTHORED()` text with every
   clause subtracted first, because the inherited `NEAR` list *is* the string
   "red, coral, salmon, scarlet…" and `RES()` interpolates it **in order to
   forbid it** — a raw scan fired on scene 2 the first time this audit ran,
   which is the read-the-clause-that-forbids-it trap for the fifth time.
3. **The composition.** **There is no clause in this project that draws the
   panel on its own.** The word exists only inside `TRUCK`, `TRUCKS()` and
   `TRUCK_SECOND`, and the audit asserts that after subtraction the word is gone
   from every scene's authored prose — so no frame can rebuild the sibling's
   picture even in its own words. A second check refuses any prompt that draws
   the panel *large* or *filling* the frame. The panel is also **blank**, which
   is both the opposite image and the safer one: `docs/fixed-grid-mode.md`
   records a surface carrying simulated text failing to generate at all across
   twenty scenes of one project.

A tripwire asserts the sibling's files still exist **and still say what these
comments claim they say** — that it reserves coral for a truck — so a future
reader cannot be misled by a file that has since changed.

The device below was chosen under that constraint.

## The device

**ONE CIRCLE ON THE GROUND, AND WHO IS STANDING IN IT.**

The script's spine is a rule nobody writes down, which the video calls the
**paid-for gaze**: a ticket buys a stage on which only the members are worth
looking at. The protesters stated it themselves, in English, on a display —
*love for the staff, money from the fans, fame on the group* — so the thing
being rationed is **attention**, and the argument is about who is permitted
inside it.

So the device is attention drawn as a place: one large flat **warm ochre**
circle lying on the ground, and the question of whose feet are inside it.

| State | Frames | What it says |
|---|---|---|
| `MEMBER_IN` | {len(st_count['MEMBER_IN'])} | the member in the circle, the dancer outside it — the old arrangement, and the protest's demand |
| `DANCER_IN` | {len(st_count['DANCER_IN'])} | the dancer in it, the member outside — what the competition shows did |
| `BOTH_IN` | {len(st_count['BOTH_IN'])} | both of them in it together — the industry change |
| `EMPTY` | {len(st_count['EMPTY'])} | nobody in it — the last act, where the fans turn on the people they said they were defending |

**What the generator enforces, on every build:**

- every device frame carries the circle, the invariant, and **exactly one**
  state;
- **no figure ever stands on the circle's edge.** The `EDGE` clause is required
  in all {len(circ)} device frames, including the empty ones. A figure straddling
  the outline is the only way the drawing could fail to answer the question the
  frame is asking;
- **no circle at all before scene {DEVICE_FIRST}**, the window where the
  narration names the rule, so the device cannot explain itself before it has
  been explained;
- **`DANCER_IN` only in scenes {DANCER_WINDOW.start}–{DANCER_WINDOW.stop - 1}**,
  where the narration says the show pulled dancers out from behind the idols.
  Drawn anywhere else, a dancer alone in the circle reads as the protest's
  accusation stated as fact. It lands at {oxford(st_count['DANCER_IN'])};
- **`BOTH_IN` only from scene {ARTISTS}**, the window where the label drops the
  word *backup*. Two figures sharing the circle is the answer, and drawing it
  earlier gives the answer away;
- **`EMPTY` only from scene {THREAT}**, where the protest turns on the group.
  Earlier it would read as nobody caring. It lands at {oxford(st_count['EMPTY'])};
- a device frame with a figure beside it must name a reserved colour, because
  the whole point of the frame is **whose** feet are inside.

**Why a circle and not a truck, a screen, a spotlight or a stage.** The truck and
the screen are the sibling video's, as above. A stage platform is
`key-second-stage`'s spine. A spotlight is a beam of light, which this flat hand
cannot draw without the shading `SPARSE` forbids. A flat circle on the ground
needs no light source and reads instantly: either a figure's feet are inside the
ring of colour or they are not.

**The drift rule is `bts-not-everyone-can`'s, not `jennie-borrowed-cool`'s.**
That project refused two device frames in a row because its device was one
figure and one object. This one is richer and the argument needs consecutive
frames, so the requirement is that **all nine layouts get used** and that no two
consecutive device frames share **both** their layout and their state.

## The cast

| Role | Colour |
|---|---|
| **The member** | **slate blue** ({len(slate)} scenes) |
| **The dancer** | **deep magenta** ({len(mag)} scenes) |
| **The fans who paid** | **scarlet red** ({len(scar)} scenes) |
| **The company** | **charcoal graphite grey** (buildings, ground line) |
| **Attention** | **warm ochre** (the circle, and nothing else) |

Every one of those was chosen from the set `bin/check_frames.py` already has a
predicate for, **and the audit asserts it** — for the company colour and the
accent too. A cast colour the frame checker cannot test is a cast colour with no
check at all. The three were also checked **pairwise against each other's
predicates** rather than merely for existing, because that file's own comments
record three separate cases of two colours being confused.

**`MUTED TEAL` was the first choice for the accent and was dropped.** A slate
blue at (110,130,170) satisfies teal's `g-r>18`, `b-r>12` and `abs(g-b)<60`, so
the teal predicate matches slate blue and **the member's own colour would have
been unchecked in every frame**. The audit refuses to build if it comes back.

**`MUTED GOLD` was the second choice and was also dropped**, for a different
reason: it is in the checker's `SMALL_OBJECT_COLOURS`, whose thresholds were
measured on a disc a hundredth of a frame wide. This accent is a **large**
circle, so it would have been judged against the wrong bar in every frame. The
audit asserts that set still contains gold only.

**The checker needed extending before this project could be checked at all.**
`WARM OCHRE`'s entry in `MARKS` is *"WARM OCHRE jacket"*, and **nobody here
wears ochre** — so the accent would have been required in no frame and tested in
none. That is the third instance of the hole `CHARCOAL_OBJECTS` and
`GOLD_OBJECTS` each patch one colour at a time, so the three are now one table,
`OBJECT_COLOURS`. Regression-tested against two shipped sets: byte-identical
output on both.

**The truck and the circle are pinned colours.** An object whose colour is not
named takes a reserved colour as soon as no figure in the frame is using it, and
{len(nopeople)} of these {len(S)} frames have no figure in them at all. The truck
is **white**, which is on neither the free list nor the reserved list, so it can
collide with nothing.

## Backgrounds

Six free colours on a fixed rotation, with the device barred from two of them.

- **Warm taupe** is barred on `bts-not-everyone-can`'s measurement: of the six
  free colours it is the only one that renders as a mid-tone (modal luminance
  141–178 against 194–242), which is where a pale object measures as absent
  while being plainly visible to a person.
- **Sand beige** is barred on hue. The ochre predicate needs `r-g>40` and
  `g-b>45`, which a warm beige ground sits close enough to that a large ochre
  shape on it is the hue-adjacency case `docs/prompting.md` records.

Both bars are enforced over the frames `addcircle` actually built, not over the
rotation table. `check_frames.py`'s `CLASH` family for ochre gained those two
backgrounds for the same reason — which suppresses only the *unexpected* test,
never the *missing* one.

**Two backgrounds are overridden by hand, and both are forced by the bookend.**
Scene {BOOKEND[1]} must carry scene {BOOKEND[0]}'s colour because the two bodies
have to be byte-identical; the rotation then gave scene {BOOKEND[1] - 1} that
same colour, which the no-two-adjacent-backgrounds audit refuses, so scene
{BOOKEND[1] - 1} is moved to soft ivory.

## No paper, and no screen full of text

Both of the objects this script naturally wanted are the ones this repo has
recorded as unrenderable. A sheet of paper has failed to generate across two
projects and more than a dozen sends — torn, intact, alone, accompanied,
carrying simulated text or carrying nothing — and a surface covered in lines
standing in for text failed in twenty scenes of a third, because the house
preamble forbids the very thing such an object asks the model to draw. So the
screens here are **blank** and the company speaks through **an empty speech
bubble**: the building-plus-bubble composition that finally rendered when
`onew-longest-way-back`'s lone document could not be generated at all.

## What is deliberately absent

- **`bts-not-everyone-can`** owns **THE TWO TRAYS AND THE DISC**. `TRAYS`,
  `DISC`, `IN_LEFT`, `IN_RIGHT`, `OUTSIDE` and `BOTH` are undefined here, so a
  scene reaching for one raises `NameError` at build time, and the prose scan
  covers *tray* and *trays*.
- **`jennie-borrowed-cool`** owns **THE SLAB AND WHICH OF TWO THINGS IS
  TALLER**; **`key-dressed-the-song`** owns **THE HANGER**;
  **`key-second-stage`** owns **THE TWO PLATFORMS**; **`minho-shop-window`**
  owns **THE SHOP WINDOW**. All undefined, all covered by the prose scan.

## Counts

Every number the narration speaks is drawn as **discrete objects with gaps** —
figures in a row, trucks in a row, bars in a row — never as tick marks:
`docs/prompting.md` records tick marks defeating every counting technique in this
repo. Every counted clause carries its neighbours ("not two and not four"), and
the audit refuses any scene that counts without naming them.

## NOTES

The member in slate blue appears in {len(slate)} scenes, the dancer in deep
magenta in {len(mag)}, the fans in scarlet red in {len(scar)}.

Scenes with no people in them at all: {oxford(nopeople)}.

That holds only the {len(nopeople)} with **zero** figures, not the
{len(nocast_scenes)} carrying unnamed figures under the no-cast colour rule.

**Scenes {BOOKEND[0]} and {BOOKEND[1]}** are the bookend — the truck parked
outside the building with nobody there — and their prompts are asserted
byte-identical. The audit also proves **no other pair of scenes is
byte-identical by accident**; three pairs were, on the first build, and were
differentiated rather than waived. The grid decides the cut points, so a bookend
only exists here because it was written in. **Text identity is not visual
identity** — a repeated bookend has needed four attempts before now — so the
second occurrence gets read by eye like any other frame.

**Scene 6 holds the channel intro and scenes {len(S) - 1} and {len(S)} the
sign-off.** Every window gets a slot on a fixed grid, but those spans are the
editor's: the audit requires no named cast and no device in any of the three.

---

## SCENES
"""

parts = [HEAD]
for n, b in S:
    parts.append(f"\n**{n}. ({LABEL[n]})**\n{b}\n")
out = "".join(parts)
path = os.path.join(PROJ, '03-scenes.md')
open(path, 'w').write(out)
print(f"wrote {path} ({len(out)} bytes)")
