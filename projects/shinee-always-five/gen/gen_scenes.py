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
for n, t, _ in S:
    assert secs(t) == (n - 1) * 10, f"scene {n} at {t} is off the 10s grid"

# ---- the shared clause block must be byte-identical across projects ----
# Asserted, not commented: a copy that has quietly drifted is the failure this
# catches, and a comment cannot catch it.
def shared_block(path):
    t = open(path).read()
    return t[t.index('FIG = ('):t.index('# ---- the cast')]
MINE = shared_block(os.path.join(HERE, 'clauses.py'))
for other in ('shinee-five-every-year', 'ejae-the-fit-test', 'trainee-debt-three-endings'):
    p = os.path.join(ROOT, 'projects', other, 'gen', 'clauses.py')
    if os.path.exists(p):
        assert MINE == shared_block(p), f"shared clause block has drifted from {other}"

# ---- no real name may ever reach a prompt (docs/automation.md) ----
BANNED = ['Jonghyun', 'Onew', 'Ohnyu', 'Taemin', 'Taeminn', 'Minho', 'SHINee', 'Shinee',
          'SM Entertainment', 'Kibum', 'Key ', 'Radio Star', 'You Quiz', 'Kyocera',
          'Tokyo', 'Osaka', 'Taeyeon']
for n, _, b in S:
    for w in BANNED:
        assert w.lower() not in b.lower(), f"scene {n} contains banned name {w!r}"

# ---- the scene's OWN description, never the whole body ----
# The shared clauses name every reserved colour by definition, and SPARSE
# contains "a shape a child could copy", so both audits below must be scoped or
# they flag all 64 scenes.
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

HEAD = f"""# Scene doc — Why SHINee Still Says "We Will Always Be Five"

**Style:** [Style 3](../../styles/style-3.md) — full-colour storybook
**Scene mode:** fixed grid, 10s (see [docs/fixed-grid-mode.md](../../docs/fixed-grid-mode.md))
**Palette:** Full warm picture-book range. Reserved, one colour per role, **unchanged from
`shinee-five-every-year` on purpose**: **the leader** **deep indigo**; **the one who speaks**
**scarlet red**; **the one who visits** **grass green**; **the youngest** **warm ochre**;
**the mother** **warm grey, and the only female figure**; **the absent fifth** **pearl aqua
blue**, which is never a garment; **the industry** **charcoal graphite grey**.
**Runtime:** 10:40.3 (640.3s) · **{len(S)} scenes** · one frame per fixed 10s window

Frame N starts at (N−1)×10 seconds, and the generator asserts that. Filenames are
`NN_m-ss.png` and agree with `03-chunks.json` byte for byte.

---

## THE ONE RULE THIS DOC IS BUILT AROUND

**The fifth member is never drawn as a person.** Not once. He is always the same
thing: an upright figure-shaped outline in thin dotted broken **pearl aqua blue**
with no fill, no face and no hair — a place, not a portrait — or a clean empty
gap with a soft pearl aqua oval of light resting in it. The video's argument is
that four people kept a space open rather than closing it, so the drawing keeps
it open too. A frame that fills that space with a solid figure inverts the
thesis and is a reroll, not a cosmetic defect.

**The new central image is the fifth microphone stand.** Scenes 16, 17 and 19
draw what a published first-hand account describes from the February 2018 dome
shows: five stands, a rose on each, and the middle one with nobody at it. The
roses are **dusty lavender and never red**, because scarlet red is a cast colour
and a red flower beside the scarlet figure reads as his
(docs/prompting.md 31).

---

## THE BRANDED SPANS STILL GET FRAMES

The standing rule is that the branded intro and sign-off get no b-roll, because
those segments are the editor's own. Fixed-grid mode deliberately contradicts it:
a grid with holes in it stops being addressable by arithmetic, which is the only
thing the grid is for. **Scene 7** sits under the intro and **scene 64** under the
sign-off. The editor discards them; the doc does not omit them.

The two `[Optional personal take]` slots in the source article are not narrated,
so no window is reserved for them either. They land inside scenes 28 and 61.

---

## CAST AND MOTIFS — the wording below is what every scene repeats verbatim

| Role | Colour | Notes |
|---|---|---|
| **The leader** | **deep indigo** | the only deep indigo figure in the video |
| **The one who speaks** | **scarlet red** | the only scarlet red figure |
| **The one who visits** | **grass green** | the only grass green figure |
| **The youngest** | **warm ochre** | the only warm ochre figure |
| **The mother** | **warm grey** | identified by being the only FEMALE figure, with shoulder-length hair — warm grey is a free colour, the female marker is the signal |
| **The absent fifth** | **pearl aqua blue** | NEVER a garment — dotted outlines, empty places, ovals of light |
| **The industry** | **charcoal graphite grey** | broadcast gear, paperwork, calendars, notices; never a jacket |

**There is no `cast.json`, deliberately.** Every motif is written out in full in
every scene that uses it. The repetition is what holds the style; a shorthand the
builder expands is what lets it drift.

**No real name appears anywhere in the scene bodies**, and the generator asserts
it before writing this file — see [docs/automation.md](../../docs/automation.md)
on public-figure refusals, which fire inconsistently and so cannot be cleared by
a clean opening run. The venue names are on the banned list too.

**Counts that are load-bearing** — the narration speaks these numbers aloud, so a
miscount is a factual error and not a cosmetic one: **five** stands and positions
(1, 16, 17, 18, 38, 59, 60, 64), **four** figures (2, 4, 9, 15, 20, 25, 34, 35,
50, 55, 61, 62), **three** weeks (8), **two** nights (14), **sixteen** ticks (40),
**three** years (43), **six** bubbles (5).

Scene 40 is the known-hard one: the same sixteen-tick frame in the earlier
project came back as eighteen twice and was accepted. It is laid out as four
explicit groups of four here for that reason.

---

## NOTES

Scenes {", ".join(str(n) for n in nopeople[:-1])} and {nopeople[-1]} have no people in them.

Scenes 1 and 64 are the same picture, ten minutes apart, and scene 64 adds the
oval of light. The bookend is deliberate.

---

## SCENES
"""

body = "\n".join(f"**{n}. ({t})**\n{b}\n" for n, t, b in S)
out = os.path.join(PROJ, '03-scenes.md')
open(out, 'w').write(HEAD + "\n" + body + "\n---\n")
print(f"wrote {len(S)} scenes; {len(nopeople)} people-free: {nopeople}")
