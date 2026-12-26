# -*- coding: utf-8 -*-
"""Build 03-scenes.md, and refuse to build it if any audit fails."""
import sys, re, os, json
sys.path.insert(0, sys.path[0] or '.')
import scenes
import clauses
S = scenes.S
HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(PROJ))
# scenes.py with comment lines stripped: the banned-motif scan must read CODE,
# not prose, because the header comment names the banned motifs to explain the
# ban and would otherwise trip its own assertion.
SRC = "\n".join(l for l in open(os.path.join(HERE, 'scenes.py')).read().splitlines()
                if not l.lstrip().startswith('#'))

# ---- structural sanity ----
assert [n for n, _, _ in S] == list(range(1, len(S) + 1)), "scene numbers not contiguous"
def secs(t):
    m, s = t.split(':'); return int(m) * 60 + int(s)
times = [secs(t) for _, t, _ in S]
assert all(b > a for a, b in zip(times, times[1:])), "timestamps not strictly increasing"
assert all(re.fullmatch(r'\d+:\d\d', t) for _, t, _ in S), "bad timestamp format"
for n, t, _ in S:
    assert secs(t) == (n - 1) * 10, f"scene {n} at {t} is off the 10s grid"

# ---- scene count AND labels must match the chunker ----
chunks = json.load(open(os.path.join(PROJ, '03-chunks.json')))
assert chunks['count'] == len(S), f"chunker says {chunks['count']} windows, doc has {len(S)}"
assert chunks['step'] == 10.0, f"chunker step is {chunks['step']}, not 10.0"
for (n, t, _), w in zip(S, chunks['windows']):
    assert w['n'] == n, f"window {w['n']} vs scene {n}"
    assert w['stem'].split('_', 1)[1] == t.replace(':', '-'), \
        f"scene {n} label {t} does not match frame stem {w['stem']}"

def extract(path, var):
    s = open(path).read()
    i = s.index(f"{var} = ("); j = s.index("\n\n", i)
    return s[i:j]

MINE = os.path.join(HERE, 'clauses.py')
SIB = os.path.join(ROOT, 'projects', 'jonghyun-reply-songs', 'gen')
assert os.path.exists(SIB), "the sibling this project inherits its whole cast from is missing"

# ---- everything inherited must be byte-identical to yesterday's video ----
INHERIT = ('FIG', 'SPARSE', 'HOST', 'SINGER', 'BUILDING', 'DISC', 'STAGE',
           'LAMP_LIT', 'LAMP_OFF', 'MIC', 'NOTE')
for var in INHERIT:
    assert extract(MINE, var) == extract(os.path.join(SIB, 'clauses.py'), var), \
        f"{var} differs from jonghyun-reply-songs"
# ENVELOPE lives in the sibling's scenes.py, not its clauses.py
assert extract(MINE, 'ENVELOPE') == extract(os.path.join(SIB, 'scenes.py'), 'ENVELOPE'), \
    "ENVELOPE differs from jonghyun-reply-songs"
# and FIG/SPARSE must still match the wider house set
house = 0
for other in ('shinee-home-base', 'onew-longest-way-back', 'shinee-songs-keep-coming-back'):
    p = os.path.join(ROOT, 'projects', other, 'gen', 'clauses.py')
    if not os.path.exists(p):
        continue
    for var in ('FIG', 'SPARSE'):
        assert extract(MINE, var) == extract(p, var), f"{var} differs from {other}"
        house += 1
assert house >= 6, f"only {house} house-clause comparisons ran"

# ---- the first Blue Night video predates gen/, so compare its cast.json ----
FIRST = os.path.join(ROOT, 'projects', 'jonghyun-blue-night', 'cast.json')
assert os.path.exists(FIRST), "the first Blue Night video is missing; inheritance unverifiable"
cast1 = json.load(open(FIRST))
assert 'cornflower blue' in cast1['The host'].lower(), "the first video's host is not cornflower blue"
assert 'coral red' in cast1['The on-air lamp'].lower(), "the first video's lamp is not coral red"
assert 'CORNFLOWER BLUE' in clauses.HOST and 'CORAL RED' in clauses.LAMP_LIT
assert 'CORAL RED' not in clauses.LAMP_OFF, "the UNLIT lamp is still coral red"

# ---- THE UNGENERATABLE LETTER MUST NOT COME BACK. A plain white folded sheet
# could not be generated at all on 2026-10-19 (see that project's manifest).
assert not hasattr(clauses, 'LETTER'), "LETTER is defined; it cannot be generated"
assert 'folded sheet' not in " ".join(b for _, _, b in S), "a scene draws a folded sheet"
assert 'WHITE closed envelope' in clauses.ENVELOPE
for n, _, b in S:
    for m in re.finditer(r'closed envelope', b):
        assert 'WHITE' in b[max(0, m.start() - 60):m.start()], \
            f"scene {n} draws an envelope without pinning it white"

# ---- EACH SIBLING'S ARGUMENT-CARRYING MOTIFS MUST NOT EXIST ----
for banned in ('WALL', 'RACK', 'TRAINING_RACK', 'ROOM', 'ROOMOUTLINE', 'CASE',
               'ONEWAY', 'ONEWAY_FIXED', 'REPLY', 'REPLY_FIXED'):
    assert not hasattr(clauses, banned), f"{banned} is defined; a sibling owns that motif"
    assert not re.search(r'\b' + banned + r'\b', SRC), \
        f"scenes.py references the banned motif {banned}"

# ---- the cast and the reserved-colour guard ----
CAST = {'HOST': 'CORNFLOWER BLUE', 'SINGER': 'DEEP TEAL'}
for name, colour in CAST.items():
    assert colour in getattr(clauses, name), f"{name} is not {colour}"
res, nocast = clauses.RES(), clauses.NOCAST()
RESERVED_ALL = set(CAST.values()) | {clauses.COMPANY, clauses.LAMPRED, clauses.ACCENT}
for colour in RESERVED_ALL:
    assert colour in res, f"RES() does not reserve {colour}"
    assert colour.lower() in nocast, f"NOCAST() does not ban {colour}"
    assert colour.lower() not in clauses.FREE.lower(), f"{colour} is on the free list"
for stale in ('DEEP PLUM', 'FOREST GREEN', 'DEEP INDIGO', 'WARM OCHRE', 'OLIVE GREEN'):
    assert stale not in res, f"RES() reserves {stale}, which nobody here wears"
# the trouser clause that five re-rolls bought on 2026-10-19 must still be there
assert "THE NAMED FIGURE'S TROUSERS ARE THE SINGLE MOST COMMON MISTAKE" in res

body_of = {n: b for n, _, b in S}
FIG_HEAD = "EVERY FIGURE IS BUILT THE SAME WAY"

# ---- figure scenes carry FIG and exactly one of RES/NOCAST ----
for n, _, b in S:
    if "no people in it at all" not in b:
        assert FIG_HEAD in b, f"scene {n} has figures but no FIG clause"
        named = clauses.HOST in b or clauses.SINGER in b
        if named:
            assert "RESERVED COLOURS, do not break these" in b, f"scene {n} names cast, no RES"
            assert "contains NO named cast member" not in b, f"scene {n} names cast and denies it"
        else:
            assert "contains NO named cast member" in b, f"scene {n} has unnamed figures, no NOCAST"
    else:
        assert FIG_HEAD not in b, f"scene {n} says no people but carries FIG"
        assert "RESERVED COLOURS, do not break these" not in b, f"scene {n} says no people, carries RES"
        for c in CAST.values():
            assert c not in b, f"scene {n} says no people but uses the cast colour {c}"

# ---- every scene carries SPARSE, a flat background and the words clause ----
for n, _, b in S:
    assert "EVERY OBJECT IS DRAWN FLAT AND SIMPLE" in b, f"scene {n} missing SPARSE"
    assert "BACKGROUND IS EDGE-TO-EDGE" in b, f"scene {n} missing FB"
    assert clauses.NOWORDS in b, f"scene {n} missing NOWORDS"

def bgof(b):
    m = re.search(r'THE ([A-Z ]+?) BACKGROUND IS EDGE-TO-EDGE', b)
    assert m, "no parseable background"
    return m.group(1).strip()

# ---- CLASH: background must be free, never reserved, never an object's colour ----
FREE_COLOURS = [c.strip().upper() for c in clauses.FREE.split(',')]
for n, _, b in S:
    bg = bgof(b)
    assert bg not in RESERVED_ALL, f"scene {n} background {bg} is reserved"
    assert bg.lower() in clauses.FREE.lower(), f"scene {n} background {bg} is not on the free list"
    body = b[:b.index('THE ' + bg + ' BACKGROUND IS EDGE-TO-EDGE')]
    body = re.sub(r'on an? ' + re.escape(bg) + r' background', '', body)
    assert not re.search(r'\b' + re.escape(bg) + r'\b', body), \
        f"scene {n}: an object is {bg} and so is the background"

# ---- consecutive frames are seen back to back ----
bgs = [bgof(b) for _, _, b in S]
same = [i + 1 for i in range(len(bgs) - 1) if bgs[i] == bgs[i + 1]]
assert not same, f"scenes {same} share a background with the next scene"

# ---- THE DEVICE: instruction and permission are fixed and never mixed ----
INS = " ".join(scenes.INSTRUCT_FIXED.split())
PRM = " ".join(scenes.PERMIT_FIXED.split())
instruct = [n for n, _, b in S if INS in b]
permit = [n for n, _, b in S if PRM in b]
assert not (set(instruct) & set(permit)), "a scene is both an instruction and a permission picture"
assert len(instruct) >= 4, f"only {len(instruct)} instruction scenes"
assert len(permit) >= 10, f"only {len(permit)} permission scenes"
# The invariants NAME the thing they forbid ("there is NO speech bubble"), so
# these scans must read the body with the invariant text removed or they trip
# on their own negation.
def minus_invariants(b):
    return b.replace(INS, "").replace(PRM, "")
for n in instruct:
    body = minus_invariants(body_of[n])
    assert clauses.BENCH not in body, f"scene {n} is an instruction picture but has the bench"
    assert 'speech bubble' in body, f"scene {n} is an instruction picture with no bubble"
    assert 'arms lifted above its head' in body, f"scene {n} has nobody raising their arms"
for n in permit:
    body = minus_invariants(body_of[n])
    assert clauses.BENCH in body, f"scene {n} is a permission picture with no bench"
    assert 'speech bubble' not in body, f"scene {n} is a permission picture with a bubble"
    assert scenes.PLATFORM not in body, f"scene {n} is a permission picture with a platform"

# ---- the bench must be the same object everywhere it appears ----
bench_scenes = [n for n, _, b in S if clauses.BENCH in b]
for n in bench_scenes:
    assert clauses.BENCH_FIXED in body_of[n], f"scene {n} draws the bench without the invariant"
for n, _, b in S:
    if clauses.BENCH_FIXED in b:
        assert clauses.BENCH in b, f"scene {n} claims the bench invariant without the bench"
assert len(bench_scenes) >= 15, f"the bench appears in only {len(bench_scenes)} scenes"
# Every seated figure uses the one posture clause. Scan the COMPOSITION text
# only: FB() contains "framed picture sitting on a lighter surface", which a
# naive search for "sitting" matches in every single scene.
for n, _, b in S:
    comp = b.split('EVERY FIGURE IS BUILT')[0].split('EVERY OBJECT IS DRAWN')[0]
    # scene 44 draws the bench with "nobody sitting on it" - a negation, not a
    # seated figure, so it must not be required to carry the posture clause
    comp_pos = comp.replace('nobody sitting on it', '')
    if 'sitting' in comp_pos.lower():
        assert clauses.SEATED in comp_pos, f"scene {n} seats a figure without the upright posture clause"

# ---- the bookend must be the same picture, background aside ----
def strip_bg(b):
    b = re.sub(r'\b(' + '|'.join(FREE_COLOURS) + r')\b', 'BG', b)
    return re.sub(r'\b(' + '|'.join(c.lower() for c in FREE_COLOURS) + r')\b', 'bg', b)
assert strip_bg(body_of[1]) == strip_bg(body_of[len(S)]), \
    "scene 1 and the closing bookend are not the same composition"
assert strip_bg(body_of[1]) != strip_bg(body_of[2]), "the bookend is not distinctive"

# ---- banned names: nothing identifying may reach a prompt ----
BANNED = [
    "Jonghyun", "Kim Jong-hyun", "SHINee", "Shinee", "Onew", "Key", "Minho", "Taemin",
    "Lee Hi", "Hi", "Tablo", "Epik High", "IU", "WeFreaky",
    "Blue Night", "MBC", "SM", "SMTOWN", "YG", "HYBE", "JYP", "Entertainment",
    "Base", "Breathe", "Juliette", "Story", "Shiny", "Shinin", "Seoulite", "Poet",
    "Korea", "Korean", "Seoul", "Japan", "K-pop", "Kpop", "Billboard", "Gaon",
    "radio", "DJ", "idol", "fan", "fandom", "listener", "diary",
]
for n, _, b in S:
    for w in BANNED:
        assert not re.search(r'\b' + re.escape(w) + r'\b', b), \
            f"scene {n} leaks the banned term {w!r}"

# ---- no minors, no real-person depiction language ----
SPARSE_CHILD = "a simple flat shape a child could copy"
FB_PHOTO = "filling 100% of the image like a photograph"
assert SPARSE_CHILD in clauses.SPARSE and FB_PHOTO in clauses.FB("oatmeal")
for n, _, b in S:
    scan = b.replace(SPARSE_CHILD, "").replace(FB_PHOTO, "")
    for w in ("child", "children", "kid", "boy", "girl", "teenager", "minor",
              "photograph", "likeness", "real person"):
        assert not re.search(r'\b' + w + r'\b', scan, re.I), f"scene {n} contains {w!r}"

# ---- counted scenes must spell the neighbours out ----
for n, _, b in S:
    if "count them carefully" in b.lower():
        assert re.search(r'not \w+ and not \w+', b), f"scene {n} counts without naming neighbours"

# ---- NO DAMAGED PAPER, NO MEMORIAL IMAGERY, AND NO COLLAPSED POSTURE.
# The bench is the one new object that could break the inherited handling
# rules: sitting here means rest, never collapse.
# Scan with the NEGATION clauses removed. SEATED says "never slumped and never
# leaning" and the two invariants name what they forbid, so scanning the raw
# body makes the guard trip on the very clauses that enforce it.
NEGATIONS = (clauses.SEATED, INS, PRM)
for n, _, b in S:
    scan_b = b
    for neg in NEGATIONS:
        scan_b = scan_b.replace(neg, "")
    for w in ("torn", "tear", "ripped", "cracked", "crack", "shredded", "burnt", "burned"):
        assert not re.search(r'\b' + w + r'\b', scan_b, re.I), f"scene {n} draws damaged paper ({w})"
    for w in ("candle", "ghost", "silhouette", "faded", "fading", "shadow",
              "grave", "memorial", "wreath", "flower", "empty chair", "lying down",
              "slumped", "slumping", "hunched", "hunching", "curled", "head in hands",
              "distressed", "crying", "tears", "weeping", "collapsed"):
        assert not re.search(r'\b' + w + r'\b', scan_b, re.I), \
            f"scene {n} contains memorial or distress imagery ({w})"
assert "never slumped and never leaning" in clauses.SEATED

print(f"AUDIT PASSED: {len(S)} scenes, {len(INHERIT) + 1} objects inherited byte-identical from "
      f"yesterday's video, {house} house-clause comparisons, {len(instruct)} instruction and "
      f"{len(permit)} permission pictures, the bench in {len(bench_scenes)} scenes, "
      f"{len(BANNED)} banned terms scanned")

nopeople = [n for n, _, b in S if "no people in it at all" in b]
nocast_scenes = [n for n, _, b in S if "contains NO named cast member" in b]
host_scenes = [n for n, _, b in S if clauses.HOST in b]
singer_scenes = [n for n, _, b in S if clauses.SINGER in b]
def oxford(ns):
    xs = [str(x) for x in ns]
    return ", ".join(xs[:-1]) + " and " + xs[-1] if len(xs) > 1 else (xs[0] if xs else "none")

HEAD = f"""# Scene doc — The K-pop Songs That Don't Tell You To Cheer Up

**Style:** [Style 3](../../styles/style-3.md) — full-colour storybook
**Scene mode:** fixed grid, 10s (see [docs/fixed-grid-mode.md](../../docs/fixed-grid-mode.md))
**Palette:** warm neutrals only; every blue, teal, red, gold and grey is absent
from the free list because each would collide with a reserved colour at small
size.

{len(S)} scenes, fixed-grid mode: one frame per 10s window, frame N starting at
(N-1)*10s. Generated by `gen/gen_scenes.py`, which refuses to build if any audit
below fails. Do not hand-edit this file; edit `gen/scenes.py`.

Narration: {chunks['duration_s']}s. Frame stems come from `03-chunks.json`, and
the audit asserts every scene label against its stem.

---

## HANDLING — read before drawing anything

Carried forward verbatim from `projects/jonghyun-blue-night/01-factcheck.md`
for the **third** time, and restated in this project's `01-factcheck.md`.

**No likeness, ever.** Plain white ball head, two dot eyes, exactly like every
other figure.

**Always calm and upright.** Never distressed, never hunched, never lying down,
never faded, never a ghost, outline, shadow or silhouette where others are
solid.

**THE BENCH IS THE ONE NEW OBJECT THAT COULD BREAK THIS.** A seated figure
sits **upright and composed**, feet flat, hands on knees, square to the viewer.
Sitting here means *rest*, never collapse. The posture is a single clause,
`SEATED`, and the audit asserts every seated figure in the doc carries it.

**Nothing depicts or alludes to his death.** No empty chair with a coat on it,
no single shoe, no candle, no falling figure, no darkening figure. **Scene 16
is the window carrying that sentence in narration and contains no figure at
all, by design** — one record, nothing else. An empty bench would read as a
memorial, so scene 44 is the only frame with an unoccupied bench and it sits in
the middle of an argument about room, nowhere near that beat.

**Sadness is carried by rooms and objects, never by faces.**

The audit greps all {len(S)} scenes for memorial and distress vocabulary —
candle, ghost, silhouette, faded, wreath, empty chair, slumped, hunched,
curled, head in hands, crying — and refuses to build if any of it appears.

## The device

**POSTURE AND HEIGHT.** The script argues that comfort in idol music arrives as
an *instruction* and his arrived as *permission*, so the frames carry it bodily:

- An **INSTRUCTION** picture is a figure **raised on the platform**, arms above
  its head, a speech bubble over it, people on the ground below looking up.
  {len(instruct)} scenes: {oxford(instruct)}.
- A **PERMISSION** picture is a figure **seated on the low bench at ground
  level** — no bubble, no platform, nobody raised, nobody's arms up.
  {len(permit)} scenes: {oxford(permit)}.

Both invariants are asserted byte-identical, no scene may be both, and each is
proved to contain what it needs and to exclude what belongs to the other. With
the sound off, the argument is still readable.

**THE BENCH is the same object every time** — asserted in all
{len(bench_scenes)} of its scenes.

## What is deliberately absent

This is the **third** video on Blue Night and the **second in two days**, so
each sibling's argument-carrying motifs are **not defined in `clauses.py` at
all** and a scene reaching for one raises `NameError`:

- from `jonghyun-blue-night`: the brick **wall**, the four-slot **training
  rack**, the gold **room** outline, the display **case**;
- from `jonghyun-reply-songs` (shipped yesterday): the **one-way** and
  **reply** invariant compositions, whose whole device was which direction an
  envelope travels between two standing figures.

**There is no LETTER.** The first video drew what listeners send as a plain
white folded sheet; on 2026-10-19 that object proved ungeneratable — every
scene containing it failed while every scene without it rendered first time,
and the sibling's byte-exact wording failed too. The constant is not defined
here, the audit greps the doc for "folded sheet", and what listeners send is
the inherited **ENVELOPE**, pinned WHITE because an unpinned one came back red
and blue when three shared a frame.

## The cast

| | Colour |
|---|---|
| the host | CORNFLOWER BLUE |
| the other singer | DEEP TEAL |
| the companies | CHARCOAL GRAPHITE GREY (buildings only) |
| the on-air lamp, lit | CORAL RED (the lamp only) |
| musical notes | MUTED GOLD (notes only) |

The host appears in {len(host_scenes)} scenes, the other singer in
{len(singer_scenes)}. `RES()`/`NOCAST()` are generated from that table.

`RES()` carries the strengthened trouser clause that five re-rolls bought on
2026-10-19: every colour violation in that run was a **named figure wearing a
second reserved colour on its trousers** while its jacket stayed correct. The
audit asserts that clause is still present.

## Inherited objects

{oxford(list(INHERIT) + ['ENVELOPE'])} are asserted **byte-identical against
`jonghyun-reply-songs`** — same man, same jacket, same lamp, same other singer,
one day apart. `FIG` and `SPARSE` are additionally checked against the wider
house set. The first Blue Night video predates `gen/`, so its `cast.json` is
read directly and its two cast colours proved to have survived into this one.

## Audit

Contiguous numbers; strictly increasing 10s timestamps; count and labels
matched against the chunker; {len(INHERIT) + 1} objects byte-identical against
yesterday's video and {house} house-clause comparisons; the first video's cast
colours re-read from its `cast.json`; `LETTER` proved undefined and "folded
sheet" absent; every envelope pinned white; the ten banned sibling motifs
proved absent as constants and unreferenced in `scenes.py`; the reserved guard
proved to name every colour in use and none of the siblings' stale ones; the
strengthened trouser clause proved present; FIG in every figure scene and
absent from every empty one; exactly one of RES/NOCAST per figure scene;
SPARSE, a flat background and the no-words clause in all {len(S)}; no
background reserved or matching an object; no two consecutive frames sharing a
background; the instruction and permission invariants byte-identical and
mutually exclusive; the bench clause byte-identical in all
{len(bench_scenes)} of its scenes and every seated figure carrying the upright
posture clause; scene 1 and scene {len(S)} proved the same composition; a
{len(BANNED)}-term banned-name scan; a minor-depiction scan; counted scenes
required to name their neighbours; a damaged-paper scan; and a
memorial/distress/collapsed-posture scan.

## NOTES

Scenes with no people in them at all: {oxford(nopeople)}.

That list holds only the {len(nopeople)} scenes with **zero** figures, not the
{len(nocast_scenes)} carrying unnamed figures under the no-cast colour rule.

---

## SCENES
"""

parts = [HEAD]
for n, t, b in S:
    parts.append(f"\n**{n}. ({t})**\n{b}\n")
out = "".join(parts)
path = os.path.join(PROJ, '03-scenes.md')
open(path, 'w').write(out)
print(f"wrote {path} ({len(out)} bytes)")
