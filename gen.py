#!/usr/bin/env python3
"""
One image per call from Cloudflare Workers AI (flux-1-schnell).

    python gen.py "<prompt>" out/001.jpg [steps]

The model accepts only `prompt` and `steps` (1-8) -- no seed, no width/height,
no negative_prompt. Output is 1024x1024 JPEG. Generation is non-deterministic,
so re-running the same prompt is itself a valid retry.
"""
import base64, os, sys, requests
from dotenv import load_dotenv

load_dotenv()
URL = (
    "https://api.cloudflare.com/client/v4/accounts/"
    f"{os.environ['CLOUDFLARE_ACCOUNT_ID']}"
    "/ai/run/@cf/black-forest-labs/flux-1-schnell"
)

def main():
    if len(sys.argv) < 3:
        print('usage: gen.py "<prompt>" <out_path> [steps 1-8]')
        sys.exit(2)
    prompt, out_path = sys.argv[1], sys.argv[2]
    steps = int(sys.argv[3]) if len(sys.argv) > 3 else 4
    if not 1 <= steps <= 8:
        print(f"ERROR steps must be 1-8, got {steps}")
        sys.exit(2)

    r = requests.post(
        URL,
        headers={"Authorization": f"Bearer {os.environ['CLOUDFLARE_API_TOKEN']}"},
        json={"prompt": prompt, "steps": steps},
        timeout=120,
    )
    if r.status_code != 200:
        print(f"ERROR {r.status_code}: {r.text[:300]}")
        sys.exit(1)

    data = base64.b64decode(r.json()["result"]["image"])
    if not data.startswith(b"\xff\xd8\xff"):
        print(f"ERROR not a JPEG: first bytes {data[:8]!r}")
        sys.exit(1)

    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "wb") as f:
        f.write(data)
    print(f"saved {out_path} ({len(data)} bytes)")

if __name__ == "__main__":
    main()
