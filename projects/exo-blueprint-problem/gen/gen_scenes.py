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
# they are this project's own reserved-colour system, not shared text.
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
BANNED = ['EXO', 'SM Entertainment', 'SM', 'Lay', 'Chen', 'Kris', 'Luhan', 'Tao', 'Baekhyun',
          'Xiumin', 'CBX', 'Reverxe', 'Reverse', 'XOXO', 'Exist', 'Crown', 'INB100', 'Suho',
          'Chanyeol', 'Sehun', 'Kai', 'K-pop', 'Kpop', 'Korea', 'Korean', 'China', 'Chinese',
          'Mandarin', 'Seoul', 'Beijing', 'Hangeng', 'Zhang Yixing', 'Fair Trade Commission',
          'FTC', 'Billboard']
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
    'CHARCOAL GRAPHITE GREY': ['SLATE GREY', 'STORM GREY', 'COOL GREY', 'GUNMETAL GREY'],
    'DEEP TEAL':              ['MUTED TEAL', 'DEEP CYAN', 'PINE GREEN', 'FOREST GREEN', 'OCEAN BLUE'],
    'DUSTY ROSE':             ['BLUSH PINK', 'DEEP ROSE', 'WARM CORAL', 'SALMON PINK'],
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
    # of reserving it is that it means one person (or, for the grey, the
    # company) and nothing else.
    if bg in CLASH and bg not in present and bg != 'CHARCOAL GRAPHITE GREY':
        bad.append((n, 'RESERVED-AS-BACKGROUND', f'{bg} background with no {bg} figure present'))
if bad:
    print("!!! AUDIT FAILURES:")
    for n, k, d in bad:
        print(f"  scene {n:>3}  {k}  {d}")
    sys.exit(1)

nopeople = [n for n, _, b in S if 'NO named cast' in b or 'no people in it at all' in b]

HEAD = f"""# Scene doc — Why EXO Never Fully Became the Group People Expected

**Style:** [Style 3](../../styles/style-3.md) — full-colour storybook
**Scene mode:** fixed grid, 10s (see [docs/fixed-grid-mode.md](../../docs/fixed-grid-mode.md))
**Palette:** Full warm picture-book range. Reserved colours are deliberately
FEW compared to bts-leaving-safe's five members — see `clauses.py`'s header
for why: **the company** **charcoal graphite grey** (the same corporate-grey
convention as HYBE, a shared visual grammar across the channel's industry
videos); **Lay** **deep teal**; **Chen** **dusty rose**.
**Runtime:** 13:34.9 (814.9s) · **{len(S)} scenes** · one frame per fixed 10s window

Frame N starts at (N−1)×10 seconds, asserted against `03-chunks.json`.
Filenames are `NN_m-ss.png`.

**Kris, Luhan, Tao, Baekhyun and Xiumin are each named individually in the
script, but only once**, inside a single tight sentence, before the script
itself collapses them into a group noun ("three members", "the trio", "CBX")
for every scene afterward. None of the five is tracked across more than one
beat, so none gets a reserved colour — the same logic bts-leaving-safe used
to justify giving Jimin and V no colour despite being real people in that
group. Kris, Luhan and Tao appear as an unnamed three-figure group (crack
two); Baekhyun and Xiumin appear beside Chen, who already carries his own
colour, as an unnamed pair (crack one).

---

## THE CENTRAL METAPHOR: THE BLUEPRINT VERSUS THE PEOPLE

The script supplies this one directly — "they drew up a blueprint... A
blueprint can't plan for real people... the blueprint lost another piece" —
so it is lifted straight from the text rather than invented, and it is
DELIBERATELY NOT the earlier EXO video's own vocabulary (see
`01-factcheck.md`'s repeat-subject check: no brick wall, no scroll, no
balance scale used as a `WHO COULD PROVE IT?` device, no locked box).
**BLUEPRINT** is a flat diagram sheet holding a tidy grid of twelve slots —
drawn whole, with no gaps, at every scene before the countdown starts
counting losses (2, 9, 11, 18), then losing slots that ACCUMULATE straight
through the whole second half of the doc rather than resetting per crack:
one gap at the crack-four reveal (23); two gaps by crack four's own bottom
line (31, 33); three gaps by crack three's bottom line (41, 42); six gaps —
exactly HALF the sheet — at crack two's bottom line (54), which lines up
on purpose with that line's own words, "lost the half of its identity";
eight gaps by crack one's bottom line and the conclusion's "broken by
everyone" beat (70, 74); nine gaps, the sparsest the sheet ever gets, at
the explicit worst-case line (79). **The sheet is never redrawn clean once
a crack has opened** — scene 75's late "K-pop loves a perfect design" beat
is the one deliberate exception, returning to the whole twelve-slot sheet
on purpose to show the industry's general ideal rather than this specific,
by-then-battered one, and scene 80's closing "never built for real life"
line does the same, as a bookend back to scene 2's own composition.

A second recurring object, the **two-way MAP** (one rectangle split by a
single line into two equal halves), stands for the two-country design.
It appears WHOLE, both halves solid, at every scene about the plan still
holding (12, 13, 17, 43, 81 — the last one a deliberate bookend to 12).
It fades in two further stages, re-using the same shape rather than
inventing a new one: HALF-EMPTIED (one solid half, one blank outline) when
the three EXO-M departures are actually described (46, and again at 69's
"without its China half"), and FULLY EMPTIED (both halves blank outlines)
once the plan is said to have "quietly stopped existing" (48), which Lay —
"the last living piece of the two-country map" — then stands beside twice
more as that absence follows him (53, 68).

A single **CONTRACT** sheet (a written page with a signature) marks crack
one throughout, and a single **BUILDING** (a plain grey company shape with
no sign and no name on it) stands in for the company itself whenever the
script needs an institution rather than a person — never a jacket colour,
exactly like HYBE's convention in `bts-leaving-safe`.

## CAST AND MOTIFS

| Role | Colour | Notes |
|---|---|---|
| **Lay** | **deep teal** | flagged in the intro, the last map-piece in crack two, the Reverxe beat in crack one |
| **Chen** | **dusty rose** | carries all of crack four, reappears by name in crack one's CBX list |
| **the company** | **charcoal graphite grey** | building, paperwork, contracts, lawsuits, album artwork only — never a jacket |

**No real name appears anywhere in a scene body**, and the generator asserts it
before writing this file — every member name, every departed member's name,
the company's own name, every album and song title, every nationality and
place name the script mentions.

**There is no `cast.json` for this project, deliberately.** Every motif is
written out in full in every scene that uses it.

**Counts that are load-bearing**: **twelve** (2, 9, 11, 18, 75, 80 — the
blueprint's own slot count, whole), the **blueprint's own gap count**, which
climbs and never resets (1 at 23; 2 at 31, 33; 3 at 41, 42; 6 — half the
sheet — at 54; 8 at 70, 74; 9 at 79), **three** (45, 49 — Kris/Luhan/Tao as
an unnamed departing trio), **six** (8, 66 — six voices on the record),
**five** (67 — promoted by five), **nine** (78 — "all nine members stand on
one stage again").

---

## NOTES

**Branded intro span (scene 9, which holds the whole line) gets a frame
anyway.** Per `docs/fixed-grid-mode.md`, fixed-grid mode deliberately
overrides the standing no-b-roll-for-branded-segments rule: the grid has to
stay contiguous and addressable by arithmetic, so every window gets
something, drawn generic and with no named cast rather than skipped. There
is no branded sign-off in this script to worry about — it ends on the
script's own line.

This runs with a smaller named-cast footprint than a member-by-member SHINee
or BTS doc, because so much of this script argues from structure (a plan, a
grid of slots, a split map, a contract, a company) rather than following
many individually-tracked people — Lay and Chen between them carry a
fraction of the frames that five BTS members did, and the BLUEPRINT and MAP
objects carry the thesis instead.

Scenes with no named cast member: {", ".join(str(n) for n in nopeople[:-1])} and {nopeople[-1]}.

---

## SCENES
"""

body = "\n".join(f"**{n}. ({t})**\n{b}\n" for n, t, b in S)
out = os.path.join(PROJ, '03-scenes.md')
open(out, 'w').write(HEAD + "\n" + body + "\n---\n")
print(f"wrote {len(S)} scenes; {len(nopeople)} with no named cast: {nopeople}")
