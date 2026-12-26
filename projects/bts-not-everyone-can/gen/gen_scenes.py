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
# Spliced from jennie-borrowed-cool, which carries them from key-dressed-the-song.
# Both ends are checked: "byte-identical" against one copy only means identical
# to one copy.
for parent in ('jennie-borrowed-cool', 'key-dressed-the-song'):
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
# THE SIBLING VIDEO. This is the audit that matters most in this project.
#
# scripts/04-grammy-bts.txt is a SHIPPED VIDEO ON THE SAME EVENT. This one is a
# follow-up, which is legitimate, but "legitimate" is a judgement and judgements
# do not survive a rewrite. So the separation is mechanical in two directions.
# ============================================================================
SIB_SCRIPT = os.path.join(ROOT, 'scripts', '04-grammy-bts.txt')
SIB_PROMPTS = os.path.join(ROOT, 'prompts', '04-grammy-bts.md')
assert os.path.exists(SIB_SCRIPT) and os.path.exists(SIB_PROMPTS), (
    "the sibling video's files are missing, so this project's separation from it "
    "cannot be checked; do not build until they are back")

# 1. THE ARGUMENT. The sibling's spine is the institutional pattern: Best World
#    Music Album, the 2021 rename, the Oscars' foreign-language category,
#    corporate diversity panels. This script's spine is the entry rule and the
#    asymmetry of who can afford to refuse. If the narration has drifted into
#    reusing the sibling's evidence, the two videos are the same video.
MY_SCRIPT = open(os.path.join(PROJ, '01-script.txt')).read().lower()
SIB_ARGUMENT = ('world music', 'global music album', 'oscar', 'foreign language',
                'international feature', 'diversity panel', 'the other pile',
                'one shelf', 'separate room', 'segregated')
drift = [t for t in SIB_ARGUMENT if t in MY_SCRIPT]
assert not drift, ("01-script.txt reuses the shipped sibling video's argument: "
                   + repr(drift) + " - see 01-factcheck.md")

# 2. THE PICTURES. The sibling's prompt doc leans on standalone doors (ten of
#    them), shelves, boxes, trophies and a pile. None of those words may appear
#    in the authored prose here. The house BUILDING clause describes a doorway
#    and the house SPARSE clause uses the word trophy as an example object, so
#    this scan runs over AUTHORED() text with every clause constant subtracted -
#    otherwise it would fire on the clauses, which is the mistake this repo has
#    now made four times.
SIB_MOTIFS = ('door', 'doorway', 'shelf', 'shelves', 'box', 'boxes', 'trophy',
              'room', 'turnstile', 'pile', 'ballot')

# ---- THE SUBJECT IS A REPEAT, AND EVERY OTHER PROJECT MUST STILL BE CLEAR ----
# The repeat-subject rule is the one that has cost most, so the stage-1 diff is
# re-run here mechanically on every build.
# HYBE WAS TRIED AS A TERM AND REMOVED, and the reason is worth keeping: it
# appears in fourteen other projects as an ordinary passing label mention, so the
# allow-list would have been most of the repo and the term would have carried no
# signal at all. A subject term has to be one that only a video on THIS subject
# would contain. The event terms below are.
SUBJECT_TERMS = ('asian pop', 'recording academy', 'harvey mason', 'best pop duo',
                 'sb19', 'bini', 'stray kids', 'unang kilig')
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
        # Word boundaries, not substrings: 'bini' is inside 'combining', which
        # would have reported a false repeat on any project using that word.
        if re.search(r'\b' + re.escape(t) + r'\b', blob) and (other, t) not in ALLOWED_PASSING:
            leaks.append((other, t))
assert not leaks, ("another project already covers this subject; diff before writing "
                   "a word: " + repr(leaks))

# ---- OTHER PROJECTS' SPINES MUST NOT EXIST ----
BANNED_MOTIFS = {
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

# PLAIN() AND CROWD() NAME BOTH RESERVED COLOURS IN ORDER TO FORBID THEM, so any
# test asking "does this composition name the cast?" fires on the clause that
# exists to keep the cast out of it. Cast detection therefore runs over the
# composition with every PLAIN() and CROWD() rendering subtracted first - and
# the subtraction is then CHECKED, below, because a subtraction that silences a
# real detection is worse than the bug it fixes.
_ANON = [clauses.PLAIN(w, d)
         for w in ('one', 'two', 'three', 'four', 'five')
         for d in ('', ' standing shoulder to shoulder and all exactly the same height',
                   ' standing shoulder to shoulder and both exactly the same height',
                   ' standing shoulder to shoulder, evenly spaced and all exactly the same height')]
_ANON += [clauses.CROWD(e) for e in
          ('', ", and EVERY ONE OF THESE FIGURES IS FACING AND WALKING TOWARD THE RIGHT of the "
               "frame, in the same direction as one another, toward the building")]
_ANON = sorted(_ANON, key=len, reverse=True)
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
_CONSTS = sorted((v for v in vars(clauses).values() if isinstance(v, str) and len(v) > 40),
                 key=len, reverse=True)
def bgof(b):
    m = re.search(r'THE ([A-Z ]+?) BACKGROUND IS EDGE-TO-EDGE', b)
    assert m, "no parseable background"
    return m.group(1).strip()
bgs = [bgof(b) for _, b in S]
_GEN = [clauses.FB(c) for c in [b.lower() for b in set(bgs)]]
_GEN += [clauses.RES(), clauses.NOCAST(), clauses.NOOBJ(), clauses.SEVEN(),
         clauses.LADDER, clauses.ONEBAR, clauses.BOOK, clauses.BUBBLE,
         clauses.TRAYS, clauses.TRAYS_FIXED, clauses.DISC, clauses.DISCS_TWO,
         clauses.IN_LEFT, clauses.IN_RIGHT, clauses.OUTSIDE, clauses.BOTH,
         clauses.SAME_FIGURE]
_GEN += [clauses.BUILDINGS(w) for w in ('two', 'three', 'four', 'five')]
_GEN += [clauses.ENTRANTS(w) for w in ('one', 'two', 'three')]
_GEN += [clauses.SLOTS(w, t) for w in ('three', 'five')
         for t in (None, 'the FIFTH bar from the left', 'the LEFT-HAND bar in the row')]
_GEN += [clauses.BARS(a, b2, r) for a in ('one',) for b2 in ('one',)
         for r in ('MORE THAN THREE TIMES', 'MORE THAN FOUR TIMES')]
_GEN += [clauses.ROWOF('many')] + _ANON
_GEN = [" ".join(g.split()) for g in _GEN]
def AUTHORED(b):
    for c in _GEN + _CONSTS:
        b = b.replace(c, " ")
    return b
assert sum(len(AUTHORED(b).split()) for _, b in S) > 400, "AUTHORED() left almost nothing"

# The sibling's pictures, over the authored prose, so a scene cannot rebuild one
# in its own words instead of by import.
for n, b in S:
    scan = AUTHORED(b).lower()
    for w in SIB_MOTIFS:
        assert not re.search(r'\b' + w + r'\b', scan), \
            f"scene {n} rebuilds the sibling video's motif in prose ({w})"
    for w in ('slab', 'hanger', 'hook', 'rail', 'platform', 'shop window', 'pane', 'glass'):
        assert not re.search(r'\b' + w + r'\b', scan), \
            f"scene {n} rebuilds another project's motif in prose ({w})"

# ---- the reserved-colour guard ----
RES, NOCAST, NOOBJ = clauses.RES(), clauses.NOCAST(), clauses.NOOBJ()
for colour in clauses.RESERVED_NAMES:
    assert colour in RES, f"RES() does not reserve {colour}"
    assert colour.lower() in NOCAST, f"NOCAST() does not ban {colour}"
    assert colour.lower() not in clauses.FREE.lower(), f"{colour} is on the free list"
for stale in ('CORAL RED', 'SCARLET RED', 'MUTED TEAL', 'DEEP MAGENTA', 'SLATE BLUE',
              'BURNT ORANGE', 'DUSTY PLUM', 'PEARL AQUA', 'WARM OCHRE'):
    assert stale not in RES, f"RES() reserves {stale}, which nobody here wears"
# WARM OCHRE in particular: it was the first choice for the entrants and was
# dropped because it sits next to MUTED GOLD, the disc's colour. If it ever
# comes back, the frame checker's ochre predicate has the disc to chew on in
# most of the set.
assert 'WARM OCHRE' not in " ".join(b for _, b in S), \
    "warm ochre is back, and the disc is gold; see the comment in clauses.py"

# EVERY CAST COLOUR AND EVERY DEVICE COLOUR MUST BE TESTABLE BY check_frames.py.
checker = open(os.path.join(ROOT, 'bin', 'check_frames.py')).read()
for colour in clauses.RESERVED_NAMES + [clauses.COMPANY, clauses.ACCENT]:
    assert f"'{colour}'" in checker, \
        f"bin/check_frames.py has no predicate for {colour}; the frame check would be blind to it"
assert "'CHARCOAL GRAPHITE GREY tray'" in checker, \
    "check_frames.py does not know the trays, so the device's own colour is unchecked"
assert "'MUTED GOLD disc'" in checker, \
    "check_frames.py only knows the PLURAL gold discs, so a single-disc frame - most of this set - would have the disc colour unchecked"

body_of = dict(S)
FIG_HEAD = "EVERY FIGURE IS BUILT THE SAME WAY"

for n, b in S:
    comp = cast_comp(b)
    if "no people in it at all" not in b:
        assert FIG_HEAD in b, f"scene {n} has figures but no FIG"
        named = 'DEEP INDIGO' in comp or 'GRASS GREEN' in comp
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

# ============================================================================
# THE DEVICE: two trays, one disc, and the rule is never broken
# ============================================================================
tray = [n for n, b in S if clauses.TRAYS in b]
assert len(tray) >= 20, f"only {len(tray)} device frames; the spine is too thin"
for n in tray:
    b = body_of[n]
    assert clauses.TRAYS_FIXED in b, f"scene {n} draws the trays without the invariant"
for n, b in S:
    if clauses.TRAYS_FIXED in b:
        assert clauses.TRAYS in b, f"scene {n} claims the tray invariant with no trays"
    # the trays stand on the ground line; they are never propped or carried
    assert not re.search(r'trays? (resting on|leaning|lying|floating|hanging|stacked)', b, re.I), \
        f"scene {n} props the trays up; they stand on the ground line"

STATES = {'IN_LEFT': clauses.IN_LEFT, 'IN_RIGHT': clauses.IN_RIGHT,
          'OUTSIDE': clauses.OUTSIDE, 'BOTH': clauses.BOTH}
def state(n):
    b = body_of[n]
    on = [k for k, v in STATES.items() if v in b]
    assert len(on) == 1, f"scene {n} states {len(on)} disc positions, not exactly one: {on}"
    return on[0]

# Recorded by the scene builder rather than recovered from prose, because the
# trays, the disc, the state and the figure are all clause constants and
# subtract to the same skeleton.
assert set(scenes.LAYOUT) == set(tray), \
    "a device frame was built outside addtray(), so its layout is unrecorded"
# DEVICE_FRAMES is declared by hand because bg() needs it before addtray() has
# run. It is therefore the one thing in scenes.py that can silently drift, so
# it is checked against the frames addtray actually built.
assert scenes.DEVICE_FRAMES == set(tray), \
    ("scenes.DEVICE_FRAMES disagrees with the frames addtray built: "
     f"declared-not-built {sorted(scenes.DEVICE_FRAMES - set(tray))}, "
     f"built-not-declared {sorted(set(tray) - scenes.DEVICE_FRAMES)}")
# The measured rule: the gold disc is small and warm, and warm taupe is the only
# free colour that renders as a mid-tone, which is where a pale disc disappears.
for n in tray:
    assert 'WARM TAUPE' not in body_of[n], \
        f"scene {n} puts the gold disc on warm taupe, the one mid-tone background"
assert set(scenes.STATE) == set(tray), "a device frame has no recorded state"
for n in tray:
    assert scenes.STATE[n] == state(n), \
        f"scene {n} records state {scenes.STATE[n]} but its prose says {state(n)}"

# THE RULE ITSELF. One disc is never in two trays. Enforced by construction -
# the four state clauses are mutually exclusive and each says how many discs
# there are - and then checked, because this is the one thing the drawing could
# say that the narration spends four minutes calling impossible.
for n in tray:
    b, st = body_of[n], state(n)
    if st == 'BOTH':
        assert clauses.DISCS_TWO in b and clauses.DISC not in b, \
            f"scene {n} is the two-disc state but does not draw two discs"
    else:
        assert clauses.DISC in b and clauses.DISCS_TWO not in b, \
            f"scene {n} is a one-disc state but draws the two-disc clause"
        assert "There is only ONE disc in this whole drawing" in b, \
            f"scene {n} does not say there is only one disc"

# NOTHING IS PLACED IN A TRAY BEFORE THE SCRIPT EXPLAINS THAT PLACING IT IS A
# CHOICE. Scene 27 is the window where the narration states the entry limit.
RULE = 27
placed = sorted(n for n in tray if state(n) in ('IN_LEFT', 'IN_RIGHT', 'BOTH'))
assert min(placed) == RULE, \
    f"the first disc is placed at scene {min(placed)}, not at the rule window ({RULE})"
early = [n for n in tray if n < RULE]
assert early and all(state(n) == 'OUTSIDE' for n in early), \
    f"a device frame before scene {RULE} puts the disc in a tray: {early}"

# TWO DISCS APPEAR ONLY IN THE SECTION ABOUT THE GROUPS THAT ENTERED. Earlier,
# two discs would read as the thing the script says cannot be done.
ENTERED = 59
both = sorted(n for n in tray if state(n) == 'BOTH')
assert both, "no frame shows one disc in each tray; the groups that entered have no picture"
assert min(both) > ENTERED, \
    f"the two-disc state appears at scene {min(both)}, before the section on the groups that entered ({ENTERED})"

for st in ('IN_LEFT', 'IN_RIGHT', 'OUTSIDE'):
    assert any(state(n) == st for n in tray), f"the {st} state is never drawn"

# A device frame with a figure must name the cast: the whole point of the frame
# is whose choice it is.
for n in tray:
    if FIG_HEAD in body_of[n]:
        assert 'DEEP INDIGO' in cast_comp(body_of[n]) or 'GRASS GREEN' in cast_comp(body_of[n]), \
            f"scene {n} puts a figure beside the device with no reserved colour on it"

# ---- drift: nine layouts, and consecutive device frames must differ ----
# NOT the previous project's rule. jennie-borrowed-cool refused two device
# frames in a row because its device was one figure and one object. This one is
# richer and the rule section NEEDS consecutive frames - scenes 27 and 28 are
# the same trays with the disc moved, which is the argument in two pictures. So
# the requirement is that all nine layouts get used and that no two consecutive
# device frames share BOTH their layout and their state.
LAY = scenes.LAYOUT
assert set(LAY.values()) == {f'T{i}' for i in range(1, 10)}, \
    f"the nine layouts are not all in use: {sorted(set(LAY.values()))}"
for a, b2 in zip(tray, tray[1:]):
    if b2 == a + 1:
        assert (LAY[a], state(a)) != (LAY[b2], state(b2)), \
            f"scenes {a} and {b2} are consecutive device frames with the same layout and state"
from collections import Counter
spread = Counter(LAY.values())
assert max(spread.values()) <= 6, f"one layout carries too much of the set: {spread}"

# ---- the bookend, and nothing else repeated ----
BOOKEND = (1, 77)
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
# Scene 5 holds the channel intro, scenes 78 and 79 the sign-off. Every window
# gets a slot on a fixed grid, but the branded spans are the editor's: no named
# cast and no device.
for n in (5, len(S) - 1, len(S)):
    b = body_of[n]
    assert ("contains NO named cast member" in b
            or "There are no people in this drawing" in b), \
        f"scene {n} is a branded window and must carry no named cast"
    assert clauses.TRAYS not in b, f"scene {n} is branded and must not carry the device"

# ---- banned names ----
# TWO LISTS, AND THE SPLIT IS NOT COSMETIC. The first is scanned over the WHOLE
# prompt: these are proper nouns and event words that no house clause could ever
# contain, so a hit is always a real leak. The second is scanned over AUTHORED()
# text only, because the inherited clauses legitimately contain some of these
# words - SPARSE names a trophy and a stage as examples of how to draw an
# object, and BUILDING says "one single flat rectangular building" - and a scan
# that fires on the clause doing the enforcing is the mistake this repo has made
# four times now.
BANNED = [
    "BTS", "Grammy", "Grammys", "Academy", "Recording Academy", "Asian", "Asia",
    "Korea", "Korean", "Japan", "Japanese", "Filipino", "Philippines", "Latin",
    "SB19", "BINI", "Jhoanna", "Stray Kids", "HYBE", "JYP", "TWICE", "aespa",
    "Tyla", "Mason", "Harvey", "Cornell", "Billboard", "Coldplay", "Dynamite",
    "Butter", "Arirang", "English", "category", "categories", "nomination",
    "nominee", "submission", "boycott", "award", "ceremony", "idol",
    "K-pop", "Kpop", "fandom", "rulebook", "voter", "voters",
]
# "single" was in this list for the music sense and was removed: it is also the
# ordinary English word in "a single row", which eight scenes use and which the
# inherited ROWOF clause uses too. The music sense is already blocked by song,
# track and album, so the word was costing a false failure and buying nothing.
BANNED_PROSE = ["trophy", "song", "track", "album", "label", "entry",
                "fan", "stage", "microphone", "calendar"]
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
              "pretty", "attractive", "flag", "map"):
        assert not re.search(r'\b' + w + r'\b', scan, re.I), f"scene {n} contains {w!r}"

for n, b in S:
    if "count them carefully" in b.lower():
        assert re.search(r'not \w+ and not \w+', b), f"scene {n} counts without naming neighbours"

print(f"AUDIT PASSED: {len(S)} scenes, {len(INHERIT)} clauses byte-identical against "
      f"two parents, {house} house-clause comparisons, "
      f"subject diff clean across {len(os.listdir(projdir)) - 1} other projects, "
      f"sibling-video argument and motif scans clean, "
      f"{len(tray)} device frames ({len(placed)} with a disc in a tray, first at {RULE}, "
      f"{len(both)} with two discs, first at {min(both)}), "
      f"{len(set(LAY.values()))} layouts, bookend {BOOKEND} identical and nothing else "
      f"repeated, {sum(len(v) for v in BANNED_MOTIFS.values())} foreign motifs absent, "
      f"{len(BANNED)} banned terms scanned")

# ---------------------------------------------------------------- the document
nopeople = [n for n, b in S if "no people in it at all" in b]
nocast_scenes = [n for n, b in S if "contains NO named cast member" in b]
indigo = [n for n, b in S if 'DEEP INDIGO' in cast_comp(b)]
green = [n for n, b in S if 'GRASS GREEN' in cast_comp(b)]
def oxford(ns):
    xs = [str(x) for x in ns]
    return ", ".join(xs[:-1]) + " and " + xs[-1] if len(xs) > 1 else (xs[0] if xs else "none")
st_count = {k: sorted(n for n in tray if state(n) == k) for k in STATES}

HEAD = f"""# Scene doc — BTS Walked Away From the Grammys. Not Everyone Can.

**Style:** [Style 3](../../styles/style-3.md) — full-colour storybook
**Scene mode:** fixed grid, 10s (see [docs/fixed-grid-mode.md](../../docs/fixed-grid-mode.md))
**Runtime:** {chunks['duration_s']}s · **{len(S)} scenes** · one frame per fixed 10s window

Frame N starts at (N−1)×10 seconds, asserted against `03-chunks.json`.
Generated by `gen/gen_scenes.py`, which refuses to build if any audit fails.
Do not hand-edit; edit `gen/scenes.py`. Negative-tested by `gen/negtest.py`:
**23 of 23 perturbations caught.**

---

## READ THIS FIRST: there is a shipped video on this same event

`scripts/04-grammy-bts.txt`, `prompts/04-grammy-bts.md` and `images-grammy/` are
a **finished video about the same news story** — the Grammys' new Asian Pop
category and the BTS refusal. Thirty-one scenes, thirty-four frames, **Style 1**.

This is a **follow-up, not a duplicate**. Almost everything it carries is new:
the November nomination date, the submission counts, the four-agency absence,
the Stray Kids confirmation, the decision to keep the category, the two Filipino
groups entering, and the leverage argument. But "it is a follow-up" is a
judgement, and judgements do not survive a rewrite, so the separation is
**mechanical in two directions**:

1. **The argument.** The generator greps `01-script.txt` for the sibling's own
   evidence — Best World Music Album, the 2021 rename, the Oscars'
   foreign-language category, diversity panels, "the other pile", "segregated" —
   and refuses to build if this narration has drifted into reusing any of it.
2. **The pictures.** The sibling's prompt doc leans on standalone **doors** (ten
   of them), **shelves**, **boxes**, **trophies** and a **pile**. None of those
   words may appear in the authored prose here. That scan runs over `AUTHORED()`
   text with every clause constant subtracted first, because the house
   `BUILDING` clause describes a doorway and the house `SPARSE` clause names a
   trophy as an example object — a scan that fires on the clause doing the
   enforcing is the mistake this repo has now made four times.

The device below was chosen under that constraint.

## The device

**TWO TRAYS, ONE DISC, AND WHICH TRAY THE DISC IS IN.**

The script's spine is one line in the Grammys' entry system: a track may be
entered in **one** performance category. Best Asian Pop Music Performance and
Best Pop Duo or Group Performance are both performance categories, so for any
given song they are mutually exclusive. Everything else in the video follows
from that — what BTS gave up, why the Academy's rebuttal is only half an answer,
and why two Filipino groups entering two songs in two categories is the rule
working rather than a loophole.

So the device is the rule, drawn. Two identical trays standing side by side, and
one disc that can be in one of them or in neither, but **never in both**.

| State | Frames | What it says |
|---|---|---|
| `OUTSIDE` | {len(st_count['OUTSIDE'])} | both trays empty, the disc on the ground between them |
| `IN_LEFT` | {len(st_count['IN_LEFT'])} | the disc in the left tray, the right tray empty |
| `IN_RIGHT` | {len(st_count['IN_RIGHT'])} | the disc in the right tray, the left tray empty |
| `BOTH` | {len(st_count['BOTH'])} | **two** discs, one in each tray |

**What the generator enforces, on every build:**

- every device frame carries the pair, the invariant, and **exactly one** state;
- **no frame ever puts one disc in two trays** — the four state clauses are
  mutually exclusive, each states how many discs exist, and the one-disc states
  are checked for the sentence *there is only ONE disc in this whole drawing*;
- **nothing is placed in a tray before scene {RULE}**, the window where the
  narration states the entry limit, so the device cannot explain itself before
  it has been explained. The {len(early)} device frames before that point are
  all `OUTSIDE`;
- **two discs appear only after scene {ENTERED}**, the section on the groups that
  entered. Earlier, two discs would read as the thing the script spends four
  minutes calling impossible. They land at {oxford(both)};
- a device frame with a figure beside it must name a reserved colour, because
  the whole point of the frame is **whose** choice it is.

**Scenes 27 and 28 are the same picture with the disc moved**, which is the
argument in two frames. Generate 28 **from** 27 in the same thread, back to
back (docs/prompting.md 8).

**The drift rule here is deliberately not the previous project's.**
`jennie-borrowed-cool` refused two device frames in a row, because its device
was one figure and one object and eighteen such frames would have blurred
together. This device is richer — two trays, a disc, sometimes a building,
sometimes a figure — and the rule section **needs** consecutive frames. So the
requirement is that **all nine layouts get used** and that no two consecutive
device frames share **both** their layout and their state.

**Why trays and not doors, shelves or boxes.** See above: all three are the
sibling video's. A shallow open-topped tray standing on the ground is none of
them — not on a wall like a shelf, no lid like a box, and nothing walks through
it.

## The cast

| Role | Colour |
|---|---|
| **The act that walked away** | **deep indigo** ({len(indigo)} scenes) |
| **The acts that entered** | **grass green** ({len(green)} scenes) |
| **The institution** | **charcoal graphite grey** (buildings, trays, ground line) |
| **The song** | **muted gold** (the disc, and nothing else) |

Both cast colours were chosen from the set `bin/check_frames.py` already has
predicates for, **and the audit asserts that** — for the accent and the company
colour too. A cast colour the frame checker cannot test is a cast colour with no
check at all.

**`WARM OCHRE` was the first choice for the entrants and was dropped**, because
it sits next to `MUTED GOLD` and the disc is in most of the set: the checker's
ochre predicate would have had the disc to chew on in every device frame, and at
frame size a green-versus-gold distinction is honest where ochre-versus-gold is
not. The audit refuses to build if warm ochre ever comes back.

**One figure, not seven, and that is a separation too.** The sibling video's
second frame is seven stick figures in a row holding up phone screens, and
seven-in-a-row is its signature image. The act is drawn here as **one** figure
almost everywhere; the row of seven exists for exactly one window — scene 12,
where the narration says all seven posted — and it is pushed to the left of the
frame rather than centred, because docs/prompting.md records a symmetric
arrangement beating an explicit count line.

**The trays, the disc and the bars are all pinned colours.** An object whose
colour is not named takes a reserved colour as soon as no figure in the frame is
using it, and {len(nopeople)} of these {len(S)} frames have no figure in them at
all. The bars are **white**, which is on neither the free list nor the reserved
list, so a bar can collide with nothing.

## No paper anywhere

The script is about a rulebook, so the object was going to be a sheet of paper
unless it was chosen not to be. `docs/fixed-grid-mode.md` records a sheet of
paper failing to generate at all — torn, intact, alone, accompanied, carrying
simulated text or carrying nothing — across two projects and more than a dozen
sends, and its documented remedy is to prefer an envelope, a card or a closed
book. So the rulebook is **a closed book**, drawn shut with no page visible, and
the institution speaks through **an empty speech bubble** — the
building-plus-bubble composition that finally rendered when
`onew-longest-way-back`'s lone document could not be generated at all.

## What is deliberately absent

- **`jennie-borrowed-cool`** owns **THE SLAB, AND WHICH OF TWO THINGS IS
  TALLER**. `SLAB`, `SLAB_FIXED`, `TALL`, `SHORT`, `EMBLEM` and `EMBLEM_HAND`
  are undefined here, so a scene reaching for one raises `NameError` at build
  time, and the prose scan covers *slab*. Nothing in this project compares two
  objects by height.
- **`key-dressed-the-song`** owns **THE HANGER**; **`key-second-stage`** owns
  **THE TWO PLATFORMS**; **`minho-shop-window`** owns **THE SHOP WINDOW**. All
  undefined, all covered by the prose scan.

## Counts

Every number the narration speaks is drawn as **discrete bars with gaps**, never
as tick marks: docs/prompting.md 23 records tick marks defeating every counting
technique in this repo, including the two-group split that fixes bars. The
counting frames are the five new categories (scenes 6, 58, 76), the three
consecutive nominations (31, 32, 41), the two submission totals (9, 51) and the
three nominee thresholds (54, 55).

## NOTES

The act in deep indigo appears in {len(indigo)} scenes, the acts in grass green
in {len(green)}. Scenes 64 and 72 are the only frames holding both.

Scenes with no people in them at all: {oxford(nopeople)}.

That holds only the {len(nopeople)} with **zero** figures, not the
{len(nocast_scenes)} carrying unnamed figures under the no-cast colour rule.

**Scenes {BOOKEND[0]} and {BOOKEND[1]}** are the bookend and their prompts are
asserted byte-identical — and the audit also proves **no other pair of scenes is
byte-identical by accident**. The grid decides the cut points, so a bookend only
exists here because it was written in. **Text identity is not visual identity** —
a repeated bookend has needed four attempts before now — so the second
occurrence gets read by eye like any other frame.

**Scene 5 holds the channel intro and scenes 78 and 79 the sign-off.** Every
window gets a slot on a fixed grid, but those spans are the editor's: the audit
requires no named cast and no device in any of the three. Scene 5 straddles, so
its second half is the June announcement.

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
