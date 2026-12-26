#!/usr/bin/env python3
"""Enforce the hold cap against MEASURED time, not estimated characters.

    python3 bin/enforce_holds.py <project-dir> [--max 16.0] [--target 13.0]
    python3 bin/enforce_holds.py <project-dir> --check     # report, change nothing

WHY THIS EXISTS

`gen/make_cuts.py` applies its MAX_S cap to a CHARACTER COUNT, using one global
chars-per-second average taken off the whole render. Delivery speed is not
uniform. A slow, emphatic closing paragraph carries fewer characters per second
than the average, so a beat can sit under the character cap and still hold on
screen far past it.

On lee-soo-man-return (2026-11-18) that shipped six beats over a 16.0s cap, the
longest holding 18.8s on a single drawing: beats 73, 134, 161, 162, 165 and 167,
clustered in the slow closing section exactly as the mechanism predicts. Nothing
downstream could catch it, because every later stage trusts 03-cuts.txt.

So the cap has to be applied after the timings are known. This re-splits any
over-cap beat at a sentence boundary and re-measures, until nothing exceeds the
cap or nothing left is splittable.

A beat that is a SINGLE sentence longer than the cap cannot be split without
breaking the "whole sentences only" rule, so it is reported rather than forced.
"""
import argparse, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "bin"))
import phrase_times as pt

SAFE = {"H.O.T.": "\x01", "S.E.S.": "\x02", "f(x).": "\x03"}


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


def measure(proj, align):
    """Duration here is TIME ON SCREEN, not time spent speaking.

    `end - start` is how long the words take. A frame stays up until the NEXT
    frame replaces it, so it also carries the pause that follows it, and that
    pause is exactly where a dead screen lives. Measuring speech instead of
    screen time under-reports every hold and misses beats whose words fit but
    whose trailing silence does not: on lee-soo-man-return it found 5 beats
    over a 16s cap where the screen-time measure finds 6, and put the longest
    at 17.8s rather than the true 18.8s.
    """
    ph = pt.locate(pt.phrases(proj), align)
    runtime = align["character_end_times_seconds"][-1]
    for i, p in enumerate(ph):
        nxt = ph[i + 1]["start"] if i + 1 < len(ph) else runtime
        p["dur"] = nxt - p["start"]
        p["speech"] = p["end"] - p["start"]
    return ph


def split_once(spoken, target, dur):
    """Break one beat into the fewest whole-sentence pieces that each fit.

    Boundaries are placed by balanced cumulative length: for each of the
    pieces-1 internal boundaries, take the sentence gap closest to its ideal
    character offset. A gap may only be used once, and only gaps strictly
    inside the beat are eligible.

    An earlier version walked the sentences accumulating length and cut when it
    passed total/pieces. That let the FINAL sentence trigger the boundary,
    which appended every sentence as one piece and left nothing behind, so the
    function returned None and the beat was reported "not splittable" although
    it had three sentences. Any splitter here must never produce an empty tail.
    """
    sents = sentences(spoken)
    if len(sents) < 2:
        return None
    pieces = max(2, int(round(dur / target)))
    pieces = min(pieces, len(sents))

    lengths = [len(x) for x in sents]
    total = sum(lengths)
    cum = []
    run = 0
    for L in lengths:
        run += L
        cum.append(run)

    gaps = list(range(1, len(sents)))          # a gap before sents[i]
    chosen = []
    for k in range(1, pieces):
        ideal = total * k / pieces
        free = [g for g in gaps if g not in chosen]
        if not free:
            break
        chosen.append(min(free, key=lambda g: abs(cum[g - 1] - ideal)))
    chosen = sorted(set(chosen))
    if not chosen:
        return None

    out, prev = [], 0
    for g in chosen + [len(sents)]:
        piece = " ".join(sents[prev:g]).strip()
        if piece:
            out.append(piece)
        prev = g
    return out if len(out) > 1 else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project")
    ap.add_argument("--max", type=float, default=16.0)
    ap.add_argument("--target", type=float, default=13.0)
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()

    proj = os.path.abspath(a.project)
    align = json.load(open(os.path.join(proj, "02-alignment.json")))
    cuts_path = os.path.join(proj, "03-cuts.txt")
    if not os.path.exists(cuts_path):
        sys.exit(f"no 03-cuts.txt in {proj} - run gen/make_cuts.py first")

    header = [l for l in open(cuts_path) if l.startswith("#")]
    ph = measure(proj, align)
    over = [(i, p) for i, p in enumerate(ph) if p["dur"] > a.max]

    print(f"{len(ph)} beats measured | cap {a.max}s | "
          f"longest {max(p['dur'] for p in ph):.1f}s")
    if not over:
        print("nothing over the cap")
        return
    print(f"{len(over)} beat(s) over the cap:")
    for i, p in over:
        print(f"  beat {i+1:3d}  {p['dur']:5.1f}s  {p['spoken'][:64]!r}")

    if a.check:
        print("\n--check given: nothing written")
        return

    rounds = 0
    while True:
        rounds += 1
        if rounds > 12:
            sys.exit("did not converge in 12 rounds - stopping rather than looping")
        ph = measure(proj, align)
        over = [(i, p) for i, p in enumerate(ph) if p["dur"] > a.max]
        if not over:
            break
        changed = False
        lines = [p["spoken"] for p in ph]
        for i, p in sorted(over, key=lambda t: -t[1]["dur"]):
            new = split_once(p["spoken"], a.target, p["dur"])
            if new is None:
                continue
            lines[i:i+1] = new
            changed = True
            break                      # re-measure after every single split
        if not changed:
            break
        with open(cuts_path, "w") as f:
            f.writelines(header)
            for l in lines:
                f.write(l + "\n")

    ph = measure(proj, align)
    left = [(i, p) for i, p in enumerate(ph) if p["dur"] > a.max]
    print(f"\nafter {rounds} round(s): {len(ph)} beats, "
          f"longest {max(p['dur'] for p in ph):.1f}s")
    if left:
        print("STILL OVER THE CAP - single sentences, not splittable without "
              "breaking the whole-sentence rule:")
        for i, p in left:
            print(f"  beat {i+1:3d}  {p['dur']:5.1f}s  {p['spoken'][:72]!r}")
    else:
        print("every beat now fits the cap")


if __name__ == "__main__":
    main()
