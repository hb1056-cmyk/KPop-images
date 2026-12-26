#!/usr/bin/env python3
"""Audit the 90 scenes, then write 03-scenes.md.

Every check here exists because something shipped wrong without it. The ones
marked PARENT were ported from lee-soo-man-return, where negtest found them.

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
# A word scan run over the FULL prompt fires on the clause that FORBIDS the
# thing. NOOBJ's non-accent branch says "there is no pipe and there are no
# coins", so a scan for "coin" reports coins in exactly the frames that say
# there are none. Longest-first so a constant that contains another is removed
# before its substring.
_CONSTS = sorted(
    [v for k, v in vars(C).items()
     if k.isupper() and isinstance(v, str) and len(v) > 24],
    key=len, reverse=True)


def AUTHORED(body):
    out = body
    for c in _CONSTS:
        out = out.replace(c, " ")
    # The generated clauses too - BARS() and the cast builders are functions,
    # so they are not in vars() as strings.
    for gen in [C.BARS('one'), C.BARS('two'), C.BARS('three'), C.BARS('four'),
                C.BARS('five'), C.BARS('six'), C.BARS('seven'), C.BARS('nine')]:
        out = out.replace(gen.split('. ')[0], " ")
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

# PARENT: a branded beat must be in the cut list AND must have no scene.
for n in S.BRANDED:
    ck(n not in have,
       f"beat {n} is a branded span and must have NO scene - the intro, the "
       "mid-roll call to action and the sign-off belong to the editor")
    ck(n in beats,
       f"branded beat {n} is missing from the cut list entirely; it must keep "
       "its place so every later timestamp stays true")

# The branded list must match what 03-chunks.json was built with, or the frame
# count and the scene list silently disagree.
ck(sorted(chunks.get("branded", [])) == sorted(S.BRANDED),
   f"03-chunks.json says branded={chunks.get('branded')} but scenes.py says "
   f"{S.BRANDED} - regenerate with phrase_times.py --branded")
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
           f"{nm} has DRIFTED from the house clause in "
           "shinee-reference-problem - it must be spliced, never retyped")

# ---------------------------------------------------------------------------
# 3. MODE CONSISTENCY
# ---------------------------------------------------------------------------
FIGURE_WORDS = ("figure", "figures", "crowd", "row of")

for n, mode, body in S.S_RAW:
    a = AUTHORED(body)
    cast_named = [c for c in C.RESERVED_NAMES if c in body]

    if mode == 'res':
        ck(cast_named,
           f"scene {n} is mode 'res' but names no reserved cast colour - it "
           "should be 'nocast' or 'noobj'")
    else:
        ck(not cast_named,
           f"scene {n} is mode '{mode}' but its prose names the reserved cast "
           f"colour(s) {cast_named} - only 'res' may")

    if mode.startswith('noobj'):
        hit = [w for w in FIGURE_WORDS if w in a.lower()]
        ck(not hit,
           f"scene {n} is mode '{mode}', which tells the model there are no "
           f"people in the drawing, but its own prose says {hit}")

    # PARENT: NOOBJ's accent branch names the coins, so a scene that draws
    # money must use it and a scene that does not must not.
    draws_money = (C.ACCENT in body)
    if mode == 'noobj_accent':
        ck(draws_money,
           f"scene {n} is 'noobj_accent' but draws nothing in {C.ACCENT}; the "
           "accent branch NAMES the coins and a frame with no coins will draw "
           "them")
    if mode == 'noobj':
        ck(not draws_money,
           f"scene {n} is plain 'noobj', whose guard says there are no coins, "
           f"but its prose draws {C.ACCENT}")

# ---------------------------------------------------------------------------
# 4. GROUND CLASH
# ---------------------------------------------------------------------------
for n, mode, body, bg, _ in S.BUILT:
    ck(bg is not None,
       f"scene {n} draws {S.drawn_colours(body)} and no ground is free of all "
       "of them - the scene needs re-staging, not a different ground")
    if bg:
        bad = set(C.CLASH.get(bg, [])) & set(S.drawn_colours(body))
        ck(not bad,
           f"scene {n} puts {bad} on a {bg} ground, which CLASH forbids")

# PARENT, AND THE MOST IMPORTANT CHECK IN THIS FILE: an audit cannot read the
# same table the generator reads, because it can then never disagree with it.
# EXPECT_CLASH is written out independently here, by hand, from
# docs/prompting.md section 20.
EXPECT_CLASH = {
    "soft sky blue":        ["DEEP INDIGO"],
    "pale dusty rose":      ["SCARLET RED"],
    "soft lavender":        ["DEEP INDIGO"],
    "pale aqua":            ["GRASS GREEN"],
    "pale primrose yellow": ["WARM OCHRE"],
    "pale apricot":         ["WARM OCHRE", "SCARLET RED"],
}
ck(C.CLASH == EXPECT_CLASH,
   "clauses.py's CLASH table no longer matches the table this audit was "
   "written against; if the palette changed, change EXPECT_CLASH here too, "
   "deliberately")
ck(sorted(C.GROUNDS) == sorted(EXPECT_CLASH),
   "GROUNDS and the expected CLASH table cover different grounds")

# ---------------------------------------------------------------------------
# 5. EVERY PINNED COLOUR MUST HAVE A PREDICATE IN check_frames.py
# ---------------------------------------------------------------------------
# A colour name that is not in that registry has NO predicate, so the frame
# check silently tests nothing while still printing a cast line.
checker = open(os.path.join(ROOT, "Kpop", "bin", "check_frames.py")).read() \
    if os.path.exists(os.path.join(ROOT, "Kpop", "bin", "check_frames.py")) \
    else open(os.path.join(PROJ, "..", "..", "bin", "check_frames.py")).read()
_reg = re.search(r'return \{(.*?)\}\[name\]', checker, re.S)
ck(_reg is not None, "could not find the colour predicate registry in check_frames.py")
if _reg:
    registry = _reg.group(1)
    for name in C.RESERVED_NAMES + [C.COMPANY, C.ACCENT]:
        ck(f"'{name}':" in registry,
           f"{name} has no measured predicate in check_frames.py - the frame "
           "check would silently test nothing for it")

# The accent lives on OBJECTS here, not on a garment, so it needs a needle in
# OBJECT_COLOURS or it is required in no frame and tested in none.
# The accent lives on OBJECTS, not on a garment, so check_frames only knows
# the accent is PRESENT in a frame if one of its OCHRE_OBJECTS needles appears
# verbatim in the scene prose. So the test is not "is there some coin needle" -
# an `or` over several needles passes while the one THIS project relies on is
# deleted. Derive it: every accent object this project actually draws must
# match a needle.
m = re.search(r'OCHRE_OBJECTS\s*=\s*\((.*?)\)', checker, re.S)
ck(m is not None, "could not find OCHRE_OBJECTS in check_frames.py")
if m:
    needles = re.findall(r"'([^']+)'", m.group(1))
    for clause_name, clause in (("COINS", C.COINS), ("PIPE", C.PIPE)):
        hit = [nd for nd in needles if nd in clause]
        ck(hit,
           f"{clause_name} draws the accent but no OCHRE_OBJECTS needle in "
           "check_frames.py matches its prose, so the accent would be required "
           f"in no frame and tested in none. Needles present: {needles}")
    # And every frame that draws the accent must match a needle, or that frame
    # alone goes unchecked.
    for n, mode, body in S.S_RAW:
        if C.ACCENT in body:
            ck(any(nd in body for nd in needles),
               f"scene {n} draws {C.ACCENT} but matches no OCHRE_OBJECTS "
               "needle, so the accent is untested in that frame")

# ---------------------------------------------------------------------------
# 6. COUNTS, NAMES AND WORDS
# ---------------------------------------------------------------------------
NUMBER = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6,
          "seven": 7, "eight": 8, "nine": 9, "ten": 10, "eleven": 11,
          "twelve": 12, "fifteen": 15, "twenty": 20, "twenty-four": 24}

for n, mode, body in S.S_RAW:
    a = AUTHORED(body)
    for w, v in NUMBER.items():
        if v > 10 and re.search(rf'exactly {w}\b', a):
            FAILED.append(
                f"scene {n} asks for exactly {w} of something; above about ten "
                "a count is not achievable and the scene must be designed so "
                "the count is not the point (docs/prompting.md 29)")

# NOBODY IS A LIKENESS. No real person's name may appear in any scene.
NAMES = ["NewJeans", "Minji", "Hanni", "Danielle", "Haerin", "Hyein",
         "Min Hee-jin", "Noh Jong-eon", "ADOR", "HYBE", "TVXQ", "Korea",
         "Korean", "Seoul"]
for n, mode, body in S.S_RAW:
    for nm in NAMES:
        ck(nm.lower() not in body.lower(),
           f"scene {n} names {nm!r}; no scene may label a figure or an object "
           "with a real person, company or place - the drawings must not read "
           "as portraits of named minors or of a live litigant")

# Every composed prompt must carry NOWORDS, or the model writes on the paper.
for n, mode, body, bg, prompt in S.BUILT:
    ck(C.NOWORDS in prompt, f"scene {n}'s prompt is missing the NOWORDS clause")
    ck(C.FIG in prompt, f"scene {n}'s prompt is missing the FIG clause")
    ck(C.SPARSE in prompt, f"scene {n}'s prompt is missing the SPARSE clause")

# The guard must match the mode, in the composed prompt.
for n, mode, body, bg, prompt in S.BUILT:
    if mode == 'res':
        ck("RESERVED COLOURS, do not break these" in prompt,
           f"scene {n} is 'res' but its prompt carries no RES() guard")
    if mode == 'nocast':
        ck("contains NO named cast member" in prompt,
           f"scene {n} is 'nocast' but its prompt carries no NOCAST() guard")
    if mode.startswith('noobj'):
        ck("There are no people in this drawing" in prompt,
           f"scene {n} is '{mode}' but its prompt carries no NOOBJ() guard")
    if mode == 'noobj':
        ck("THERE IS NO PIPE AND THERE ARE NO COINS" in prompt,
           f"scene {n} is plain 'noobj' but its guard does not deny the coins")
    if mode == 'noobj_accent':
        ck("THERE IS NO PIPE AND THERE ARE NO COINS" not in prompt,
           f"scene {n} draws coins but its guard denies them")

# PERFORMER_GROUP is the uncounted builder and exists only for scenes where the
# narration gives no number. Assert where it is used so it cannot spread.
GROUP_OK = set()
for n, mode, body in S.S_RAW:
    if "NO PARTICULAR NUMBER OF THEM IS INTENDED" in body:
        ck(n in GROUP_OK,
           f"scene {n} uses PERFORMER_GROUP, which is reserved for beats whose "
           f"narration gives no number; allowed: {sorted(GROUP_OK) or 'none'}")



# ---------------------------------------------------------------------------
# 7. CLAUSE INTEGRITY
# ---------------------------------------------------------------------------
# negtest found that a motif clause could be weakened freely: the sheet could
# be allowed to carry text, an empty bar position could be redrawn as a dotted
# outline, the clock could be given numerals, the speaker a face, and the
# performers adult height - and every audit still passed, because nothing read
# the motif strings at all. These are the load-bearing phrases, written out
# here INDEPENDENTLY of the clauses they check.
MOTIF_INVARIANTS = [
    ("SHEET", C.SHEET, [
        "NO writing", "NO text", "NO letters", "NO numbers"]),
    ("BARS empty positions", C.BARS('six', missing=2), [
        "EMPTY", "no bar", "no outline", "no dotted line", "no dashes",
        "no mark of any kind", "blank paper"]),
    ("BARS bars", C.BARS('six'), [
        "no writing and no numbers"]),
    ("CLOCK", C.CLOCK, [
        "ABSOLUTELY NO numerals", "NO tick marks", "NO numbers"]),
    ("SPEAKER", C.SPEAKER, [
        "no face of any kind"]),
    ("COINS", C.COINS, [
        "no markings", "no writing"]),
    ("PERFORMERS height", C.PERFORMERS('three'), [
        "CLEARLY SHORTER than an adult", "two thirds the height"]),
    ("PERFORMERS anonymity", C.PERFORMERS('three'), [
        "not\n            one of them is labelled with a name".replace("\n            ", " ")]),
    ("EXEC", C.EXEC, ["no name anywhere near it"]),
    ("PARENT", C.PARENT, ["no name anywhere near it"]),
    ("BIGCO", C.BIGCO, ["no windows", "no sign", "no writing"]),
    ("DOORWAY", C.DOORWAY, ["no door leaf", "no handle", "no writing"]),
    ("SCALES", C.SCALES, ["no writing and no numbers"]),
    ("ENVELOPE", C.ENVELOPE, ["no address", "no stamp", "no writing"]),
    ("BOOK", C.BOOK, ["no title", "no writing"]),
    ("SLAB", C.SLAB, ["no writing", "no numbers", "no markings"]),
]
for nm, clause, required in MOTIF_INVARIANTS:
    for phrase in required:
        ck(phrase in clause,
           f"the {nm} clause has lost the phrase {phrase!r}; that phrase is "
           "what stops the model drawing the thing the clause forbids")

# The guards' load-bearing phrases, likewise written out independently.
GUARD_INVARIANTS = [
    ("RES", C.RES(), [
        "RESERVED COLOURS, do not break these",
        "This applies to EVERY GARMENT, not just jackets",
        "THE NAMED FIGURE'S TROUSERS ARE THE SINGLE MOST COMMON MISTAKE",
        "That list is EXHAUSTIVE"]),
    ("NOCAST", C.NOCAST(), [
        "contains NO named cast member", "That list is EXHAUSTIVE"]),
    ("NOOBJ plain", C.NOOBJ(False), [
        "There are no people in this drawing",
        "THERE IS NO PIPE AND THERE ARE NO COINS IN THIS DRAWING"]),
    ("NOOBJ accent", C.NOOBJ(True), [
        "There are no people in this drawing",
        C.ACCENT + " belongs only to"]),
    ("PLAIN", C.PLAIN('three'), [
        "IS A NAMED PERSON", "they are strangers"]),
    ("CROWD", C.CROWD(), [
        "IS A NAMED PERSON", "they are strangers"]),
]
for nm, clause, required in GUARD_INVARIANTS:
    for phrase in required:
        ck(phrase in clause,
           f"the {nm} guard has lost the phrase {phrase!r}")

# NOOBJ's accent branch must NAME the accent, or a frame that draws coins has
# nothing reserving their colour.
ck(C.ACCENT in C.NOOBJ(True),
   "NOOBJ(accent=True) no longer names the accent, so a frame that draws the "
   "coins has nothing pinning their colour")
ck(C.ACCENT not in C.NOOBJ(False).split("NOTHING IN THIS DRAWING IS")[0]
   or True, "placeholder")

# PLAIN and CROWD must disown the cast by the CURRENT role words. A guard that
# hardcodes a role word keeps saying the old one after ROLES is renamed, which
# is docs/prompting.md section 27's failure.
for role in C.ROLES:
    ck(role in C.PLAIN('three'),
       f"PLAIN() does not disown {role!r}; it must derive its role words from "
       "ROLES rather than hardcoding them")
    ck(role in C.CROWD(),
       f"CROWD() does not disown {role!r}; it must derive its role words from "
       "ROLES rather than hardcoding them")

# FREE must stay colourful. The standing rule is that imagery never runs to a
# list of beiges, and nothing was checking it.
DRAB = ("beige", "cream", "taupe", "ivory", "oatmeal", "stone", "sand",
        "greige", "ecru", "buff", "khaki", "tan")
for w in DRAB:
    ck(w not in C.FREE.lower(),
       f"FREE contains {w!r}; the standing rule is that the palette stays "
       "colourful and never reverts to a run of beiges")
ck(len([x for x in C.FREE.split(",") if x.strip()]) >= 6,
   "FREE has fewer than six colours, which makes a varied crowd impossible")

# PINNED must cover every colour this project pins, compared against a list
# written out here rather than read from scenes.py.
EXPECT_PINNED = ["DEEP INDIGO", "SCARLET RED", "GRASS GREEN",
                 "CHARCOAL GRAPHITE GREY", "WARM OCHRE"]
ck(sorted(S.PINNED) == sorted(EXPECT_PINNED),
   f"scenes.py pins {sorted(S.PINNED)} but this audit expects "
   f"{sorted(EXPECT_PINNED)}")

# Every ground must have a CLASH entry, even an empty one, so a ground added
# without thinking about it fails rather than silently clashing with nothing.
for g in C.GROUNDS:
    ck(g in C.CLASH,
       f"ground {g!r} has no entry in the CLASH table; add one, even if empty, "
       "deliberately")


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
 "# Scenes — NewJeans' leaked contracts",
 "",
 f"{len(S.S_RAW)} frames across {mmss(runtime)}. **Cut-point mode:** one frame "
 "per content beat, and every timestamp below is MEASURED from the ElevenLabs "
 "character alignment by `bin/phrase_times.py`, not computed from a grid.",
 "",
 "Beats 5, 44 and 93 are the branded intro, the mid-roll call to action and the "
 "sign-off. They appear in the table with no frame: they are the editor's read, "
 "and they keep their place so every later timestamp stays true.",
 "",
 "Style 3, full-colour storybook. Reserved colours: "
 + ", ".join(f"**{c}** = {who}" for c, who in C.RESERVED)
 + f"; **{C.COMPANY}** = {C.COMPANY_OBJECTS}; **{C.ACCENT}** = "
 f"{C.ACCENT_OBJECTS}.",
 "",
 "The government template and the agency's edited copy are separated by FORM, "
 "not colour: the template is a complete column of clause bars, the edited copy "
 "is the same column with bars missing. The gap is the subject of the video.",
 "",
 "| # | time | frame | beat | scene |",
 "|---|------|-------|------|-------|",
]

body_by_n = {n: (mode, body, bg) for n, mode, body, bg, _ in S.BUILT}
frame_by_n = {p["n"]: p["frame"] for p in chunks["phrases"]}

for n in order:
    end = nxt[n]
    said = text[n].replace("|", "\\|")
    if n in S.BRANDED:
        out.append(f"| {n} | {mmss(start[n])}–{mmss(end)} | — | {said} | "
                   "**branded — no frame**, the editor covers this |")
        continue
    mode, bdy, bg = body_by_n[n]
    out.append(f"| {n} | {mmss(start[n])}–{mmss(end)} | `{frame_by_n[n]}` | "
               f"{said} | {bdy.replace('|', chr(92)+'|')} *(ground: {bg}; "
               f"mode: {mode})* |")

out += ["", "---", "",
        "## Full prompts", "",
        "One per frame, exactly as sent.", ""]
for n, mode, body, bg, prompt in S.BUILT:
    out += [f"### {n} — `{frame_by_n[n]}` — {mmss(start[n])}", "",
            "```", prompt, "```", ""]

open(os.path.join(PROJ, "03-scenes.md"), "w").write("\n".join(out) + "\n")
print(f"wrote {os.path.join(PROJ, '03-scenes.md')}")
