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

# ---- the TRULY generic clauses (no cast content) must be byte-identical to
# the house library. RES()/NOCAST()/FREE are deliberately NOT compared here -
# they are this project's own reserved-colour system, not shared text. See
# clauses.py header for why the inherited SHINee RES/NOCAST boilerplate was
# not copied forward as-is.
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
    for var in ('FIG', 'SPARSE'):
        mine = extract_block(os.path.join(HERE, 'clauses.py'), var)
        theirs = extract_block(p, var)
        assert mine == theirs, f"{var} has drifted from {other}"
    mine_nowords = [l for l in open(os.path.join(HERE, 'clauses.py')).read().split('\n') if l.startswith('NOWORDS')][0]
    theirs_nowords = [l for l in open(p).read().split('\n') if l.startswith('NOWORDS')][0]
    assert mine_nowords == theirs_nowords, f"NOWORDS has drifted from {other}"
    compared += 1
assert compared >= 3, (f"only {compared} sibling clause file(s) found to compare against - "
                       f"the shared-block audit cannot pass by finding nothing")

# ---- no real name may ever reach a prompt (docs/automation.md) ----
BANNED = ['RM', 'Jin', 'Suga', 'Jungkook', 'J-Hope', 'Jimin', 'V', 'HYBE', 'BTS', 'Big Hit',
          'BigHit', 'MAMA', 'Arirang', 'K-pop', 'Kpop', 'Billboard', 'Hot One Hundred',
          'Hot 100', 'Namjoon', 'Seokjin', 'Yoongi', 'Hoseok', 'Jeon', 'Kim',
          'Min', 'Park', 'Korea', 'Korean', 'Seoul']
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
CLASH = {
    'DEEP INDIGO': ['DEEP NAVY BLUE', 'COOL SLATE BLUE', 'MIDNIGHT BLUE', 'DEEP TEAL'],
    'CORAL RED':   ['WARM TERRACOTTA', 'SOFT CORAL', 'BURNT ORANGE', 'GOLDEN YELLOW', 'BRICK RED'],
    'OLIVE GREEN': ['MUTED OLIVE GREEN', 'DEEP TEAL', 'FOREST GREEN', 'GOLDEN YELLOW'],
    'WARM OCHRE':  ['GOLDEN YELLOW', 'WARM TERRACOTTA', 'MUSTARD YELLOW', 'SOFT BUTTER YELLOW'],
    'DEEP PLUM':   ['DUSTY LAVENDER', 'DEEP BURGUNDY', 'WINE RED', 'DARK MAGENTA'],
}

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
    # only count a cast colour as PRESENT when it names a jacket - the bare
    # colour word also appears inside "on a X background" itself, which is
    # not a figure and must not trip these checks.
    present = [cast for cast in CLASH if f'{cast} jacket' in desc]
    for cast in present:
        if bg in CLASH[cast]:
            bad.append((n, 'CLASH', f'{cast} on {bg}'))
        if bg == cast:
            bad.append((n, 'SELF-CLASH', f'{cast} figure on {cast} background'))
    # a reserved colour must never be used as an unrelated background in a
    # scene that does not feature the figure it belongs to - the whole point
    # of reserving it is that it means one person and nothing else.
    if bg in CLASH and bg not in present:
        bad.append((n, 'RESERVED-AS-BACKGROUND', f'{bg} background with no {bg} figure present'))
if bad:
    print("!!! AUDIT FAILURES:")
    for n, k, d in bad:
        print(f"  scene {n:>3}  {k}  {d}")
    sys.exit(1)

nopeople = [n for n, _, b in S if 'NO named cast' in b or 'no people in it at all' in b]

HEAD = f"""# Scene doc — Why BTS Keeps Surviving Every Individual Era

**Style:** [Style 3](../../styles/style-3.md) — full-colour storybook
**Scene mode:** fixed grid, 10s (see [docs/fixed-grid-mode.md](../../docs/fixed-grid-mode.md))
**Palette:** Full warm picture-book range. Reserved colours are NEW to this
project (no sibling to carry over from — this is the channel's first BTS
video at this scale): **RM** **deep indigo**; **Jin** **coral red**; **Suga**
**olive green**; **J-Hope** **warm ochre**; **Jungkook** **deep plum**;
**HYBE** **charcoal graphite grey**.
**Runtime:** 11:05.6 (665.6s) · **{len(S)} scenes** · one frame per fixed 10s window

Frame N starts at (N−1)×10 seconds, asserted against `03-chunks.json`.
Filenames are `NN_m-ss.png`.

**Jimin and V are never individually named in this script** — they appear
only inside group references ("all seven", "seven guys", "seven members") and
so get no reserved colour or named-figure treatment, same as any other
untracked crowd member. Giving them colours they never earn in the text would
invite a viewer who knows the group to ask why two members look picked out
with nothing said about them.

---

## THE CENTRAL METAPHOR: CAGE VERSUS HOME

The script supplies this one directly — "They didn't build a cage. They built
a home" — so it is lifted straight from the text rather than invented. **CAGE**
is a shut box of vertical bars, introduced cracked at the seven-year-curse beat
(scene 21) and standing whole at the direct textual cue (scene 63). **HOME** is
a simple house with its door open, introduced at the thesis statement itself
(scene 1, before the viewer has any other context for it) and recurring at
every later callback (27, 31 shut, 62, 64, 65, 67). The two are placed side
by side once, at the exact line that names them both (scene 64). A one-off
variant - the same house divided into seven equal rooms - marks the "seven
rooms in the same house" line (scene 36) and is not reused elsewhere, since
it is answering a different, more specific image than the plain HOME shape.

Scene 1 opens on HOME with no other context — a bet that the shape reads as
"a home" immediately and clicks into place once the viewer reaches scene 64 and
hears why. Scene 67, the closing frame, pairs HOME with the TICKET motif
(the "date attached" from the final line), which is the only place those two
motifs meet.

A second pair, **VALVE** (reason three) and **TICKET** (reason two), get one
scene each where they stand side by side (56) at the line that explicitly
connects them ("why the ticket worked and the valve didn't blow it apart").
**VOTE** (a signed, checked sheet) marks reason one and recurs through the
closing section (53, 55, 57, 58) as the throughline the other two reasons
are said to depend on.

## CAST AND MOTIFS

| Role | Colour | Notes |
|---|---|---|
| **RM** | **deep indigo** | the dinner-table line, the schedule complaint |
| **Jin** | **coral red** | the MAMA speech, "performing without his members felt strange" |
| **Suga** | **olive green** | solo tour, gave J-Hope tour-structure advice |
| **J-Hope** | **warm ochre** | asked Suga for advice on his own tour |
| **Jungkook** | **deep plum** | "Seven" at number one, the worst-case-optional beat |
| **HYBE** | **charcoal graphite grey** | stock chart, contracts, paperwork only |

**No real name appears anywhere in a scene body**, and the generator asserts it
before writing this file — every member name, the company name, every award
show, every song and album title, and every place name the script mentions.

**There is no `cast.json` for this project, deliberately.** Every motif is
written out in full in every scene that uses it.

**Counts that are load-bearing**: **seven** (2, 9, 15, 20, 36, 42, 47, 54, 57,
66 — every full-group shot, plus the seven-way divided house at 36), **four**
(6, the four reasons; 11, the four-bar stock-drop chart), **three** (18 and 59,
both three-bar charts; 26 and 29, three figures each), **two** (33 Suga/Jin,
34 J-Hope/Suga, 55 vote+ticket, 56 valve+ticket, 64 cage+home — every paired
side-by-side scene).

---

## NOTES

**Branded intro span (0:30–0:50, scenes 4–5) gets a frame anyway.** Per
`docs/fixed-grid-mode.md`, fixed-grid mode deliberately overrides the standing
no-b-roll-for-branded-segments rule: the grid has to stay contiguous and
addressable by arithmetic, so every window gets something, drawn generic and
with no named cast rather than skipped. There is no branded sign-off in this
script to worry about — it ends on the script's own line.

This runs higher than a typical four-member SHINee doc ({len(nopeople)} of {len(S)}
scenes below, against roughly a tenth of the frames there) because so much of
this script argues in the abstract (money, contracts, a schedule, a rule)
rather than following five specific people around — the cast carries roughly
a third of the frames, and the motifs (CAGE, HOME, VALVE, TICKET, VOTE, CHART)
carry the rest.

Scenes with no named cast member: {", ".join(str(n) for n in nopeople[:-1])} and {nopeople[-1]}.

---

## SCENES
"""

body = "\n".join(f"**{n}. ({t})**\n{b}\n" for n, t, b in S)
out = os.path.join(PROJ, '03-scenes.md')
open(out, 'w').write(HEAD + "\n" + body + "\n---\n")
print(f"wrote {len(S)} scenes; {len(nopeople)} with no named cast: {nopeople}")
