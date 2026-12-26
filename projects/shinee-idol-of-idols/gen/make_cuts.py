#!/usr/bin/env python3
"""Build 03-cuts.txt: one line per image, cut on what is being SAID.

Adapted from projects/lee-soo-man-return/gen/make_cuts.py. Same two rules:
cap beats at MAX_S, absorb any leftover fragment under MIN_S into its
neighbour (unless it's a whole short paragraph, which gets its own frame).
Sentences are never split, so every frame covers whole sentences.
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(HERE)

TARGET_S = 13.0
MAX_S = 16.0
MIN_S = 4.5

TAG = re.compile(r'\[[^\]]*\]\s*')


def sentences(text):
    parts = re.split(r'(?<=[.?!])\s+', text)
    return [p.strip() for p in parts if p.strip()]


def main():
    tagged = os.path.join(PROJ, "01-script-tagged.txt")
    paras = [TAG.sub('', p).strip()
             for p in open(tagged).read().split("\n\n") if p.strip()]

    import json
    al = json.load(open(os.path.join(PROJ, "02-alignment.json")))
    runtime = al["character_end_times_seconds"][-1]
    spoken = len("".join(paras))
    cps = spoken / runtime
    target, cap, floor = TARGET_S * cps, MAX_S * cps, MIN_S * cps

    cuts = []
    for p in paras:
        if len(p) <= cap:
            cuts.append(p)
            continue
        beat, group = [], []
        for s in sentences(p):
            if group and len("".join(group)) + len(s) > target:
                beat.append(" ".join(group))
                group = []
            group.append(s)
        if group:
            beat.append(" ".join(group))
        merged = []
        for b in beat:
            if merged and len(b) < floor:
                merged[-1] = merged[-1] + " " + b
            else:
                merged.append(b)
        cuts.extend(merged)

    out = os.path.join(PROJ, "03-cuts.txt")
    with open(out, "w") as f:
        f.write("# One line per image. Built by gen/make_cuts.py from "
                "01-script-tagged.txt.\n")
        f.write("# Same words in the same order as the script - only the "
                "boundaries differ.\n")
        for c in cuts:
            f.write(c + "\n")
    print(f"{len(paras)} paragraphs -> {len(cuts)} cuts")
    print(f"measured {cps:.2f} chars/s over {runtime:.1f}s")
    print(f"target {target:.0f} chars (~{TARGET_S}s), cap {cap:.0f}, floor {floor:.0f}")
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
