# -*- coding: utf-8 -*-
"""Assemble 03-scenes.md for fixed-grid mode. See docs/fixed-grid-mode.md.

Carried over from projects/trainee-debt-three-endings/gen/gen_scenes.py with
three additions, each of which exists because of something that went wrong on
that run:

 1. ABSENT_LIGHT - asserts the pale aqua 'absent' motif is only ever used on a
    light background. Four scenes had to be rebacked mid-run last time after
    pixel sampling showed the dotted outline rendering as near-invisible white
    on a mid-dark ground (docs/prompting.md 28). That was caught by eye and then
    confirmed by measurement; it should have been impossible to author.
 2. SHARED_IDENTICAL - asserts the shared clause block really is byte-identical
    to the previous two projects. The guarantee was previously only a comment.
 3. NO_MINORS - asserts no scene body describes a figure as a child. The
    previous run hit a hard content refusal on a minor-depiction prompt and had
    to retire three constants and rewrite six scenes. This script narrates ages
    11 and 13, so the trap is live here too.

As before, timestamps are NOT authored. They are read from 03-chunks.json, so a
scene cannot carry a wrong time.
"""
import sys, re, os, json

sys.path.insert(0, sys.path[0] or '.')
import scenes
S = scenes.S

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(PROJ))
CH = json.load(open(os.path.join(PROJ, '03-chunks.json')))
W = CH['windows']

# ---- structural sanity: the grid is the source of truth ----
assert [n for n, _ in S] == list(range(1, len(S) + 1)), "scene numbers not contiguous"
PARTIAL = os.environ.get('ALLOW_PARTIAL') == '1'
if PARTIAL:
    print(f"ALLOW_PARTIAL=1: {len(S)}/{len(W)} scenes written, audits still run, "
          f"03-scenes.md NOT written")
else:
    assert len(S) == len(W), f"{len(S)} scenes but {len(W)} windows in the grid"

def mmss(t):
    return f"{int(t // 60)}:{int(t % 60):02d}"

TIMES = {w['n']: mmss(w['start']) for w in W}
STEMS = {w['n']: w['stem'] for w in W}
assert all(re.fullmatch(r'\d+:\d\d', t) for t in TIMES.values()), "bad timestamp format"

# ---- audit 2: the shared clause block has not drifted ----
def shared_block(path):
    t = open(path).read()
    return t[t.index('FIG = ('):t.index('# ---- the cast')]
_mine = open(os.path.join(HERE, 'clauses.py')).read()
_mine = _mine[_mine.index('FIG = ('):_mine.index('# ---- the cast')]
for prev in ('trainee-debt-three-endings', 'shinee-five-every-year'):
    p = os.path.join(ROOT, 'projects', prev, 'gen', 'clauses.py')
    if os.path.exists(p):
        assert shared_block(p) == _mine, (
            f"shared clause block has DRIFTED from {prev}. These clauses carry four "
            f"runs of accumulated fixes and must stay byte-identical; if a change is "
            f"genuinely needed, change it in every project or not at all.")

# ---- no real name may ever reach a prompt (docs/automation.md) ----
# Matched on WORD BOUNDARIES. A bare substring test is not usable: the song
# title "Golden" is a substring of the background colour GOLDEN YELLOW, which is
# legitimate, so the song is left off the list entirely rather than made to
# fight a colour name. Same for "Psycho", which no colour resembles but which is
# also just a song title, not a person - the list is people, companies and
# awards, the things a likeness or defamation problem can attach to.
BANNED = ['EJAE', 'Ejae', 'Kim Eun-jae', 'Eun-jae', 'Minjun', 'Minjoon',
          'Park Hae-wan', 'Hae-wan', 'Haewan', 'Claire Marie Lim', 'Claire Lim',
          'Bocelli', 'Andrea Bocelli', 'Megan Thee Stallion', 'David Guetta',
          'SM Entertainment', 'Berklee', 'Netflix', 'HUNTR', 'Rumi',
          'Grammy', 'Oscar', 'Academy Award', 'Golden Globe', 'Billboard',
          'Red Velvet', 'aespa', 'Le Sserafim', 'NMIXX', 'Twice', 'EXO',
          'SHINee', 'Super Junior', "Girls' Generation", 'Yuri',
          'BTS', 'BLACKPINK', 'FIFA', 'World Cup', 'Kpop All Day']
for n, b in S:
    for w in BANNED:
        assert not re.search(rf'\b{re.escape(w)}\b', b, re.I), \
            f"scene {n} contains banned name {w!r}"

# ---- audit 3: no scene may describe a figure as a child ----
# The previous run took a hard refusal ("I can't depict minors like that") and
# it is not the kind that fires inconsistently. The narration here says she was
# eleven and thirteen; those ages are carried by the voice track only.
# Scoped to the scene's OWN description, never the whole body: the shared
# SPARSE clause contains the phrase "a simple flat shape a child could copy",
# so matching the full body flags all 65 scenes. Same scoping the clash audit
# below uses, and for the same reason.
MINOR = re.compile(r'\b(child|children|kid|kids|boy|boys|girl|girls|'
                   r'eleven-year-old|thirteen-year-old|teenager|teenage|schoolchild|'
                   r'infant|toddler|minor|younger|shorter than any adult)\b', re.I)
_CS = re.compile(r'EVERY FIGURE IS BUILT|RESERVED COLOURS, do not break|'
                 r'This scene contains NO named cast|EVERY OBJECT IS DRAWN FLAT')
def _desc(b):
    m = _CS.search(b)
    return b[:m.start()] if m else b
minors = [(n, MINOR.search(_desc(b)).group(0)) for n, b in S if MINOR.search(_desc(b))]
if minors:
    print("!!! MINOR-DEPICTION RISK - these scenes describe a figure as a child:")
    for n, w in minors:
        print(f"  scene {n:>3}  {w!r}")
    print("  The age belongs in the narration, not the drawing. Use an adult figure.")
    sys.exit(1)

# ---- docs/prompting.md 20: figure on its own colour, caught before generating ----
CLASH = {'SCARLET RED'    : ['WARM TERRACOTTA', 'SOFT CORAL', 'BURNT ORANGE'],
         'DEEP INDIGO'    : ['DEEP NAVY BLUE', 'COOL SLATE BLUE'],
         'GRASS GREEN'    : ['MUTED OLIVE GREEN', 'DEEP TEAL'],
         'WARM OCHRE'     : ['GOLDEN YELLOW', 'WARM TERRACOTTA', 'SAND BEIGE'],
         'PEARL AQUA BLUE': ['DEEP TEAL', 'COOL SLATE BLUE']}

# ---- audit 1: the pale aqua absent-motif needs a light ground to read ----
ABSENT_LIGHT = {'WARM CREAM', 'PALE DUSTY ROSE', 'GOLDEN YELLOW', 'PALE STONE',
                'OATMEAL', 'SOFT BUTTER YELLOW'}

# Audit only the scene's OWN description, not the shared clauses: RES names every
# reserved colour by definition, so matching against the whole body flags all of them.
CLAUSE_START = re.compile(r'EVERY FIGURE IS BUILT|RESERVED COLOURS, do not break|'
                          r'This scene contains NO named cast|EVERY OBJECT IS DRAWN FLAT')
BG = re.compile(r'on (?:a|the same) ([A-Z][A-Z ]+?) background')
bad = []
for n, b in S:
    m = CLAUSE_START.search(b)
    desc = b[:m.start()] if m else b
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
    # the pale-aqua legibility rule
    if 'dotted broken PEARL AQUA BLUE' in desc and bg not in ABSENT_LIGHT:
        bad.append((n, 'ABSENT ON DARK BG', f'{bg} - pale aqua will render as white'))
if bad:
    print("!!! AUDIT FAILURES:")
    for n, k, d in bad:
        print(f"  scene {n:>3}  {k}  {d}")
    sys.exit(1)

# Must match the phrase gen/scenes.py actually writes for a people-free scene,
# and the NOTES wording below must match what bin/build_prompts.py's regex
# parses (r'Scenes ([\d,\sandb]+) have no people').
nopeople = [n for n, b in S if 'There are no figures anywhere in this scene' in b]
step = CH['step']
dur = CH['duration_s']

HEAD = f"""# Scene doc — The Fit Test

**Style:** [Style 3](../../styles/style-3.md) — full-colour storybook
**Scene mode:** **fixed-grid, {step:g}s** — see [docs/fixed-grid-mode.md](../../docs/fixed-grid-mode.md)
**Runtime:** {mmss(dur)} ({dur:.1f}s) · **{len(S)} frames** · one frame per {step:g}s window

---

## THIS DOC IS NOT CUT AT NARRATIVE POINTS

Every frame covers a fixed {step:g}-second window of narration. Frame N starts at
N × {step:g} seconds, with no exceptions, so the editor places frames by arithmetic
instead of by matching a picture to a moment. The last frame is longer
({W[-1]['dur']:.1f}s) because a final sliver shorter than 3s would flicker past; its
start time is still on the grid.

A frame therefore shows **the gist of its window**, not a specific beat, and a
window can open mid-sentence. That is expected and is not a defect.

**Every window has a frame, including the branded intro.** In cut-point mode the
intro and sign-off are the editor's and get no scenes. Here they are slotted
anyway, because a grid with holes in it cannot be addressed by arithmetic, which
is the only thing it is for. The editor discards what they don't need.

---

## THIS IS A SEQUEL AND THE COLOURS CARRY THAT

The cast colours are unchanged from **The Trainee Who Owed Half A Million
Dollars**. The closing section calls back to that video's trainee and coach by
name, and this video's subject is the same warm-ochre figure who closed it. A
viewer who saw the previous video reads the callback without being told. Do not
recolour the cast.

---

## NO REAL NAME APPEARS ANYWHERE IN THE SCENE BODIES

Every person is a role label plus a jacket colour. The subject, the academic and
the tenor are real named people; the trainee is a real person behind a
pseudonym. The generator asserts this before writing the doc — see
[docs/automation.md](../../docs/automation.md) on public-figure refusals, which
fire inconsistently and so cannot be cleared by one good run.

**No frame depicts a child.** The narration says she was eleven when she joined
and thirteen when she fainted; those ages are carried by the voice track only.
The generator asserts this too — a minor-depiction refusal is a hard content
policy, not an inconsistent one, and the previous run lost six scenes to it.

---

## CAST AND MOTIFS — the wording below is what every scene repeats verbatim

**RESERVED COLOURS.** These carry the argument and no other figure or piece of
scenery may use them:

| Role | Colour | Who it is |
|---|---|---|
| **The singer** | **warm ochre** | the subject; **the only FEMALE figure in the video**, with shoulder-length hair |
| **The company** | **scarlet red** | whoever does the judging — the same institutional role as the previous video's president |
| **The trainee** | **deep indigo** | the previous video's subject, in the closing callback only |
| **The coach** | **grass green** | the ordinary ending, in the closing callback only |
| **The debut that never came** | **pearl aqua blue** | NEVER a garment — dotted outlines, empty places and small lamps only |
| **The company's machinery** | **charcoal graphite grey** | paperwork, screens, calendars and trophies, never a jacket |

**THE FREE LIST IS CLOSED.** Unnamed figures wear only dusty lavender, warm
grey, warm cream, sand beige, oatmeal, pale stone or soft khaki. Every blue,
green, teal, red, orange, ochre and yellow is excluded on purpose: each would
collide with a cast colour at small size. Mustard is banned **by name** — it
read as the ochre cast colour on a previous run (docs/prompting.md 24).

**THE TWO WAVEFORMS ARE THE ARGUMENT.** Her voice is the **rough wave** — tall,
jagged, uneven. The house style is the **clean wave** — low, smooth, regular.
They are drawn as *the same kind of object*, one plain black line each, differing
only in shape, because the script spends ten minutes refusing to say either one
is better. Anything that drew one as equipment and the other as art would
smuggle in a verdict. The **broken wave** — the same jagged line snapped in half
with a gap — is what trying to become the clean one did to her.

**THE FIT TEST IS A SHAPE SORTER.** A beige panel with a round hole, a disc that
passes and a jagged star that cannot. Nothing about the shapes says which is
better. That is the point.

**PALE AQUA NEEDS A LIGHT GROUND.** Every scene using the dotted absent-outline
is on warm cream, pale dusty rose or golden yellow. On a mid or dark background
the pale aqua renders as near-white and vanishes — measured by pixel sampling on
the previous run, where four frames had to be rebacked (docs/prompting.md 28).
The generator now asserts this rather than trusting the author.

**Counts that are load-bearing** — the narration says "eight weeks" and "twelve
years" aloud. Neither is ever drawn as a countable group: keep any counted set at
or below six objects, because above that the model reliably miscounts bars and
ticks (docs/prompting.md 23), which would turn a cosmetic slip into a factual
error.

---

## NOTES

{"Scenes " + ", ".join(str(n) for n in nopeople) + " have no people." if nopeople else "Every frame contains at least one figure."}

---

## SCENES
"""

body = "\n".join(f"**{n}. ({TIMES[n]}) — `{STEMS[n]}.png`**\n{b}\n" for n, b in S)
if PARTIAL:
    sys.exit(0)
out = os.path.join(PROJ, '03-scenes.md')
open(out, 'w').write(HEAD + "\n" + body + "\n---\n")
print(f"wrote {len(S)}/{len(W)} scenes to 03-scenes.md"
      f"{'; people-free: ' + str(nopeople) if nopeople else ''}")
