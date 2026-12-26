#!/usr/bin/env python3
"""Negative test the audit: perturb one thing, prove the build refuses.

An audit that has never failed is not an audit. Each case below breaks exactly
one rule and names the message that must come back. The files are restored
afterwards whatever happens, and the suite re-runs the clean build at the end to
prove the restore worked.

    python3 gen/negtest.py
"""
import os, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(PROJ))
SCENES  = os.path.join(HERE, 'scenes.py')
CLAUSES = os.path.join(HERE, 'clauses.py')
SCRIPT  = os.path.join(PROJ, '01-script.txt')
CHECKER = os.path.join(ROOT, 'bin', 'check_frames.py')

CASES = [
 # (label, file, find, replace, expected message fragment)
 ("scene numbers must be contiguous", SCENES,
  "add(3, bg(3),", "add(4, bg(3),", "not contiguous"),

 ("FIG must match the house set", CLAUSES,
  "a plain white circle head with two small black dot eyes",
  "a plain white circular head with two small black dot eyes", "FIG differs from"),

 ("SPARSE must match the house set", CLAUSES,
  "EVERY OBJECT IS DRAWN FLAT AND SIMPLE, in the same naive storybook hand",
  "EVERY OBJECT IS DRAWN FLAT AND PLAIN, in the same naive storybook hand",
  "SPARSE differs from"),

 ("two neighbours may not share a background", SCENES,
  "BG_OVERRIDE = {76: 'soft ivory', 77: 'warm cream'}",
  "BG_OVERRIDE = {76: 'soft ivory', 77: 'warm cream', 3: 'sand beige'}",
  "share a background with the next"),

 ("a background must be on the free list", SCENES,
  "FREE_LIST = [c.strip() for c in FREE.split(',')]",
  "FREE_LIST = ['deep indigo'] + [c.strip() for c in FREE.split(',')][1:]",
  "is not on the free list"),

 ("a people-free scene must carry NOOBJ", SCENES,
  'is {BOOK}. {NOOBJ()}"""', 'is {BOOK}."""', "has no people and no NOOBJ"),

 ("no disc may be placed before the rule window", SCENES,
  "addtray(18, bg(18), T2, OUTSIDE, ACT)", "addtray(18, bg(18), T2, IN_LEFT, ACT)",
  "the first disc is placed at scene 18"),

 ("two discs may not appear before the groups that entered", SCENES,
  "addtray(42, bg(42), T2, IN_LEFT, ACT)",
  'addtray(42, bg(42), T2, BOTH, ENTRANTS("two"))',
  "two-disc state appears at scene 42"),

 ("consecutive device frames must differ", SCENES,
  "addtray(28, bg(28), T1, IN_RIGHT)", "addtray(28, bg(28), T1, IN_LEFT)",
  "same layout and state"),

 ("the bookend must be byte-identical", SCENES,
  "77: 'warm cream'}", "77: 'sand beige'}", "not byte-identical"),

 ("all nine layouts must be used", SCENES,
  'addtray(72, bg(72), T9, IN_LEFT, ENTRANTS("two"))',
  'addtray(72, bg(72), T4, IN_LEFT, ENTRANTS("two"))',
  "nine layouts are not all in use"),

 ("warm ochre may not come back beside the gold disc", CLAUSES,
  'exactly {word} figures in GRASS GREEN jackets', 'exactly {word} figures in WARM OCHRE jackets',
  "warm ochre is back"),

 ("the frame checker must know the trays", CHECKER,
  "'CHARCOAL GRAPHITE GREY tray'", "'CHARCOAL GRAPHITE GREY trayy'",
  "does not know the trays"),

 ("the frame checker must have a predicate for the accent colour", CLAUSES,
  'ACCENT  = "MUTED GOLD"', 'ACCENT  = "BRIGHT LIME"',
  "no predicate for BRIGHT LIME"),

 ("the sibling video's pictures may not come back in prose", SCENES,
  "Lying in the CENTRE of the frame, drawn large with clear empty space all around it",
  "Lying in the CENTRE of the frame, beside a door, with clear empty space all around it",
  "sibling video's motif in prose (door)"),

 ("another project's motif may not come back in prose", SCENES,
  "Standing in a single row across the CENTRE of the frame",
  "Standing on a slab in a single row across the CENTRE of the frame",
  "another project's motif in prose (slab)"),

 ("another project's clause constant may not be defined", CLAUSES,
  "BOOK = (", "SLAB = 'x'\nBOOK = (", "SLAB is defined"),

 ("the script may not reuse the sibling video's argument", SCRIPT,
  "The Grammys have done this before.",
  "The Grammys have done this before, with Best World Music Album.",
  "reuses the shipped sibling video's argument"),

 # BAD TEST CASE, FOUND AND FIXED RATHER THAN COUNTED AS A MISS. The first
 # version of this case swapped RES() for NOCAST(), which removes the reserved
 # block entirely and therefore fires "names cast, no RES" - an earlier rule in
 # the same family. To reach the contradiction rule the scene has to carry BOTH,
 # which is the state that actually ships a broken prompt.
 ("a scene may not name the cast and deny it", SCENES,
  "is {ACT}. It is the only figure in the whole image and the rest of the frame is empty. {FIG} {RES()}",
  "is {ACT}. It is the only figure in the whole image and the rest of the frame is empty. {FIG} {RES()} {NOCAST()}",
  "names cast and denies it"),

 ("a device frame may not be built outside addtray", SCENES,
  "addtray(61, bg(61), T1, BOTH)",
  'add(61, bg(61), f"""Standing in the CENTRE of the frame is {TRAYSOF(BOTH)} {NOOBJ()}""", people=False)',
  "built outside addtray"),

 ("a one-disc state may not draw two discs", SCENES,
  "    disc = DISCS_TWO if state == BOTH else DISC", "    disc = DISCS_TWO",
  "draws the two-disc clause"),

 ("an unlisted PLAIN variant must stop the build", SCENES,
  'PLAIN("three", " standing shoulder to shoulder and all exactly the same height")} {FIG} {NOCAST()}',
  'PLAIN("three", " arranged in a neat line")} {FIG} {NOCAST()}',
  "_ANON does not list"),

 ("the device may not sit on the one mid-tone background", SCENES,
  "DEVICE_SAFE = 'pale stone'", "DEVICE_SAFE = 'warm taupe'",
  "puts the gold disc on warm taupe"),

 ("the declared device frames must match the ones built", SCENES,
  "DEVICE_FRAMES = {1, 18, 27,", "DEVICE_FRAMES = {2, 18, 27,",
  "DEVICE_FRAMES disagrees"),

 ("a banned name must stop the build", SCENES,
  "Lying in the CENTRE of the frame is {BOOK}. {NOOBJ()}",
  "Lying in the CENTRE of the frame is the BTS {BOOK}. {NOOBJ()}",
  "leaks 'BTS'"),
]


def build():
    for p in ('__pycache__',):
        shutil.rmtree(os.path.join(HERE, p), ignore_errors=True)
    r = subprocess.run([sys.executable, os.path.join(HERE, 'gen_scenes.py')],
                       capture_output=True, text=True, cwd=HERE)
    return r.returncode, (r.stdout + r.stderr)


def main():
    rc, out = build()
    assert rc == 0, f"the clean build does not pass, so nothing below means anything:\n{out}"
    print("clean build passes\n")

    passed, failed = [], []
    for label, path, find, repl, expect in CASES:
        orig = open(path).read()
        if find not in orig:
            failed.append((label, f"PERTURBATION DID NOT APPLY: {find[:60]!r} not in {os.path.basename(path)}"))
            continue
        try:
            open(path, 'w').write(orig.replace(find, repl, 1))
            rc, out = build()
            if rc == 0:
                failed.append((label, "build still PASSED"))
            elif expect not in out:
                # The perturbation broke a DIFFERENT rule that asserts earlier.
                # That is a bad test case, not a caught defect - three were found
                # and fixed this way in the previous project rather than counted.
                first = [l for l in out.splitlines() if 'Error' in l or 'assert' in l]
                failed.append((label, f"failed on the WRONG rule: {first[-1][:140] if first else out[-140:]}"))
            else:
                passed.append(label)
        finally:
            open(path, 'w').write(orig)

    rc, out = build()
    assert rc == 0, f"the restore did not work; the tree is dirty:\n{out}"

    print(f"{len(passed)}/{len(CASES)} perturbations caught\n")
    for l in passed:
        print(f"  caught   {l}")
    for l, why in failed:
        print(f"  MISSED   {l}  --  {why}")
    print("\nclean build still passes after restore")
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main())
