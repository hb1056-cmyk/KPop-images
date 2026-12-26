#!/usr/bin/env python3
"""Save the newest Gemini download as a set-matching PNG.

    python3 bin/save_frame.py <project-dir> <NN_m-ss> [--fit]

Replaces the per-project copies (tdl.py, tsave.py, save3.py). The blob-URL
extractor died when Gemini began serving generated images from
googleusercontent instead of blob: — that taints the canvas and blocks CORS
fetches. The "Download full size image" button still works, so frames arrive
as 2752x1536 JPEGs and get downscaled to the set's 1024x572.

--fit is for the Rosabel reels, which are vertical 9:16 rather than 16:9: it
scales the long edge to 1024 and keeps the aspect ratio, so a portrait frame
lands at 572x1024 instead of being squashed into a landscape box. Without it a
9:16 frame would be resampled to exactly 1024x572 and come out distorted.
"""
import glob, hashlib, os, subprocess, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DL = os.path.join(ROOT, ".playwright-mcp")
MAX_AGE = 300
SIZE = (1024, 572)

def md5(f):
    return hashlib.md5(open(f, "rb").read()).hexdigest()

def main():
    if len(sys.argv) < 3:
        sys.exit("usage: save_frame.py <project-dir> <NN_m-ss> [--fit]")
    fit = "--fit" in sys.argv
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    proj, name = os.path.abspath(args[0]), args[1]
    out_dir = os.path.join(proj, "images")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, name + ".png")

    # The download completes asynchronously after the click returns, so a save
    # fired immediately can arrive before the file does. Wait it out.
    for _ in range(30):
        cands = sorted(glob.glob(os.path.join(DL, "Gemini-Generated-Image-*.jpeg")),
                       key=os.path.getmtime, reverse=True)
        if cands:
            src = cands[0]
            size = -1
            while size != os.path.getsize(src):   # and wait for it to stop growing
                size = os.path.getsize(src)
                time.sleep(0.4)
            break
        time.sleep(1)
    else:
        sys.exit("no Gemini download found in .playwright-mcp")

    age = time.time() - os.path.getmtime(src)
    if age > MAX_AGE:
        sys.exit(f"newest download is {int(age)}s old - refusing, probably a stale file")

    resize = (["-Z", str(max(SIZE))] if fit
              else ["-z", str(SIZE[1]), str(SIZE[0])])
    subprocess.run(["sips", "-s", "format", "png"] + resize +
                   [src, "--out", out], check=True, capture_output=True)

    # A download click that lands before the new image renders re-saves the
    # previous frame under the new name, and Gemini reuses its own filenames
    # so this is invisible by name. Compare against the whole set.
    mine = md5(out)
    for other in sorted(os.listdir(out_dir)):
        if other.endswith(".png") and other != os.path.basename(out):
            if md5(os.path.join(out_dir, other)) == mine:
                os.remove(out)
                sys.exit(f"ABORT: identical to {other} - stale download, not a new image")

    os.remove(src)
    g = subprocess.run(["sips", "-g", "pixelWidth", "-g", "pixelHeight", out],
                       capture_output=True, text=True).stdout
    w = g.split("pixelWidth:")[1].split()[0]
    h = g.split("pixelHeight:")[1].split()[0]
    if fit:
        if max(int(w), int(h)) != max(SIZE):
            print(f"WARNING: {name}.png is {w}x{h}, long edge should be {max(SIZE)}")
        elif int(h) <= int(w):
            print(f"WARNING: {name}.png is {w}x{h} - not portrait, but --fit was used")
    elif (int(w), int(h)) != SIZE:
        print(f"WARNING: {name}.png is {w}x{h}, expected {SIZE[0]}x{SIZE[1]}")
    kb = os.path.getsize(out) // 1024
    n = len([f for f in os.listdir(out_dir) if f.endswith(".png")])
    print(f"{name}.png  {w}x{h}  {kb}KB   [{n} frames in set]")

if __name__ == "__main__":
    main()
