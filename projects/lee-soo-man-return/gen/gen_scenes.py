#!/usr/bin/env python3
"""Audit the scene table, then write 03-scenes.md. Refuses to write on any failure.

    python3 gen/gen_scenes.py            # audit + write
    python3 gen/gen_scenes.py --audit    # audit only

Every check in here exists because the thing it checks for actually happened on
a previous project. The ones worth knowing about before changing anything:

  * THE SHARED CLAUSES ARE RE-EXTRACTED FROM THE PARENT AND COMPARED, rather
    than trusted to a comment saying they were copied. A clause that drifts by
    one word stops being the same clause while still looking like it.
  * FREE IS ASSERTED **DIFFERENT** FROM THE PARENT'S. It is the one shared
    clause this project deliberately replaced, because the inherited value is
    six near-identical beiges and the editor's standing rule is that the
    imagery must be colourful. Asserting the difference is what stops a later
    re-splice quietly reverting it.
  * WORD SCANS RUN OVER AUTHORED() TEXT, which is the scene body with every
    clause constant subtracted first, longest match first. Without that
    subtraction a scan fires on the clause that FORBIDS the thing it is looking
    for, and the audit passes or fails for the wrong reason - the trap this
    project's parent hit twice.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(PROJ))
PARENT = os.path.join(os.path.dirname(PROJ), "shinee-reference-problem", "gen",
                      "clauses.py")
sys.path.insert(0, HERE)

import clauses as C
import scenes as S

FAILS = []


def ck(cond, msg):
    if not cond:
        FAILS.append(msg)
    return cond


def norm(s):
    return " ".join(s.split())


def extract(path, var):
    """One top-level definition, verbatim, from its first line to the next."""
    src = open(path).read()
    pat = (rf'^(?:def {var}\(|{var}\s*=).*?'
           rf'(?=^(?:[A-Z_][A-Za-z0-9_]*\s*=|def |#|\Z))')
    m = re.search(pat, src, re.M | re.S)
    return m.group(0).rstrip() if m else None


# ---------------------------------------------------------------------------
# A. the shared block
# ---------------------------------------------------------------------------
SHARED = ["FIG", "NEAR", "NOWORDS", "SPARSE", "BUILDING", "COUNT_NEIGHBOURS",
          "FB", "ROWOF", "COUNTED"]
MINE = os.path.join(HERE, "clauses.py")

for name in SHARED:
    a, b = extract(PARENT, name), extract(MINE, name)
    ck(a is not None, f"{name} not found in the parent clauses.py")
    ck(b is not None, f"{name} not found in this project's clauses.py")
    if a and b:
        ck(a == b, f"{name} has DRIFTED from the parent's version - it is "
                   "supposed to be byte-identical. Re-splice it with "
                   "gen/splice.py rather than editing it here.")

_pf, _mf = extract(PARENT, "FREE"), extract(MINE, "FREE")
ck(_pf is not None and _mf is not None, "FREE missing from one of the two files")
if _pf and _mf:
    ck(_pf != _mf,
       "FREE is byte-identical to the parent's. That is the six-beige list the "
       "editor's standing rule rules out, so a re-splice has reverted it. "
       "Restore the colourful list in clauses.py.")
    ck("beige" not in C.FREE and "oatmeal" not in C.FREE and "taupe" not in C.FREE,
       f"FREE has drifted back toward neutrals: {C.FREE}")

# ---------------------------------------------------------------------------
# B. the scene table against the measured cut list
# ---------------------------------------------------------------------------
chunks = json.load(open(os.path.join(PROJ, "03-chunks.json")))
beats = {p["n"]: p for p in chunks["phrases"]}
ck(chunks["mode"] == "phrase-driven",
   f"03-chunks.json says mode={chunks['mode']!r}; this project is cut on the "
   "audio, not on a grid, so a grid mode here means the wrong tool built it")

want = [n for n in beats if n not in S.BRANDED]
have = [n for n, *_ in S.BUILT]
ck(have == sorted(want),
   f"scene numbers do not match the cut list: {len(have)} scenes against "
   f"{len(want)} non-branded beats")
for n in S.BRANDED:
    ck(n not in [x[0] for x in S.BUILT],
       f"beat {n} is a branded span and must have NO scene - "
       "docs/prompting.md section 6b")
    ck(n in beats, f"branded beat {n} is missing from the cut list entirely; it "
                   "has to stay in the list or every timestamp after it is wrong")

# ---------------------------------------------------------------------------
# C/D. grounds
# ---------------------------------------------------------------------------
# THE CLASH TABLE ITSELF HAS TO BE AUDITED. The first version of this check read
# C.CLASH, which is the same table bgof() reads, so emptying an entry made the
# generator stop substituting AND made the check stop objecting - the audit could
# not disagree with the thing it was auditing. negtest caught it. The expected
# table is therefore written out here independently, and the two are compared.
EXPECT_CLASH = {
    "soft sky blue":        ["DEEP INDIGO"],
    "pale dusty rose":      ["SCARLET RED"],
    "soft lavender":        ["DEEP INDIGO"],
    "pale aqua":            ["GRASS GREEN"],
    "pale primrose yellow": ["WARM OCHRE"],
    "pale apricot":         ["WARM OCHRE", "SCARLET RED"],
}
ck(C.CLASH == EXPECT_CLASH,
   "clauses.py's CLASH table no longer matches the one this audit expects. A "
   "missing entry stops a ground being substituted and would put a figure on "
   "its own colour. If the palette genuinely changed, change EXPECT_CLASH in "
   "the same commit and say why.")

for n, mode, body, bg, text in S.BUILT:
    drawn = S._colours_in(body)
    bad = [c for c in drawn if c in EXPECT_CLASH.get(bg, [])]
    ck(not bad, f"scene {n}: {bg} ground under {bad} - a figure or object on a "
                "ground it can be confused with (docs/prompting.md 20)")
    ck(f"THE {bg.upper()} BACKGROUND IS EDGE-TO-EDGE" in text,
       f"scene {n}: the full-bleed clause does not name {bg}, so the frame "
       "contradicts its own stated background")
    ck(text.count("BACKGROUND IS EDGE-TO-EDGE") == 1,
       f"scene {n}: more than one full-bleed clause")
    ck(bg in C.GROUNDS, f"scene {n}: {bg} is not one of the six grounds")
    ck(bg in EXPECT_CLASH, f"scene {n}: {bg} has no clash entry at all")

ck(len({b[3] for b in S.BUILT}) == len(C.GROUNDS),
   "the rotation has collapsed - not every ground is in use")

# ---------------------------------------------------------------------------
# E. the reserved-colour guard matches the scene's actual content
# ---------------------------------------------------------------------------
FIGURE_WORDS = ("figure", "figures")
for n, mode, body, bg, text in S.BUILT:
    named = S._colours_in(body)
    cast = [c for c in C.RESERVED_NAMES if c in body]
    has_people = any(w in body for w in FIGURE_WORDS)
    if mode == 'res':
        ck(cast, f"scene {n} uses the RES guard but names no cast colour")
        ck("RESERVED COLOURS, do not break these" in text,
           f"scene {n}: RES clause missing")
    elif mode == 'nocast':
        ck(not cast, f"scene {n} uses the NOCAST guard but names {cast} - "
                     "NOCAST says in as many words that no figure wears a cast "
                     "colour, so the prompt would contradict itself")
        ck("contains NO named cast member" in text,
           f"scene {n}: NOCAST clause missing")
        ck(has_people, f"scene {n} uses NOCAST but draws no figures; a "
                       "figure-free scene needs NOOBJ instead")
    else:
        ck(not has_people,
           f"scene {n} uses a NOOBJ guard but its body mentions figures")
        ck("There are no people in this drawing" in text,
           f"scene {n}: NOOBJ clause missing")
        DENIAL = "THERE IS NO PIPE AND THERE ARE NO COINS IN THIS DRAWING"
        if mode == 'noobj+':
            # The two branches of NOOBJ are the whole point of the argument, so
            # the audit checks the TEXT and not just the mode. Forcing the
            # branch to False left every pipe frame carrying the clause that
            # says there is no pipe, and the first version of this check could
            # not see it because both branches still contain the NOOBJ opener.
            ck(DENIAL not in text,
               f"scene {n} draws the accent but carries the clause that says "
               "there is no pipe and there are no coins - the prompt "
               "contradicts itself")
            ck(f"{C.ACCENT} belongs only to" in text,
               f"scene {n} draws the accent but does not reserve it")
            ck(C.ACCENT in body,
               f"scene {n} uses NOOBJ(accent=True) but draws nothing in "
               f"{C.ACCENT}, so the clause names an object the frame does not "
               "contain - and a clause that names an object makes the model "
               "draw it")
        else:
            ck(DENIAL in text,
               f"scene {n} is a figure-free frame with no accent in it and "
               "must carry the positive denial of the pipe and the coins; "
               "without it an unpinned object takes the accent colour")
            ck(C.ACCENT not in body,
               f"scene {n} uses NOOBJ(accent=False), which states positively "
               f"that nothing in the frame is {C.ACCENT}, but the body draws "
               "something in it")
    # Exactly one guard, never two.
    guards = sum(k in text for k in ("RESERVED COLOURS, do not break these",
                                     "contains NO named cast member",
                                     "There are no people in this drawing"))
    ck(guards == 1, f"scene {n} carries {guards} reserved-colour guards, not one")

# The guards are only guards while they still contain the sentences that do the
# work. Each of these was UNCAUGHT by the first version of negtest: the mode
# checks above confirm the right clause is attached, and said nothing about
# whether the clause still means anything.
_res, _nocast, _crowd, _plain = C.RES(), C.NOCAST(), C.CROWD(), C.PLAIN("two")
ck("This applies to EVERY GARMENT, not just jackets" in _res,
   "RES no longer binds trousers and shoes. That hole shipped once already: a "
   "named figure wore ANOTHER named figure's reserved colour on its trousers, "
   "in a scene that character is not even in (docs/prompting.md 14).")
ck("That list is EXHAUSTIVE" in _res,
   "RES no longer states the free list is closed. 'such as' is an invitation, "
   "and the first frame of a previous set came back with the crowd wearing all "
   "three cast colours (docs/prompting.md 18).")
for c in C.RESERVED_NAMES:
    ck(c.lower() in _nocast,
       f"NOCAST no longer names {c}, so a crowd frame does not forbid it")
    ck(c.lower() in _plain, f"PLAIN no longer names {c}")
    ck(c.lower() in _crowd, f"CROWD no longer names {c}")
ck("NONE OF THESE FIGURES IS A NAMED PERSON" in _crowd,
   "CROWD no longer disowns the cast, so a row of strangers can read as the "
   "named figures")
ck("NONE OF THESE" in _plain and "IS A NAMED PERSON" in _plain,
   "PLAIN no longer disowns the cast. The denial is the whole clause: "
   "without 'NONE OF THESE' in front of it the sentence asserts the "
   "opposite of what it is for.")
ck("absolutely NO Lorem ipsum" in C.SHEET,
   "SHEET has lost the Lorem ipsum ban. The generic 'no readable writing' "
   "wording does NOT stop it - a letter drawn large came back twice with "
   "legible text, once as clean Lorem ipsum, because the model treats it as "
   "texture for a document rather than as writing (docs/prompting.md 25).")

# ---------------------------------------------------------------------------
# F. AUTHORED(): the body with every clause subtracted
# ---------------------------------------------------------------------------
CLAUSE_TEXT = sorted(
    [C.FIG, C.NEAR, C.NOWORDS, C.SPARSE, C.BUILDING, C.RES(), C.NOCAST(),
     C.NOOBJ(False), C.NOOBJ(True), C.FOUNDER, C.YOUNGER, S.YOUNG_FOUNDER,
     S.CHILD_FOUNDER, C.BIGCO, C.SMALLCO, C.PIPE, C.COINS, C.SHEET, C.BOARD,
     C.STAGE, C.RISE, C.LAND, C.CAMERAS, C.DOORWAY, S.SCREEN, S.MIC]
    + [C.PERFORMERS(w) for w in ("one", "two", "three", "four", "five", "six",
                                 "nine", "fifteen")]
    + [C.PLAIN(w) for w in ("one", "two", "three")]
    + [C.CROWD()] + [C.FB(g) for g in C.GROUNDS],
    key=len, reverse=True)


def AUTHORED(text):
    """Scene prose with the clause library removed, longest match first.

    A word scan that runs over the WHOLE prompt fires on the clauses, not on
    the authoring: SPARSE legitimately contains "trophy", RES contains every
    cast colour, and NOOBJ contains the word "pipe" precisely in order to
    forbid it. Subtracting the clauses first is what makes a scan mean
    something about what was authored.
    """
    out = norm(text)
    for c in CLAUSE_TEXT:
        out = out.replace(norm(c), " ")
    return norm(out)


# ---------------------------------------------------------------------------
# G. separations
# ---------------------------------------------------------------------------
script = open(os.path.join(PROJ, "01-script.txt")).read().lower()

# You Can Build the Dream. You Just Cant Own It (Min Hee-jin vs HYBE) is the one
# shipped neighbour: it shares HYBE, Bang Si-hyuk and an ownership fight, and its
# closing thesis is "you can build the dream, you just cannot own it". A video
# about the founder of SM losing SM can arrive at that sentence without trying.
SIB_THESIS = ("min hee-jin", "min hee jin", "ador", "newjeans' label",
              "build the dream", "cannot own it", "cannot own what",
              "who actually owns", "never hers to keep", "never his to keep")
for t in SIB_THESIS:
    ck(t not in script,
       f"01-script.txt contains {t!r}, which belongs to the shipped Min "
       "Hee-jin video. This story is about what a METHOD is worth once the "
       "company is gone, not about who owns what you build.")

# exo-blueprint-problem owns 'blueprint' as a named mechanism and it has been
# banned outright since.
for t in ("blueprint",):
    ck(t not in script, f"01-script.txt contains {t!r}, which is owned by "
                        "exo-blueprint-problem and banned")

authored_all = " ".join(AUTHORED(t) for *_, t in S.BUILT).lower()
for t in ("blueprint", "min hee-jin", "ador"):
    ck(t not in authored_all, f"the authored scene prose contains {t!r}")

# The repeat-subject diff, re-run on every build rather than trusted to a note.
SUBJECT_TERMS = ("lee soo-man", "soo-man", "like planning", "a2o", "ct planning",
                 "align partners", "kakao", "kim beom-su", "sm 3.0",
                 "culture technology", "kintex", "soulite", "zalpha",
                 "blooming grace", "yoo young-jin")
projects = os.path.join(os.path.dirname(PROJ))
for other in sorted(os.listdir(projects)):
    if other == os.path.basename(PROJ):
        continue
    f = os.path.join(projects, other, "01-script.txt")
    if not os.path.exists(f):
        continue
    txt = open(f, errors="replace").read().lower()
    for t in SUBJECT_TERMS:
        if t in txt:
            # Yoo Young-jin is genuinely in shinee-songs-keep-coming-back as a
            # songwriter credit, which is a different claim about a different
            # thing and is allowed.
            if (other, t) == ("shinee-songs-keep-coming-back", "yoo young-jin"):
                continue
            FAILS.append(f"REPEAT SUBJECT: projects/{other} already says {t!r}")

# ---------------------------------------------------------------------------
# H. the frame check must actually cover this project's colours
# ---------------------------------------------------------------------------
checker_path = os.path.join(ROOT, "bin", "check_frames.py")
checker = open(checker_path).read()
_oo = re.search(r'OCHRE_OBJECTS = \(([^)]*)\)', checker)
ck(_oo is not None, "check_frames.py has no OCHRE_OBJECTS tuple")
if _oo:
    inner = _oo.group(1)
    ck("WARM OCHRE pipe" in inner and "WARM OCHRE coin disc" in inner,
       "check_frames.py's OCHRE_OBJECTS does not name this project's ochre "
       "objects (the pipe and the coin discs), so the accent colour would be "
       "required in no frame and tested in none. Scoped to the tuple on "
       "purpose: an explanatory COMMENT mentioning the pipe once satisfied a "
       "whole-file scan on the previous project, which is the audit answering "
       "its own comment.")
# MATCHED WITH THE COLON, which is how the registry actually spells an entry
# ('DEEP INDIGO':indigo). The first version looked for "'DEEP INDIGO'" alone and
# a rename to 'DEEP INDIGO BLUE' satisfied it as a SUBSTRING, so four separate
# perturbations that removed a predicate outright went uncaught.
_reg = re.search(r'return \{(.*?)\}\[name\]', checker, re.S)
ck(_reg is not None, "cannot find pred()'s predicate registry in check_frames.py")
_registry = _reg.group(1) if _reg else ""
for name in C.RESERVED_NAMES + [C.COMPANY]:
    ck(f"'{name}':" in _registry,
       f"check_frames.py's pred() has no predicate registered for {name}, so "
       "the frame check would silently test nothing while still printing a "
       "cast line. Scoped to the registry on purpose: the file carries a "
       "second table of confusable colours that spells the same names, and a "
       "whole-file search was satisfied by it after the predicate itself had "
       "been renamed away.")

# ---------------------------------------------------------------------------
# I/J/K. prompts, counts, uniqueness
# ---------------------------------------------------------------------------
texts = [t for *_, t in S.BUILT]
ck(len(texts) == len(set(texts)),
   f"{len(texts) - len(set(texts))} scene prompts are byte-identical to another "
   "scene's - two frames would be the same picture")

for n, mode, body, bg, text in S.BUILT:
    ck("no readable writing" in text or "no words anywhere" in text.lower()
       or C.NOWORDS in text, f"scene {n}: no word whitelist")
    ck(len(text) < 12000, f"scene {n}: prompt is {len(text)} chars, too long")

# Counts above ten must be split into two groups - restating the number harder
# does not work (docs/prompting.md 17).
for n, mode, body, bg, text in S.BUILT:
    for m in re.finditer(r'exactly (\w+) (?:CHILD-SIZED |small plain )?figure', body):
        word = m.group(1)
        # "nine" is in the list although docs/prompting.md puts the threshold
        # at "about ten": nine is the largest count left in this set after the
        # two twenty-four-figure frames were made deliberately uncounted, it is
        # spoken in the narration, and it IS split into five plus four - so the
        # rule has something real to protect. Without it the check would be
        # live code guarding nothing.
        if word in ("nine", "ten", "eleven", "twelve", "thirteen", "fourteen",
                    "fifteen", "sixteen", "twenty"):
            # SCOPED TO THIS CALL ONLY. The first version took a flat 600-char
            # window, which on scene 2 ran straight into the NINE-figure group's
            # "a group of FIVE and a group of FOUR" - so removing the split from
            # the FIFTEEN went uncaught, satisfied by its neighbour's text.
            nxt = body.find("exactly ", m.end())
            seg = body[m.start():nxt if nxt > 0 else len(body)]
            ck("group of" in seg and "plus" in seg,
               f"scene {n} asks for {word} figures without splitting them into "
               "two groups; above about ten the model draws a plausible row "
               "rather than counting")

# PERFORMER_GROUP is the only clause allowed to draw performers without a count,
# and it has to say so out loud - otherwise "uncounted" becomes a way to dodge
# the split rule rather than a deliberate decision about two specific frames.
_pg = C.PERFORMER_GROUP("LARGE")
ck("no particular number" in _pg,
   "PERFORMER_GROUP no longer says that no count is intended, so it has become "
   "an uncounted crowd by omission rather than on purpose")
_uncounted = [n for n, _, b, _, _ in S.BUILT if "CLOSE-PACKED CLUSTER" in b]
ck(sorted(_uncounted) == [2, 131],
   f"PERFORMER_GROUP is used in {sorted(_uncounted)}; it is meant for exactly "
   "the two frames that ask for twenty-four figures at once (2 and 131). Every "
   "other performer group is counted.")

# Every drawn object has to name its own colour, or it takes a cast colour.
# THE COLOUR HAS TO SIT ON THE OBJECT, not merely somewhere in its sentence.
# The first version asked whether ANY pinned colour appeared anywhere in the
# description, and SCREEN kept passing after its panel lost its colour, because
# the WARM BROWN stand it sits on was still in the same string. So each object
# names the exact phrase that pins it.
PINS = {
    'BIGCO':   C.COMPANY + " building shape",
    'SMALLCO': C.COMPANY + " building shape",
    'PIPE':    C.ACCENT + " pipe",
    'COINS':   C.ACCENT + " round coin discs",
    'SHEET':   "WHITE rectangular sheet",
    'BOARD':   "WHITE and WARM BROWN squares",
    'STAGE':   "WARM BROWN stage platform",
    'RISE':    "BLACK line",
    'LAND':    "PALE SAGE landmass shape",
    'CAMERAS': "WARM BROWN box shapes",
    'DOORWAY': "WARM BROWN frame",
}
for name, pin in PINS.items():
    t = getattr(C, name)
    ck(pin in t, f"{name} no longer pins its own colour - expected the phrase "
                 f"{pin!r}. An unpinned object takes a reserved cast colour "
                 "whenever nothing else in the frame is using it.")
for name, pin in (('SCREEN', "WHITE screen panel"), ('MIC', "BLACK microphone")):
    ck(pin in getattr(S, name),
       f"{name} no longer pins its own colour - expected {pin!r}")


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
        "# Scene doc — The Father of K-pop Lost His Company. Now He's Back.",
        "",
        "**Style:** [Style 3](../../styles/style-3.md) — full-colour storybook",
        "**Scene mode:** cut on the audio — one frame per content beat, each "
        "with its own measured timestamp. **NOT the 10s fixed grid** the other "
        "Kpop All Day projects use.",
        f"**Runtime:** {rt:.2f}s ({mmss(rt)}) · **{len(S.BUILT)} frames** · "
        f"holds 1.2s–18.8s, median 9.1s",
        "",
        "Timestamps are MEASURED from `02-alignment.json` by "
        "`bin/phrase_times.py`, not computed from a grid, so each frame turns "
        "over when the narration does. Boundaries live in `03-cuts.txt`, which "
        "may only re-break the script and never reword it — `phrase_times.py` "
        "asserts that against `01-script-tagged.txt` and refuses to run if they "
        "disagree.",
        "",
        "Generated by `gen/gen_scenes.py`, which refuses to build if any audit "
        "fails. Do not hand-edit; edit `gen/scenes.py`.",
        "",
        "---",
        "",
        "## Two spans have no frame, on purpose",
        "",
        f"| beat | span | what it is |",
        f"|---|---|---|",
    ]
    for n in S.BRANDED:
        b = beats[n]
        nxt = beats.get(n + 1)
        end = nxt["start"] if nxt else rt
        what = "channel intro" if n == 13 else "sign-off"
        out.append(f"| {n} | {mmss(b['start'])}–{mmss(end)} | {what} — branded, "
                   "the editor's own visuals |")
    out += [
        "",
        "Both stay in the cut list so every timestamp after them is still true. "
        "The preceding frame's hold runs through the gap. "
        "docs/prompting.md section 6b.",
        "",
        "## Mid-roll points",
        "",
        "The draft placed four mid-rolls against a 28-minute timing map that "
        "did not survive contact with the render — see `01-factcheck.md`. These "
        "are the real chapter boundaries, measured:",
        "",
    ]
    for n, label in ((41, "the second company"), (63, "the sale"),
                     (101, "the first exile"), (126, "the return"),
                     (155, "is it revenge")):
        out.append(f"- **{mmss(beats[n]['start'])}** (beat {n}) — {label}")
    out += [
        "",
        "## One line is perishable",
        "",
        "**Beat 100, at " + mmss(beats[100]["start"]) + ".** *\"Prosecutors "
        "appealed, and asked again for fifteen years. As this was recorded, the "
        "appeal verdict had not been delivered.\"* The Seoul High Court delivers "
        "Kim Beom-su's appeal verdict at **10:20am on 20 November 2026**. The "
        "line is true as recorded and will stay true, but it goes stale the "
        "moment the verdict lands. If this publishes on or after the twentieth, "
        "check the result and re-cut that one sentence. Nothing else in the "
        "script depends on it.",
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
        f"| {C.COMPANY} | {C.COMPANY_OBJECTS} | objects only, never a garment |",
        f"| {C.ACCENT} | {C.ACCENT_OBJECTS} | objects only, never a garment |",
        "",
        "The founder is **white-haired** from 1985 on and that is how the viewer "
        "finds him; beats 14–24 are 1952–1985, where a white-haired pop singer "
        "would be wrong, so those frames draw him with black hair and say "
        "outright that it is the same man younger. The **indigo jacket** carries "
        "the identity across the switch, and it is also the only part of it "
        "`bin/check_frames.py` can see.",
        "",
        "## Backgrounds",
        "",
        "Six grounds on rotation: " + ", ".join(C.GROUNDS) + ".",
        "",
        "**These are deliberately not the house list.** Every project up to "
        "`shinee-reference-problem` used *warm cream, sand beige, oatmeal, warm "
        "taupe, soft ivory, pale stone* — six near-identical neutrals. The "
        "standing rule is that the imagery must be colourful and not drab, so "
        "the grounds carry the colour and the crowd clothing stays quiet, which "
        "is the *not overly colourful* half of the same rule. Every ground is a "
        "pale **tint**: the lightness gap to the saturated cast colours is what "
        "keeps a figure readable on a coloured ground.",
        "",
        "A ground is substituted whenever it could be confused with a colour "
        "the scene actually draws, and the substitute alternates between two "
        "candidates on successive passes — a single fixed substitute is what "
        "collapsed the previous project's rotation into four byte-identical "
        "scene pairs.",
        "",
        "Ground usage: " + ", ".join(
            f"{g} ×{sum(1 for b in S.BUILT if b[3] == g)}" for g in C.GROUNDS),
        "",
        "## Recurring objects",
        "",
        "One verbatim description each, reused word for word, so the callbacks "
        "land. Every one names its own colour: an unpinned object takes a "
        "reserved cast colour whenever nothing else in the frame is using it.",
        "",
        "- **the large grey building** — SM, in 31 frames",
        "- **the small grey building** — Like Planning, then A2O",
        "- **the ochre pipe and the coin stacks** — the six percent",
        "- **the white sheet** — every contract in the story",
        "- **the game board** — the five-week takeover",
        "- **the climbing line** — the share price, then the chart position",
        "- **the ring of six cameras** — the 4DGS demonstration",
        "- **the empty doorway** — walking out, and the open audition",
        "",
        "---",
        "",
        "## PREAMBLE — paste this ahead of every scene",
        "",
        "> " + PREAMBLE,
        "",
        "This has held for 220+ consecutive frames. Do not drop it and do not "
        "shorten it: each clause blocks a specific failure that actually "
        "occurred. Expect the **first send in a fresh thread** to be the risky "
        "one and read that frame with particular care.",
        "",
        "---",
        "",
        "## SCENES",
        "",
    ]
    for i, (n, mode, body, bg, text) in enumerate(S.BUILT):
        b = beats[n]
        nxt = beats.get(n + 1)
        end = nxt["start"] if nxt else rt
        hold = end - b["start"]
        out += [
            f"**{n}. ({mmss(b['start'])})** · `{n:03d}_{int(b['start']//60)}"
            f"-{int(b['start'] % 60):02d}.png` · hold {hold:.1f}s"
            + ("  ·  *short punch beat — the editor may hold the previous frame "
               "through it instead*" if hold < 2.5 else ""),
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
    print(f"audit passed: {len(S.BUILT)} scenes, {len(SHARED)} shared clauses "
          "verified byte-identical, FREE verified divergent")
    if "--audit" in sys.argv:
        return
    path = os.path.join(PROJ, "03-scenes.md")
    open(path, "w").write(write())
    print(f"wrote {path} ({os.path.getsize(path):,} bytes)")


if __name__ == "__main__":
    main()
