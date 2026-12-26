#!/usr/bin/env python3
"""Audit the scene table, then write 03-scenes.md. Refuses to write on failure.

    python3 gen/gen_scenes.py            # audit + write
    python3 gen/gen_scenes.py --audit    # audit only

Modelled on exo-survived-everything/gen/gen_scenes.py. BUILT rows here are
(n, mode, body, words, bg, text).
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import clauses as C
import scenes as S

FAILS = []
WORDNUM = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7,
           "eight": 8, "nine": 9}


def ck(cond, msg):
    if not cond:
        FAILS.append(msg)
    return cond


# A. the scene table against the measured cut list -------------------------
chunks = json.load(open(os.path.join(PROJ, "03-chunks.json")))
beats = {p["n"]: p for p in chunks["phrases"]}
ck(chunks["mode"] == "phrase-driven", f"03-chunks.json mode={chunks['mode']!r}")
ck(sorted(chunks.get("branded", [])) == sorted(S.BRANDED),
   f"branded beats in 03-chunks.json {chunks.get('branded')} != scenes.BRANDED {S.BRANDED}")
want = sorted(n for n in beats if n not in S.BRANDED)
have = [row[0] for row in S.BUILT]
ck(have == want, f"scene numbers do not match the cut list: {len(have)} vs {len(want)}; "
   f"missing={sorted(set(want) - set(have))} extra={sorted(set(have) - set(want))}")
for n in S.BRANDED:
    ck(n in beats, f"branded beat {n} missing from the cut list")

# B. grounds / clash --------------------------------------------------------
for n, mode, body, words, bg, text in S.BUILT:
    drawn = S._colours_in(body)
    bad = [c for c in drawn if c in C.CLASH.get(bg, [])]
    ck(not bad, f"scene {n}: {bg} ground under {bad} - clash")
    ck(f"THE {bg.upper()} BACKGROUND IS EDGE-TO-EDGE" in text, f"scene {n}: full-bleed clause missing {bg}")
    ck(text.count("BACKGROUND IS EDGE-TO-EDGE") == 1, f"scene {n}: more than one full-bleed clause")
    ck(bg in C.GROUNDS, f"scene {n}: {bg} not a ground")
ck(len({row[4] for row in S.BUILT}) == len(C.GROUNDS), "the ground rotation has collapsed")

# C. guard matches content ---------------------------------------------------
for n, mode, body, words, bg, text in S.BUILT:
    cast = S._colours_in(body)
    has_people = bool(re.search(r"\bfigures?\b", body))
    if mode == 'res':
        ck(cast, f"scene {n}: res but no reserved colour")
        ck("RESERVED COLOURS, do not break these" in text, f"scene {n}: RES clause missing")
        for c in cast:
            ck(f"{c} belongs ONLY" in text, f"scene {n}: RES does not pin {c}")
    elif mode == 'nocast':
        ck(not cast, f"scene {n}: nocast but names {cast}")
        ck("contains NO named cast member" in text, f"scene {n}: NOCAST clause missing")
        ck(has_people, f"scene {n}: nocast but draws no figures")
    else:
        ck(not cast, f"scene {n}: noobj but names {cast}")
        ck(not has_people, f"scene {n}: noobj but body mentions figures")
        ck("no people in it at all" in text, f"scene {n}: noobj lead-in missing")
    guards = sum(k in text for k in ("RESERVED COLOURS, do not break these",
                                      "contains NO named cast member"))
    ck(guards == (0 if mode == 'noobj' else 1), f"scene {n}: {guards} cast guards")
    # reserved colour words may appear ONLY as a figure's jacket
    for c in C.RESERVED_NAMES:
        k = body.count(c)
        ck(k == body.count(f"{c} jacket"), f"scene {n}: {c} used on something other than a jacket")
        ck(k <= 1, f"scene {n}: {c} named {k} times in the body")

# D. word whitelist --------------------------------------------------------
for n, mode, body, words, bg, text in S.BUILT:
    if words:
        ck("The only word" in text and "no words anywhere" not in text, f"scene {n}: WORDS clause wrong")
        for w in words:
            ck(w in body or w in ("CHANGE IT", "KEEP IT", "LOW", "MAX") and w in body,
               f"scene {n}: pinned word {w!r} never placed on an object in the body")
            ck("LETTERS" not in body, f"scene {n}: unexpanded placeholder")
        ck("letters" in body or "numeral" in body, f"scene {n}: words pinned but no lettering described")
    else:
        ck("no words anywhere" in text and "The only word" not in text, f"scene {n}: NOWORDS clause wrong")
        ck("hand-lettered" not in body, f"scene {n}: lettering described but NOWORDS")
    ck(len(text) < 12000, f"scene {n}: prompt is {len(text)} chars")
    for m in re.finditer(r'exactly (\w+) (?:small )?figures?', body):
        ck(m.group(1).lower() in WORDNUM, f"scene {n}: count {m.group(1)} has no split rule")

# E. nothing byte-identical; real names never in a prompt ------------------
texts = [row[5] for row in S.BUILT]
ck(len(texts) == len(set(texts)), "two scene prompts are byte-identical")
bodies = [row[2] for row in S.BUILT]
ck(len(bodies) == len(set(bodies)), "two scene bodies are byte-identical")
for n, mode, body, words, bg, text in S.BUILT:
    stripped = text
    for w in (words or ()):
        stripped = stripped.replace(w, "")
    for name in S.REAL_NAMES:
        ck(name not in stripped, f"scene {n}: real name {name!r} reaches the prompt outside pinned text")

# F. cast beats, against the independently written table ------------------
for c in C.RESERVED_NAMES:
    got = sorted(row[0] for row in S.BUILT if c in row[2])
    ck(got == S.CAST_BEATS[c], f"{c} drawn in {got}, expected {S.CAST_BEATS[c]}")

# G. headcount, against the independently written table --------------------
ck(sorted(S.GROUP_SIZE) == sorted(S.PARTS), "GROUP_SIZE and PARTS cover different beats")
for n, size in S.GROUP_SIZE.items():
    ck(sum(S.PARTS[n]) == size, f"beat {n}: parts {S.PARTS[n]} do not sum to {size}")
    body = dict((row[0], row[2]) for row in S.BUILT)[n]
    found = sorted(WORDNUM[m.group(1).lower()] for m in
                   re.finditer(r'exactly (\w+) (?:more )?(?:small )?figures?', body)
                   if m.group(1).lower() in WORDNUM)
    ck(found == sorted(S.PARTS[n]), f"beat {n}: body counts {found}, expected {sorted(S.PARTS[n])}")
# era rule: nine before Woojin left (beats before the 2019 beat), eight after
ck(all(v == 9 for k, v in S.GROUP_SIZE.items() if 3 < k <= 18), "pre-2019 group beats must total nine")
ck(all(v in (7, 8) for k, v in S.GROUP_SIZE.items() if k > 18), "post-2019 group beats must be eight (seven once one enlists)")

# ---------------------------------------------------------------------------
PREAMBLE = ("Output ONLY the drawing itself, filling the entire 16:9 frame edge to edge on the "
            "background colour named below. No title, no header, no caption, no style block, no "
            "border, no gray panel, no document layout, no explanatory paragraphs.")


def mmss(t):
    return f"{int(t // 60)}:{int(t % 60):02d}"


def write():
    rt = chunks["runtime_s"]
    stems = {w["n"]: w["stem"] for w in chunks["windows"]}
    out = [
        "# Scene doc — Stray Kids Were Called Noise. They Kept Making It Anyway. (KP-111)",
        "",
        "**Style:** Style 3 — full-colour storybook, colourful pale grounds, readable text on "
        "about half the frames.",
        "**Scene mode:** cut on the audio — one frame per content beat, measured timestamps.",
        f"**Runtime:** {rt:.2f}s ({mmss(rt)}) · **{len(S.BUILT)} frames**",
        "",
        "Generated by `gen/gen_scenes.py`, which refuses to build if any audit fails. Do not "
        "hand-edit; edit `gen/scenes.py`.",
        "",
        "---",
        "",
        "## Two spans have no frame, on purpose",
        "",
        "| beat | start | what it is |",
        "|---|---|---|",
    ]
    for n in S.BRANDED:
        what = "channel intro" if n == S.BRANDED[0] else "like/subscribe sign-off"
        out.append(f"| {n} | {mmss(beats[n]['start'])} | {what} |")
    out += [
        "",
        "Both stay in the cut list so later timestamps stay true; the preceding frame's hold "
        "runs through the gap.",
        "",
        "## The cast",
        "",
        "| colour | who | frames |",
        "|---|---|---|",
    ]
    for c, who in C.RESERVED:
        out.append(f"| {c} | {who} | {', '.join(map(str, S.CAST_BEATS[c]))} |")
    out += [
        "",
        "DEEP INDIGO = Bang Chan, SCARLET RED = Changbin, GRASS GREEN = Han (3RACHA, the "
        "group's in-house producers). No real name reaches a prompt.",
        "",
        "## Headcount",
        "",
        "| beat | expected | split |",
        "|---|---|---|",
    ]
    for n in sorted(S.GROUP_SIZE):
        out.append(f"| {n} | {S.GROUP_SIZE[n]} | {' + '.join(map(str, S.PARTS[n]))} |")
    out += [
        "",
        "Nine at debut (2018); eight after Woojin left (2019); seven present once Lee Know "
        "enlists (2027).",
        "",
        "## Backgrounds",
        "",
        "Six grounds on rotation: " + ", ".join(C.GROUNDS) + ".",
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
    order = sorted(beats)
    for n, mode, body, words, bg, text in S.BUILT:
        b = beats[n]
        later = [k for k in order if k > n]
        end = beats[later[0]]["start"] if later else rt
        out += [
            f"**{n}. ({mmss(b['start'])})** · `{stems[n]}.png` · hold {end - b['start']:.1f}s",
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
