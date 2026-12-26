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

# B. grounds ----------------------------------------------------------------
for n, mode, figs, body, bg, text in S.BUILT:
    bad = [c for c in C.CLASH.get(bg, [])
           if c in body.replace(C.YUNHO, "").replace(C.CHANGMIN, "")]
    ck(not bad, f"scene {n}: {bg} ground under {bad}")
    ck(text.count("BACKGROUND IS EDGE-TO-EDGE") == 1, f"scene {n}: full-bleed clause count")
    ck(f"THE {bg.upper()} BACKGROUND IS EDGE-TO-EDGE" in text, f"scene {n}: full-bleed names wrong ground")
    ck(bg in C.GROUNDS, f"scene {n}: ground {bg} not in GROUNDS")
ck(set(C.CLASH) == set(C.GROUNDS), "every ground needs a CLASH entry (even an empty one)")
ck(len({b[4] for b in S.BUILT}) == len(C.GROUNDS), "the ground rotation has collapsed")
for i in range(1, len(S.BUILT)):
    ck(S.BUILT[i][4] != S.BUILT[i - 1][4],
       f"scenes {S.BUILT[i-1][0]} and {S.BUILT[i][0]} share a ground back to back")

# C. guards and cast --------------------------------------------------------
YJ, CJ = "DEEP INDIGO jacket", "GRASS GREEN jacket"
for n, mode, figs, body, bg, text in S.BUILT:
    guards = sum(k in text for k in ("RESERVED COLOURS, do not break these",
                                     "contains NO named cast member"))
    if mode == 'res':
        ck(body.count(YJ) == 1, f"scene {n}: Yunho's jacket named {body.count(YJ)}x, want 1")
        ck(body.count(CJ) == 1, f"scene {n}: Changmin's jacket named {body.count(CJ)}x, want 1")
        ck(guards == 1 and "RESERVED COLOURS" in text, f"scene {n}: RES guard missing")
    else:
        ck(YJ not in body and CJ not in body, f"scene {n}: {mode} scene names a cast jacket")
        ck("DEEP INDIGO" not in body and "GRASS GREEN" not in body,
           f"scene {n}: {mode} scene uses a cast colour")
    if mode == 'nocast':
        ck(guards == 1 and "contains NO named cast member" in text, f"scene {n}: NOCAST guard missing")
        ck(figs > 0, f"scene {n}: nocast with no figures")
    if mode == 'noobj':
        ck(guards == 0, f"scene {n}: noobj carries a cast guard")
        ck(figs == 0 and not re.search(r'\bfigures?\b', body), f"scene {n}: noobj body draws figures")
        ck("no people in it at all" in text, f"scene {n}: noobj lead-in missing")
    if C.COMPANY in body:
        ck(n in (10, 36), f"scene {n}: CHARCOAL GRAPHITE GREY outside SM's building/contract beats")
    ck(not re.search(r'\b(olive|navy|indigo|green|blue|teal)\b',
                     body.replace(C.YUNHO, "").replace(C.CHANGMIN, "").lower()),
       f"scene {n}: a prop or figure is pinned in a cast-colour family")

# D. counts, against the independently written EXPECT tables ---------------
for n, mode, figs, body, bg, text in S.BUILT:
    m = S.EXPECT_MEMBERS.get(n, 0)
    c = S.EXPECT_CROWD.get(n, 0)
    ck(figs == m + c, f"scene {n}: draws {figs} figures, history says {m} members + {c} crowd")
    ck((mode == 'res') == (m > 0), f"scene {n}: mode {mode} but expected members {m}")
    if m:
        word = C.NUMWORD[m].upper()
        ck(f"exactly {word} figures" in body, f"scene {n}: body does not pin exactly {word} members")
        other = "FIVE" if m == 2 else "TWO"
        ck(f"exactly {other} figures" not in body, f"scene {n}: body also pins {other} members")
        if n > S.SPLIT_BEAT:
            ck(m == S.MEMBERS_AFTER_SPLIT, f"scene {n}: after the 2009 split but EXPECT has {m}")
    if c:
        ck(f"exactly {C.NUMWORD[c].upper()} small crowd figures" in body,
           f"scene {n}: crowd of {c} not pinned in the body")
    for w in re.findall(r'exactly (\w+) (?:small )?(?:crowd )?figures', body):
        ck(w.lower() in C.COUNT_NEIGHBOURS, f"scene {n}: count word {w} has no neighbour phrase")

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
            ck(w in body, f"scene {n}: whitelist has {w!r} but the body never places it")
        ck(allowed in text and C.NOWORDS not in text, f"scene {n}: word clause wrong")
n_text = sum(1 for b in S.BUILT if b[0] in S.WORDS_OVERRIDE)
ck(n_text >= len(S.BUILT) // 3, f"only {n_text} frames carry readable text")

# F. no single prop carries the video ---------------------------------------
PROPS = {"staircase": C.STAIRS, "podium steps": C.STEPS3, "Korea-Japan map": C.MAP_KR_JP,
         "chart board": "chart board", "oval stadium": "oval open-air stadium",
         "lightstick": C.LIGHTSTICK, "crown": "crown", "trophy cup": "trophy cup",
         "START banner": '"START"', "question mark": C.QMARK, "dome": "dome-shaped"}
for name, key in PROPS.items():
    k = [b[0] for b in S.BUILT if key in b[3]]
    ck(len(k) <= 3, f"prop '{name}' appears in {len(k)} frames {k} - max 3")

# G. hygiene ----------------------------------------------------------------
texts = [b[5] for b in S.BUILT]
ck(len(texts) == len(set(texts)), "two prompts are byte-identical")
for n, mode, figs, body, bg, text in S.BUILT:
    ck(len(text) < 9000, f"scene {n}: {len(text)} chars")


# ---------------------------------------------------------------------------
def mmss(t):
    return f"{int(t // 60)}:{int(t % 60):02d}"


def write():
    rt = chunks["runtime_s"]
    out = [
        "# Scene doc — TVXQ Started Over Three Times. Every Time, They Came Back Bigger. (KP-109)",
        "",
        "**Style:** Style 3 — full-colour storybook, with the two standing editor "
        "refinements: colourful not drab, and readable text on beats that name a fact.",
        "**Scene mode:** cut on the audio — one frame per content beat, each with its "
        "own timestamp MEASURED from `02-alignment.json` by `bin/phrase_times.py`.",
        f"**Runtime:** {rt:.2f}s ({mmss(rt)}) · **{len(beats)} beats, {len(S.BUILT)} frames** "
        f"({len(S.BRANDED)} branded, no frame)",
        "",
        "Generated by `gen/gen_scenes.py`, which refuses to write if any audit fails. "
        "Do not hand-edit; edit `gen/scenes.py`. Prompts: `python3 gen/build_prompts.py` "
        "→ `.gemini-run/prompts-tvxq-three-restarts.json`.",
        "",
        "---",
        "",
        "## Branded spans — no frame",
        "",
        "| beat | start | what it is |",
        "|---|---|---|",
        f"| 9 | {mmss(beats[9]['start'])} | channel intro — \"Welcome to Kpop All Day...\" |",
        f"| 64 | {mmss(beats[64]['start'])} | like/subscribe sign-off + channel line |",
        "",
        "Both stay in the cut list so every later timestamp stays true; the previous "
        "frame holds through the gap. Beat 65 (the comment question) keeps its frame.",
        "",
        "## Cast",
        "",
        "| colour | who | frames |",
        "|---|---|---|",
    ]
    for c, who in C.RESERVED:
        k = sum(1 for b in S.BUILT if c in b[3])
        out.append(f"| {c} | {who} | {k} |")
    out += [
        "",
        "Jaejoong, Yoochun and Junsu are a counted group of three in free colours "
        "(golden amber, dusty plum, rose pink), never individually distinguished.",
        "",
        "## Member count, from the real history",
        "",
        "Five members until the 2009 split (beat 36 draws the split itself), two from "
        "beat 37 on. Beats 3 and 4 are cold-open previews of the split and the "
        "enlistment, so they show the duo.",
        "",
        "| beat | members | crowd |",
        "|---|---|---|",
    ]
    for n in sorted(set(S.EXPECT_MEMBERS) | set(S.EXPECT_CROWD)):
        out.append(f"| {n} | {S.EXPECT_MEMBERS.get(n, 0)} | {S.EXPECT_CROWD.get(n, 0)} |")
    out += [
        "",
        "## Backgrounds",
        "",
        "Six grounds on rotation, never the same twice in a row: " + ", ".join(C.GROUNDS) + ".",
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
    order = [b[0] for b in S.BUILT]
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
