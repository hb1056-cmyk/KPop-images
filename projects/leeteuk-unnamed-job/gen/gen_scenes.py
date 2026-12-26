# -*- coding: utf-8 -*-
import sys, re
sys.path.insert(0, sys.path[0] or '.')
import scenes_a, scenes_b, scenes_c
S = scenes_a.S + scenes_b.S + scenes_c.S

# sanity
assert [n for n,_,_ in S] == list(range(1, len(S)+1)), "scene numbers not contiguous"
def secs(t):
    m, s = t.split(':'); return int(m)*60 + int(s)
times = [secs(t) for _,t,_ in S]
assert all(b > a for a, b in zip(times, times[1:])), "timestamps not strictly increasing"
assert all(re.fullmatch(r'\d+:\d\d', t) for _,t,_ in S), "bad timestamp format"

nopeople = [n for n,_,b in S if 'no people in it at all' in b]

# real names must never reach a prompt
BANNED = ['Leeteuk','Hangeng','Kangin','Kibum','Sungmin','Super Junior','SM Entertainment','Han Geng']
for n,_,b in S:
    for w in BANNED:
        assert w.lower() not in b.lower(), f"scene {n} contains real name {w!r}"

HEAD = f"""# Scene doc — Super Junior Survived Two Exits. One Person Absorbed Both.

**Style:** [Style 3](../../styles/style-3.md) — full-colour storybook
**Palette:** Full warm picture-book range. Reserved, one colour per role: **the leader** deep **indigo**; **the one who sued** **grass green**; **the one who drove** **scarlet red**; **the one who went quiet** **warm ochre**; **the one who never left** **plum**; **the company** **charcoal graphite grey**.
**Runtime:** 11:40.6 (700.6s) · **{len(S)} scenes** · average hold 7.2s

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

## THE TWO BRANDED SPANS HAVE NO SCENES

| Span | Narration |
|---|---|
| **1:11.17 – 1:18.81** | "Welcome to Kpop All Day, where we go beyond what happened…" |
| **11:33.67 – end** | "Thanks for watching Kpop All Day. If this gave you a new way…" |

Scene 10 (1:02) holds through the intro span and cuts at 1:18.81 to scene 11.
Scene 95 (11:23) is the last frame and holds to 11:33.67.

---

## CAST AND MOTIFS — the wording below is what every scene repeats verbatim

**RESERVED COLOURS.** These carry the argument and no other figure or piece of
scenery may use them:

| Role | Colour | Notes |
|---|---|---|
| **The leader** | **deep indigo** | the only indigo figure in the video |
| **The one who sued** | **grass green** | the only grass green figure |
| **The one who drove** | **scarlet red** | the only scarlet red figure |
| **The one who went quiet** | **warm ochre** | the only warm ochre figure |
| **The one who never left** | **plum** | the only plum figure |
| **The company** | **charcoal graphite grey** | buildings, paperwork and notices only, never a jacket |

**THE ROW — the spine of the whole video.** A single horizontal row of small
figures standing shoulder to shoulder facing the viewer, evenly spaced, all
exactly the same height, on one straight horizontal black ground line running the
full width of the frame. The row's *count* is what carries the argument, so every
scene that uses it states the number twice. Thirteen at the start, nine at the
end.

**THE GAP.** A clean empty space exactly one figure wide where a figure used to
stand — completely empty, not a shadow and not an outline. A gap is a departure
that happened. A **dotted figure** — thin dotted broken black outlines, no colour
fill — is a member who is neither present nor gone.

**THE GREY SLAB.** One large plain charcoal graphite grey rectangle hanging over
somebody's head. It is the thing being absorbed. When the leader carries it, it
rests on his two raised sleeved arms and on nobody else's.

**THE CRACK.** A jagged black line from the top edge to the bottom edge with
sharp angular turns and no curves. Three cracks in scene 7 (the three fractures
of one year); the same three return in scene 94.

**Counts that are load-bearing** — the narration says these numbers aloud, so a
miscount is a factual error rather than a cosmetic one: **thirteen** (scenes 1,
2, 13, 91), **twenty** ticks (1, 9), **twenty-one** ticks (24), **eight** ticks
(34), **eleven** dots (37), **eighteen** ticks (75), **twelve / thirteen / nine**
(78), **nine** (9, 77, 79, 91, 95), **three** cracks (7, 94), **two** cracks
(31, 40).

---

## NOTES

Scenes {", ".join(str(n) for n in nopeople[:-1])} and {nopeople[-1]} have no people in them.

---

## SCENES
"""

body = "\n".join(f"**{n}. ({t})**\n{b}\n" for n, t, b in S)
open('projects/leeteuk-unnamed-job/03-scenes.md', 'w').write(HEAD + "\n" + body + "\n---\n")
print(f"wrote {len(S)} scenes; {len(nopeople)} people-free: {nopeople}")
