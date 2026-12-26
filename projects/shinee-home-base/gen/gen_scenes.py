# -*- coding: utf-8 -*-
"""Build 03-scenes.md, and refuse to build it if any audit fails."""
import sys, re, os, json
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
for n, t, _ in S:
    assert secs(t) == (n - 1) * 10, f"scene {n} at {t} is off the 10s grid"

# ---- the scene count must match the chunker, not just be plausible ----
chunks = json.load(open(os.path.join(PROJ, '03-chunks.json')))
assert chunks['count'] == len(S), f"chunker says {chunks['count']} windows, doc has {len(S)}"
assert chunks['step'] == 10.0, f"chunker step is {chunks['step']}, not 10.0"

# ---- the shared clause block must be byte-identical across projects ----
def shared_block(path):
    t = open(path).read()
    return t[t.index('FIG = ('):t.index('# ---- the cast')]
MINE = shared_block(os.path.join(HERE, 'clauses.py'))
compared = 0
for other in ('shinee-no-slot-to-fill', 'shinee-always-five', 'shinee-five-every-year',
              'ejae-the-fit-test', 'trainee-debt-three-endings', 'taemin-came-back-different',
              'minho-the-long-way-around'):
    p = os.path.join(ROOT, 'projects', other, 'gen', 'clauses.py')
    if os.path.exists(p):
        assert MINE == shared_block(p), f"shared clause block has drifted from {other}"
        compared += 1
assert compared >= 3, (f"only {compared} sibling clause file(s) found to compare against - "
                       f"the shared-block audit cannot pass by finding nothing")

# ---- no real name may ever reach a prompt (docs/automation.md) ----
# 'Face' and 'Base' are not relevant here (this script has no album-title rhyme
# sequence), so the BANNED list below is complete with no exclusions needed.
BANNED = ['Minho', 'Taemin', 'Taeminn', 'Jonghyun', 'Key', 'Onew', 'Ohnyu', 'SHINee', 'Shinee',
          'SM Entertainment', 'Coachella', 'Grammy', 'Griffin', 'Big Planet Made',
          'Galaxy Corporation', 'G-Dragon', 'Tokyo', 'KSPO', 'Atmos', 'Hunter', 'Hard',
          'Good Evening', 'Las Vegas', 'Seoul', 'Paris', 'Netflix',
          "Girls' Generation", 'Super Junior', 'EXO', 'K-pop', 'Kpop']
for n, _, b in S:
    for w in BANNED:
        assert not re.search(r'\b' + re.escape(w.strip()) + r'\b', b, re.I), \
            f"scene {n} contains banned name {w!r}"

# ---- the scene's OWN description, never the whole body ----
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

# ---- a scene with figures must carry a colour rule ----
for n, _, b in S:
    has_fig = 'EVERY FIGURE IS BUILT' in b
    has_res = 'RESERVED COLOURS, do not break' in b
    has_nocast = 'This scene contains NO named cast' in b
    if has_fig:
        assert has_res or has_nocast, (
            f"scene {n} has figures but neither RES nor NOCAST")
    assert not (has_res and has_nocast), f"scene {n} carries both RES and NOCAST"

# ---- docs/prompting.md 20: figure on its own colour, caught before generating ----
CLASH = {'OLIVE GREEN'  : ['MUTED OLIVE GREEN', 'DEEP TEAL', 'GOLDEN YELLOW', 'SOFT BUTTER YELLOW'],
         'DEEP INDIGO'  : ['DEEP NAVY BLUE', 'COOL SLATE BLUE', 'DEEP TEAL'],
         'WARM OCHRE'   : ['GOLDEN YELLOW', 'WARM TERRACOTTA', 'SOFT BUTTER YELLOW'],
         'CORAL RED'    : ['WARM TERRACOTTA', 'SOFT CORAL', 'BURNT ORANGE', 'GOLDEN YELLOW']}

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
if bad:
    print("!!! AUDIT FAILURES:")
    for n, k, d in bad:
        print(f"  scene {n:>3}  {k}  {d}")
    sys.exit(1)

nopeople = [n for n, _, b in S if 'NO named cast' in b]

HEAD = f"""# Scene doc — Why SHINee Became Bigger After They Stopped Being One Group

**Style:** [Style 3](../../styles/style-3.md) — full-colour storybook
**Scene mode:** fixed grid, 10s (see [docs/fixed-grid-mode.md](../../docs/fixed-grid-mode.md))
**Palette:** Full warm picture-book range. Reserved colours are CARRIED OVER from
shinee-nobody-needed-it on purpose (see gen/clauses.py header for why):
**Taemin** **deep indigo**; **Onew** **warm ochre**; **Minho** **olive green**;
**Key** **coral red**; **SM Entertainment** **charcoal graphite grey**.
**Runtime:** 14:16.6 (856.6s) · **{len(S)} scenes** · one frame per fixed 10s window

Frame N starts at (N−1)×10 seconds, asserted against `03-chunks.json`.
Filenames are `NN_m-ss.png`.

---

## THE CENTRAL METAPHOR: CONTAINER VERSUS HOME BASE

This script's own argument supplies the visual spine, so it is the one new
motif pair in this doc. **CONTAINER** is a closed crate — shown shut (scene 25),
cracking under its own rule (scene 24, 30), and finally standing open and empty
once everything has left it (scene 31). **HOMEBASE** is a simple house with its
door open — introduced opposite the container at the turn (scene 32), then
carrying every later callback to the idea (45, 46, 56, 60, 63, 70, 75, 78, 79,
80, 82, 83, 84, 85). The two are placed side by side twice (32, 82) so the
contrast reads as deliberate, not as two unrelated objects.

No formal byte-identical bookend is asserted here, unlike the puzzle pair in
`minho-the-long-way-around` — the container/home-base pair recurs across many
scenes rather than opening and closing on one repeated image, which fits a
video about four separate careers better than a single repeated frame would.

## CAST AND MOTIFS

| Role | Colour | Notes |
|---|---|---|
| **Taemin** | **deep indigo** | left SM for Big Planet Made, then Galaxy Corporation |
| **Onew** | **warm ochre** | left SM for Griffin Entertainment |
| **Minho** | **olive green** | stayed with SM; the "last piece" beat |
| **Key** | **coral red** | stayed with SM |
| **SM Entertainment** | **charcoal graphite grey** | paperwork and broadcast gear only |

**No real name appears anywhere in a scene body**, and the generator asserts it
before writing this file — including every company name (SM, Big Planet Made,
Griffin, Galaxy Corporation), every venue and place name, and the album/EP
titles. Griffin Entertainment and Big Planet Made are each named once in the
narration and never get a reserved colour or a building of their own — see
`gen/clauses.py` for why.

**There is no `cast.json` for this project, deliberately.** Every motif is
written out in full in every scene that uses it.

**Counts that are load-bearing**: **four** figures (1, 14, 16, 20, 29, 55, 59,
62, 84), **three** (9, 23, 61), **two** (3, 12, 34, 68).

---

## NOTES

Scenes with no named cast member: {", ".join(str(n) for n in nopeople[:-1])} and {nopeople[-1]}.

---

## SCENES
"""

body = "\n".join(f"**{n}. ({t})**\n{b}\n" for n, t, b in S)
out = os.path.join(PROJ, '03-scenes.md')
open(out, 'w').write(HEAD + "\n" + body + "\n---\n")
print(f"wrote {len(S)} scenes; {len(nopeople)} with no named cast: {nopeople}")
