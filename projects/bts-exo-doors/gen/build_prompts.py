#!/usr/bin/env python3
"""Emit the Gemini prompt set for this project.

    python3 gen/build_prompts.py > .gemini-run/prompts-bts.json

Mirrors newjeans-optional-floor/gen/build_prompts.py. WHY NOT bin/build_prompts.py:
same reason as there - this project's frame stems are measured m-ss timestamps,
not grid positions, so bin/build_prompts.py's fixed-grid header regex does not
apply. Built from scenes.BUILT directly; the HOUSE STYLE BLOCK is IMPORTED
from bin/build_prompts.py rather than copied, so Style 3 cannot drift between
the two paths.
"""
import importlib.util, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(PROJ))
sys.path.insert(0, HERE)

import scenes as S

_spec = importlib.util.spec_from_file_location(
    "house_prompts", os.path.join(ROOT, "bin", "build_prompts.py"))
house = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(house)

STYLE = house.STYLE3
PREAMBLE = house.PREAMBLE

NOPEOPLE = ("This drawing has no people in it. Not an infographic, no chart "
            "software look.")


def main():
    chunks = json.load(open(os.path.join(PROJ, "03-chunks.json")))
    stems = {w["n"]: w["stem"] for w in chunks["windows"]}

    out = []
    for n, mode, body, present, bg, text in S.BUILT:
        parts = [PREAMBLE, STYLE]
        if mode == "noobj":
            parts.append(NOPEOPLE)
        parts.append("The drawing: " + text)
        assert n in stems, f"scene {n} has no stem in 03-chunks.json"
        out.append({"n": str(n), "file": stems[n], "prompt": "\n\n".join(parts)})

    assert len(out) == len(stems) == len(S.BUILT), (
        f"{len(out)} prompts against {len(stems)} stems and {len(S.BUILT)} scenes")
    assert len({p["file"] for p in out}) == len(out), "duplicate frame stems"
    json.dump(out, sys.stdout, indent=1)


if __name__ == "__main__":
    main()
