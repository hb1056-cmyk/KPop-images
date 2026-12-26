#!/usr/bin/env python3
"""Lift the shared house clauses out of the parent project, verbatim.

They are EXTRACTED BY SCRIPT and never retyped, because a retyped clause that
drifts by one word stops being the same clause while still looking like it.
gen_scenes.py re-extracts every one of them at build time and asserts equality,
so this script is a convenience and not the guarantee.

FREE IS DELIBERATELY NOT LIFTED. See clauses.py for why.
"""
import os, re, sys

PARENT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__)))), "shinee-reference-problem", "gen", "clauses.py")

SHARED = ["FIG", "NEAR", "NOWORDS", "SPARSE", "BUILDING", "COUNT_NEIGHBOURS",
          "FB", "ROWOF", "COUNTED"]


def grab(src, name):
    """Pull one top-level definition, from its first line to the next one."""
    pat = rf'^(?:def {name}\(|{name}\s*=).*?(?=^(?:[A-Z_][A-Za-z0-9_]*\s*=|def |#|\Z))'
    m = re.search(pat, src, re.M | re.S)
    if not m:
        sys.exit(f"could not find {name} in {PARENT}")
    return m.group(0).rstrip() + "\n"


def main():
    src = open(PARENT).read()
    out = [grab(src, n) for n in SHARED]
    print("".join(f"\n{b}" for b in out), end="")


if __name__ == "__main__":
    main()
