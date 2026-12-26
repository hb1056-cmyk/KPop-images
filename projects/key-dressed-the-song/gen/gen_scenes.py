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
SIB = os.path.join(ROOT, 'projects', 'key-second-stage', 'gen', 'clauses.py')
assert os.path.exists(SIB), "the Key precedent is missing; the palette is unverifiable"
INHERIT = ('FIG', 'FREE', 'NEAR', 'NOWORDS', 'SPARSE', 'FB', 'BUILDING',
           'SOLOIST', 'ROWOF', 'COUNT_NEIGHBOURS', 'COUNTED')
for var in INHERIT:
    assert extract(MINE, var) == extract(SIB, var), f"{var} differs from key-second-stage"

# FIG and SPARSE are HOUSE clauses and must also match outside this subject's line
house = 0
for other in ('minho-the-long-way-around', 'jonghyun-permission-songs', 'shinee-grief-audit'):
    p = os.path.join(ROOT, 'projects', other, 'gen', 'clauses.py')
    if not os.path.exists(p):
        continue
    for var in ('FIG', 'SPARSE'):
        assert extract(MINE, var) == extract(p, var), f"{var} differs from {other}"
        house += 1
assert house >= 4, f"only {house} house-clause comparisons ran"

# Key's colour must still be the one the Key-led precedent set.
# key-six-month-tariff predates gen/, so its scene doc is the only record.
sibdoc = os.path.join(ROOT, 'projects', 'key-six-month-tariff', '03-scenes.md')
assert os.path.exists(sibdoc), "the palette-setting project is missing"
_sd = open(sibdoc).read().lower()
for colour in ('coral red', 'muted teal', 'charcoal graphite grey'):
    assert colour in _sd, f"the precedent does not use {colour}"
assert 'CORAL RED' in clauses.SOLOIST, "the soloist lost coral red in the copy"
assert 'MUTED TEAL' in clauses.MEMBERS('four'), "the members lost muted teal"

# The era is 2008-2015, when the group was five. The sibling hardcodes three.
assert 'exactly four figures in MUTED TEAL' in clauses.MEMBERS('four')
assert 'MEMBERS("three")' not in SRC, "a scene draws three other members; wrong era for this script"

# ---- TWO PROJECTS' SPINES MUST NOT EXIST ----
BANNED_MOTIFS = {
    'key-second-stage': ('UPPER', 'STAGES_FIXED', 'SEPARATE', 'GONE', 'RESTING', 'DISC', 'STAGE'),
    'key-six-month-tariff': ('SIXBAR', 'SQUARES', 'TARIFF'),
}
for owner, names in BANNED_MOTIFS.items():
    for banned in names:
        assert not hasattr(clauses, banned), f"{banned} is defined; {owner} owns that motif"
        # Scan for a REFERENCE, not for the English word. UPPER, STAGE, GONE and
        # SEPARATE are ordinary words that appear in scene prose; a clauses
        # constant can only reach the output through an f-string interpolation,
        # so that is what to look for. The loose \b...\b version failed on
        # "the UPPER row", which is the check being wrong, not the scene.
        assert not re.search(r'\{[^{}]*\b' + banned + r'\b[^{}]*\}', SRC), \
            f"scenes.py interpolates {banned} ({owner})"

# The sibling hangs its white jacket on a RAIL. This project's hanger is only
# ever in a hand, and that is the whole separation between the two devices.
# SCOPED, and it has to be: HANGER_FIXED itself contains the word "rail",
# because it is the clause that FORBIDS one. Scanning the rendered body made the
# guard fire on the text enforcing it. Strip the clause constants first and scan
# only what scenes.py actually wrote - the same lesson as AUTHORED() below.
alltext = " ".join(b.replace(clauses.HANGER_FIXED, " ").replace(clauses.HANGER, " ")
                   for _, b in S)
assert 'rail' not in alltext.lower(), \
    "a scene puts the hanger on a rail; key-second-stage owns the rail, and the hand is the argument here"

# ---- the reserved-colour guard ----
RES, NOCAST, NOOBJ = clauses.RES(), clauses.NOCAST(), clauses.NOOBJ()
for colour in clauses.RESERVED_NAMES:
    assert colour in RES, f"RES() does not reserve {colour}"
    assert colour.lower() in NOCAST, f"NOCAST() does not ban {colour}"
    assert colour.lower() not in clauses.FREE.lower(), f"{colour} is on the free list"
for stale in ('SCARLET RED', 'BURNT ORANGE', 'DEEP INDIGO', 'GRASS GREEN', 'DUSTY PLUM',
              'PEARL AQUA', 'DEEP MAGENTA'):
    assert stale not in RES, f"RES() reserves {stale}, which nobody here wears"

body_of = dict(S)
FIG_HEAD = "EVERY FIGURE IS BUILT THE SAME WAY"
def composition(b):
    c = b.split('EVERY FIGURE IS BUILT')[0].split('EVERY OBJECT IS DRAWN')[0]
    return c.split('background.', 1)[-1].split('background with no people in it at all.', 1)[-1]

for n, b in S:
    comp = composition(b)
    if "no people in it at all" not in b:
        assert FIG_HEAD in b, f"scene {n} has figures but no FIG"
        named = 'CORAL RED' in comp or 'MUTED TEAL' in comp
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
            assert c not in composition(b), f"scene {n} says no people but uses {c}"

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

# ---- THE DEVICE: one hanger, and the hand on the hook never goes back ----
HOOK = "the hook is held in the tiny rounded white mitten hand"
OTHER_MARK = "mitten hand of the other figure"
NAMED_MARK = "mitten hand of the figure in the CORAL RED jacket"
ONE_HAND = "Exactly one hand is on the hook and no other hand touches the hanger anywhere"

hang = [n for n, b in S if clauses.HANGER in b]
assert len(hang) >= 18, f"only {len(hang)} hanger frames; the spine is too thin"
for n in hang:
    b = body_of[n]
    assert clauses.HANGER_FIXED in b, f"scene {n} draws the hanger without the invariant"
    assert HOOK in b, f"scene {n} draws the hanger with nobody holding it"
    # every hanger in the frame is accounted for by exactly one hand
    hooks = b.count(HOOK)
    hands = b.count(ONE_HAND)
    assert hooks == hands, f"scene {n} has {hooks} hooks but {hands} one-hand clauses"
for n, b in S:
    if clauses.HANGER_FIXED in b:
        assert clauses.HANGER in b, f"scene {n} claims the hanger invariant with no hanger"
    # the hanger is never put down
    assert not re.search(r'hanger (resting|leaning|lying|standing) on', b, re.I), \
        f"scene {n} puts the hanger down; it is always held"

# A hanger frame must name the cast: the whole point is WHOSE hand it is, and a
# no-cast hanger frame would be a state the monotonic walk cannot see.
for n in hang:
    assert "RESERVED COLOURS" in body_of[n] or OTHER_MARK in body_of[n], \
        f"scene {n} draws the hanger with no identifiable holder"

compare = [n for n in hang if 'exactly TWO hangers' in body_of[n]]
assert len(compare) >= 1, \
    "no frame sets the two hands side by side; the before and after never exist in one image"
for n in compare:
    assert OTHER_MARK in body_of[n] and NAMED_MARK in body_of[n], \
        f"scene {n} claims to compare but does not show both hands"

def state(n):
    b = body_of[n]
    o, k = OTHER_MARK in b, NAMED_MARK in b
    assert o or k, f"scene {n} holds the hanger with an unidentified hand"
    assert not (o and k), f"scene {n} shows both hands outside a comparison frame"
    return 'OTHER' if o else 'NAMED'

walk = [(n, state(n)) for n in hang if n not in compare]
# THE ARGUMENT IS THE ORDER. Once his own hand is on the hook it never goes back.
flipped = False
for n, st in walk:
    if st == 'NAMED':
        flipped = True
    else:
        assert not flipped, \
            f"scene {n} puts the hanger back in the other figure's hand after he had taken it"
others = [n for n, st in walk if st == 'OTHER']
named = [n for n, st in walk if st == 'NAMED']
assert others and named, "the hand never changes; there is no argument"
assert max(others) < min(named), "the two states interleave"

# The flip lands where the script dates the permission, not wherever it fell out
TURN = 24
assert min(named) == TURN, f"the hand changes at scene {min(named)}, not at the turn ({TURN})"
assert len(others) >= 6, f"only {len(others)} frames before the turn; the setup is too thin"
assert len(named) >= 12, f"only {len(named)} frames after the turn; the payoff is too thin"

# ---- the branded windows ----
for n in (7, len(S) - 1, len(S)):
    assert "contains NO named cast member" in body_of[n], \
        f"scene {n} is a branded window and must carry no named cast"
    assert clauses.HANGER not in body_of[n], f"scene {n} is branded and must not carry the device"

# ---- banned names ----
BANNED = [
    "Key", "SHINee", "Shinee", "Minho", "Onew", "Taemin", "Jonghyun", "SM",
    "Billboard", "Replay", "Odd", "View", "Korea", "Korean", "Seoul",
    "K-pop", "Kpop", "Allure", "Ha Sang", "idol", "fan", "fandom",
    "stylist", "comeback", "album", "jersey", "armour", "armor",
]
for n, b in S:
    for w in BANNED:
        assert not re.search(r'\b' + re.escape(w) + r'\b', b), f"scene {n} leaks {w!r}"

# ---- scanning scope ----
_CONSTS = sorted((v for v in vars(clauses).values() if isinstance(v, str) and len(v) > 40),
                 key=len, reverse=True)
_GEN = [clauses.FB(c) for c in [b.lower() for b in set(bgs)]]
_GEN += [clauses.RES(), clauses.NOCAST(), clauses.NOOBJ(),
         clauses.ROWOF("three"), clauses.ROWOF("five"),
         clauses.MEMBERS("four"), clauses.HELD_BY_OTHER(), clauses.HELD_BY_NAMED()]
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

# ---- this script is ABOUT clothing. Nothing may depict a body. ----
for n, b in S:
    scan = AUTHORED(b)
    for w in ("shirtless", "bare", "naked", "nude", "torso", "chest", "abs", "six-pack",
              "muscle", "muscular", "skin", "physique", "undressed", "corset", "fur"):
        assert not re.search(r'\b' + w + r'\b', scan, re.I), \
            f"scene {n} depicts a forbidden subject ({w})"

for n, b in S:
    if "count them carefully" in b.lower():
        assert re.search(r'not \w+ and not \w+', b), f"scene {n} counts without naming neighbours"

print(f"AUDIT PASSED: {len(S)} scenes, {len(INHERIT)} clauses byte-identical against "
      f"key-second-stage, {house} house-clause comparisons, {len(hang)} hanger frames "
      f"({len(others)} before the turn, {len(named)} after, flip at scene {TURN}, "
      f"{len(compare)} side-by-side), "
      f"{sum(len(v) for v in BANNED_MOTIFS.values())} sibling motifs absent, "
      f"{len(BANNED)} banned terms scanned")

# ---------------------------------------------------------------- the document
nopeople = [n for n, b in S if "no people in it at all" in b]
nocast_scenes = [n for n, b in S if "contains NO named cast member" in b]
named_scenes = [n for n, b in S if 'CORAL RED' in composition(b)]
def oxford(ns):
    xs = [str(x) for x in ns]
    return ", ".join(xs[:-1]) + " and " + xs[-1] if len(xs) > 1 else (xs[0] if xs else "none")

HEAD = f"""# Scene doc — Nobody Dresses Like Key. Almost Nobody Gets To.

**Style:** [Style 3](../../styles/style-3.md) — full-colour storybook
**Scene mode:** fixed grid, 10s (see [docs/fixed-grid-mode.md](../../docs/fixed-grid-mode.md))
**Runtime:** {chunks['duration_s']}s · **{len(S)} scenes** · one frame per fixed 10s window

Frame N starts at (N−1)×10 seconds, asserted against `03-chunks.json`.
Generated by `gen/gen_scenes.py`, which refuses to build if any audit fails.
Do not hand-edit; edit `gen/scenes.py`.

---

## The device

**THE HANGER, AND WHOSE HAND IS ON THE HOOK.** The script's question is not
taste, it is **permission** — how one member ended up deciding what the group
wears. So there is one garment on one hanger, and the only thing that changes
across {len(hang)} frames is which figure is holding it.

- **Before the turn** ({len(others)} frames): the hook is in the **other
  figure's** hand, held out toward him. He is being handed a look.
- **After the turn** ({len(named)} frames): the hook is in **his own** hand,
  held out toward the others. He is the one handing it over.

**The generator walks the held frames in order and refuses to build if the hand
ever goes back**, if the two states interleave, or if the flip lands anywhere
but scene {TURN} — the window where the script dates the permission. A frame
with his hand on the hook early would state the opposite of the script, and
nothing in the prompt text alone would look wrong.

Scene 48 sets **two hangers side by side**, one hand each, so the before and
after exist in a single image rather than only across the edit. Comparison
frames are excluded from the monotonic walk and checked separately.

**The hanger is never put down.** It is always in a hand, because the hand is
the argument; the audit greps for the hanger resting, leaning or standing on
anything, and for the word *rail*.

**The cold open carries no hanger at all.** Scenes 1–7 preview the 2015 answer
before the video has earned it, so the device is introduced with the history at
scene 8 instead — otherwise the opening would have to show his hand on the hook
forty scenes before the turn.

## The cast

| Role | Colour |
|---|---|
| **Key** | **coral red** |
| **The other members** | **muted teal**, never individuated |
| **The company** | **charcoal graphite grey** (buildings only) |

**Inherited, and this is the third project on this palette.**
`projects/key-six-month-tariff` fixed it on 2026-09-05. That project predates
the `gen/` system and has no `clauses.py`, so the audit reads its
**`03-scenes.md` directly** and asserts all three colour words are still in use.
Same man, same jacket.

**The member count is not inherited.** The sibling hardcodes *exactly three*
other members because it is set in the present day. This video is set in 2008
and 2015, when the group was five, so `MEMBERS()` takes the count and the audit
refuses a scene that draws three.

The hanger's garment is **white**, pinned deliberately. `key-second-stage`
learned why: an object whose colour is not named takes a reserved one as soon as
no figure in the frame is using it, and its jacket came back coral red in all
three people-free frames. White is chosen because it is not on the free list
either, so it cannot collide with a background.

## What is deliberately absent

- **`key-second-stage`** owns **THE TWO PLATFORMS** — a wide low stage with a
  smaller platform either resting on it or floating free. `UPPER` and
  `STAGES_FIXED` are undefined here, so a scene reaching for them raises
  `NameError` at build time. It also hangs a white jacket **on a rail**. This
  project's device is a hanger too, so the two are separated by construction:
  here the hanger is *always in a hand*, never on a rail, and the audit greps
  every scene for the word.
- **`key-six-month-tariff`** owns **THE SIX-SQUARE BAR**. Also undefined.
- The siblings' arguments are banned at stage 1, not just here: no musicals, no
  variety show, no apology, no hiatus, and no longevity framing.

## Handling

**This script is about clothing, and nothing in these frames depicts a body.**
The audit greps all {len(S)} scenes over the authored text for shirtless, bare,
torso, chest, abs, six-pack, muscle, skin, physique, corset and fur, and for
portrait, likeness and mirror, and refuses to build if any appears. The armour
is drawn only as detached shoulder-plate shapes; the stage outfit itself is
never drawn.

No person is named anywhere in a prompt, and the {len(BANNED)}-term banned-name
scan covers the members, the company, the songs, the publications and the
designer.

## NOTES

The named figure appears in {len(named_scenes)} scenes.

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
