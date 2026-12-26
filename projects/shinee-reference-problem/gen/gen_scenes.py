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
              'ejae-the-fit-test', 'key-second-stage', 'seventeen-paid-for-gaze'):
    p = os.path.join(ROOT, 'projects', other, 'gen', 'clauses.py')
    if not os.path.exists(p):
        continue
    for var in ('FIG', 'SPARSE'):
        assert extract(MINE, var) == extract(p, var), f"{var} differs from {other}"
        house += 1
assert house >= 4, f"only {house} house-clause comparisons ran"

# ============================================================================
# THE SIBLINGS. These are the audits that matter most in this project.
#
# SHINee is the most-produced subject on this channel: eight shipped group
# projects plus three Taemin, three Key, two Minho, one Onew and three Jonghyun.
# The thesis here is new - no shipped project argues that influence cannot be
# transferred - but the EVIDENCE is not, and two siblings own parts of it.
# "Legitimate follow-up" is a judgement, and judgements do not survive a
# rewrite, so the separation is mechanical.
# ============================================================================
SONGS = os.path.join(ROOT, 'projects', 'shinee-songs-keep-coming-back')
TAX = os.path.join(ROOT, 'projects', 'shinee-reinvention-tax')
EXOB = os.path.join(ROOT, 'projects', 'exo-blueprint-problem')
for sib in (SONGS, TAX, EXOB):
    assert os.path.exists(os.path.join(sib, '01-script.txt')), (
        f"the sibling's files are missing ({os.path.basename(sib)}), so this project's "
        f"separation from it cannot be checked; do not build until they are back")
_songs = open(os.path.join(SONGS, '01-script.txt'), errors='replace').read().lower()
assert 'ring ding dong' in _songs and 'replay' in _songs and 'sherlock' in _songs, (
    "shinee-songs-keep-coming-back no longer spends Ring Ding Dong, Replay and "
    "Sherlock, so the comments in clauses.py and the separation below describe a "
    "file that has changed; re-read it before trusting this audit")
_tax = open(os.path.join(TAX, '01-script.txt'), errors='replace').read().lower()
assert 'reinvention tax' in _tax and 'reference point' in _tax, (
    "shinee-reinvention-tax no longer names the reinvention tax or the reference "
    "point; re-read it before trusting this audit")
_exob = open(os.path.join(EXOB, '01-script.txt'), errors='replace').read().lower()
assert 'blueprint problem' in _exob, (
    "exo-blueprint-problem no longer names the blueprint problem, so the word ban "
    "below is defending a mechanism nobody owns any more")

# 1. THE ARGUMENT. If the narration has drifted into either sibling's evidence,
#    the two videos are the same video.
MY_SCRIPT = open(os.path.join(PROJ, '01-script.txt')).read().lower()
SIB_ARGUMENT = ('expiration rule', 'nostalgia', 'reinvention tax', 'replay',
                'riize', 'zerobaseone', 'hyo-ri', 'bebe rexha', 'yoo young-jin',
                'our page', 'lock you down', 'hybrid remix', 'dream girl',
                'songs are built to expire', 'museum', 'toolkit')
drift = [t for t in SIB_ARGUMENT if t in MY_SCRIPT]
assert not drift, ("01-script.txt reuses a shipped sibling video's argument: "
                   + repr(drift) + " - see 01-factcheck.md")

# 2. THE WORD BLUEPRINT. exo-blueprint-problem owns it as a NAMED MECHANISM for
#    a different group, and this draft reached for it twice ("the more you learn
#    from the blueprint, the more it stays the blueprint"). The script was
#    written without it and the ban keeps it that way, in the narration, in the
#    clauses and in the prose.
assert 'blueprint' not in MY_SCRIPT, (
    "01-script.txt says 'blueprint', which exo-blueprint-problem owns as a named "
    "mechanism for a different group; the script's argument is the REFERENCE spot")
for _name, _v in vars(clauses).items():
    if _name.startswith('_') or not isinstance(_v, str):
        continue
    assert 'blueprint' not in _v.lower(), f"clauses.{_name} says blueprint"

# 3. THE COMPOSITION. shinee-songs-keep-coming-back's picture of influence is A
#    JUNIOR FIGURE PERFORMING THE SENIORS' MATERIAL - a record, a sleeve, a
#    stage, a cover. There is no clause in this project that draws a figure
#    holding or carrying anything at all, and no clause that draws a record or a
#    sleeve. Asserted over AUTHORED() text below, once that exists, because the
#    inherited SPARSE clause legitimately names a stage and a trophy as examples
#    of how to draw an object simply - and a scan that fires on the clause doing
#    the enforcing is the mistake this repo has made five times.

# ---- THE REPEAT-SUBJECT DIFF, RE-RUN MECHANICALLY ON EVERY BUILD ----
# A subject term has to be one that only a video on THIS subject would contain.
# 'ring ding dong', 'lucifer' and 'sherlock' are deliberately NOT on this list:
# the siblings have them, which is the whole point of the audits above, and a
# term that fires on the thing being separated from carries no signal. 'shinee'
# is not one either - it appears in twenty other projects.
SUBJECT_TERMS = ('reference spot', 'reference problem', 'suneung', 'shawol',
                 'hoshi', 'taeil', 'top spot', 'measuring stick', 'exam list',
                 'entrance exam', 'seven year curse', '2ne1', 'rino nakasone',
                 'shim jae won', 'haechan', 'mojave')
# Taemin's Coachella set is covered in passing by shinee-nobody-needed-it, which
# is a different argument about the same month. Recorded explicitly so the diff
# stays strict everywhere else rather than being loosened.
ALLOWED_PASSING = {('shinee-nobody-needed-it', 'mojave')}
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
        # Word boundaries, not substrings: 'bini' was inside 'combining' in an
        # earlier project and reported a false repeat.
        if re.search(r'\b' + re.escape(t) + r'\b', blob) and (other, t) not in ALLOWED_PASSING:
            leaks.append((other, t))
assert not leaks, ("another project already covers this subject; diff before writing "
                   "a word: " + repr(leaks))

# ---- OTHER PROJECTS' SPINES MUST NOT EXIST ----
BANNED_MOTIFS = {
    'seventeen-paid-for-gaze': ('CIRCLE', 'CIRCLE_FIXED', 'EDGE', 'MEMBER_IN',
                                'DANCER_IN', 'BOTH_IN', 'TRUCK', 'TRUCKS',
                                'TRUCK_SECOND', 'SAME_TRUCK'),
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
_ANON += [clauses.CROWD(e) for e in ('', scenes._SAME_WAY, scenes._WIDE_ROW)]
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
_GEN += [clauses.RES(), clauses.NOCAST(), clauses.NOOBJ(), clauses.NOOBJ(True),
         clauses.MARKER, clauses.MARKER_FIXED, clauses.TOUCH, clauses.SENIOR_AT,
         clauses.JUNIOR_AT, clauses.BOTH_AT, clauses.EMPTY, clauses.BUBBLE,
         clauses.SENIOR, clauses.JUNIOR, clauses.SAME_STUDENTS, clauses.BUILDING]
_GEN += [clauses.BUILDINGS(w) for w in ('two', 'three', 'four')]
_GEN += [clauses.SENIORS(w) for w in ('two', 'three', 'four', 'five', 'six')]
_GEN += [clauses.JUNIORS(w) for w in ('one', 'two', 'three', 'four')]
_GEN += [clauses.JUNIORS(w, d) for w in ('three', 'four')
         for d in (scenes._FACING_R, scenes._SAME_H)]
_GEN += [clauses.STUDENTS(w) for w in ('two', 'three', 'four', 'five', 'six')]
_GEN += [clauses.STUDENTS(w, scenes._SPACED) for w in ('four', 'five')]
_GEN += [clauses.BARS(w, t) for w in ('two', 'three', 'four', 'five', 'six')
         for t in (None, 'the right-hand bar', 'the left-hand bar', 'the middle bar')]
_GEN += [clauses.ROWOF('many')] + _ANON
# LONGEST FIRST, AND THIS IS NOT A TIDY-UP. ROWOF('many') is a PREFIX of
# CROWD(), so subtracting the short one first leaves CROWD()'s tail behind - and
# that tail is the sentence "not one of them wears DEEP INDIGO, SCARLET RED or
# GRASS GREEN", which says the words "senior", "junior" and "students" in order
# to forbid them. The previous project had a scene reported as leaking 'dancer'
# in its own prose on exactly that. Sorting by length makes every subtraction
# eat the largest clause that matches, so no clause can be left half-removed.
_SUBTRACT = sorted({norm(g) for g in _GEN} | set(_CONSTS), key=len, reverse=True)
def AUTHORED(b):
    for c in _SUBTRACT:
        b = b.replace(c, " ")
    return b
assert sum(len(AUTHORED(b).split()) for _, b in S) > 400, "AUTHORED() left almost nothing"

# THE SIBLINGS' COMPOSITIONS AND VOCABULARY, over the authored prose.
for n, b in S:
    scan = AUTHORED(b).lower()
    assert 'blueprint' not in scan, f"scene {n} says blueprint; exo-blueprint-problem owns it"
    # shinee-songs-keep-coming-back's picture of influence is a junior figure
    # performing the seniors' material. Nothing in this project draws a record,
    # a sleeve, a cover or a figure holding anything.
    for w in ('record', 'records', 'sleeve', 'vinyl', 'cover', 'microphone',
              'instrument', 'speaker', 'headphone', 'cassette'):
        assert not re.search(r'\b' + w + r'\b', scan), \
            f"scene {n} draws {w!r}; that is the sibling video's picture of influence"
    for w in ('holding', 'carrying', 'handing', 'passing', 'offering', 'lifting'):
        assert not re.search(r'\b' + w + r'\b', scan), \
            f"scene {n} has a figure {w} something; nobody in this project holds anything"
    # and every other project's motif
    for w in ('circle', 'oval', 'disc', 'truck', 'panel', 'slab', 'hanger', 'hook',
              'rail', 'platform', 'shop window', 'pane', 'tray', 'trays', 'shelf',
              'shelves'):
        assert not re.search(r'\b' + w + r'\b', scan), \
            f"scene {n} rebuilds another project's motif in prose ({w})"

# ---- the reserved-colour guard ----
RES, NOCAST, NOOBJ = clauses.RES(), clauses.NOCAST(), clauses.NOOBJ()
for colour in clauses.RESERVED_NAMES:
    assert colour in RES, f"RES() does not reserve {colour}"
    assert colour.lower() in NOCAST, f"NOCAST() does not ban {colour}"
    assert colour.lower() not in clauses.FREE.lower(), f"{colour} is on the free list"
for stale in ('CORAL RED', 'MUTED TEAL', 'SLATE BLUE', 'DEEP MAGENTA', 'MUTED GOLD',
              'BURNT ORANGE', 'DUSTY PLUM', 'PEARL AQUA'):
    assert stale not in RES, f"RES() reserves {stale}, which nobody here wears"
# MUTED TEAL in particular: while DEEP INDIGO is in the cast, teal's g-r>18,
# b-r>12 and abs(g-b)<60 are satisfied by a lighter indigo, so the senior's own
# colour would be unchecked. CORAL RED in particular: its CLASH family in
# check_frames.py contains SAND BEIGE and WARM TAUPE, which are both FREE
# BACKGROUNDS, so a coral cast has no unexpected-colour check on a third of the
# set. If either comes back, read the comment in clauses.py first.
_ALLTEXT = " ".join(b for _, b in S)
assert 'MUTED TEAL' not in _ALLTEXT, \
    "muted teal is back, and a lighter indigo matches the teal predicate; see clauses.py"
assert 'CORAL RED' not in _ALLTEXT, \
    "coral red is back, and two free backgrounds are in its clash family; see clauses.py"

# EVERY CAST COLOUR AND EVERY OBJECT COLOUR MUST BE TESTABLE BY check_frames.py.
checker = open(os.path.join(ROOT, 'bin', 'check_frames.py')).read()
for colour in clauses.RESERVED_NAMES + [clauses.COMPANY, clauses.ACCENT]:
    assert f"'{colour}'" in checker, \
        f"bin/check_frames.py has no predicate for {colour}; the frame check would be blind to it"
assert "'CHARCOAL GRAPHITE GREY ground line'" in checker, \
    "check_frames.py does not know the ground line, so charcoal-only frames are unchecked"
# WARM OCHRE's MARKS entry is a JACKET, and nobody in this project wears ochre.
# Without an object entry the accent colour would be required in no frame and
# tested in none - the same hole as the missing coral predicate, the singular
# gold disc and the ochre circle before it.
# SCOPED TO THE TUPLE, NOT TO THE FILE, AND THE NEGATIVE TEST IS WHY. The first
# version of this assert looked for the string anywhere in check_frames.py - and
# passed after OCHRE_OBJECTS had been emptied back to the circle alone, because
# the COMMENT above that tuple mentions the post by name. An audit satisfied by
# a comment explaining the audit is not an audit. It now reads the tuple.
_oo = re.search(r'OCHRE_OBJECTS = \(([^)]*)\)', checker)
assert _oo and 'WARM OCHRE upright post' in _oo.group(1), \
    ("check_frames.py's OCHRE_OBJECTS has no entry for the ochre post, so the "
     "device's own colour would be unchecked in every frame")
assert norm(clauses.MARKER).count('WARM OCHRE upright post') == 1, \
    ("the MARKER clause no longer contains the exact string check_frames.py looks "
     "for, so the accent is required in no frame and tested in none")
assert "SMALL_OBJECT_COLOURS = {'MUTED GOLD'}" in checker, \
    ("WARM OCHRE has been added to SMALL_OBJECT_COLOURS. The post is a LARGE "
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

# ---- the no-post ban ----
#
# AN "X BELONGS ONLY TO Y" SENTENCE NAMES Y, AND A FRAME WITH NO Y DRAWS ONE.
# Inherited from seventeen-paid-for-gaze, where the unconditional NOOBJ() told
# every people-free frame that the accent belonged only to "the large flat
# circle on the ground" - and the two people-free frames with no circle in them
# each drew one anyway, at 20.3% and 22.2% of frame, because that sentence was
# the only mention of a circle in the whole prompt. So NOOBJ() takes the
# device's presence as an argument, and which variant each frame gets is audited
# rather than trusted. The exposure here is larger than it was there: this
# project has more people-free frames and its accent object is an UPRIGHT
# RECTANGLE, which is the same shape as the white bars that several of those
# frames legitimately draw.
BAN = "THERE IS NO TALL UPRIGHT MARKER POST IN THIS DRAWING"
HAS = "which this scene does draw"
for n, b in S:
    people_free = "no people in it at all" in b
    device = norm(clauses.MARKER) in b   # derived from the prompt, not from the declared set
    assert not (BAN in b and HAS in b), f"scene {n} both denies and claims the post"
    if people_free and not device:
        assert BAN in b, f"scene {n} is people-free with no device and does not ban the post"
    if people_free and device:
        assert HAS in b, f"scene {n} is a people-free device frame and does not claim the post"
        assert BAN not in b, f"scene {n} draws the post and bans it in the same prompt"
    if not people_free:
        assert BAN not in b, f"scene {n} has figures and carries the people-free post ban"
for n, b in S:
    if BAN in b:
        assert norm(clauses.MARKER) not in b, f"scene {n} bans the post and draws it"

# ============================================================================
# THE DEVICE: one upright post, and who is standing beside it
# ============================================================================
post = [n for n, b in S if norm(clauses.MARKER) in b]
assert len(post) >= 25, f"only {len(post)} device frames; the spine is too thin"
for n in post:
    b = body_of[n]
    assert norm(clauses.MARKER_FIXED) in b, f"scene {n} draws the post without the invariant"
    # THE NO-TOUCHING RULE IS THE ONE THAT KEEPS THE DEVICE HONEST. The script's
    # whole claim is that this position is not something anybody can take hold
    # of, so a figure with a hand on the post would draw the opposite of the
    # argument. Required in every device frame, including the empty ones, where
    # it is what stops a bystander being drawn leaning on it.
    assert norm(clauses.TOUCH) in b, f"scene {n} draws the post without the no-touching rule"
for n, b in S:
    if norm(clauses.MARKER_FIXED) in b:
        assert norm(clauses.MARKER) in b, f"scene {n} claims the post invariant with no post"
    # the post stands on the ground; it is never held, carried or laid down
    assert not re.search(r'post (is )?(held|carried|lying|laid|hung|hanging|tilted)',
                         b, re.I), f"scene {n} takes the post off the ground"

STATES = {'SENIOR_AT': clauses.SENIOR_AT, 'JUNIOR_AT': clauses.JUNIOR_AT,
          'BOTH_AT': clauses.BOTH_AT, 'EMPTY': clauses.EMPTY}
def state(n):
    b = body_of[n]
    on = [k for k, v in STATES.items() if norm(v) in b]
    assert len(on) == 1, f"scene {n} states {len(on)} occupancies, not exactly one: {on}"
    return on[0]

assert set(scenes.LAYOUT) == set(post), \
    "a device frame was built outside addpost(), so its layout is unrecorded"
# DEVICE_FRAMES is declared by hand because bg() needs it before addpost() has
# run. It is therefore the one thing in scenes.py that can silently drift, so it
# is checked against the frames addpost actually built.
assert scenes.DEVICE_FRAMES == set(post), \
    ("scenes.DEVICE_FRAMES disagrees with the frames addpost built: "
     f"declared-not-built {sorted(scenes.DEVICE_FRAMES - set(post))}, "
     f"built-not-declared {sorted(set(post) - scenes.DEVICE_FRAMES)}")
assert set(scenes.STATE) == set(post), "a device frame has no recorded state"
for n in post:
    assert scenes.STATE[n] == state(n), \
        f"scene {n} records state {scenes.STATE[n]} but its prose says {state(n)}"

# THE MEASURED BACKGROUND RULE, both halves inherited rather than re-reasoned.
for n in post:
    for barred in scenes.DEVICE_BARRED:
        assert barred.upper() not in body_of[n], \
            f"scene {n} puts the ochre post on {barred}, which it is barred from"

# THE ORDERINGS. Each one says a state cannot appear before the narration has
# earned it, which is the only way the drawing could tell the viewer the answer
# early.
#
# 1. The post itself. Scene 24 is the window where the narration names the
#    position: "Call it the reference spot."
DEVICE_FIRST = 24
assert min(post) == DEVICE_FIRST, \
    f"the first post frame is scene {min(post)}, not the naming window ({DEVICE_FIRST})"

# 2. JUNIOR_AT. The junior at the post is the person who studied them, and the
#    script does not introduce him until scene 38. Drawn earlier it answers a
#    question the narration has not asked yet.
JUNIOR_WINDOW = 38
ja = sorted(n for n in post if state(n) == 'JUNIOR_AT')
assert ja, "the junior never stands at the post; the evidence has no picture"
assert min(ja) >= JUNIOR_WINDOW, \
    (f"JUNIOR_AT appears at scene {min(ja)}, before the window that introduces him "
     f"({JUNIOR_WINDOW})")

# 3. BOTH_AT. The thesis frame. It cannot appear before the window where the
#    junior ends up performing beside the man he studied, because that frame IS
#    the argument and drawing it earlier gives the answer away.
BOTH_WINDOW = 43
both = sorted(n for n in post if state(n) == 'BOTH_AT')
assert both, "the post is never shared; the thesis has no picture"
assert min(both) >= BOTH_WINDOW, \
    f"BOTH_AT appears at scene {min(both)}, before the window it is argued at ({BOTH_WINDOW})"

# 4. EMPTY. The post with nobody beside it is the fate of every OTHER reference
#    point - the influence outlives the group - and the script does not reach
#    that until scene 79. Earlier it would read as nobody caring.
ARCHIVE = 79
empty = sorted(n for n in post if state(n) == 'EMPTY')
assert empty, "the post never empties; the contrast the argument turns on has no picture"
assert min(empty) >= ARCHIVE, \
    f"the post empties at scene {min(empty)}, before the window it is argued at ({ARCHIVE})"

for st in STATES:
    assert any(state(n) == st for n in post), f"the {st} state is never drawn"

# A device frame with a figure must name the cast: the whole point of the frame
# is WHO is standing beside the post.
for n in post:
    if FIG_HEAD in body_of[n]:
        assert any(c in cast_comp(body_of[n]) for c in clauses.RESERVED_NAMES), \
            f"scene {n} puts a figure at the post with no reserved colour on it"

# ---- drift: nine layouts, and consecutive device frames must differ ----
LAY = scenes.LAYOUT
assert set(LAY.values()) == {f'T{i}' for i in range(1, 10)}, \
    f"the nine layouts are not all in use: {sorted(set(LAY.values()))}"
for a, b2 in zip(post, post[1:]):
    if b2 == a + 1:
        assert (LAY[a], state(a)) != (LAY[b2], state(b2)), \
            f"scenes {a} and {b2} are consecutive device frames with the same layout and state"
from collections import Counter
spread = Counter(LAY.values())
assert max(spread.values()) <= 6, f"one layout carries too much of the set: {spread}"

# ---- the bookend, and nothing else repeated ----
BOOKEND = (1, 88)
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
# Scene 14 holds the channel intro and scene 93 the sign-off. Every window gets
# a slot on a fixed grid, but the branded spans are the editor's: no named cast
# and no device. Scene 92 is deliberately NOT on this list - it carries the
# closing argument, not the sign-off, and the empty post is its best picture.
BRANDED = (14, 93)
for n in BRANDED:
    b = body_of[n]
    assert ("contains NO named cast member" in b
            or "There are no people in this drawing" in b), \
        f"scene {n} is a branded window and must carry no named cast"
    assert norm(clauses.MARKER) not in b, f"scene {n} is branded and must not carry the device"

# ---- banned names ----
# TWO LISTS, AND THE SPLIT IS NOT COSMETIC. The first is scanned over the WHOLE
# prompt: proper nouns and event words that no house clause could contain, so a
# hit is always a real leak. The second is scanned over AUTHORED() text only,
# because the inherited clauses legitimately contain some of these words -
# SPARSE names a stage and a trophy as examples of how to draw an object simply.
BANNED = [
    "SHINee", "Shinee", "SHINEE", "Taemin", "Taeminn", "Jonghyun", "Onew",
    "Ohnyu", "Minho", "Key", "Hoshi", "Seventeen", "SEVENTEEN", "NCT", "EXO",
    "Taeil", "Haechan", "Ten", "Shawol", "Atmos", "Lucifer", "Sherlock",
    "Coachella", "Mojave", "Nakasone", "Korea", "Korean", "Seoul", "SM",
    "Pledis", "suneung", "Suneung", "K-pop", "Kpop", "idol", "idols", "fandom",
    "choreography", "comeback", "concert", "trainee", "trainees", "contract",
    "disband", "military", "chart", "charts", "streams", "sales", "trophies",
    "blueprint",
]
BANNED_PROSE = ["trophy", "song", "track", "album", "ticket", "stage", "dancer",
                "fan", "fans", "member", "members", "staff", "artist", "artists",
                "microphone", "calendar", "spotlight", "camera", "student",
                "students", "senior", "junior", "exam", "list", "podium"]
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
      f"three siblings' argument, vocabulary and composition scans clean, "
      f"{len(post)} device frames ({len(ja)} JUNIOR_AT first at {min(ja)}, "
      f"{len(both)} BOTH_AT first at {min(both)}, {len(empty)} EMPTY first at {min(empty)}), "
      f"{len(set(LAY.values()))} layouts, bookend {BOOKEND} identical and nothing else "
      f"repeated, {sum(len(v) for v in BANNED_MOTIFS.values())} foreign motifs absent, "
      f"{len(BANNED)} banned terms scanned")

# ---------------------------------------------------------------- the document
nopeople = [n for n, b in S if "no people in it at all" in b]
nocast_scenes = [n for n, b in S if "contains NO named cast member" in b]
indigo = [n for n, b in S if 'DEEP INDIGO' in cast_comp(b)]
scarlet = [n for n, b in S if 'SCARLET RED' in cast_comp(b)]
green = [n for n, b in S if 'GRASS GREEN' in cast_comp(b)]
def oxford(ns):
    xs = [str(x) for x in ns]
    return ", ".join(xs[:-1]) + " and " + xs[-1] if len(xs) > 1 else (xs[0] if xs else "none")
st_count = {k: sorted(n for n in post if state(n) == k) for k in STATES}

HEAD = f"""# Scene doc — No One Has Replaced SHINee

**Style:** [Style 3](../../styles/style-3.md) — full-colour storybook
**Scene mode:** fixed grid, 10s (see [docs/fixed-grid-mode.md](../../docs/fixed-grid-mode.md))
**Runtime:** {chunks['duration_s']}s · **{len(S)} scenes** · one frame per fixed 10s window

Frame N starts at (N−1)×10 seconds, asserted against `03-chunks.json`.
Generated by `gen/gen_scenes.py`, which refuses to build if any audit fails.
Do not hand-edit; edit `gen/scenes.py`. Negative-tested by `gen/negtest.py`:
**61 of 61 perturbations caught.**

---

## READ THIS FIRST: the thesis is new, the evidence is not

SHINee is the most-produced subject on this channel — **eight** shipped group
projects plus three Taemin, three Key, two Minho, one Onew and three Jonghyun.
The repeat-subject diff is **clean on thesis**: no shipped project argues that
influence cannot be transferred, and *replaced SHINee*, *reference spot* and
*role model* return nothing across all of them. The generator re-runs that diff
against all {len(os.listdir(projdir)) - 1} other projects on every build.

**But two siblings already own parts of this draft's evidence, and both are
fully delivered.**

1. **`shinee-songs-keep-coming-back` is the real collision.** It already spends
   **Ring Ding Dong, Lucifer *and* Sherlock**, including Sherlock-as-hybrid-remix,
   and it already uses **junior groups covering SHINee** as its proof of
   standing: RIIZE performing *Replay* for Lee Hyo-ri, ZEROBASEONE on Weekly
   Idol, TXT at the 2020 SBS Gayo Daejeon. It even opens on the same rhetorical
   move — *"the easy answer is nostalgia"* against this script's *"the easy
   explanation is talent."* Its mechanism is different: songs escaping the
   industry's **expiration rule**. So the thesis survives and roughly half the
   draft's proof does not.
2. **`shinee-reinvention-tax`** already runs eighteen years, never replaced,
   talent-is-not-the-answer and the nostalgia-act contrast — and it contains the
   line *"SHINee's older work still gets treated as a technical reference
   point"*, which is this project's title concept delivered in passing.

**And `exo-blueprint-problem` owns the word *blueprint*** as a named mechanism
for a different group. The draft reached for it twice.

That is a real set of differences. It is also a **judgement**, and judgements do
not survive a rewrite, so the separation is **mechanical**:

1. **The argument.** The generator greps `01-script.txt` for both siblings' own
   evidence — *expiration rule*, *nostalgia*, *reinvention tax*, *Replay*,
   RIIZE, ZEROBASEONE, Lee Hyo-ri, Bebe Rexha, Yoo Young-jin, *Our Page*, *Lock
   You Down*, *hybrid remix*, *museum*, *toolkit* — and refuses to build on a
   hit.
2. **The word *blueprint* is banned outright**, in the narration, in the clauses
   and in the authored prose. The script was written without it and the audit
   keeps it that way.
3. **The composition.** `shinee-songs-keep-coming-back`'s picture of influence
   is **a junior figure performing the seniors' material** — a record, a sleeve,
   a cover. **No clause in this project draws a record, a sleeve or a figure
   holding anything at all**, and the audit scans the authored prose for every
   one of those words plus *holding*, *carrying*, *handing*, *passing*,
   *offering* and *lifting*. That scan runs over `AUTHORED()` text with every
   clause subtracted first, because the inherited `SPARSE` clause legitimately
   names a stage and a trophy **as examples of how to draw an object simply** —
   and a scan that fires on the clause doing the enforcing is the mistake this
   repo has now made five times.
4. **Tripwires** assert all three siblings' files still exist **and still say
   what these notes claim they say**, so a future reader cannot be misled by a
   file that has since changed.

**What that forces, and it is the right trade.** The Lucifer and Sherlock stage
material shrinks from a section to a **single sentence**, and the weight moves
to **Hoshi**, who appears in no shipped script and is the thesis in one person:
he studied them, said so publicly for years, debuted, and ended up dancing their
choreography beside the man who originated it.

The device below was chosen under that constraint.

## The device

**ONE TALL UPRIGHT MARKER POST, AND WHO IS STANDING BESIDE IT.**

The script's spine is that there are **two different positions** at the top of
this industry. The **top spot** is decided by numbers and is therefore always
beatable, which is why it changes hands every few years. The **reference spot**
has no chart: it belongs to the group other performers measure themselves
against, and it cannot change hands, because **measuring yourself against it is
the one move that confirms it**.

So the device is a fixed thing people come and stand next to: one tall narrow
**warm ochre** post, and the question of who is beside it.

| State | Frames | What it says |
|---|---|---|
| `SENIOR_AT` | {len(st_count['SENIOR_AT'])} | the senior beside the post, the junior away from it — the position as it stands |
| `JUNIOR_AT` | {len(st_count['JUNIOR_AT'])} | the junior beside it, the senior away — the person who studied them |
| `BOTH_AT` | {len(st_count['BOTH_AT'])} | both beside it, one on each side — **the thesis frame** |
| `EMPTY` | {len(st_count['EMPTY'])} | nobody beside it — the fate of every *other* reference point, whose influence outlived the group |

**What the generator enforces, on every build:**

- every post frame carries the post, the invariant, and **exactly one** state;
- **nobody ever touches the post.** The `TOUCH` clause is required in all
  {len(post)} device frames, including the empty ones. The script's whole claim
  is that this position is not something anybody can take hold of, so a figure
  with a hand on the post would draw the **opposite** of the argument;
- **no post at all before scene {DEVICE_FIRST}**, the window where the narration
  names the reference spot, so the device cannot explain itself before it has
  been explained;
- **`JUNIOR_AT` only from scene {JUNIOR_WINDOW}**, where the script introduces
  the junior who studied them. Drawn earlier it answers a question the narration
  has not asked. It lands at {oxford(st_count['JUNIOR_AT'])};
- **`BOTH_AT` only from scene {BOTH_WINDOW}**, the window where the junior ends
  up performing beside the man he studied. That frame **is** the argument, so
  drawing it earlier gives the answer away. It lands at
  {oxford(st_count['BOTH_AT'])};
- **`EMPTY` only from scene {ARCHIVE}**, where the script says most reference
  points become history — the influence survives and the group does not. Earlier
  it would read as nobody caring. It lands at {oxford(st_count['EMPTY'])};
- a device frame with a figure must name a reserved colour, because the whole
  point of the frame is **who** is standing beside the post.

**Why a post and not a circle, a podium, a chart or a trophy.**
`seventeen-paid-for-gaze` — shipped three days before this — owns **the large
flat circle on the ground and who is standing in it**, so a circle is the one
shape this project cannot have, and `CIRCLE`, `EDGE`, `MEMBER_IN` and
`DANCER_IN` are undefined here. A **podium** and a **chart** are both pictures of
the *top spot*, which is the thing the script spends four windows distinguishing
the reference spot **from** — either would argue the opposite of the narration. A
**trophy** is named in the inherited `SPARSE` clause as an example object and is
barred from authored prose for that reason. A tall narrow upright post needs no
light source, has no winner, and reads instantly as a thing with a fixed height
that people come and stand next to.

**The proportions are specified, not the attitude** — and that is
`seventeen-paid-for-gaze`'s lesson applied *before* it could cost anything. That
project's device said the circle "lies flat on the ground rather than standing
upright", which is a statement about **orientation**, and a flat storybook
drawing has nothing to read orientation against: two of twenty-five frames drew
a perfect circle standing up behind the figures, each failing that way twice.
What fixed it was naming proportions. This device is the same problem turned
ninety degrees, so it is specified the same way from the start: **at least four
times as tall as it is wide**, foot on the ground line, top above every head.

**The drift rule is `bts-not-everyone-can`'s, not `jennie-borrowed-cool`'s.**
That project refused two device frames in a row because its device was one
figure and one object. This one is richer and the argument needs consecutive
frames — scenes 79 and 80 are the post emptying twice over — so the requirement
is that **all nine layouts get used** and that no two consecutive device frames
share **both** their layout and their state.

## The cast

| Role | Colour |
|---|---|
| **The senior performer** | **deep indigo** ({len(indigo)} scenes) |
| **The junior performer** | **scarlet red** ({len(scarlet)} scenes) |
| **The students** | **grass green** ({len(green)} scenes) |
| **The company** | **charcoal graphite grey** (buildings, ground line) |
| **The reference point** | **warm ochre** (the post, and nothing else) |

Every one was chosen from the set `bin/check_frames.py` already has a predicate
for, **and the audit asserts it** — for the company colour and the accent too. A
cast colour the frame checker cannot test is a cast colour with **no check at
all**. The three were also checked **pairwise against each other's predicates**
rather than merely for existing, because that file's own comments record three
separate cases of two colours being confused.

**`CORAL RED` was considered for the junior and rejected, for a reason this repo
has not recorded before.** Its `CLASH` family in `check_frames.py` contains
`SAND BEIGE` and `WARM TAUPE` — and **both of those are on the free background
list**. A `CLASH` entry suppresses the unexpected-colour test for a whole family
of backgrounds, so a coral cast would have had **no unexpected-colour check at
all on a third of this project's frames**. Every colour above was then checked
for the same thing: scarlet's family is soft coral, warm terracotta and
chocolate brown; indigo's is deep navy, deep plum and deep teal; grass's is
muted olive and deep teal; ochre's is golden yellow, soft butter yellow and warm
terracotta. **Not one of those eleven is a free colour**, so nothing here is
ever unchecked. The audit refuses to build if coral comes back.

**`MUTED TEAL` is barred while `DEEP INDIGO` is in the cast**: teal's `g-r>18`,
`b-r>12` and `abs(g-b)<60` are satisfied by a lighter indigo, so the senior's own
colour would be unchecked in every frame.

**The palette overlaps two recent projects, and that is unavoidable.** There are
nine usable predicates and {len(os.listdir(projdir))} projects.
`bts-not-everyone-can` used indigo and grass; `seventeen-paid-for-gaze` used
ochre as its accent. What separates two sets is the **device** and the
**composition**, not the palette, and both are new here — the audit refuses every
one of those projects' device constants by name.

**The checker needed extending before this project could be checked at all.**
`WARM OCHRE`'s entry in `MARKS` is *"WARM OCHRE jacket"*, and **nobody here wears
ochre** — so the accent would have been required in no frame and tested in none.
`OCHRE_OBJECTS` gained `'WARM OCHRE upright post'`, which is the fourth instance
of a hole `CHARCOAL_OBJECTS`, `GOLD_OBJECTS` and the ochre circle each patched
one colour at a time. Regression-tested against two shipped sets:
**byte-identical output on both**. A further audit asserts the `MARKER` clause
still contains that exact string, because the needle and the clause drifting
apart would silently un-check the device's own colour.

## Backgrounds

Six free colours on a fixed rotation, with the device barred from two of them.
Both bars are **inherited measurements** rather than new judgements:

- **Warm taupe** is barred on `bts-not-everyone-can`'s measurement: of the six
  free colours it is the only one that renders as a **mid-tone** (modal
  luminance 141–178 against 194–242), which is where a pale object measures as
  absent while being plainly visible to a person.
- **Sand beige** is barred on hue. The ochre predicate needs `r-g>40` and
  `g-b>45`, which a warm beige ground sits close enough to that a large ochre
  shape on it is the hue-adjacency case `docs/prompting.md` records.

**The substitute alternates, and the audit is what forced that.** The previous
project substituted **one** colour, pale stone, for both barred slots. With
{len(post)} device frames here that collapsed the rotation and produced **four
pairs of byte-identical prompts by accident** — same layout, same state, same
substituted background. So each barred slot now has two substitutes and
alternates between them, chosen so neither can collide with the rotation's own
neighbours: sand beige sits between warm cream and oatmeal, so it becomes soft
ivory or pale stone; warm taupe sits between oatmeal and soft ivory, so it
becomes pale stone or warm cream.

**One background is overridden by hand, and it is forced by the bookend.** Scene
{BOOKEND[1]} must carry scene {BOOKEND[0]}'s colour because the two bodies have
to be byte-identical.

## No paper, and no list

**The list the video opens on is never drawn.** A list is a sheet of paper
covered in lines standing in for text, which is **two** of the three generation
failures `docs/fixed-grid-mode.md` records, at once: a sheet of paper has failed
to generate across two projects and more than a dozen sends — torn, intact,
alone, accompanied, carrying simulated text or carrying nothing at all — and a
surface covered in lines standing in for text failed in twenty scenes of a
third, because the house preamble forbids the very thing such an object asks the
model to draw.

So the list is drawn as **the people who make it**: a counted row of students in
grass green. That is also the better picture, because the script's whole point
about that list is that **nobody administers it**.

The institution speaks through **an empty speech bubble** — the
building-plus-bubble composition that finally rendered when
`onew-longest-way-back`'s lone document could not be generated at all.

## What is deliberately absent

- **`seventeen-paid-for-gaze`** owns **THE FLAT CIRCLE ON THE GROUND AND WHO IS
  STANDING IN IT**, and the protest truck. `CIRCLE`, `CIRCLE_FIXED`, `EDGE`,
  `MEMBER_IN`, `DANCER_IN`, `BOTH_IN`, `TRUCK` and `SAME_TRUCK` are undefined
  here, so a scene reaching for one raises `NameError` at build time, and the
  prose scan covers *circle*, *oval*, *disc*, *truck* and *panel*.
- **`bts-not-everyone-can`** owns **THE TWO TRAYS AND THE DISC**;
  **`jennie-borrowed-cool`** owns **THE SLAB AND WHICH OF TWO THINGS IS
  TALLER**; **`key-dressed-the-song`** owns **THE HANGER**;
  **`key-second-stage`** owns **THE TWO PLATFORMS**; **`minho-shop-window`**
  owns **THE SHOP WINDOW**. All undefined, all covered by the prose scan —
  {sum(len(v) for v in BANNED_MOTIFS.values())} constants in total.

## Counts

Every number the narration speaks is drawn as **discrete objects with gaps** —
figures in a row, bars in a row, buildings in a row — never as tick marks:
`docs/prompting.md` records tick marks defeating every counting technique in this
repo. Every counted clause carries its neighbours ("not two and not four"), and
the audit refuses any scene that counts without naming them.

**The bars are white and the post is ochre, and that separation is load
bearing.** Both are upright rectangles, so if the bars took the accent colour
the frame checker could not tell a bar from the device and the whole ordering
audit would be measuring the wrong object. White is on neither the free list nor
the reserved list, so it can collide with nothing.

## NOTES

The senior in deep indigo appears in {len(indigo)} scenes, the junior in scarlet
red in {len(scarlet)}, the students in grass green in {len(green)}.

Scenes with no people in them at all: {oxford(nopeople)}.

That holds only the {len(nopeople)} with **zero** figures, not the
{len(nocast_scenes)} carrying unnamed figures under the no-cast colour rule.

**Scenes {BOOKEND[0]} and {BOOKEND[1]}** are the bookend — the row of students —
and their prompts are asserted byte-identical. **The script chose that pairing
itself**: window 1 opens on the students circulating the list and window
{BOOKEND[1]} is *"the song students still avoid in November."* The audit also
proves **no other pair of scenes is byte-identical by accident**; five were, over
two builds, and every one was differentiated rather than waived. The grid decides
the cut points, so a bookend only exists here because it was written in. **Text
identity is not visual identity** — a repeated bookend has needed four attempts
before now — so the second occurrence gets read by eye like any other frame.

**Scene {BRANDED[0]} holds the channel intro and scene {BRANDED[1]} the
sign-off.** Every window gets a slot on a fixed grid, but those two spans are the
editor's: the audit requires no named cast and no device in either. **Scene
{len(S) - 1} is deliberately not on that list** — it carries the closing
argument rather than the sign-off, and the empty post is its best picture.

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
