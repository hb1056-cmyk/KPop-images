#!/usr/bin/env python3
"""save_frame.py, but keyed to an EXPLICIT source file instead of the newest
download.

bin/save_frame.py picks the most recent Gemini-Generated-Image-*.jpeg in
.playwright-mcp. That is correct when exactly one frame is generated per tool
call, which is how the earliest runs worked. Every run since 2026-10-17
generates several frames per call and saves each to its own deterministic
path, so "newest" resolves to the same file for all of them and the md5 guard
(correctly) refuses the duplicates.

Same output contract as save_frame.py: 1024x572 PNG, md5-deduped against the
whole set, source removed on success.

    bin/save_frame_from.py <project-dir> <NN_m-ss> <source.jpeg>

Lived in the session scratchpad for four runs before being moved here, which
cost one run a confusing failure when the scratchpad was reset between
sessions.
"""
import hashlib, os, subprocess, sys

SIZE = (1024, 572)
def md5(f): return hashlib.md5(open(f, "rb").read()).hexdigest()

if len(sys.argv) != 4:
    sys.exit("usage: save_frame_from.py <project-dir> <NN_m-ss> <source.jpeg>")

proj, name, src = os.path.abspath(sys.argv[1]), sys.argv[2], os.path.abspath(sys.argv[3])
out_dir = os.path.join(proj, "images"); os.makedirs(out_dir, exist_ok=True)
out = os.path.join(out_dir, name + ".png")
if not os.path.exists(src):
    sys.exit(f"MISSING SOURCE: {src}")

subprocess.run(["sips", "-s", "format", "png", "-z", str(SIZE[1]), str(SIZE[0]),
                src, "--out", out], check=True, capture_output=True)

mine = md5(out)
for other in sorted(os.listdir(out_dir)):
    if other.endswith(".png") and other != os.path.basename(out):
        if md5(os.path.join(out_dir, other)) == mine:
            os.remove(out)
            sys.exit(f"ABORT: {name} identical to {other} - stale download")

os.remove(src)
g = subprocess.run(["sips", "-g", "pixelWidth", "-g", "pixelHeight", out],
                   capture_output=True, text=True).stdout
w = g.split("pixelWidth:")[1].split()[0]; h = g.split("pixelHeight:")[1].split()[0]
if (int(w), int(h)) != SIZE:
    print(f"WARNING: {name}.png is {w}x{h}, expected {SIZE[0]}x{SIZE[1]}")
n = len([f for f in os.listdir(out_dir) if f.endswith(".png")])
print(f"{name}.png  {w}x{h}  {os.path.getsize(out)//1024}KB   [{n} in set]")
