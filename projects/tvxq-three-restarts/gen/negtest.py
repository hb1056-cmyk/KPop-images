#!/usr/bin/env python3
"""Perturb each audit and confirm it fires. A passing audit proves nothing.

    python3 gen/negtest.py

Each case breaks ONE thing and expects gen_scenes.py --audit to exit non-zero.
A case whose `find` text is absent is MISPOINTED and fails the run too.
Files are restored in a finally.
"""
import os, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
CLAUSES = os.path.join(HERE, "clauses.py")
SCENES = os.path.join(HERE, "scenes.py")
GEN = os.path.join(HERE, "gen_scenes.py")

CASES = [
 ("a pre-split beat drops to four members", SCENES,
  "(10, 'res', 5,", "(10, 'res', 4,"),
 ("EXPECT says six members at the split", SCENES,
  "34: 5, 36: 5,", "34: 5, 36: 6,"),
 ("a post-split beat draws five", SCENES,
  "(44, 'res', 2, TWO(", "(44, 'res', 5, FIVE("),
 ("a crowd count drifts", SCENES,
  "EXPECT_CROWD = {8: 4,", "EXPECT_CROWD = {8: 5,"),
 ("a res beat becomes nocast", SCENES,
  "(37, 'res', 2,", "(37, 'nocast', 2,"),
 ("a noobj beat smuggles in Yunho", SCENES,
  "(54, 'noobj', 0, \"one single flat golden amber crown",
  "(54, 'noobj', 0, YUNHO + \" beside one single flat golden amber crown"),
 ("a prop goes green", SCENES,
  "rows of empty flat folding chairs, dusty plum", "rows of empty flat folding chairs, olive green"),
 ("body writes text not on the whitelist", SCENES,
  '    "\\"SLOW\\""),', '    "\\"GO SLOW\\""),'),
 ("whitelisted text never placed", SCENES,
  '51: WORDS("FIRST"),', '51: WORDS("FIRST", "EVER"),'),
 ("a NOWORDS beat quotes text", SCENES,
  "one single flat golden amber crown sitting alone in the centre of the frame\"),",
  "one single flat golden amber crown reading \\\"CROWN\\\" sitting alone in the centre of the frame\"),"),
 ("charcoal escapes SM's beats", SCENES,
  "(46, 'noobj', 0, \"one pair of flat khaki sand military boots",
  "(46, 'noobj', 0, \"one pair of flat CHARCOAL GRAPHITE GREY military boots"),
 ("one prop starts carrying the video", SCENES,
  "(55, 'noobj', 0, \"three objects standing side by side",
  "(55, 'noobj', 0, \"one single flat golden amber crown and three objects standing side by side"),
 ("RES stops reserving", CLAUSES,
  '"RESERVED COLOURS, do not break these: DEEP INDIGO', '"Colour notes: DEEP INDIGO'),
 ("a ground loses its clash entry", CLAUSES,
  '"soft lavender": ["dusty plum"],', ''),
 ("branded beats drift", SCENES,
  "BRANDED = (9, 64)", "BRANDED = (9,)"),
]


def main():
    tmp = tempfile.mkdtemp()
    backups = {f: os.path.join(tmp, os.path.basename(f)) for f in (CLAUSES, SCENES)}
    for f, b in backups.items():
        shutil.copy(f, b)
    bad = []
    try:
        base = subprocess.run([sys.executable, GEN, "--audit"], capture_output=True)
        if base.returncode:
            sys.exit("the unperturbed set fails its own audit - fix that first")
        for name, path, find, repl in CASES:
            src = open(backups[path]).read()
            if find not in src:
                bad.append(f"MISPOINTED: {name}")
                continue
            open(path, "w").write(src.replace(find, repl, 1))
            r = subprocess.run([sys.executable, GEN, "--audit"], capture_output=True)
            shutil.copy(backups[path], path)
            if r.returncode == 0:
                bad.append(f"UNCAUGHT: {name}")
            else:
                print(f"  caught: {name}")
    finally:
        for f, b in backups.items():
            shutil.copy(b, f)
    if bad:
        print("\n".join(bad))
        sys.exit(1)
    print(f"\nall {len(CASES)} perturbations caught; real set restored")


if __name__ == "__main__":
    main()
