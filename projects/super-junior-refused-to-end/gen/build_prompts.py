#!/usr/bin/env python3
"""Emit the Gemini prompt set for this project.

    python3 gen/build_prompts.py > .gemini-run/prompts-sj113.json

WHY NOT bin/build_prompts.py. That tool parses 03-scenes.md, and its header
regex is written for the fixed-grid header shape. This project's header carries
the measured filename and the hold time as well, and its frame stems are the
MEASURED m-ss of each beat rather than a grid position, so they are not
addressable by arithmetic at all. Bending the shared regex to fit would put every shipped project's
prompt set at risk for no gain, and parsing a document this repo generated from
scenes.py in order to recover what scenes.py already holds is a round trip that
can only lose.

So the prompts are built from scenes.BUILT directly, and the HOUSE STYLE BLOCK
is IMPORTED from bin/build_prompts.py rather than copied, so Style 3 cannot
drift between the two paths.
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

# bin/build_prompts.py's NOPEOPLE3 ends by telling the model to CHOOSE a
# coloured background "to suit the subject". Every scene here already names its
# ground and carries the full-bleed clause for that exact colour, so that
# sentence would hand the choice back and contradict the clause. Only the part
# that still says something true is kept.
NOPEOPLE = ("This drawing has no people in it. Not an infographic, no chart "
            "software look.")


def main():
    chunks = json.load(open(os.path.join(PROJ, "03-chunks.json")))
    stems = {w["n"]: w["stem"] for w in chunks["windows"]}

    out = []
    for n, mode, cast, body, words, bg, text in S.BUILT:
        parts = [PREAMBLE, STYLE]
        if mode == "noobj":
            parts.append(NOPEOPLE)
        parts.append("The drawing: " + text)
        assert n in stems, f"scene {n} has no stem in 03-chunks.json"
        out.append({"n": str(n), "file": stems[n], "prompt": "\n\n".join(parts)})

    # The server, check_frames.py and save_frame_from.py all key on the stem, so
    # a disagreement between them is the failure that silently saves a frame
    # under a name nothing else looks for.
    assert len(out) == len(stems) == len(S.BUILT), (
        f"{len(out)} prompts against {len(stems)} stems and {len(S.BUILT)} scenes")
    assert len({p["file"] for p in out}) == len(out), "duplicate frame stems"
    json.dump(out, sys.stdout, indent=1)


if __name__ == "__main__":
    main()
