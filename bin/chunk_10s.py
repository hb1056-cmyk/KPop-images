#!/usr/bin/env python3
"""Slice an ElevenLabs alignment into fixed-duration windows.

The alternate stage-3 mode: instead of authoring one scene per narrative cut
point, cut the narration into a fixed grid and give every window one image.
Faster to edit against, because frame N always starts at N*STEP seconds.

    bin/chunk_10s.py projects/<slug>/02-alignment.json            # print plan
    bin/chunk_10s.py projects/<slug>/02-alignment.json --json out.json
    bin/chunk_10s.py ... --step 10                                # window size

Every window gets a slot, including any that fall under a branded intro or
sign-off. A fixed grid whose slots are not contiguous is not a fixed grid, and
the editor would have to remember which numbers are missing.
"""
import argparse, json, math, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def unrespell(text):
    """Map respellings in the alignment back to real spellings.

    The alignment is produced from 01-script-tagged.txt, so it carries the
    pronunciation respellings. Anything a human reads must show the real name,
    same rule as bin/clean_transcript.py.
    """
    g = json.load(open(os.path.join(ROOT, "pronunciations.json")))
    for name, spec in g.items():
        if name.startswith("_"):
            continue
        for variant in [spec["say"]] + spec.get("superseded", []):
            text = re.sub(rf"\b{re.escape(variant)}\b", name, text)
    return text


def words(al):
    """Alignment characters -> [(start, end, word)], split on whitespace."""
    ch = al["characters"]
    st = al["character_start_times_seconds"]
    en = al.get("character_end_times_seconds") or st
    out, cur, t0, t1 = [], "", None, None
    for c, a, b in zip(ch, st, en):
        if c.isspace():
            if cur:
                out.append((t0, t1, cur))
            cur, t0, t1 = "", None, None
        else:
            if not cur:
                t0 = a
            cur += c
            t1 = b
    if cur:
        out.append((t0, t1, cur))
    return out


def mmss(t):
    return f"{int(t // 60)}-{int(t % 60):02d}"


def chunk(al, step, min_tail=0.0):
    w = words(al)
    if not w:
        sys.exit("alignment contains no words")
    dur = max(al.get("character_end_times_seconds") or [0]) or w[-1][1]
    n = math.ceil(dur / step)
    # A final sliver of a window is a frame that flickers past in the edit, so
    # fold it into its predecessor. Frame N still starts at N*step for every
    # frame but the last, which is all the grid's arithmetic actually needs.
    if n > 1 and min_tail and (dur - (n - 1) * step) < min_tail:
        n -= 1
    out = []
    for i in range(n):
        a = i * step
        b = dur if i == n - 1 else min((i + 1) * step, dur)
        # A word belongs to the window its start falls in, so no word is
        # counted twice and none is dropped at a boundary.
        txt = unrespell(" ".join(t for s, _, t in w if a <= s < b))
        out.append({"n": i + 1, "start": round(a, 2), "end": round(b, 2),
                    "dur": round(b - a, 2), "stem": f"{i+1:02d}_{mmss(a)}",
                    "text": txt})
    return out, dur


def main():
    p = argparse.ArgumentParser()
    p.add_argument("alignment")
    p.add_argument("--step", type=float, default=10.0)
    p.add_argument("--min-tail", type=float, default=3.0,
                   help="fold a final window shorter than this into the "
                        "previous one (0 disables)")
    p.add_argument("--json", dest="out")
    a = p.parse_args()

    al = json.load(open(a.alignment))
    rows, dur = chunk(al, a.step, a.min_tail)

    empty = [r["n"] for r in rows if not r["text"]]
    for r in rows:
        print(f'{r["n"]:>3}  {r["stem"]:<9} {r["dur"]:4.1f}s  {r["text"]}')
    print(f"\n{len(rows)} windows over {dur:.2f}s at {a.step:g}s"
          f" (last {rows[-1]['dur']:.1f}s)", file=sys.stderr)
    if empty:
        print(f"WARNING: {len(empty)} window(s) contain no words: {empty}",
              file=sys.stderr)

    if a.out:
        json.dump({"step": a.step, "duration_s": round(dur, 2),
                   "count": len(rows), "windows": rows},
                  open(a.out, "w"), indent=2)
        print(f"wrote {a.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
