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
    m = re.search(r'^' + var + r' *=', s, re.M)
    assert m, f"{var} not found in {path}"
    return s[m.start():s.index("\n\n", m.start())]
MINE = os.path.join(HERE, 'clauses.py')
SIB = os.path.join(ROOT, 'projects', 'minho-the-long-way-around', 'gen', 'clauses.py')
assert os.path.exists(SIB), "the Minho precedent is missing; the palette is unverifiable"
INHERIT = ('FIG', 'SPARSE', 'NOWORDS', 'FREE')
for var in INHERIT:
    assert extract(MINE, var) == extract(SIB, var), f"{var} differs from minho-the-long-way-around"
house = 0
for other in ('shinee-grief-audit', 'shinee-tribute-came-last', 'key-second-stage'):
    p = os.path.join(ROOT, 'projects', other, 'gen', 'clauses.py')
    if not os.path.exists(p):
        continue
    for var in ('FIG', 'SPARSE'):
        assert extract(MINE, var) == extract(p, var), f"{var} differs from {other}"
        house += 1
assert house >= 4, f"only {house} house-clause comparisons ran"

# Minho's colour must be the one the Minho-led precedent set, for the stated reason
sibdoc = os.path.join(ROOT, 'projects', 'minho-the-long-way-around', '03-scenes.md')
assert os.path.exists(sibdoc)
assert 'scarlet red' in open(sibdoc).read().lower(), "the precedent does not use scarlet red"
assert 'SCARLET RED' in clauses.MINHO, "Minho lost scarlet red in the copy"

# ---- TWO PROJECTS' SPINES MUST NOT EXIST ----
BANNED_MOTIFS = {
    'shinee-grief-audit': ('VIEWFINDER', 'FRAME_FIXED', 'INSIDE', 'OUTSIDE', 'EMPTYBUBBLE', 'WINDKEY'),
    'minho-the-long-way-around': ('PUZZLE', 'SHELF', 'TORCH', 'MEDAL', 'TROPHY'),
}
for owner, names in BANNED_MOTIFS.items():
    for banned in names:
        assert not hasattr(clauses, banned), f"{banned} is defined; {owner} owns that motif"
        assert not re.search(r'\b' + banned + r'\b', SRC), f"scenes.py references {banned} ({owner})"
# and the window must never collapse into yesterday's corner brackets
alltext = " ".join(b for _, b in S)
assert 'corner bracket' not in alltext.lower(), \
    "a scene draws corner brackets; shinee-grief-audit owns that device"

# ---- the reserved-colour guard ----
RES, NOCAST = clauses.RES(), clauses.NOCAST()
for colour in clauses.RESERVED_NAMES:
    assert colour in RES, f"RES() does not reserve {colour}"
    assert colour.lower() in NOCAST, f"NOCAST() does not ban {colour}"
    assert colour.lower() not in clauses.FREE.lower(), f"{colour} is on the free list"
for stale in ('DEEP INDIGO', 'GRASS GREEN', 'WARM OCHRE', 'DUSTY PLUM', 'PEARL AQUA',
              'MUTED TEAL', 'DEEP MAGENTA'):
    assert stale not in RES, f"RES() reserves {stale}, which nobody here wears"
assert 'NEVER a garment' in RES, "the flame is not protected from becoming clothing"

body_of = dict(S)
FIG_HEAD = "EVERY FIGURE IS BUILT THE SAME WAY"
def composition(b):
    c = b.split('EVERY FIGURE IS BUILT')[0].split('EVERY OBJECT IS DRAWN')[0]
    return c.split('background.', 1)[-1].split('background with no people in it at all.', 1)[-1]

for n, b in S:
    comp = composition(b)
    if "no people in it at all" not in b:
        assert FIG_HEAD in b, f"scene {n} has figures but no FIG"
        named = 'SCARLET RED' in comp
        if named:
            assert "RESERVED COLOURS" in b, f"scene {n} names cast, no RES"
            assert "contains NO named cast member" not in b, f"scene {n} names cast and denies it"
        else:
            assert "contains NO named cast member" in b, f"scene {n} unnamed figures, no NOCAST"
    else:
        assert FIG_HEAD not in b, f"scene {n} says no people but carries FIG"
        assert "RESERVED COLOURS" not in b, f"scene {n} no people, carries RES"
        assert 'SCARLET RED' not in comp, f"scene {n} says no people but uses the cast colour"

for n, b in S:
    assert "EVERY OBJECT IS DRAWN FLAT AND SIMPLE" in b, f"scene {n} missing SPARSE"
    assert "BACKGROUND IS EDGE-TO-EDGE" in b, f"scene {n} missing FB"
    assert clauses.NOWORDS in b, f"scene {n} missing NOWORDS"

# ---- backgrounds ----
def bgof(b):
    m = re.search(r'THE ([A-Z ]+?) BACKGROUND IS EDGE-TO-EDGE', b)
    assert m, "no parseable background"
    return m.group(1).strip()
FREE_COLOURS = [c.strip().upper() for c in clauses.FREE.split(',')]
for n, b in S:
    bg = bgof(b)
    assert bg in FREE_COLOURS, f"scene {n} background {bg} is not on the free list"
    assert bg not in clauses.RESERVED_NAMES, f"scene {n} background {bg} is reserved"
    comp = composition(b)
    assert not re.search(r'\b' + re.escape(bg) + r'\b', comp), \
        f"scene {n}: an object is {bg} and so is the background"
bgs = [bgof(b) for _, b in S]
same = [i + 1 for i in range(len(bgs) - 1) if bgs[i] == bgs[i + 1]]
assert not same, f"scenes {same} share a background with the next scene"

# ---- THE DEVICE: one window, and its contents only ever accumulate ----
WIN_MARK = "one large upright rectangular shop window"
win = [n for n, b in S if WIN_MARK in b]
assert len(win) >= 18, f"only {len(win)} window frames; the spine is too thin"
for n in win:
    assert clauses.WINDOW_FIXED in body_of[n], f"scene {n} draws the window without the invariant"
for n, b in S:
    if clauses.WINDOW_FIXED in b:
        assert WIN_MARK in b, f"scene {n} claims the window invariant with no window"
# the window is a CLOSED rectangle, never brackets
for n in win:
    assert 'COMPLETE unbroken rectangle' in body_of[n], f"scene {n} may draw the window open-sided"

def objcount(n):
    """How many of the three things stand in the window beside him."""
    b = body_of[n]
    if 'exactly THREE other things' in b: return 3
    if 'exactly TWO other things' in b:   return 2
    if 'exactly ONE other thing' in b:    return 1
    return 0

# THE ARGUMENT IS THE ORDER. The count must never fall as the video runs: a
# frame with all three early would say the opposite of the script.
occupied = [n for n in win if 'behind the sill, is' in body_of[n]]
counts = [(n, objcount(n)) for n in occupied]
running = 0
for n, c in counts:
    assert c >= running, \
        f"scene {n} shows {c} objects after an earlier frame showed {running}; the window must only fill up"
    running = max(running, c)
assert counts[0][1] == 0, "the first occupied window already has contents; the arc starts full"
assert counts[-1][1] == 3, "the last occupied window is not full; the arc never pays off"
full = [n for n, c in counts if c == 3]
assert len(full) >= 6, f"only {len(full)} full-window frames; the payoff is too thin"
# and the full window may not appear before the turn, which is where the script
# starts listing what he put there
TURN = 48
assert min(full) >= TURN, f"the full window appears at scene {min(full)}, before the turn at {TURN}"

# the three objects are the same three every time they appear together
for n in full:
    b = body_of[n]
    for obj in (clauses.SHEET, clauses.SCREEN, clauses.FLAME):
        assert obj in b, f"scene {n} is a full window missing one of the three objects"

# THE FLAME IS NEVER WORN, in any scene - not only in the ones that draw it.
# The first version only checked frames that already contained the FLAME
# constant, so a burnt-orange jacket in a frame with no flame sailed straight
# through. A reserved colour has to be policed everywhere, not where its own
# object happens to be.
for n, b in S:
    comp = composition(b)
    assert not re.search(r'BURNT ORANGE\s+\w*\s*(jacket|trousers|shoes|coat|garment)', comp, re.I), \
        f"scene {n} puts the flame colour on a garment"
    # and burnt orange may only ever belong to the flame itself
    if 'BURNT ORANGE' in comp:
        assert clauses.FLAME in b, f"scene {n} uses BURNT ORANGE on something that is not the flame"

# ---- the side-by-side comparison must actually be drawn ----
compare = [n for n, b in S if 'exactly TWO identical copies of' in b and WIN_MARK in b]
assert len(compare) >= 2, \
    f"only {len(compare)} frames set two windows side by side; the before/after is never shown in one image"

# ---- the branded windows ----
for n in (6, len(S)):
    assert "contains NO named cast member" in body_of[n], \
        f"scene {n} is a branded window and must carry no named cast"

# ---- banned names ----
BANNED = [
    "Minho", "SHINee", "Shinee", "Onew", "Key", "Taemin", "Jonghyun", "SM",
    "Inkigayo", "Korea", "Korean", "Seoul", "K-pop", "Kpop", "Netflix",
    "idol", "fan", "fandom", "visual", "comeback", "album", "drama",
]
for n, b in S:
    for w in BANNED:
        assert not re.search(r'\b' + re.escape(w) + r'\b', b), f"scene {n} leaks {w!r}"

# ---- scanning scope ----
_CONSTS = sorted((v for v in vars(clauses).values() if isinstance(v, str) and len(v) > 40),
                 key=len, reverse=True)
_GEN = [clauses.FB(c) for c in [b.lower() for b in set(bgs)]]
_GEN += [clauses.RES(), clauses.NOCAST(), clauses.ROWOF("five"), clauses.ROWOF("many")]
_GEN = [" ".join(g.split()) for g in _GEN]
def AUTHORED(b):
    for c in _GEN + _CONSTS:
        b = b.replace(c, " ")
    return b
assert sum(len(AUTHORED(b).split()) for _, b in S) > 400, "AUTHORED() left almost nothing"

for n, b in S:
    scan = AUTHORED(b)
    for w in ("child", "children", "kid", "boy", "girl", "teenager", "minor",
              "photograph", "likeness", "real person", "portrait", "face of", "mirror"):
        assert not re.search(r'\b' + w + r'\b', scan, re.I), f"scene {n} contains {w!r}"

# ---- this script is ABOUT someone's appearance. Nothing may depict a body. ----
for n, b in S:
    scan = AUTHORED(b)
    for w in ("shirtless", "bare", "naked", "nude", "torso", "chest", "abs", "six-pack",
              "muscle", "muscular", "skin", "body", "physique", "undressed", "fur"):
        assert not re.search(r'\b' + w + r'\b', scan, re.I), \
            f"scene {n} depicts a forbidden subject ({w})"

for n, b in S:
    if "count them carefully" in b.lower():
        assert re.search(r'not \w+ and not \w+', b), f"scene {n} counts without naming neighbours"

print(f"AUDIT PASSED: {len(S)} scenes, {len(INHERIT)} clauses byte-identical against "
      f"minho-the-long-way-around, {house} house-clause comparisons, {len(win)} window frames, "
      f"{len(occupied)} occupied running {counts[0][1]} -> {counts[-1][1]} objects with "
      f"{len(full)} full windows from scene {min(full)}, {len(compare)} side-by-side comparisons, "
      f"{sum(len(v) for v in BANNED_MOTIFS.values())} sibling motifs absent, "
      f"{len(BANNED)} banned terms scanned")

# ---------------------------------------------------------------- the document
nopeople = [n for n, b in S if "no people in it at all" in b]
nocast_scenes = [n for n, b in S if "contains NO named cast member" in b]
named = [n for n, b in S if 'SCARLET RED' in composition(b)]
def oxford(ns):
    xs = [str(x) for x in ns]
    return ", ".join(xs[:-1]) + " and " + xs[-1] if len(xs) > 1 else (xs[0] if xs else "none")

HEAD = f"""# Scene doc — Nineteen Years in the Window

**Style:** [Style 3](../../styles/style-3.md) — full-colour storybook
**Scene mode:** fixed grid, 10s (see [docs/fixed-grid-mode.md](../../docs/fixed-grid-mode.md))
**Runtime:** {chunks['duration_s']}s · **{len(S)} scenes** · one frame per fixed 10s window

Frame N starts at (N−1)×10 seconds, asserted against `03-chunks.json`.
Generated by `gen/gen_scenes.py`, which refuses to build if any audit fails.
Do not hand-edit; edit `gen/scenes.py`.

---

## The device

**THE SHOP WINDOW**, which is the script's own metaphor: a group's visual is
the window a passer-by sees from the street, and the question is whether there
is any reason to walk in. {len(win)} frames carry it.

**The argument is accumulation, and the audit enforces the order.** Across the
video the window fills up:

- it starts with the figure and **nothing else** beside him;
- one object joins him at scene 38, two at 40;
- the full set of three — a sheet of lyrics, a blank screen, a flame — appears
  from scene {min(full)}, and in {len(full)} frames after it.

The generator walks the occupied-window frames in order and **refuses to build
if the count ever falls**, or if a full window appears before the turn at
scene {TURN}. A frame showing all three early would state the opposite of the
script, and nothing in the prompt text alone would look wrong.

{len(compare)} frames set **two windows side by side**, one empty-handed and one
full, so the before and after exist in a single image rather than only across
the edit.

## The cast

| Role | Colour |
|---|---|
| **Minho** | **scarlet red** |
| **The flame** | **burnt orange** — never a garment |
| **The company** | **charcoal graphite grey** |

**Scarlet red is inherited deliberately from `minho-the-long-way-around`**,
which re-cast him out of the ensemble palettes and gave the reason: scarlet is
on-theme for *Flaming Charisma*. This video leans on that nickname harder than
any before it, so the choice is reused rather than reopened. The audit reads
that project's scene doc and asserts the colour is still in use.

**No other member is named anywhere in this script**, so none of the ensemble
reservations apply and none are made. The flame gets its own reserved colour
rather than borrowing his, so that it reads as a separate symbol instead of
part of his clothing — and the audit asserts it never lands on a garment.

`RES()` and `NOCAST()` are **not** inherited: the sibling's versions hardcode
its five-member cast, none of whom appear here, and copying them forward is how
a project ends up reserving colours nobody in it wears.

## What is deliberately absent

- **`shinee-grief-audit`**, shipped yesterday, owns **VIEWFINDER** — four
  disconnected corner brackets, and a figure scored by being inside or outside
  them. This video also puts a figure in a frame, so the two are kept apart by
  construction: the window here is a **complete closed rectangle with a sill**,
  looked *into* rather than scored against, and the argument is about what
  accumulates inside it. The audit greps every rendered scene for "corner
  bracket" and refuses to build if one appears.
- **`minho-the-long-way-around`** owns the solo-timeline argument and its
  objects.

## Handling

**This script is about how a person looks, and nothing in these frames depicts
a body.** The audit greps all {len(S)} scenes over the authored text for
shirtless, bare, torso, chest, abs, six-pack, muscle, skin, physique and fur,
and for portrait, likeness and mirror, and refuses to build if any appears. The
opening stage outfit is never drawn; scene 1 is the window and the figure in
the house style, dressed as every figure in this channel is dressed.

No person is named anywhere in a prompt, and the {len(BANNED)}-term banned-name
scan covers the members, the company, the shows and the word *visual* itself.

## NOTES

The named figure appears in {len(named)} scenes.

Scenes with no people in them at all: {oxford(nopeople)}.

That holds only the {len(nopeople)} with **zero** figures, not the
{len(nocast_scenes)} carrying unnamed figures under the no-cast colour rule.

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
