#!/usr/bin/env python3
"""Stage 3 prep: undo the pronunciation respellings in the timed transcript.

    python3 bin/clean_transcript.py <project-dir>

Reads  <project>/02-transcript-timed.txt   (holds Ohnyu, Taeminn, ...)
Writes <project>/02-transcript-timed-clean.txt

The respellings exist so ElevenLabs says the names right; they must never
reach a human reading the transcript. Timings are untouched - only the
spellings change - so the two files stay line-for-line aligned.

Superseded respellings are reversed too, so a transcript rendered with an
older spelling still normalises instead of being silently left alone.
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def main():
    if len(sys.argv) < 2:
        sys.exit("usage: clean_transcript.py <project-dir>")
    proj = os.path.abspath(sys.argv[1])
    src = os.path.join(proj, "02-transcript-timed.txt")
    dst = os.path.join(proj, "02-transcript-timed-clean.txt")
    if not os.path.exists(src):
        sys.exit(f"missing {src}")

    pron = json.load(open(os.path.join(ROOT, "pronunciations.json")))
    text = open(src).read()
    counts = []
    for real, spec in pron.items():
        if real.startswith("_"):
            continue
        for say in [spec["say"]] + spec.get("superseded", []):
            n = len(re.findall(rf'\b{re.escape(say)}\b', text))
            if n:
                text = re.sub(rf'\b{re.escape(say)}\b', real, text)
                counts.append((say, real, n))

    open(dst, "w").write(text)

    # A respelling left behind means the reversal missed a case, which is
    # exactly the failure this file exists to prevent. Check, don't assume.
    leaked = []
    for real, spec in pron.items():
        if real.startswith("_"):
            continue
        for say in [spec["say"]] + spec.get("superseded", []):
            if re.search(rf'\b{re.escape(say)}\b', text):
                leaked.append(say)
    if leaked:
        sys.exit(f"REFUSED: respelling still present after reversal: {leaked}")

    src_lines = open(src).read().splitlines()
    dst_lines = text.splitlines()
    if len(src_lines) != len(dst_lines):
        sys.exit(f"REFUSED: line count changed {len(src_lines)} -> {len(dst_lines)}")

    for say, real, n in counts:
        print(f"  {say} -> {real}   {n} occurrence(s)")
    print(f"{os.path.basename(dst)}  {len(dst_lines)} lines, timings untouched")

if __name__ == "__main__":
    main()
