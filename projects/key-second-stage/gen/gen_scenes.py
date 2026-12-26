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
# comment lines stripped: the banned-motif scan must read CODE, not the header
# prose that names the banned motif in order to explain the ban.
SRC = "\n".join(l for l in open(os.path.join(HERE, 'scenes.py')).read().splitlines()
                if not l.lstrip().startswith('#'))

# ---- structural sanity ----
assert [n for n, _, _ in S] == list(range(1, len(S) + 1)), "scene numbers not contiguous"
def secs(t):
    m, s = t.split(':'); return int(m) * 60 + int(s)
times = [secs(t) for _, t, _ in S]
assert all(b > a for a, b in zip(times, times[1:])), "timestamps not strictly increasing"
for n, t, _ in S:
    assert re.fullmatch(r'\d+:\d\d', t) and secs(t) == (n - 1) * 10, f"scene {n} off grid at {t}"

chunks = json.load(open(os.path.join(PROJ, '03-chunks.json')))
assert chunks['count'] == len(S), f"chunker says {chunks['count']}, doc has {len(S)}"
assert chunks['step'] == 10.0
for (n, t, _), w in zip(S, chunks['windows']):
    assert w['n'] == n and w['stem'].split('_', 1)[1] == t.replace(':', '-'), \
        f"scene {n} label {t} does not match stem {w['stem']}"

def extract(path, var):
    s = open(path).read(); i = s.index(f"{var} = ("); j = s.index("\n\n", i)
    return s[i:j]
MINE = os.path.join(HERE, 'clauses.py')
SIB = os.path.join(ROOT, 'projects', 'jonghyun-permission-songs', 'gen', 'clauses.py')
assert os.path.exists(SIB), "the project this inherits its house clauses from is missing"

INHERIT = ('FIG', 'SPARSE', 'BUILDING', 'DISC', 'STAGE', 'NOTE')
for var in INHERIT:
    assert extract(MINE, var) == extract(SIB, var), f"{var} differs from jonghyun-permission-songs"
house = 0
for other in ('shinee-home-base', 'onew-longest-way-back', 'shinee-songs-keep-coming-back'):
    p = os.path.join(ROOT, 'projects', other, 'gen', 'clauses.py')
    if not os.path.exists(p):
        continue
    for var in ('FIG', 'SPARSE'):
        assert extract(MINE, var) == extract(p, var), f"{var} differs from {other}"
        house += 1
assert house >= 6, f"only {house} house-clause comparisons ran"

# ---- THE KEY SIBLING predates gen/ and has no clauses.py, so its SCENE DOC is
# read directly and the three colour words proved to be the ones still in use.
KSIB = os.path.join(ROOT, 'projects', 'key-six-month-tariff', '03-scenes.md')
assert os.path.exists(KSIB), "the Key sibling is missing; palette inheritance unverifiable"
ktext = open(KSIB).read().lower()
for colour in ('coral red', 'muted teal', 'charcoal graphite grey'):
    assert colour in ktext, f"the sibling does not use {colour}"
assert 'CORAL RED' in clauses.SOLOIST, "the soloist lost coral red in the copy"
assert 'MUTED TEAL' in clauses.MEMBERS(), "the members lost muted teal in the copy"
assert clauses.COMPANY == 'CHARCOAL GRAPHITE GREY'

# ---- THE SIBLING'S SPINE MUST NOT EXIST. Its six-square bar carried its whole
# argument; reusing it would make this look like a re-cut of that video.
for banned in ('BAR', 'SIXBAR', 'SIX_SQUARE', 'SQUARES', 'TARIFF'):
    assert not hasattr(clauses, banned), f"{banned} is defined; the sibling owns that motif"
    assert not re.search(r'\b' + banned + r'\b', SRC), f"scenes.py references {banned}"
assert 'six equal squares' not in " ".join(b for _, _, b in S)

# ---- the reserved-colour guard ----
res, nocast = clauses.RES(), clauses.NOCAST()
RESERVED_ALL = {'CORAL RED', 'MUTED TEAL', clauses.COMPANY, clauses.ACCENT}
for colour in RESERVED_ALL:
    assert colour in res, f"RES() does not reserve {colour}"
    assert colour.lower() in nocast, f"NOCAST() does not ban {colour}"
    assert colour.lower() not in clauses.FREE.lower(), f"{colour} is on the free list"
for stale in ('CORNFLOWER BLUE', 'DEEP TEAL', 'DEEP PLUM', 'GRASS GREEN', 'DEEP INDIGO'):
    assert stale not in res, f"RES() reserves {stale}, which nobody here wears"
assert "THE NAMED FIGURE'S TROUSERS ARE THE SINGLE MOST COMMON MISTAKE" in res

body_of = {n: b for n, _, b in S}
FIG_HEAD = "EVERY FIGURE IS BUILT THE SAME WAY"
for n, _, b in S:
    if "no people in it at all" not in b:
        assert FIG_HEAD in b, f"scene {n} has figures but no FIG"
        comp = b.split('EVERY FIGURE IS BUILT')[0]
        named = clauses.SOLOIST in comp or 'MUTED TEAL' in comp
        if named:
            assert "RESERVED COLOURS, do not break these" in b, f"scene {n} names cast, no RES"
            assert "contains NO named cast member" not in b, f"scene {n} names cast and denies it"
        else:
            assert "contains NO named cast member" in b, f"scene {n} unnamed figures, no NOCAST"
    else:
        assert FIG_HEAD not in b, f"scene {n} says no people but carries FIG"
        assert "RESERVED COLOURS, do not break these" not in b, f"scene {n} no people, carries RES"
        # a no-people scene carries NEITHER RES nor NOCAST, so without this it
        # has no reserved-colour guard at all - which is how the garment came
        # back coral red in the three frames with no figure in them
        assert "the reserved colours apply to the OBJECTS" in b, \
            f"scene {n} has no figures and no object-level colour guard"
        for c in ('CORAL RED', 'MUTED TEAL'):
            assert c not in b.split('EVERY OBJECT IS DRAWN')[0], \
                f"scene {n} says no people but uses {c}"

for n, _, b in S:
    assert "EVERY OBJECT IS DRAWN FLAT AND SIMPLE" in b, f"scene {n} missing SPARSE"
    assert "BACKGROUND IS EDGE-TO-EDGE" in b, f"scene {n} missing FB"
    assert clauses.NOWORDS in b, f"scene {n} missing NOWORDS"

def bgof(b):
    m = re.search(r'THE ([A-Z ]+?) BACKGROUND IS EDGE-TO-EDGE', b)
    assert m, "no parseable background"
    return m.group(1).strip()
FREE_COLOURS = [c.strip().upper() for c in clauses.FREE.split(',')]
for n, _, b in S:
    bg = bgof(b)
    assert bg not in RESERVED_ALL, f"scene {n} background {bg} is reserved"
    assert bg.lower() in clauses.FREE.lower(), f"scene {n} background {bg} not on the free list"
    body = b[:b.index('THE ' + bg + ' BACKGROUND IS EDGE-TO-EDGE')]
    body = re.sub(r'on an? ' + re.escape(bg) + r' background', '', body)
    assert not re.search(r'\b' + re.escape(bg) + r'\b', body), \
        f"scene {n}: an object is {bg} and so is the background"
bgs = [bgof(b) for _, _, b in S]
same = [i + 1 for i in range(len(bgs) - 1) if bgs[i] == bgs[i + 1]]
assert not same, f"scenes {same} share a background with the next scene"

# ---- THE DEVICE: three pictures, mutually exclusive, in order ----
SEP = " ".join(scenes.SEPARATE_FIXED.split())
GON = " ".join(scenes.GONE_FIXED.split())
RST = " ".join(scenes.RESTING_FIXED.split())
separate = [n for n, _, b in S if SEP in b]
gone     = [n for n, _, b in S if GON in b]
resting  = [n for n, _, b in S if RST in b]
for a, c, an, cn in ((separate, gone, 'separate', 'ground'), (separate, resting, 'separate', 'stacked'),
                     (gone, resting, 'ground', 'stacked')):
    assert not (set(a) & set(c)), f"a scene is both a {an} and a {cn} picture"
assert len(separate) >= 8 and len(gone) >= 8 and len(resting) >= 4, \
    f"picture counts too thin: {len(separate)}/{len(gone)}/{len(resting)}"
# THE REVEAL IS THE ARGUMENT: the stacked picture may not appear early
REVEAL_AT = 49
assert min(resting) == REVEAL_AT, \
    f"the stacked picture first appears at scene {min(resting)}, not at the reveal ({REVEAL_AT})"
# each picture must contain what it needs and exclude the other's furniture
def minus_inv(b):
    return b.replace(SEP, "").replace(GON, "").replace(RST, "")
for n in separate:
    body = minus_inv(body_of[n])
    assert clauses.UPPER in body, f"scene {n} is a separate picture with no smaller platform"
    assert clauses.STAGE not in body, f"scene {n} is a separate picture but has the wide platform"
for n in gone:
    body = minus_inv(body_of[n])
    assert clauses.STAGE in body, f"scene {n} is a ground picture with no wide platform"
    assert clauses.UPPER not in body, f"scene {n} is a ground picture but has the smaller platform"
for n in resting:
    body = minus_inv(body_of[n])
    assert clauses.STAGE in body and clauses.UPPER in body, \
        f"scene {n} is a stacked picture missing one of the two platforms"
# the platform invariant travels with every platform
for n, _, b in S:
    if clauses.STAGE in b or clauses.UPPER in b:
        assert clauses.STAGES_FIXED in b, f"scene {n} draws a platform without the invariant"
    if clauses.STAGES_FIXED in b:
        assert clauses.STAGE in b or clauses.UPPER in b, f"scene {n} claims the invariant with no platform"

# ---- the three members are always exactly three and never individuated ----
# Scan the COMPOSITION only: RES() names MUTED TEAL in order to reserve it, so
# a whole-body search matches every scene that carries the guard.
def composition(b):
    return b.split('EVERY FIGURE IS BUILT')[0].split('EVERY OBJECT IS DRAWN')[0]
for n, _, b in S:
    if 'MUTED TEAL' in composition(b):
        assert 'exactly three figures in MUTED TEAL' in b, f"scene {n} draws the members loosely"
        assert 'never drawn as individuals' in b, f"scene {n} drops the no-individuation clause"

# ---- the bookend ----
def strip_bg(b):
    b = re.sub(r'\b(' + '|'.join(FREE_COLOURS) + r')\b', 'BG', b)
    return re.sub(r'\b(' + '|'.join(c.lower() for c in FREE_COLOURS) + r')\b', 'bg', b)
assert strip_bg(body_of[1]) == strip_bg(body_of[len(S)]), "scene 1 and the bookend differ"
assert strip_bg(body_of[1]) != strip_bg(body_of[2]), "the bookend is not distinctive"

# ---- banned names ----
BANNED = [
    "Key", "Kim Ki-bum", "Kibum", "SHINee", "Shinee", "Onew", "Minho", "Taemin", "Jonghyun",
    "Park Na-rae", "Na-rae", "Haetnim", "Joy", "Ahn Jae-hyun",
    "SM", "SMTOWN", "MBC", "tvN", "Entertainment", "Atmos", "Keyland",
    "Korea", "Korean", "Seoul", "Japan", "K-pop", "Kpop", "Taipei", "Singapore", "Tokyo",
    "idol", "fan", "fandom", "variety", "comeback", "tour", "police", "scandal",
]
for n, _, b in S:
    for w in BANNED:
        assert not re.search(r'\b' + re.escape(w) + r'\b', b), f"scene {n} leaks {w!r}"

# ---- no minors, no real-person depiction ----
SPARSE_CHILD = "a simple flat shape a child could copy"
FB_PHOTO = "filling 100% of the image like a photograph"
assert SPARSE_CHILD in clauses.SPARSE and FB_PHOTO in clauses.FB("oatmeal")
for n, _, b in S:
    scan = b.replace(SPARSE_CHILD, "").replace(FB_PHOTO, "")
    for w in ("child", "children", "kid", "boy", "girl", "teenager", "minor",
              "photograph", "likeness", "real person"):
        assert not re.search(r'\b' + w + r'\b', scan, re.I), f"scene {n} contains {w!r}"

for n, _, b in S:
    if "count them carefully" in b.lower():
        assert re.search(r'not \w+ and not \w+', b), f"scene {n} counts without naming neighbours"

# ---- AN OPEN CRIMINAL MATTER IS IN THIS SCRIPT. Nothing may depict it.
for n, _, b in S:
    for w in ("court", "courtroom", "judge", "gavel", "verdict", "handcuff", "handcuffs",
              "police", "officer", "uniform", "cell", "prison", "needle", "syringe",
              "injection", "clinic", "hospital", "doctor", "medical",
              "torn", "ripped", "cracked", "crack", "shredded",
              "candle", "ghost", "silhouette", "faded", "shadow", "grave", "memorial",
              "slumped", "hunched", "crying", "tears", "distressed", "collapsed"):
        assert not re.search(r'\b' + w + r'\b', b, re.I), \
            f"scene {n} depicts a forbidden subject ({w})"

print(f"AUDIT PASSED: {len(S)} scenes, {len(INHERIT)} objects inherited byte-identical, "
      f"{house} house-clause comparisons, {len(separate)} separate / {len(gone)} ground / "
      f"{len(resting)} stacked pictures with the reveal pinned to scene {REVEAL_AT}, "
      f"{len(BANNED)} banned terms scanned")

nopeople = [n for n, _, b in S if "no people in it at all" in b]
nocast_scenes = [n for n, _, b in S if "contains NO named cast member" in b]
soloist = [n for n, _, b in S if clauses.SOLOIST in b]
members = [n for n, _, b in S if 'MUTED TEAL' in b]
def oxford(ns):
    xs = [str(x) for x in ns]
    return ", ".join(xs[:-1]) + " and " + xs[-1] if len(xs) > 1 else (xs[0] if xs else "none")

HEAD = f"""# Scene doc — Key Spent 17 Years Building a Career Outside SHINee

**Style:** [Style 3](../../styles/style-3.md) — full-colour storybook
**Scene mode:** fixed grid, 10s (see [docs/fixed-grid-mode.md](../../docs/fixed-grid-mode.md))
**Palette:** warm neutrals only on the free list; every red, teal, grey and gold
is reserved.

{len(S)} scenes, one frame per 10s window, frame N starting at (N-1)*10s.
Generated by `gen/gen_scenes.py`, which refuses to build if any audit fails.
Do not hand-edit; edit `gen/scenes.py`.

Narration: {chunks['duration_s']}s.

---

## HANDLING — this script touches an OPEN CRIMINAL INVESTIGATION

Nothing in these frames depicts the medical matter, a courtroom, a verdict,
police, handcuffs, a clinic, a needle, or any person in distress. The
investigation beat — **scene 36** — is a single company building on an empty
background and nothing else.

The audit greps all {len(S)} scenes for that vocabulary and refuses to build if
any of it appears, alongside the standing damaged-paper and distress scans.

No person is named anywhere in a prompt, and the {len(BANNED)}-term banned-name
scan includes the two television cast members the fact-check established were
**not** his replacements — they are not named in the script either.

## The device

**TWO STACKED PLATFORMS.** The script names them, so the frames stack them:

- a **SEPARATE** picture is the smaller platform **alone**, soloist on it,
  nothing underneath — the second stage as everyone believed it to be.
  {len(separate)} scenes: {oxford(separate)}.
- a **GROUND** picture is the wide low platform **only**, the smaller one
  absent. {len(gone)} scenes: {oxford(gone)}.
- a **STACKED** picture is the smaller platform **resting on** the wide one,
  touching it, the wide one carrying its weight. {len(resting)} scenes:
  {oxford(resting)}.

**The order is the argument.** The stacked picture is the reveal — that the
second stage was never free-standing — so the audit asserts it **first appears
at scene {REVEAL_AT}** and nowhere earlier. The three are mutually exclusive,
and each is proved to contain its own platform and to exclude the other's.

**The three pillars** are one concrete object each: a blank **screen**
(television), a **jacket on a rail** (fashion), and a **record** (music). They
stand on the smaller platform while it stands, and scene 5 is the one that has
only the record left.

## The cast

| | Colour |
|---|---|
| the soloist | CORAL RED |
| the other three members | MUTED TEAL (always exactly three, never individuated) |
| the company | CHARCOAL GRAPHITE GREY (buildings only) |
| musical notes | MUTED GOLD |

**Inherited from `projects/key-six-month-tariff`**, which fixed this subject's
palette on 2026-09-05. That project predates the `gen/` system and has no
`clauses.py`, so the audit reads its **`03-scenes.md` directly** and asserts
all three colour words are still the ones in use here. Same man, same jacket.

The soloist appears in {len(soloist)} scenes, the three members in
{len(members)}. `RES()` carries the strengthened trouser clause that five
re-rolls bought on 2026-10-19, and the audit asserts it is still present.

## What is deliberately absent

The sibling's spine was **THE SIX-SQUARE BAR** — six equal squares standing for
the six-month tariff, drawn identically for two different people because that
identity *was* its argument. This video argues something else, so the motif is
**not defined in `clauses.py`** and a scene reaching for it raises `NameError`.

## Audit

Contiguous numbers; strictly increasing 10s timestamps; count and labels matched
against the chunker; {len(INHERIT)} objects byte-identical against
`jonghyun-permission-songs` and {house} house-clause comparisons; the Key
sibling's three colour words re-read from its scene doc; the banned sibling
motif proved absent as a constant and unreferenced; the reserved guard proved to
name every colour in use and none of the other projects' stale ones; the
strengthened trouser clause present; FIG in every figure scene and absent from
every empty one; exactly one of RES/NOCAST per figure scene; SPARSE, a flat
background and the no-words clause in all {len(S)}; no background reserved or
matching an object; no two consecutive frames sharing a background; the three
platform pictures byte-identical, mutually exclusive, each carrying its own
platform and excluding the other's, with the stacked reveal pinned to scene
{REVEAL_AT}; the platform invariant travelling with every platform; the three
members proved always exactly three and never individuated; scene 1 and scene
{len(S)} proved the same composition; a {len(BANNED)}-term banned-name scan; a
minor-depiction scan; counted scenes required to name their neighbours; and a
scan for courtroom, police, medical, damaged-paper and distress vocabulary.

## NOTES

Scenes with no people in them at all: {oxford(nopeople)}.

That holds only the {len(nopeople)} with **zero** figures, not the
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
