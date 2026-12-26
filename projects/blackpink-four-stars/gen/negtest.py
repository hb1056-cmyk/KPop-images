#!/usr/bin/env python3
"""Perturb each audit and confirm it fires. A passing audit proves nothing.

    python3 gen/negtest.py

Each case breaks ONE thing and expects gen_scenes.py --audit to exit non-zero.
A case whose `find` text is absent is MISPOINTED and fails the run too.
Files are restored in a finally.
"""
import os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
CLAUSES = os.path.join(HERE, "clauses.py")
SCENES = os.path.join(HERE, "scenes.py")
GEN = os.path.join(HERE, "gen_scenes.py")

CASES = [
 ("Jisoo drawn at Coachella", SCENES,
  "    2: {\"lisa\", \"jennie\"},", "    2: {\"lisa\", \"jennie\", \"jisoo\"},"),
 ("a solo beat gains a member in EXPECT", SCENES,
  "21: {\"rose\"}, 25:", "21: {\"rose\", \"lisa\"}, 25:"),
 ("a body swaps Rosé for Jennie", SCENES,
  "(21, 'res', 1, ALONE(\"rose\"", "(21, 'res', 1, ALONE(\"jennie\""),
 ("figure total drifts", SCENES, "(49, 'res', 10,", "(49, 'res', 9,"),
 ("crowd count drifts", SCENES, "EXPECT_CROWD = {3: 3,", "EXPECT_CROWD = {3: 4,"),
 ("res beat becomes nocast", SCENES, "(43, 'res', 4,", "(43, 'nocast', 4,"),
 ("prop pinned gold", SCENES, "pale silver grey with a wobbly black outline, on a small dusty plum",
  "golden with a wobbly black outline, on a small dusty plum"),
 ("couple denial dropped", SCENES, "\"GO LISA!\\\".\" + APART +", "\"GO LISA!\\\".\" + \"\" +"),
 ("unlisted word in a body", SCENES, "reading \\\"NO NEWS\\\"", "reading \\\"NO NEWS TODAY\\\""),
 ("whitelist word never placed", SCENES, "45: WORDS(\"JUMP\"),", "45: WORDS(\"JUMP\", \"LA\"),"),
 ("branded beat moved", SCENES, "BRANDED = (10, 58)", "BRANDED = (10, 57)"),
 ("ground without a CLASH entry", CLAUSES, "    \"pale aqua\": [\"pale turquoise\"],\n", ""),
 ("same ground back to back", SCENES, "if _clean(g, body) and g != prev:", "if _clean(g, body):"),
 ("free list leaks clashing colour", CLAUSES,
  "return \", \".join(c for c in FREE_LIST if c not in CLASH.get(bg, []))", "return FREE"),
 ("member described without hair override", SCENES,
  "at the right of the frame, and on it \" + JENNIE + \", singing",
  "at the right of the frame, and on it one figure in a SCARLET RED jacket, singing"),
]

orig = {p: open(p).read() for p in (CLAUSES, SCENES)}
bad = []
try:
    base = subprocess.run([sys.executable, "-B", GEN, "--audit"], capture_output=True)
    if base.returncode:
        sys.exit("baseline audit fails - fix that first")
    for name, path, find, repl in CASES:
        for p, t in orig.items():
            open(p, "w").write(t)
        if find not in orig[path]:
            bad.append(f"MISPOINTED: {name}")
            continue
        open(path, "w").write(orig[path].replace(find, repl, 1))
        r = subprocess.run([sys.executable, "-B", GEN, "--audit"], capture_output=True, text=True)
        status = "fires" if r.returncode else "SILENT"
        if not r.returncode:
            bad.append(f"SILENT: {name}")
        print(f"  {status:7} {name}")
finally:
    for p, t in orig.items():
        open(p, "w").write(t)
print()
if bad:
    print("\n".join(bad)); sys.exit(1)
print(f"all {len(CASES)} perturbations caught")
