#!/usr/bin/env python3
"""
Stage 2: tagged script -> narration mp3 + character-level alignment.

Reads  <project>/01-script-tagged.txt
Writes <project>/02-narration.mp3
       <project>/02-alignment.json      raw per-character timings, tags stripped
       <project>/02-transcript-timed.txt  human-readable, one sentence per line

Splits on sentence boundaries when the script exceeds the per-request limit,
stitches with previous_request_ids so the voice does not reset between chunks,
and offsets each chunk's timings by the true duration of the audio before it.
"""
import base64, json, os, re, subprocess, sys, urllib.request, urllib.error
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import envload; envload.load_env()

API = "https://api.elevenlabs.io/v1"
CHUNK_LIMIT = int(os.environ.get("ELEVENLABS_CHUNK_LIMIT", "4800"))
OUTPUT_FORMAT = "mp3_44100_128"


def get(path, key):
    req = urllib.request.Request(f"{API}{path}", headers={"xi-api-key": key})
    try:
        with urllib.request.urlopen(req) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        return {"_error": f"HTTP {e.code}", "_body": e.read().decode()[:300]}


def quota(key):
    """Remaining characters, or None if the key lacks the user_read scope."""
    d = get("/user/subscription", key)
    if "_error" in d or "character_count" not in d:
        return None
    return {"used": d["character_count"], "limit": d["character_limit"],
            "remaining": d["character_limit"] - d["character_count"],
            "resets": d.get("next_character_count_reset_unix"),
            "tier": d.get("tier")}


def post(path, payload, key):
    req = urllib.request.Request(
        f"{API}{path}",
        data=json.dumps(payload).encode(),
        headers={"xi-api-key": key, "Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(f"HTTP {e.code} from {path}\n{e.read().decode()[:600]}")


def split_script(text, limit):
    """Split into chunks under `limit`, only ever at a sentence end."""
    sentences = re.findall(r'[^.!?]*[.!?]+[\s]*|[^.!?]+$', text)
    chunks, cur = [], ""
    for s in sentences:
        if len(s) > limit:
            sys.exit(f"Single sentence exceeds {limit} chars; split it by hand:\n{s[:200]}...")
        if len(cur) + len(s) > limit:
            chunks.append(cur)
            cur = s
        else:
            cur += s
    if cur.strip():
        chunks.append(cur)
    return chunks


def duration(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=nw=1:nk=1", path],
        capture_output=True, text=True, check=True)
    return float(out.stdout.strip())


def decode(src, dst):
    """Decode an mp3 to wav, honouring its gapless tags, so the samples that
    reach the joined file are exactly the samples the encoder intended."""
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src,
                    "-c:a", "pcm_s16le", "-ar", "44100", dst], check=True)


def strip_tags(chars, starts, ends):
    """Drop [emotion tag] spans from the alignment so offsets map to spoken text."""
    keep_c, keep_s, keep_e, depth = [], [], [], 0
    for c, s, e in zip(chars, starts, ends):
        if c == "[":
            depth += 1
            continue
        if c == "]":
            depth = max(0, depth - 1)
            continue
        if depth == 0:
            keep_c.append(c); keep_s.append(s); keep_e.append(e)
    return keep_c, keep_s, keep_e


def sentences_with_times(chars, starts, ends):
    """Collapse characters into sentences with a start time each."""
    out, buf, t0 = [], [], None
    for c, s, e in zip(chars, starts, ends):
        if t0 is None and not c.isspace():
            t0 = s
        buf.append(c)
        if c in ".!?":
            text = "".join(buf).strip()
            if text:
                out.append((t0 if t0 is not None else s, e, text))
            buf, t0 = [], None
    if "".join(buf).strip():
        out.append((t0 or 0.0, ends[-1] if ends else 0.0, "".join(buf).strip()))
    return out


def hhmmss(t):
    m, s = divmod(t, 60)
    return f"{int(m):d}:{s:05.2f}"


def main():
    if len(sys.argv) < 2:
        sys.exit("usage: stage2_tts.py <project-dir> [--confirm]")
    proj = os.path.abspath(sys.argv[1])
    # Spending credits requires an explicit --confirm. Without it this is a
    # costed preview and nothing is sent. Fail safe, not fail open.
    confirm = "--confirm" in sys.argv

    key = os.environ.get("ELEVENLABS_API_KEY")
    voice = os.environ.get("ELEVENLABS_VOICE_ID")
    model = os.environ.get("ELEVENLABS_MODEL", "eleven_v3")
    if not key or not voice:
        sys.exit("ELEVENLABS_API_KEY and ELEVENLABS_VOICE_ID must be set (source .env)")

    src = os.path.join(proj, "01-script-tagged.txt")
    if not os.path.exists(src):
        sys.exit(f"missing {src}")
    text = open(src).read().strip()

    chunks = split_script(text, CHUNK_LIMIT)
    billable = len(text)
    print(f"script: {billable} chars -> {len(chunks)} request(s), model {model}, voice {voice}")
    for i, c in enumerate(chunks, 1):
        print(f"  chunk {i}: {len(c)} chars | starts: {c.strip()[:70]!r}")
    est_min = billable / 841.0   # measured: 7,719 chars -> 9:11 of audio
    print(f"\nbillable characters: {billable}")
    print(f"estimated audio:     ~{est_min:.1f} min")

    q = quota(key)
    if q is None:
        print("quota:               unavailable (key lacks user_read scope)")
    else:
        import datetime
        rst = (datetime.datetime.fromtimestamp(q["resets"]).strftime("%Y-%m-%d")
               if q["resets"] else "?")
        print(f"quota:               {q['remaining']:,} of {q['limit']:,} left "
              f"on {q['tier']}, resets {rst}")
        if billable > q["remaining"]:
            short = billable - q["remaining"]
            print(f"\n*** NOT ENOUGH CREDITS: short by {short:,} characters. ***")
            print("A render would fail partway through and still bill for what it sent.")
            print(f"Either trim the script by {short:,} characters or wait for the reset.")
            sys.exit(1)
        margin = q["remaining"] - billable
        if margin < billable * 0.25:
            print(f"note: only {margin:,} characters would remain afterwards")
    if not confirm:
        print("\n" + "=" * 62)
        print("PREVIEW ONLY - nothing sent, no credits spent.")
        print("Read 01-script-tagged.txt, then re-run with --confirm to render:")
        print(f"  python3 bin/stage2_tts.py {sys.argv[1]} --confirm")
        print("=" * 62)
        return
    print("\n--confirm given: sending to ElevenLabs, this spends credits.\n")

    parts, wavs, prev_ids = [], [], []
    all_c, all_s, all_e = [], [], []
    offset = 0.0
    tmp = os.path.join(proj, ".chunks")
    os.makedirs(tmp, exist_ok=True)

    for i, chunk in enumerate(chunks, 1):
        print(f"rendering chunk {i}/{len(chunks)} ...", flush=True)
        payload = {"text": chunk, "model_id": model,
                   "previous_request_ids": prev_ids[-3:]}
        res = post(f"/text-to-speech/{voice}/with-timestamps?output_format={OUTPUT_FORMAT}",
                   payload, key)

        mp3 = os.path.join(tmp, f"{i:02d}.mp3")
        open(mp3, "wb").write(base64.b64decode(res["audio_base64"]))
        parts.append(mp3)

        al = res.get("alignment") or res.get("normalized_alignment") or {}
        c, s, e = strip_tags(al.get("characters", []),
                             al.get("character_start_times_seconds", []),
                             al.get("character_end_times_seconds", []))
        # Clamp the seam: the measured audio duration and the reported
        # alignment disagree by a few ms, which can put the next chunk's
        # first character marginally before the previous chunk's last.
        floor = all_e[-1] if all_e else 0.0
        all_c += c
        all_s += [max(x + offset, floor) for x in s]
        all_e += [max(x + offset, floor) for x in e]
        wav = os.path.join(tmp, f"{i:02d}.wav")
        decode(mp3, wav)
        wavs.append(wav)
        # Offset by the DECODED length. An mp3's gapless tags mean its decoded
        # audio is shorter than its container duration, and it is the decoded
        # samples that end up in the stitched file.
        offset += duration(wav)
        if res.get("request_id"):
            prev_ids.append(res["request_id"])

    out_mp3 = os.path.join(proj, "02-narration.mp3")
    # Join in the sample domain, then encode ONCE.
    #
    # Do not be tempted back to `-c copy` here. It appears to work: the frame
    # count of the output is exactly the sum of the inputs, and ffmpeg only
    # emits a non-monotonic-dts warning. But every mp3 carries gapless metadata
    # -- an encoder delay at the head and padding at the tail -- and a decoder
    # only honours it for the first file in a concatenated stream. The second
    # chunk's ~25ms delay and the first chunk's tail padding stop being
    # metadata and become real silence in the middle of the file, so every
    # timestamp after the seam runs early by 50-70ms. That is small enough to
    # survive listening and large enough to misplace every downstream scene.
    lst = os.path.join(tmp, "list.txt")
    open(lst, "w").write("".join(f"file '{w}'\n" for w in wavs))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat",
                    "-safe", "0", "-i", lst,
                    "-c:a", "libmp3lame", "-b:a", "128k", out_mp3], check=True)

    json.dump({"characters": all_c,
               "character_start_times_seconds": all_s,
               "character_end_times_seconds": all_e,
               "chunks": len(chunks), "model": model, "voice_id": voice},
              open(os.path.join(proj, "02-alignment.json"), "w"))

    with open(os.path.join(proj, "02-transcript-timed.txt"), "w") as f:
        for t0, t1, sent in sentences_with_times(all_c, all_s, all_e):
            f.write(f"[{hhmmss(t0)}] {sent}\n")

    total = duration(out_mp3)
    for p in parts + wavs:
        if os.path.exists(p): os.remove(p)
    for junk in ("list.txt",):
        j = os.path.join(tmp, junk)
        if os.path.exists(j): os.remove(j)
    os.rmdir(tmp)

    print(f"\n02-narration.mp3        {total/60:.1f} min ({total:.1f}s)")
    print(f"02-alignment.json       {len(all_c)} characters")
    print(f"02-transcript-timed.txt {sum(1 for _ in open(os.path.join(proj,'02-transcript-timed.txt')))} lines")
    print(f"billed characters       ~{billable}")


if __name__ == "__main__":
    main()
