# -*- coding: utf-8 -*-
import sys, re, os
sys.path.insert(0, sys.path[0] or '.')
import scenes_a, scenes_b, scenes_c
S = scenes_a.S + scenes_b.S + scenes_c.S

# ---- structural sanity ----
assert [n for n,_,_ in S] == list(range(1, len(S)+1)), "scene numbers not contiguous"
def secs(t):
    m, s = t.split(':'); return int(m)*60 + int(s)
times = [secs(t) for _,t,_ in S]
assert all(b > a for a, b in zip(times, times[1:])), "timestamps not strictly increasing"
assert all(re.fullmatch(r'\d+:\d\d', t) for _,t,_ in S), "bad timestamp format"

# ---- no real name may ever reach a prompt (docs/automation.md) ----
BANNED = ['Jonghyun','Onew','Ohnyu','Taemin','Taeminn','Minho','SHINee','Shinee',
          'SM Entertainment','Kibum','Key ','Radio Star','Yoo Quiz']
for n,_,b in S:
    for w in BANNED:
        assert w.lower() not in b.lower(), f"scene {n} contains banned name {w!r}"

# ---- docs/prompting.md 20: figure on its own colour, caught before generating ----
CLASH = {'SCARLET RED'    : ['WARM TERRACOTTA','SOFT CORAL','BURNT ORANGE'],
         'DEEP INDIGO'    : ['DEEP NAVY BLUE','COOL SLATE BLUE'],
         'GRASS GREEN'    : ['MUTED OLIVE GREEN','DEEP TEAL'],
         'WARM OCHRE'     : ['GOLDEN YELLOW','WARM TERRACOTTA'],
         'PEARL AQUA BLUE': ['DEEP TEAL','COOL SLATE BLUE']}
bad = []
# Audit only the scene's OWN description, not the shared clauses: RES names every
# reserved colour by definition, so matching against the whole body flags all 98.
CLAUSE_START = re.compile(r'EVERY FIGURE IS BUILT|RESERVED COLOURS, do not break|'
                          r'This scene contains NO named cast|EVERY OBJECT IS DRAWN FLAT')
BG = re.compile(r'on (?:a|the same) ([A-Z][A-Z ]+?) background')
for n,t,b in S:
    m = CLAUSE_START.search(b)
    desc = b[:m.start()] if m else b
    mb = BG.search(desc)
    if not mb:
        bad.append((n, 'NO BACKGROUND DECLARED', '')); continue
    bg = mb.group(1).strip()
    # the full-bleed clause must name the same colour as the stated background
    fbm = re.search(r'THE ([A-Z][A-Z ]+?) BACKGROUND IS EDGE-TO-EDGE', b)
    if not fbm or fbm.group(1).strip() != bg:
        bad.append((n, 'FULL-BLEED MISMATCH', f'{bg} vs {fbm.group(1) if fbm else None}'))
    for cast, clashes in CLASH.items():
        if cast in desc and bg in clashes:
            bad.append((n, 'CLASH', f'{cast} on {bg}'))
if bad:
    print("!!! AUDIT FAILURES:")
    for n,k,d in bad: print(f"  scene {n:>3}  {k}  {d}")
    sys.exit(1)

nopeople = [n for n,_,b in S if 'no people in it at all' in b]

HEAD = f"""# Scene doc — SHINee Didn't Decide To Keep Going Once. They've Decided It Every Year Since.

**Style:** [Style 3](../../styles/style-3.md) — full-colour storybook
**Palette:** Full warm picture-book range. Reserved, one colour per role: **the one who speaks** **scarlet red**; **the leader** **deep indigo**; **the one who visits** **grass green**; **the youngest** **warm ochre**; **the mother** **warm grey, and the only female figure**; **the absent fifth** **pearl aqua blue**, which is never a garment; **the industry** **charcoal graphite grey**.
**Runtime:** 11:56.2 (716.2s) · **{len(S)} scenes** · average hold 6.9s

Numbering runs 1–{len(S)} with no inserted frames. Filenames are `NN_m-ss.png`.

Paste the anti-document preamble and the STYLE BLOCK ahead of every scene.

**There is no `cast.json` for this project, deliberately.** Every motif is written
out in full in every scene that uses it. The repetition is what holds the style;
a shorthand the builder expands is what lets it drift.

**No real name appears anywhere in the scene bodies.** Every person is a role
label plus a jacket colour, and the generator asserts this before writing the
doc — see [docs/automation.md](../../docs/automation.md) on public-figure
refusals, which fire inconsistently and so cannot be caught by a clean opening run.

---

## THE ONE RULE THIS DOC IS BUILT AROUND

**The fifth member is never drawn as a person.** Not once, in any frame. He is
always the same thing: an upright figure-shaped outline in thin dotted broken
**pearl aqua blue** lines with no fill, no face and no hair — a place, not a
portrait — or else a clean empty gap with a soft pearl aqua oval of light resting
in it. The video's argument is that four people kept a space open rather than
closing it, so the drawing must keep it open too. A frame that fills that space
with a solid figure inverts the thesis and is a reroll, not a cosmetic defect.

---

## THE TWO BRANDED SPANS HAVE NO SCENES

| Span | Narration |
|---|---|
| **1:29.24 – 1:36.85** | "Welcome to Kpop All Day, where we go beyond what happened…" |
| **11:48.48 – end** | "Thanks for watching Kpop All Day. If this gave you a new way…" |

Scene 12 (1:21) holds through the intro span and cuts at 1:36.85 to scene 13.
Scene 98 (11:42) is the last frame and holds to 11:48.48.

---

## CAST AND MOTIFS — the wording below is what every scene repeats verbatim

**RESERVED COLOURS.** These carry the argument and no other figure or piece of
scenery may use them:

| Role | Colour | Notes |
|---|---|---|
| **The one who speaks** | **scarlet red** | the only scarlet red figure in the video |
| **The leader** | **deep indigo** | the only deep indigo figure |
| **The one who visits** | **grass green** | the only grass green figure |
| **The youngest** | **warm ochre** | the only warm ochre figure |
| **The mother** | **warm grey** | identified by being the only FEMALE figure in the video, with shoulder-length hair — warm grey is a free colour, the female marker is the signal |
| **The absent fifth** | **pearl aqua blue** | NEVER a garment — dotted outlines, empty places and small lamps only |
| **The industry** | **charcoal graphite grey** | broadcast gear, paperwork, calendars and notices, never a jacket |

**THE FREE LIST IS DELIBERATELY WARM AND NEUTRAL.** Unnamed figures wear only
mustard yellow, warm grey, warm cream, sand beige, oatmeal, pale stone or soft
khaki. Every blue, green, teal, red, orange and ochre is
excluded on purpose: each one would collide with a cast colour at small size.
The backgrounds carry the colour range instead.

**THE ROW — the spine of the video.** A single horizontal row of figures standing
shoulder to shoulder facing the viewer, evenly spaced, all the same height, on
one straight horizontal black ground line running the full width of the frame.
Five positions, four of them solid. The count is the argument.

**THE ABSENCE.** A dotted pearl aqua outline (scenes 7, 54, 57, 87, 88, 89, 90,
91, 98) or a clean gap with a pearl aqua oval of light in it (3, 53, 73, 85, 95).
Scene 7 and scene 90 are the same picture eleven minutes apart, and scene 98
closes the row up so that nothing is missing but the middle is still open.

**THE LETTER.** A warm cream sheet covered in wavy black handwriting lines —
always warm cream, never grey. The grey ruled sheet is the industry's paper and
means something else.

**THE SIX-TICK LINE.** Scenes 94, 95 and 96 are one picture drawn three times,
each adding objects to the same six ticks. They must be generated back to back,
in order, so the reference does not degrade (docs/prompting.md 8).

**Counts that are load-bearing** — the narration says these numbers aloud, so a
miscount is a factual error rather than a cosmetic one: **five** positions
(3, 7, 90, 98), **four** figures (1, 8, 21, 22, 23, 24, 25, 28, 36, 43, 52, 53,
71, 78, 79, 84, 89), **six** question marks (33, 34), **six** words (38),
**sixteen** ticks (59), **seven** ticks (81), **six** ticks (66, 70, 94, 95, 96),
**three** weeks (14), **eight** ticks (11).

---

## NOTES

Scenes {", ".join(str(n) for n in nopeople[:-1])} and {nopeople[-1]} have no people in them.

---

## SCENES
"""

body = "\n".join(f"**{n}. ({t})**\n{b}\n" for n, t, b in S)
out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '03-scenes.md')
open(out, 'w').write(HEAD + "\n" + body + "\n---\n")
print(f"wrote {len(S)} scenes; {len(nopeople)} people-free: {nopeople}")
