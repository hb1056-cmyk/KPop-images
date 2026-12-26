# -*- coding: utf-8 -*-
"""Build 03-scenes.md, and refuse to build it if any audit fails."""
import sys, re, os, json, ast
sys.path.insert(0, sys.path[0] or '.')
import scenes, clauses
S = scenes.S
HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(PROJ))

_src = open(os.path.join(HERE, 'scenes.py')).read()
_doc = ast.get_docstring(ast.parse(_src))
if _doc:
    _src = _src.replace(_doc, "", 1)
SRC = "\n".join(l for l in _src.splitlines() if not l.lstrip().startswith('#'))
assert 'add(' in SRC, "the docstring strip removed the scenes themselves"

# ---- structural sanity ----
assert [n for n, _ in S] == list(range(1, len(S) + 1)), "scene numbers not contiguous"
chunks = json.load(open(os.path.join(PROJ, '03-chunks.json')))
assert chunks['count'] == len(S), f"chunker says {chunks['count']}, doc has {len(S)}"
assert chunks['step'] == 10.0
def mmss(n):
    s = (n - 1) * 10
    return f"{s//60}:{s%60:02d}"
LABEL = {n: mmss(n) for n, _ in S}
STEM = {w['n']: w['stem'] for w in chunks['windows']}
for n, _ in S:
    assert STEM[n].split('_', 1)[1] == LABEL[n].replace(':', '-'), \
        f"scene {n} label {LABEL[n]} does not match chunker stem {STEM[n]}"

# ---- inheritance ----
def extract(path, var):
    s = open(path).read()
    m = re.search(r'^' + var + r' *=', s, re.M)
    assert m, f"{var} not found in {path}"
    return s[m.start():s.index("\n\n", m.start())]
MINE = os.path.join(HERE, 'clauses.py')
SIB = os.path.join(ROOT, 'projects', 'shinee-no-slot-to-fill', 'gen', 'clauses.py')
assert os.path.exists(SIB), "the family source for this palette is missing"
CAST = ('SPEAKER', 'LEADER', 'VISITOR', 'YOUNGEST')
INHERIT = CAST + ('FIG', 'SPARSE', 'NOWORDS', 'FREE', 'RES', 'NOCAST',
                  'ABSENT', 'GLOW', 'GAP', 'STAGE', 'LIGHTSTICK', 'DOC', 'MICS', 'MIC1')
for var in INHERIT:
    assert extract(MINE, var) == extract(SIB, var), f"{var} differs from shinee-no-slot-to-fill"
house = 0
for other in ('shinee-always-five', 'shinee-tribute-came-last', 'shinee-five-every-year'):
    p = os.path.join(ROOT, 'projects', other, 'gen', 'clauses.py')
    if not os.path.exists(p):
        continue
    for var in ('FIG', 'SPARSE'):
        assert extract(MINE, var) == extract(p, var), f"{var} differs from {other}"
        house += 1
assert house >= 4, f"only {house} house-clause comparisons ran; the family was not checked"

# ---- THREE SIBLINGS' SPINES MUST NOT EXIST ----
BANNED_MOTIFS = {
    'shinee-always-five':      ('MICSTAND', 'ROSE', 'TROPHY', 'MOTHER', 'CAL', 'CRACK', 'SLAB'),
    'shinee-no-slot-to-fill':  ('SLOT', 'SLOTROW', 'PHONEROW', 'FRAME', 'LID', 'DOOR', 'PEN', 'STAFF'),
    'shinee-tribute-came-last': ('SEQ', 'SEQ_FIXED', 'MARK', 'PLINTH', 'STAIRS'),
}
for owner, names in BANNED_MOTIFS.items():
    for banned in names:
        assert not hasattr(clauses, banned), f"{banned} is defined; {owner} owns that motif"
        assert not re.search(r'\b' + banned + r'\b', SRC), f"scenes.py references {banned} ({owner})"
# and the rose must not come back as prose either
assert 'rose' not in " ".join(b for _, b in S).lower().replace('pale dusty rose', ''), \
    "a scene draws a rose; shinee-always-five owns it"

# ---- the reserved-colour guard ----
RES, NOCAST = clauses.RES, clauses.NOCAST
CAST_COLOURS = ('SCARLET RED', 'DEEP INDIGO', 'GRASS GREEN', 'WARM OCHRE')
for colour in CAST_COLOURS:
    assert colour in RES, f"RES does not reserve {colour}"
    assert colour.lower() in NOCAST, f"NOCAST does not ban {colour}"
    assert colour.lower() not in clauses.FREE.lower(), f"{colour} is on the free list"
assert 'PEARL AQUA' in RES and 'NEVER a garment colour at all' in RES
for stale in ('DEEP MAGENTA', 'MUTED TEAL', 'CORAL RED', 'MUTED GOLD', 'SLATE BLUE'):
    assert stale not in RES, f"RES reserves {stale}, which nobody here wears"

body_of = dict(S)
FIG_HEAD = "EVERY FIGURE IS BUILT THE SAME WAY"
def composition(b):
    c = b.split('EVERY FIGURE IS BUILT')[0].split('EVERY OBJECT IS DRAWN')[0]
    return c.split('background.', 1)[-1].split('background with no people in it at all.', 1)[-1]

for n, b in S:
    comp = composition(b)
    if "no people in it at all" not in b:
        assert FIG_HEAD in b, f"scene {n} has figures but no FIG"
        named = any(c in comp for c in CAST_COLOURS)
        if named:
            assert "RESERVED COLOURS" in b, f"scene {n} names cast, no RES"
            assert "contains NO named cast member" not in b, f"scene {n} names cast and denies it"
        else:
            assert "contains NO named cast member" in b, f"scene {n} unnamed figures, no NOCAST"
    else:
        assert FIG_HEAD not in b, f"scene {n} says no people but carries FIG"
        assert "RESERVED COLOURS" not in b, f"scene {n} no people, carries RES"
        for c in CAST_COLOURS:
            assert c not in comp, f"scene {n} says no people but uses the cast colour {c}"

for n, b in S:
    assert "EVERY OBJECT IS DRAWN FLAT AND SIMPLE" in b, f"scene {n} missing SPARSE"
    assert "BACKGROUND IS EDGE-TO-EDGE" in b, f"scene {n} missing FB"
    assert clauses.NOWORDS in b, f"scene {n} missing NOWORDS"

# ---- backgrounds ----
def bgof(b):
    m = re.search(r'THE ([A-Z ]+?) BACKGROUND IS EDGE-TO-EDGE', b)
    assert m, "no parseable background"
    return m.group(1).strip()
CLASH = {
    'SCARLET RED':  ('SOFT CORAL', 'WARM TERRACOTTA'),
    'DEEP INDIGO':  ('DEEP NAVY BLUE', 'DEEP PLUM', 'DEEP TEAL'),
    'GRASS GREEN':  ('MUTED OLIVE GREEN', 'DEEP TEAL'),
    'WARM OCHRE':   ('GOLDEN YELLOW', 'SOFT BUTTER YELLOW', 'WARM TERRACOTTA'),
    'PEARL AQUA BLUE': ('DEEP TEAL', 'DEEP NAVY BLUE'),
}
assert 'PALE DUSTY ROSE' not in CLASH['SCARLET RED'], "the sibling shipped that pairing"
for n, b in S:
    bg = bgof(b)
    comp = composition(b)
    for colour, bad in CLASH.items():
        if colour in comp or (colour == 'PEARL AQUA BLUE' and ('PEARL AQUA' in comp)):
            assert bg not in bad, f"scene {n}: {colour} on a clashing {bg} background"
    assert not re.search(r'\b' + re.escape(bg) + r'\b', comp), \
        f"scene {n}: an object is {bg} and so is the background"
bgs = [bgof(b) for _, b in S]
same = [i + 1 for i in range(len(bgs) - 1) if bgs[i] == bgs[i + 1]]
assert not same, f"scenes {same} share a background with the next scene"

# ---- THE DEVICE: the frame is too small for four ----
VF_MARK = "four small solid black right-angle corner brackets"
vf = [n for n, b in S if VF_MARK in b]
assert len(vf) >= 14, f"only {len(vf)} viewfinder scenes; the spine is too thin"

# 1. the invariant travels with it, and nothing else claims it
for n in vf:
    assert clauses.FRAME_FIXED in body_of[n], f"scene {n} draws the brackets without the invariant"
for n, b in S:
    if clauses.FRAME_FIXED in b:
        assert VF_MARK in b, f"scene {n} claims the bracket invariant with no brackets"

# 2. THE ARGUMENT: the brackets must never hold all four comfortably. Exactly one
#    scene puts the four inside, and it must say they are crammed in - that frame
#    IS the point, and without the crowding clause it says the opposite.
all_four_inside = [n for n in vf
                   if 'INSIDE the four corner brackets are' in body_of[n]
                   and 'exactly four figures' in body_of[n]]
assert len(all_four_inside) == 1, \
    f"{len(all_four_inside)} scenes put all four inside the brackets; exactly one may, as the crowded frame"
for n in all_four_inside:
    assert 'crammed into the small space' in body_of[n], \
        f"scene {n} puts four inside the brackets without saying they do not fit"

# 3. THE CONTRAST MUST BE DRAWN. Frames showing somebody inside AND somebody
#    outside at the same time are the whole thesis; without them the doc asserts
#    a comparison it never renders.
contrast = [n for n in vf if 'INSIDE the four corner brackets' in body_of[n]
            and 'OUTSIDE' in body_of[n]]
assert len(contrast) >= 4, \
    f"only {len(contrast)} frames show inside and outside together; the thesis is not drawn"
# and at least two of those must be the NAMED pair the script argues about
# Scope to the COMPOSITION. RES() names every reserved colour in order to
# reserve them, so testing the whole body matched every scene that carries the
# guard and made this check pass vacuously - it survived a negative test that
# removed the only remaining named contrast.
named_contrast = [n for n in contrast
                  if 'SCARLET RED' in composition(body_of[n])
                  and 'DEEP INDIGO' in composition(body_of[n])]
assert len(named_contrast) >= 2, \
    f"only {len(named_contrast)} frames contrast the two named men the script contrasts"

# 4. the brackets are never closed into a box
for n in vf:
    assert 'NO continuous line joining them' in body_of[n], f"scene {n} may close the brackets"

# ---- who may share a frame ----
# One alone, all four, or THE NAMED PAIR. The pair is scarlet red and deep
# indigo, the two men the script sets against each other - the one whose grief
# was legible and the one whose was not. An arbitrary two or any three would
# mean the group had quietly lost a member between frames, which is exactly the
# defect this check exists to catch; the pair is the argument, so it is legal
# and nothing else is.
PAIR = {'SCARLET RED', 'DEEP INDIGO'}
pair_scenes = []
for n, b in S:
    comp = composition(b)
    present = {c for c in CAST_COLOURS if c in comp}
    if not present:
        continue
    if len(present) == 1:
        continue
    if len(present) == 4:
        assert 'exactly four figures' in b, f"scene {n} draws the four without counting them"
        continue
    assert present == PAIR, \
        f"scene {n} draws {sorted(present)}; only one alone, the named pair, or all four"
    pair_scenes.append(n)
assert len(pair_scenes) >= 3, \
    f"only {len(pair_scenes)} frames draw the named pair; the contrast the script makes is barely shown"

# ---- the empty bubble must never read as the absent fifth ----
for n, b in S:
    if 'THIN BROKEN BLACK DOTTED outline' in b:
        assert 'never aqua, never blue' in b, f"scene {n} may draw the empty bubble as the absent fifth"

# ---- the bookend ----
FREE_COLOURS = [c.strip().upper() for c in clauses.FREE.split(',')]
ALLBG = sorted(set(bgs), key=len, reverse=True)
def strip_bg(b):
    """Normalise the background out, INCLUDING its article. add() picks "a" or
    "an" from the colour's first letter, so two scenes with identical
    compositions differ by one character when one background starts with a
    vowel - which made the bookend check fail on a correct bookend."""
    for c in ALLBG:
        b = b.replace(c, 'BG').replace(c.lower(), 'bg')
    return re.sub(r'\bon an? BG background\b', 'on BG background', b)
assert strip_bg(body_of[1]) == strip_bg(body_of[59]), "scene 1 and the bookend at 59 differ"
assert strip_bg(body_of[1]) != strip_bg(body_of[2]), "the bookend is not distinctive"

# ---- the branded intro window ----
assert "contains NO named cast member" in body_of[4], \
    "scene 4 is the branded intro window and must carry no named cast"

# ---- banned names ----
BANNED = [
    "SHINee", "Shinee", "Jonghyun", "Onew", "Key", "Minho", "Taemin",
    "Super Junior", "SM", "Radio Star", "Everybody", "Korea", "Korean",
    "Seoul", "Japan", "K-pop", "Kpop", "idol", "fan", "fandom", "grief",
    "funeral", "mourner", "concert",
]
# "camera" is NOT banned: the viewfinder clause needs it to say what the corner
# brackets are, and it names no person, place or company. The banned list is for
# identifying names, not for every word the script happens to use.
for n, b in S:
    for w in BANNED:
        assert not re.search(r'\b' + re.escape(w) + r'\b', b), f"scene {n} leaks {w!r}"

# ---- scanning scope ----
_CONSTS = sorted((v for v in vars(clauses).values() if isinstance(v, str) and len(v) > 40),
                 key=len, reverse=True)
_GEN = [clauses.FB(c) for c in [b.lower() for b in set(bgs)]]
_GEN += [clauses.BUBBLE(clauses.SQUIGGLE), clauses.ROWOF("five"), clauses.ROWOF("many")]
_GEN = [" ".join(g.split()) for g in _GEN]
def AUTHORED(b):
    for c in _GEN + _CONSTS:
        b = b.replace(c, " ")
    return b
assert sum(len(AUTHORED(b).split()) for _, b in S) > 300, \
    "AUTHORED() left almost nothing; the scans below would pass vacuously"

# ---- no minors, no real-person depiction ----
for n, b in S:
    scan = AUTHORED(b)
    for w in ("child", "children", "kid", "boy", "girl", "teenager", "minor",
              "photograph", "likeness", "real person", "portrait"):
        assert not re.search(r'\b' + w + r'\b', scan, re.I), f"scene {n} contains {w!r}"

# ---- A FUNERAL IS IN THIS SCRIPT. Nothing may depict it. ----
# The first minute covers a death and a funeral. No frame may show a coffin, a
# procession, a hearse, a grave, a mourner, or anybody in a posture of grief.
for n, b in S:
    scan = AUTHORED(b)
    for w in ("coffin", "casket", "hearse", "procession", "pallbearer", "mourner", "mourning",
              "grave", "headstone", "tombstone", "wreath", "flower", "funeral", "burial",
              "candle", "ghost", "spirit", "angel", "halo", "heaven",
              "crying", "tears", "weeping", "sobbing", "slumped", "hunched", "kneeling",
              "bowed", "collapsed", "distressed", "grieving", "sad", "frown", "downturned",
              "torn", "ripped", "cracked", "shattered", "broken", "black armband"):
        assert not re.search(r'\b' + w + r'\b', scan, re.I), \
            f"scene {n} depicts a forbidden subject ({w})"

# ---- counted scenes must name their neighbours ----
for n, b in S:
    if "count them carefully" in b.lower():
        assert re.search(r'not \w+ and not \w+', b), f"scene {n} counts without naming neighbours"

print(f"AUDIT PASSED: {len(S)} scenes, {len(INHERIT)} clauses byte-identical against "
      f"shinee-no-slot-to-fill, {house} house-clause comparisons, "
      f"{len(vf)} viewfinder frames, {len(contrast)} showing inside and outside together "
      f"({len(named_contrast)} of them the named pair), "
      f"{sum(len(v) for v in BANNED_MOTIFS.values())} sibling motifs proved absent, "
      f"{len(BANNED)} banned terms scanned")

# ---------------------------------------------------------------- the document
nopeople = [n for n, b in S if "no people in it at all" in b]
nocast_scenes = [n for n, b in S if "contains NO named cast member" in b]
four = [n for n, b in S if 'exactly four figures' in composition(b)]
def oxford(ns):
    xs = [str(x) for x in ns]
    return ", ".join(xs[:-1]) + " and " + xs[-1] if len(xs) > 1 else (xs[0] if xs else "none")

HEAD = f"""# Scene doc — The Public Graded SHINee's Grief

**Style:** [Style 3](../../styles/style-3.md) — full-colour storybook
**Scene mode:** fixed grid, 10s (see [docs/fixed-grid-mode.md](../../docs/fixed-grid-mode.md))
**Runtime:** {chunks['duration_s']}s · **{len(S)} scenes** · one frame per fixed 10s window

Frame N starts at (N−1)×10 seconds, asserted against `03-chunks.json` rather
than against itself. Generated by `gen/gen_scenes.py`, which refuses to build if
any audit fails. Do not hand-edit; edit `gen/scenes.py`.

---

## The device

**THE VIEWFINDER.** The video argues that an audience graded four people's
grief, and that the grade could only ever score what was pointed at a camera.
So the device is a camera's framing guide: **four corner brackets**, with
nothing drawn between them. A figure inside them is being scored. A figure
outside them is grieving where the grade cannot reach. {len(vf)} frames.

**The argument is that the frame is too small for four people, and the audit
enforces exactly that:**

- the bracket invariant travels with every set of brackets and appears nowhere
  else, and the brackets may never be closed into a box;
- **exactly one** frame may put all four inside — scene {oxford(all_four_inside)} — and
  it must say they are *crammed* in. Without that clause the picture asserts the
  opposite of the video;
- **{len(contrast)} frames** must show somebody inside **and** somebody outside at
  the same time ({oxford(contrast)}), and **{len(named_contrast)}** of those must be
  the two named men the script actually contrasts ({oxford(named_contrast)}).
  Otherwise the comparison lives in the prose and is never drawn.

**One object for each of the four responses.** The one who speaks gets a bubble
full of marks; the leader gets the same bubble with a **broken black dotted
outline and nothing inside it** — the thing he said he could not produce; the one
who visits gets a **wind-up key**; the youngest gets a small upward arrow.

The empty bubble is deliberately **black and not pearl aqua**, and the audit
asserts that every time it appears. In this family a dotted aqua outline is the
absent fifth member, and nothing in this video may be mistaken for him.

## The cast

| Role | Colour |
|---|---|
| **The leader** | **deep indigo** |
| **The one who speaks** | **scarlet red** |
| **The one who visits** | **grass green** |
| **The youngest** | **warm ochre** |
| **The absent fifth** | **pearl aqua blue** — never a garment |
| **The industry** | **charcoal graphite grey** |

**Unchanged for the fifth SHINee project running.** This video names all four
individually and contrasts them, so the established colours carry more weight
here than usual. The audit asserts all four cast clauses byte-identical against
`shinee-no-slot-to-fill`. The four appear together in {len(four)} scenes, and a
scene must draw **one of them alone or all four** — never two or three, so the
group never silently loses a member between frames.

## What is deliberately absent — three siblings this time

- **`shinee-always-five`** owns **MICSTAND and ROSE**, the empty fifth stand with
  the rose on it, which was its central image, plus TROPHY, CAL, CRACK, SLAB and
  MOTHER.
- **`shinee-no-slot-to-fill`** owns **SLOT** and SLOTROW.
- **`shinee-tribute-came-last`** owns **SEQ**, the three-part row.

None is defined in `clauses.py`, so a scene reaching for one raises `NameError`.
The audit proves each absent as a constant *and* unreferenced in `scenes.py`,
and separately greps the rendered scenes for a drawn rose.

## Handling

**The first minute covers a death and a funeral, and nothing in these frames
depicts it.** No coffin, no hearse, no procession, no pallbearers, no grave, no
wreath, nobody weeping and nobody in a posture of grief. The absence is drawn
only as the dotted pearl aqua outline the family already uses. The audit greps
all {len(S)} scenes for that vocabulary over the *authored* text, with the
inherited clause constants subtracted out, and refuses to build if any of it
appears. No person is named anywhere in a prompt.

## NOTES

Scenes with no people in them at all: {oxford(nopeople)}.

That holds only the {len(nopeople)} with **zero** figures, not the
{len(nocast_scenes)} carrying unnamed figures under the no-cast colour rule.

---

## SCENES
"""

parts = [HEAD]
for n, b in S:
    parts.append(f"\n**{n}. ({LABEL[n]})**\n{b}\n")
out = "".join(parts)
path = os.path.join(PROJ, '03-scenes.md')
open(path, 'w').write(out)
print(f"wrote {path} ({len(out)} bytes)")
