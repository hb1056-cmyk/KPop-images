#!/usr/bin/env python3
"""Put a prompt file on the clipboard, correctly encoded, for a Cmd+V paste.

    python3 bin/copy_prompt_file.py projects/<slug>/gen/prompt-04.txt

The Rosabel reels keep their prompts as files written by gen/gen_prompts.py,
rather than being rebuilt from the scene doc the way bin/copy_prompt.py does it
for the Kpop All Day projects. The encoding fix is the same and is the whole
reason this is a script and not a `pbcopy`: see bin/copy_prompt.py's docstring.
pbcopy honours LC_CTYPE, this shell runs with LC_CTYPE=C, and a round-trip
through pbpaste hides the corruption because both ends decode with the same
wrong locale.
"""
import os, subprocess, sys

def main():
    if len(sys.argv) < 2:
        sys.exit("usage: copy_prompt_file.py <prompt-file>")
    path = sys.argv[1]
    text = open(path, encoding="utf-8").read()
    env = dict(os.environ, LC_CTYPE="UTF-8", LANG="en_US.UTF-8")
    subprocess.run(["pbcopy"], input=text.encode("utf-8"), env=env, check=True)
    print(f"{os.path.basename(path)}  chars {len(text)}  "
          f"em-dashes {text.count(chr(8212))}")
    print(f"  VERIFY in the page: innerText length {len(text)}, 0 mojibake")

if __name__ == "__main__":
    main()
