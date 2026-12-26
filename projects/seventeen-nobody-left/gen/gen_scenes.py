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
CASTSTR = (C.WOOZI, C.HOSHI, C.SCOUPS)


def strip_cast(body):
    for w in CASTSTR:
        body = body.replace(w, "")
    return body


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
for n, mode, cast, figs, body, bg, text in S.BUILT:
    bad = [c for c in C.CLASH.get(bg, []) if c in strip_cast(body)]
    ck(not bad, f"scene {n}: {bg} ground under {bad}")
    ck(text.count("BACKGROUND IS EDGE-TO-EDGE") == 1, f"scene {n}: full-bleed clause count")
    ck(f"THE {bg.upper()} BACKGROUND IS EDGE-TO-EDGE" in text, f"scene {n}: full-bleed names wrong ground")
    ck(bg in C.GROUNDS, f"scene {n}: ground {bg} not in GROUNDS")
ck(set(C.CLASH) == set(C.GROUNDS), "every ground needs a CLASH entry (even an empty one)")
ck(len({b[5] for b in S.BUILT}) == len(C.GROUNDS), "the ground rotation has collapsed")
for i in range(1, len(S.BUILT)):
    ck(S.BUILT[i][5] != S.BUILT[i - 1][5],
       f"scenes {S.BUILT[i-1][0]} and {S.BUILT[i][0]} share a ground back to back")

# C. guards and cast --------------------------------------------------------
for n, mode, cast, figs, body, bg, text in S.BUILT:
    guards = sum(k in text for k in ("RESERVED COLOURS, do not break these",
                                     "contains NO named cast member",
                                     "no figure of any kind appears"))
    ck(guards == 1, f"scene {n}: {guards} guards")
    for k, col in C.CAST.items():
        jacket = f"{col} jacket"
        exp = n in S.EXPECT_CAST[k]
        ck(body.count(jacket) == (1 if exp else 0),
           f"scene {n}: {col} jacket named {body.count(jacket)}x, history says "
           f"{'present' if exp else 'absent'}")
        ck((k in cast) == exp, f"scene {n}: cast field {cast!r} disagrees with EXPECT_CAST[{k}]")
        if exp:
            ck(f"{col} belongs ONLY to the one figure" in text, f"scene {n}: guard does not reserve {col}")
        else:
            ck(col not in body, f"scene {n}: absent cast colour {col} used in the body")
        if k in "WH" and n >= S.SERVING_FROM and n != 72:
            ck(not exp, f"scene {n}: {col} drawn while serving")
    if mode == 'res':
        ck(cast != '' and "RESERVED COLOURS" in text, f"scene {n}: RES guard missing")
    else:
        ck(cast == '', f"scene {n}: {mode} scene has cast {cast!r}")
    if mode == 'nocast':
        ck("contains NO named cast member" in text and figs > 0, f"scene {n}: NOCAST wrong")
    if mode == 'noobj':
        ck(figs == 0 and not re.search(r'\bfigures?\b', body), f"scene {n}: noobj body draws figures")
        ck("no people in it at all" in text, f"scene {n}: noobj lead-in missing")
    if C.PAPER in body:
        ck(C.CONTRACT in body, f"scene {n}: CHARCOAL GRAPHITE GREY outside the contract sheet")
    rest = strip_cast(body).replace(C.CONTRACT, "").lower()
    hit = re.findall(r'\b(red|scarlet|crimson|coral|terracotta|brick|maroon|olive|navy|indigo|'
                     r'green|blue|teal|grey|gray|charcoal)\b', rest)
    ck(not hit, f"scene {n}: a prop or figure is pinned in a reserved family {hit}")

# D. counts, against the independently written EXPECT tables ---------------
WORDNUM = {v.upper(): k for k, v in C.NUMWORD.items()}
for n, mode, cast, figs, body, bg, text in S.BUILT:
    m = S.EXPECT_MEMBERS.get(n, 0)
    c = S.EXPECT_CROWD.get(n, 0)
    ck(figs == m + c, f"scene {n}: draws {figs} figures, history says {m} members + {c} crowd")
    ck((mode == 'res') == (m > 0), f"scene {n}: mode {mode} but expected members {m}")
    ck((mode == 'nocast') == (c > 0), f"scene {n}: mode {mode} but expected crowd {c}")
    if not figs:
        continue
    pins = [WORDNUM.get(w) for w in re.findall(r'exactly ([A-Z]+) figures?\b', body)]
    ck(None not in pins, f"scene {n}: a count word has no NUMWORD entry")
    ck(pins and pins[0] == figs, f"scene {n}: first pinned count {pins[:1]} is not the total {figs}")
    ck(C.countphrase(C.NUMWORD[figs]) in body, f"scene {n}: no neighbour phrase for {figs}")
    groups = [WORDNUM[w] for w in re.findall(r'group of exactly ([A-Z]+) figures', body)]
    if figs >= C.SPLIT_FLOOR:
        want_groups, solo = S.EXPECT_SPLIT.get(n, (None, None))
        ck(want_groups is not None, f"scene {n}: {figs} figures with no split rule")
        ck(groups == want_groups, f"scene {n}: groups {groups}, history says {want_groups}")
        ck(sum(groups) + (solo or 0) == figs, f"scene {n}: groups + solo != {figs}")
        ck(all(g <= 5 for g in groups), f"scene {n}: a group over five")
    if n in S.TOUR_NINE:
        ck(groups == [5, 4] and figs == 9, f"scene {n}: tour frame is not 5 + 4")

# E. readable text: what the body quotes must be whitelisted, and vice versa -
for n, mode, cast, figs, body, bg, text in S.BUILT:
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
PROPS = {"contract": C.CONTRACT, "question mark": "question mark", "7 numeral": C.SEVEN,
         "storm cloud": C.STORM, "block tower": C.TOWER, "brick house": "house built of stacked",
         "puzzle": "jigsaw", "pyramid stage": C.PYRAMID, "light bulb": "light bulb",
         "calendar": "calendar", "CD stack": "CD cases", "keyboard": "keyboard",
         "sneakers": "sneaker", "spotlight": "spotlight", "khaki cap": C.KHAKI_CAP,
         "gate": " gate", "crown": "crown", "microphone": "microphone"}
LIMIT = {"khaki cap": 5, "keyboard": 5, "spotlight": 4, "sneakers": 4}
for name, key in PROPS.items():
    k = [b[0] for b in S.BUILT if key in b[4]]
    ck(len(k) <= LIMIT.get(name, 3), f"prop '{name}' appears in {len(k)} frames {k}")

# G. hygiene ----------------------------------------------------------------
texts = [b[6] for b in S.BUILT]
ck(len(texts) == len(set(texts)), "two prompts are byte-identical")
for n, mode, cast, figs, body, bg, text in S.BUILT:
    ck(len(text) < 9500, f"scene {n}: {len(text)} chars")


# ---------------------------------------------------------------------------
def mmss(t):
    return f"{int(t // 60)}:{int(t % 60):02d}"


def write():
    rt = chunks["runtime_s"]
    out = [
        "# Scene doc — SEVENTEEN Has Thirteen Members. So Why Has Nobody Ever Left? (KP-110)",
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
        "→ `.gemini-run/prompts-seventeen-nobody-left.json`.",
        "",
        "---",
        "",
        "## Branded spans — no frame",
        "",
        "| beat | start | what it is |",
        "|---|---|---|",
        f"| 14 | {mmss(beats[14]['start'])} | channel intro — \"Welcome to Kpop All Day...\" |",
        "",
        "It stays in the cut list so every later timestamp stays true; frame 13 holds "
        "through it. This draft has no like/subscribe sign-off, so beat 72 keeps its frame.",
        "",
        "## Cast",
        "",
        "| colour | who | frames |",
        "|---|---|---|",
    ]
    for col, who in C.RESERVED:
        k = [b[0] for b in S.BUILT if col in b[4]]
        out.append(f"| {col} | {who} | {len(k)}: {', '.join(map(str, k))} |")
    out += [
        "",
        "The other ten members are a counted crowd in free colours (" + C.FREE + "), "
        "never individually distinguished. Woozi and Hoshi are not drawn from beat "
        f"{S.SERVING_FROM} (they are serving) until the closing frame.",
        "",
        "## Figure count, from the real history",
        "",
        "Thirteen in a full-group frame, always split into SEVENTEEN's three teams "
        "(hip-hop 4, vocal 5, performance 4). Beat 44 is the August 2023 injury: twelve "
        "perform (3 + 5 + 4) while S.Coups watches. Nine on the 2025–26 tour (5 + 4), "
        "with Jeonghan, Wonwoo, Woozi and Hoshi serving.",
        "",
        "| beat | members | other figures | split |",
        "|---|---|---|---|",
    ]
    for n in sorted(set(S.EXPECT_MEMBERS) | set(S.EXPECT_CROWD)):
        sp = S.EXPECT_SPLIT.get(n)
        spl = (" + ".join(map(str, sp[0])) + (" + solo" if sp[1] else "")) if sp else \
              ("5 + 4" if n in S.TOUR_NINE else "")
        out.append(f"| {n} | {S.EXPECT_MEMBERS.get(n, 0)} | {S.EXPECT_CROWD.get(n, 0)} | {spl} |")
    out += [
        "",
        "## Backgrounds",
        "",
        "Eight grounds on rotation, never the same twice in a row: " + ", ".join(C.GROUNDS) + ".",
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
    for n, mode, cast, figs, body, bg, text in S.BUILT:
        b = beats[n]
        nxt = beats.get(n + 1)
        end = nxt["start"] if nxt else rt
        out += [
            f"**{n}. ({mmss(b['start'])})** · `{stems[n]}.png` · hold {end - b['start']:.1f}s · "
            f"{mode}{' ' + cast if cast else ''} · {bg}",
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
