#!/usr/bin/env python3
"""Print assembled prompts for given scene numbers.

    python3 bin/prompt.py <project-dir> --style=3 7 8 9
"""
import json, subprocess, sys, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    flags = [a for a in sys.argv[1:] if a.startswith("--")]
    proj, nums = args[0], args[1:]
    out = subprocess.run([sys.executable, os.path.join(ROOT, "bin", "build_prompts.py"),
                          proj] + flags, capture_output=True, text=True, check=True)
    d = json.load(open(os.devnull)) if False else json.loads(out.stdout)
    by = {x["n"]: x for x in d}
    for n in nums:
        if n not in by:
            print(f"===== {n}: NOT FOUND"); continue
        x = by[n]
        print("=====", x["n"], x["file"])
        print(" ".join(x["prompt"].split()))
        print()

if __name__ == "__main__":
    main()
