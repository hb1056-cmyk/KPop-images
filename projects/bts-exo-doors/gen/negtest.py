#!/usr/bin/env python3
"""Perturb each audit and confirm it fires. A passing audit proves nothing.

    python3 gen/negtest.py

Every case breaks ONE thing and expects gen_scenes.py to exit non-zero. A case
that does not fail is an UNCAUGHT perturbation, meaning the audit aimed at it
is decorative. A case whose `find` is absent is MISPOINTED and tested nothing.

Files are restored in a finally, so an interrupted run leaves nothing edited.
"""
import os, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(PROJ))

CLAUSES = os.path.join(HERE, "clauses.py")
SCENES  = os.path.join(HERE, "scenes.py")
CHECKER = os.path.join(ROOT, "bin", "check_frames.py")
CHUNKS  = os.path.join(PROJ, "03-chunks.json")
FILES = [CLAUSES, SCENES, CHECKER, CHUNKS]

CASES = [
 # --- the spliced house block must stay the house block ---------------------
 ("FIG drifts by one word", CLAUSES,
  "two small black dot eyes", "two small black oval eyes"),
 ("SPARSE loses the flat-object rule", CLAUSES,
  "EVERY OBJECT IS DRAWN FLAT AND SIMPLE", "EVERY OBJECT IS DRAWN"),
 ("NOWORDS weakened", CLAUSES,
  "and no numbers.", "and no numbers, mostly."),
 ("NEAR loses a banned hue", CLAUSES, "scarlet, crimson,", "crimson,"),

 # --- FREE must stay divergent and colourful -------------------------------
 ("FREE reverts to a beige list", CLAUSES,
  'FREE = ("warm brown, deep olive, soft lilac, dusty plum, warm chocolate, pale sage")',
  'FREE = ("warm cream, sand beige, oatmeal, warm taupe, soft ivory, pale stone")'),

 # --- the clash table ------------------------------------------------------
 ("a ground stops clashing with indigo", CLAUSES,
  '"soft sky blue":        ["DEEP INDIGO", "PEARL AQUA BLUE"],',
  '"soft sky blue":        ["PEARL AQUA BLUE"],'),
 ("a ground stops clashing with gold", CLAUSES,
  '"pale primrose yellow": ["MUTED GOLD"],', '"pale primrose yellow": [],'),
 ("peach forgets gold", CLAUSES,
  '"pale peach":           ["CORAL RED", "MUTED GOLD"],',
  '"pale peach":           ["CORAL RED"],'),
 ("a ground is added with no clash entry", CLAUSES,
  '"pale primrose yellow", "pale peach"]',
  '"pale primrose yellow", "pale peach", "pale mauve"]'),

 # --- the palette must stay inside the measured predicate registry ---------
 ("a reserved colour is renamed to one with no predicate", CLAUSES,
  '("DEEP INDIGO",  f"the group this scene names as {ROLES[0]}")',
  '("BRIGHT PERIWINKLE",  f"the group this scene names as {ROLES[0]}")'),
 ("the company colour is renamed to one with no predicate", CLAUSES,
  'COMPANY = "CHARCOAL GRAPHITE GREY"', 'COMPANY = "SOFT GRAPHITE"'),
 ("the torii accent is renamed to one with no predicate", CLAUSES,
  'TORII_ACCENT    = "CORAL RED"', 'TORII_ACCENT    = "BURNT SIENNA"'),
 ("check_frames loses the indigo predicate", CHECKER,
  "'DEEP INDIGO':indigo,", ""),

 # --- the guards -----------------------------------------------------------
 ("RES stops reserving the cast colours", CLAUSES,
  '"RESERVED COLOURS, do not break these: "',
  '"Colour suggestions: "'),
 ("RES stops governing trousers", CLAUSES,
  "This applies to EVERY GARMENT, not just jackets",
  "This applies to jackets"),
 ("NOCAST stops naming the closed list", CLAUSES,
  "contains NO named group", "contains no particular group"),
 ("NOOBJ stops denying an absent gate", CLAUSES,
  'out += (f"THERE IS NO {key.upper()} IN THIS DRAWING, and NOTHING "',
  'out += (f"there might be no {key.upper()} in this drawing, and NOTHING "'),
 ("NOOBJ's present branch stops naming the accent colour", CLAUSES,
  'out += (f"{colour} belongs only to {ACCENT_OBJECTS[key]}, which "',
  'out += (f"This scene "'),
 ("PLAIN stops disowning the named cast", CLAUSES,
  "BELONGS TO A NAMED GROUP", "IS A GROUP MEMBER"),
 ("PLAIN hardcodes a role word instead of deriving it from ROLES", CLAUSES,
  '"particular they are " + _notthem() + " - they are strangers. "',
  '"particular they are " + "NOT BTS in grass green" + " - they are strangers. "'),

 # --- the cut list and the scene list --------------------------------------
 ("a scene is dropped", SCENES, "(2, 'noobj',", "(2222, 'noobj',"),
 ("a branded beat is given a scene", SCENES,
  "BRANDED = [9, 57, 96]", "BRANDED = [57, 96]"),
 ("a branded beat is added that has no beat", SCENES,
  "BRANDED = [9, 57, 96]", "BRANDED = [9, 57, 96, 99]"),
 ("chunks and scenes disagree about branded", CHUNKS,
  '"branded": [\n    9,\n    57,\n    96\n  ]', '"branded": [\n    9,\n    57\n  ]'),
 ("the frame count in chunks drifts", CHUNKS,
  '"frames": 93', '"frames": 92'),

 # --- mode consistency -----------------------------------------------------
 ("a res scene is mislabelled nocast", SCENES,
  "(3, 'res',", "(3, 'nocast',"),
 ("a nocast scene is mislabelled res", SCENES,
  "(53, 'nocast',", "(53, 'res',"),
 ("a noobj scene is given figures", SCENES,
  "(1, 'noobj',\n f\"Centred on the ground line stands {C.SCOREBOARD}, drawn large,",
  "(1, 'noobj',\n f\"One small plain figure stands beside {C.SCOREBOARD}, drawn large,"),
 ("a noobj scene draws an accent object without its colour being reserved "
  "anywhere else failing", SCENES,
  "(54, 'noobj',\n f\"Centred on the frame is {C.BTSDOOR}, drawn with no flag,",
  "(54, 'nocast',\n f\"Centred on the frame is {C.BTSDOOR}, drawn with no flag,"),
 ("a nocast scene wears a reserved cast colour", SCENES,
  "(37, 'nocast',\n f\"Beside {C.BIGHIT} stands one single stack of plain WHITE paper \"",
  "(37, 'nocast',\n f\"Beside {C.BIGHIT} and {C.RESERVED[0][0]} stands one single stack of plain WHITE paper \""),

 # --- counts, names and words ----------------------------------------------
 ("a scene asks for an unachievable exact count", SCENES,
  "exactly six figures in {C.RESERVED[1][0]} jackets, quiet neutral \"\n "
  "\"trousers and shoes, same plain heads as every other figure. On the right \"\n "
  "\"half stand the remaining six figures",
  "exactly twelve figures in {C.RESERVED[1][0]} jackets, quiet neutral \"\n "
  "\"trousers and shoes, same plain heads as every other figure. On the right \"\n "
  "\"half stand the remaining six figures"),
 ("a scene names a real person", SCENES,
  "(29, 'res',\n f\"On the right half of {C.MOONGATE} stand exactly three figures",
  "(29, 'res',\n f\"Kris, Luhan and Tao stand on the right half of {C.MOONGATE}, exactly three figures"),
 ("EXO_GROUP spreads to a beat not in GROUP_OK", SCENES,
  "GROUP_OK = {3, 23, 24}", "GROUP_OK = {3, 23}"),
 ("compose stops adding the words clause", SCENES,
  "{C.FIG} {guard_for(mode, body)} {words}", "{C.FIG} {guard_for(mode, body)}"),
 ("compose stops adding FIG", SCENES,
  "{C.SPARSE} {C.FIG} {guard_for(mode, body)}", "{C.SPARSE} {guard_for(mode, body)}"),
 ("compose stops adding SPARSE", SCENES,
  "no pattern. {C.SPARSE} {C.FIG}", "no pattern. {C.FIG}"),
 ("compose wires the wrong guard to res", SCENES,
  "if mode == 'res':\n        return C.RES()",
  "if mode == 'res':\n        return C.NOCAST()"),

 # --- the ground derivation ------------------------------------------------
 ("ground_for stops checking the clash table", SCENES,
  "if not set(C.CLASH.get(g, [])) & set(drawn):", "if True:"),
 ("PINNED drops the company colour", SCENES,
  "PINNED = C.RESERVED_NAMES + [C.COMPANY] + list(C.ACCENTS.values())",
  "PINNED = C.RESERVED_NAMES + list(C.ACCENTS.values())"),
 ("PINNED drops an accent", SCENES,
  "PINNED = C.RESERVED_NAMES + [C.COMPANY] + list(C.ACCENTS.values())",
  "PINNED = C.RESERVED_NAMES + [C.COMPANY]"),
 ("gates_in stops reading the gate constants", SCENES,
  'return {k for k, v in GATE_CONST.items() if v in body}',
  'return set()'),

 # --- the central motif ----------------------------------------------------
 ("BTSDOOR loses its no-frame guarantee", CLAUSES,
  "NO structure of any kind", "possibly some structure"),
 ("the torii is allowed a wall or fence", CLAUSES,
  "no wall or fence attached to", "a wall attached to"),
 ("LABEL stops requiring exact spelling", CLAUSES,
  "legible and spelled EXACTLY as ", "legible and spelled roughly as "),
 ("LABEL stops forbidding other text", CLAUSES,
  "this is the ONLY text ", "there may also be other text "),
 ("beat 91 gains a text label", SCENES,
  "GROUP_OK = {3, 23, 24}",
  "GROUP_OK = {3, 23, 24}\nTEXT_LABELS[91] = [('scrap of paper', 'TEST LYRIC')]"),
]


def run():
    r = subprocess.run([sys.executable, "gen_scenes.py", "--audit"],
                       capture_output=True, text=True, cwd=HERE)
    return r.returncode, (r.stdout + r.stderr)


def main():
    backup = tempfile.mkdtemp(prefix="negtest-")
    for f in FILES:
        shutil.copy2(f, os.path.join(backup, os.path.basename(f)))
    caught, uncaught, mispointed = 0, [], []
    try:
        rc, out = run()
        if rc != 0:
            sys.exit("the UNPERTURBED audit already fails; fix that first:\n" + out)
        for label, path, find, repl in CASES:
            src = open(path).read()
            if find == repl:
                mispointed.append(label + " (find == replace)")
                continue
            if find not in src:
                mispointed.append(label)
                continue
            try:
                open(path, "w").write(src.replace(find, repl, 1))
                rc, out = run()
                if rc != 0:
                    caught += 1
                else:
                    uncaught.append(label)
            finally:
                open(path, "w").write(src)
    finally:
        for f in FILES:
            shutil.copy2(os.path.join(backup, os.path.basename(f)), f)
        shutil.rmtree(backup, ignore_errors=True)

    print(f"caught {caught} of {len(CASES)} perturbations")
    if mispointed:
        print(f"\nMISPOINTED ({len(mispointed)}) - did not apply, tested nothing:")
        for m in mispointed:
            print("  *", m)
    if uncaught:
        print(f"\nUNCAUGHT ({len(uncaught)}) - the audit aimed at each is decorative:")
        for u in uncaught:
            print("  *", u)
    if not uncaught and not mispointed:
        print("\nevery perturbation was caught")
        sys.exit(0)
    sys.exit(1)


if __name__ == "__main__":
    main()
