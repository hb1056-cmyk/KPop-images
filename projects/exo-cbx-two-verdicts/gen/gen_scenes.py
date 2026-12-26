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
for (n, t, _), w in zip(S, chunks['windows']):
    assert w['n'] == n, f"window {w['n']} vs scene {n}"
    stem_time = w['stem'].split('_', 1)[1]
    assert stem_time == t.replace(':', '-'), \
        f"scene {n} label {t} does not match frame stem {w['stem']}"

def extract_block(path, varname):
    src = open(path).read()
    i = src.index(f"{varname} = (")
    j = src.index("\n\n", i)
    return src[i:j]

MINE = os.path.join(HERE, 'clauses.py')

# ---- the TRULY generic clauses must be byte-identical to the house library.
# FREE is NOT compared here, unlike in the SHINee projects: this cast reserves
# FOREST GREEN and DEEP PLUM instead of their teal and rose, so the free list
# had to drop pale honey and admit pale stone. It is checked below against this
# project's own reserved list instead.
compared = 0
for other in ('shinee-home-base', 'onew-longest-way-back', 'shinee-songs-keep-coming-back'):
    p = os.path.join(ROOT, 'projects', other, 'gen', 'clauses.py')
    if not os.path.exists(p):
        continue
    for var in ('FIG', 'SPARSE'):
        assert extract_block(MINE, var) == extract_block(p, var), f"{var} differs from {other}"
        compared += 1
assert compared >= 6, f"only {compared} shared-clause comparisons ran"

# ---- objects inherited from the EXO sibling must be byte-identical ----
exo = os.path.join(ROOT, 'projects', 'exo-blueprint-problem', 'gen', 'clauses.py')
INHERIT = ('BUILDING', 'GAVEL', 'CONTRACT', 'CHART', 'RECORD',
           'STAGE', 'ENVELOPE', 'DOORWAY')
inherited = 0
assert os.path.exists(exo), "the EXO sibling this project inherits from is missing"
for var in INHERIT:
    assert extract_block(MINE, var) == extract_block(exo, var), \
        f"{var} differs from exo-blueprint-problem"
    inherited += 1
assert inherited == len(INHERIT)

# ---- THE INHERITED CONTRACT OBJECT IS DEFINED, ASSERTED BYTE-IDENTICAL ABOVE,
# AND DELIBERATELY UNUSED. Twenty scenes were written with it and not one could
# be generated; seven scenes without it succeeded, and a control send of a
# known-good scene in the same fresh thread succeeded immediately after a
# CONTRACT scene failed in it, which rules out the account and the thread. It is
# kept and still compared against the sibling so that a reader can see the
# inherited object was not quietly edited - it was replaced, by scenes.AGREEMENT,
# and this assertion is what stops it drifting back into use.
assert not any(clauses.CONTRACT in b for _, _, b in S), \
    "the inherited CONTRACT object is back in use; it cannot be generated"
assert any(scenes.AGREEMENT in b for _, _, b in S), "AGREEMENT is defined but unused"

# ---- THE BANNED MOTIFS MUST NOT EXIST AS CONSTANTS. 01-factcheck.md forbids
# reusing either sibling's own spine. exo-blueprint-problem recorded the same
# ban in its manifest, then used a balance scale in two scenes and shipped
# them. Enforcing it at import time is the fix: these names raise NameError.
for banned in ('BLUEPRINT', 'blueprint_gaps', 'MAP', 'map_half_fading', 'SCALE'):
    assert not hasattr(clauses, banned), \
        f"{banned} is defined; 01-factcheck.md bans this sibling's motif"
    assert banned not in open(os.path.join(HERE, 'scenes.py')).read(), \
        f"scenes.py references the banned motif {banned}"

# ---- the cast and the two companies ----
CAST_EXPECTED = {'TRIO': 'DEEP PLUM', 'ONEOFTHREE': 'DEEP PLUM',
                 'BUILDING': 'CHARCOAL GRAPHITE GREY', 'BUILDING2': 'FOREST GREEN'}
for name, colour in CAST_EXPECTED.items():
    assert colour in getattr(clauses, name), f"{name} is not {colour}"
# the two companies must never be the same colour, which is the whole argument
assert 'FOREST GREEN' not in clauses.BUILDING and \
       'CHARCOAL GRAPHITE GREY' not in clauses.BUILDING2, \
       "the two company buildings share a colour"

# ---- the reserved-colour guard must name the colours actually worn/used ----
res, nocast = clauses.RES(), clauses.NOCAST()
for colour in set(CAST_EXPECTED.values()):
    assert colour in res, f"RES() does not reserve {colour}"
    assert colour.lower() in nocast, f"NOCAST() does not ban {colour}"
for stale in ('DEEP TEAL', 'DUSTY ROSE', 'SCARLET RED', 'GRASS GREEN', 'DEEP INDIGO'):
    assert stale not in res, f"RES() reserves {stale}, which nobody here wears"

# ---- no reserved colour may be used as a FREE colour ----
for colour in set(CAST_EXPECTED.values()):
    assert colour.lower() not in clauses.FREE.lower(), f"{colour} is on the free list"

body_of = {n: b for n, _, b in S}

# ---- figure scenes must carry FIG, and exactly one of RES/NOCAST ----
FIG_HEAD = "EVERY FIGURE IS BUILT THE SAME WAY"
for n, _, b in S:
    has_people = ("no people in it at all" not in b)
    if has_people:
        assert FIG_HEAD in b, f"scene {n} has figures but no FIG clause"
        named = clauses.TRIO in b or clauses.ONEOFTHREE in b
        if named:
            assert "RESERVED COLOURS, do not break these" in b, f"scene {n} names cast, no RES"
            assert "contains NO named cast member" not in b, f"scene {n} names cast and denies it"
        else:
            assert "contains NO named cast member" in b, f"scene {n} has unnamed figures, no NOCAST"
    else:
        assert FIG_HEAD not in b, f"scene {n} says no people but carries FIG"
        assert "RESERVED COLOURS, do not break these" not in b, f"scene {n} says no people, carries RES"
        assert 'DEEP PLUM' not in b, f"scene {n} says no people but uses the cast colour"

# ---- every scene must carry SPARSE, a flat background and the words clause ----
for n, _, b in S:
    assert "EVERY OBJECT IS DRAWN FLAT AND SIMPLE" in b, f"scene {n} missing SPARSE"
    assert "BACKGROUND IS EDGE-TO-EDGE" in b, f"scene {n} missing FB"
    assert clauses.NOWORDS in b, f"scene {n} missing NOWORDS"

# ---- CLASH: a background must not be a reserved colour ----
for n, _, b in S:
    m = re.search(r'THE ([A-Z ]+?) BACKGROUND IS EDGE-TO-EDGE', b)
    assert m, f"scene {n} has no parseable background"
    bg = m.group(1).strip()
    assert bg not in set(CAST_EXPECTED.values()), f"scene {n} background {bg} is reserved"
    assert bg.lower() in clauses.FREE.lower(), f"scene {n} background {bg} is not on the free list"

# ---- SELF-CLASH: no object the same colour as the ground it stands on ----
FREE_COLOURS = [c.strip().upper() for c in clauses.FREE.split(',')]
for n, _, b in S:
    bg = re.search(r'THE ([A-Z ]+?) BACKGROUND IS EDGE-TO-EDGE', b).group(1).strip()
    body = b[:b.index('THE ' + bg + ' BACKGROUND IS EDGE-TO-EDGE')]
    body = re.sub(r'on an? ' + re.escape(bg) + r' background', '', body)
    for c in FREE_COLOURS:
        if c == bg and re.search(r'\b' + re.escape(c) + r'\b', body):
            raise AssertionError(f"scene {n}: an object is {c} and so is the background")

# ---- consecutive frames are seen back to back ----
bgs = [re.search(r'THE ([A-Z ]+?) BACKGROUND IS EDGE-TO-EDGE', b).group(1).strip()
       for _, _, b in S]
same = [i + 1 for i in range(len(bgs) - 1) if bgs[i] == bgs[i + 1]]
assert not same, f"scenes {same} share a background with the next scene"

# ---- THE TABLE must be the same object everywhere it appears ----
TBL = " ".join(clauses.TABLE.split())
FIXED = " ".join(scenes.TABLE_FIXED.split())
table_scenes = [n for n, _, b in S if TBL in b]
for n in table_scenes:
    assert FIXED in body_of[n], f"scene {n} draws the table without the invariant"
for n, _, b in S:
    if FIXED in b:
        assert TBL in b, f"scene {n} claims the table invariant without the table"
assert len(table_scenes) >= 8, f"the table appears in only {len(table_scenes)} scenes"

# ---- the bookend must be the same picture, background aside ----
def strip_bg(b):
    return re.sub(r'\b(' + '|'.join(FREE_COLOURS) + r')\b', 'BG',
                  re.sub(r'\b(' + '|'.join(c.lower() for c in FREE_COLOURS) + r')\b', 'bg', b))
assert strip_bg(body_of[1]) == strip_bg(body_of[len(S)]), \
    "scene 1 and the closing bookend are not the same composition"

# ---- banned names: nothing identifying may reach a prompt ----
BANNED = [
    "EXO", "CBX", "Chen", "Baekhyun", "Xiumin", "Lay", "Kris", "Luhan", "Tao",
    "SM", "SMTOWN", "INB100", "INB", "One Hundred", "Cha", "Ga-won", "Nomus",
    "Big Planet Made", "BPM", "Reverxe", "SHINee", "BTS", "HYBE",
    "Korea", "Korean", "Seoul", "China", "Chinese", "Japan", "K-pop", "Kpop",
    "Entertainment", "Label", "Fair Trade", "Ministry",
]
for n, _, b in S:
    for w in BANNED:
        assert not re.search(r'\b' + re.escape(w) + r'\b', b), \
            f"scene {n} leaks the banned term {w!r}"

# ---- no minors, no real-person depiction language ----
SPARSE_CHILD = "a simple flat shape a child could copy"
FB_PHOTO = "filling 100% of the image like a photograph"
for n, _, b in S:
    scan = b.replace(SPARSE_CHILD, "").replace(FB_PHOTO, "")
    for w in ("child", "children", "kid", "boy", "girl", "teenager", "minor",
              "photograph", "likeness", "real person"):
        assert not re.search(r'\b' + w + r'\b', scan, re.I), f"scene {n} contains {w!r}"
assert SPARSE_CHILD in clauses.SPARSE and FB_PHOTO in clauses.FB("oatmeal")

# ---- counted scenes must spell the neighbours out ----
for n, _, b in S:
    if "count them carefully" in b:
        assert re.search(r'not \w+ and not \w+', b), f"scene {n} counts without naming neighbours"

# ---- NO DAMAGED PAPER ANYWHERE. Two prior runs were lost to safety refusals
# on isolated torn or solitary sheets (docs/fixed-grid-mode.md).
for n, _, b in S:
    for w in ("torn", "tear", "ripped", "cracked", "crack", "shredded", "burnt"):
        assert not re.search(r'\b' + w + r'\b', b, re.I), f"scene {n} draws damaged paper ({w})"

print(f"AUDIT PASSED: {len(S)} scenes, {compared} shared-clause comparisons, "
      f"{inherited} inherited objects, the table in {len(table_scenes)} scenes, "
      f"{len(BANNED)} banned terms scanned")

nopeople = [n for n, _, b in S if "no people in it at all" in b]
nocast_scenes = [n for n, _, b in S if "contains NO named cast member" in b]
cast_scenes = [n for n, _, b in S if "RESERVED COLOURS, do not break these" in b]
for n in nopeople:
    assert FIG_HEAD not in body_of[n]
def oxford(ns):
    xs = [str(x) for x in ns]
    return ", ".join(xs[:-1]) + " and " + xs[-1] if len(xs) > 1 else xs[0]

# ---------------------------------------------------------------- the document
HEAD = f"""# Scene doc — EXO-CBX vs. SM: How a Contract Dispute Put EXO's Future at Risk

**Style:** [Style 3](../../styles/style-3.md) — full-colour storybook
**Scene mode:** fixed grid, 10s (see [docs/fixed-grid-mode.md](../../docs/fixed-grid-mode.md))
**Palette:** warm neutrals only. Every grey, green and purple is absent from the
free list because each would collide with a reserved colour at small size; the
backgrounds carry the range instead.

{len(S)} scenes, fixed-grid mode: one frame per 10s window, frame N starting at
(N-1)*10s. Generated by `gen/gen_scenes.py`, which refuses to build if any audit
below fails. Do not hand-edit this file; edit `gen/scenes.py`.

Narration: {chunks['duration_s']}s. Frame stems come from `03-chunks.json`, and
the audit asserts every scene label against its stem, so the doc and the image
filenames cannot drift apart.

## The metaphor

**THE TABLE.** This script is about two hearings that went opposite ways, and
what separated them was who turned up. So the recurring object is a hearing
table: drawn with chairs or figures on both sides where the matter was
contested, and with **one empty chair and nothing opposite** where it was not.
It appears in {len(table_scenes)} of the {len(S)} scenes, and the audit asserts
the clause byte-identical in every one of them. Scene 52 puts both tables in one
frame, which is the thesis in a single picture.

**TWO BUILDINGS, and telling them apart is the argument.** The first company is
CHARCOAL GRAPHITE GREY, inherited unchanged from `exo-blueprint-problem` and
from `bts-leaving-safe`'s treatment of HYBE — the channel's standing corporate
grey. The second company is FOREST GREEN, new here, and used by no other
project. A viewer who cannot tell the two companies apart cannot follow this
video, so the audit asserts the two clauses never share a colour.

**What is deliberately absent.** The grey brick wall, the long scroll, the
balance scale and the locked box belong to `prompts/05-exo-cbx.md`. The
twelve-slot blueprint sheet and the two-way map belong to
`exo-blueprint-problem`. Reusing either set would make a third video look like a
re-cut of the first two. Those constants are therefore **not defined in
`clauses.py` at all** — a scene reaching for one raises `NameError` at build
time. `exo-blueprint-problem` wrote the same ban into its own manifest and then
used a balance scale in two scenes that nobody caught until stage 4; this is
that mistake fixed at the only level that holds.

**The inherited contract sheet could not be drawn, and was replaced.** The
sibling's `CONTRACT` - a sheet of paper carrying ruled lines standing in for
text and a squiggle standing in for a signature - was used by twenty scenes
here and not one of them would generate, while seven scenes without it
succeeded and a control send proved the account and thread were healthy. Per
`docs/fixed-grid-mode.md` the remedy for that class is to change the visual
idea rather than reword it, so those twenty scenes now use `AGREEMENT`, a plain
blank card modelled on `taemin-left-without-leaving`'s `CREDIT`. `CONTRACT` is
still defined and still asserted byte-identical against the sibling, and the
audit additionally asserts it is used in **no** scene, so it cannot drift back.

**No damaged paper anywhere.** `docs/fixed-grid-mode.md` records two separate
runs lost to safety refusals on an isolated torn sheet and then on an isolated
*intact* one. Every sheet here is whole, and the audit greps the whole doc for
tear/crack vocabulary.

## The cast

| | Colour |
|---|---|
| the three members, always drawn together | DEEP PLUM |
| the first company | CHARCOAL GRAPHITE GREY (buildings and paperwork, never a jacket) |
| the second company | FOREST GREEN (buildings and paperwork, never a jacket) |

**DEEP PLUM is a role colour, not a person colour.** This script names the three
members once, together, in a single sentence, and treats them as a unit in every
beat after it; the other six are never named at all. A colour is earned by being
followed across the story, and what gets followed here is *the three*. So the
colour marks the trio, drawn as three figures, and `RES()`/`NOCAST()` are
**generated from that table** rather than typed.

## Inherited objects

{oxford(INHERIT)} are asserted byte-identical against
`exo-blueprint-problem/gen/clauses.py`: the grey building is the same company in
both scripts, and the standing rule is that the same object drawn in two videos
has to be the same object. `FIG` and `SPARSE` are asserted byte-identical
against `shinee-home-base`, `onew-longest-way-back` and
`shinee-songs-keep-coming-back`. `FREE` is deliberately **not** inherited: this
cast reserves forest green and deep plum instead of the SHINee set's teal and
rose, so pale honey came off the list and pale stone went on.

## Audit

Run on every build: contiguous scene numbers; strictly increasing timestamps on
the 10s grid; scene count and every label matched against the chunker's stems;
`FIG`/`SPARSE` byte-identical across three siblings; {len(INHERIT)} inherited
objects byte-identical against the EXO sibling; **the five banned sibling motifs
proved absent as constants and unreferenced in `scenes.py`**; the two company
colours proved distinct; the reserved guard proved to name every colour in use
and none of the siblings' stale ones; no reserved colour on the free list; FIG
present in every figure scene and absent from every empty one; exactly one of
RES/NOCAST per figure scene; SPARSE, a flat background and the no-words clause
in all {len(S)}; no background on a reserved colour; no object the same colour
as its own ground; no two consecutive frames sharing a background; the table
clause byte-identical in all {len(table_scenes)} of its scenes; scene 1 and
scene {len(S)} proved to be the same composition; a {len(BANNED)}-term
banned-name scan; a minor-depiction scan; every counted scene required to name
its neighbouring numbers; and a damaged-paper scan.

## NOTES

Scenes with no named cast member: {oxford(nopeople)}.

That list holds only the {len(nopeople)} scenes with **zero** figures in them,
not the {len(nocast_scenes)} that carry unnamed figures under the no-cast colour
rule. `bin/build_prompts.py` appends a clause to every listed scene opening
"This drawing has no people in it", so listing a scene that does contain a
figure ships a prompt asserting both at once. `exo-blueprint-problem` listed its
no-named-cast scenes here and did exactly that.

The three members appear in {len(cast_scenes)} scenes.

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
