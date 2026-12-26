#!/usr/bin/env python3
"""Emit the canonical Drive upload set for a project, one absolute path per line.

    python3 bin/upload_list.py projects/<slug>            # print the list
    python3 bin/upload_list.py projects/<slug> --count    # just the count

WHY THIS EXISTS -- do not hand-build the upload list again.

On 2026-10-05 the shinee-home-base upload was assembled by running
`ls -1 *.md *.txt *.json` and copying the 11 names it printed into the upload
call. That glob cannot match `.mp3`, so 02-narration.mp3 -- the actual
deliverable the editor needs -- was silently left out of a 97-file upload.

The verify step did not catch it, because it diffed Drive against the SAME
hand-built list. A file missing from the build list is invisible to a check
that reuses the build list. The only honest verification walks the directory
independently, which is what this script does: it globs everything and the
caller diffs Drive against its output.

REQUIRED asserts the files whose absence is a shipping failure rather than a
cosmetic one, so a missing narration fails loudly here instead of quietly in
Drive.
"""
import os, sys

# Never upload these: OS junk, editor droppings, and the generator sources
# (which live in git, not in the editor's folder).
SKIP_NAMES = {'.DS_Store', 'Thumbs.db', '.gitkeep'}
SKIP_SUFFIXES = ('.pyc', '.swp', '~')
SKIP_DIRS = {'gen', 'probes', '__pycache__'}

# A project that ships without one of these is broken, not merely incomplete.
REQUIRED = ['02-narration.mp3', '03-scenes.md', '01-script.txt', 'manifest.json']


def collect(proj):
    proj = os.path.abspath(proj)
    if not os.path.isdir(proj):
        sys.exit(f"not a directory: {proj}")

    top = []
    for name in sorted(os.listdir(proj)):
        path = os.path.join(proj, name)
        if not os.path.isfile(path):
            continue
        if name in SKIP_NAMES or name.startswith('.') or name.endswith(SKIP_SUFFIXES):
            continue
        top.append(path)

    imgdir = os.path.join(proj, 'images')
    imgs = []
    if os.path.isdir(imgdir):
        imgs = [os.path.join(imgdir, n) for n in sorted(os.listdir(imgdir))
                if n.lower().endswith('.png')]

    have = {os.path.basename(p) for p in top}
    missing = [r for r in REQUIRED if r not in have]
    if missing:
        sys.exit(f"REFUSING to build an upload list: missing {missing} in {proj}")

    return top, imgs


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    if not args:
        sys.exit("usage: upload_list.py <project-dir> [--count]")
    top, imgs = collect(args[0])
    allf = top + imgs
    if '--count' in sys.argv:
        print(f"{len(allf)} files = {len(top)} project + {len(imgs)} frames")
        for p in top:
            print(f"  {os.path.basename(p)}")
        return
    for p in allf:
        print(p)


if __name__ == '__main__':
    main()
