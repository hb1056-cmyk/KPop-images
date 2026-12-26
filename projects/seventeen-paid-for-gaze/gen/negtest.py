#!/usr/bin/env python3
"""Negative test the audit: perturb one thing, prove the build refuses.

An audit that has never failed is not an audit. Each case below breaks exactly
one rule and names the message that must come back. The files are restored
afterwards whatever happens, and the suite re-runs the clean build at the end to
prove the restore worked.

    python3 gen/negtest.py
"""
import os, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(PROJ))
SCENES  = os.path.join(HERE, 'scenes.py')
CLAUSES = os.path.join(HERE, 'clauses.py')
SCRIPT  = os.path.join(PROJ, '01-script.txt')
CHECKER = os.path.join(ROOT, 'bin', 'check_frames.py')
GENSCENES = os.path.join(HERE, 'gen_scenes.py')

CASES = [
 # ---- structure ----
 ("scene numbers must be contiguous", SCENES,
  "add(3, bg(3),", "add(4, bg(3),", "not contiguous"),

 # ---- inheritance ----
 ("FIG must match the house set", CLAUSES,
  "a plain white circle head with two small black dot eyes",
  "a plain white circular head with two small black dot eyes", "FIG differs from"),

 ("SPARSE must match the house set", CLAUSES,
  "EVERY OBJECT IS DRAWN FLAT AND SIMPLE, in the same naive storybook hand",
  "EVERY OBJECT IS DRAWN FLAT AND PLAIN, in the same naive storybook hand",
  "SPARSE differs from"),

 ("NOWORDS must match the house set", CLAUSES,
  'NOWORDS = "There are no words anywhere in this drawing',
  'NOWORDS = "There are no letters anywhere in this drawing',
  "NOWORDS differs from"),

 # ---- the mechanism sibling ----
 ("the script may not reuse the sibling's argument", SCRIPT,
  "Let us call it the paid-for gaze.",
  "Let us call it the silence dividend.",
  "reuses the shipped sibling video's argument"),

 ("coral may not come back on a clause", CLAUSES,
  'TRUCK = ("one plain WHITE box truck', 'TRUCK = ("one plain CORAL RED box truck',
  "names coral, the sibling video's colour"),

 ("coral may not come back in a scene's prose", SCENES,
  'The two trucks are back to back', 'The two coral trucks are back to back',
  "uses coral in its own prose"),

 ("no scene may write the panel in its own prose", SCENES,
  "The two trucks are back to back with a wide empty gap between them.",
  "The two panels are back to back with a wide empty gap between them.",
  "writes the panel in its own prose"),

 ("no scene may draw the panel large", CLAUSES,
  'anywhere on the truck or on the panel. The panel is completely "',
  'anywhere on the truck or on the panel. The panel is drawn very large and is completely "',
  "draws the panel large"),

 ("naming a screen must stop the build", SCENES,
  "The two trucks are back to back", "The two trucks and the screen are back to back",
  "names a 'screen'"),

 # ---- the repeat-subject diff ----
 ("the subject diff must fire on a real repeat", SCENES,
  "SUBJECT_TERMS_SELFTEST = ()",     # inserted below if absent
  "SUBJECT_TERMS_SELFTEST = ()", "SELFTEST-PLACEHOLDER"),

 # ---- other projects' spines ----
 ("another project's motif may not be defined", CLAUSES,
  'CIRCLE = ("one large plain flat WARM OCHRE circle',
  'TRAYS = "x"\nCIRCLE = ("one large plain flat WARM OCHRE circle',
  "TRAYS is defined"),

 ("another project's motif may not be rebuilt in prose", SCENES,
  "The two trucks are back to back", "The two trucks rest on a shelf back to back",
  "rebuilds another project's motif in prose"),

 # ---- the reserved-colour system ----
 ("muted teal may not come back beside slate blue", CLAUSES,
  'exactly {word} figures in DEEP MAGENTA jackets',
  'exactly {word} figures in MUTED TEAL jackets',
  "muted teal is back"),

 ("every cast colour needs a checker predicate", CLAUSES,
  '("SCARLET RED",  "the figures this scene names as the fans who paid for the truck"),',
  '("BURNT SIENNA",  "the figures this scene names as the fans who paid for the truck"),',
  "has no predicate for BURNT SIENNA"),

 ("the checker must know the ochre circle", CHECKER,
  "OCHRE_OBJECTS = ('WARM OCHRE circle',)", "OCHRE_OBJECTS = ()",
  "no object entry for the ochre circle"),

 ("ochre must stay out of SMALL_OBJECT_COLOURS", CHECKER,
  "SMALL_OBJECT_COLOURS = {'MUTED GOLD'}",
  "SMALL_OBJECT_COLOURS = {'MUTED GOLD', 'WARM OCHRE'}",
  "added to SMALL_OBJECT_COLOURS"),

 ("a people-free scene must carry NOOBJ", SCENES,
  'f"of the frame is {BUILDING}. {NOOBJ()}", people=False)',
  'f"of the frame is {BUILDING}.", people=False)', "has no people and no NOOBJ"),

 ("a scene may not name cast and deny it", SCENES,
  'f"{FIG} {RES()}")\n\nadd(4, bg(4),',
  'f"{FIG} {RES()} {NOCAST()}")\n\nadd(4, bg(4),',
  "names cast and denies it"),

 ("an anonymous-figure scene must carry NOCAST", SCENES,
  "is {PLAIN('four')} "
  '"\n                f"{FIG} {NOCAST()}")',
  "is {PLAIN('four')} "
  '"\n                f"{FIG}")',
  "unnamed figures, no NOCAST"),

 # ---- backgrounds ----
 ("two neighbours may not share a background", SCENES,
  "BG_OVERRIDE = {73: 'soft ivory', 74: _rot(1)}",
  "BG_OVERRIDE = {73: 'soft ivory', 74: _rot(1), 3: 'sand beige'}",
  "share a background with the next"),

 ("a background must be on the free list", SCENES,
  "FREE_LIST = ['warm cream', 'sand beige', 'oatmeal', 'warm taupe', 'soft ivory', 'pale stone']",
  "FREE_LIST = ['slate blue', 'sand beige', 'oatmeal', 'warm taupe', 'soft ivory', 'pale stone']",
  "is not on the free list"),

 ("the device may not sit on a barred background", SCENES,
  "    if c in DEVICE_BARRED and n in DEVICE_FRAMES:\n        return DEVICE_SAFE",
  "    if False:\n        return DEVICE_SAFE",
  "which it is barred from"),

 # ---- the device ----
 ("a device frame must carry the invariant", SCENES,
  'return f"{CIRCLE}. {state}. {EDGE}. {CIRCLE_FIXED}."',
  'return f"{CIRCLE}. {state}. {EDGE}."',
  "draws the circle without the invariant"),

 ("a device frame must carry the no-straddling rule", SCENES,
  'return f"{CIRCLE}. {state}. {EDGE}. {CIRCLE_FIXED}."',
  'return f"{CIRCLE}. {state}. {CIRCLE_FIXED}."',
  "without the no-straddling rule"),

 ("DEVICE_FRAMES may not drift from what was built", SCENES,
  "DEVICE_FRAMES = {22, 23, 24, 26, 28,",
  "DEVICE_FRAMES = {21, 22, 23, 24, 26, 28,",
  "DEVICE_FRAMES disagrees with the frames addcircle built"),

 ("no circle before the window that names the rule", GENSCENES,
  "DEVICE_FIRST = 22", "DEVICE_FIRST = 23",
  "not the rule window"),

 ("DANCER_IN may not appear outside its windows", SCENES,
  "addcircle(24, bg(24), T2, MEMBER_IN)", "addcircle(24, bg(24), T2, DANCER_IN)",
  "DANCER_IN appears outside the windows"),

 ("BOTH_IN may not appear before it is argued", SCENES,
  "addcircle(29, bg(29), T1, MEMBER_IN)", "addcircle(29, bg(29), T1, BOTH_IN)",
  "BOTH_IN appears at scene 29"),

 ("the circle may not empty before the protest turns", SCENES,
  "addcircle(35, bg(35), T2, BOTH_IN)", "addcircle(35, bg(35), T2, EMPTY)",
  "the circle empties at scene 35"),

 ("consecutive device frames must differ", SCENES,
  "addcircle(34, bg(34), T4, BOTH_IN)", "addcircle(34, bg(34), T1, BOTH_IN)",
  "same layout and state"),

 ("all nine layouts must be used", SCENES,
  "addcircle(39, bg(39), T9, BOTH_IN)", "addcircle(39, bg(39), T4, BOTH_IN)",
  "nine layouts are not all in use"),

 # ---- the bookend ----
 ("the bookend must be byte-identical", SCENES,
  "BG_OVERRIDE = {73: 'soft ivory', 74: _rot(1)}",
  "BG_OVERRIDE = {73: 'soft ivory', 74: 'pale stone'}",
  "not byte-identical"),

 # ---- the branded windows ----
 ("a branded window may not carry the device", GENSCENES,
  "for n in (6, len(S) - 1, len(S)):", "for n in (6, len(S) - 1, 48):",
  "is branded and must not carry the device"),

 # ---- leaks ----
 ("a banned name must stop the build", SCENES,
  "Standing in a row across the middle of the frame is {TRUCKS('two')}.",
  "Standing in a row across the middle of the frame outside HYBE is {TRUCKS('two')}.",
  "leaks 'HYBE'"),

 ("a banned prose word must stop the build", SCENES,
  "The two trucks are back to back", "The two trucks of the fans are back to back",
  "leaks 'fans' in its own prose"),

 ("a safety word must stop the build", SCENES,
  "The two trucks are back to back", "The two trucks hold a photograph back to back",
  "contains 'photograph'"),

 # ---- the no-circle ban ----
 ("a people-free non-device frame must ban the circle", SCENES,
  "{RES() if 'jacket' in h else NOOBJ(True)}",
  "{RES() if 'jacket' in h else NOOBJ()}",
  "is a people-free device frame and does not claim the circle"),

 ("a frame may not both deny and claim the circle", CLAUSES,
  'out += f"{ACCENT} belongs only to {ACCENT_OBJECTS}, which this scene does draw. "',
  'out += (f"{ACCENT} belongs only to {ACCENT_OBJECTS}, which this scene does draw. "\n'
  '                "THERE IS NO LARGE FLAT CIRCLE ON THE GROUND IN THIS DRAWING. ")',
  "both denies and claims the circle"),

 ("a frame with figures may not carry the people-free circle ban", SCENES,
  'add(15, bg(15), f"Standing in a line across the middle of the frame is {CROWD()}. {FIG} {NOCAST()}")',
  'add(15, bg(15), f"Standing in a line across the middle of the frame is {CROWD()}. {FIG} {NOCAST()} {NOOBJ()}")',
  "has figures and carries the people-free circle ban"),

 ("a count must name its neighbours", CLAUSES,
  'return f"Count them carefully: {word} {thing}, not {lo} and not {hi}."',
  'return f"Count them carefully: {word} {thing}."',
  "COUNTED differs from"),
]

# The subject-diff self-test cannot be done by string surgery on scenes.py,
# because the term list lives in gen_scenes.py and a real repeat has to exist in
# ANOTHER project to be found. It is run directly instead.
def subject_diff_selftest():
    import re
    gs = open(os.path.join(HERE, 'gen_scenes.py')).read()
    m = re.search(r'SUBJECT_TERMS = \((.*?)\)', gs, re.S)
    assert m, "SUBJECT_TERMS not found"
    terms = re.findall(r"'([^']+)'", m.group(1))
    assert terms, "no subject terms"
    projdir = os.path.join(ROOT, 'projects')
    # Prove the scan WOULD fire: plant one of this project's own terms in a
    # throwaway file inside another project's tree, run the audit, require a
    # failure, then remove it. Nothing else touches that project.
    victim = os.path.join(projdir, 'dating-silence-dividend')
    probe = os.path.join(victim, 'gen')
    made_dir = not os.path.isdir(probe)
    if made_dir:
        os.makedirs(probe)
    f = os.path.join(probe, 'gen_scenes.py')
    had = os.path.exists(f)
    orig = open(f).read() if had else None
    try:
        open(f, 'w').write((orig or "") + f"\n# {terms[0]}\n")
        rc, out = build()
        ok = rc != 0 and 'already covers this subject' in out
        return ok, (out[-200:] if not ok else "")
    finally:
        if had:
            open(f, 'w').write(orig)
        else:
            os.remove(f)
            if made_dir:
                os.rmdir(probe)


def build():
    shutil.rmtree(os.path.join(HERE, '__pycache__'), ignore_errors=True)
    r = subprocess.run([sys.executable, os.path.join(HERE, 'gen_scenes.py')],
                       capture_output=True, text=True, cwd=HERE)
    return r.returncode, (r.stdout + r.stderr)


def main():
    rc, out = build()
    assert rc == 0, f"the clean build does not pass, so nothing below means anything:\n{out}"
    print("clean build passes\n")

    cases = [c for c in CASES if c[4] != "SELFTEST-PLACEHOLDER"]
    passed, failed = [], []
    for label, path, find, repl, expect in cases:
        orig = open(path).read()
        if find not in orig:
            failed.append((label, f"PERTURBATION DID NOT APPLY: {find[:70]!r} not in {os.path.basename(path)}"))
            continue
        try:
            open(path, 'w').write(orig.replace(find, repl, 1))
            rc, out = build()
            if rc == 0:
                failed.append((label, "build still PASSED"))
            elif expect not in out:
                # The perturbation broke a DIFFERENT rule that asserts earlier.
                # That is a bad test case, not a caught defect.
                first = [l for l in out.splitlines() if 'Error' in l or 'assert' in l]
                failed.append((label, f"failed on the WRONG rule: {first[-1][:140] if first else out[-140:]}"))
            else:
                passed.append(label)
        finally:
            open(path, 'w').write(orig)

    ok, why = subject_diff_selftest()
    label = "the subject diff must fire on a real repeat"
    (passed if ok else failed).append(label if ok else (label, why))

    total = len(cases) + 1
    rc, out = build()
    assert rc == 0, f"the restore did not work; the tree is dirty:\n{out}"

    print(f"{len(passed)}/{total} perturbations caught\n")
    for l in passed:
        print(f"  caught   {l}")
    for l, w in failed:
        print(f"  MISSED   {l}  --  {w}")
    print("\nclean build still passes after restore")
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main())
