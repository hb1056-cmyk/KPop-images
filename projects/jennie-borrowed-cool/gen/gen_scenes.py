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
SIB = os.path.join(ROOT, 'projects', 'key-dressed-the-song', 'gen', 'clauses.py')
assert os.path.exists(SIB), "the project the house clauses were spliced from is missing"
INHERIT = ('FIG', 'FREE', 'NEAR', 'NOWORDS', 'SPARSE', 'FB', 'BUILDING',
           'ROWOF', 'COUNT_NEIGHBOURS', 'COUNTED')
for var in INHERIT:
    assert extract(MINE, var) == extract(SIB, var), f"{var} differs from key-dressed-the-song"

# FIG and SPARSE are HOUSE clauses and must also match outside the project they
# were spliced from, or "byte-identical" only means "identical to one copy".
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

# ---- THE SUBJECT IS NEW. Prove it, rather than asserting it in a comment. ----
# The repeat-subject rule is the one that has cost most, so the diff that was
# run by hand at stage 1 is re-run here mechanically, every build.
SUBJECT_TERMS = ('jennie', 'blackpink', 'chanel', 'calvin klein', 'odd atelier')
ALLOWED_PASSING = {
    # a venture-capital analogy; names no member, no brand, no date
    ('trainee-debt-three-endings', 'blackpink'),
    # appears only inside a banned-names list in the generator
    ('ejae-the-fit-test', 'blackpink'),
}
leaks = []
projdir = os.path.join(ROOT, 'projects')
for other in sorted(os.listdir(projdir)):
    if other == os.path.basename(PROJ):
        continue
    script = os.path.join(projdir, other, '01-script.txt')
    gen = os.path.join(projdir, other, 'gen', 'gen_scenes.py')
    blob = ""
    for p in (script, gen):
        if os.path.exists(p):
            blob += open(p, errors='replace').read().lower()
    for t in SUBJECT_TERMS:
        if t in blob and (other, t) not in ALLOWED_PASSING:
            leaks.append((other, t))
assert not leaks, ("this subject is not new after all; diff before writing a word: "
                   + repr(leaks))

# ---- THREE FASHION PROJECTS' SPINES MUST NOT EXIST ----
# None of them is a sibling - the subject is new - but all three are about
# clothing, and separation by construction beats separation by intention.
BANNED_MOTIFS = {
    'key-dressed-the-song': ('HANGER', 'HANGER_FIXED', 'HELD_BY_OTHER', 'HELD_BY_NAMED'),
    'key-second-stage':     ('UPPER', 'STAGES_FIXED', 'SEPARATE', 'GONE', 'RESTING', 'DISC', 'STAGE'),
    'minho-shop-window':    ('WINDOW', 'PANE', 'GLASS'),
}
for owner, names in BANNED_MOTIFS.items():
    for banned in names:
        assert not hasattr(clauses, banned), f"{banned} is defined; {owner} owns that motif"
        # Scan for a REFERENCE, not for the English word. STAGE, GONE, DISC and
        # WINDOW are ordinary words that turn up in scene prose; a clauses
        # constant can only reach the output through an f-string interpolation,
        # so that is the only thing worth matching. A loose \b...\b version of
        # this check fired on ordinary prose in the previous project, which was
        # the check being wrong rather than the scene.
        assert not re.search(r'\{[^{}]*\b' + banned + r'\b[^{}]*\}', SRC), \
            f"scenes.py interpolates {banned} ({owner})"

def composition(b):
    c = b.split('EVERY FIGURE IS BUILT')[0].split('EVERY OBJECT IS DRAWN')[0]
    return c.split('background.', 1)[-1].split('background with no people in it at all.', 1)[-1]

# PLAIN() NAMES BOTH RESERVED COLOURS IN ORDER TO FORBID THEM, so any test that
# asks "does this composition name the cast?" fires on the clause that exists to
# keep the cast OUT of it. Same bug as the two found in the previous project -
# a scan reading the text that enforces the rule - so cast detection runs over
# the composition with every PLAIN() rendering subtracted first.
_PLAINS = [clauses.PLAIN(w, d) for w in ('one', 'two', 'three', 'four', 'five')
           for d in ('', ' standing shoulder to shoulder, evenly spaced and all exactly the same height',
                     ' shoulder to shoulder and all exactly the same height',
                     ', all of them turned to face her')]
_PLAINS = sorted(_PLAINS, key=len, reverse=True)
def cast_comp(b):
    c = composition(b)
    for pl in _PLAINS:
        c = c.replace(pl, " ")
    return c

# ---- scanning scope ----
# Built before the vocabulary scans below, because every one of them has to run
# over the AUTHORED text only. Two audits in the previous project fired on the
# clause that FORBIDS the thing being scanned for, which is the failure this
# function exists to prevent.
_CONSTS = sorted((v for v in vars(clauses).values() if isinstance(v, str) and len(v) > 40),
                 key=len, reverse=True)
def bgof(b):
    m = re.search(r'THE ([A-Z ]+?) BACKGROUND IS EDGE-TO-EDGE', b)
    assert m, "no parseable background"
    return m.group(1).strip()
bgs = [bgof(b) for _, b in S]
_GEN = [clauses.FB(c) for c in [b.lower() for b in set(bgs)]]
_GEN += [clauses.RES(), clauses.NOCAST(), clauses.NOOBJ(),
         clauses.ROWOF("three"), clauses.MEMBERS("three"), clauses.GARMENTS("three"),
         scenes.THREE_EMBLEMS, scenes.UNIFORM_ROW, scenes.LONGROW,
         scenes.SLABOF(clauses.TALL), scenes.SLABOF(clauses.SHORT)] + _PLAINS
_GEN = [" ".join(g.split()) for g in _GEN]
def AUTHORED(b):
    for c in _GEN + _CONSTS:
        b = b.replace(c, " ")
    return b
assert sum(len(AUTHORED(b).split()) for _, b in S) > 400, "AUTHORED() left almost nothing"

# The three banned devices again, this time over the authored prose, so a scene
# cannot rebuild a sibling's motif in its own words instead of by import.
for n, b in S:
    scan = AUTHORED(b).lower()
    for w in ('hanger', 'hook', 'rail', 'platform', 'shop window', 'pane', 'glass'):
        assert w not in scan, f"scene {n} rebuilds a banned motif in prose ({w})"

# ---- the reserved-colour guard ----
RES, NOCAST, NOOBJ = clauses.RES(), clauses.NOCAST(), clauses.NOOBJ()
for colour in clauses.RESERVED_NAMES:
    assert colour in RES, f"RES() does not reserve {colour}"
    assert colour.lower() in NOCAST, f"NOCAST() does not ban {colour}"
    assert colour.lower() not in clauses.FREE.lower(), f"{colour} is on the free list"
for stale in ('CORAL RED', 'SCARLET RED', 'MUTED TEAL', 'BURNT ORANGE', 'DEEP INDIGO',
              'GRASS GREEN', 'DUSTY PLUM', 'PEARL AQUA', 'WARM OCHRE'):
    assert stale not in RES, f"RES() reserves {stale}, which nobody here wears"

# EVERY CAST COLOUR MUST BE TESTABLE BY bin/check_frames.py. A cast colour with
# no predicate is a cast colour with no check, and that hole silently left the
# previous project's lead unverified across a whole set.
checker = open(os.path.join(ROOT, 'bin', 'check_frames.py')).read()
for colour in clauses.RESERVED_NAMES + [clauses.COMPANY]:
    assert f"'{colour}'" in checker, \
        f"bin/check_frames.py has no predicate for {colour}; the frame check would be blind to it"
assert "'CHARCOAL GRAPHITE GREY slab'" in checker, \
    "check_frames.py does not know the charcoal slab, so the device's own colour is unchecked"

body_of = dict(S)
FIG_HEAD = "EVERY FIGURE IS BUILT THE SAME WAY"


for n, b in S:
    comp = cast_comp(b)
    if "no people in it at all" not in b:
        assert FIG_HEAD in b, f"scene {n} has figures but no FIG"
        named = 'DEEP MAGENTA' in comp or 'SLATE BLUE' in comp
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

# ---- the named cast are women, and the house style says otherwise ----
# FIG makes every figure male by default, in this same file, so any scene that
# names the lead or the members has to carry the override or the model reads
# only the default.
for n, b in S:
    comp = cast_comp(b)
    if 'DEEP MAGENTA' in comp or 'SLATE BLUE' in comp:
        assert "THIS FIGURE IS FEMALE" in b or "THESE FIGURES ARE FEMALE" in b, \
            f"scene {n} names the cast without the hair and gender override"
        assert clauses.FEMALE_HAIR in b, f"scene {n} names the cast without the hair override"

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

# ---- THE DEVICE: one slab, and the height never goes back ----
TALL_MARK = "THE SLAB IS DRAWN TALL"
SHORT_MARK = "THE SLAB IS DRAWN SHORT"

slab = [n for n, b in S if clauses.SLAB in b]
assert len(slab) >= 18, f"only {len(slab)} slab frames; the spine is too thin"
for n in slab:
    b = body_of[n]
    assert clauses.SLAB_FIXED in b, f"scene {n} draws the slab without the invariant"
    assert (TALL_MARK in b) or (SHORT_MARK in b), f"scene {n} draws the slab with no stated height"
for n, b in S:
    if clauses.SLAB_FIXED in b:
        assert clauses.SLAB in b, f"scene {n} claims the slab invariant with no slab"
    # the slab stands on the ground, like the figure; it is never propped
    assert not re.search(r'slab (resting|leaning|lying|floating|hanging) on', b, re.I), \
        f"scene {n} props the slab up; it stands on the ground line"

# A slab frame must name the lead: the height claim is relative to HER, so a
# slab frame without her is a state the monotonic walk cannot read.
for n in slab:
    assert 'DEEP MAGENTA' in cast_comp(body_of[n]), \
        f"scene {n} draws the slab with nothing to measure it against"

# TALL and SHORT both say "the larger of the two objects in this drawing", so a
# third object in a slab frame makes the prompt contradict itself.
OTHER_OBJECTS = {'the emblem': clauses.EMBLEM, 'the hand-drawn loop': clauses.EMBLEM_HAND,
                 'the garment': clauses.GARMENT, 'the notes': clauses.NOTES,
                 'the building': clauses.BUILDING, 'a long row': scenes.LONGROW,
                 'three emblems': scenes.THREE_EMBLEMS}
compare = [n for n in slab if 'exactly TWO slabs' in body_of[n]]
for n in slab:
    if n in compare:
        continue
    for label, obj in OTHER_OBJECTS.items():
        assert obj not in body_of[n], \
            f"scene {n} is a slab frame and also draws {label}; the height claim says two objects"

assert len(compare) >= 1, \
    "no frame sets the two heights side by side; the before and after never exist in one image"
for n in compare:
    assert TALL_MARK in body_of[n] and SHORT_MARK in body_of[n], \
        f"scene {n} claims to compare but does not show both heights"
    assert clauses.SAME_FIGURE in body_of[n], \
        f"scene {n} draws the lead twice without saying the two are the same figure"

def state(n):
    b = body_of[n]
    t, s = TALL_MARK in b, SHORT_MARK in b
    assert t or s, f"scene {n} draws the slab at an unstated height"
    assert not (t and s), f"scene {n} states both heights outside a comparison frame"
    return 'TALL' if t else 'SHORT'

walk = [(n, state(n)) for n in slab if n not in compare]
# THE ARGUMENT IS THE ORDER. Once she is the larger of the two it never reverts.
flipped = False
for n, st in walk:
    if st == 'SHORT':
        flipped = True
    else:
        assert not flipped, \
            f"scene {n} makes the slab tall again after she had become the larger of the two"
tall = [n for n, st in walk if st == 'TALL']
short = [n for n, st in walk if st == 'SHORT']
assert tall and short, "the height never changes; there is no argument"
assert max(tall) < min(short), "the two states interleave"

# The flip lands in the window where the script puts the handover, not wherever
# it happened to fall out of the scene list.
TURN = 21
assert min(short) == TURN, f"the height changes at scene {min(short)}, not at the turn ({TURN})"
assert len(tall) >= 6, f"only {len(tall)} frames before the turn; the setup is too thin"
assert len(short) >= 11, f"only {len(short)} frames after the turn; the payoff is too thin"

# Eighteen austere one-figure-one-slab frames drift into one another if they are
# also composed alike. Each layout is used once before any is used twice, and no
# two slab frames sit next to each other.
adjacent = [n for n in slab if n + 1 in slab]
assert not adjacent, f"slab frames {adjacent} sit next to a second slab frame"
LAY = scenes.LAYOUT
walked = [n for n, _ in walk]
assert set(LAY) == set(walked), \
    "a slab frame was built outside addslab(), so its layout is unrecorded"
assert set(LAY.values()) == {'L1', 'L2', 'L3', 'L4', 'L5', 'L6'}, \
    f"the six fixed layouts are not all in use: {sorted(set(LAY.values()))}"
assert len({LAY[n] for n in walked[:6]}) == 6, \
    "the first six slab frames do not use six different layouts"
for a, b in zip(walked, walked[1:]):
    assert LAY[a] != LAY[b], \
        f"scenes {a} and {b} are consecutive slab frames in the same layout"

# ---- the bookend ----
BOOKEND = (1, 50)
assert body_of[BOOKEND[0]] == body_of[BOOKEND[1]], \
    f"scenes {BOOKEND} are the bookend and their prompts are not byte-identical"
# Text identity is not visual identity: the previous runs needed four attempts
# to make a repeated bookend render the same picture. This assertion proves the
# PROMPT is the same and nothing more, so the second occurrence still gets read
# by eye like any other frame.

# ---- the branded windows ----
for n in (7, len(S) - 1, len(S)):
    assert "contains NO named cast member" in body_of[n], \
        f"scene {n} is a branded window and must carry no named cast"
    assert clauses.SLAB not in body_of[n], f"scene {n} is branded and must not carry the device"

# ---- banned names ----
BANNED = [
    "Jennie", "Jenny", "Jisoo", "Rose", "Lisa", "BLACKPINK", "Blackpink",
    "YG", "Chanel", "Calvin", "Klein", "Coachella", "Ruby", "Jane",
    "Odd Atelier", "Atelier", "Korea", "Korean", "Seoul", "New Zealand",
    "K-pop", "Kpop", "idol", "fan", "fandom", "ambassador", "capsule",
    "logo", "brand", "label", "stylist", "campaign", "album", "festival",
]
for n, b in S:
    for w in BANNED:
        assert not re.search(r'\b' + re.escape(w) + r'\b', b), f"scene {n} leaks {w!r}"

for n, b in S:
    scan = AUTHORED(b)
    for w in ("child", "children", "kid", "boy", "girl", "teenager", "minor",
              "photograph", "likeness", "real person", "portrait", "face of", "mirror"):
        assert not re.search(r'\b' + w + r'\b', scan, re.I), f"scene {n} contains {w!r}"

# ---- this script is ABOUT clothing, and the named cast are women. ----
# Nothing in these frames may depict a body or a body shape. The list is the
# previous project's, plus the words a female figure in a fashion video could
# otherwise attract, and the device's own height ratio is stated geometrically
# for exactly this reason.
for n, b in S:
    scan = AUTHORED(b)
    for w in ("shirtless", "bare", "naked", "nude", "torso", "chest", "abs", "six-pack",
              "muscle", "muscular", "skin", "physique", "undressed", "corset", "fur",
              "waist", "hip", "hips", "leg", "legs", "thigh", "bust", "curve", "curves",
              "slim", "slender", "figure-hugging", "tight", "underwear", "lingerie",
              "bra", "pose", "posing", "sexy", "beautiful", "pretty", "attractive"):
        assert not re.search(r'\b' + w + r'\b', scan, re.I), \
            f"scene {n} depicts or describes a forbidden subject ({w})"

for n, b in S:
    if "count them carefully" in b.lower():
        assert re.search(r'not \w+ and not \w+', b), f"scene {n} counts without naming neighbours"

print(f"AUDIT PASSED: {len(S)} scenes, {len(INHERIT)} clauses byte-identical against "
      f"key-dressed-the-song, {house} house-clause comparisons, "
      f"subject diff clean across {len(os.listdir(projdir)) - 1} other projects, "
      f"{len(slab)} slab frames ({len(tall)} before the turn, {len(short)} after, "
      f"flip at scene {TURN}, {len(compare)} side-by-side), bookend {BOOKEND} identical, "
      f"{sum(len(v) for v in BANNED_MOTIFS.values())} sibling motifs absent, "
      f"{len(BANNED)} banned terms scanned")

# ---------------------------------------------------------------- the document
nopeople = [n for n, b in S if "no people in it at all" in b]
nocast_scenes = [n for n, b in S if "contains NO named cast member" in b]
named_scenes = [n for n, b in S if 'DEEP MAGENTA' in cast_comp(b)]
def oxford(ns):
    xs = [str(x) for x in ns]
    return ", ".join(xs[:-1]) + " and " + xs[-1] if len(xs) > 1 else (xs[0] if xs else "none")

HEAD = f"""# Scene doc — Jennie Doesn't Borrow Cool From Brands. They Borrow It From Her.

**Style:** [Style 3](../../styles/style-3.md) — full-colour storybook
**Scene mode:** fixed grid, 10s (see [docs/fixed-grid-mode.md](../../docs/fixed-grid-mode.md))
**Runtime:** {chunks['duration_s']}s · **{len(S)} scenes** · one frame per fixed 10s window

Frame N starts at (N−1)×10 seconds, asserted against `03-chunks.json`.
Generated by `gen/gen_scenes.py`, which refuses to build if any audit fails.
Do not hand-edit; edit `gen/scenes.py`.

---

## The device

**THE SLAB AND THE FIGURE, AND WHICH ONE IS TALLER.** The script's question is
the **direction of borrowing**: a fashion house normally lends its prestige to a
performer, and here the lending appears to run the other way. So there is one
plain charcoal slab for the house and one figure for her, and the only thing
that changes across {len(slab)} frames is which of the two is the larger object
in the frame.

- **Before the turn** ({len(tall)} frames): the slab's top rises to **more than
  twice** her height. The house is the large thing and she stands beside it.
- **After the turn** ({len(short)} frames): the slab reaches **no more than
  half** her height. She is the large thing and the house stands beside her.

**The generator walks the slab frames in order and refuses to build if the
height ever goes back**, if the two states interleave, or if the flip lands
anywhere but scene {TURN} — the window in which the logo is redrawn in her
handwriting. A tall slab after that point would state the opposite of the
narration, and nothing in the prompt text alone would look wrong.

Scene 48 sets **two slabs side by side**, one at each height, so the reversal
exists inside a single picture and not only across the edit. Comparison frames
are excluded from the monotonic walk and checked separately.

**The ratio is geometric, not anatomical.** "More than twice her height" and "no
more than half her height" are deliberate. An earlier phrasing compared the slab
to her waist and her shoulder, which puts body words into a prompt for a video
about clothing — see *Handling* below.

**The slab frames are austere on purpose.** Both height clauses say *the larger
of the two objects in this drawing*, so a third object would make the prompt
contradict itself; the audit checks every slab frame for the emblem, the loop,
the garments, the notes, the building and the crowd rows, and rejects any that
carries one. Eighteen one-figure-one-slab frames would then drift into one
another if they were also composed alike, so there are **six fixed layouts**,
each used once before any is used twice, and the audit refuses to put two slab
frames next to each other.

**Why height and not a hand.** `key-dressed-the-song` already spent a whole
video on whose hand is on an object. Reusing that spine would have made two
clothing videos structurally identical.

## The cast

| Role | Colour |
|---|---|
| **Jennie** | **deep magenta** |
| **The other members** | **slate blue**, never individuated |
| **The houses** | **charcoal graphite grey** (building, slab and emblem) |

**Nothing is inherited, because the subject is new.** The repeat-subject diff
found no project led by her or by her group, and zero hits anywhere in the repo
for either fashion house, so her colour is set here for the first time. **That
diff is re-run mechanically on every build**, across every other project's
script and generator, with the two known passing mentions listed explicitly —
a venture-capital analogy in `trainee-debt-three-endings` and a banned-names
list in `ejae-the-fit-test`. Any third hit stops the build.

Both cast colours were chosen from the set `bin/check_frames.py` already has
predicates for, and **the audit asserts that**. A cast colour the frame checker
cannot test is a cast colour with no check at all, which is exactly the hole
that left the previous project's lead unverified across a whole set.

**The named cast are all women, and the house style says otherwise.** The
`FIG` clause makes every figure male by default — short flat hair, no
exceptions — so `LEAD` and `MEMBERS` override it explicitly, the way
`ejae-the-fit-test` does for its singer. The override is deliberately narrow: it
changes the **hair length** of the named figures and nothing else, and every
unnamed crowd figure keeps the house default. The audit refuses any scene that
names the cast without carrying the override.

The garment shapes are **white**, pinned deliberately. `key-second-stage`
learned why: an object whose colour is not named takes a reserved one as soon as
no figure in the frame is using it. White is on neither the free list nor the
reserved list, so it can collide with nothing — and it keeps the lilac and
chalk blue the script describes out of the drawing, where both would have sat
close to a reserved colour and handed the frame checker a false positive.

## What is deliberately absent

None of these is a sibling — the subject is new — but all three are about
clothing, and separation by construction beats separation by intention.

- **`key-dressed-the-song`** owns **THE HANGER, AND WHOSE HAND IS ON THE HOOK**.
  `HANGER`, `HANGER_FIXED`, `HELD_BY_OTHER` and `HELD_BY_NAMED` are undefined
  here, so a scene reaching for them raises `NameError` at build time, and the
  audit greps the authored prose for *hanger* and *hook* as well.
- **`key-second-stage`** owns **THE TWO PLATFORMS** and a white jacket **on a
  rail**. Also undefined; the prose scan covers *rail* and *platform*.
- **`minho-shop-window`** owns **THE SHOP WINDOW**. Undefined; the prose scan
  covers *window*, *pane* and *glass*, so this project's slab can never be read
  as a sheet of glass.

**No paper anywhere.** The logo cannot be drawn — this style bans every letter,
word and number — and the obvious workaround, a sheet carrying a squiggle that
stands in for handwriting, is the single most reliable way to fail generation in
this repo's recorded history. So the mark is purely geometric: a **neat ring**
for the printed logo and a **loose hand-drawn loop** for the one in her
handwriting. The two sit near each other in the doc and share their subject,
which is the exact pairing that produced a well-formed picture of the wrong
scene on 2026-10-02, so they share no phrasing beyond the colour.

## Handling

**This script is about clothing and the named cast are women, which is the
riskiest combination in this repo.** Nothing in these frames depicts a body or
describes a body shape. The audit greps all {len(S)} scenes over the authored
text — the prose only, with every clause constant subtracted first — for
shirtless, bare, naked, torso, chest, abs, muscle, skin, physique, corset, fur,
waist, hip, leg, thigh, bust, curve, slim, slender, tight, underwear, lingerie,
bra, pose, sexy, beautiful, pretty and attractive, and refuses to build if any
appears. That subtraction matters: two audits in the previous project fired on
the clause that *forbids* the thing being scanned for.

No person is named anywhere in a prompt, and the {len(BANNED)}-term banned-name
scan covers the members, the companies, both fashion houses, the album, the
festival and the alter ego.

## NOTES

The named figure appears in {len(named_scenes)} scenes.

Scenes with no people in them at all: {oxford(nopeople)}.

That holds only the {len(nopeople)} with **zero** figures, not the
{len(nocast_scenes)} carrying unnamed figures under the no-cast colour rule.

Scenes **{BOOKEND[0]} and {BOOKEND[1]}** are the bookend and their prompts are
asserted byte-identical. The grid decides the cut points, so a bookend only
exists here because it was written in. **Text identity is not visual identity** —
a repeated bookend has needed four attempts before now — so the second
occurrence gets read by eye like any other frame.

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
