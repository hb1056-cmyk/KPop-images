#!/usr/bin/env python3
"""Local batch server for the Gemini image loop.

The Playwright sandbox has no `require`/`fs`, so it cannot read the prompt file
or write a PNG. It does have `fetch`. This server is the bridge:

    GET  /batch?start=I&count=K   -> [{n, file, prompt}, ...]
    POST /img/<file>              -> body is raw base64 PNG; written to disk
    GET  /state                   -> what has been saved so far

Images land in .gemini-run/raw/<file>.png and are promoted into the project by
bin/save_frame_from.py, so a bad generation never overwrites a good frame
(docs/automation.md, "Safety when overwriting").
"""
import base64, hashlib, json, os, sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs

ROOT = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(ROOT, "raw")
os.makedirs(RAW, exist_ok=True)
PROMPTS = json.load(open(sys.argv[1]))
BY_FILE = {p["file"]: p for p in PROMPTS}

# A SECOND "DONE" DIRECTORY, because bin/save_frame_from.py REMOVES the source
# when it promotes a frame into the project. Once a batch is promoted, raw/ is
# empty again and /next happily re-offers work that is already finished - which
# on 2026-10-31 would have regenerated forty frames that were sitting in
# images/ the whole time. The project's images/ is the real source of truth.
IMAGES = os.path.abspath(sys.argv[2]) if len(sys.argv) > 2 else None


def done(file):
    if os.path.exists(os.path.join(RAW, file + ".png")):
        return True
    return bool(IMAGES) and os.path.exists(os.path.join(IMAGES, file + ".png"))


class H(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def _send(self, code, body, ctype="application/json"):
        b = body if isinstance(body, bytes) else body.encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(b)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(b)

    def do_GET(self):
        u = urlparse(self.path)
        q = parse_qs(u.query)
        if u.path == "/batch":
            start = int(q.get("start", ["0"])[0])
            count = int(q.get("count", ["8"])[0])
            self._send(200, json.dumps(PROMPTS[start:start + count]))
        elif u.path == "/one":
            self._send(200, json.dumps(BY_FILE[q["file"][0]]))
        elif u.path == "/next":
            # The driver stays byte-identical across every batch by asking the
            # server what is still missing instead of being handed indices.
            count = int(q.get("count", ["8"])[0])
            todo = [p for p in PROMPTS if not done(p["file"])]
            self._send(200, json.dumps(todo[:count]))
        elif u.path == "/whoami":
            # THE STEMS DO NOT IDENTIFY THE PROJECT. Every project numbers its
            # windows NN_m-ss, so /next looked perfectly correct on 2026-10-31
            # while a STALE SERVER from the previous session - still holding
            # this port, still serving the previous project's prompts - handed
            # back 01_0-00, 02_0-10 and so on. Fifty-four frames were generated
            # from the wrong project's scenes before an extra 55th file gave it
            # away. The driver now asserts this endpoint before it sends
            # anything, so the prompt SET has to match, not just the filenames.
            import hashlib
            h = hashlib.sha256("\n".join(p["prompt"] for p in PROMPTS).encode()).hexdigest()
            self._send(200, json.dumps({"prompts_path": os.path.abspath(sys.argv[1]),
                                        "count": len(PROMPTS), "sha256": h[:16],
                                        "raw": RAW, "images": IMAGES, "pid": os.getpid()}))
        elif u.path == "/driver":
            # SERVES THE DRIVER TO ITSELF, so the Playwright tool call that runs
            # it can be ten lines instead of a hundred and forty. The tool
            # echoes whatever code it is given - inline OR loaded from a file -
            # back into the transcript on EVERY batch, which on a 79-frame set
            # is ten copies of the whole driver. A shim that fetches this and
            # evals it costs one copy.
            d = os.path.join(os.path.dirname(ROOT), ".pwsend", "drive.js")
            try:
                self._send(200, open(d, "rb").read(), "text/plain")
            except OSError as e:
                self._send(404, json.dumps({"error": str(e)}))
        elif u.path == "/state":
            got = sorted(p["file"] for p in PROMPTS if done(p["file"]))
            self._send(200, json.dumps({"saved": len(got), "files": got}))
        else:
            self._send(404, "{}")

    def do_POST(self):
        u = urlparse(self.path)
        if not u.path.startswith("/img/"):
            return self._send(404, "{}")
        name = u.path[5:]
        if name not in BY_FILE:
            return self._send(400, json.dumps({"error": "unknown file " + name}))
        n = int(self.headers["Content-Length"])
        raw = base64.b64decode(self.rfile.read(n))
        # REFUSE A DUPLICATE IMAGE, by content.
        #
        # When a send errors ("I seem to be encountering an error"), the page
        # still holds the PREVIOUS turn's picture, and a scraper scoped to the
        # last turn captures that instead - banking beat 1's drawing under beat
        # 9's name. It looks exactly like success: a valid PNG, right size,
        # right style, and check_frames.py cannot see it because two scenes in
        # the same project legitimately share a palette.
        #
        # On 2026-11-22 that produced four files holding two distinct images.
        # So the bridge compares md5 against every frame already on disk and
        # rejects a match, which turns a silent mis-assignment into a visible
        # failure the driver retries.
        digest = hashlib.md5(raw).hexdigest()
        for d in [x for x in (RAW, IMAGES) if x and os.path.isdir(x)]:
            for existing in os.listdir(d):
                if not existing.endswith(".png"):
                    continue
                if existing == name + ".png":
                    continue
                with open(os.path.join(d, existing), "rb") as fh:
                    if hashlib.md5(fh.read()).hexdigest() == digest:
                        return self._send(409, json.dumps({
                            "rejected": name,
                            "reason": "identical to " + existing,
                            "md5": digest}))

        out = os.path.join(RAW, name + ".png")
        with open(out, "wb") as fh:
            fh.write(raw)
        self._send(200, json.dumps({"saved": name, "bytes": len(raw), "md5": digest}))


if __name__ == "__main__":
    # Fail LOUDLY and distinguishably. Backgrounded with output to a log, an
    # "Address already in use" traceback is invisible until something downstream
    # looks wrong, and on 2026-10-31 that cost a whole set: the previous
    # session's server was still bound here and answered every request.
    # Test for a LIVE LISTENER by connecting, not by binding. A bind probe
    # without SO_REUSEADDR is stricter than HTTPServer (which sets
    # allow_reuse_address), so it reports a fatal conflict on the TIME_WAIT
    # socket a just-killed server leaves behind - refusing to start when the
    # port is in fact available.
    import socket
    probe = socket.socket()
    probe.settimeout(0.5)
    live = probe.connect_ex(("127.0.0.1", 8731)) == 0
    probe.close()
    if live:
        sys.stderr.write("FATAL: something is already LISTENING on port 8731, almost "
                         "certainly a server left running by an earlier session. Kill it "
                         "first - do NOT assume it is serving this project.\n")
        sys.exit(3)
    srv = HTTPServer(("127.0.0.1", 8731), H)
    sys.stderr.write(f"serving {len(PROMPTS)} prompts from {os.path.abspath(sys.argv[1])}\n"
                     f"done = raw/ OR {IMAGES}\n")
    sys.stderr.flush()
    srv.serve_forever()
