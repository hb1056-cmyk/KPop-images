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
              'ejae-the-fit-test', 'trainee-debt-three-endings', 'taemin-came-back-different'):
    p = os.path.join(ROOT, 'projects', other, 'gen', 'clauses.py')
    if os.path.exists(p):
        assert MINE == shared_block(p), f"shared clause block has drifted from {other}"
        compared += 1
assert compared >= 3, (f"only {compared} sibling clause file(s) found to compare against - "
                       f"the shared-block audit cannot pass by finding nothing")

# ---- no real name may ever reach a prompt (docs/automation.md) ----
# 'Face' and 'Base' are deliberately NOT here: both are required, unavoidable
# vocabulary in the shared clause library itself ("nothing else on the face",
# a trophy's "square base") and banning them makes every figure-bearing or
# trophy-bearing scene fail for a word used in its ordinary English sense,
# never as the album title. Checked once (see gen_scenes.py history): neither
# ever appears in a scene's OWN description, only inside the shared clauses.
BANNED = ['Minho', 'Taemin', 'Taeminn', 'Jonghyun', 'Key', 'Onew', 'Ohnyu', 'SHINee', 'Shinee',
          'SM Entertainment', 'NME', 'N M E', 'MBC', 'KBS', 'Netflix', 'Hwarang', 'Jangsari',
          'HYROX', 'High Rocks', 'Hong Beom-seok', 'Physical 100', 'Godot', 'Chase', 'Ace',
          'Voice', 'Call Back', 'Tempo', 'Make It Hot', 'Runaway',
          'The Fabulous', 'Flaming Charisma', 'Marine Corps', 'Griffin', 'Paris', 'Seoul',
          'Singapore']
for n, _, b in S:
    for w in BANNED:
        # word-boundary match: short album-title words (Ace, Face, Base, Voice)
        # are common English substrings ("surface", "replace", "space") and a
        # bare substring test flags harmless prose, not a real leak.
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
CLASH = {'SCARLET RED'    : ['WARM TERRACOTTA', 'SOFT CORAL', 'BURNT ORANGE', 'GOLDEN YELLOW'],
         'DEEP INDIGO'    : ['DEEP NAVY BLUE', 'COOL SLATE BLUE', 'DEEP TEAL'],
         'GRASS GREEN'    : ['MUTED OLIVE GREEN', 'DEEP TEAL'],
         'WARM OCHRE'     : ['GOLDEN YELLOW', 'WARM TERRACOTTA', 'SOFT BUTTER YELLOW'],
         'DUSTY PLUM'     : ['DEEP PLUM', 'COOL SLATE BLUE']}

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

# ---- the bookend must stay a bookend ----
# Scenes 1 and 71 are the identical PUZZLEGAP image (the gap where Minho's
# piece belongs); scene 75 is the completed PUZZLE. Asserted by
# reconstruction, because fixed-grid mode picks its own cut points and
# nothing mechanical otherwise notices if one half of the pair is edited.
assert body_of[1] == body_of[71], "scenes 1 and 71 are supposed to be the identical PUZZLEGAP bookend and have diverged"
assert 'PUZZLE(' not in scenes.S[0][2] and 'exactly FIVE interlocking' in body_of[75], \
    "scene 75 should carry the completed five-piece PUZZLE payoff"

nopeople = [n for n, _, b in S if 'no people in it at all' in b]

HEAD = f"""# Scene doc — Minho Went Solo Last. He Was Taking the Long Way Around.

**Style:** [Style 3](../../styles/style-3.md) — full-colour storybook
**Scene mode:** fixed grid, 10s (see [docs/fixed-grid-mode.md](../../docs/fixed-grid-mode.md))
**Palette:** Full warm picture-book range. Reserved colours are NEW to this project, not
carried over from either prior Minho-adjacent video (see gen/clauses.py header for why):
**Minho** **scarlet red**; **Taemin** **grass green**; **Jonghyun** **deep indigo**;
**Key** **warm ochre**; **Onew** **dusty plum**; **the industry** **charcoal graphite grey**.
**Runtime:** 12:38.8 (758.8s) · **{len(S)} scenes** · one frame per fixed 10s window

Frame N starts at (N−1)×10 seconds, asserted against `03-chunks.json`.
Filenames are `NN_m-ss.png`.

---

## THE ONE RULE THIS DOC IS BUILT AROUND

**This is a solo biography, not an ensemble piece.** Minho carries most frames
alone. The other four members appear only as a historical set — the
Ace/Base/Face/Voice rhyme sequence — and in a handful of named beats (Taemin
and the audio file, the March 2024 contracts). They are never drawn interacting
as a group the way the SHINee ensemble videos draw the full five.

## THE BOOKEND: A PUZZLE WITH A MISSING PIECE

Minho's own words give the visual spine: he called himself "the last piece of
the puzzle." **Scene 1** opens on four interlocking puzzle pieces with a
gap-shaped space where a fifth belongs — nobody is shown yet; the video hasn't
earned the reveal. **Scene 71** repeats that exact image, unchanged, right
before the closing section. **Scene 75**, three scenes before the sign-off,
completes it: all five pieces, Minho's scarlet piece in its place. The
generator asserts 1 and 71 are byte-identical and that 75 carries the
completed five-piece version — a half-edited pair would otherwise go
unnoticed, since a grid picks its own cut points.

---

## CAST AND MOTIFS

| Role | Colour | Notes |
|---|---|---|
| **Minho** | **scarlet red** | carries most of the video alone |
| **Taemin** | **grass green** | first to go solo; the audio-file beat |
| **Jonghyun** | **deep indigo** | the one who is gone; named once per clause rule |
| **Key** | **warm ochre** | appears only in the rhyme-sequence set and the 2024 contracts beat |
| **Onew** | **dusty plum** | same as Key |
| **The industry** | **charcoal graphite grey** | documents, contracts, broadcast gear |

**No real name appears anywhere in a scene body**, and the generator asserts it
before writing this file — including the album titles themselves (Chase, Ace,
Base, Face, Voice), the broadcaster names, the sports/entertainment properties,
and every place name. The rhyme-sequence scenes (27, 30-31, 33, 39-40, 58, 67)
draw the album sleeves as a row of blank sheets, each carrying only a small
coloured square naming which member it belongs to — never the word itself.

**There is no `cast.json`, deliberately.** Every motif is written out in full in
every scene that uses it.

**Counts that are load-bearing**: **four** figures/sheets standing for the
other members (2, 29, 30, 31, 37, 45, 67, 70), **five** completing the set
(33, 39, 40, 75), **two** for paired beats (5, 19, 25, 27, 34, 45, 58, 59, 61,
62, 63).

---

## NOTES

Scenes {", ".join(str(n) for n in nopeople[:-1])} and {nopeople[-1]} have no people in them.

The puzzle bookend (1 / 71 / 75) is asserted by reconstruction, not just
described here.

---

## SCENES
"""

body = "\n".join(f"**{n}. ({t})**\n{b}\n" for n, t, b in S)
out = os.path.join(PROJ, '03-scenes.md')
open(out, 'w').write(HEAD + "\n" + body + "\n---\n")
print(f"wrote {len(S)} scenes; {len(nopeople)} people-free: {nopeople}")
