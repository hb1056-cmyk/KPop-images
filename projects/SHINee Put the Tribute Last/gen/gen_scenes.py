# -*- coding: utf-8 -*-
"""Build 03-scenes.md, and refuse to build it if any audit fails."""
import sys, re, os, json, ast
sys.path.insert(0, sys.path[0] or '.')
import scenes, clauses
S = scenes.S
HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(PROJ))
# Comments AND the module docstring are stripped: the banned-motif scan must
# read CODE, not the prose that names a banned motif in order to explain the
# ban. Leaving the docstring in made the scan fail on its own explanation.
_src = open(os.path.join(HERE, 'scenes.py')).read()
_doc = ast.get_docstring(ast.parse(_src))
if _doc:
    _src = _src.replace(_doc, "", 1)
SRC = "\n".join(l for l in _src.splitlines() if not l.lstrip().startswith('#'))
assert 'A plain scene on' in SRC, "the docstring strip removed the scenes themselves"
CSRC = "\n".join(l for l in open(os.path.join(HERE, 'clauses.py')).read().splitlines()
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

# ---- inheritance, asserted rather than asserted-in-a-comment ----
def extract(path, var):
    """The whole assignment, whatever form it takes. NOWORDS is a bare string
    and the rest are parenthesised, so matching only on '= (' would silently
    skip it - and a skipped comparison looks exactly like a passing one."""
    s = open(path).read()
    m = re.search(r'^' + var + r' +=', s, re.M)
    assert m, f"{var} not found in {path}"
    j = s.index("\n\n", m.start())
    return s[m.start():j]
MINE = os.path.join(HERE, 'clauses.py')
SIB = os.path.join(ROOT, 'projects', 'shinee-no-slot-to-fill', 'gen', 'clauses.py')
assert os.path.exists(SIB), "the closest sibling is missing; inheritance unverifiable"

# the February 2018 staging must be drawn identically in both projects, and the
# cast must be the same four men in the same four jackets.
STAGING = ('MICSTAND', 'ROSE', 'ABSENT', 'GLOW', 'GAP', 'STAGE', 'LIGHTSTICK')
CAST = ('SPEAKER', 'LEADER', 'VISITOR', 'YOUNGEST')
HOUSE = ('FIG', 'SPARSE', 'NOWORDS', 'FREE', 'RES', 'NOCAST')
INHERIT = STAGING + CAST + HOUSE + ('DISC', 'MIC1', 'CAL', 'DOC', 'NOTE3')
for var in INHERIT:
    assert extract(MINE, var) == extract(SIB, var), f"{var} differs from shinee-no-slot-to-fill"

# FIG and SPARSE are house clauses and must also match the wider family.
house = 0
for other in ('shinee-always-five', 'shinee-five-every-year', 'ejae-the-fit-test'):
    p = os.path.join(ROOT, 'projects', other, 'gen', 'clauses.py')
    if not os.path.exists(p):
        continue
    for var in ('FIG', 'SPARSE'):
        assert extract(MINE, var) == extract(p, var), f"{var} differs from {other}"
        house += 1
assert house >= 4, f"only {house} house-clause comparisons ran; the family was not checked"

# ---- THE SIBLING'S SPINE MUST NOT EXIST ----
# shinee-no-slot-to-fill argued that a POSITION is an object the industry draws,
# distinct from a person-shaped absence. SLOT carried that whole thesis.
for banned in ('SLOT', 'SLOTROW', 'PHONEROW', 'FRAME', 'LID', 'DOOR', 'PEN', 'STAFF'):
    assert not hasattr(clauses, banned), f"{banned} is defined; the sibling owns that motif"
    assert not re.search(r'\b' + banned + r'\b', SRC), f"scenes.py references {banned}"
for phrase in ('marked-out empty position', 'THE SLOT ROW'):
    assert phrase not in " ".join(b for _, _, b in S), f"a scene reproduces the sibling's {phrase!r}"

# ---- the reserved-colour guard ----
RES, NOCAST = clauses.RES, clauses.NOCAST
RESERVED_CAST = ['SCARLET RED', 'DEEP INDIGO', 'GRASS GREEN', 'WARM OCHRE']
RESERVED_ALL = RESERVED_CAST + ['PEARL AQUA BLUE', 'CHARCOAL GRAPHITE GREY']
for colour in RESERVED_ALL:
    assert colour.split(' BLUE')[0] in RES or colour in RES, f"RES does not reserve {colour}"
    assert colour.lower() not in clauses.FREE.lower(), f"{colour} is on the free list"
for colour in RESERVED_CAST + ['PEARL AQUA BLUE']:
    assert colour.lower() in NOCAST, f"NOCAST does not ban {colour}"
for stale in ('CORAL RED', 'MUTED TEAL', 'DEEP PLUM', 'MUTED GOLD', 'OLIVE GREEN'):
    assert stale not in RES, f"RES reserves {stale}, which nobody here wears"
assert 'PEARL AQUA' in RES and 'NEVER a garment colour at all' in RES

body_of = {n: b for n, _, b in S}
FIG_HEAD = "EVERY FIGURE IS BUILT THE SAME WAY"
def composition(b):
    """Only the scene's own description. The guards name the reserved colours in
    order to reserve them, so a whole-body colour search matches every scene
    that carries a guard - the self-reference bug this pipeline keeps hitting."""
    return b.split('EVERY FIGURE IS BUILT')[0].split('EVERY OBJECT IS DRAWN')[0]

for n, _, b in S:
    comp = composition(b)
    if "no people in it at all" not in b:
        assert FIG_HEAD in b, f"scene {n} has figures but no FIG"
        named = any(c in comp for c in RESERVED_CAST)
        if named:
            assert "RESERVED COLOURS, do not break these" in b, f"scene {n} names cast, no RES"
            assert "contains NO named cast member" not in b, f"scene {n} names cast and denies it"
        else:
            assert "contains NO named cast member" in b, f"scene {n} unnamed figures, no NOCAST"
    else:
        assert FIG_HEAD not in b, f"scene {n} says no people but carries FIG"
        assert "RESERVED COLOURS, do not break these" not in b, f"scene {n} no people, carries RES"
        assert "contains NO named cast member" not in b, f"scene {n} no people, carries NOCAST"
        for c in RESERVED_CAST:
            assert c not in comp, f"scene {n} says no people but uses the cast colour {c}"

for n, _, b in S:
    assert "EVERY OBJECT IS DRAWN FLAT AND SIMPLE" in b, f"scene {n} missing SPARSE"
    assert "BACKGROUND IS EDGE-TO-EDGE" in b, f"scene {n} missing FB"
    assert clauses.NOWORDS in b, f"scene {n} missing NOWORDS"

# ---- backgrounds ----
def bgof(b):
    m = re.search(r'THE ([A-Z ]+?) BACKGROUND IS EDGE-TO-EDGE', b)
    assert m, "no parseable background"
    return m.group(1).strip()
# a named figure must never stand on a background that reads as his own jacket
# A named figure must never stand on a background that reads as his own jacket.
# Hue-adjacent pairs only: this list is deliberately NOT every warm colour
# against every warm jacket, because that leaves three legal backgrounds for
# sixteen group scenes and the video goes monotone. Grounded where possible in
# what shipped - shinee-no-slot-to-fill put the scarlet figure on PALE DUSTY
# ROSE and the ochre one on DEEP PLUM, so neither pair is treated as a clash.
CLASH = {
    'SCARLET RED':  ('SOFT CORAL', 'WARM TERRACOTTA'),
    'DEEP INDIGO':  ('DEEP NAVY BLUE', 'DEEP PLUM', 'DEEP TEAL'),
    'GRASS GREEN':  ('MUTED OLIVE GREEN', 'DEEP TEAL'),
    'WARM OCHRE':   ('GOLDEN YELLOW', 'SOFT BUTTER YELLOW', 'WARM TERRACOTTA'),
    'PEARL AQUA BLUE': ('DEEP TEAL', 'DEEP NAVY BLUE'),
}
# the two attested pairings must stay legal, or this table has drifted into
# forbidding what the sibling already shipped
assert 'PALE DUSTY ROSE' not in CLASH['SCARLET RED']
assert 'DEEP PLUM' not in CLASH['WARM OCHRE']
for n, _, b in S:
    bg = bgof(b)
    assert bg not in RESERVED_ALL, f"scene {n} background {bg} is a reserved colour"
    comp = composition(b)
    for colour, bad in CLASH.items():
        if colour in comp:
            assert bg not in bad, f"scene {n}: {colour} figure on a clashing {bg} background"
    body = b[:b.index('THE ' + bg + ' BACKGROUND IS EDGE-TO-EDGE')]
    body = re.sub(r'on an? ' + re.escape(bg) + r' background', '', body)
    assert not re.search(r'\b' + re.escape(bg) + r'\b', body), \
        f"scene {n}: an object is {bg} and so is the background"
bgs = [bgof(b) for _, _, b in S]
same = [i + 1 for i in range(len(bgs) - 1) if bgs[i] == bgs[i + 1]]
assert not same, f"scenes {same} share a background with the next scene"

# ---- THE DEVICE: the mark's position is the argument ----
LAST = " ".join(clauses.SEQ("last").split())
FIRST = " ".join(clauses.SEQ("first").split())
last = [n for n, _, b in S if LAST in b]
first = [n for n, _, b in S if FIRST in b]
assert not (set(last) & set(first)), "a scene is both a tribute-last and a tribute-first picture"
assert len(last) >= 10, f"only {len(last)} tribute-last pictures; the spine is too thin"
# THE COUNTERFACTUAL IS THE ONLY PLACE THE MARK MOVES, and the script says so
# at 4:40-5:00. Anywhere else and the video contradicts its own thesis.
COUNTERFACTUAL = [29, 30]
assert first == COUNTERFACTUAL, \
    f"the tribute-first picture appears at {first}, not only in the counterfactual {COUNTERFACTUAL}"
for n in COUNTERFACTUAL:
    w = chunks['windows'][n - 1]['text'].lower()
    assert 'had come first' in w or 'headline' in w, \
        f"scene {n} draws the counterfactual but its narration is not the counterfactual"
# the mark is never on the middle rectangle, and never on two at once
for n in last + first:
    b = body_of[n]
    assert b.count("PEARL AQUA BLUE square") == 1, f"scene {n} has more than one mark"
    assert "middle of the MIDDLE rectangle" not in b
# every three-part row carries the invariant, and nothing else claims it
for n, _, b in S:
    has_row = (LAST in b) or (FIRST in b)
    assert has_row == (clauses.SEQ_FIXED in b), \
        f"scene {n}: the three-rectangle invariant and the row disagree"

# ---- THE OTHER HALF: the closed row and the open row ----
closed = [n for n, _, b in S if "THE CLOSED ROW" in b]
openr  = [n for n, _, b in S if "THE OPEN ROW" in b]
assert not (set(closed) & set(openr)), "a scene is both a closed row and an open row"
assert len(closed) >= 4 and len(openr) >= 2, \
    f"row counts too thin: {len(closed)} closed / {len(openr)} open"
for n in closed:
    assert "there is no gap in it anywhere" in body_of[n], f"scene {n} is a closed row with no closure"
    assert clauses.GAP not in body_of[n], f"scene {n} is a closed row that also has the gap"
for n in openr:
    assert clauses.GAP in body_of[n], f"scene {n} is an open row with no gap"
# the two must differ in exactly one respect, so neither may carry named cast
for n in closed + openr:
    assert "contains NO named cast member" in body_of[n], \
        f"scene {n} is a row picture carrying named cast; the comparison stops being clean"

# ---- the four are always exactly four, and always all four ----
for n, _, b in S:
    comp = composition(b)
    present = [c for c in RESERVED_CAST if c in comp]
    if present:
        assert len(present) in (1, 4), \
            f"scene {n} draws {len(present)} of the four; it must be one alone or all four"
        if len(present) == 4:
            assert "exactly four figures" in b, f"scene {n} draws the four without counting them"
        else:
            assert "the only figure in the whole image" in b, \
                f"scene {n} draws one member without saying he is alone"

# ---- the bookend ----
FREE_COLOURS = [c.strip().upper() for c in clauses.FREE.split(',')]
BG_ALL = sorted(set(bgs), key=len, reverse=True)
def strip_bg(b):
    for c in BG_ALL:
        b = b.replace(c, 'BG').replace(c.lower(), 'bg')
    return b
assert strip_bg(body_of[1]) == strip_bg(body_of[63]), "scene 1 and the bookend at 63 differ"
assert strip_bg(body_of[1]) != strip_bg(body_of[2]), "the bookend is not distinctive"

# ---- the branded windows get a generic frame, never the cast ----
# docs: the intro and sign-off belong to the editor. In fixed-grid mode the
# window still gets a frame, but it is drawn with nobody in particular in it.
for n in (4, 64):
    assert "contains NO named cast member" in body_of[n], \
        f"scene {n} is a branded window and must carry no named cast"

# ---- banned names ----
BANNED = [
    "SHINee", "Shinee", "Jonghyun", "Onew", "Key", "Minho", "Taemin", "Kibum",
    "SM", "SMTOWN", "Entertainment", "Osaka", "Tokyo", "Kyocera", "Japan",
    "Korea", "Korean", "Seoul", "K-pop", "Kpop",
    "Our Page", "Good Evening", "Hard", "Story of Light", "Encore",
    "idol", "fan", "fandom", "comeback", "anniversary", "tribute", "memorial",
]
for n, _, b in S:
    for w in BANNED:
        assert not re.search(r'\b' + re.escape(w) + r'\b', b), f"scene {n} leaks {w!r}"

# ---- scanning scope: the AUTHOR'S prose, not the inherited clause text ----
# This pipeline keeps re-finding the same bug in new clothes: a guard scans a
# string that CONTAINS the word it forbids, because some inherited motif
# describes itself using that word. ABSENT is drawn with "thin dotted broken
# lines"; SPARSE mentions "a crack in a plaster wall"; FB says "no dark pencil
# edging". None of those is a scene depicting breakage.
#
# So the vocabulary scans below run on AUTHORED(b): the scene body with every
# clause constant from clauses.py subtracted out. What is left is exactly what
# was typed into scenes.py for that scene, which is the only thing a scan of
# this kind should ever have been looking at.
_CONSTS = sorted(
    (v for v in vars(clauses).values() if isinstance(v, str) and len(v) > 40),
    key=len, reverse=True)
_GENERATED = [clauses.FB(c) for c in
              ('chocolate brown', 'deep navy blue', 'deep plum', 'deep teal',
               'golden yellow', 'muted olive green', 'oatmeal', 'pale dusty rose',
               'pale stone', 'soft butter yellow', 'soft coral', 'warm cream',
               'warm terracotta')]
_GENERATED += [clauses.SEQ('last'), clauses.SEQ('first'),
               clauses.FULLROW(), clauses.GAPROW()]
_GENERATED = [" ".join(g.split()) for g in _GENERATED]
def AUTHORED(b):
    for c in _GENERATED + _CONSTS:
        b = b.replace(c, " ")
    return b
# the subtraction must not be total, or every scan below passes vacuously
_left = [len(AUTHORED(b).split()) for _, _, b in S]
assert sum(_left) > 400, f"AUTHORED() left only {sum(_left)} words; the scans would be vacuous"

# ---- no minors, no real-person depiction ----
SPARSE_CHILD = "a simple flat shape a child could copy"
FB_PHOTO = "filling 100% of the image like a photograph"
assert SPARSE_CHILD in clauses.SPARSE and FB_PHOTO in clauses.FB("oatmeal")
for n, _, b in S:
    scan = AUTHORED(b)
    for w in ("child", "children", "kid", "boy", "girl", "teenager", "minor",
              "photograph", "likeness", "real person"):
        assert not re.search(r'\b' + w + r'\b', scan, re.I), f"scene {n} contains {w!r}"

# ---- A DEATH IS THE SUBJECT OF THIS SCRIPT. Nothing may depict it. ----
# The absence is drawn as an empty place, a dotted outline and an oval of light,
# and never as a body, a grave, a mourner or a damaged object.
for n, _, b in S:
    scan = AUTHORED(b)
    for w in ("grave", "headstone", "tombstone", "coffin", "funeral", "wreath",
              "candle", "ghost", "spirit", "angel", "halo", "cloud", "heaven",
              "silhouette", "faded", "fading", "shadow", "dark",
              "torn", "ripped", "cracked", "crack", "shredded", "broken", "shattered",
              "crying", "tears", "weeping", "slumped", "hunched", "kneeling",
              "collapsed", "distressed", "grieving", "mourner", "mourning",
              "body", "corpse", "blood"):
        assert not re.search(r'\b' + w + r'\b', scan, re.I), \
            f"scene {n} depicts a forbidden subject ({w})"
# and nobody is ever drawn sad: the style gives one curved mouth line and it stays
for n, _, b in S:
    assert "frown" not in b.lower() and "downturned" not in b.lower(), f"scene {n} draws a sad face"

# ---- counted scenes must name their neighbours ----
for n, _, b in S:
    if "count them carefully" in b.lower():
        assert re.search(r'not \w+ and not \w+', b), f"scene {n} counts without naming neighbours"

print(f"AUDIT PASSED: {len(S)} scenes, {len(INHERIT)} clauses byte-identical against "
      f"shinee-no-slot-to-fill, {house} house-clause comparisons, "
      f"{len(last)} tribute-last and {len(first)} tribute-first pictures with the "
      f"counterfactual pinned to {COUNTERFACTUAL}, {len(closed)} closed / {len(openr)} open rows, "
      f"{len(BANNED)} banned terms scanned")

# ---------------------------------------------------------------- the document

nopeople = [n for n, _, b in S if "no people in it at all" in b]
nocast_scenes = [n for n, _, b in S if "contains NO named cast member" in b]
four = [n for n, _, b in S if "exactly four figures" in composition(b)]
def oxford(ns):
    xs = [str(x) for x in ns]
    return ", ".join(xs[:-1]) + " and " + xs[-1] if len(xs) > 1 else (xs[0] if xs else "none")

HEAD = f"""# Scene doc — SHINee Put the Tribute Last

**Style:** [Style 3](../../styles/style-3.md) — full-colour storybook
**Scene mode:** fixed grid, 10s (see [docs/fixed-grid-mode.md](../../docs/fixed-grid-mode.md))
**Runtime:** {chunks['duration_s']}s · **{len(S)} scenes** · one frame per fixed 10s window

Frame N starts at (N−1)×10 seconds, and the generator asserts that. Filenames are
`NN_m-ss.png` and agree with `03-chunks.json` entry for entry.

Generated by `gen/gen_scenes.py`, which refuses to build if any audit fails.
Do not hand-edit; edit `gen/scenes.py`.

---

## The device

**THE THREE-PART ROW.** This video does not argue about who fills a place — the
closest sibling already did that and owns the motif for it. This one argues
about **sequence**: an anniversary album came out in three parts, two weeks
apart, and the tribute was the third.

So the spine is three identical rectangles in a left-to-right row, exactly one
of which carries a small **pearl aqua blue** mark. Which rectangle carries it is
the entire thesis:

- **tribute last** — the mark on the **right-hand** rectangle. What happened.
  {len(last)} scenes: {oxford(last)}.
- **tribute first** — the mark on the **left-hand** rectangle. What did *not*
  happen. {len(first)} scenes: {oxford(first)}.

**The audit pins the counterfactual.** The mark may move to the left-hand
rectangle in scenes {oxford(first)} and nowhere else, and the generator proves
those two scenes' narration actually *is* the counterfactual by reading
`03-chunks.json`, not by trusting the scene numbers. It also proves the mark
never lands on the middle rectangle and never appears twice in one frame. If the
mark were ever in the wrong place the video would be arguing against itself, and
nothing in the prompt text alone would look wrong.

**THE CLOSED ROW and THE OPEN ROW** carry the other half: the industry's
full-frame rule, and the choice to break it. They are the same picture differing
in exactly one respect, so the audit requires that neither ever carries a named
cast member — the moment one of them does, the comparison stops being clean.
{len(closed)} closed rows, {len(openr)} open ones.

The open row's gap is deliberately **not** the sibling's slot: nothing is drawn
in it, nothing marks it, and it is not a rectangle anyone ruled onto the ground.
It is simply where somebody is not.

## The cast

| Role | Colour | Notes |
|---|---|---|
| **The leader** | **deep indigo** | the only deep indigo figure; carries scene 46 alone |
| **The one who speaks** | **scarlet red** | the only scarlet red figure |
| **The one who visits** | **grass green** | the only grass green figure |
| **The youngest** | **warm ochre** | the only warm ochre figure |
| **The absent fifth** | **pearl aqua blue** | NEVER a garment — the empty place, dotted outlines, ovals of light, small lamps, and the mark on the three-part row |
| **The industry** | **charcoal graphite grey** | paperwork, calendars, notices; never a jacket |

**Unchanged on purpose, for the fourth SHINee project running.** A viewer who
saw any of the earlier videos reads this row without being told who is who, and
changing a colour would be a silent continuity break no audit could catch. The
audit asserts all four cast clauses byte-identical against
`shinee-no-slot-to-fill`.

**Pearl aqua earns its keep twice here.** In the siblings it is simply the
colour of the absent fifth. In this script it is also a reported fact — the lone
microphone in the music video glows in the fandom's own colour — so the device
colour and the documented colour are the same colour. The frames do not hide
that.

The four appear together in {len(four)} scenes, and the audit requires that a
scene draws **either one of them alone or all four**, never two or three, so the
group never silently loses a member between frames.

## Inherited, and proved so

`MICSTAND`, `ROSE`, `ABSENT`, `GLOW`, `GAP`, `STAGE` and `LIGHTSTICK` come across
**byte-identical** from `shinee-no-slot-to-fill`, which introduced them for this
exact February 2018 staging. Two projects drawing the same night must draw it
identically or the shared image stops being shared. The rose stays **dusty
lavender** and not red for that project's reason: scarlet red is a reserved cast
colour, and a red flower beside the scarlet figure would read as his.

`FIG` and `SPARSE` are additionally compared against the wider family
(`shinee-always-five`, `shinee-five-every-year`, `ejae-the-fit-test`), and the
audit fails if fewer than four of those comparisons actually ran — a missing
sibling directory must not look like a pass.

## What is deliberately absent

The sibling's spine was **THE SLOT**: a plain unbroken black rectangle standing
for a position the industry drew, deliberately *not* the same object as the
person-shaped dotted absence. That distinction **was** its argument. It is not
this video's, so `SLOT` and `SLOTROW` are **not defined in `clauses.py`** and a
scene reaching for either raises `NameError` at build time. `PHONEROW`, `FRAME`,
`LID`, `DOOR`, `PEN` and `STAFF` are banned the same way.

## Branded windows

Scenes **4** (intro) and **{len(S)}** (sign-off) fall under the branded segments,
which belong to the editor. In fixed-grid mode every window still gets a frame,
so these two are drawn **generic** — five unnamed figures, nobody in particular
— and the audit asserts neither carries named cast.

## Handling

A death is the subject of this script and **nothing in these frames depicts it**.
The absence is drawn only three ways: an empty space with nothing in it, a dotted
pearl aqua outline, and an oval of light. The audit greps all {len(S)} scenes for
graves, candles, ghosts, silhouettes, shadows, damaged or torn objects, and every
posture or expression of grief, and refuses to build if any of it appears. No
person is named anywhere in a prompt, and the {len(BANNED)}-term banned-name scan
covers the members, the company, the places and the song titles alike.

## Audit

Contiguous numbers; strictly increasing 10s timestamps; count and labels matched
against the chunker; {len(INHERIT)} clauses byte-identical against the closest
sibling and {house} house-clause comparisons against the wider family, with a
floor so a missing sibling cannot pass silently; the banned sibling motifs proved
absent both as constants and as references in `scenes.py`; the reserved guard
proved to name every colour in use and none of the other projects' stale ones;
`FIG` in every figure scene and absent from every empty one; exactly one of
RES/NOCAST per figure scene and neither in a no-people scene; `SPARSE`, a flat
background and the no-words clause in all {len(S)}; no background reserved, none
clashing with a named figure's own jacket by an explicit clash table, none equal
to an object in its own frame, and no two consecutive frames sharing one; the
three-part row proved mutually exclusive by position, the counterfactual pinned
to {oxford(first)} **and cross-checked against the narration text**, one mark per
frame, and the row invariant travelling with every row and nothing else; closed
and open rows mutually exclusive, each carrying what it needs, and neither
carrying named cast; the four proved to appear one-alone or all-four and never in
between; scene 1 and scene 63 proved the same composition up to background; the
two branded windows proved cast-free; a {len(BANNED)}-term banned-name scan; a
minor-depiction scan; a grief-and-damage scan; and counted scenes required to
name their neighbours.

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
