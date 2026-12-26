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
# read CODE, not the prose that names a banned motif in order to explain the ban.
_src = open(os.path.join(HERE, 'scenes.py')).read()
_doc = ast.get_docstring(ast.parse(_src))
if _doc:
    _src = _src.replace(_doc, "", 1)
SRC = "\n".join(l for l in _src.splitlines() if not l.lstrip().startswith('#'))
assert 'A plain scene on' in SRC or 'add(' in SRC, "the docstring strip removed the scenes themselves"

# ---- structural sanity ----
assert [n for n, _, _ in S] == list(range(1, len(S) + 1)), "scene numbers not contiguous"
chunks = json.load(open(os.path.join(PROJ, '03-chunks.json')))
assert chunks['count'] == len(S), f"chunker says {chunks['count']}, doc has {len(S)}"
assert chunks['step'] == 10.0
STEM = {w['n']: w['stem'] for w in chunks['windows']}
def mmss(n):
    s = (n - 1) * 10
    return f"{s//60}:{s%60:02d}"
LABEL = {n: mmss(n) for n, _, _ in S}
for n, _, _ in S:
    assert STEM[n].split('_', 1)[1] == LABEL[n].replace(':', '-'), \
        f"scene {n} label {LABEL[n]} does not match chunker stem {STEM[n]}"

# ---- inheritance, asserted rather than asserted-in-a-comment ----
def extract(path, var):
    s = open(path).read()
    m = re.search(r'^' + var + r' *=', s, re.M)
    assert m, f"{var} not found in {path}"
    return s[m.start():s.index("\n\n", m.start())]
MINE = os.path.join(HERE, 'clauses.py')
SIB = os.path.join(ROOT, 'projects', 'exo-cbx-two-verdicts', 'gen', 'clauses.py')
assert os.path.exists(SIB), "the project this inherits its house clauses from is missing"
# RES/NOCAST are deliberately NOT on this list: the sibling's versions hardcode
# its own palette (FOREST GREEN as a second company colour) alongside the
# parameterised parts, so inheriting them byte-for-byte is how a project ends up
# reserving colours nobody in it wears. They are rewritten in clauses.py and
# checked below against this project's actual cast instead.
INHERIT = ('FIG', 'SPARSE', 'NOWORDS', 'FREE')
for var in INHERIT:
    assert extract(MINE, var) == extract(SIB, var), f"{var} differs from exo-cbx-two-verdicts"
house = 0
for other in ('key-second-stage', 'shinee-tribute-came-last', 'jonghyun-permission-songs'):
    p = os.path.join(ROOT, 'projects', other, 'gen', 'clauses.py')
    if not os.path.exists(p):
        continue
    for var in ('FIG', 'SPARSE'):
        assert extract(MINE, var) == extract(p, var), f"{var} differs from {other}"
        house += 1
assert house >= 4, f"only {house} house-clause comparisons ran; the family was not checked"

# ---- THE SIBLING'S SPINE MUST NOT EXIST ----
# exo-cbx-two-verdicts argued about who turns up to answer, and drew it as a
# negotiating table with nobody on one side.
for banned in ('TABLE', 'CHAIR', 'AGREEMENT', 'GAVEL', 'TABLE_FIXED', 'DOORWAY', 'CHART'):
    assert not hasattr(clauses, banned), f"{banned} is defined; the sibling owns that motif"
    assert not re.search(r'\b' + banned + r'\b', SRC), f"scenes.py references {banned}"

# ---- the reserved-colour guard ----
RES, NOCAST = clauses.RES(), clauses.NOCAST()
RESERVED_ALL = clauses.RESERVED_NAMES
assert len(RESERVED_ALL) == 6
for colour in RESERVED_ALL:
    assert colour in RES, f"RES() does not reserve {colour}"
    assert colour.lower() in NOCAST, f"NOCAST() does not ban {colour}"
    assert colour.lower() not in clauses.FREE.lower(), f"{colour} is on the free list"
for stale in ('SCARLET RED', 'DEEP INDIGO', 'GRASS GREEN', 'CORAL RED', 'DEEP PLUM',
              'FOREST GREEN', 'PEARL AQUA', 'WARM TAUPE'):
    assert stale not in RES, f"RES() reserves {stale}, which nobody here wears"
assert 'EXACTLY ONCE in the frame' not in RES, \
    "RES() claims each reserved colour appears once, but MUTED TEAL is worn by four figures"

body_of = {n: b for n, _, b in S}
FIG_HEAD = "EVERY FIGURE IS BUILT THE SAME WAY"
def composition(b):
    """The scene's own description only. The guards name the reserved colours in
    order to reserve them, so a whole-body colour search matches every scene
    that carries a guard - the self-reference bug this pipeline keeps hitting."""
    c = b.split('EVERY FIGURE IS BUILT')[0].split('EVERY OBJECT IS DRAWN')[0]
    return c.split('background.', 1)[-1].split('background with no people in it at all.', 1)[-1]

CAST_COLOURS = ('DEEP MAGENTA', 'MUTED TEAL', 'WARM OCHRE', 'SLATE BLUE')
for n, _, b in S:
    comp = composition(b)
    if "no people in it at all" not in b:
        assert FIG_HEAD in b, f"scene {n} has figures but no FIG"
        named = any(c in comp for c in CAST_COLOURS)
        if named:
            assert "RESERVED COLOURS" in b, f"scene {n} names cast, no RES"
            assert "contains NO named cast" not in b, f"scene {n} names cast and denies it"
        else:
            assert "contains NO named cast" in b, f"scene {n} unnamed figures, no NOCAST"
    else:
        assert FIG_HEAD not in b, f"scene {n} says no people but carries FIG"
        assert "RESERVED COLOURS" not in b, f"scene {n} no people, carries RES"
        for c in CAST_COLOURS:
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
FREE_COLOURS = [c.strip().upper() for c in clauses.FREE.split(',')]
for n, _, b in S:
    bg = bgof(b)
    assert bg not in RESERVED_ALL, f"scene {n} background {bg} is reserved"
    assert bg in FREE_COLOURS, f"scene {n} background {bg} is not on the free list"
    comp = composition(b)
    assert not re.search(r'\b' + re.escape(bg) + r'\b', comp), \
        f"scene {n}: an object is {bg} and so is the background"
bgs = [bgof(b) for _, _, b in S]
same = [i + 1 for i in range(len(bgs) - 1) if bgs[i] == bgs[i + 1]]
assert not same, f"scenes {same} share a background with the next scene"

# ---- THE DEVICE: the token can never be held; the money must be ----
TOKEN_MARK = "smooth plain flat rounded lozenge shape"
token_scenes = [n for n, _, b in S if TOKEN_MARK in b]
stack_scenes = [n for n, _, b in S if "stack of exactly THREE flat round MUTED GOLD discs" in b]
assert len(token_scenes) >= 12, f"only {len(token_scenes)} token scenes; the spine is too thin"
assert len(stack_scenes) >= 12, f"only {len(stack_scenes)} money scenes; the contrast is too thin"

# 1. the invariant travels with the token, every single time
for n in token_scenes:
    assert "NOBODY IS HOLDING THE LOZENGE" in body_of[n], \
        f"scene {n} draws the lozenge without the untouched invariant"
for n, _, b in S:
    if "NOBODY IS HOLDING THE LOZENGE" in b:
        assert TOKEN_MARK in b, f"scene {n} claims the invariant with no lozenge"

# 2. nothing may describe a figure holding, taking or carrying the token
# "lifted" describes a RAISED SLEEVE in this style and never picking something
# up, so it is not a hold verb; an earlier version banned it and fired on the
# reaching gesture the device actually requires.
HOLD = r'(holding|holds|held|carr(y|ies|ying)|gripp?(ed|ing)?|clutch\w*|picks? up|hands? closed around)'
for n in token_scenes:
    comp = composition(body_of[n])
    # Look only at text BEFORE the invariant: the invariant itself uses these
    # words in order to forbid them, which is this pipeline's oldest bug class.
    pre = comp.split("NOBODY IS HOLDING THE LOZENGE")[0]
    # key on the OBJECT, not on the verb: for every mention of the lozenge,
    # check the words immediately around it for a hold verb
    for m in re.finditer(r'lozenge', pre, re.I):
        seg = pre[max(0, m.start() - 70): m.start() + 70]
        hit = re.search(HOLD, seg, re.I)
        assert not hit, \
            f"scene {n}: a figure appears to hold the lozenge ({hit.group(0)!r})"

# 3. THE CONTRAST MUST BE DRAWN, NOT ONLY ASSERTED. At least two frames must
#    show the money actually held, and they must also contain the untouchable
#    token, or the comparison never appears in one image.
held = [n for n, _, b in S
        if "mitten hands are closed around" in b and TOKEN_MARK in b]
assert len(held) >= 2, \
    f"only {len(held)} frame(s) hold the money beside the untouched token; the thesis is not drawn"

# 4. Where BOTH objects appear, they must be visibly separated. A proximity
#    grep cannot tell "pointing from the lozenge toward the discs" (two
#    objects, correctly distinct) from a genuine conflation, so this checks the
#    thing that actually matters: that the frame states a separation.
SEPARATORS = ('between them', 'clear gap', 'on the LEFT', 'on the RIGHT',
              'side by side', 'beside', 'opposite')
both = [n for n, _, b in S if TOKEN_MARK in b and "MUTED GOLD discs" in b]
assert both, "the two objects never share a frame; the contrast is never drawn"
for n in both:
    comp = composition(body_of[n])
    assert any(w in comp for w in SEPARATORS), \
        f"scene {n} draws both objects with no stated separation between them"

# ---- the four are always exactly four, and never individuated ----
for n, _, b in S:
    comp = composition(b)
    if 'MUTED TEAL' in comp:
        assert 'exactly FOUR figures in MUTED TEAL' in b, f"scene {n} draws the four loosely"
        assert 'never drawn as individuals' in b, f"scene {n} drops the no-individuation clause"
# the one who was removed is always alone, never inside the row
for n, _, b in S:
    comp = composition(b)
    if 'WARM OCHRE' in comp:
        assert ('only figure in the whole image' in comp
                or 'wide clear gap' in comp), \
            f"scene {n} draws the removed member without separating her"

# ---- the bookend ----
def strip_bg(b):
    for c in FREE_COLOURS:
        b = b.replace(c, 'BG').replace(c.lower(), 'bg')
    return b
assert strip_bg(body_of[1]) == strip_bg(body_of[68]), "scene 1 and the bookend at 68 differ"
assert strip_bg(body_of[1]) != strip_bg(body_of[2]), "the bookend is not distinctive"

# ---- the branded windows get a generic frame, never the cast ----
for n in (6, 72):
    assert "contains NO named cast" in body_of[n], \
        f"scene {n} is a branded window and must carry no named cast"

# ---- banned names ----
BANNED = [
    "Min", "Hee-jin", "Bang", "Si-hyuk", "HYBE", "ADOR", "NewJeans", "NJZ", "ILLIT",
    "Danielle", "Hanni", "Minji", "Haerin", "Hyein", "Ooak", "BTS", "SM", "SHINee",
    "Korea", "Korean", "Seoul", "K-pop", "Kpop", "won", "idol", "label", "agency",
    "contract", "lawsuit", "court", "judge", "verdict",
]
for n, _, b in S:
    for w in BANNED:
        assert not re.search(r'\b' + re.escape(w) + r'\b', b), f"scene {n} leaks {w!r}"

# ---- no minors, no real-person depiction ----
SPARSE_CHILD = "a simple flat shape a child could copy"
FB_PHOTO = "filling 100% of the image like a photograph"
assert SPARSE_CHILD in clauses.SPARSE and FB_PHOTO in clauses.FB("oatmeal")
_CONSTS = sorted((v for v in vars(clauses).values() if isinstance(v, str) and len(v) > 40),
                 key=len, reverse=True)
_GENERATED = [clauses.FB(c) for c in [x.lower() for x in FREE_COLOURS]]
_GENERATED += [clauses.RES(), clauses.NOCAST(), clauses.FOUR(),
               clauses.FOUR("standing shoulder to shoulder in a row facing the viewer")]
_GENERATED = [" ".join(g.split()) for g in _GENERATED]
def AUTHORED(b):
    """The scene body with every clause constant subtracted out, so a scan sees
    only what was typed into scenes.py. Guards that scan a string containing the
    word they forbid are this pipeline's most persistent bug class."""
    for c in _GENERATED + _CONSTS:
        b = b.replace(c, " ")
    return b
assert sum(len(AUTHORED(b).split()) for _, _, b in S) > 400, \
    "AUTHORED() left almost nothing; the scans below would pass vacuously"

for n, _, b in S:
    scan = AUTHORED(b)
    for w in ("child", "children", "kid", "boy", "girl", "teenager", "minor",
              "photograph", "likeness", "real person"):
        assert not re.search(r'\b' + w + r'\b', scan, re.I), f"scene {n} contains {w!r}"

# ---- LIVE LEGAL MATTERS ARE IN THIS SCRIPT. Nothing may depict them. ----
# Two civil suits are undecided and a prosecutorial referral is open. No frame
# may show a courtroom, a verdict, a police action, or any person in distress.
for n, _, b in S:
    scan = AUTHORED(b)
    for w in ("court", "courtroom", "judge", "gavel", "verdict", "handcuff", "handcuffs",
              "police", "officer", "prison", "cell", "jail", "scales", "balance",
              "crying", "tears", "weeping", "slumped", "hunched", "kneeling",
              "collapsed", "distressed", "angry", "shouting", "fight", "fighting",
              "torn", "ripped", "cracked", "shattered", "broken"):
        assert not re.search(r'\b' + w + r'\b', scan, re.I), \
            f"scene {n} depicts a forbidden subject ({w})"

# ---- counted scenes must name their neighbours ----
for n, _, b in S:
    if "count them carefully" in b.lower():
        assert re.search(r'not \w+ and not \w+', b), f"scene {n} counts without naming neighbours"

print(f"AUDIT PASSED: {len(S)} scenes, {len(INHERIT)} clauses byte-identical against "
      f"exo-cbx-two-verdicts, {house} house-clause comparisons, "
      f"{len(token_scenes)} token / {len(stack_scenes)} money frames, "
      f"{len(held)} frames holding the money beside the untouched token, "
      f"{len(BANNED)} banned terms scanned")

# ---------------------------------------------------------------- the document

nopeople = [n for n, _, b in S if "no people in it at all" in b]
nocast_scenes = [n for n, _, b in S if "contains NO named cast" in b]
creator = [n for n, _, b in S if 'DEEP MAGENTA' in composition(b)]
four = [n for n, _, b in S if 'MUTED TEAL' in composition(b)]
def oxford(ns):
    xs = [str(x) for x in ns]
    return ", ".join(xs[:-1]) + " and " + xs[-1] if len(xs) > 1 else (xs[0] if xs else "none")

HEAD = f"""# Scene doc — You Can Build the Dream. You Just Can't Own It.

**Style:** [Style 3](../../styles/style-3.md) — full-colour storybook
**Scene mode:** fixed grid, 10s (see [docs/fixed-grid-mode.md](../../docs/fixed-grid-mode.md))
**Runtime:** {chunks['duration_s']}s · **{len(S)} scenes** · one frame per fixed 10s window

Frame N starts at (N−1)×10 seconds, and the generator asserts that against
`03-chunks.json` rather than against itself. Filenames are `NN_m-ss.png`.

Generated by `gen/gen_scenes.py`, which refuses to build if any audit fails.
Do not hand-edit; edit `gen/scenes.py`.

---

## The device

**THE TOKEN AND THE STACK.** The argument is that two things in this story
behave completely differently, so the frames draw exactly that difference.

- **The token** is the group: a plain blank lozenge. **Nobody can hold it.** It
  rests on the company's slab, or it sits in open space with a visible gap
  between it and every hand in the frame. {len(token_scenes)} scenes.
- **The stack** is the money: three gold discs. **It can be held**, and it is.
  {len(stack_scenes)} scenes.

**The audit enforces the asymmetry rather than trusting the prose.** It
requires the untouched invariant to travel with the token in every single token
frame and to appear nowhere else; it greps the authored description for any
figure holding, taking, gripping or carrying the lozenge, scanning only the text
*before* the invariant, since the invariant itself uses those words in order to
forbid them; and it requires **at least two frames in which a figure's hands are
closed around the money while the untouchable token sits in the same image**
({oxford(held)}). That last one matters: without it the contrast could be
asserted in the doc and never actually drawn, and no reader of the prompt text
would notice.

## The cast

| Role | Colour | Notes |
|---|---|---|
| **The creator** | **deep magenta** | the only deep magenta figure in the video |
| **The four who went back** | **muted teal** | always exactly four, never individuated |
| **The one whose contract ended** | **warm ochre** | the only warm ochre figure; the audit requires her to be drawn alone or separated by a gap, never inside the row |
| **The chairman** | **slate blue** | the only slate blue figure |
| **The company** | **charcoal graphite grey** | buildings, the slab, paperwork; never a jacket |
| **Money** | **muted gold** | the discs, and nothing else |

**A new cast, because this is a new subject.** Nothing in the channel's
catalogue covers this story, so no palette is inherited and none is owed. The
six are chosen to clear one another's families and the free list.

## What is deliberately absent

The nearest sibling, `exo-cbx-two-verdicts`, is also a K-pop contract fight
decided in court, and its spine was **the negotiating table with nobody on one
side of it** — an argument about who turns up to answer. This video argues about
ownership instead, so `TABLE`, `CHAIR`, `AGREEMENT` and `GAVEL` are **not
defined in `clauses.py`** and a scene reaching for any of them raises
`NameError` at build time. The audit proves each one absent as a constant *and*
unreferenced in `scenes.py`.

## Branded windows

Scenes **6** (intro) and **{len(S)}** (sign-off) fall under the branded segments,
which belong to the editor. In fixed-grid mode every window still gets a frame,
so these two are drawn generic — five unnamed figures — and the audit asserts
neither carries named cast.

## Handling

**Two civil suits in this story are undecided and a prosecutorial referral is
open.** Nothing in these frames depicts a courtroom, a judge, a verdict, scales,
police, confinement, or any person angry or in distress. Nothing is torn,
cracked or broken. The audit greps all {len(S)} scenes for that vocabulary, over
the *authored* text with the inherited clause constants subtracted out, and
refuses to build if any of it appears. No person is named anywhere in a prompt,
and the {len(BANNED)}-term banned-name scan covers the people, the companies,
the groups and the legal vocabulary alike.

## Audit

Contiguous numbers; labels matched against the chunker rather than against
themselves; {len(INHERIT)} clauses byte-identical against `exo-cbx-two-verdicts`
and {house} house-clause comparisons against the wider family, with a floor so a
missing sibling cannot pass silently; the banned sibling motifs proved absent
both as constants and as references; the reserved guard proved to name all six
colours in use and none of the other projects' stale ones; FIG in every figure
scene and absent from every empty one; exactly one of RES/NOCAST per figure
scene; SPARSE, a flat background and the no-words clause in all {len(S)}; every
background on the free list, none reserved, none equal to an object in its own
frame, and no two consecutive frames sharing one; the token invariant proved to
travel with every token and to appear nowhere else; no figure holding the token;
at least two frames proved to hold the money beside the untouched token; the two
objects never conflated; the four proved always exactly four and never
individuated; the removed member proved always alone or separated; scene 1 and
scene 68 proved the same composition up to background; the two branded windows
proved cast-free; a {len(BANNED)}-term banned-name scan; a minor-depiction scan;
a legal-and-distress scan; and counted scenes required to name their neighbours.

## NOTES

The creator appears in {len(creator)} scenes, the four in {len(four)}.

Scenes with no people in them at all: {oxford(nopeople)}.

That holds only the {len(nopeople)} with **zero** figures, not the
{len(nocast_scenes)} carrying unnamed figures under the no-cast colour rule.

---

## SCENES
"""

parts = [HEAD]
for n, _, b in S:
    parts.append(f"\n**{n}. ({LABEL[n]})**\n{b}\n")
out = "".join(parts)
path = os.path.join(PROJ, '03-scenes.md')
open(path, 'w').write(out)
print(f"wrote {path} ({len(out)} bytes)")
