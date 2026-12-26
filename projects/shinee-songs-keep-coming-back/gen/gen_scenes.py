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
for other in ('shinee-home-base', 'shinee-no-slot-to-fill', 'shinee-always-five',
              'shinee-five-every-year', 'ejae-the-fit-test', 'trainee-debt-three-endings',
              'taemin-came-back-different', 'minho-the-long-way-around', 'onew-longest-way-back'):
    p = os.path.join(ROOT, 'projects', other, 'gen', 'clauses.py')
    if os.path.exists(p):
        assert MINE == shared_block(p), f"shared clause block has drifted from {other}"
        compared += 1
assert compared >= 3, (f"only {compared} sibling clause file(s) found to compare against - "
                       f"the shared-block audit cannot pass by finding nothing")

# ---- no real name may ever reach a prompt (docs/automation.md) ----
# 'Blue' is deliberately not an issue here: this script never uses it at all.
BANNED = ['Onew', 'Ohnyu', 'Taemin', 'Taeminn', 'Key', 'Minho', 'Jonghyun', 'SHINee', 'Shinee',
          'RIIZE', 'ZEROBASEONE', 'ZB1', 'TXT', 'NCT', 'Lee Hyo-ri', 'Hyori', 'Yoo Young-jin',
          'Bebe Rexha', 'Rexha', 'SM Entertainment', 'Replay', 'Sherlock', 'Lucifer', 'Clue',
          'Note', 'Ring Ding Dong', 'View', 'Atmos', 'Dream Girl', 'Rolling Stone', 'TikTok',
          'Katy Perry', 'Lenny Kravitz', 'Weekly Idol', 'K-pop', 'Kpop']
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
    # This project reserves no cast colours at all - RES should never appear.
    assert not has_res, f"scene {n} uses RES, but no cast member is ever named in this project"

# ---- docs/prompting.md 20: figure on its own colour, caught before generating ----
# No CLASH table is needed: with no cast colours reserved, no figure colour can
# ever clash with a reserved one. Kept empty rather than deleted, so this file
# keeps the same shape as its siblings.
CLASH = {}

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

nopeople = [n for n, _, b in S if 'NO named cast' in b or ('EVERY FIGURE IS BUILT' not in b)]

HEAD = f"""# Scene doc — Why SHINee's Old Songs Keep Coming Back

**Style:** [Style 3](../../styles/style-3.md) — full-colour storybook
**Scene mode:** fixed grid, 10s (see [docs/fixed-grid-mode.md](../../docs/fixed-grid-mode.md))
**Palette:** Full warm picture-book range. **No cast colours are reserved in
this project** — the first SHINee script with zero member names, so there is
no Onew/Key/Minho/Taemin to protect a colour for. Every figure draws from the
same closed free-palette list (`clauses.py` `FREE`): dusty lavender, warm
grey, warm cream, sand beige, oatmeal, pale stone, soft khaki. Backgrounds
rotate through that same list plus the reserved-adjacent names still safe to
use as *backgrounds* (none of which are ever worn).
**Runtime:** 13:21.0 (801.0s) · **{len(S)} scenes** · one frame per fixed 10s window

Frame N starts at (N−1)×10 seconds, asserted against `03-chunks.json`.
Filenames are `NN_m-ss.png`.

---

## THE CENTRAL METAPHOR: A DOOR, AND ONLY FOR THE MEME

Unlike `onew-longest-way-back`, where **DOOR** did heavy duty for several
different ideas, this project keeps it to the one job the script itself gives
it: *"Best case, the meme is a door."* **DOOR** appears at 46 (open — best
case) and 48 (open only halfway — "lives somewhere between the two"), and
nowhere else. It is deliberately not reused for the encore ("SHINee's Back")
or for anything company-related, so a viewer who has seen the Onew video does
not have a second, contradictory meaning attached to the same shape.

**TORNDOC** carries the Sherlock "two songs taken apart and rebuilt" beat (28,
57) — same shape as the sibling projects' use of it for a severed contract or
relationship, repurposed here for a splice rather than a break.

**SMBUILD** stands in for "the same company" wherever RIIZE/NCT's shared label
with SHINee is the point (32, 68, 69, 70) — plain charcoal block, never a
person, consistent with how `shinee-nobody-needed-it` drew company buildings.

**WOMAN** overrides the style block's male default for the two real women in
this script, Lee Hyo-ri (1, 2, 3, 8, 10, 78) and Bebe Rexha (33, 34, 35, 36) -
never in the same frame as each other, so one override phrase serves both.
Caught before any image was generated: the style preamble makes every figure
male unless a scene says otherwise, and the first draft of this doc said
nothing otherwise for either woman.

**New motifs built for this project alone**: **DRUM** (the bongo/congo
texture behind Ring Ding Dong, 41, 42, 53, 54, 55), **SOUNDWAVE** (a sound, a
genre, a hook — distinct from **NOTE3**'s melody/songwriting use, 50, 52, 62,
64), **SCREEN** and **PHONE** (old footage vs. short-form video — kept as two
separate shapes rather than one, so "a time capsule" (14, 15) never looks like
"a TikTok" (44, 50, 72, 75)), and **CRITTER** (a generic, invented
cartoon-animal silhouette for the meme-video beats, 18, 45 — never a named or
recognisable character, per the correction in `01-factcheck.md` that cut the
specific named memes from the script).

**No split-screen compositions anywhere in this doc.** The two-ways-it-can-go
beat (46–48) was deliberately written as three sequential single-subject
frames rather than one split frame, after this session's own split-screen
failures in `onew-longest-way-back` (scenes 40 and 65 both needed rewrites
away from split compositions).

## CAST AND MOTIFS

This project has **no reserved cast colours** — see above. The closest thing
to recurring "characters" are unnamed generic figures: a row of **three** for
an unspecified idol group (RIIZE, ZEROBASEONE, TXT, or "SHINee" itself — the
script never names which, and neither does the art), **one single figure**
for an unspecified individual (Lee Hyo-ri, Bebe Rexha, Yoo Young-jin — again
never disambiguated in the art, since none of their likenesses can be drawn
anyway), **four** for the specific "four of them" at the 2024 encore (60), and
**five** for the original quintet including Jonghyun (16) — drawn as five
identical generic figures with no figure singled out, the same choice
`shinee-home-base` made for the same sensitive beat.

**No real name appears anywhere in a scene body**, and the generator asserts
it before writing this file — every member name, every group name (RIIZE,
ZEROBASEONE, TXT, NCT), every song title, every person's name (Lee Hyo-ri,
Yoo Young-jin, Bebe Rexha), and every platform/publication name (TikTok,
Rolling Stone, Katy Perry, Lenny Kravitz).

**There is no `cast.json` for this project, deliberately.** Every motif is
written out in full in every scene that uses it.

**Counts that are load-bearing**: **five** (16, 23), **four** (60), **three**
(1, 5, 6, 8, 10, 11, 21, 31, 32, 37, 56, 67, 69, 71, 78), **two** (29, 30).

---

## NOTES

Every scene in this project has no named cast member — this is the first
SHINee script where that is true of all {len(S)} scenes rather than a subset.

---

## SCENES
"""

body = "\n".join(f"**{n}. ({t})**\n{b}\n" for n, t, b in S)
out = os.path.join(PROJ, '03-scenes.md')
open(out, 'w').write(HEAD + "\n" + body + "\n---\n")
print(f"wrote {len(S)} scenes; all {len(S)} have no named cast member")
