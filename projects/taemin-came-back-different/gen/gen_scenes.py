# -*- coding: utf-8 -*-
"""Build 03-scenes.md, and refuse to build it if any audit fails.

Every audit here is a lesson from an earlier run, encoded so the mistake becomes
impossible to author rather than merely possible to catch.
"""
import sys, re, os
sys.path.insert(0, sys.path[0] or '.')
import scenes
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

# ---- the grid must actually be a grid (docs/fixed-grid-mode.md) ----
# Frame N starts at (N-1)*10s. If that ever stops being true the doc is no
# longer addressable by arithmetic, which is the only thing fixed-grid is for.
# This audit caught a real off-grid timestamp on scene 2 of this project.
for n, t, _ in S:
    assert secs(t) == (n - 1) * 10, f"scene {n} at {t} is off the 10s grid"

# ---- the shared clause block must be byte-identical across projects ----
# Asserted, not commented: a copy that has quietly drifted is the failure this
# catches, and a comment cannot catch it.
def shared_block(path):
    t = open(path).read()
    return t[t.index('FIG = ('):t.index('# ---- the cast')]
MINE = shared_block(os.path.join(HERE, 'clauses.py'))
for other in ('shinee-five-every-year', 'shinee-always-five', 'ejae-the-fit-test',
              'trainee-debt-three-endings'):
    p = os.path.join(ROOT, 'projects', other, 'gen', 'clauses.py')
    if os.path.exists(p):
        assert MINE == shared_block(p), f"shared clause block has drifted from {other}"

# ---- no real name may ever reach a prompt (docs/automation.md) ----
# Album and song titles are on the list too. They are not people, so they do not
# trip the public-figure refusal, but a title lettered into a frame is a words-in-
# the-image defect and the frames are meant to carry no writing at all.
BANNED = ['Taemin', 'Taeminn', 'SHINee', 'Shinee', 'SuperM', 'Super M', 'Jonghyun',
          'Onew', 'Minho', 'SM Entertainment', 'SMTOWN', 'Jim Carrey', 'Carrey',
          'Truman', 'Teen Vogue', 'Galaxy Corporation', 'Big Planet', 'Coachella',
          'Soft Violence', 'iTunes', 'Ministry of National Defence', 'N M E',
          'Never Gonna Dance Again', 'Guilty', 'Advice', 'Eternal']
for n, _, b in S:
    for w in BANNED:
        assert w.lower() not in b.lower(), f"scene {n} contains banned name {w!r}"

# ---- the scene's OWN description, never the whole body ----
# The shared clauses name every reserved colour by definition, and SPARSE
# contains "a shape a child could copy", so both audits below must be scoped or
# they flag all 81 scenes.
CLAUSE_START = re.compile(r'EVERY FIGURE IS BUILT|RESERVED COLOURS, do not break|'
                          r'This scene contains NO named cast|EVERY OBJECT IS DRAWN FLAT')
def desc_of(b):
    m = CLAUSE_START.search(b)
    return b[:m.start()] if m else b

# ---- no minors may be depicted: a hard content policy, not a style rule ----
# This script is about a man who signed to a company at twelve and debuted at
# fourteen, so the pull toward drawing a child is stronger here than usual. The
# age is carried by the narration, never by the drawing.
MINOR = re.compile(r'\b(child|children|kid|kids|boy|boys|girl|girls|baby|babies|'
                   r'teenager|teenagers|schoolchild|toddler|infant)\b', re.I)
minors = [(n, MINOR.search(desc_of(b)).group(0)) for n, _, b in S if MINOR.search(desc_of(b))]
assert not minors, f"minor depicted: {minors}"

# ---- the same man twice must be declared, not improvised ----
# NEW THIS RUN. Four scenes deliberately draw the subject more than once in one
# frame - the performer and the person, the three versions of himself he had to
# prepare, then and now. That breaks the standing "each reserved colour appears
# exactly once" rule, so those scenes must OMIT the RES clause and must SAY SO in
# the body. Without this audit the two halves of that exception can drift apart:
# a scene that drops RES silently becomes a scene with no colour discipline at
# all, which is indistinguishable from a mistake.
OVERRIDE = 'OCHRE FIGURES ARE CORRECT'
for n, _, b in S:
    has_fig = 'EVERY FIGURE IS BUILT' in b
    has_res = 'RESERVED COLOURS, do not break' in b
    has_ovr = OVERRIDE in b
    if has_fig and not has_res:
        assert has_ovr, (f"scene {n} has figures but no RESERVED COLOURS clause and no "
                         f"written override - either restore RES or declare the exception")
    if has_ovr:
        assert not has_res, (f"scene {n} declares the duplicate-ochre exception but still "
                             f"carries RES, which forbids it - the two contradict")

# ---- docs/prompting.md 20: figure on its own colour, caught before generating ----
CLASH = {'SCARLET RED'    : ['WARM TERRACOTTA', 'SOFT CORAL', 'BURNT ORANGE'],
         'DEEP INDIGO'    : ['DEEP NAVY BLUE', 'COOL SLATE BLUE'],
         'GRASS GREEN'    : ['MUTED OLIVE GREEN', 'DEEP TEAL'],
         'WARM OCHRE'     : ['GOLDEN YELLOW', 'WARM TERRACOTTA'],
         'PEARL AQUA BLUE': ['DEEP TEAL', 'COOL SLATE BLUE']}

# ---- the absence motif needs a LIGHT ground or it disappears ----
# Pale aqua dotted lines on a dark background render as near-white and vanish.
# In this video that would delete the man he had not met yet, which is the whole
# subject, so it is an assert and not a note.
ABSENT_LIGHT = {'WARM CREAM', 'PALE DUSTY ROSE', 'GOLDEN YELLOW', 'PALE STONE',
                'OATMEAL', 'SOFT BUTTER YELLOW'}

BG = re.compile(r'on (?:a|an|the same) ([A-Z][A-Z ]+?) background')
bad = []
for n, t, b in S:
    desc = desc_of(b)
    mb = BG.search(desc)
    if not mb:
        bad.append((n, 'NO BACKGROUND DECLARED', '')); continue
    bg = mb.group(1).strip()
    fbm = re.search(r'THE ([A-Z][A-Z ]+?) BACKGROUND IS EDGE-TO-EDGE', b)
    if not fbm or fbm.group(1).strip() != bg:
        bad.append((n, 'FULL-BLEED MISMATCH', f'{bg} vs {fbm.group(1) if fbm else None}'))
    for cast, clashes in CLASH.items():
        if cast in desc and bg in clashes:
            bad.append((n, 'CLASH', f'{cast} on {bg}'))
    if 'PEARL AQUA BLUE' in desc and bg not in ABSENT_LIGHT:
        bad.append((n, 'AQUA ON DARK BG', f'{bg} - pale aqua will render as white'))
if bad:
    print("!!! AUDIT FAILURES:")
    for n, k, d in bad:
        print(f"  scene {n:>3}  {k}  {d}")
    sys.exit(1)

nopeople = [n for n, _, b in S if 'no people in it at all' in b]
dupes = [n for n, _, b in S if OVERRIDE in b]

HEAD = f"""# Scene doc — Taemin Came Back Different. Here's Why.

**Style:** [Style 3](../../styles/style-3.md) — full-colour storybook
**Scene mode:** fixed grid, 10s (see [docs/fixed-grid-mode.md](../../docs/fixed-grid-mode.md))
**Palette:** Full warm picture-book range. Reserved, one colour per role: **the subject**
**warm ochre**, carried over unchanged from `shinee-five-every-year` and
`shinee-always-five`, where he already wears it; **the company** **scarlet red**;
**the interviewer** **deep indigo**; **the officer** **grass green**; **the unknown self and
the empty gap** **pearl aqua blue**, which is never a garment; **the industry**
**charcoal graphite grey**.
**Runtime:** 13:24.2 (804.2s) · **{len(S)} scenes** · one frame per fixed 10s window

Frame N starts at (N−1)×10 seconds, and the generator asserts that. Filenames are
`NN_m-ss.png` and agree with `03-chunks.json` byte for byte.

---

## THE ONE RULE THIS DOC IS BUILT AROUND

**Pearl aqua blue is the man he had not met yet.** In the two SHINee videos this
colour marked the absent fifth member; there is nobody absent in this story, so
it is repurposed — same mechanics, new meaning. It is always the same thing: an
upright figure-shaped outline in thin dotted broken pearl aqua blue with no fill,
no face and no hair, or a soft aqua oval of light resting on an empty place. It
is **never** a garment colour.

The point of the outline is that it stays an outline. The video's argument is that
he spent a decade unable to say who he was off stage, and the drawing does not
get to fill that in for him. A frame that turns the dotted outline into a solid
person inverts the thesis and is a reroll, not a cosmetic defect.

**The outline needs a light ground.** Pale aqua on a dark background renders
near-white and vanishes. Fifteen scenes use it and all fifteen sit on a light
background; the generator asserts it.

---

## THE COMPANY IS NOT A VILLAIN

The script says this in as many words, and the drawing has to agree. The company
figure wears **scarlet red** only because that is the institutional colour across
`ejae-the-fit-test` and `trainee-debt-three-endings` — it is inherited, not chosen
for menace. In **scenes 47 and 74** the two figures are drawn exactly the same
height and standing level with each other, and no scene anywhere lets the company
figure loom, lean over, or stand taller than the subject.

The same restraint applies to **the fence** (scenes 51–53), which is his own
metaphor. It is low, wooden and friendly, reaching about waist height. It is
explicitly not a wall, a cage, chain link or barbed wire, because he did not
describe one.

---

## THE SAME MAN TWICE — a declared exception

Scenes {", ".join(str(n) for n in dupes)} draw the subject more than once in one frame: the performer
and the person, the three versions of himself waiting to be prepared, then and
now. That breaks the standing rule that each reserved colour appears exactly once,
so those scenes **omit the RESERVED COLOURS clause and say in the body that the
duplication is correct**.

The generator asserts both halves of that exception together, because a scene
that quietly drops RES without declaring why is indistinguishable from a scene
with no colour discipline at all.

---

## THE BRANDED SPANS STILL GET FRAMES

The standing rule is that the branded intro and sign-off get no b-roll, because
those segments are the editor's own. Fixed-grid mode deliberately contradicts it:
a grid with holes in it stops being addressable by arithmetic, which is the only
thing the grid is for. **Scene 8** sits under the intro and **scene 81** under the
sign-off. The editor discards them; the doc does not omit them.

---

## CAST AND MOTIFS — the wording below is what every scene repeats verbatim

| Role | Colour | Notes |
|---|---|---|
| **The subject** | **warm ochre** | the only warm ochre figure, except in the four declared scenes above |
| **The company** | **scarlet red** | an institutional role, never an antagonist |
| **The interviewer** | **deep indigo** | the only deep indigo figure |
| **The officer** | **grass green** | appears once, in scene 12 |
| **The unknown self** | **pearl aqua blue** | NEVER a garment — dotted outlines, empty places, ovals of light |
| **The industry** | **charcoal graphite grey** | paperwork, calendars, announcements; never a jacket |

**No figure is drawn for the actor named in the Truman Show line**, on purpose. He
is a living, named person and there was no honest way to draw him. Scenes 42 and
43 use the empty television set instead, which is what the line is actually about.

**There is no `cast.json`, deliberately.** Every motif is written out in full in
every scene that uses it. The repetition is what holds the style; a shorthand the
builder expands is what lets it drift.

**No real name appears anywhere in the scene bodies**, and the generator asserts
it before writing this file — see [docs/automation.md](../../docs/automation.md)
on public-figure refusals, which fire inconsistently and so cannot be cleared by
a clean opening run. Album and song titles are on the banned list too.

**No minor is depicted anywhere.** This script mentions a boy who signed at twelve
and debuted at fourteen, which pulls harder toward drawing a child than usual. The
age is carried by the narration; `trainee-debt-three-endings` already proved that a
minor-depiction refusal is a hard policy and fires every time.

**Counts that are load-bearing** — where the narration speaks a number aloud, a
miscount is a factual error rather than a cosmetic one: **three** microphone stands
(1), **eight** ticks (5, 31), **three** versions of himself (33), **four** ticks with
the second raised (57), **two** rulers (60), **eleven** tracks is deliberately NOT
drawn as eleven of anything, because counting past six has failed in every previous
run.

---

## NOTES

Scenes {", ".join(str(n) for n in nopeople[:-1])} and {nopeople[-1]} have no people in them.

Scenes 1 and 80 are the bookend: the same stage and the same figure thirteen
minutes apart, crowded with three microphones at the start and alone with one at
the end, turned to face the dotted outline. A fixed grid will not produce that on
its own, so it is written by hand.

---

## SCENES
"""

body = "\n".join(f"**{n}. ({t})**\n{b}\n" for n, t, b in S)
out = os.path.join(PROJ, '03-scenes.md')
open(out, 'w').write(HEAD + "\n" + body + "\n---\n")
print(f"wrote {len(S)} scenes; {len(nopeople)} people-free: {nopeople}")
print(f"declared duplicate-subject scenes: {dupes}")
