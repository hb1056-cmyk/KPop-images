#!/usr/bin/env python3
"""Perturb each audit and confirm it fires. A passing audit proves nothing.

    python3 gen/negtest.py

Every case below breaks ONE thing and expects gen_scenes.py to exit non-zero.
A case that does NOT fail is reported as an UNCAUGHT perturbation, which means
the audit it was aiming at is decorative.

Files are restored in a `finally`, so an interrupted run does not leave the
project edited.
"""
import os, re, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(PROJ))

CLAUSES = os.path.join(HERE, "clauses.py")
SCENES = os.path.join(HERE, "scenes.py")
CHECKER = os.path.join(ROOT, "bin", "check_frames.py")
CHUNKS = os.path.join(PROJ, "03-chunks.json")
SCRIPT = os.path.join(PROJ, "01-script.txt")
FILES = [CLAUSES, SCENES, CHECKER, CHUNKS, SCRIPT]

# (label, file, find, replace). `find` must be present or the case is reported
# as MISPOINTED - a perturbation that does not apply is not a passing test.
CASES = [
 # --- the shared block -------------------------------------------------------
 ("FIG drifts by one word", CLAUSES,
  "bald, no figure has a bare white head", "bald, no figure has a bare head"),
 ("FIG loses the hair clause", CLAUSES,
  "EVERY SINGLE FIGURE HAS HAIR", "EVERY SINGLE FIGURE HAS HAIRDO"),
 ("SPARSE loses the flat-object rule", CLAUSES,
  "EVERY OBJECT IS DRAWN FLAT AND SIMPLE", "EVERY OBJECT IS DRAWN"),
 ("NOWORDS weakened", CLAUSES,
  "and no numbers.", "and no numbers, mostly."),
 ("NEAR loses a banned hue", CLAUSES, "scarlet, crimson,", "crimson,"),
 ("FB loses the flatness clause", CLAUSES,
  "NO vignette, NO radial shading", "NO radial shading"),
 ("ROWOF loses the same-height rule", CLAUSES,
  "all exactly the same height", "roughly the same height"),
 ("COUNTED stops naming the neighbours", CLAUSES,
  'not {lo} and not {hi}.', 'and count carefully.'),
 ("BUILDING changes colour", CLAUSES,
  "flat rectangular CHARCOAL GRAPHITE GREY building shape with a flat roofline",
  "flat rectangular DEEP OLIVE building shape with a flat roofline"),
 ("COUNT_NEIGHBOURS loses an entry", CLAUSES,
  '"five": ("four", "six"),', ''),

 # --- FREE must stay divergent and colourful --------------------------------
 ("FREE reverts to the house beige list", CLAUSES,
  'FREE = ("warm brown, deep olive, soft lilac, dusty plum, warm chocolate, pale sage")',
  'FREE = ("warm cream, sand beige, oatmeal, warm taupe, soft ivory, pale stone")'),
 ("FREE drifts back toward neutrals", CLAUSES,
  "warm brown, deep olive", "sand beige, oatmeal"),

 # --- grounds ---------------------------------------------------------------
 ("a ground stops clashing with indigo", CLAUSES,
  '"soft sky blue":        ["DEEP INDIGO"],', '"soft sky blue":        [],'),
 ("the clash table loses scarlet", CLAUSES,
  '"pale dusty rose":      ["SCARLET RED"],', '"pale dusty rose":      [],'),
 ("the clash table loses ochre", CLAUSES,
  '"pale primrose yellow": ["WARM OCHRE"],', '"pale primrose yellow": [],'),
 ("the rotation collapses to one ground", SCENES,
  "slot = pos % len(GROUNDS)", "slot = 0"),
 ("the full-bleed clause names the wrong ground", SCENES,
  "parts.append(FB(bg))", 'parts.append(FB("soft sky blue"))'),
 ("a second full-bleed clause is added", SCENES,
  "parts.append(NOWORDS)", 'parts.append(FB(bg)); parts.append(NOWORDS)'),
 ("a ground outside the six is introduced", CLAUSES,
  '"pale apricot"]', '"gunmetal grey"]'),

 # --- the reserved-colour guards -------------------------------------------
 ("the RES guard is dropped from every scene", SCENES,
  "GUARDS = {'res': lambda: RES()", "GUARDS = {'res': lambda: ''"),
 ("the NOCAST guard is dropped", SCENES,
  "'nocast': lambda: NOCAST()", "'nocast': lambda: ''"),
 ("the NOOBJ guard is dropped", SCENES,
  "'noobj': lambda: NOOBJ(False)", "'noobj': lambda: ''"),
 ("NOOBJ loses its accent branch", CLAUSES,
  "if accent:", "if False:"),
 ("RES stops binding trousers", CLAUSES,
  "This applies to EVERY GARMENT, not just jackets",
  "This applies to jackets"),
 ("RES stops closing the colour list", CLAUSES,
  '". That list is EXHAUSTIVE - if a colour is not on it, do not put "',
  '". Other colours are acceptable too - if a colour is not on it, go ahead "'),
 ("NOCAST stops naming the cast colours", CLAUSES,
  'return ("This scene contains NO named cast member, so not one figure in it may "\n            "wear " + _lownames()',
  'return ("This scene contains NO named cast member, so not one figure in it may "\n            "wear anything odd"'),
 ("a NOOBJ scene is given a cast figure", SCENES,
  " (10, 'noobj', SHEET", " (10, 'noobj', FOUNDER + ' beside ' + SHEET"),
 ("a NOCAST scene is given a cast colour", SCENES,
  " (8, 'nocast', BOARD", " (8, 'nocast', FOUNDER + ' and ' + BOARD"),
 ("a RES scene loses its cast figure", SCENES,
  " (3, 'res', FOUNDER +", " (3, 'res', '' +"),
 ("a noobj+ scene stops drawing the accent", SCENES,
  " (25, 'noobj+', COINS", " (25, 'noobj+', SHEET"),
 ("a noobj scene is given the accent", SCENES,
  " (10, 'noobj', SHEET", " (10, 'noobj', COINS + ' and ' + SHEET"),
 ("PLAIN stops disowning the cast", CLAUSES,
  'f"exactly {word} small plain figures{desc}. NONE OF THESE "',
  'f"exactly {word} small plain figures{desc}. THESE "'),
 ("CROWD stops disowning the cast", CLAUSES,
  'return (ROWOF("many", extra) + ". NONE OF THESE FIGURES IS A NAMED PERSON',
  'return (ROWOF("many", extra) + ". These figures'),

 # --- the scene table against the cut list ---------------------------------
 ("a scene is deleted", SCENES, " (40, 'noobj', SHEET", " (400, 'noobj', SHEET"),
 ("a branded beat is given a scene", SCENES,
  "BRANDED = (13, 168)", "BRANDED = (168,)"),
 ("a branded beat is dropped from the cut list", CHUNKS,
  '"n": 13,', '"n": 913,'),
 ("the chunk file claims the fixed-grid mode", CHUNKS,
  '"mode": "phrase-driven"', '"mode": "fixed-grid"'),
 # Scenes 10 and 41 sit six apart in the FRAME order, so they take the same
 # rotation slot and the same ground, and both are figure-free with no accent.
 # Giving 41 scene 10's body therefore produces two byte-identical prompts - two
 # frames that are the same picture. This is the failure that actually happened
 # four times on the previous project, when one fixed background substitute
 # collapsed the rotation.
 ("two scenes become the same picture", SCENES,
  " (41, 'noobj', BIGCO + \" standing on the ground on the left of the frame and \"",
  " (41, 'noobj', SHEET + \", standing upright alone in the middle of completely bare \"\n      \"ground, drawn large, with nothing else in the frame at all\" + \"\" or \"\" or \" standing on the ground on the left of the frame and \""),

 # Pointed at a SCENE BODY, not at a clause. The first version inserted the
 # banned word into the FOUNDER clause, and AUTHORED() correctly subtracted it
 # again - a clause's own words are not authored prose, which is the entire
 # point of the subtraction. The word has to be planted where a writer would
 # actually put it.
 ("the authored prose reaches for 'blueprint'", SCENES,
  '". He stands alone on the platform with empty ground on both sides of him, "',
  '". He is the blueprint. He stands alone on the platform with empty ground, "'),

 # --- separations ----------------------------------------------------------
 ("the script reaches for 'blueprint'", SCRIPT,
  "It was short of a system", "It was short of a blueprint and a system"),
 ("the script arrives at the sibling's thesis", SCRIPT,
  "He does not need to say it.",
  "He does not need to say it. You can build the dream."),
 ("the script names Min Hee-jin", SCRIPT,
  "HYBE's chairman, Bang Si-hyuk", "HYBE's Min Hee-jin and Bang Si-hyuk"),
 ("the script says 'who actually owns'", SCRIPT,
  "So, is it revenge?", "So, who actually owns it? Is it revenge?"),

 # --- the frame check ------------------------------------------------------
 ("check_frames loses the ochre pipe", CHECKER,
  "'WARM OCHRE pipe', 'WARM OCHRE coin disc',", "'WARM OCHRE circle',"),
 ("check_frames loses the ochre coins", CHECKER,
  "'WARM OCHRE coin disc',", ""),
 ("check_frames loses the indigo predicate", CHECKER,
  "'DEEP INDIGO':indigo", "'DEEP INDIGO BLUE':indigo"),
 ("check_frames loses the scarlet predicate", CHECKER,
  "'SCARLET RED':scarlet", "'SCARLET RED 2':scarlet"),
 ("check_frames loses the grass predicate", CHECKER,
  "'GRASS GREEN':grass", "'GRASS GREEN 2':grass"),
 ("check_frames loses the charcoal predicate", CHECKER,
  "'CHARCOAL GRAPHITE GREY':charcoal", "'CHARCOAL GREY':charcoal"),
 ("the ochre entry survives only as a comment", CHECKER,
  "                 'WARM OCHRE pipe', 'WARM OCHRE coin disc',\n", ""),

 # --- counts and pinned colours --------------------------------------------
 ("a load-bearing count stops being split", SCENES,
  'PERFORMERS("nine", ", standing together on the LEFT half of the frame "\n      "in one group laid out as a group of FIVE and a group of FOUR, five plus four "\n      "is nine")',
  'PERFORMERS("nine", ", standing together on the LEFT half of the frame "\n      "in one evenly spaced row")'),
 ("an object loses its pinned colour", CLAUSES,
  'BOARD = ("one flat square game board lying on the ground, drawn in simple flat "\n         "alternating WHITE and WARM BROWN squares',
  'BOARD = ("one flat square game board lying on the ground, drawn in simple flat "\n         "alternating light and dark squares'),
 ("the stage loses its pinned colour", CLAUSES,
  'STAGE = ("one low flat WARM BROWN stage platform',
  'STAGE = ("one low flat stage platform'),
 ("the landmass loses its pinned colour", CLAUSES,
  'LAND = ("one single large flat PALE SAGE landmass shape',
  'LAND = ("one single large flat landmass shape'),
 ("the cameras lose their pinned colour", CLAUSES,
  'CAMERAS = ("exactly six small plain WARM BROWN box shapes',
  'CAMERAS = ("exactly six small plain box shapes'),
 ("the doorway loses its pinned colour", CLAUSES,
  'DOORWAY = ("one single tall plain rectangular doorway standing on the ground on its "\n           "own, drawn as a simple flat WARM BROWN frame',
  'DOORWAY = ("one single tall plain rectangular doorway standing on the ground on its "\n           "own, drawn as a simple flat frame'),
 ("the screen loses its pinned colour", SCENES,
  'SCREEN = ("one single flat rectangular WHITE screen panel',
  'SCREEN = ("one single flat rectangular screen panel'),
 ("the pipe loses its colour", CLAUSES,
  'PIPE = ("one thick " + ACCENT + " pipe', 'PIPE = ("one thick pipe'),
 ("the coins lose their colour", CLAUSES,
  'COINS = ("a short stack of " + ACCENT + " round coin discs',
  'COINS = ("a short stack of round coin discs'),

 # --- the no-placeholder-text clause ---------------------------------------
 ("SHEET loses the Lorem ipsum ban", CLAUSES,
  "and absolutely NO Lorem ipsum", "and no Lorem ipsum is preferred"),
]


def run():
    r = subprocess.run([sys.executable, os.path.join(HERE, "gen_scenes.py"),
                        "--audit"], capture_output=True, text=True,
                       cwd=HERE)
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
                # A no-op case is a mistake in this file, not a finding.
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

    total = len(CASES)
    print(f"caught {caught} of {total} perturbations")
    if mispointed:
        print(f"\nMISPOINTED ({len(mispointed)}) - these cases did not apply, so "
              "they tested nothing:")
        for m in mispointed:
            print("  *", m)
    if uncaught:
        print(f"\nUNCAUGHT ({len(uncaught)}) - the audit aimed at each of these "
              "is decorative:")
        for u in uncaught:
            print("  *", u)
    rc = 0 if not uncaught and not mispointed else 1
    if rc == 0:
        print("\nevery perturbation was caught")
    sys.exit(rc)


if __name__ == "__main__":
    main()
