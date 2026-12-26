#!/usr/bin/env python3
"""Audit the scene table, then write 03-scenes.md. Refuses to write on failure.

    python3 gen/gen_scenes.py            # audit + write 03-scenes.md
    python3 gen/gen_scenes.py --audit    # audit only

Prompts for the Gemini run are built separately by gen/build_prompts.py,
which refuses to run unless this audit passes.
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


chunks = json.load(open(os.path.join(PROJ, "03-chunks.json")))
beats = {p["n"]: p for p in chunks["phrases"]}
stems = {w["n"]: w["stem"] for w in chunks["windows"]}

# A. scene numbers against the measured cut list ---------------------------
ck(chunks["mode"] == "phrase-driven", f"03-chunks.json mode={chunks['mode']!r}")
ck(sorted(chunks["branded"]) == sorted(S.BRANDED),
   f"03-chunks.json branded={chunks['branded']} but scenes.BRANDED={S.BRANDED}")
want = sorted(n for n in beats if n not in S.BRANDED)
have = [b[0] for b in S.BUILT]
ck(have == want, f"scene numbers do not match the non-branded cut list "
                 f"({len(have)} scenes vs {len(want)} beats)")
ck(sorted(stems) == want, "03-chunks.json windows do not match the scene list")
# The branded beats really are the channel intro and the sign-off.
ck("Kpop All Day" in beats[10]["spoken_clean"], "beat 10 is not the channel intro")
ck("subscribe" in beats[58]["spoken_clean"].lower(), "beat 58 is not the like/subscribe sign-off")
ck("comments" in beats[59]["spoken_clean"].lower(), "beat 59 is not the comment question")

# B. grounds ----------------------------------------------------------------
for n, mode, figs, body, bg, text in S.BUILT:
    bad = [c for c in C.CLASH.get(bg, []) if c in S._strip_members(body)]
    ck(not bad, f"scene {n}: {bg} ground under {bad}")
    ck(text.count("BACKGROUND IS EDGE-TO-EDGE") == 1, f"scene {n}: full-bleed clause count")
    ck(f"THE {bg.upper()} BACKGROUND IS EDGE-TO-EDGE" in text, f"scene {n}: full-bleed names wrong ground")
    ck(bg in C.GROUNDS, f"scene {n}: ground {bg} not in GROUNDS")
    for c in C.CLASH.get(bg, []):
        guard = text.split("CLOSED list and nothing else at all:")[-1].split(".")[0] \
            if mode != 'noobj' else ""
        ck(c not in guard, f"scene {n}: free list offers {c} on a {bg} ground")
ck(set(C.CLASH) == set(C.GROUNDS), "every ground needs a CLASH entry (even an empty one)")
ck(len({b[4] for b in S.BUILT}) == len(C.GROUNDS), "the ground rotation has collapsed")
for i in range(1, len(S.BUILT)):
    ck(S.BUILT[i][4] != S.BUILT[i - 1][4],
       f"scenes {S.BUILT[i-1][0]} and {S.BUILT[i][0]} share a ground back to back")

# C. guards and cast --------------------------------------------------------
CASTFAM = r'\b(red|scarlet|crimson|orange|ochre|mustard|gold|golden|yellow|amber|' \
          r'green|olive|lime|mint|emerald|blue|navy|indigo|cobalt|denim|teal)\b'
for n, mode, figs, body, bg, text in S.BUILT:
    guards = sum(k in text for k in ("RESERVED COLOURS, do not break these",
                                     "contains NO named cast member",
                                     "no people in this drawing at all"))
    ck(guards == 1, f"scene {n}: {guards} guards")
    present = set(S.present_in(body))
    for m in C.MEMBER_ORDER:
        k = body.count(C.JACKET[m])
        ck(k == (1 if m in present else 0), f"scene {n}: {m}'s jacket named {k}x")
        if m in present:
            ck(C.MEMBER[m] in body, f"scene {n}: {m} named without her full description "
                                    "(hair override, trousers)")
    if mode == 'res':
        ck("RESERVED COLOURS" in text, f"scene {n}: RES guard missing")
        absent = [m for m in C.MEMBER_ORDER if m not in present]
        for m in absent:
            ck(C.CAST_WORDS[m] in text.split("RESERVED COLOURS")[1],
               f"scene {n}: RES guard does not ban absent {m}'s colour")
    else:
        ck(not present, f"scene {n}: {mode} scene names a cast jacket")
        ck(not any(c in body for c in C.RESERVED_NAMES), f"scene {n}: {mode} scene uses a cast colour")
    if mode == 'nocast':
        ck("contains NO named cast member" in text, f"scene {n}: NOCAST guard missing")
        ck(figs > 0, f"scene {n}: nocast with no figures")
    if mode == 'noobj':
        ck(figs == 0 and not re.search(r'\bfigures?\b', body), f"scene {n}: noobj body draws figures")
        ck("no people in it at all" in text, f"scene {n}: noobj lead-in missing")
    ck(not re.search(CASTFAM, S._strip_members(body).lower()),
       f"scene {n}: a prop or figure is pinned in a cast-colour family: "
       f"{re.findall(CASTFAM, S._strip_members(body).lower())}")
    # two members placed together must carry the couple denial
    if len(present) in (2, 3) and n not in (2, 57):   # 2 and 57: separate stages
        ck(C.APART.strip() in body, f"scene {n}: two members placed together without APART")
    if n in S.COACHELLA_BEATS:
        ck("jisoo" not in present, f"scene {n}: Jisoo drawn at Coachella 2025 - she was not there")

# D. counts, against the independently written EXPECT tables ---------------
for n, mode, figs, body, bg, text in S.BUILT:
    m = S.EXPECT_MEMBERS.get(n, set())
    c = S.EXPECT_CROWD.get(n, 0)
    ck(set(S.present_in(body)) == m,
       f"scene {n}: draws members {sorted(S.present_in(body))}, history says {sorted(m)}")
    ck(figs == len(m) + c, f"scene {n}: draws {figs} figures, history says {len(m)} members + {c} crowd")
    ck((mode == 'res') == (len(m) > 0), f"scene {n}: mode {mode} but expected members {sorted(m)}")
    if figs:
        word = C.NUMWORD[figs]
        ck(C.countphrase(word) in body or f"exactly {word.upper()} figures in all" in body,
           f"scene {n}: body never pins its total of {word} figures")
    if c:
        ck(f"exactly {C.NUMWORD[c].upper()} small crowd figures" in body,
           f"scene {n}: crowd of {c} not pinned in the body")
    for w in re.findall(r'exactly (\w+) (?:small )?(?:crowd )?figures', body):
        ck(w.lower() in C.COUNT_NEIGHBOURS, f"scene {n}: count word {w} has no neighbour phrase")
ck(sum(1 for b in S.BUILT if len(S.EXPECT_MEMBERS.get(b[0], ())) == 4) == 12,
   "the all-four beats should be exactly 5, 11, 18, 19, 20, 43, 49, 52, 53, 54, 56, 59")

# E. readable text: what the body quotes must be whitelisted, and vice versa -
for n, mode, figs, body, bg, text in S.BUILT:
    allowed = S.WORDS_OVERRIDE.get(n)
    quoted = re.findall(r'"([^"]+)"', body)
    if allowed is None:
        ck(not quoted, f"scene {n}: body quotes {quoted} but the scene is NOWORDS")
        ck(C.NOWORDS in text, f"scene {n}: NOWORDS missing")
    else:
        wl = re.findall(r'"([^"]+)"', allowed)
        for q in quoted:
            ck(q in wl, f"scene {n}: body writes {q!r}, not in its whitelist {wl}")
        for w in wl:
            ck(f'"{w}"' in body, f"scene {n}: whitelist has {w!r} but the body never places it")
        ck(allowed in text and C.NOWORDS not in text, f"scene {n}: word clause wrong")
n_text = sum(1 for b in S.BUILT if b[0] in S.WORDS_OVERRIDE)
ck(n_text >= len(S.BUILT) // 3, f"only {n_text} frames carry readable text")

# F. no single prop carries the video ---------------------------------------
PROPS = {"stadium": "stadium", "stage": C.STAGE, "lightstick": "lightstick",
         "question mark": C.QMARK, "Ferris wheel": "Ferris wheel", "microphone stand": C.MIC,
         "calendar": "calendar", "film reel": "film reel", "television": "television",
         "vinyl": "vinyl", "speech bubble": "speech bubble", "star": "five-point star",
         "BLACKPINK lettering": '"BLACKPINK"', "smartphone": "smartphone", "banner": "banner"}
LIMIT = {"stage": 8, "stadium": 5, "banner": 6}   # a stage is the floor, not a motif
for name, key in PROPS.items():
    k = [b[0] for b in S.BUILT if key in b[3]]
    ck(len(k) <= LIMIT.get(name, 3), f"prop '{name}' appears in {len(k)} frames {k} - "
                                     f"max {LIMIT.get(name, 3)}")

# G. hygiene ----------------------------------------------------------------
texts = [b[5] for b in S.BUILT]
ck(len(texts) == len(set(texts)), "two prompts are byte-identical")
for n, mode, figs, body, bg, text in S.BUILT:
    ck(len(text) < 9000, f"scene {n}: {len(text)} chars")


# ---------------------------------------------------------------------------
def mmss(t):
    return f"{int(t // 60)}:{int(t % 60):02d}"


NAMES = {"jisoo": "Jisoo", "jennie": "Jennie", "rose": "Rosé", "lisa": "Lisa"}


def write():
    rt = chunks["runtime_s"]
    out = [
        "# Scene doc — BLACKPINK Isn't One Star. It's Four. (KP-112)",
        "",
        "**Style:** Style 3 — full-colour storybook, with the standing editor refinements: "
        "colourful not drab, readable text on beats that name a fact, no single recurring prop.",
        "**Scene mode:** cut on the audio — one frame per content beat, each with its "
        "own timestamp MEASURED from `02-alignment.json` by `bin/phrase_times.py`.",
        f"**Runtime:** {rt:.2f}s ({mmss(rt)}) · **{len(beats)} beats, {len(S.BUILT)} frames** "
        f"({len(S.BRANDED)} branded, no frame)",
        "",
        "Generated by `gen/gen_scenes.py`, which refuses to write if any audit fails. "
        "Do not hand-edit; edit `gen/scenes.py`. Prompts: `python3 gen/build_prompts.py` "
        "→ `.gemini-run/prompts-blackpink-four-stars.json`.",
        "",
        "---",
        "",
        "## Branded spans — no frame",
        "",
        "| beat | start | what it is |",
        "|---|---|---|",
        f"| 10 | {mmss(beats[10]['start'])} | channel intro — \"Welcome to Kpop All Day...\" |",
        f"| 58 | {mmss(beats[58]['start'])} | like/subscribe sign-off |",
        "",
        "Both stay in the cut list so every later timestamp stays true; the previous "
        "frame holds through the gap. Beat 59 (the comment question) keeps its frame.",
        "",
        "## Cast",
        "",
        "| colour | who | frames |",
        "|---|---|---|",
    ]
    for c, who in C.RESERVED:
        k = sum(1 for b in S.BUILT if f"{c} jacket" in b[3])
        out.append(f"| {c} | {who} | {k} |")
    out += [
        "",
        "All four are drawn as women with solid black hair (override stated in each "
        "member clause); each has different trousers. Crowd figures keep the house default.",
        "",
        "## Members on screen, from the narration and the real history",
        "",
        "Jisoo was not at Coachella 2025 and is never drawn on a Coachella beat.",
        "",
        "| beat | members | crowd | total |",
        "|---|---|---|---|",
    ]
    for n in sorted(set(S.EXPECT_MEMBERS) | set(S.EXPECT_CROWD)):
        m = S.EXPECT_MEMBERS.get(n, set())
        c = S.EXPECT_CROWD.get(n, 0)
        ms = ", ".join(NAMES[x] for x in C.MEMBER_ORDER if x in m) or "—"
        out.append(f"| {n} | {ms} | {c} | {len(m) + c} |")
    out += [
        "",
        "## Backgrounds",
        "",
        f"{len(C.GROUNDS)} grounds on rotation, never the same twice in a row: "
        + ", ".join(C.GROUNDS) + ".",
        "",
        "## Readable text",
        "",
        f"{n_text} of {len(S.BUILT)} frames carry whitelisted text (see `WORDS_OVERRIDE`).",
        "",
        "---",
        "",
        "## SCENES",
        "",
    ]
    for i, (n, mode, figs, body, bg, text) in enumerate(S.BUILT):
        b = beats[n]
        nxt = beats.get(n + 1)
        end = nxt["start"] if nxt else rt
        out += [
            f"**{n}. ({mmss(b['start'])})** · `{stems[n]}.png` · hold {end - b['start']:.1f}s · "
            f"{mode} · {bg}",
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
    print(f"audit passed: {len(S.BUILT)} scenes, {n_text} with readable text")
    if "--audit" in sys.argv:
        return
    path = os.path.join(PROJ, "03-scenes.md")
    open(path, "w").write(write())
    print(f"wrote {path} ({os.path.getsize(path):,} bytes)")


if __name__ == "__main__":
    main()
