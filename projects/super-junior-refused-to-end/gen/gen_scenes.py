#!/usr/bin/env python3
"""Audit the scene table, then write 03-scenes.md. Refuses to write on failure.

    python3 -I gen/gen_scenes.py            # audit + write
    python3 -I gen/gen_scenes.py --audit    # audit only

Expected values below (cast beats, counts) are written out here by hand, NOT
read back from scenes.py - an audit that reads its own table proves nothing
([[audit-cannot-read-its-own-table]]).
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


# ---- independently stated expectations -------------------------------------
WANT_CAST = {
    "DEEP MAGENTA": [26, 32, 33, 51],          # Heechul
    "MUTED TEAL":   [22, 23, 45, 47, 49, 51],  # Kyuhyun
}
# beat -> (count word, noun) that must appear as "exactly <WORD>" in the body
WANT_COUNTS = {
    7: ("NINE", "figures"), 15: ("TWELVE", "figures"), 23: ("THIRTEEN", "figures"),
    41: ("THIRTEEN", "hooks"), 44: ("SIX", "contract"), 45: ("THREE", "figures"),
    47: ("THREE", "figures"), 49: ("THREE", "figures"), 51: ("NINE", "figures"),
    57: ("NINE", "figures"),
}
WANT_BRANDED = (11, 58)
MOTIF_CAP = 6

# ---------------------------------------------------------------------------
# A. the scene table against the measured cut list
# ---------------------------------------------------------------------------
chunks = json.load(open(os.path.join(PROJ, "03-chunks.json")))
beats = {p["n"]: p for p in chunks["phrases"]}
stems = {w["n"]: w["stem"] for w in chunks["windows"]}
ck(chunks["mode"] == "phrase-driven", f"03-chunks.json mode={chunks['mode']!r}")
ck(tuple(S.BRANDED) == WANT_BRANDED, f"BRANDED={S.BRANDED}, expected {WANT_BRANDED}")
ck(tuple(chunks["branded"]) == WANT_BRANDED, f"03-chunks.json branded={chunks['branded']}")

want = sorted(n for n in beats if n not in WANT_BRANDED)
have = [b[0] for b in S.BUILT]
ck(have == want, f"scene numbers do not match the cut list: {len(have)} vs {len(want)}")
ck(sorted(stems) == want, "03-chunks.json windows do not match the non-branded beats")
ck(len(set(stems.values())) == len(stems), "duplicate frame stems")

# ---------------------------------------------------------------------------
# B. grounds / clash / full bleed
# ---------------------------------------------------------------------------
for n, mode, cast, body, words, bg, text in S.BUILT:
    drawn = S._colours_in(body)
    bad = [c for c in drawn if c in [x.upper() for x in C.CLASH.get(bg, [])]]
    ck(not bad, f"scene {n}: {bg} ground under {bad} - clash")
    ck(bg in C.GROUNDS, f"scene {n}: {bg} is not one of the grounds")
    ck(f"THE {bg.upper()} BACKGROUND IS EDGE-TO-EDGE" in text, f"scene {n}: FB does not name {bg}")
    ck(text.count("BACKGROUND IS EDGE-TO-EDGE") == 1, f"scene {n}: more than one FB clause")
    ck(f"on a {bg.upper()} background" in text or f"on an {bg.upper()} background" in text,
       f"scene {n}: lead does not name {bg}")
ck(len({b[5] for b in S.BUILT}) == len(C.GROUNDS), "the ground rotation has collapsed")

# no grey/drab words outside the reserved charcoal objects
for n, mode, cast, body, words, bg, text in S.BUILT:
    low = body.lower().replace("charcoal graphite grey", "")
    ck(not re.search(r"\b(grey|gray|beige|taupe)\b", low), f"scene {n}: unpinned grey/beige in body")

# ---------------------------------------------------------------------------
# C. guard matches content; cast colour beats match the hand table
# ---------------------------------------------------------------------------
for n, mode, cast, body, words, bg, text in S.BUILT:
    jackets = [c for c in C.CAST_COLOURS if f"{c} jacket" in body]
    has_people = bool(re.search(r"\bfigures?\b", body))
    ck(sorted(jackets) == sorted(cast), f"scene {n}: cast tuple {cast} but body jackets {jackets}")
    for c in C.CAST_COLOURS:
        ck(body.count(c) <= 1, f"scene {n}: {c} named {body.count(c)} times")
        if c not in cast:
            ck(c not in body, f"scene {n}: {c} drawn but not in the cast tuple")
    if mode == "res":
        ck(cast, f"scene {n}: res with no cast")
        ck("RESERVED COLOURS, do not break these" in text, f"scene {n}: RES clause missing")
        ck(C.FIG[:40] in text, f"scene {n}: FIG missing")
    elif mode == "nocast":
        ck(not cast and has_people, f"scene {n}: nocast needs figures and no cast")
        ck("contains NO named cast member" in text, f"scene {n}: NOCAST clause missing")
        ck(C.FIG[:40] in text, f"scene {n}: FIG missing")
    else:
        ck(mode == "noobj", f"scene {n}: unknown mode {mode}")
        ck(not cast and not has_people, f"scene {n}: noobj but body has figures/cast")
        ck("no people in it at all" in text and C.FIG[:40] not in text,
           f"scene {n}: noobj lead/FIG wrong")
    guards = sum(k in text for k in ("RESERVED COLOURS, do not break these",
                                      "contains NO named cast member"))
    ck(guards == (0 if mode == "noobj" else 1), f"scene {n}: {guards} cast guards")

for c, want_beats in WANT_CAST.items():
    got = sorted(b[0] for b in S.BUILT if f"{c} jacket" in b[3])
    ck(got == want_beats, f"{c} appears in {got}, expected {want_beats}")

# ---------------------------------------------------------------------------
# D. words: whitelist matches the body; legible marks need words
# ---------------------------------------------------------------------------
for n, mode, cast, body, words, bg, text in S.BUILT:
    for w in words:
        ck(w in body, f"scene {n}: word {w!r} is whitelisted but not placed in the body")
    if words:
        ck("The only text" in text or "The only pieces of text" in text, f"scene {n}: WORDS missing")
        ck(C.NOWORDS not in text, f"scene {n}: both WORDS and NOWORDS")
    else:
        ck(C.NOWORDS in text, f"scene {n}: no word whitelist")
        ck(not re.search(r"\b(reading|reads|written|labelled|labeled)\b", body),
           f"scene {n}: body asks for writing but words=()")
    ck(len(text) < 12000, f"scene {n}: prompt is {len(text)} chars")

ck(sum(1 for b in S.BUILT if b[4]) >= len(S.BUILT) // 2,
   "fewer than half the frames carry readable text ([[incorporate-text-in-frames]])")

# ---------------------------------------------------------------------------
# E. counts
# ---------------------------------------------------------------------------
for n, (word, noun) in WANT_COUNTS.items():
    body = next((b[3] for b in S.BUILT if b[0] == n), "")
    ck(re.search(rf"exactly {word}\b", body, re.I), f"scene {n}: no 'exactly {word}' for {noun}")
    ck(noun in body, f"scene {n}: count noun {noun!r} absent")
    ck(n in S.EXPECT and S.EXPECT[n][0] == C.WORDNUM[word.lower()],
       f"scene {n}: scenes.EXPECT {S.EXPECT.get(n)} disagrees with {word}")
ck(sorted(S.EXPECT) == sorted(WANT_COUNTS), f"EXPECT keys {sorted(S.EXPECT)} != hand table")
ck(re.search(r"Exactly TEN of the hooks", next(b[3] for b in S.BUILT if b[0] == 41)),
   "scene 41: ten filled hooks not stated")

for n, mode, cast, body, words, bg, text in S.BUILT:
    for m in re.finditer(r"exactly (\w+) (?:small )?figures", body, re.I):
        k = C.WORDNUM.get(m.group(1).lower(), 0)
        if k >= 8:
            ck(re.search(r"TWO SHORT ROWS|two short rows|circle", body),
               f"scene {n}: {k} figures with no split rule")
    # any count word stated must also carry its neighbour guard
    for m in re.finditer(r"exactly (\w+) (?:small )?figures", body, re.I):
        w = m.group(1).lower()
        # sub-groups (rows, pairs per island) are covered by the total's guard
        if w in C.COUNT_NEIGHBOURS and "count them carefully" not in body:
            FAILS.append(f"scene {n}: '{w}' figures with no countphrase anywhere")

# ---------------------------------------------------------------------------
# F. motif cap; nothing byte-identical
# ---------------------------------------------------------------------------
for motif, keys in S.MOTIFS.items():
    k = sum(1 for b in S.BUILT if any(x in b[3] for x in keys))
    ck(k <= MOTIF_CAP, f"motif {motif!r} in {k} frames, cap {MOTIF_CAP}")
texts = [b[6] for b in S.BUILT]
ck(len(texts) == len(set(texts)), "two scene prompts are byte-identical")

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
        "# Scene doc — Super Junior Was Built to Be Replaced. They Refused to End. (KP-113)",
        "",
        "**Style:** Style 3 — full-colour storybook, readable text in frames, colourful grounds.",
        "**Scene mode:** cut on the audio — one frame per content beat at its measured "
        "timestamp (phrase-driven, as `exo-survived-everything`).",
        f"**Runtime:** {rt:.2f}s ({mmss(rt)}) · **{len(S.BUILT)} frames** · "
        f"{len(beats)} beats",
        "",
        "Generated by `gen/gen_scenes.py`, which refuses to build if any audit fails. "
        "Do not hand-edit; edit `gen/scenes.py`. Prompts for the image run: "
        "`python3 gen/build_prompts.py > .gemini-run/prompts-sj113.json`.",
        "",
        "---",
        "",
        "## Two spans have no frame, on purpose",
        "",
        "| beat | start | what it is |",
        "|---|---|---|",
    ]
    for n in S.BRANDED:
        what = ("channel intro — \"Welcome to Kpop All Day...\"" if n == 11
                else "like/subscribe sign-off")
        out.append(f"| {n} | {mmss(beats[n]['start'])} | {what} |")
    out += [
        "",
        "Both stay in the cut list so every later timestamp is still true; the "
        "preceding frame's hold runs through the gap.",
        "",
        "## The cast",
        "",
        "| colour | who | beats |",
        "|---|---|---|",
    ]
    who = {"DEEP MAGENTA": "Heechul", "MUTED TEAL": "Kyuhyun"}
    for c in C.CAST_COLOURS:
        bs = [b[0] for b in S.BUILT if f"{c} jacket" in b[3]]
        out.append(f"| {c} | {who[c]} | {', '.join(map(str, bs))} |")
    out += [
        "| CHARCOAL GRAPHITE GREY | paperwork, contracts, newspapers, the SM building | — |",
        "",
        "Nobody else the script names is carried as a distinct figure across beats, so "
        "nobody else earns a colour.",
        "",
        "## Counts to check on every frame",
        "",
        "| beat | count |",
        "|---|---|",
    ]
    for n, (word, noun) in sorted(WANT_COUNTS.items()):
        extra = " (10 holding jackets, 3 empty with tags)" if n == 41 else ""
        out.append(f"| {n} | {C.WORDNUM[word.lower()]} {noun}{extra} |")
    out += [
        "",
        "## Backgrounds",
        "",
        "Six grounds on rotation, substituted only when a drawn colour would clash: "
        + ", ".join(C.GROUNDS) + ".",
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
    for n, mode, cast, body, words, bg, text in S.BUILT:
        b = beats[n]
        nxt = beats.get(n + 1)
        end = nxt["start"] if nxt else rt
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
