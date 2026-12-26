#!/usr/bin/env python3
"""Put one scene's prompt on the clipboard, correctly encoded, for a Cmd+V paste.

    python3 bin/copy_prompt.py <project-dir> <scene-number> [--style=3]

Prints the length and the em-dash count so the paste can be verified against
the browser's DOM afterwards.

WHY THIS EXISTS -- do not go back to a bare `pbcopy`.

`pbcopy` honours LC_CTYPE. This machine's shell runs with LC_CTYPE="C", under
which pbcopy does not treat its input as UTF-8, so it flags the pasteboard with
a non-UTF-8 encoding. The browser then decodes the bytes as MacRoman and every
em-dash arrives as the three characters '‚Äî'. A 4,779-character prompt reaches
Gemini as 4,803 characters of partly-corrupted text.

The trap is that **the obvious test passes.** Piping back through `pbpaste`
round-trips perfectly, because pbpaste decodes with the same wrong locale that
pbcopy encoded with, and the two errors cancel. The corruption is only visible
to a third party -- read the prompt box's innerText in the page and count.
"""
import os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) < 2:
        sys.exit("usage: copy_prompt.py <project-dir> <scene-number> [--style=3]")
    proj, want = args[0], args[1]
    style = next((a for a in sys.argv[1:] if a.startswith("--style")), "--style=3")

    import json
    out = subprocess.run([sys.executable, os.path.join(ROOT, "bin", "build_prompts.py"),
                          proj, style], capture_output=True, text=True, check=True)
    scenes = {s["n"]: s for s in json.loads(out.stdout)}
    if want not in scenes:
        sys.exit(f"scene {want} not in doc (have {len(scenes)})")
    text = scenes[want]["prompt"]

    env = dict(os.environ, LC_CTYPE="UTF-8", LANG="en_US.UTF-8")
    subprocess.run(["pbcopy"], input=text.encode("utf-8"), env=env, check=True)

    print(f"scene {want}  file {scenes[want]['file']}.png")
    print(f"  chars {len(text)}   em-dashes {text.count(chr(8212))}")
    print(f"  VERIFY in the page: innerText length {len(text)} and 0 occurrences of "
          f"the mojibake sequence")

if __name__ == "__main__":
    main()
