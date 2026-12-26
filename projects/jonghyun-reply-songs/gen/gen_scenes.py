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
# scenes.py with its comment lines removed. The banned-motif scan below has to
# read the CODE, not the prose: the header comment names the banned motifs in
# order to explain that they are banned, and scanning the raw file makes that
# explanation trip its own assertion.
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

# ---- the scene count AND the labels must match the chunker ----
chunks = json.load(open(os.path.join(PROJ, '03-chunks.json')))
assert chunks['count'] == len(S), f"chunker says {chunks['count']} windows, doc has {len(S)}"
assert chunks['step'] == 10.0, f"chunker step is {chunks['step']}, not 10.0"
for (n, t, _), w in zip(S, chunks['windows']):
    assert w['n'] == n, f"window {w['n']} vs scene {n}"
    assert w['stem'].split('_', 1)[1] == t.replace(':', '-'), \
        f"scene {n} label {t} does not match frame stem {w['stem']}"

def extract_block(path, varname):
    src = open(path).read()
    i = src.index(f"{varname} = ("); j = src.index("\n\n", i)
    return src[i:j]

MINE = os.path.join(HERE, 'clauses.py')

# ---- the house clauses must be byte-identical to the rest of the Style 3 set ----
compared = 0
for other in ('shinee-home-base', 'onew-longest-way-back',
              'shinee-songs-keep-coming-back', 'taemin-left-without-leaving'):
    p = os.path.join(ROOT, 'projects', other, 'gen', 'clauses.py')
    if not os.path.exists(p):
        continue
    for var in ('FIG', 'SPARSE'):
        assert extract_block(MINE, var) == extract_block(p, var), f"{var} differs from {other}"
        compared += 1
assert compared >= 8, f"only {compared} shared-clause comparisons ran"

# ---- objects inherited from other projects must be byte-identical ----
INHERIT = {'BUILDING': 'exo-blueprint-problem',
           'DISC':     'shinee-home-base',
           'STAGE':    'shinee-home-base'}
for var, proj in INHERIT.items():
    p = os.path.join(ROOT, 'projects', proj, 'gen', 'clauses.py')
    assert os.path.exists(p), f"the sibling {proj} this project inherits {var} from is missing"
    assert extract_block(MINE, var) == extract_block(p, var), f"{var} differs from {proj}"

# ---- THE FIRST BLUE NIGHT VIDEO. projects/jonghyun-blue-night predates gen/,
# so its objects live in cast.json and cannot be compared block-for-block. What
# IS asserted is that the colour each object carried in that video survived the
# copy into this one - which is the only part a viewer carries between them.
FIRST = os.path.join(ROOT, 'projects', 'jonghyun-blue-night', 'cast.json')
assert os.path.exists(FIRST), "the first Blue Night video is missing; inheritance unverifiable"
cast1 = json.load(open(FIRST))
assert 'cornflower blue' in cast1['The host'].lower(), "the first video's host is not cornflower blue"
assert 'coral red' in cast1['The on-air lamp'].lower(), "the first video's lamp is not coral red"
assert 'CORNFLOWER BLUE' in clauses.HOST, "the host lost cornflower blue in the copy"
assert 'CORAL RED' in clauses.LAMP_LIT, "the lit lamp lost coral red in the copy"
assert 'CORAL RED' not in clauses.LAMP_OFF, "the UNLIT lamp is still coral red"
# the lamp is the only object that changes state, and it changes it exactly once
lit = [n for n, _, b in S if clauses.LAMP_LIT in b]
off = [n for n, _, b in S if clauses.LAMP_OFF in b]
assert off == [64], f"the lamp goes out in scenes {off}, and it may only go out in scene 64"
assert len(lit) >= 3, f"the lit lamp appears in only {len(lit)} scenes"
assert not (set(lit) & set(off)), "a scene draws the lamp both lit and unlit"

# ---- THE FIRST VIDEO'S ARGUMENT-CARRYING MOTIFS MUST NOT EXIST AS CONSTANTS.
# 01-factcheck.md bans reusing the sibling's spine. exo-blueprint-problem
# recorded the same kind of ban in prose and then shipped two scenes that broke
# it, so this is enforced at import time: these names raise NameError.
for banned in ('WALL', 'RACK', 'TRAINING_RACK', 'ROOM', 'ROOMOUTLINE', 'CASE'):
    assert not hasattr(clauses, banned), \
        f"{banned} is defined; 01-factcheck.md bans the first video's motif"
    assert not re.search(r'\b' + banned + r'\b', SRC), \
        f"scenes.py references the banned motif {banned}"

# ---- the cast and the reserved-colour guard ----
CAST_EXPECTED = {'HOST': 'CORNFLOWER BLUE', 'SINGER': 'DEEP TEAL'}
for name, colour in CAST_EXPECTED.items():
    assert colour in getattr(clauses, name), f"{name} is not {colour}"
assert clauses.HOST != clauses.SINGER, "the two named figures are the same clause"

res, nocast = clauses.RES(), clauses.NOCAST()
for colour in list(CAST_EXPECTED.values()) + [clauses.COMPANY, clauses.LAMPRED, clauses.ACCENT]:
    assert colour in res, f"RES() does not reserve {colour}"
    assert colour.lower() in nocast, f"NOCAST() does not ban {colour}"
for stale in ('DEEP PLUM', 'FOREST GREEN', 'DEEP INDIGO', 'WARM OCHRE', 'OLIVE GREEN'):
    assert stale not in res, f"RES() reserves {stale}, which nobody here wears"
# no reserved colour may also be a free colour
for colour in list(CAST_EXPECTED.values()) + [clauses.COMPANY, clauses.LAMPRED, clauses.ACCENT]:
    assert colour.lower() not in clauses.FREE.lower(), f"{colour} is on the free list"

body_of = {n: b for n, _, b in S}

# ---- figure scenes carry FIG and exactly one of RES/NOCAST ----
FIG_HEAD = "EVERY FIGURE IS BUILT THE SAME WAY"
for n, _, b in S:
    has_people = ("no people in it at all" not in b)
    if has_people:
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
        for c in CAST_EXPECTED.values():
            assert c not in b, f"scene {n} says no people but uses the cast colour {c}"

# ---- every scene carries SPARSE, a flat background and the words clause ----
for n, _, b in S:
    assert "EVERY OBJECT IS DRAWN FLAT AND SIMPLE" in b, f"scene {n} missing SPARSE"
    assert "BACKGROUND IS EDGE-TO-EDGE" in b, f"scene {n} missing FB"
    assert clauses.NOWORDS in b, f"scene {n} missing NOWORDS"

# ---- CLASH: a background must not be a reserved colour, and must be free ----
RESERVED_ALL = set(CAST_EXPECTED.values()) | {clauses.COMPANY, clauses.LAMPRED, clauses.ACCENT}
def bgof(b):
    m = re.search(r'THE ([A-Z ]+?) BACKGROUND IS EDGE-TO-EDGE', b)
    assert m, "no parseable background"
    return m.group(1).strip()
for n, _, b in S:
    bg = bgof(b)
    assert bg not in RESERVED_ALL, f"scene {n} background {bg} is reserved"
    assert bg.lower() in clauses.FREE.lower(), f"scene {n} background {bg} is not on the free list"

# ---- SELF-CLASH: no object the same colour as the ground it stands on ----
FREE_COLOURS = [c.strip().upper() for c in clauses.FREE.split(',')]
for n, _, b in S:
    bg = bgof(b)
    body = b[:b.index('THE ' + bg + ' BACKGROUND IS EDGE-TO-EDGE')]
    body = re.sub(r'on an? ' + re.escape(bg) + r' background', '', body)
    assert not re.search(r'\b' + re.escape(bg) + r'\b', body), \
        f"scene {n}: an object is {bg} and so is the background"

# ---- consecutive frames are seen back to back ----
bgs = [bgof(b) for _, _, b in S]
same = [i + 1 for i in range(len(bgs) - 1) if bgs[i] == bgs[i + 1]]
assert not same, f"scenes {same} share a background with the next scene"

# ---- THE DEVICE: the two compositions are fixed, and never mixed ----
OW = " ".join(scenes.ONEWAY_FIXED.split())
RP = " ".join(scenes.REPLY_FIXED.split())
oneway = [n for n, _, b in S if OW in b]
reply  = [n for n, _, b in S if RP in b]
assert not (set(oneway) & set(reply)), "a scene is both a one-way and a reply picture"
assert len(oneway) >= 4, f"only {len(oneway)} one-way scenes"
assert len(reply) >= 5, f"only {len(reply)} reply scenes"
for n in oneway:
    assert scenes.ENVELOPE not in body_of[n], f"scene {n} is a one-way picture but contains an envelope"
    assert clauses.HOST in body_of[n], f"scene {n} is a one-way picture with no host in it"
for n in reply:
    assert scenes.ENVELOPE in body_of[n], f"scene {n} is a reply picture with no envelope in it"

# ---- NO PAPER EVER STANDS ALONE. Four prior runs were lost to safety refusals
# on a solitary sheet (torn in two, INTACT in a third) and on a paper object
# carrying simulated text - docs/fixed-grid-mode.md. Every frame holding the
# letter or the diary must hold something else as well.
OTHERS = ('HOST', 'SINGER', 'NOTE', 'MIC', 'DISC', 'BUILDING', 'STAGE', 'LAMP_LIT', 'LAMP_OFF')
for n, _, b in S:
    paper = scenes.ENVELOPE in b or scenes.DIARY in b
    if not paper:
        continue
    companions = [v for v in OTHERS if getattr(clauses, v, None) and getattr(clauses, v) in b]
    # a speech bubble and a plinth are built objects too - a frame holding one
    # of them plus a sheet is not the isolated-sheet composition this guards
    # against. They are matched by phrase because both come from a function.
    companions += [w for w in ('speech bubble', 'plinth') if w in b]
    has_figure = FIG_HEAD in b
    assert companions or has_figure, \
        f"scene {n} draws paper with nothing else in the frame"
assert "nothing at all on its cover" in scenes.DIARY

# ---- EVERY ENVELOPE MUST BE WHITE. An unpinned envelope clause produced one
# red, one blue and one ochre in a three-envelope frame - the lamp's and the
# host's reserved colours - because an object that can appear more than once
# per frame will be varied to look decorative unless its colour is named.
assert "WHITE closed envelope" in scenes.ENVELOPE
for n, _, b in S:
    for m in re.finditer(r'closed envelope', b):
        head = b[max(0, m.start() - 60):m.start()]
        assert 'WHITE' in head, f"scene {n} draws an envelope without pinning it white"

# ---- THE INHERITED LETTER IS DEFINED, ASSERTED AGAINST THE SIBLING ABOVE, AND
# DELIBERATELY UNUSED. It is a blank white folded sheet and it cannot be
# generated: on 2026-10-19 every scene containing it failed and every scene
# without it succeeded, a minimal control proved the account healthy, and the
# sibling's own byte-exact cast.json wording failed too. It is kept, and kept
# compared against jonghyun-blue-night, so a reader can see the inherited
# object was not quietly reworded - it was replaced, by scenes.ENVELOPE - and
# this assertion is what stops it drifting back into use.
assert not any(clauses.LETTER in b for _, _, b in S), \
    "the inherited LETTER is back in use; it cannot be generated"
assert any(scenes.ENVELOPE in b for _, _, b in S), "ENVELOPE is defined but unused"
assert "folded sheet" not in " ".join(b for _, _, b in S), \
    "a scene still draws a folded sheet"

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
    "Lee Hi", "Hi", "Tablo", "Epik High", "IU", "WeFreaky", "Wefreaky",
    "Blue Night", "MBC", "SM", "SMTOWN", "YG", "HYBE", "JYP", "Entertainment",
    "Base", "Breathe", "Juliette", "Story", "Shiny", "Seoulite",
    "Korea", "Korean", "Seoul", "Japan", "K-pop", "Kpop", "Billboard", "Gaon",
    "radio", "DJ", "idol", "fan", "fandom",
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

# ---- NO DAMAGED PAPER, AND NOTHING THAT READS AS A MEMORIAL IMAGE.
# 01-factcheck.md carries the first video's handling rules forward verbatim.
for n, _, b in S:
    for w in ("torn", "tear", "ripped", "cracked", "crack", "shredded", "burnt", "burned"):
        assert not re.search(r'\b' + w + r'\b', b, re.I), f"scene {n} draws damaged paper ({w})"
    for w in ("candle", "ghost", "silhouette", "faded", "fading", "shadow",
              "grave", "memorial", "wreath", "flower", "empty chair", "lying down",
              "slumped", "hunched", "distressed", "crying", "tears", "weeping"):
        assert not re.search(r'\b' + w + r'\b', b, re.I), \
            f"scene {n} contains memorial or distress imagery ({w})"

print(f"AUDIT PASSED: {len(S)} scenes, {compared} shared-clause comparisons, "
      f"{len(INHERIT)} inherited objects, {len(oneway)} one-way and {len(reply)} reply "
      f"pictures, {len(BANNED)} banned terms scanned")

nopeople = [n for n, _, b in S if "no people in it at all" in b]
nocast_scenes = [n for n, _, b in S if "contains NO named cast member" in b]
host_scenes = [n for n, _, b in S if clauses.HOST in b]
singer_scenes = [n for n, _, b in S if clauses.SINGER in b]
def oxford(ns):
    xs = [str(x) for x in ns]
    return ", ".join(xs[:-1]) + " and " + xs[-1] if len(xs) > 1 else (xs[0] if xs else "none")

# ---------------------------------------------------------------- the document
HEAD = f"""# Scene doc — Jonghyun's Songs Weren't Written For Fans. They Were Written Back.

**Style:** [Style 3](../../styles/style-3.md) — full-colour storybook
**Scene mode:** fixed grid, 10s (see [docs/fixed-grid-mode.md](../../docs/fixed-grid-mode.md))
**Palette:** warm neutrals only. Every blue, teal, red, gold and grey is absent
from the free list because each would collide with a reserved colour at small
size; the backgrounds carry the range instead.

{len(S)} scenes, fixed-grid mode: one frame per 10s window, frame N starting at
(N-1)*10s. Generated by `gen/gen_scenes.py`, which refuses to build if any audit
below fails. Do not hand-edit this file; edit `gen/scenes.py`.

Narration: {chunks['duration_s']}s. Frame stems come from `03-chunks.json`, and
the audit asserts every scene label against its stem, so the doc and the image
filenames cannot drift apart.

---

## HANDLING — read before drawing anything

Carried forward verbatim from `projects/jonghyun-blue-night/01-factcheck.md`,
and restated in this project's own `01-factcheck.md`. The subject is the same
person and the rules did not expire.

**No likeness, ever.** He is named in the narration, which makes the visual
restraint matter more rather than less. He is a plain white ball head with two
dot eyes, exactly like every other figure.

**Always calm and upright.** Never distressed, never hunched, never lying down,
never faded, never drawn as a ghost, an outline, a shadow or a silhouette where
other figures are solid.

**Nothing depicts or alludes to his death.** No empty chair with a coat on it,
no single shoe, no candle, no falling figure, no darkening figure, no figure
walking into light. **Scene 15 is the window that carries that sentence in the
narration, and it contains no figure at all, by design** — it draws the
catalogue and nothing else. If a drawing would work as a memorial image, it is
wrong for this video.

**Sadness is carried by rooms and objects, never by faces.** Every face is the
standard two dots and a small curved line. Nobody cries, nobody frowns.

The audit greps all {len(S)} scenes for memorial and distress vocabulary —
candle, ghost, silhouette, faded, shadow, wreath, empty chair, slumped,
crying — and refuses to build if any of it appears.

## The device

**WHICH WAY THE LETTER TRAVELS.** The script names its own argument, so the
pictures carry it literally and the audit enforces the distinction:

- A **ONE-WAY** picture is the host at the microphone with a wide row of
  listeners facing him and **no letter anywhere in the frame**. {len(oneway)}
  scenes: {oxford(oneway)}.
- A **REPLY** picture is the host and **exactly one** other figure, facing each
  other, with **one letter in the space between them**. {len(reply)} scenes:
  {oxford(reply)}.

Both invariant sentences are asserted byte-identical in every scene that uses
them, no scene is allowed to be both, a one-way picture is proved to contain no
letter, and a reply picture is proved to contain one. With the sound off, the
argument is still readable.

**THE LAMP IS THE ONLY OBJECT THAT CHANGES STATE.** It is coral red when lit
and plain grey-white when not, and it goes out in **exactly one frame, scene
64** — the window where he leaves the show, in April 2017. The audit asserts
that scene 64 is the only unlit one. This is inherited behaviour: the first
Blue Night video used the unlit lamp at its own scene 49 for the same beat. His
death, eight months later, is drawn nowhere.

**NO PAPER EVER STANDS ALONE.** `docs/fixed-grid-mode.md` records three runs
lost to safety refusals on an isolated sheet — torn in two of them and
**intact** in the third — and a fourth lost to a paper object carrying ruled
lines standing in for text. The letter here is white, whole and has nothing
drawn on its surface; the diary is a **closed book**, a different shape, with
nothing on its cover. The audit proves every frame containing either also
contains a figure or another object.

## The cast

| | Colour |
|---|---|
| the host | CORNFLOWER BLUE |
| the other singer | DEEP TEAL |
| the companies | CHARCOAL GRAPHITE GREY (buildings only, never a jacket) |
| the on-air lamp, lit | CORAL RED (the lamp only, never worn) |
| musical notes | MUTED GOLD (notes only, never a garment) |

The host appears in {len(host_scenes)} scenes, the other singer in
{len(singer_scenes)}. `RES()` and `NOCAST()` are **generated from that table**
rather than typed, so the reserved names cannot drift from the colours actually
in use — a bug that shipped in `shinee-home-base` and was caught later.

**Coral red is the lamp here, not a person.** In the SHINee Style 3 set coral
red is Key's cast colour. Key does not appear in this script, and the first
Blue Night video already fixed coral red to the on-air lamp for this subject,
so the lamp keeps it.

## Inherited objects

This is the **second** video built on Blue Night. `BUILDING` is asserted
byte-identical against `exo-blueprint-problem`; `DISC` and `STAGE` against
`shinee-home-base`; `FIG` and `SPARSE` against four siblings.

`projects/jonghyun-blue-night` predates the `gen/` system — it has no
`clauses.py`, only a hand-written `cast.json` — so its objects cannot be
compared block-for-block. What the audit does instead is read that `cast.json`
directly and assert the **colours survived the copy**: that the first video's
host was cornflower blue and is still cornflower blue here, and that its on-air
lamp was coral red and is still coral red when lit. That is the part a viewer
carries between the two videos.

**What is deliberately absent.** The first video's spine was the industry's
mental-health infrastructure, and three of its motifs carried that argument
rather than the subject: **THE WALL** (a low brick wall he builds by hand),
**THE TRAINING RACK** (four slots, one permanently empty) and **THE ROOM** (a
muted gold room outline drawn in mid-air). This video argues something else
entirely, so those constants are **not defined in `clauses.py` at all** — a
scene reaching for one raises `NameError` at build time.

## Audit

Run on every build: contiguous scene numbers; strictly increasing timestamps on
the 10s grid; scene count and every label matched against the chunker's stems;
`FIG`/`SPARSE` byte-identical across four siblings; {len(INHERIT)} inherited
objects byte-identical against their source projects; the first video's two
cast colours re-read from its `cast.json` and proved to have survived; the lamp
proved to go out in scene 64 and nowhere else; the six banned sibling motifs
proved absent as constants and unreferenced in `scenes.py`; the reserved guard
proved to name every colour in use and none of the other projects' stale ones;
no reserved colour on the free list; FIG present in every figure scene and
absent from every empty one; exactly one of RES/NOCAST per figure scene;
SPARSE, a flat background and the no-words clause in all {len(S)}; no
background on a reserved colour; no object the same colour as its own ground;
no two consecutive frames sharing a background; the one-way and reply
invariants byte-identical and mutually exclusive, with the letter proved
present in every reply and absent from every one-way; no sheet or book drawn
alone in a frame; scene 1 and scene {len(S)} proved to be the same composition;
a {len(BANNED)}-term banned-name scan; a minor-depiction scan; every counted
scene required to name its neighbouring numbers; a damaged-paper scan; and a
memorial/distress-imagery scan.

## NOTES

Scenes with no people in them at all: {oxford(nopeople)}.

That list holds only the {len(nopeople)} scenes with **zero** figures, not the
{len(nocast_scenes)} that carry unnamed figures under the no-cast colour rule.
`bin/build_prompts.py` appends a clause to every listed scene opening "This
drawing has no people in it", so listing a scene that does contain a figure
ships a prompt asserting both at once.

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
