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

 # Appends a 94th scene AFTER the last one rather than renumbering the 93rd.
 # Renumbering trips the contiguity assert first, and inserting the new scene
 # BEFORE scene 93 trips it too - the contiguity check reads the ORDER the
 # scenes were added in, not the set of numbers. Two bad test cases before the
 # rule under test was reached.
 ("the scene count must match the chunker", SCENES,
  "                f\"frame, well above the ground and touching nothing, is {BUBBLE}. {NOOBJ()}\",\n    people=False)",
  "                f\"frame, well above the ground and touching nothing, is {BUBBLE}. {NOOBJ()}\",\n    people=False)\n"
  "add(94, bg(2), f\"Standing in the CENTRE of the frame is {BARS('five')}. {NOOBJ()}\", people=False)",
  "doc has"),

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

 ("FREE must match the house set", CLAUSES,
  'FREE = ("warm cream, sand beige, oatmeal, warm taupe, soft ivory, pale stone")',
  'FREE = ("warm cream, sand beige, oatmeal, warm taupe, soft ivory, pale grey")',
  "FREE differs from"),

 ("a count must name its neighbours", CLAUSES,
  'return f"Count them carefully: {word} {thing}, not {lo} and not {hi}."',
  'return f"Count them carefully: {word} {thing}."',
  "COUNTED differs from"),

 # ---- the siblings: the argument ----
 ("the script may not reuse shinee-songs-keep-coming-back's argument", SCRIPT,
  "Call it the reference problem.",
  "Call it the expiration rule.",
  "reuses a shipped sibling video's argument"),

 ("the script may not reuse shinee-reinvention-tax's argument", SCRIPT,
  "Call it the reference problem.",
  "Call it the reinvention tax.",
  "reuses a shipped sibling video's argument"),

 ("the script may not reach for the sibling's nostalgia framing", SCRIPT,
  "The easy explanation is talent.",
  "The easy explanation is nostalgia.",
  "reuses a shipped sibling video's argument"),

 # ---- the word blueprint, which exo-blueprint-problem owns ----
 ("the script may not say blueprint", SCRIPT,
  "But SHINee were never holding the spot that numbers decide.",
  "But SHINee were never holding the blueprint that numbers decide.",
  "which exo-blueprint-problem owns"),

 ("a clause may not say blueprint", CLAUSES,
  'MARKER_FIXED = ("THE POST IS THE SAME OBJECT EVERY TIME',
  'MARKER_FIXED = ("THE POST IS THE BLUEPRINT AND THE SAME OBJECT EVERY TIME',
  "says blueprint"),

 ("a scene may not say blueprint in its own prose", SCENES,
  'add(3, bg(3), f"Standing in a line across the middle of the frame',
  'add(3, bg(3), f"Standing in a blueprint line across the middle of the frame',
  "says blueprint"),

 # ---- the siblings: the composition ----
 ("no scene may draw a record", SCENES,
  'add(4, bg(4), f"Standing in a single row across the middle of the frame',
  'add(4, bg(4), f"Standing beside one plain WHITE record in a single row across the middle of the frame',
  "that is the sibling video's picture of influence"),

 ("no scene may have a figure holding something", SCENES,
  'add(15, bg(15), f"Standing in a single row across the middle of the frame',
  'add(15, bg(15), f"Standing and holding nothing in a single row across the middle of the frame',
  "nobody in this project holds anything"),

 # ---- other projects' spines ----
 ("seventeen-paid-for-gaze's circle may not be defined", CLAUSES,
  'MARKER = ("one tall plain WARM OCHRE upright post',
  'CIRCLE = "x"\nMARKER = ("one tall plain WARM OCHRE upright post',
  "CIRCLE is defined"),

 ("bts-not-everyone-can's trays may not be defined", CLAUSES,
  'MARKER = ("one tall plain WARM OCHRE upright post',
  'TRAYS = "x"\nMARKER = ("one tall plain WARM OCHRE upright post',
  "TRAYS is defined"),

 ("another project's motif may not be rebuilt in prose", SCENES,
  'add(19, bg(19), f"Standing in a single row across the middle of the frame',
  'add(19, bg(19), f"Standing on a shelf in a single row across the middle of the frame',
  "rebuilds another project's motif in prose"),

 ("the circle may not be rebuilt in prose either", SCENES,
  'add(19, bg(19), f"Standing in a single row across the middle of the frame',
  'add(19, bg(19), f"Standing inside a large flat circle in a single row across the middle of the frame',
  "rebuilds another project's motif in prose"),

 # ---- the reserved-colour system ----
 ("muted teal may not come back beside deep indigo", CLAUSES,
  'exactly {word} figures in GRASS GREEN jackets',
  'exactly {word} figures in MUTED TEAL jackets',
  "muted teal is back"),

 ("coral red may not come back", CLAUSES,
  'exactly {word} figures in GRASS GREEN jackets',
  'exactly {word} figures in CORAL RED jackets',
  "coral red is back"),

 # NOT "RES() must reserve every cast colour": RES() is GENERATED from RESERVED,
 # so that assert is structurally unreachable and testing it is testing nothing.
 # The rule that actually guards this is the stale-colour list, which fires on a
 # colour nobody in the project wears - which is what swapping one in produces.
 ("a stale cast colour may not come back in RES()", CLAUSES,
  '("GRASS GREEN",  "the figures this scene names as the students"),',
  '("MUTED GOLD",   "the figures this scene names as the students"),',
  "which nobody here wears"),

 ("a cast colour may not be on the free list", CLAUSES,
  '("DEEP INDIGO",  "the figure this scene names as the senior performer"),',
  '("OATMEAL",      "the figure this scene names as the senior performer"),',
  "is on the free list"),

 # ---- the frame checker must be able to see the device ----
 # THIS CASE FOUND A REAL HOLE RATHER THAN A BAD TEST. The audit used to look
 # for the string anywhere in check_frames.py and PASSED with the tuple emptied,
 # because the comment above that tuple names the post. The audit now reads the
 # tuple itself; this case is what proves it.
 ("check_frames.py's OCHRE_OBJECTS must list the post", CHECKER,
  "OCHRE_OBJECTS = ('WARM OCHRE circle', 'WARM OCHRE upright post')",
  "OCHRE_OBJECTS = ('WARM OCHRE circle',)",
  "has no entry for the ochre post"),

 ("the MARKER clause must keep the string the checker looks for", CLAUSES,
  'MARKER = ("one tall plain WARM OCHRE upright post standing on the ground',
  'MARKER = ("one tall plain WARM OCHRE pillar standing on the ground',
  "no longer contains the exact string"),

 ("warm ochre may not be judged against the small-prop thresholds", CHECKER,
  "SMALL_OBJECT_COLOURS = {'MUTED GOLD'}",
  "SMALL_OBJECT_COLOURS = {'MUTED GOLD', 'WARM OCHRE'}",
  "added to SMALL_OBJECT_COLOURS"),

 # ---- the figure / cast guards ----
 ("a scene with figures must carry FIG", SCENES,
  'add(4, bg(4), f"Standing in a single row across the middle of the frame is {STUDENTS(\'six\')}. "\n              f"{FIG} {RES()}")',
  'add(4, bg(4), f"Standing in a single row across the middle of the frame is {STUDENTS(\'six\')}. "\n              f"{RES()}")',
  "has figures but no FIG"),

 ("a scene naming cast must carry RES", SCENES,
  'add(4, bg(4), f"Standing in a single row across the middle of the frame is {STUDENTS(\'six\')}. "\n              f"{FIG} {RES()}")',
  'add(4, bg(4), f"Standing in a single row across the middle of the frame is {STUDENTS(\'six\')}. "\n              f"{FIG} {NOCAST()}")',
  "names cast, no RES"),

 ("a scene with unnamed figures must carry NOCAST", SCENES,
  'add(3, bg(3), f"Standing in a line across the middle of the frame is {CROWD()}. {FIG} {NOCAST()}")',
  'add(3, bg(3), f"Standing in a line across the middle of the frame is {CROWD()}. {FIG}")',
  "unnamed figures, no NOCAST"),

 ("a people-free scene must carry NOOBJ", SCENES,
  'add(67, bg(67), f"Standing in a row across the middle of the frame is {BARS(\'six\')}. {NOOBJ()}",\n    people=False)',
  'add(67, bg(67), f"Standing in a row across the middle of the frame is {BARS(\'six\')}.",\n    people=False)',
  "has no people and no NOOBJ"),

 # Drops the variant from the SUBTRACTION list rather than editing the variant
 # itself: _ANON is built FROM scenes._WIDE_ROW, so changing that constant moves
 # both sides of the comparison and proves nothing.
 ("the PLAIN()/CROWD() subtraction must be exhaustive", GENSCENES,
  "_ANON += [clauses.CROWD(e) for e in ('', scenes._SAME_WAY, scenes._WIDE_ROW)]",
  "_ANON += [clauses.CROWD(e) for e in ('', scenes._SAME_WAY)]",
  "_ANON does not list"),

 # ---- backgrounds ----
 ("two adjacent scenes may not share a background", SCENES,
  "BG_OVERRIDE = {88: _rot(1)}",
  "BG_OVERRIDE = {88: _rot(1), 3: _rot(2)}",
  "share a background with the next scene"),

 ("the bookend's two prompts must stay byte-identical", SCENES,
  "BG_OVERRIDE = {88: _rot(1)}",
  "BG_OVERRIDE = {}",
  "not byte-identical"),

 ("an object may not be the same colour as the background", SCENES,
  "FREE_LIST = ['warm cream', 'sand beige', 'oatmeal', 'warm taupe', 'soft ivory', 'pale stone']",
  "FREE_LIST = ['white', 'sand beige', 'oatmeal', 'warm taupe', 'soft ivory', 'pale stone']",
  "is not on the free list"),

 ("the device may not be put on a barred background", SCENES,
  "DEVICE_SUBSTITUTES = {1: ('soft ivory', 'pale stone'),\n                      3: ('pale stone', 'warm cream')}",
  "DEVICE_SUBSTITUTES = {1: ('sand beige', 'pale stone'),\n                      3: ('pale stone', 'warm cream')}",
  "which it is barred from"),

 # ---- the no-post ban ----
 ("a people-free device frame must CLAIM the post", SCENES,
  "{RES() if 'jacket' in h else NOOBJ(True)}",
  "{RES() if 'jacket' in h else NOOBJ()}",
  "is a people-free device frame and does not claim the post"),

 ("a frame may not both deny and claim the post", CLAUSES,
  'out += f"{ACCENT} belongs only to {ACCENT_OBJECTS}, which this scene does draw. "',
  'out += (f"{ACCENT} belongs only to {ACCENT_OBJECTS}, which this scene does draw. "\n'
  '                "THERE IS NO TALL UPRIGHT MARKER POST IN THIS DRAWING. ")',
  "both denies and claims the post"),

 ("a frame with figures may not carry the people-free post ban", SCENES,
  'add(3, bg(3), f"Standing in a line across the middle of the frame is {CROWD()}. {FIG} {NOCAST()}")',
  'add(3, bg(3), f"Standing in a line across the middle of the frame is {CROWD()}. {FIG} {NOCAST()} {NOOBJ()}")',
  "has figures and carries the people-free post ban"),

 # ---- the device ----
 ("a device frame must carry the invariant", SCENES,
  'return f"{MARKER}. {state}. {TOUCH}. {MARKER_FIXED}."',
  'return f"{MARKER}. {state}. {TOUCH}."',
  "draws the post without the invariant"),

 ("a device frame must carry the no-touching rule", SCENES,
  'return f"{MARKER}. {state}. {TOUCH}. {MARKER_FIXED}."',
  'return f"{MARKER}. {state}. {MARKER_FIXED}."',
  "draws the post without the no-touching rule"),

 ("a device frame must state exactly one occupancy", SCENES,
  'return f"{MARKER}. {state}. {TOUCH}. {MARKER_FIXED}."',
  'return f"{MARKER}. {state}. {EMPTY}. {TOUCH}. {MARKER_FIXED}."',
  "occupancies, not exactly one"),

 ("the declared device set must match what was built", SCENES,
  "DEVICE_FRAMES = {24, 25, 27, 28,",
  "DEVICE_FRAMES = {23, 24, 25, 27, 28,",
  "disagrees with the frames addpost built"),

 ("the post may not appear before the naming window", SCENES,
  "addpost(24, bg(24), T1, SENIOR_AT)",
  "addpost(24, bg(24), T1, SENIOR_AT)\naddpost_EARLY = None",
  "AUDIT PASSED"),      # replaced below by a real ordering perturbation

 ("JUNIOR_AT may not appear before the junior is introduced", GENSCENES,
  "JUNIOR_WINDOW = 38", "JUNIOR_WINDOW = 39",
  "before the window that introduces him"),

 ("BOTH_AT may not appear before the window it is argued at", GENSCENES,
  "BOTH_WINDOW = 43", "BOTH_WINDOW = 44",
  "before the window it is argued at"),

 ("EMPTY may not appear before the window it is argued at", GENSCENES,
  "ARCHIVE = 79", "ARCHIVE = 80",
  "before the window it is argued at"),

 ("the post may not appear before the naming window (ordering)", GENSCENES,
  "DEVICE_FIRST = 24", "DEVICE_FIRST = 25",
  "not the naming window"),

 # Perturbs the expected set rather than a call site: every layout has at least
 # two uses, so swapping one leaves all nine in play and the build rightly
 # passes. Widening the expected range to ten is the smallest change that makes
 # the rule itself the thing under test.
 ("all nine layouts must be used", GENSCENES,
  "assert set(LAY.values()) == {f'T{i}' for i in range(1, 10)}",
  "assert set(LAY.values()) == {f'T{i}' for i in range(1, 11)}",
  "the nine layouts are not all in use"),

 ("two consecutive device frames may not share layout and state", SCENES,
  "addpost(44, bg(44), T4, BOTH_AT)", "addpost(44, bg(44), T1, BOTH_AT)",
  "consecutive device frames with the same layout and state"),

 ("a device frame with a figure must name the cast", SCENES,
  "def T4(h, w):\n    assert w is None\n    return (f\"Standing in the CENTRE of the frame is {h} Standing in a line well BEHIND the post and \"\n            f\"clear of it is {CROWD()}. {FIG} {RES()}\")",
  "def T4(h, w):\n    assert w is None\n    return (f\"Standing in the CENTRE of the frame is {MARKER}. {TOUCH}. {MARKER_FIXED}. Standing in a line well BEHIND the post and \"\n            f\"clear of it is {CROWD()}. {FIG} {NOCAST()}\")",
  "occupancies, not exactly one"),

 # ---- the bookend and duplicates ----
 ("no two scenes may be byte-identical by accident", SCENES,
  "addpost(64, bg(64), T8, SENIOR_AT)", "addpost(64, bg(64), T1, SENIOR_AT)",
  "byte-identical by accident"),

 # ---- the branded windows ----
 ("a branded window may not carry named cast", SCENES,
  'add(14, bg(14), f"Standing in the CENTRE of the frame is {BUILDING}. Floating in the upper part of "\n                f"the frame, well above the building and touching nothing, is {BUBBLE}. {NOOBJ()}",\n    people=False)',
  'add(14, bg(14), f"Standing in the CENTRE of the frame is {SENIOR}. Floating in the upper part of "\n                f"the frame, well above the figure and touching nothing, is {BUBBLE}. {FIG} {RES()}")',
  "is a branded window and must carry no named cast"),

 # ---- banned names and safety words ----
 ("a scene may not leak a group name", SCENES,
  'add(37, bg(37), f"Standing in a line', 'add(37, bg(37), f"SHINee standing in a line',
  "leaks 'SHINee'"),

 ("a scene may not leak a person's name", SCENES,
  'add(37, bg(37), f"Standing in a line', 'add(37, bg(37), f"Hoshi standing in a line',
  "leaks 'Hoshi'"),

 ("a scene may not name the exam in its own prose", SCENES,
  'add(37, bg(37), f"Standing in a line', 'add(37, bg(37), f"Standing beside the exam in a line',
  "leaks 'exam' in its own prose"),

 ("a scene may not name a student in its own prose", SCENES,
  'add(37, bg(37), f"Standing in a line', 'add(37, bg(37), f"Standing near a student in a line',
  "leaks 'student' in its own prose"),

 ("a scene may not contain a banned safety word", SCENES,
  'add(37, bg(37), f"Standing in a line', 'add(37, bg(37), f"Standing in a mirror in a line',
  "contains 'mirror'"),

 ("a scene may not contain a photograph", SCENES,
  'add(37, bg(37), f"Standing in a line', 'add(37, bg(37), f"Standing beside a photograph in a line',
  "contains 'photograph'"),
]

# The subject-diff self-test cannot be done by string surgery on scenes.py,
# because the term list lives in gen_scenes.py and a real repeat has to exist in
# ANOTHER project to be found. It is run directly instead.
def subject_diff_selftest():
    import re
    gs = open(GENSCENES).read()
    m = re.search(r'SUBJECT_TERMS = \((.*?)\)', gs, re.S)
    assert m, "SUBJECT_TERMS not found"
    terms = re.findall(r"'([^']+)'", m.group(1))
    assert terms, "no subject terms"
    projdir = os.path.join(ROOT, 'projects')
    # Prove the scan WOULD fire: plant one of this project's own terms in a
    # throwaway file inside another project's tree, run the audit, require a
    # failure, then remove it. Nothing else touches that project.
    victim = os.path.join(projdir, 'shinee-reinvention-tax')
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


# The sibling tripwires cannot be perturbed by editing THIS project, because
# they assert facts about files in ANOTHER project's tree. Each one is proved by
# moving the sibling's script aside for one build and putting it straight back.
def tripwire_selftest(sibling, expect):
    p = os.path.join(ROOT, 'projects', sibling, '01-script.txt')
    if not os.path.exists(p):
        return False, f"{sibling}/01-script.txt is already missing"
    orig = open(p, 'rb').read()
    try:
        os.remove(p)
        rc, out = build()
        ok = rc != 0 and expect in out
        return ok, (out[-200:] if not ok else "")
    finally:
        open(p, 'wb').write(orig)


def build():
    shutil.rmtree(os.path.join(HERE, '__pycache__'), ignore_errors=True)
    r = subprocess.run([sys.executable, GENSCENES], capture_output=True, text=True, cwd=HERE)
    return r.returncode, (r.stdout + r.stderr)


def main():
    rc, out = build()
    assert rc == 0, f"the clean build does not pass, so nothing below means anything:\n{out}"
    print("clean build passes\n")

    cases = [c for c in CASES if c[4] != "AUDIT PASSED"]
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
                failed.append((label, f"failed on the WRONG rule: {first[-1][:160] if first else out[-160:]}"))
            else:
                passed.append(label)
        finally:
            open(path, 'w').write(orig)

    extras = [("the subject diff must fire on a real repeat", subject_diff_selftest()),
              ("the songs sibling's files must be present",
               tripwire_selftest('shinee-songs-keep-coming-back', "the sibling's files are missing")),
              ("the reinvention-tax sibling's files must be present",
               tripwire_selftest('shinee-reinvention-tax', "the sibling's files are missing")),
              ("the blueprint sibling's files must be present",
               tripwire_selftest('exo-blueprint-problem', "the sibling's files are missing"))]
    for label, (ok, why) in extras:
        (passed.append(label) if ok else failed.append((label, why)))

    total = len(cases) + len(extras)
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
