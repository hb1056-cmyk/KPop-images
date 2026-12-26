#!/usr/bin/env python3
"""Verify a narration render against its script, the way that actually works.

    bin/verify_asr.py <project-dir> [--seg 180]

A single full-file whisper pass is NOT trustworthy: whisper drops into
one-line-per-second hallucination loops, mid-file as well as at the end, and a
loop both inflates the word count and hides whatever real text it replaced.
See docs/pronunciation.md.

So this transcribes OVERLAPPING SEGMENTS, checks each one for a repeated 6-gram
before using it, discards any segment that loops, stitches the survivors on
their overlap, and only then diffs against the script.

Needs ffmpeg and `uvx --from mlx-whisper`.
"""
import argparse, collections, difflib, json, os, re, subprocess, sys, tempfile

MODEL = "mlx-community/whisper-large-v3-turbo"

def norm(t):
    t = t.lower().replace("’", "'")
    return re.sub(r"[^a-z0-9' ]", " ", t).split()

def duration(path):
    out = subprocess.run(["ffprobe","-v","error","-show_entries","format=duration",
                          "-of","csv=p=0",path], capture_output=True, text=True, check=True)
    return float(out.stdout.strip())

def transcribe(mp3, start, length, workdir, tag):
    clip = os.path.join(workdir, f"{tag}.mp3")
    subprocess.run(["ffmpeg","-v","error","-y","-i",mp3,"-ss",str(start),
                    "-t",str(length),"-c","copy",clip], check=True)
    subprocess.run(["uvx","--from","mlx-whisper","mlx_whisper","--model",MODEL,
                    "--language","en","--output-format","txt","--output-name",tag,
                    "--output-dir",workdir,clip],
                   check=True, capture_output=True)
    return open(os.path.join(workdir, tag + ".txt")).read()

def loops(words, n=6, limit=3):
    """The cheap loop detector: a 6-gram repeating more than `limit` times."""
    if len(words) <= n:
        return None
    c = collections.Counter(" ".join(words[i:i+n]) for i in range(len(words)-n))
    gram, count = c.most_common(1)[0]
    return (gram, count) if count > limit else None

def stitch(a, b, window=300):
    for k in range(20, 5, -1):
        key = " ".join(b[:k])
        hay = a[-window:]
        for i in range(len(hay)-k):
            if " ".join(hay[i:i+k]) == key:
                return a[:len(a)-window+i] + b
    return a + b

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project")
    ap.add_argument("--seg", type=float, default=180.0, help="segment length, seconds")
    ap.add_argument("--overlap", type=float, default=8.0)
    a = ap.parse_args()
    proj = os.path.abspath(a.project)
    mp3 = os.path.join(proj, "02-narration.mp3")
    script = norm(open(os.path.join(proj, "01-script.txt")).read())
    dur = duration(mp3)

    with tempfile.TemporaryDirectory() as wd:
        kept, dropped, unverified = [], [], []
        counter = [0]

        def decode(start, length, depth=0):
            """Return clean words for this span, or record it as unverified.

            A looping segment is re-cut and re-decoded, recursively, because a
            half can loop too. The earlier version kept whichever half came back
            clean and SILENTLY DISCARDED the other - which removed real words
            from the merged transcript and then reported them as a deficit
            against the script. A clean render looked like a 400-word skip.
            Content is never dropped now: a span that will not decode cleanly is
            reported, so it can be checked directly instead of being averaged in.
            """
            counter[0] += 1
            tag = f"s{counter[0]}"
            w = norm(transcribe(mp3, start, length, wd, tag))
            lp = loops(w)
            if not lp:
                return w
            if depth >= 3 or length < 12:
                unverified.append((round(start, 1), round(length, 1), lp[1], lp[0][:46]))
                return None
            dropped.append((round(start, 1), round(length, 1), lp[1], lp[0][:46]))
            half = length / 2
            a = decode(start, half + 2, depth + 1)
            b = decode(start + half, half + 2, depth + 1)
            if a is None and b is None:
                return None
            if a is None:
                return b
            if b is None:
                return a
            return stitch(a, b)

        start, i = 0.0, 0
        while start < dur - 1:
            length = min(a.seg, dur - start + 1)
            w = decode(start, length)
            if w:
                kept.append(w)
            start += a.seg - a.overlap
            i += 1

        merged = kept[0]
        for nxt in kept[1:]:
            merged = stitch(merged, nxt)

    sm = difflib.SequenceMatcher(None, script, merged)
    print(f"duration                    : {dur:.2f}s")
    print(f"similarity to 01-script.txt : {sm.ratio()*100:.1f}%   "
          f"({len(script)} script words vs {len(merged)} decoded)")
    blocks = [(t,i1,i2,j1,j2) for t,i1,i2,j1,j2 in sm.get_opcodes() if t != "equal"]
    print(f"difference blocks           : {len(blocks)}")
    if dropped:
        print(f"\nSPANS THAT LOOPED AND WERE RE-CUT: {len(dropped)}")
        for st, ln, cnt, gram in dropped:
            print(f"  {st}s +{ln}s  6-gram x{cnt}: {gram!r}")
    if unverified:
        print(f"\n*** UNVERIFIED SPANS: {len(unverified)} - check these directly, "
              f"the similarity figure does NOT cover them ***")
        for st, ln, cnt, gram in unverified:
            print(f"  {st}s +{ln}s  still looping x{cnt}: {gram!r}")
    else:
        print("\nevery span decoded cleanly; the figure covers the whole file")
    print()
    for t,i1,i2,j1,j2 in blocks:
        print(f"  {t:8} script[{' '.join(script[i1:i2])[:60]!r}] -> asr[{' '.join(merged[j1:j2])[:60]!r}]")

if __name__ == "__main__":
    main()
