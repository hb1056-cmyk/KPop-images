#!/usr/bin/env python3
"""Scaffold a project folder for one video."""
import json, os, sys, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import envload; envload.load_env()

PALETTES = {
    "style-2": "industry-cool",   # five fixed muted colours, bare black line legs
    "style-3": "full-colour-storybook",  # open palette, reserved cast colours, trousers
    "style-5": "dramatic-oil-painting",  # no reserved cast colour - see styles/style-5.md
}

TEMPLATE = {
    "video_title": None,
    "created": None,
    "style": None,
    "palette": None,
    "voice_id": None,
    "model": None,
    "stages": {
        "1_script":    {"done": False, "notes": ""},
        "2_audio":     {"done": False, "chars": None, "duration_s": None, "chunks": None},
        "3_scenes":    {"done": False, "scene_count": None},
        "3_images":    {"done": False, "generated": 0, "expected": None, "last_scene": None},
        "4_drive":     {"done": False, "folder_id": None},
    },
}

def main():
    if len(sys.argv) < 3:
        sys.exit('usage: new_project.py <slug> "<Video Title>" [style-1|style-2|style-3|style-5]')
    slug, title = sys.argv[1], sys.argv[2]
    style = sys.argv[3] if len(sys.argv) > 3 else "style-2"
    root = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                        "projects", slug)
    if os.path.exists(root):
        sys.exit(f"{root} already exists")
    os.makedirs(os.path.join(root, "images"))

    m = dict(TEMPLATE)
    m["video_title"] = title
    m["created"] = datetime.date.today().isoformat()
    m["style"] = style
    m["palette"] = PALETTES.get(style)
    m["voice_id"] = os.environ.get("ELEVENLABS_VOICE_ID")
    m["model"] = os.environ.get("ELEVENLABS_MODEL", "eleven_v3")
    json.dump(m, open(os.path.join(root, "manifest.json"), "w"), indent=2)

    print(f"created projects/{slug}/")
    for f in ("00-source.md", "01-script.txt", "01-script-tagged.txt",
              "01-factcheck.md", "03-scenes.md"):
        print(f"  (expected) {f}")
    print("  manifest.json  written")
    print("  images/        empty")

if __name__ == "__main__":
    main()
