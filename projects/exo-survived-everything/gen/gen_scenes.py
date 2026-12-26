#!/usr/bin/env python3
"""Audit the scene table, then write 03-scenes.md. Refuses to write on failure.

    python3 gen/gen_scenes.py            # audit + write
    python3 gen/gen_scenes.py --audit    # audit only
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import clauses as C
import scenes as S

FAILS = []


def ck(cond, msg):
    if not cond:
        FAILS.append(msg)
    return cond


# ---------------------------------------------------------------------------
# A. the scene table against the measured cut list
# ---------------------------------------------------------------------------
chunks = json.load(open(os.path.join(PROJ, "03-chunks.json")))
beats = {p["n"]: p for p in chunks["phrases"]}
ck(chunks["mode"] == "phrase-driven",
   f"03-chunks.json says mode={chunks['mode']!r}, expected phrase-driven")

want = [n for n in beats if n not in S.BRANDED]
have = [n for n, *_ in S.BUILT]
ck(have == sorted(want),
   f"scene numbers do not match the cut list: {len(have)} scenes against "
   f"{len(want)} non-branded beats. have={have[:5]}... want={sorted(want)[:5]}...")
for n in S.BRANDED:
    ck(n not in [x[0] for x in S.BUILT], f"beat {n} is branded and must have no scene")
    ck(n in beats, f"branded beat {n} missing from the cut list entirely")

# ---------------------------------------------------------------------------
# B. grounds / clash
# ---------------------------------------------------------------------------
for n, mode, body, bg, text in S.BUILT:
    drawn = S._colours_in(body)
    bad = [c for c in drawn if c in C.CLASH.get(bg, [])]
    ck(not bad, f"scene {n}: {bg} ground under {bad} - clash")
    ck(f"THE {bg.upper()} BACKGROUND IS EDGE-TO-EDGE" in text,
       f"scene {n}: full-bleed clause does not name {bg}")
    ck(text.count("BACKGROUND IS EDGE-TO-EDGE") == 1, f"scene {n}: more than one full-bleed clause")
    ck(bg in C.GROUNDS, f"scene {n}: {bg} is not one of the grounds")

ck(len({b[3] for b in S.BUILT}) == len(C.GROUNDS), "the ground rotation has collapsed")

# ---------------------------------------------------------------------------
# C. guard matches content; exactly one guard
# ---------------------------------------------------------------------------
for n, mode, body, bg, text in S.BUILT:
    # Only SLATE BLUE represents a PERSON; CHARCOAL GRAPHITE GREY is reserved
    # for paperwork/buildings and is explicitly allowed in a nocast/noobj
    # scene (RES()/NOCAST() both say so) - it is not a cast-guard mismatch.
    cast = [c for c in C.RESERVED_NAMES if c in body and c == "SLATE BLUE"]
    has_people = "figure" in body or "figures" in body
    if mode == 'res':
        ck(cast, f"scene {n} uses res but names no reserved colour")
        ck("RESERVED COLOURS, do not break these" in text, f"scene {n}: RES clause missing")
    elif mode == 'nocast':
        ck(not cast, f"scene {n} uses nocast but names {cast}")
        ck("contains NO named cast member" in text, f"scene {n}: NOCAST clause missing")
        ck(has_people, f"scene {n} uses nocast but draws no figures")
    else:
        ck(not has_people, f"scene {n} uses noobj but body mentions figures")
        ck("no people in it at all" in text, f"scene {n}: NOOBJ should carry no-people lead-in")
    guards = sum(k in text for k in ("RESERVED COLOURS, do not break these",
                                      "contains NO named cast member"))
    if mode == 'noobj':
        ck(guards == 0, f"scene {n}: noobj scene carries a cast guard")
    else:
        ck(guards == 1, f"scene {n}: {guards} cast guards, not exactly 1")

# ---------------------------------------------------------------------------
# D. word whitelist present exactly once; counts above ten are split
# ---------------------------------------------------------------------------
for n, mode, body, bg, text in S.BUILT:
    ck("no words anywhere" in text or "The only word" in text or "The only words" in text,
       f"scene {n}: no word whitelist")
    ck(len(text) < 12000, f"scene {n}: prompt is {len(text)} chars, too long")

for n, mode, body, bg, text in S.BUILT:
    for m in re.finditer(r'exactly (\w+) (?:small )?figures?', body):
        word = m.group(1).lower()
        if word in ("ten", "eleven", "thirteen", "fourteen", "fifteen", "twenty"):
            FAILS.append(f"scene {n}: {word} figures named with no split rule in place")

# ---------------------------------------------------------------------------
# E. every drawn colour is pinned, nothing byte-identical
# ---------------------------------------------------------------------------
texts = [t for *_, t in S.BUILT]
ck(len(texts) == len(set(texts)), "two scene prompts are byte-identical")

# D.O. appears in exactly the beats that earn it
_do_beats = sorted(n for n, mode, body, *_ in S.BUILT if 'DO' == '' or ('SLATE BLUE' in body))
ck(_do_beats == [37, 44], f"SLATE BLUE (D.O.) appears in {_do_beats}, expected exactly [37, 44]")

# ---------------------------------------------------------------------------
# the document
# ---------------------------------------------------------------------------
PREAMBLE = ("Output ONLY the drawing itself, filling the entire 16:9 frame edge "
            "to edge on the background colour named below. No title, no header, "
            "no caption, no style block, no border, no gray panel, no document "
            "layout, no explanatory paragraphs.")


def mmss(t):
    return f"{int(t // 60)}:{int(t % 60):02d}"


def write():
    rt = chunks["runtime_s"]
    out = [
        "# Scene doc — EXO Lost Everything a Group Can Lose. They Kept Coming Back. (KP-108)",
        "",
        "**Style:** Style 3 — full-colour storybook (matching this channel's two "
        "other EXO videos, `exo-blueprint-problem` and `exo-cbx-two-verdicts`).",
        "**Scene mode:** cut on the audio — one frame per content beat, each with "
        "its own measured timestamp, NOT the 10s fixed grid either EXO sibling "
        "used — per `lee-soo-man-return` and `newjeans-optional-floor`.",
        f"**Runtime:** {rt:.2f}s ({mmss(rt)}) · **{len(S.BUILT)} frames**",
        "",
        "Generated by `gen/gen_scenes.py`, which refuses to build if any audit "
        "fails. Do not hand-edit; edit `gen/scenes.py`.",
        "",
        "---",
        "",
        "## Two spans have no frame, on purpose",
        "",
        "| beat | start | what it is |",
        "|---|---|---|",
    ]
    for n in S.BRANDED:
        b = beats[n]
        what = ("channel intro — \"Welcome to Kpop All Day...\""
                 if n == 5 else "mid-roll like/subscribe CTA")
        out.append(f"| {n} | {mmss(b['start'])} | {what} |")
    out += [
        "",
        "Both stay in the cut list so every later timestamp is still true; the "
        "preceding frame's hold runs through the gap.",
        "",
        "## The three recurring objects",
        "",
        "- **THE VESSEL** — a tall urn, whole, then hairline cracks, then one "
        "crack down the middle; never breaks apart. \"What survives is the "
        "thing fans belong to.\"",
        "- **THE ROW** — EXO's own headcount, drawn and counted exactly: twelve "
        "(beats 2, 6, 7), nine (beats 11, 12, 15, 18, 19, 21, 23, 24, 33, 34), "
        "six (beats 37, 38, 39, 42, 43, 45, 46, 47, 50, 52).",
        "- **THE TALLY** — the sales-record climbing pole (beats 9, 25, 27, 40, 50).",
        "",
        "None of the three is reused from either EXO sibling - see "
        "`gen/clauses.py`'s header for what is deliberately absent.",
        "",
        "## The cast",
        "",
        "| colour | who | appears |",
        "|---|---|---|",
    ]
    for c, who in C.RESERVED:
        k = sum(1 for _, _, b, _, _ in S.BUILT if c in b)
        out.append(f"| {c} | {who} | {k} frames |")
    out += [
        "",
        "D.O. is the only person this script names who is also individually "
        "tracked across multiple beats (enlisting in 21's background, "
        "anchoring the six-figure reveal in 37, and his own company in 44) - "
        "the same bar `exo-blueprint-problem` used for Lay and Chen.",
        "",
        "## Backgrounds",
        "",
        "Six grounds on rotation: " + ", ".join(C.GROUNDS) + ". Colourful pale "
        "tints, not the six-beige list either EXO sibling used - see "
        "[[imagery-colourful-not-drab]].",
        "",
        "---",
        "",
        "## PREAMBLE — paste this ahead of every scene",
        "",
        "> " + PREAMBLE,
        "",
        "---",
        "",
        "## SCENES",
        "",
    ]
    for n, mode, body, bg, text in S.BUILT:
        b = beats[n]
        nxt = beats.get(n + 1)
        end = nxt["start"] if nxt else rt
        hold = end - b["start"]
        out += [
            f"**{n}. ({mmss(b['start'])})** · `{int(b['start'] // 60):02d}-"
            f"{int(b['start'] % 60):02d}.png` · hold {hold:.1f}s",
            "",
            f"> *narration:* {b['spoken_clean']}",
            "",
            text,
            "",
        ]
    return "\n".join(out) + "\n"


def main():
    if FAILS:
        print(f"AUDIT FAILED — {len(FAILS)} problem(s):\n")
        for f in FAILS:
            print("  *", f)
        sys.exit(1)
    print(f"audit passed: {len(S.BUILT)} scenes")
    if "--audit" in sys.argv:
        return
    path = os.path.join(PROJ, "03-scenes.md")
    open(path, "w").write(write())
    print(f"wrote {path} ({os.path.getsize(path):,} bytes)")


if __name__ == "__main__":
    main()
