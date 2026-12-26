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
body_of = {n: b for n, _, b in S}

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
for n, t, _ in S:
    assert secs(t) == (n - 1) * 10, f"scene {n} at {t} is off the 10s grid"

# ---- the scene count must match the chunker, not just be plausible ----
# The grid is generated from the alignment; a hand-written doc that has drifted
# by one scene would still pass every arithmetic check above.
import json
chunks = json.load(open(os.path.join(PROJ, '03-chunks.json')))
assert chunks['count'] == len(S), f"chunker says {chunks['count']} windows, doc has {len(S)}"
assert chunks['step'] == 10.0, f"chunker step is {chunks['step']}, not 10.0"

# ---- the shared clause block must be byte-identical across projects ----
# Asserted, not commented: a copy that has quietly drifted is the failure this
# catches, and a comment cannot catch it.
def shared_block(path):
    t = open(path).read()
    return t[t.index('FIG = ('):t.index('# ---- the cast')]
# A check that silently skips when it cannot find the sibling is decorative, so
# the count of comparisons actually made is asserted too. The first negative test
# of this audit did not fire for exactly that reason.
MINE = shared_block(os.path.join(HERE, 'clauses.py'))
compared = 0
for other in ('shinee-always-five', 'shinee-five-every-year', 'ejae-the-fit-test',
              'trainee-debt-three-endings', 'taemin-came-back-different'):
    p = os.path.join(ROOT, 'projects', other, 'gen', 'clauses.py')
    if os.path.exists(p):
        assert MINE == shared_block(p), f"shared clause block has drifted from {other}"
        compared += 1
assert compared >= 3, (f"only {compared} sibling clause file(s) found to compare against - "
                       f"the shared-block audit cannot pass by finding nothing")

# ---- the February 2018 staging must be drawn the same as the sibling project ----
# MICSTAND and ROSE were written for shinee-always-five and this video is built
# around the same staging. If either wording drifts, the two videos stop showing
# the viewer the same object, which is the whole reason for reusing it.
def motif(path, name):
    t = open(path).read()
    i = t.index(f'\n{name} = (')
    return t[i:t.index('\n\n', i)]
sib = os.path.join(ROOT, 'projects', 'shinee-always-five', 'gen', 'clauses.py')
assert os.path.exists(sib), f"cannot find the sibling project this staging is shared with: {sib}"
for name in ('MICSTAND', 'ROSE'):
    assert motif(os.path.join(HERE, 'clauses.py'), name) == motif(sib, name), \
        f"{name} has drifted from shinee-always-five"

# ---- no real name may ever reach a prompt (docs/automation.md) ----
# 'Hard', 'View', 'Odd' and 'LOVE' are titles in this script but are NOT banned:
# they are ordinary English words and banning them would fire on scene prose.
BANNED = ['Jonghyun', 'Onew', 'Ohnyu', 'Taemin', 'Taeminn', 'Minho', 'SHINee', 'Shinee',
          'SM Entertainment', 'Kibum', 'Key ', 'Radio Star', 'You Quiz', 'Kyocera',
          'Tokyo', 'Osaka', 'Incheon', 'Inspire', 'Juliette', 'Poet', 'Encore',
          'Melon', 'Griffin', 'Illumination', 'Taeyeon']
for n, _, b in S:
    for w in BANNED:
        assert w.lower() not in b.lower(), f"scene {n} contains banned name {w!r}"

# ---- the scene's OWN description, never the whole body ----
# The shared clauses name every reserved colour by definition, and SPARSE
# contains "a shape a child could copy", so both audits below must be scoped or
# they flag all 78 scenes.
CLAUSE_START = re.compile(r'EVERY FIGURE IS BUILT|RESERVED COLOURS, do not break|'
                          r'This scene contains NO named cast|EVERY OBJECT IS DRAWN FLAT')
def desc_of(b):
    m = CLAUSE_START.search(b)
    return b[:m.start()] if m else b

# ---- no minors may be depicted: a hard content policy, not a style rule ----
MINOR = re.compile(r'\b(child|children|kid|kids|boy|boys|girl|girls|baby|babies|'
                   r'teenager|teenagers|schoolchild|toddler|infant)\b', re.I)
minors = [(n, MINOR.search(desc_of(b)).group(0)) for n, _, b in S if MINOR.search(desc_of(b))]
assert not minors, f"minor depicted: {minors}"

# ---- a scene with figures must carry a colour rule, or declare the exception ----
# Carried from taemin-came-back-different, where four scenes deliberately drew
# the subject twice and had to drop RES. Nothing here claims the exception, but
# the audit stays: dropping RES silently is indistinguishable from forgetting it.
OVERRIDE = 'OCHRE FIGURES ARE CORRECT'
for n, _, b in S:
    has_fig = 'EVERY FIGURE IS BUILT' in b
    has_res = 'RESERVED COLOURS, do not break' in b
    has_nocast = 'This scene contains NO named cast' in b
    has_ovr = OVERRIDE in b
    if has_fig:
        assert has_res or has_nocast or has_ovr, (
            f"scene {n} has figures but neither RES nor NOCAST nor a written override")
    assert not (has_res and has_nocast), f"scene {n} carries both RES and NOCAST"

# ---- an override of the STYLE BLOCK must be declared in words ----
# New this run. FIG mandates two black dot eyes on every face. Two scenes draw
# the subject with his eyes shut, because he said he sang that line with them
# closed, and the drawing has to contradict the style block to show it. A silent
# contradiction of FIG is indistinguishable from a rendering mistake, so the
# exception has to be written into the prompt where the model can read it - and
# asserted here so it cannot be dropped by a later edit.
EYES = 'EYES ARE CLOSED'
EYE_OVR = 'exception to the dot eyes'
for n, _, b in S:
    if EYES in b:
        assert EYE_OVR in b, (f"scene {n} closes the eyes but does not declare itself the "
                              f"exception to the dot eyes that FIG mandates")
    if EYE_OVR in b:
        assert EYES in b, (f"scene {n} claims the dot-eye exception without closing any "
                           f"eyes - the two must travel together")

# ---- the bookends must stay bookends ----
# New this run. docs/fixed-grid-mode.md: a grid decides its own cut points, so
# the repeated frame has to be chosen by hand and nothing mechanical protects it.
# Editing one half of a pair and not the other silently destroys the callback.
# The removed sentence is delimited by the text that must follow it, not by the
# next full stop: the motifs it interpolates contain full stops of their own.
PAIRS = [(1, 78, 'Resting on the ground line inside that middle position is ',
          'That is four solid figures'),
         (73, 16, 'Attached to the upright of that middle stand is ',
          'That is five stands')]
for plain, extra, lead, tail in PAIRS:
    a, b = body_of[plain], body_of[extra]
    assert lead in b and tail in b, f"scene {extra} no longer has the sentence to strip"
    stripped = re.sub(re.escape(lead) + r'.*?' + re.escape(tail), tail, b, count=1)
    assert stripped == a, (f"scenes {plain} and {extra} are supposed to be the same picture "
                           f"apart from one added sentence, and they have diverged")

# ---- docs/prompting.md 20: figure on its own colour, caught before generating ----
CLASH = {'SCARLET RED'    : ['WARM TERRACOTTA', 'SOFT CORAL', 'BURNT ORANGE'],
         'DEEP INDIGO'    : ['DEEP NAVY BLUE', 'COOL SLATE BLUE'],
         'GRASS GREEN'    : ['MUTED OLIVE GREEN', 'DEEP TEAL'],
         'WARM OCHRE'     : ['GOLDEN YELLOW', 'WARM TERRACOTTA'],
         'PEARL AQUA BLUE': ['DEEP TEAL', 'COOL SLATE BLUE']}

# ---- the absence motif needs a LIGHT ground or it disappears ----
# Pale aqua dotted lines on a dark background render as near-white and vanish,
# which silently deletes the one thing this video is about.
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
slots = [n for n, _, b in S if 'marked-out empty position' in b or 'THE SLOT ROW' in b]

HEAD = f"""# Scene doc — SHINee Never Replaced Jonghyun. There Was No Slot to Fill.

**Style:** [Style 3](../../styles/style-3.md) — full-colour storybook
**Scene mode:** fixed grid, 10s (see [docs/fixed-grid-mode.md](../../docs/fixed-grid-mode.md))
**Palette:** Full warm picture-book range. Reserved, one colour per role, **unchanged from
`shinee-five-every-year` and `shinee-always-five` on purpose**: **the leader** **deep indigo**;
**the one who speaks** **scarlet red**; **the one who visits** **grass green**; **the youngest**
**warm ochre**; **the absent fifth** **pearl aqua blue**, which is never a garment; **the
industry** **charcoal graphite grey**.
**Runtime:** 13:02.8 (782.8s) · **{len(S)} scenes** · one frame per fixed 10s window

Frame N starts at (N−1)×10 seconds, and the generator asserts that against
`03-chunks.json` rather than against itself. Filenames are `NN_m-ss.png`.

---

## THE ONE RULE THIS DOC IS BUILT AROUND

**The fifth member is never drawn as a person.** Not once. He is always the same
thing: an upright figure-shaped outline in thin dotted broken **pearl aqua blue**
with no fill, no face and no hair — a place, not a portrait — or a clean empty
gap, sometimes with a soft pearl aqua oval of light resting in it. A frame that
fills that space with a solid figure inverts the thesis and is a reroll, not a
cosmetic defect.

## THE SECOND RULE, NEW TO THIS VIDEO

**A slot is not an absence.** This script argues that the industry builds
**positions** — shapes that outlive whoever stands in them — and that Jonghyun
was not one. So the position is its own drawable object: `SLOT`, a plain
rectangle outlined in **continuous solid black**, standing on the ground line,
not figure-shaped, with no head and no face. It is what the *industry* drew.
The dotted pearl aqua outline is a **person-shaped** absence. The two must never
look alike, because the whole argument is that they are not the same thing —
and scene 35, which puts the dotted outline *inside* the rectangle, only reads
if they are visibly different objects.

Slot scenes: {", ".join(str(n) for n in slots)}.

---

## THE BRANDED SPAN STILL GETS FRAMES

The standing rule is that the branded intro and sign-off get no b-roll, because
those segments are the editor's own. Fixed-grid mode deliberately contradicts it:
a grid with holes in it stops being addressable by arithmetic, which is the only
thing the grid is for. **Scenes 6 and 7** straddle the intro and **scene 78**
carries the sign-off. The editor discards them; the doc does not omit them.

---

## CAST AND MOTIFS

| Role | Colour | Notes |
|---|---|---|
| **The leader** | **deep indigo** | the only deep indigo figure in the video |
| **The one who speaks** | **scarlet red** | the only scarlet red figure |
| **The one who visits** | **grass green** | the only grass green figure |
| **The youngest** | **warm ochre** | the only warm ochre figure; carries scenes 41–46 alone |
| **The absent fifth** | **pearl aqua blue** | NEVER a garment — dotted outlines, empty places, ovals of light, and in 50/51/64 a dotted contour on an object |
| **The industry** | **charcoal graphite grey** | paperwork, calendars, labels; never a jacket |

**The mother does not appear in this video.** She is in the other two SHINee
projects and her warm grey is still listed in their docs; here nobody is female,
and warm grey is used only as an ordinary free jacket colour on unnamed figures.

**There is no `cast.json`, deliberately.** Every motif is written out in full in
every scene that uses it. The repetition is what holds the style; a shorthand the
builder expands is what lets it drift.

**No real name appears anywhere in the scene bodies**, and the generator asserts
it before writing this file. Venue names are on the banned list. Three song
titles in this script — *Hard*, *View*, *Odd* — are deliberately **not** banned,
because they are ordinary English words and banning them would fire on the scene
prose itself.

**Counts that are load-bearing** — the narration speaks these numbers aloud, so a
miscount is a factual error and not a cosmetic one: **five** positions or stands
(1, 15, 16, 26, 37, 40, 73, 75, 78), **four** figures (2, 4, 14, 18, 23, 24, 29,
50, 57, 58, 62, 66, 67, 69, 73), **three** parts or labels (9, 11, 39, 59, 67),
**two** bars (53, 64), **eight** ticks (63), **six** small figures (21).

Scene 63's **eight** ticks are laid out as two explicit groups of four: a
sixteen-tick frame in an earlier project came back as eighteen twice before the
grouping trick fixed it.

---

## THE TWO SCENES THAT CONTRADICT THE STYLE BLOCK ON PURPOSE

**Scenes 43 and 45 close the subject's eyes.** `FIG` mandates two black dot eyes
on every face, and these two frames replace them with short horizontal lines,
because he said he sang that line with his eyes shut and opened them to find the
arena lit. Both scenes state in words that they are the exception, and the
generator asserts that the closed eyes and the written exception always travel
together — a silent contradiction of the style block is indistinguishable from a
rendering fault.

---

## NOTES

Scenes {", ".join(str(n) for n in nopeople[:-1])} and {nopeople[-1]} have no people in them.

**Two bookends, both asserted.** Scenes 1 and 78 are the same picture thirteen
minutes apart, and 78 adds the oval of light. Scenes 16 and 73 are the same
staging — five stands, four men — and 16 adds the rose. The generator checks
each pair by reconstruction, because a grid picks its own cut points and nothing
mechanical would otherwise notice if one half of a pair were edited.

---

## SCENES
"""

body = "\n".join(f"**{n}. ({t})**\n{b}\n" for n, t, b in S)
out = os.path.join(PROJ, '03-scenes.md')
open(out, 'w').write(HEAD + "\n" + body + "\n---\n")
print(f"wrote {len(S)} scenes; {len(nopeople)} people-free; {len(slots)} slot scenes")
