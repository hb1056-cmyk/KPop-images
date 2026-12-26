#!/usr/bin/env python3
"""Perturb each audit and confirm it fires. A passing audit proves nothing.

    python3 gen/negtest.py

Every case breaks ONE thing and expects gen_scenes.py to exit non-zero. A case
that does not fail is an UNCAUGHT perturbation, meaning the audit aimed at it is
decorative. A case whose `find` is absent is MISPOINTED and tested nothing.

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
  '"soft sky blue":        ["DEEP INDIGO"],', '"soft sky blue":        [],'),
 ("a ground stops clashing with the accent", CLAUSES,
  '"pale primrose yellow": ["WARM OCHRE"],', '"pale primrose yellow": [],'),
 ("apricot forgets scarlet", CLAUSES,
  '"pale apricot":         ["WARM OCHRE", "SCARLET RED"],',
  '"pale apricot":         ["WARM OCHRE"],'),
 ("a ground is added with no clash entry", CLAUSES,
  '"pale primrose yellow", "pale apricot"]',
  '"pale primrose yellow", "pale apricot", "pale mint"]'),

 # --- the palette must stay inside the measured predicate registry ---------
 ("a reserved colour is renamed to one with no predicate", CLAUSES,
  '("DEEP INDIGO", f"the figure this scene names as {ROLES[0]}")',
  '("BRIGHT PERIWINKLE", f"the figure this scene names as {ROLES[0]}")'),
 ("the company colour is renamed to one with no predicate", CLAUSES,
  'COMPANY = "CHARCOAL GRAPHITE GREY"', 'COMPANY = "SOFT GRAPHITE"'),
 ("the accent is renamed to one with no predicate", CLAUSES,
  'ACCENT  = "WARM OCHRE"', 'ACCENT  = "BURNT SAFFRON"'),
 ("check_frames loses the indigo predicate", CHECKER,
  "'DEEP INDIGO':indigo,", ""),
 ("check_frames loses the coin needle this project uses", CHECKER,
  "'WARM OCHRE round coin disc', ", ""),
 ("check_frames loses the pipe needle", CHECKER,
  "'WARM OCHRE pipe', ", ""),

 # --- the guards -----------------------------------------------------------
 ("RES stops reserving the cast colours", CLAUSES,
  '"RESERVED COLOURS, do not break these: "',
  '"Colour suggestions: "'),
 ("RES stops governing trousers", CLAUSES,
  "This applies to EVERY GARMENT, not just jackets",
  "This applies to jackets"),
 ("NOCAST stops naming the closed list", CLAUSES,
  "contains NO named cast member", "contains no particular cast member"),
 ("NOOBJ stops denying the coins", CLAUSES,
  "THERE IS NO PIPE AND THERE ARE NO COINS IN THIS DRAWING",
  "There is probably no pipe in this drawing"),
 ("NOOBJ's accent branch stops naming the coins", CLAUSES,
  'f"{ACCENT} belongs only to {ACCENT_OBJECTS}, which this scene "',
  'f"This scene "'),
 ("PLAIN stops disowning the named cast", CLAUSES,
  "IS A NAMED PERSON", "IS A PERSON"),
 ("PLAIN hardcodes a role word instead of deriving it from ROLES", CLAUSES,
  '+ _notthem() + " - they are strangers. Their jackets take ordinary "',
  '+ "NOT the founder in deep indigo - they are strangers. Their jackets take ordinary "'),

 # --- the cut list and the scene list --------------------------------------
 ("a scene is dropped", SCENES, "(2, 'noobj',", "(2222, 'noobj',"),
 ("a branded beat is given a scene", SCENES,
  "BRANDED = [5, 44, 93]", "BRANDED = [44, 93]"),
 ("a branded beat is added that has no beat", SCENES,
  "BRANDED = [5, 44, 93]", "BRANDED = [5, 44, 93, 99]"),
 ("chunks and scenes disagree about branded", CHUNKS,
  '"branded": [\n    5,\n    44,\n    93\n  ]', '"branded": [\n    5,\n    44\n  ]'),
 ("the frame count in chunks drifts", CHUNKS,
  '"frames": 90', '"frames": 89'),

 # --- mode consistency -----------------------------------------------------
 ("a res scene is mislabelled nocast", SCENES,
  "(26, 'res',", "(26, 'nocast',"),
 ("a nocast scene is mislabelled res", SCENES,
  "(7, 'nocast',", "(7, 'res',"),
 ("a noobj scene is given figures", SCENES,
  "(1, 'noobj',\n f\"Centred on the ground line stands {C.SHEET}.",
  "(1, 'noobj',\n f\"One small plain figure stands beside {C.SHEET}."),
 ("a noobj scene draws the accent without the accent guard", SCENES,
  "(6, 'noobj',\n f\"Centred on the ground line stands {C.SHEET}.",
  "(6, 'noobj',\n f\"Beside {C.COINS} stands {C.SHEET}."),
 ("a coin scene loses its accent guard", SCENES,
  "(20, 'noobj_accent',", "(20, 'noobj',"),
 ("a scene with no coins claims the accent guard", SCENES,
  "(17, 'noobj',", "(17, 'noobj_accent',"),
 ("a nocast scene wears a reserved cast colour", SCENES,
  "(52, 'nocast',\n f\"On the left stands {C.SHEET}.",
  "(52, 'nocast',\n f\"On the left stands {C.EXEC} beside {C.SHEET}."),

 # --- counts, names and words ----------------------------------------------
 ("a scene asks for an unachievable exact count", SCENES,
  "{C.PERFORMERS('five', ' standing in a simple row, evenly spaced')}. \"\n "
  "\"The row of five is clearly shorter than the sheet is tall.\")",
  "{C.PERFORMERS('fifteen', ' standing in a simple row, evenly spaced')}. \"\n "
  "\"The row of five is clearly shorter than the sheet is tall.\")"),
 ("a scene names a real person", SCENES,
  "(66, 'res',\n f\"Centred on the ground line is {C.PERFORMERS('one', '')}",
  "(66, 'res',\n f\"Centred on the ground line is Danielle, {C.PERFORMERS('one', '')}"),
 ("a scene names the agency", SCENES,
  "(45, 'res',\n f\"Centred on the ground line stands {C.EXEC}",
  "(45, 'res',\n f\"The ADOR executive stands: {C.EXEC}"),
 ("compose stops adding NOWORDS", SCENES,
  "{guard_for(mode)} {C.NOWORDS}", "{guard_for(mode)}"),
 ("compose stops adding FIG", SCENES,
  "{C.SPARSE} {C.FIG} {guard_for(mode)}", "{C.SPARSE} {guard_for(mode)}"),
 ("compose stops adding SPARSE", SCENES,
  "no \"\n            f\"pattern. {C.SPARSE}", "no \"\n            f\"pattern."),
 ("compose wires the wrong guard to res", SCENES,
  "return {'res': C.RES, 'nocast': C.NOCAST,",
  "return {'res': C.NOCAST, 'nocast': C.NOCAST,"),

 # --- the ground derivation ------------------------------------------------
 ("ground_for stops checking the clash table", SCENES,
  "if not set(C.CLASH.get(g, [])) & set(drawn):", "if True:"),
 ("PINNED drops the company colour", SCENES,
  "PINNED = C.RESERVED_NAMES + [C.COMPANY, C.ACCENT]",
  "PINNED = C.RESERVED_NAMES + [C.ACCENT]"),
 ("PINNED drops the accent", SCENES,
  "PINNED = C.RESERVED_NAMES + [C.COMPANY, C.ACCENT]",
  "PINNED = C.RESERVED_NAMES + [C.COMPANY]"),

 # --- the central motif ----------------------------------------------------
 ("BARS lets an empty position be drawn as a dotted outline", CLAUSES,
  "no bar, no outline, no dotted line, no dashes", "no bar"),
 ("BARS stops forbidding writing on the bars", CLAUSES,
  "The bars carry no writing and no numbers",
  "The bars are plain"),
 ("the sheet is allowed to carry text", CLAUSES,
  "NO writing, NO text, NO letters", "a little writing, NO letters"),
 ("the clock is allowed numerals", CLAUSES,
  "ABSOLUTELY NO numerals", "small numerals"),
 ("the performers stop being drawn short", CLAUSES,
  "drawn CLEARLY SHORTER than an adult figure", "drawn at about adult height"),
 ("the speaker is allowed a face", CLAUSES,
  "no face of any kind", "no particular face"),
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
