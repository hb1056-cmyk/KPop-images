#!/usr/bin/env python3
"""Stage 3 for Rosabel: one frame per change of phrase.

    bin/phrase_times.py projects/<slug>                 # print the plan
    bin/phrase_times.py projects/<slug> --json out.json

The Kpop All Day pipeline cuts stage 3 on a fixed grid (bin/chunk_10s.py), so
frame N always starts at (N-1)*STEP and the editor can find any frame by
arithmetic. Rosabel reels are cut against what is being *said* instead: a new
frame starts at each change of phrase, so the image turns over when the line
does. Frame count therefore falls out of the script, not the runtime.

The phrases are the lines of 01-script-tagged.txt - that file is already
written one delivery phrase per line, which is what the emotion tags are
attached to. This script finds each line's true start time in the
character-level ElevenLabs alignment, so the timings are measured rather than
estimated, and maps the pronunciation respellings back to real spellings for
anything a human reads (same rule as bin/clean_transcript.py).

Because the filenames are no longer addressable by arithmetic, a missing frame
cannot be spotted by a gap in the numbering. Verify every frame against the
printed list before upload.
"""
import argparse, json, os, re, sys, unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

TAG = re.compile(r'^\s*\[[^\]]*\]\s*')


def fold(s):
    """Strip accents so "Beyoncé" matches "beyonce" on both sides of the match.

    Found on bts-exo-doors: the stream kept accented letters (c.isalnum() is
    True for "é") while the needle's [^0-9a-z] strip removed them, so
    "Beyoncé's" could never be found in its own alignment.
    """
    return "".join(c for c in unicodedata.normalize("NFKD", s)
                   if not unicodedata.combining(c))


def unrespell(text):
    """Respellings must never reach a human. Same contract as clean_transcript."""
    pron = json.load(open(os.path.join(ROOT, "pronunciations.json")))
    for real, spec in pron.items():
        if real.startswith("_"):
            continue
        for say in [spec["say"]] + spec.get("superseded", []):
            text = re.sub(rf'(?<!\w){re.escape(say)}(?!\w)', real, text)
    return text


def phrases(proj):
    """The cut list: 03-cuts.txt if the project has one, else the tagged script.

    01-script-tagged.txt is the record of what produced the mp3 and must not be
    re-broken after rendering. When a phrase holds too long for a reel, the
    split goes in 03-cuts.txt instead - one cut per line, same words in the
    same order, no emotion tags. The audio is untouched either way: a cut is
    only a boundary, and the boundaries are found by matching the words against
    the alignment.
    """
    cuts = os.path.join(proj, "03-cuts.txt")
    if os.path.exists(cuts):
        out = [{"tag": None, "spoken": l.strip()}
               for l in open(cuts) if l.strip() and not l.startswith("#")]
        if not out:
            sys.exit(f"{cuts} exists but has no cuts in it")
        return out
    src = os.path.join(proj, "01-script-tagged.txt")
    out = []
    for raw in open(src):
        line = raw.strip()
        if not line:
            continue
        tag = re.match(r'^\s*\[([^\]]*)\]', line)
        out.append({"tag": tag.group(1) if tag else None,
                    "spoken": TAG.sub('', line).strip()})
    if not out:
        sys.exit(f"no phrases found in {src}")
    return out


def locate(ph, align):
    """Walk the character stream once, in order, pinning each phrase's start.

    Matching is done on letters and digits only: the alignment carries the
    spoken characters, and punctuation and whitespace drift between the script
    and what the model was handed.
    """
    chars = align["characters"]
    starts = align["character_start_times_seconds"]
    ends = align["character_end_times_seconds"]

    keep = [(i, c) for i, c in enumerate(chars) if c.isalnum()]
    stream = "".join(fold(c.lower()) for _, c in keep)
    index = [i for i, _ in keep]

    pos = 0
    for p in ph:
        needle = re.sub(r'[^0-9a-z]', '', fold(p["spoken"].lower()))
        if not needle:
            sys.exit(f"phrase has no speakable characters: {p['spoken']!r}")
        at = stream.find(needle, pos)
        if at < 0:
            sys.exit("could not place this phrase in the alignment - the tagged "
                     f"script and the rendered audio disagree:\n  {p['spoken']!r}")
        p["start"] = starts[index[at]]
        p["end"] = ends[index[at + len(needle) - 1]]
        pos = at + len(needle)
    if pos < len(stream):
        tail = stream[pos:]
        if len(tail) > 2:
            sys.exit(f"the audio carries {len(tail)} spoken characters past the "
                     f"end of the script - possible tail hallucination: {tail[:80]!r}")
    return ph


def name(t):
    return f"{int(t // 60):02d}-{int(t % 60):02d}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project")
    ap.add_argument("--json", dest="out")
    ap.add_argument("--branded", default="",
                    help="comma-separated beat numbers that are branded spans "
                         "(intro, mid-roll call to action, sign-off). They keep "
                         "their place in the cut list so later timestamps stay "
                         "true, but they get NO frame at stage 3.")
    a = ap.parse_args()
    proj = os.path.abspath(a.project)
    align = json.load(open(os.path.join(proj, "02-alignment.json")))
    ph = phrases(proj)

    # A cut list may only re-break the script, never reword it. Checked on the
    # letters and digits alone, so punctuation at a new boundary is allowed.
    cuts = os.path.join(proj, "03-cuts.txt")
    if os.path.exists(cuts):
        def bare(lines):
            return re.sub(r'[^0-9a-z]', '', " ".join(lines).lower())
        tagged = bare([TAG.sub('', l.strip())
                       for l in open(os.path.join(proj, "01-script-tagged.txt"))
                       if l.strip()])
        if bare([p["spoken"] for p in ph]) != tagged:
            sys.exit("03-cuts.txt does not say the same words as "
                     "01-script-tagged.txt - a cut list may only move the "
                     "boundaries, never change the script")

    ph = locate(ph, align)

    runtime = align["character_end_times_seconds"][-1]
    seen = {}
    for n, p in enumerate(ph, 1):
        p["n"] = n
        p["spoken_clean"] = unrespell(p["spoken"])
        stem = name(p["start"])
        # Two phrases can land inside the same second; the filename is the
        # editor's handle, so it has to stay unique.
        if stem in seen:
            stem = f"{stem}b" if not stem.endswith("b") else stem + "b"
        seen[stem] = True
        p["frame"] = stem + ".png"

    print(f"{len(ph)} phrases, runtime {runtime:.1f}s "
          f"({int(runtime // 60)}:{runtime % 60:04.1f})")
    print(f"{'#':>3}  {'start':>6}  {'hold':>5}  frame            phrase")
    for i, p in enumerate(ph):
        nxt = ph[i + 1]["start"] if i + 1 < len(ph) else runtime
        print(f"{p['n']:>3}  {p['start']:>6.2f}  {nxt - p['start']:>5.1f}  "
              f"{p['frame']:<15}  {p['spoken_clean'][:64]}")

    if a.out:
        branded = sorted({int(x) for x in a.branded.replace(",", " ").split() if x})
        bad = [n for n in branded if not 1 <= n <= len(ph)]
        if bad:
            sys.exit(f"--branded names beats that do not exist: {bad}")

        # `windows` is what bin/check_frames.py and gen/build_prompts.py read:
        # they want {n, stem} and nothing else. phrase_times used to emit only
        # `phrases`, so in cut-point mode that key had to be added to
        # 03-chunks.json BY HAND after the fact - which is how it got into
        # lee-soo-man-return's file, with nothing to notice if it had been
        # forgotten. A missing `windows` makes check_frames fail with a bare
        # KeyError that reads like a corrupt chunks file. Emit it here instead.
        # Branded beats are excluded: they get no frame, so they get no stem.
        windows = [{"n": p["n"], "stem": p["frame"][:-4]}
                   for p in ph if p["n"] not in branded]

        json.dump({"count": len(ph), "runtime_s": round(runtime, 2),
                   "mode": "phrase-driven",
                   "branded": branded,
                   "frames": len(windows),
                   "phrases": [{k: p[k] for k in
                                ("n", "start", "end", "frame", "tag", "spoken_clean")}
                               for p in ph],
                   "windows": windows},
                  open(a.out, "w"), indent=2, ensure_ascii=False)
        print(f"\nwrote {a.out}")
        print(f"{len(ph)} beats, {len(branded)} branded ({branded}), "
              f"{len(windows)} frames")


if __name__ == "__main__":
    main()
