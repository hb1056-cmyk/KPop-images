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
 ("Mina drawn on Jihyo's solo beat (EXPECT)", SCENES,
  "19: {\"jihyo\"}, 60: {\"jihyo\"},", "19: {\"jihyo\", \"mina\"}, 60: {\"jihyo\"},"),
 ("a Mina solo beat gains a member in EXPECT", SCENES,
  "24: {\"mina\"}, 31: {\"mina\"}, 36: {\"mina\"},", "24: {\"mina\", \"jihyo\"}, 31: {\"mina\"}, 36: {\"mina\"},"),
 ("Mina added to the Chaeyoung/Jeongyeon/Jihyo departure", SCENES,
  "57: {\"jeongyeon\", \"jihyo\"},", "57: {\"jeongyeon\", \"jihyo\", \"mina\"},"),
 ("a body swaps Mina for Jihyo", SCENES,
  "(24, 'res', 1, ALONE(\"mina\"", "(24, 'res', 1, ALONE(\"jihyo\""),
 ("figure total drifts", SCENES, "(33, 'res', 9,", "(33, 'res', 8,"),
 ("a nine-in-a-row body loses a figure", SCENES, "(1, 'res', 9, NINE(", "(1, 'res', 8, NINE("),
 ("others count drifts for a nine beat", SCENES, "62: 6, 72: 6, 57: 1", "62: 5, 72: 6, 57: 1"),
 ("crowd count drifts", SCENES, "EXPECT_CROWD = {5: 5,", "EXPECT_CROWD = {5: 4,"),
 ("res beat becomes nocast", SCENES, "(73, 'res', 3,", "(73, 'nocast', 3,"),
 ("prop pinned gold", SCENES, "drawn as a plain dusty plum bar", "drawn as a plain golden bar"),
 ("couple denial dropped", SCENES, "each bubble one small hot pink music note.\" + APART),",
  "each bubble one small hot pink music note.\" + \"\"),"),
 ("unlisted word in a body", SCENES, "reading \\\"HARSH REALITY\\\"", "reading \\\"HARSH REALITY NOW\\\""),
 ("whitelist word never placed", SCENES, "70: WORDS(\"2015\"),", "70: WORDS(\"2015\", \"TV\"),"),
 ("branded beat moved", SCENES, "BRANDED = (8, 55)", "BRANDED = (8, 56)"),
 ("a prop is repeated a fourth time", SCENES, "one flat sheet of paper lying in the centre",
  "one flat smartphone lying in the centre"),
 ("ground without a CLASH entry", CLAUSES, "    \"pale aqua\": [\"pale turquoise\"],\n", ""),
 ("same ground back to back", SCENES, "if _clean(g, body) and g != prev:", "if _clean(g, body):"),
 ("free list leaks clashing colour", CLAUSES,
  "return \", \".join(c for c in FREE_LIST if c not in CLASH.get(bg, []))", "return FREE"),
 ("member described without hair override", SCENES,
  "and on it \" + JEONGYEON + \", standing alone holding",
  "and on it one figure in a SCARLET RED jacket, standing alone holding"),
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
