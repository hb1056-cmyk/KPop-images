#!/usr/bin/env python3
"""Audit the 45 scenes, then write 03-scenes.md.

Mirrors viviz-the-receipt/gen/gen_scenes.py's architecture closely. The
structural simplification: this project tracks ONE accent prop family (the
ranking/citation evidence devices) instead of three, and has no COMPANY/
agency-building theme at all, so every check below that referenced COMPANY
or multiple accents in the prior two projects is either dropped or
simplified to match.

    python3 gen/gen_scenes.py            # audit + write the doc
    python3 gen/gen_scenes.py --audit    # audit only
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(PROJ))
sys.path.insert(0, HERE)

import clauses as C
import scenes as S

FAILED = []


def ck(cond, msg):
    if not cond:
        FAILED.append(msg)


# ---------------------------------------------------------------------------
# AUTHORED: scene prose with every clause constant subtracted
# ---------------------------------------------------------------------------
_CONSTS = sorted(
    [v for k, v in vars(C).items()
     if k.isupper() and isinstance(v, str) and len(v) > 24],
    key=len, reverse=True)


def AUTHORED(body):
    out = body
    for c in _CONSTS:
        out = out.replace(c, " ")
    out = re.sub(r'\s+', ' ', out)
    return out


# ---------------------------------------------------------------------------
# 1. THE CUT LIST AND THE SCENE LIST MUST AGREE, IN BOTH DIRECTIONS
# ---------------------------------------------------------------------------
chunks = json.load(open(os.path.join(PROJ, "03-chunks.json")))
beats = [p["n"] for p in chunks["phrases"]]
text = {p["n"]: p["spoken_clean"] for p in chunks["phrases"]}
want = [n for n in beats if n not in S.BRANDED]
have = [n for n, _, _ in S.S_RAW]

ck(have == want,
   f"scenes.py covers {len(have)} beats but the cut list has "
   f"{len(want)} non-branded beats; missing "
   f"{sorted(set(want) - set(have))}, extra {sorted(set(have) - set(want))}")

for n in S.BRANDED:
    ck(n not in have, f"beat {n} is a branded span and must have NO scene")
    ck(n in beats, f"branded beat {n} is missing from the cut list entirely")

ck(sorted(chunks.get("branded", [])) == sorted(S.BRANDED),
   f"03-chunks.json says branded={chunks.get('branded')} but scenes.py says "
   f"{S.BRANDED}")
ck(chunks.get("frames") == len(have),
   f"03-chunks.json says {chunks.get('frames')} frames but scenes.py has "
   f"{len(have)} scenes")

# ---------------------------------------------------------------------------
# 2. THE SPLICED HOUSE CLAUSES MUST STILL BE THE HOUSE CLAUSES
# ---------------------------------------------------------------------------
PARENT_SRC = os.path.join(ROOT, "Kpop", "projects", "shinee-reference-problem",
                          "gen", "clauses.py")
if not os.path.exists(PARENT_SRC):
    PARENT_SRC = os.path.join(PROJ, "..", "shinee-reference-problem", "gen",
                              "clauses.py")
src = open(PARENT_SRC).read()
for nm in ["FIG", "NEAR", "NOWORDS", "SPARSE", "BUILDING"]:
    m = re.search(rf'^{nm}\s*=\s*(.*?)(?=^(?:[A-Z_][A-Za-z0-9_]*\s*=|def |#|\Z))',
                  src, re.M | re.S)
    ck(m is not None, f"could not find {nm} in the house source")
    if m:
        want_val = eval(m.group(1).strip(), {}, {})
        ck(getattr(C, nm) == want_val,
           f"{nm} has DRIFTED from the house clause in shinee-reference-problem")

# ---------------------------------------------------------------------------
# 3. MODE CONSISTENCY
# ---------------------------------------------------------------------------
FIGURE_WORDS = ("figure", "figures", "crowd", "row of")

for n, mode, body in S.S_RAW:
    a = AUTHORED(body)
    cast_named = [c for c in C.RESERVED_NAMES if c in body]

    if mode == 'res':
        ck(cast_named,
           f"scene {n} is mode 'res' but names no reserved cast colour")
    else:
        ck(not cast_named,
           f"scene {n} is mode '{mode}' but names reserved cast colour(s) "
           f"{cast_named} - only 'res' may")

    if mode == 'noobj':
        hit = [w for w in FIGURE_WORDS if w in a.lower()]
        ck(not hit,
           f"scene {n} is mode 'noobj', which tells the model there are no "
           f"people in the drawing, but its own prose says {hit}")
    if mode == 'nocast':
        hit = [w for w in FIGURE_WORDS if w in a.lower()]
        ck(hit,
           f"scene {n} is mode 'nocast' but its prose names no figure/crowd "
           "at all - a scene with nobody in it should be 'noobj', not "
           "'nocast' with nothing to disown")

# ---------------------------------------------------------------------------
# 4. GROUND CLASH
# ---------------------------------------------------------------------------
for n, mode, body, present, bg, _ in S.BUILT:
    ck(bg is not None,
       f"scene {n} draws {S.drawn_colours(body)} and no ground is free of "
       "all of them - the scene needs re-staging, not a different ground")
    if bg:
        bad = set(C.CLASH.get(bg, [])) & set(S.drawn_colours(body))
        ck(not bad, f"scene {n} puts {bad} on a {bg} ground, which CLASH forbids")

EXPECT_CLASH = {
    "soft sky blue":        ["SLATE BLUE"],
    "pale dusty rose":      ["CORAL RED"],
    "soft lavender":        ["SLATE BLUE"],
    "pale mint":            [],
    "pale primrose yellow": ["MUTED GOLD"],
    "pale peach":           ["MUTED GOLD", "CORAL RED"],
}
ck(C.CLASH == EXPECT_CLASH,
   "clauses.py's CLASH table no longer matches the table this audit was "
   "written against")
ck(sorted(C.GROUNDS) == sorted(EXPECT_CLASH),
   "GROUNDS and the expected CLASH table cover different grounds")

# ---------------------------------------------------------------------------
# 5. EVERY PINNED COLOUR MUST HAVE A PREDICATE IN check_frames.py
# ---------------------------------------------------------------------------
checker = open(os.path.join(ROOT, "Kpop", "bin", "check_frames.py")).read() \
    if os.path.exists(os.path.join(ROOT, "Kpop", "bin", "check_frames.py")) \
    else open(os.path.join(PROJ, "..", "..", "bin", "check_frames.py")).read()
_reg = re.search(r'return \{(.*?)\}\[name\]', checker, re.S)
ck(_reg is not None, "could not find the colour predicate registry in check_frames.py")
if _reg:
    registry = _reg.group(1)
    for name in S.PINNED:
        ck(f"'{name}':" in registry,
           f"{name} has no measured predicate in check_frames.py")

# NOTE, deliberately not a failure: CORAL RED here lives on OBJECTS (the
# scroll, the ranking board, the podium), not on a garment, same as the
# prior two projects' accent colours. check_frames.py's MARKS table maps
# CORAL RED to 'CORAL RED jacket' (a garment phrasing this project never
# uses) and has no OBJECT_COLOURS entry for any of this project's three
# evidence-device shapes, so a verification pass would never see CORAL RED
# as "needed" on any of this project's noobj scenes. MUTED GOLD and SLATE
# BLUE both already have working garment needles ('MUTED GOLD discs' is
# plural-only and would not match this project's singular Taemin phrasing
# either - same hole viviz-the-receipt found and fixed for MUTED TEAL).
# Recorded here, not fixed: a needle's threshold should be tuned against
# real generated frames, which do not exist in this run.
NEEDLE_TODO = []
for key, needle in (("MUTED GOLD", "MUTED GOLD jacket"),
                    ("CORAL RED", "CORAL RED ranked-scroll"),
                    ("CORAL RED", "CORAL RED ranking-list-board"),
                    ("CORAL RED", "CORAL RED three-step podium")):
    if needle not in checker:
        NEEDLE_TODO.append((key, needle))

# ---------------------------------------------------------------------------
# 6. COUNTS, NAMES AND WORDS
# ---------------------------------------------------------------------------
NUMBER = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6,
          "seven": 7, "eight": 8, "nine": 9, "ten": 10, "eleven": 11,
          "twelve": 12}

for n, mode, body in S.S_RAW:
    a = AUTHORED(body)
    for w, v in NUMBER.items():
        if v > 10 and re.search(rf'exactly {w}\b', a):
            FAILED.append(
                f"scene {n} asks for exactly {w} of something; above about "
                "ten a count is not achievable")

# NOBODY IS A LIKENESS: no individual's real name is ever written into a
# scene's prose - their identity in the rendered frame is carried by jacket
# colour and role membership alone (clauses.py's SHINEE()/CITE()), never a
# printed name. Checked with WORD BOUNDARIES, not a bare substring: this
# project's cited idols include single- and double-letter stage names (V,
# IU) that a plain `in` check would false-positive on almost any prose
# (e.g. "V" inside "every"), so the two prior projects' substring check is
# not safe to reuse verbatim here.
REAL_PEOPLE = ["Taemin", "Jonghyun", "Onew", "Minho", "Key", "V", "IU",
               "Jimin", "Kai", "Jeonghan", "Taehyun", "Taeil", "Ten"]
for n, mode, body in S.S_RAW:
    for nm in REAL_PEOPLE:
        ck(re.search(rf'\b{re.escape(nm)}\b', body) is None,
           f"scene {n} names {nm!r} in the prose; no scene may label a "
           "figure with an individual's real name - identity is carried by "
           "jacket colour and role membership only")

# Every composed prompt must carry either NOWORDS or its LABEL()s, never
# both and never neither.
for n, mode, body, present, bg, prompt in S.BUILT:
    labels = S.TEXT_LABELS.get(n, [])
    if labels:
        ck(C.NOWORDS not in prompt,
           f"scene {n} has TEXT_LABELS but its prompt still carries NOWORDS "
           "- the two are contradictory")
        for carrier, txt in labels:
            ck(f'"{txt}"' in prompt,
               f"scene {n}'s label {txt!r} is missing from its own prompt")
    else:
        ck(C.NOWORDS in prompt, f"scene {n}'s prompt is missing NOWORDS")
    ck(C.FIG in prompt, f"scene {n}'s prompt is missing the FIG clause")
    ck(C.SPARSE in prompt, f"scene {n}'s prompt is missing the SPARSE clause")

# The guard must match the mode, in the composed prompt.
for n, mode, body, present, bg, prompt in S.BUILT:
    if mode == 'res':
        ck("RESERVED COLOURS, do not break these" in prompt,
           f"scene {n} is 'res' but its prompt carries no RES() guard")
    if mode == 'nocast':
        ck("contains NO named role" in prompt,
           f"scene {n} is 'nocast' but its prompt carries no NOCAST() guard")
    if mode == 'noobj':
        ck("There are no people in this drawing" in prompt,
           f"scene {n} is 'noobj' but its prompt carries no NOOBJ() guard")
        for key, colour in C.ACCENTS.items():
            if key in present:
                ck(f"{colour} belongs only to" in prompt,
                   f"scene {n} draws {key} but its guard never reserves "
                   f"{colour} for it")
            else:
                ck(f"THERE IS NO {key.upper()} IN THIS DRAWING" in prompt,
                   f"scene {n} does not draw {key} but its guard does not "
                   f"deny it either")

# PARENT-equivalent: this reimplements the accent-presence scan
# independently, reading the accent colour constant directly rather than
# through scenes.accents_in - the same principle as EXPECT_CLASH/
# EXPECT_PINNED above, applied to accent presence.
def _accents_independent(body):
    out = set()
    if C.EVIDENCE_ACCENT in body:
        out.add("evidence")
    return out

for n, mode, body, present, bg, prompt in S.BUILT:
    if mode == 'noobj':
        want = _accents_independent(body)
        ck(present == want,
           f"scene {n}'s present set {present} does not match what its own "
           f"prose draws ({want}) - accents_in() may be broken")

# ---------------------------------------------------------------------------
# 7. CLAUSE INTEGRITY - load-bearing phrases, asserted independently
# ---------------------------------------------------------------------------
MOTIF_INVARIANTS = [
    ("SCROLL", C.SCROLL, ["rolled inward from both ends"]),
    ("BOARD", C.BOARD, ["three evenly spaced slots"]),
    ("PODIUM", C.PODIUM, ["tallest step at the back"]),
]
for nm, clause, required in MOTIF_INVARIANTS:
    for phrase in required:
        ck(phrase in clause,
           f"the {nm} clause has lost the phrase {phrase!r}")

GUARD_INVARIANTS = [
    ("RES", C.RES(), [
        "RESERVED COLOURS, do not break these",
        "This applies to EVERY GARMENT, not just jackets",
        "That list is EXHAUSTIVE"]),
    ("NOCAST", C.NOCAST(), [
        "contains NO named role", "That list is EXHAUSTIVE"]),
    ("NOOBJ all-absent", C.NOOBJ(()), [
        "There are no people in this drawing",
        "THERE IS NO EVIDENCE IN THIS DRAWING"]),
    ("PLAIN", C.PLAIN('three'), [
        "BELONGS TO A NAMED ROLE", "they are strangers"]),
    ("CROWD", C.CROWD(), [
        "BELONGS TO A NAMED ROLE", "they are strangers"]),
]
for nm, clause, required in GUARD_INVARIANTS:
    for phrase in required:
        ck(phrase in clause, f"the {nm} guard has lost the phrase {phrase!r}")

# LABEL/WORDS load-bearing phrases, likewise independent.
_sample_label = C.LABEL("test carrier", "TEST")
for phrase in ["lettered by hand", "legible and spelled EXACTLY as given",
               "not a printed or digital font",
               "Nowhere else in this frame is there any other",
               "this is the ONLY text"]:
    ck(phrase in _sample_label, f"LABEL() has lost the phrase {phrase!r}")

ck(C.ACCENTS["evidence"] in C.NOOBJ(("evidence",)),
   "NOOBJ with evidence present no longer names the evidence accent colour")
ck("THERE IS NO EVIDENCE IN THIS DRAWING" not in C.NOOBJ(("evidence",)),
   "NOOBJ with evidence present still denies evidence")

for role in C.ROLES:
    ck(role in C.PLAIN('three'),
       f"PLAIN() does not disown {role!r}; it must derive role words from ROLES")
    ck(role in C.CROWD(),
       f"CROWD() does not disown {role!r}; it must derive role words from ROLES")

DRAB = ("beige", "cream", "taupe", "ivory", "oatmeal", "stone", "sand",
        "greige", "ecru", "buff", "khaki", "tan")
for w in DRAB:
    ck(w not in C.FREE.lower(), f"FREE contains {w!r}")
ck(len([x for x in C.FREE.split(",") if x.strip()]) >= 6,
   "FREE has fewer than six colours")

EXPECT_PINNED = ["MUTED GOLD", "SLATE BLUE", "CORAL RED"]
ck(sorted(S.PINNED) == sorted(EXPECT_PINNED),
   f"scenes.py pins {sorted(S.PINNED)} but this audit expects "
   f"{sorted(EXPECT_PINNED)}")

for g in C.GROUNDS:
    ck(g in C.CLASH, f"ground {g!r} has no entry in the CLASH table")

# ---------------------------------------------------------------------------
# 8. TEXT LABELS - independent expected table (audit cannot read the table
#    the generator reads, same principle as EXPECT_CLASH/EXPECT_PINNED above)
# ---------------------------------------------------------------------------
EXPECT_TEXT_BEATS = {3, 15, 16, 22, 25, 26, 27, 37, 39, 41, 46}
ck(set(S.TEXT_LABELS.keys()) == EXPECT_TEXT_BEATS,
   f"scenes.py's TEXT_LABELS covers {sorted(S.TEXT_LABELS.keys())} but this "
   f"audit (written against 03-scenes.md's table) expects "
   f"{sorted(EXPECT_TEXT_BEATS)}")


# ---------------------------------------------------------------------------
# REPORT
# ---------------------------------------------------------------------------
if FAILED:
    print(f"AUDIT FAILED - {len(FAILED)} problem(s):\n")
    for f in FAILED:
        print("  *", f)
    sys.exit(1)

print(f"audit passed: {len(S.S_RAW)} scenes, {len(S.BRANDED)} branded beats "
      f"skipped, {len(beats)} beats in the cut list")
if NEEDLE_TODO:
    print(f"\nNOTE - {len(NEEDLE_TODO)} check_frames.py needle(s) still "
          "needed before a verification pass can run (not a build failure):")
    for key, needle in NEEDLE_TODO:
        print(f"  * {key}: add {needle!r}")

if "--audit" in sys.argv:
    sys.exit(0)


# ---------------------------------------------------------------------------
# THE DOC
# ---------------------------------------------------------------------------
def mmss(t):
    return f"{int(t // 60)}:{int(t % 60):02d}"


start = {p["n"]: p["start"] for p in chunks["phrases"]}
runtime = chunks["runtime_s"]
order = sorted(beats)
nxt = {}
for i, n in enumerate(order):
    nxt[n] = start[order[i + 1]] if i + 1 < len(order) else runtime

out = [
 "# Scenes — Why SHINee Is Your Favorite Idol's Favorite Idol",
 "",
 f"{len(S.S_RAW)} frames across {mmss(runtime)}. **Cut-point mode:** one "
 "frame per content beat, each timestamp MEASURED from the ElevenLabs "
 "character alignment by `bin/phrase_times.py`.",
 "",
 f"Beats {', '.join(str(b) for b in S.BRANDED)} are the branded intro, "
 "mid-roll call to action and sign-off - no frame, the editor's read.",
 "",
 "Style 3, full-colour storybook. Reserved: "
 + ", ".join(f"**{c}** = {who}" for c, who in C.RESERVED)
 + "; " + "; ".join(f"**{c}** = {C.ACCENT_OBJECTS[k]}" for k, c in C.ACCENTS.items())
 + ".",
 "",
 "**Text departure:** editor feedback on an earlier project was that "
 f"frames read as \"just shapes\". {len(S.TEXT_LABELS)} beats here render "
 "literal legible text (see TEXT_LABELS in scenes.py) - dates, a "
 "nomination line, a forum name, company names, and (per 03-scenes.md's "
 "own beat 26, \"labeled by position, not likeness\") podium RANKING "
 "POSITIONS, never an individual's name; every other beat keeps NOWORDS "
 "unchanged.",
 "",
 "This file was regenerated by `gen/gen_scenes.py` from the audited "
 "`clauses.py`/`scenes.py` pair; the hand-authored table that used to live "
 "here (no clause guards, no colour rotation, no negtest) has been "
 "formalized into the prompts below.",
 "",
 "| # | time | frame | beat | scene |",
 "|---|------|-------|------|-------|",
]

body_by_n = {n: (mode, body, present, bg) for n, mode, body, present, bg, _ in S.BUILT}
frame_by_n = {p["n"]: p["frame"] for p in chunks["phrases"]}

for n in order:
    end = nxt[n]
    said = text[n].replace("|", "\\|")
    if n in S.BRANDED:
        out.append(f"| {n} | {mmss(start[n])}–{mmss(end)} | — | {said} | "
                   "**branded — no frame** |")
        continue
    mode, bdy, present, bg = body_by_n[n]
    labels = S.TEXT_LABELS.get(n, [])
    ltxt = f" **TEXT:** {'; '.join(t for _, t in labels)}" if labels else ""
    out.append(f"| {n} | {mmss(start[n])}–{mmss(end)} | `{frame_by_n[n]}` | "
               f"{said} | {bdy.replace('|', chr(92)+'|')} *(ground: {bg}; "
               f"mode: {mode}; present: {sorted(present) or 'none'})*{ltxt} |")

out += ["", "---", "", "## Full prompts", "", "One per frame, exactly as sent.", ""]
for n, mode, body, present, bg, prompt in S.BUILT:
    out += [f"### {n} — `{frame_by_n[n]}` — {mmss(start[n])}", "",
            "```", prompt, "```", ""]

open(os.path.join(PROJ, "03-scenes.md"), "w").write("\n".join(out) + "\n")
print(f"wrote {os.path.join(PROJ, '03-scenes.md')}")
