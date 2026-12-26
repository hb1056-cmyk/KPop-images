#!/usr/bin/env python3
"""Build 03-cuts.txt: one line per image, cut on what is being SAID.

This project does NOT use the 10-second fixed grid. The editor asked for a
timestamp per image, with each image matching the audio at that moment, so the
boundaries come from the script's own sentence structure and the frame count
falls out of the writing rather than out of the runtime.

A cut list may only MOVE boundaries, never change words - bin/phrase_times.py
asserts that against 01-script-tagged.txt and refuses to run if they disagree.

Two rules decide where the boundaries go:

  * No beat may hold longer than MAX_S. A single drawing on screen for
    twenty-eight seconds is a dead screen; the paragraph gets re-broken at
    sentence boundaries until every piece fits.
  * No beat may be shorter than MIN_S *unless it is a whole paragraph*. A short
    paragraph is a deliberate punch line ("It did not.") and gets its own frame.
    A short fragment left over from splitting a long paragraph is an accident,
    and gets absorbed into its neighbour.

Sentences are never split, so every frame covers whole sentences and the
picture can be about something the narration actually finishes saying.
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(HERE)

TARGET_S = 13.0
MAX_S = 16.0
MIN_S = 4.5

TAG = re.compile(r'\[[^\]]*\]\s*')
# Abbreviated forms whose full stop is not a sentence end. H.O.T. and S.E.S.
# would otherwise be cut into three sentences each.
SAFE = {"H.O.T.": "\x01", "S.E.S.": "\x02", "f(x).": "\x03", "D.O.": "\x04"}


def sentences(text):
    for k, v in SAFE.items():
        text = text.replace(k, v)
    parts = re.split(r'(?<=[.?!])\s+', text)
    out = []
    for p in parts:
        for v, k in ((v, k) for k, v in SAFE.items()):
            p = p.replace(v, k)
        if p.strip():
            out.append(p.strip())
    return out


def main():
    tagged = os.path.join(PROJ, "01-script-tagged.txt")
    paras = [TAG.sub('', p).strip()
             for p in open(tagged).read().split("\n\n") if p.strip()]

    # Characters per second, measured on this render rather than assumed.
    import json
    al = json.load(open(os.path.join(PROJ, "02-alignment.json")))
    runtime = al["character_end_times_seconds"][-1]
    spoken = len("".join(paras))
    cps = spoken / runtime
    target, cap, floor = TARGET_S * cps, MAX_S * cps, MIN_S * cps

    cuts = []
    for p in paras:
        if len(p) <= cap:
            cuts.append(p)                      # whole paragraph, punch lines included
            continue
        beat, group = [], []
        for s in sentences(p):
            if group and len("".join(group)) + len(s) > target:
                beat.append(" ".join(group))
                group = []
            group.append(s)
        if group:
            beat.append(" ".join(group))
        # Absorb any leftover fragment that is too short to be its own frame.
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
