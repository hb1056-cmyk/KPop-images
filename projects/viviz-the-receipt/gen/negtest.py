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
 ("a ground stops clashing with magenta", CLAUSES,
  '"pale dusty rose":      ["DEEP MAGENTA", "SCARLET RED"],',
  '"pale dusty rose":      ["SCARLET RED"],'),
 ("a ground stops clashing with gold", CLAUSES,
  '"pale primrose yellow": ["MUTED GOLD", "WARM OCHRE"],',
  '"pale primrose yellow": ["WARM OCHRE"],'),
 ("peach forgets gold", CLAUSES,
  '"pale peach":           ["SCARLET RED", "MUTED GOLD", "WARM OCHRE"],',
  '"pale peach":           ["SCARLET RED", "WARM OCHRE"],'),
 ("a ground is added with no clash entry", CLAUSES,
  '"pale primrose yellow", "pale peach"]',
  '"pale primrose yellow", "pale peach", "pale mauve"]'),

 # --- the palette must stay inside the measured predicate registry ---------
 ("a reserved colour is renamed to one with no predicate", CLAUSES,
  '("DEEP MAGENTA", f"the group this scene names as {ROLES[0]}")',
  '("BRIGHT PERIWINKLE", f"the group this scene names as {ROLES[0]}")'),
 ("the company colour is renamed to one with no predicate", CLAUSES,
  'COMPANY = "CHARCOAL GRAPHITE GREY"', 'COMPANY = "SOFT GRAPHITE"'),
 ("the receipt accent is renamed to one with no predicate", CLAUSES,
  'RECEIPT_ACCENT   = "SCARLET RED"', 'RECEIPT_ACCENT   = "BURNT SIENNA"'),
 ("check_frames loses the magenta predicate", CHECKER,
  "'DEEP MAGENTA':magenta,", ""),

 # --- the guards -----------------------------------------------------------
 ("RES stops reserving the cast colours", CLAUSES,
  '"RESERVED COLOURS, do not break these: "',
  '"Colour suggestions: "'),
 ("RES stops governing trousers", CLAUSES,
  "This applies to EVERY GARMENT, not just jackets",
  "This applies to jackets"),
 ("NOCAST stops naming the closed list", CLAUSES,
  "contains NO named group", "contains no particular group"),
 ("NOOBJ stops denying an absent prop", CLAUSES,
  'out += (f"THERE IS NO {key.upper()} IN THIS DRAWING, and NOTHING "',
  'out += (f"there might be no {key.upper()} in this drawing, and NOTHING "'),
 ("NOOBJ's present branch stops naming the accent colour", CLAUSES,
  'out += (f"{colour} belongs only to {ACCENT_OBJECTS[key]}, which "',
  'out += (f"This scene "'),
 ("PLAIN stops disowning the named cast", CLAUSES,
  "BELONGS TO A NAMED GROUP", "IS A GROUP MEMBER"),
 ("PLAIN hardcodes a role word instead of deriving it from ROLES", CLAUSES,
  '"particular they are " + _notthem() + " - they are strangers. "',
  '"particular they are " + "NOT The Boyz in grass green" + " - they are strangers. "'),

 # --- the cut list and the scene list --------------------------------------
 ("a scene is dropped", SCENES, "(2, 'res',", "(2222, 'res',"),
 ("a branded beat is given a scene", SCENES,
  "BRANDED = [5, 42, 69]", "BRANDED = [42, 69]"),
 ("a branded beat is added that has no beat", SCENES,
  "BRANDED = [5, 42, 69]", "BRANDED = [5, 42, 69, 99]"),
 ("chunks and scenes disagree about branded", CHUNKS,
  '"branded": [\n    5,\n    42,\n    69\n  ]', '"branded": [\n    5,\n    42\n  ]'),
 ("the frame count in chunks drifts", CHUNKS,
  '"frames": 66', '"frames": 65'),

 # --- mode consistency -----------------------------------------------------
 ("a res scene is mislabelled nocast", SCENES,
  "(46, 'res',", "(46, 'nocast',"),
 ("a nocast scene is mislabelled res", SCENES,
  "(36, 'nocast',", "(36, 'res',"),
 ("a noobj scene is given figures", SCENES,
  "(6, 'noobj',\n f\"{C.SCALE} stands centred on the ground line:",
  "(6, 'noobj',\n f\"One small plain figure stands beside {C.SCALE} on the ground line:"),
 ("a noobj scene draws an accent object without its colour being reserved "
  "anywhere else failing", SCENES,
  "(35, 'noobj',\n \"One single flat WHITE heart-shaped speech-bubble shape is pushed aside by \"",
  "(35, 'nocast',\n \"One single flat WHITE heart-shaped speech-bubble shape is pushed aside by \""),
 ("a nocast scene wears a reserved cast colour", SCENES,
  "(36, 'nocast',\n \"One small plain figure pushes with both mitten hands against a plain \"",
  "(36, 'nocast',\n \"One small plain figure in a DEEP MAGENTA jacket pushes with both mitten hands against a plain \""),

 # --- counts, names and words ----------------------------------------------
 ("a scene names a real person", SCENES,
  "(51, 'res',\n f\"{C.YOUNHA(' walking away from a single separate building,",
  "(51, 'res',\n f\"Younha, {C.YOUNHA(' walking away from a single separate building,"),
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
 ("accents_in stops reading the accent colours", SCENES,
  'return {k for k, colour in C.ACCENTS.items() if colour in body}',
  'return set()'),

 # --- the central motifs ----------------------------------------------------
 ("the receipt loses its unchanged-every-time guarantee", CLAUSES,
  "must be drawn the same way, unchanged", "may be drawn differently each time"),
 ("LABEL stops requiring exact spelling", CLAUSES,
  "legible and spelled EXACTLY as ", "legible and spelled roughly as "),
 ("LABEL stops forbidding other text", CLAUSES,
  "this is the ONLY text ", "there may also be other text "),
 ("a beat gains an invented, unquoted text label", SCENES,
  "    67: [(\"newspaper headline\", \"UNPAID SETTLEMENT\")],\n}",
  "    67: [(\"newspaper headline\", \"UNPAID SETTLEMENT\")],\n"
  "    2: [(\"the looming contract\", \"MADE UP\")],\n}"),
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
