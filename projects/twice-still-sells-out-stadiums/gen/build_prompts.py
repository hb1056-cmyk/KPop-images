#!/usr/bin/env python3
"""Write the Gemini prompt set for this project.

    python3 gen/build_prompts.py      # -> .gemini-run/prompts-twice-still-sells-out-stadiums.json

Copied from tvxq-three-restarts/gen/build_prompts.py (which mirrors viviz-the-receipt):
frame stems are measured m-ss timestamps, so bin/build_prompts.py's header regex does not apply. The HOUSE
STYLE 3 BLOCK and PREAMBLE are imported from bin/build_prompts.py, not copied,
so the look cannot drift. Refuses to run unless gen/gen_scenes.py's audit
passes.
"""
import importlib.util, json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(PROJ))
OUT = os.path.join(ROOT, ".gemini-run", "prompts-twice-still-sells-out-stadiums.json")
sys.path.insert(0, HERE)

r = subprocess.run([sys.executable, os.path.join(HERE, "gen_scenes.py"), "--audit"])
if r.returncode:
    sys.exit("audit failed - not writing prompts")

import scenes as S

_spec = importlib.util.spec_from_file_location("house_prompts", os.path.join(ROOT, "bin", "build_prompts.py"))
house = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(house)

NOPEOPLE = "This drawing has no people in it. Not an infographic, no chart software look."

chunks = json.load(open(os.path.join(PROJ, "03-chunks.json")))
stems = {w["n"]: w["stem"] for w in chunks["windows"]}

out = []
for n, mode, figs, body, bg, text in S.BUILT:
    parts = [house.PREAMBLE, house.STYLE3]
    if mode == "noobj":
        parts.append(NOPEOPLE)
    parts.append("The drawing: " + text)
    out.append({"n": str(n), "file": stems[n], "prompt": "\n\n".join(parts)})

assert len(out) == len(stems) == len(S.BUILT)
assert len({p["file"] for p in out}) == len(out), "duplicate frame stems"
os.makedirs(os.path.dirname(OUT), exist_ok=True)
json.dump(out, open(OUT, "w"), indent=1, ensure_ascii=False)
print(f"wrote {len(out)} prompts -> {OUT}")
