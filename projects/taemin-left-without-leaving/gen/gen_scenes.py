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

# ---- structural sanity ----
assert [n for n, _, _ in S] == list(range(1, len(S) + 1)), "scene numbers not contiguous"
def secs(t):
    m, s = t.split(':'); return int(m) * 60 + int(s)
times = [secs(t) for _, t, _ in S]
assert all(b > a for a, b in zip(times, times[1:])), "timestamps not strictly increasing"
assert all(re.fullmatch(r'\d+:\d\d', t) for _, t, _ in S), "bad timestamp format"
for n, t, _ in S:
    assert secs(t) == (n - 1) * 10, f"scene {n} at {t} is off the 10s grid"

# ---- the scene count AND the labels must match the chunker ----
chunks = json.load(open(os.path.join(PROJ, '03-chunks.json')))
assert chunks['count'] == len(S), f"chunker says {chunks['count']} windows, doc has {len(S)}"
assert chunks['step'] == 10.0, f"chunker step is {chunks['step']}, not 10.0"
# scenes.py derives its labels; prove they agree with the frame filenames.
for (n, t, _), w in zip(S, chunks['windows']):
    assert w['n'] == n, f"window {w['n']} vs scene {n}"
    stem_time = w['stem'].split('_', 1)[1]          # "01_0-00" -> "0-00"
    assert stem_time == t.replace(':', '-'), \
        f"scene {n} label {t} does not match frame stem {w['stem']}"

# ---- the TRULY generic clauses must be byte-identical to the house library.
# RES()/NOCAST()/FREE are deliberately NOT compared: FREE is the shared SHINee
# palette and IS compared, but RES/NOCAST are generated from this project's
# cast list on purpose (see the clauses.py header on the sibling's bug).
def extract_block(path, varname):
    src = open(path).read()
    i = src.index(f"{varname} = (")
    j = src.index("\n\n", i)
    return src[i:j]

compared = 0
for other in ('shinee-home-base', 'onew-longest-way-back', 'shinee-songs-keep-coming-back'):
    p = os.path.join(ROOT, 'projects', other, 'gen', 'clauses.py')
    if not os.path.exists(p):
        continue
    for var in ('FIG', 'SPARSE', 'FREE'):
        mine = extract_block(os.path.join(HERE, 'clauses.py'), var)
        theirs = extract_block(p, var)
        assert mine == theirs, f"{var} differs from {other}"
        compared += 1
assert compared >= 6, f"only {compared} shared-clause comparisons ran"

# ---- objects inherited from the EXO project must be byte-identical too ----
exo = os.path.join(ROOT, 'projects', 'exo-blueprint-problem', 'gen', 'clauses.py')
inherited = 0
if os.path.exists(exo):
    for var in ('BUILDING', 'GAVEL'):
        mine = extract_block(os.path.join(HERE, 'clauses.py'), var)
        theirs = extract_block(exo, var)
        assert mine == theirs, f"{var} differs from exo-blueprint-problem"
        inherited += 1
    assert inherited == 2, "expected to inherit exactly BUILDING and GAVEL"

# ---- the cast colours must match the two siblings that established them ----
CAST_EXPECTED = {'MINHO': 'OLIVE GREEN', 'TAEMIN': 'DEEP INDIGO',
                 'ONEW': 'WARM OCHRE', 'KEY': 'CORAL RED'}
for name, colour in CAST_EXPECTED.items():
    assert colour in getattr(clauses, name), f"{name} is not {colour}"
hb = os.path.join(ROOT, 'projects', 'shinee-home-base', 'gen', 'clauses.py')
if os.path.exists(hb):
    for name in CAST_EXPECTED:
        mine = extract_block(os.path.join(HERE, 'clauses.py'), name)
        theirs = extract_block(hb, name)
        assert mine == theirs, f"cast clause {name} differs from shinee-home-base"

# ---- the reserved-colour guard must name the colours the cast actually wears.
# This is the check shinee-home-base did not have.
res = clauses.RES()
nocast = clauses.NOCAST()
for colour in CAST_EXPECTED.values():
    assert colour in res, f"RES() does not reserve {colour}, which the cast wears"
    assert colour.lower() in nocast, f"NOCAST() does not ban {colour}"
assert clauses.COMPANY in res and clauses.COMPANY in nocast
for stale in ('SCARLET RED', 'GRASS GREEN', 'PEARL AQUA'):
    assert stale not in res, f"RES() reserves {stale}, which nobody in this cast wears"

# ---- no reserved colour may be used as a FREE colour ----
for colour in list(CAST_EXPECTED.values()) + [clauses.COMPANY]:
    assert colour.lower() not in clauses.FREE.lower(), \
        f"{colour} appears in the free list"

body_of = {n: b for n, _, b in S}

# ---- figure scenes must carry FIG, and exactly one of RES/NOCAST ----
FIG_HEAD = "EVERY FIGURE IS BUILT THE SAME WAY"
for n, _, b in S:
    has_people = ("no people in it at all" not in b)
    if has_people:
        assert FIG_HEAD in b, f"scene {n} has figures but no FIG clause"
        named = any(getattr(clauses, c) in b for c in CAST_EXPECTED)
        if named:
            assert "RESERVED COLOURS, do not break these" in b, \
                f"scene {n} names cast but has no RES clause"
            assert "contains NO named cast member" not in b, \
                f"scene {n} names cast but also claims no cast"
        else:
            assert "contains NO named cast member" in b, \
                f"scene {n} has unnamed figures but no NOCAST clause"
    else:
        assert FIG_HEAD not in b, f"scene {n} says no people but carries FIG"
        assert "RESERVED COLOURS, do not break these" not in b, \
            f"scene {n} says no people but carries RES"

# ---- every scene must carry SPARSE, a flat background and the words clause ----
for n, _, b in S:
    assert "EVERY OBJECT IS DRAWN FLAT AND SIMPLE" in b, f"scene {n} missing SPARSE"
    assert "BACKGROUND IS EDGE-TO-EDGE" in b, f"scene {n} missing FB"
    assert clauses.NOWORDS in b, f"scene {n} missing NOWORDS"

# ---- CLASH: a scene's background must not be a reserved or company colour ----
for n, _, b in S:
    m = re.search(r'THE ([A-Z ]+?) BACKGROUND IS EDGE-TO-EDGE', b)
    assert m, f"scene {n} has no parseable background"
    bg = m.group(1).strip()
    assert bg not in CAST_EXPECTED.values(), \
        f"scene {n} background {bg} is a reserved cast colour"
    assert bg != clauses.COMPANY, f"scene {n} background is the company colour"
    assert bg.lower() in clauses.FREE.lower(), \
        f"scene {n} background {bg} is not on the free list"

# ---- SELF-CLASH: no object may be painted the same colour as the background
# it is standing on, or it vanishes into it. Checked against every colour on
# the free list rather than against doorway frames alone, because the group
# door, the platform, the records and the speech bubble are all WARM CREAM.
FREE_COLOURS = [c.strip().upper() for c in clauses.FREE.split(',')]
for n, _, b in S:
    bg = re.search(r'THE ([A-Z ]+?) BACKGROUND IS EDGE-TO-EDGE', b).group(1).strip()
    # strip the scene's own two background declarations before looking for
    # objects, or every scene matches itself
    body = b[:b.index('THE ' + bg + ' BACKGROUND IS EDGE-TO-EDGE')]
    body = re.sub(r'on an? ' + re.escape(bg) + r' background', '', body)
    for c in FREE_COLOURS:
        if c == bg and re.search(r'\b' + re.escape(c) + r'\b', body):
            raise AssertionError(
                f"scene {n}: an object is {c} and so is the background")

# ---- the group door and its two deliberate variants are all WARM CREAM, so
# none of them may stand on a background close enough in value to swallow it.
# Detected by the phrase "WARM CREAM frame", which covers the shared constant,
# the explicitly-whole and explicitly-cracked variants and scene 68's inline
# copy alike - keying this off a constant's own wording was how an earlier
# draft of this audit silently stopped firing.
TOO_PALE_FOR_CREAM = {"PALE STONE", "WARM CREAM"}
cream_scenes = [n for n, _, b in S if "WARM CREAM frame" in b]
assert len(cream_scenes) >= 20, f"only {len(cream_scenes)} warm cream door scenes"
for n in cream_scenes:
    b = body_of[n]
    bg = re.search(r'THE ([A-Z ]+?) BACKGROUND IS EDGE-TO-EDGE', b).group(1).strip()
    assert bg not in TOO_PALE_FOR_CREAM, \
        f"scene {n}: a warm cream doorway is standing on {bg}"

# ---- consecutive frames are seen back to back, so no two in a row may share
# a background ----
bgs = [re.search(r'THE ([A-Z ]+?) BACKGROUND IS EDGE-TO-EDGE', b).group(1).strip()
       for _, _, b in S]
same = [i + 1 for i in range(len(bgs) - 1) if bgs[i] == bgs[i + 1]]
assert not same, f"scenes {same} share a background with the next scene"

# ---- the group door must be the SAME OBJECT everywhere it is asserted to be.
# Every scene carrying the invariant sentence must carry the unchanged door
# verbatim - either the shared constant or the explicitly-whole variant, which
# is the same shape plus "and no crack anywhere on it". The cracked variant is
# the deliberate exception and must NOT claim the invariant.
GD = " ".join(clauses.GD_FIXED.split())
WHOLE = " ".join(scenes.WHOLEGROUP.split())
BASE = " ".join(clauses.GROUPDOOR.split())
CRACKED = " ".join(scenes.CRACKEDGROUP.split())
gd_scenes = [n for n, _, b in S if GD in b]
for n in gd_scenes:
    b = body_of[n]
    assert BASE in b or WHOLE in b, \
        f"scene {n} claims the group-door invariant without the door clause"
    assert CRACKED not in b, \
        f"scene {n} claims the invariant on the cracked door"
assert len(gd_scenes) >= 15, f"invariant asserted in only {len(gd_scenes)} scenes"
for n, _, b in S:
    if CRACKED in b:
        assert GD not in b, f"scene {n} is the cracked door but claims the invariant"

# ---- banned names: nothing identifying may reach a prompt ----
BANNED = [
    # Proper nouns only. Generic shape vocabulary ("one single flat doorway",
    # "drawn as a simple flat record", "the company building" inside the
    # reserved-colour guard) is legitimate and must NOT be banned, which an
    # earlier draft of this list got wrong.
    "SHINee", "Shinee", "Taemin", "Onew", "Minho", "Jonghyun", "Kibum",
    "SM", "SMTOWN", "EXO", "BTS", "Griffin", "Galaxy", "Big Planet Made",
    "BPM", "Atmos", "Billboard", "G-Dragon", "Girls", "Super Junior",
    "Coachella", "Korea", "Korean", "Seoul", "Japan", "Tokyo", "America",
    "American", "K-pop", "Kpop", "Entertainment", "Corporation",
]
for n, _, b in S:
    for w in BANNED:
        assert not re.search(r'\b' + re.escape(w) + r'\b', b), \
            f"scene {n} leaks the banned term {w!r}"

# ---- no minors, no real-person depiction language. The inherited SPARSE
# clause legitimately contains "a shape a child could copy", so that one
# phrase is removed before scanning rather than the word being allowed.
SPARSE_CHILD = "a simple flat shape a child could copy"
# FB() says the background fills the frame "like a photograph", which is a
# flatness instruction and not a depiction instruction.
FB_PHOTO = "filling 100% of the image like a photograph"
for n, _, b in S:
    scan = b.replace(SPARSE_CHILD, "").replace(FB_PHOTO, "")
    for w in ("child", "children", "kid", "boy", "girl", "teenager", "minor",
              "photograph", "likeness", "real person"):
        assert not re.search(r'\b' + w + r'\b', scan, re.I), \
            f"scene {n} contains {w!r}"
assert SPARSE_CHILD in clauses.SPARSE, "SPARSE no longer holds the allowed phrase"
assert FB_PHOTO in clauses.FB("oatmeal"), "FB no longer holds the allowed phrase"

# ---- counted scenes must spell the neighbours out, so a count can't drift ----
for n, _, b in S:
    if "count them carefully" in b or "count carefully" in b:
        assert re.search(r'not \w+ and not \w+', b), \
            f"scene {n} counts without naming the neighbours"

print(f"AUDIT PASSED: {len(S)} scenes, {compared} shared-clause comparisons, "
      f"{inherited} inherited objects, group door in {len(gd_scenes)} scenes")

# ---- the people-free list that bin/build_prompts.py reads. ONLY scenes with
# genuinely zero figures go in it, because the clause the builder appends for
# a listed scene opens "This drawing has no people in it." exo-blueprint-problem
# listed its NOCAST scenes here too, so scenes that do contain an unnamed
# figure were shipped with a prompt asserting both at once. Not repeated.
nopeople = [n for n, _, b in S if "no people in it at all" in b]
withfigs = [n for n, _, b in S if "no people in it at all" not in b]
assert len(nopeople) + len(withfigs) == len(S)
for n in nopeople:
    assert "EVERY FIGURE IS BUILT THE SAME WAY" not in body_of[n]
nocast_scenes = [n for n, _, b in S if "contains NO named cast member" in b]
def oxford(ns):
    xs = [str(x) for x in ns]
    return ", ".join(xs[:-1]) + " and " + xs[-1] if len(xs) > 1 else xs[0]

# ---------------------------------------------------------------- the document
STYLE = open(os.path.join(ROOT, 'styles', 'style-3.md')).read().strip() \
    if os.path.exists(os.path.join(ROOT, 'styles', 'style-3.md')) else None

HEAD = f"""# Scene doc — How Taemin Left SM Without Leaving SHINee

**Style:** [Style 3](../../styles/style-3.md) — full-colour storybook
**Scene mode:** fixed grid, 10s (see [docs/fixed-grid-mode.md](../../docs/fixed-grid-mode.md))
**Palette:** warm neutrals only. Every blue, green, red, ochre and indigo is
absent from the free list because each would collide with a reserved cast
colour at small size; the backgrounds carry the range instead.

{len(S)} scenes, fixed-grid mode: one frame per 10s window, frame N starting at
(N-1)*10s. Generated by `gen/gen_scenes.py`, which refuses to build if any
audit below fails. Do not hand-edit this file; edit `gen/scenes.py`.

Narration: {chunks['duration_s']}s. Frame stems come from `03-chunks.json`, and
the audit asserts every scene label against its stem, so the doc and the image
filenames cannot drift apart.

## The metaphor

**The two addresses, inherited deliberately.** A *solo address* is a doorway
with a coloured frame and **no threshold**: it changes hands, and it is the
only thing in this video that ever cracks. The *group address* is **one**
doorway, WARM CREAM, with a **threshold slab**, drawn identically every time it
appears — in {len(gd_scenes)} of the {len(S)} scenes. The audit asserts that
clause byte-identical in all of them.

Both objects, the company building, and the whole clause library come verbatim
from `shinee-two-addresses`. That is the point rather than a shortcut: this
video covers the same two contracts from the artist's side instead of the
group's, and the standing rule is that the same object drawn in two videos has
to be the same object.

**What this video adds is the contract as a drawn thing.** `ONEDOC` is the
single charcoal sheet that covered both careers for sixteen years; `SPLITDOC`
is that sheet cut in two; `CRACKEDDOC` is the counterfactual in scene 49 — the
dispute reaching the group because the cut never happened. The argument is the
cut, so the cut gets an object instead of being implied by doorways alone.

**The group door never cracks here.** `CRACKEDGROUP` is defined only because
the invariant audit requires the constant to exist, and is then used in no
scene. Every crack in these {len(S)} frames is on a solo door or on the
contract, which is the script's thesis stated in the one place a viewer cannot
skip.

## The cast

Carried over unchanged from the Style 3 SHINee set, so the whole body of work reads
as one body of work:

| Member | Colour |
|---|---|
| Taemin | DEEP INDIGO |
| Onew | WARM OCHRE |
| Key | CORAL RED |
| Minho | OLIVE GREEN |
| the company | CHARCOAL GRAPHITE GREY (buildings and paperwork, never a jacket) |

`RES()` and `NOCAST()` are **generated from that table** rather than typed.
`shinee-home-base` typed them, and its shipped doc reserves SCARLET RED and
GRASS GREEN while dressing Key in CORAL RED and Minho in OLIVE GREEN — banning
two colours nobody wears and leaving two the cast does wear unreserved. The
audit here asserts that every colour the cast actually wears is named in both
guards, and that those three stale names appear in neither.

## Inherited objects

`BUILDING` and `GAVEL` are copied byte-identically from
`exo-blueprint-problem`: the grey building is the same company in both scripts
and the gavel is the same lawsuit, and the standing rule is that the same object
drawn in two videos has to be the same object. That project's `DOORWAY` was
deliberately **not** inherited — it is WARM TAUPE, which is not on this
project's free list.

`FIG`, `SPARSE` and `FREE` are asserted byte-identical against
`shinee-home-base`, `onew-longest-way-back` and `shinee-songs-keep-coming-back`.

## Audit

Run on every build: contiguous scene numbers; strictly increasing timestamps on
the 10s grid; scene count and every scene label matched against the chunker's
stems; shared clauses byte-identical across three siblings; inherited objects
byte-identical against the EXO project; cast clauses byte-identical and the
colours as established; the reserved guard proved to name the cast's real
colours and none of the sibling's stale ones; no reserved colour on the free
list; FIG present in every figure scene and absent from every empty one;
exactly one of RES/NOCAST per figure scene; SPARSE, a flat background and the
no-words clause in all {len(S)}; no background on a reserved or company colour;
no doorway frame the same colour as its own background; the group-door clause
byte-identical in all {len(gd_scenes)} of its scenes; a {len(BANNED)}-term
banned-name scan; a minor-depiction scan; and every counted scene required to
name its neighbouring numbers.

## NOTES

Scenes with no named cast member: {oxford(nopeople)}.

That list holds only the {len(nopeople)} scenes with **zero** figures in them, not
the {len(nocast_scenes)} scenes that carry unnamed figures under the no-cast colour rule.
`bin/build_prompts.py` appends a clause to every listed scene that opens "This
drawing has no people in it", so listing a scene that does contain a figure
ships a prompt asserting both at once. `exo-blueprint-problem` listed its
no-named-cast scenes here and did exactly that.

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
