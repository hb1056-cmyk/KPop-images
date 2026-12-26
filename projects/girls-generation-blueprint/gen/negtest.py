#!/usr/bin/env python3
"""Prove gen_scenes.audit() actually catches what it claims to, by breaking
each check on purpose and confirming it fires. A check that never fails on a
broken input is not a check (house lesson: "checks fail wrong as often as
the work" - and worse, a check that NEVER fails proves nothing at all).

    python3 gen/negtest.py
"""
import copy, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import clauses
from scenes import BEATS
from gen_scenes import compose, audit

FAILS = 0
PASSES = 0


def case(name, beats_override=None, mutate_text=None):
    global FAILS, PASSES
    beats = beats_override if beats_override is not None else BEATS
    composed = [(b, compose(b)) for b in beats]
    if mutate_text:
        composed = [(b, mutate_text(b, t)) for b, t in composed]
    findings = audit(composed)
    ok = len(findings) > 0
    print(f"  [{'ok' if ok else 'FAIL'}] {name}" + ("" if ok else " -- audit did not catch it"))
    if ok:
        PASSES += 1
    else:
        FAILS += 1


def main():
    print("1) strip the accent clause from one beat's composed text")
    case("missing accent hex",
         mutate_text=lambda b, t: t.replace(clauses.ACCENT[b["accent"]], "")
                                    if b["n"] == 1 else t)

    print("2) strip the NOFACE clause from one beat's composed text")
    case("missing no-face clause",
         mutate_text=lambda b, t: t.replace(
             "No real or recognizable faces anywhere, on anyone, at any size.", "")
             if b["n"] == 1 else t)

    print("3) corrupt a count to contradict EXPECT_COUNT")
    bad_beats = copy.deepcopy(BEATS)
    for b in bad_beats:
        if b["n"] == 21:
            b["count"] = (9, "WRONG - should be 8 post-2014")
    case("count mismatch against EXPECT_COUNT", beats_override=bad_beats)

    print("4) duplicate a shot type back to back")
    bad_beats2 = copy.deepcopy(BEATS)
    bad_beats2[1]["shot"] = bad_beats2[0]["shot"]
    case("consecutive duplicate shot type", beats_override=bad_beats2)

    print("5) inject a real person's name into a beat's composed text")
    case("real person's name present",
         mutate_text=lambda b, t: t + " A small plaque reads Jessica."
             if b["n"] == 1 else t)

    print("\n6) sanity: the real (unperturbed) set passes with zero findings")
    composed = [(b, compose(b)) for b in BEATS]
    findings = audit(composed)
    ok = len(findings) == 0
    print(f"  [{'ok' if ok else 'FAIL'}] real set is clean"
          + ("" if ok else f" -- {len(findings)} unexpected findings: {findings}"))
    if ok:
        global PASSES
        PASSES += 1
    else:
        global FAILS
        FAILS += 1

    print(f"\n{PASSES} passed, {FAILS} failed")
    sys.exit(1 if FAILS else 0)


if __name__ == "__main__":
    main()
