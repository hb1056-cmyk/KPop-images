#!/usr/bin/env python3
"""Render candidate respellings in one short clip, so a name can be tuned
without re-rendering a whole script.

    python3 bin/probe_pronunciation.py out.mp3 Taemin Taymin Taeminn "Tay min"

Speaks "Option one. <candidate>. <candidate>." for each, in one request.
Costs a few hundred characters instead of nine thousand.
"""
import base64, json, os, sys, urllib.request, urllib.error
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import envload; envload.load_env()

API = "https://api.elevenlabs.io/v1"
WORDS = ["one", "two", "three", "four", "five", "six", "seven", "eight"]

def main():
    if len(sys.argv) < 3:
        sys.exit("usage: probe_pronunciation.py <out.mp3> <candidate> [candidate ...]")
    out, cands = sys.argv[1], sys.argv[2:]
    key = os.environ["ELEVENLABS_API_KEY"]
    voice = os.environ["ELEVENLABS_VOICE_ID"]
    model = os.environ.get("ELEVENLABS_MODEL", "eleven_v3")
    stability = float(os.environ.get("ELEVENLABS_STABILITY", "0.5"))

    parts = []
    for i, c in enumerate(cands):
        # Say it twice: once in isolation, once mid-sentence, because the
        # drift shows up in running speech rather than on the bare word.
        parts.append(f"Option {WORDS[i]}. {c}. And this is a sentence about {c} "
                     f"to hear {c} in the middle of a line.")
    text = " ".join(parts)

    payload = {"text": text, "model_id": model,
               "voice_settings": {"stability": stability}}
    req = urllib.request.Request(
        f"{API}/text-to-speech/{voice}/with-timestamps?output_format=mp3_44100_128",
        data=json.dumps(payload).encode(),
        headers={"xi-api-key": key, "Content-Type": "application/json"},
        method="POST")
    try:
        with urllib.request.urlopen(req) as r:
            res = json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(f"HTTP {e.code}\n{e.read().decode()[:500]}")

    open(out, "wb").write(base64.b64decode(res["audio_base64"]))
    print(f"{out}  ({len(text)} chars, stability {stability})")
    for i, c in enumerate(cands):
        print(f"  option {WORDS[i]}: {c}")

if __name__ == "__main__":
    main()
