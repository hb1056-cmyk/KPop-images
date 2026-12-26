"""Load the project .env so scripts do not depend on whatever the shell exports.

WHY: ~/.zshrc exported a different ELEVENLABS_VOICE_ID than .env (the house
voice), and the TTS scripts read os.environ only. A render started from a
plain terminal silently used the wrong voice AND stamped it into the manifest.

Rule: .env WINS over the shell for every key it defines. If the shell held a
different value, say so on stderr so the mismatch is visible, then use .env.
"""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def load_env(path=None):
    path = path or os.path.join(ROOT, ".env")
    if not os.path.exists(path):
        return
    for line in open(path, encoding="utf-8"):
        line = line.split("#", 1)[0].strip()
        if not line or "=" not in line:
            continue
        k, v = line.split("=", 1)
        k, v = k.strip(), v.strip().strip('"').strip("'")
        if k.startswith("export "):
            k = k[7:].strip()
        old = os.environ.get(k)
        if old is not None and old != v and k.endswith("_ID"):
            print(f"envload: shell has {k}={old} but .env says {v}; using .env",
                  file=sys.stderr)
        os.environ[k] = v
