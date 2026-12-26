#!/usr/bin/env python3
"""Stage 5 alternative: one frame per call from Cloudflare Workers AI.

    python3 bin/cf_gen.py --prompt-file p.txt --neg-file neg.txt --out images/01_0-00.jpg --seed 7

Parallel to the Gemini browser stage, but stateless: no thread, no in-thread
reference, no "redraw the previous image". Every call is independent.

Model: @cf/black-forest-labs/flux-2-klein-4b, which takes multipart/form-data
(NOT json) and supports negative_prompt, seed and width/height. Cost is
26.05 neurons per 512x512 output tile measured as FRACTIONAL AREA with a
4-tile minimum, and no step component. Anything at or under 1024x1024 of area
bills the same 104.20 -- so 1360x768 (native 16:9) is free relative to
1024x576. Steps are free too.

Prints the neuron cost of every call (from the cf-ai-neurons response header)
and a running total, so a batch can be stopped before the 10,000/day free
allocation runs out.
"""
import argparse, base64, json, math, os, sys
import requests
from dotenv import load_dotenv

MODEL = "@cf/black-forest-labs/flux-2-klein-4b"
TILE_NEURONS = 26.05
DAILY_FREE = 10000

load_dotenv()

MIN_TILES = 4.0  # measured floor: anything at or under 1024x1024 bills the same

def tiles(w, h):
    """Fractional 512x512 tiles, with a measured 4-tile minimum charge.

    Verified: 512x288, 1024x576, 1024x1024 and 1360x768 all bill 104.20
    (= 4 x 26.05), while 1536x864 bills 131.88 (= 5.0625 x 26.05).
    """
    return max(MIN_TILES, (w * h) / (512 * 512))

def estimate(w, h):
    return tiles(w, h) * TILE_NEURONS

def generate(prompt, out_path, negative=None, seed=None, width=1024, height=576):
    acct = os.environ["CLOUDFLARE_ACCOUNT_ID"]
    url = f"https://api.cloudflare.com/client/v4/accounts/{acct}/ai/run/{MODEL}"
    form = {"prompt": (None, prompt), "width": (None, str(width)),
            "height": (None, str(height))}
    if negative:
        form["negative_prompt"] = (None, negative)
    if seed is not None:
        form["seed"] = (None, str(seed))

    r = requests.post(
        url,
        headers={"Authorization": f"Bearer {os.environ['CLOUDFLARE_API_TOKEN']}"},
        files=form,
        timeout=180,
    )
    neurons = float(r.headers.get("cf-ai-neurons", 0) or 0)
    if r.status_code != 200:
        return None, neurons, f"ERROR {r.status_code}: {r.text[:300]}"

    body = r.json()
    img = body.get("result", {}).get("image")
    if not img:
        return None, neurons, f"ERROR no image in response: {json.dumps(body)[:300]}"

    data = base64.b64decode(img)
    if not data.startswith(b"\xff\xd8\xff"):
        return None, neurons, f"ERROR not a JPEG: {data[:8]!r}"

    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "wb") as f:
        f.write(data)
    return out_path, neurons, None

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--prompt-file")
    ap.add_argument("--prompt")
    ap.add_argument("--neg-file")
    ap.add_argument("--out", required=True)
    ap.add_argument("--seed", type=int)
    ap.add_argument("--width", type=int, default=1360)
    ap.add_argument("--height", type=int, default=768)
    a = ap.parse_args()

    if a.prompt_file:
        prompt = open(a.prompt_file).read().strip()
    elif a.prompt:
        prompt = a.prompt
    else:
        sys.exit("need --prompt or --prompt-file")
    negative = open(a.neg_file).read().strip() if a.neg_file else None

    if len(prompt) > 1800:
        print(f"WARNING prompt is {len(prompt)} chars; long prompts dilute the "
              f"scene on this model. Target 1200-1600.", file=sys.stderr)

    path, neurons, err = generate(prompt, a.out, negative, a.seed, a.width, a.height)
    budget = DAILY_FREE / estimate(a.width, a.height)
    if err:
        print(f"{err}  (neurons={neurons})")
        sys.exit(1)
    print(f"saved {path}  neurons={neurons:.2f}  "
          f"({a.width}x{a.height} = {tiles(a.width,a.height):.3f} tiles, "
          f"~{int(budget)} frames/day on the free allocation)")

if __name__ == "__main__":
    main()
