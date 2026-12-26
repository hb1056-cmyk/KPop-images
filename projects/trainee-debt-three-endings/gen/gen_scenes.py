# -*- coding: utf-8 -*-
"""Assemble 03-scenes.md for fixed-grid mode. See docs/fixed-grid-mode.md.

Differs from the cut-point generator in one way that matters: timestamps are
NOT authored. They are read from 03-chunks.json, so a scene cannot carry a
wrong time and the "strictly increasing" audit is replaced by an exact match
against the grid. Everything else - the banned-name assert, the colour-clash
audit, the full-bleed match - is carried over unchanged.
"""
import sys, re, os, json

sys.path.insert(0, sys.path[0] or '.')
import scenes
S = scenes.S

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(HERE)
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

# ---- no real name may ever reach a prompt (docs/automation.md) ----
# Minjun is a pseudonym for a real person; the other two are real named people.
# Matched on WORD BOUNDARIES. A bare substring test is not usable here: the
# song title "Golden" is a substring of the background colour GOLDEN YELLOW,
# which is legitimate, so the song is left off the list entirely rather than
# made to fight a colour name. Everything on the list is a person, company or
# award that cannot appear in a prompt.
BANNED = ['Minjun', 'Minjoon', 'Park Hae-wan', 'Hae-wan', 'Haewan', 'EJAE', 'Ejae',
          'SM Entertainment', 'TVXQ', 'Jonghyun', 'HUNTR', 'Grammy',
          'BTS', 'BLACKPINK', 'Kpop All Day']
for n, b in S:
    for w in BANNED:
        assert not re.search(rf'\b{re.escape(w)}\b', b, re.I), \
            f"scene {n} contains banned name {w!r}"

# ---- docs/prompting.md 20: figure on its own colour, caught before generating ----
CLASH = {'SCARLET RED'    : ['WARM TERRACOTTA', 'SOFT CORAL', 'BURNT ORANGE'],
         'DEEP INDIGO'    : ['DEEP NAVY BLUE', 'COOL SLATE BLUE'],
         'GRASS GREEN'    : ['MUTED OLIVE GREEN', 'DEEP TEAL'],
         'WARM OCHRE'     : ['GOLDEN YELLOW', 'WARM TERRACOTTA'],
         'PEARL AQUA BLUE': ['DEEP TEAL', 'COOL SLATE BLUE']}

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
if bad:
    print("!!! AUDIT FAILURES:")
    for n, k, d in bad:
        print(f"  scene {n:>3}  {k}  {d}")
    sys.exit(1)

# Must match the phrase gen/scenes.py actually writes for a people-free
# scene, and the NOTES wording below must match what bin/build_prompts.py's
# regex parses (r'Scenes ([\d,\sandb]+) have no people') - it was originally
# 'no people in it at all' / 'Frames ... have no people in them', copied from
# the cut-point project without checking either string against this project's
# actual wording, so it silently found ZERO people-free scenes out of the 19
# that exist and NOPEOPLE3's anti-infographic clause would never have reached
# any of them. Caught by cross-checking gen/scenes.py by hand before send.
nopeople = [n for n, b in S if 'There are no figures anywhere in this scene' in b]
step = CH['step']
dur = CH['duration_s']

HEAD = f"""# Scene doc — The Trainee Who Owed Half A Million Dollars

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

## NO REAL NAME APPEARS ANYWHERE IN THE SCENE BODIES

Every person is a role label plus a jacket colour. The subject of the story is a
real person behind a pseudonym, and two of the three people in the closing
section are real named individuals. The generator asserts this before writing
the doc — see [docs/automation.md](../../docs/automation.md) on public-figure
refusals, which fire inconsistently and so cannot be cleared by one good run.

---

## CAST AND MOTIFS — the wording below is what every scene repeats verbatim

**RESERVED COLOURS.** These carry the argument and no other figure or piece of
scenery may use them:

| Role | Colour | Who it is |
|---|---|---|
| **The trainee** | **deep indigo** | the figure the video follows; a shorter version of him is the sixteen-year-old |
| **The president** | **scarlet red** | the older man who does the promising and the billing |
| **The coach** | **grass green** | the ordinary ending — the one who left and is fine |
| **The writer** | **warm ochre** | the third ending; **the only FEMALE figure in the video**, with shoulder-length hair |
| **The debut that never came** | **pearl aqua blue** | NEVER a garment — dotted outlines, empty places and small lamps only |
| **The company** | **charcoal graphite grey** | paperwork, coins, calendars and notices, never a jacket |

**THE FREE LIST IS CLOSED.** Unnamed figures wear only dusty lavender, warm
grey, warm cream, sand beige, oatmeal, pale stone or soft khaki. Every blue,
green, teal, red, orange, ochre and yellow is excluded on purpose: each would
collide with a cast colour at small size. Mustard is banned **by name** — it
read as the ochre cast colour on a previous run (docs/prompting.md 24). The
backgrounds carry the colour range instead.

**THE TWO PAPERS ARE DIFFERENT OBJECTS AND MEAN DIFFERENT THINGS.** The
handwritten contract is **warm cream** covered in wavy squiggles; the company's
paperwork is **charcoal graphite grey** with ruled lines. The story turns on the
contract having been handwritten, so this distinction is load-bearing rather
than decorative. Neither may carry readable text, and **Lorem ipsum is banned by
name** — it leaked onto three frames on a previous run.

**Counts that are load-bearing** — the narration says these numbers aloud, so a
miscount is a factual error, not a cosmetic one. Keep any counted group at or
below six objects: above that the model reliably miscounts ticks and bars
(docs/prompting.md 23).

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
