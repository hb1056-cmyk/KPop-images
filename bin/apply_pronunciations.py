#!/usr/bin/env python3
"""Apply the pronunciation glossary to a project's tagged script.

Reads pronunciations.json at the repo root and rewrites 01-script-tagged.txt
in place. Never touches 01-script.txt, which keeps correct spellings for
descriptions, chapters and anything a human reads.
"""
import json, os, re, sys

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def edge(term):
    """Match `term` as a whole name, never as one limb of a hyphenated name.

    A short key is a trap: the BTS respelling `Jin -> Jeen` fired inside
    `Hyun Jin-young` and produced `Hyun Jeen-young`, respelling a different
    person's name into something wrong. `\\b` does not help, because a hyphen IS
    a word boundary. So a match is additionally required not to have a letter
    joined to it by a hyphen on either side.

    Keys that contain their own hyphen (`Yoo Jae-suk`) are unaffected: the
    guard looks only at what sits OUTSIDE the matched text.
    """
    e = re.escape(term)
    return rf'(?<!\w-)\b{e}\b(?!-\w)'


def main():
    if len(sys.argv) < 2:
        sys.exit("usage: apply_pronunciations.py <project-dir>")
    proj = os.path.abspath(sys.argv[1])
    gloss = {k: v for k, v in
             json.load(open(os.path.join(root, "pronunciations.json"))).items()
             if not k.startswith("_")}

    tagged = os.path.join(proj, "01-script-tagged.txt")
    clean = os.path.join(proj, "01-script.txt")
    if not os.path.exists(tagged):
        sys.exit(f"missing {tagged}")

    t = open(tagged).read()
    total = 0
    skipped = []
    for name, spec in gloss.items():
        say = spec["say"]
        # Normalise the correct spelling and any superseded respelling back to
        # the canonical name first, so the glossary is the only source of truth
        # and a rejected respelling can never survive in an old script.
        for variant in [say] + spec.get("superseded", []):
            t = re.sub(edge(variant), name, t)
        n = len(re.findall(edge(name), t))
        held = len(re.findall(rf'\b{re.escape(name)}\b', t)) - n
        if held:
            skipped.append((name, held))
        t = re.sub(edge(name), say, t)
        total += n
        print(f"  {name} -> {say}   {n} occurrence(s)"
              + (f"   [{held} held inside a hyphenated name]" if held else ""))
    if skipped:
        print("\n  HYPHEN GUARD held back these substitutions, because the "
              "glossary key\n  is only part of a longer hyphenated name:")
        for name, held in skipped:
            print(f"    {name}: {held}")
        print("  That is usually right - 'Jin' must not fire inside "
              "'Hyun Jin-young'. If one\n  of these genuinely needs "
              "respelling, add the FULL name to the glossary.\n")
    if total == 0:
        print("  (nothing matched - check the glossary covers this script)")
    open(tagged, "w").write(t)

    # Guard: the clean script must never carry a respelling.
    if os.path.exists(clean):
        c = open(clean).read()
        leaked = [spec["say"] for spec in gloss.values()
                  if re.search(rf'\b{re.escape(spec["say"])}\b', c)]
        if leaked:
            sys.exit(f"ERROR: respelling(s) {leaked} leaked into 01-script.txt")
        print("clean script check: no respellings leaked")

if __name__ == "__main__":
    main()
