#!/usr/bin/env python3
"""Build labelled contact sheets so every frame can be read against its scene.

    bin/contact_sheet.py <project-dir> [out-dir] [--per 16]

The mechanical checks pass on a frame that is a valid, correctly sized, uniquely
hashed picture OF THE WRONG SCENE. Three consecutive runs have had a defect that
only reading the frames found, so this is not optional - it is the check.
"""
import os, sys
from PIL import Image, ImageDraw

def main():
    proj = os.path.abspath(sys.argv[1])
    out = sys.argv[2] if len(sys.argv) > 2 and not sys.argv[2].startswith('--') \
        else os.path.join(proj, 'contact')
    per = 16
    if '--per' in sys.argv:
        per = int(sys.argv[sys.argv.index('--per') + 1])
    os.makedirs(out, exist_ok=True)
    d = os.path.join(proj, 'images')
    files = sorted(f for f in os.listdir(d) if f.endswith('.png'))
    cols, tw = 4, 420
    made = []
    for s in range(0, len(files), per):
        chunk = files[s:s + per]
        rows = (len(chunk) + cols - 1) // cols
        th = int(tw * 572 / 1024)
        sheet = Image.new('RGB', (cols * tw, rows * (th + 26)), 'white')
        dr = ImageDraw.Draw(sheet)
        for i, f in enumerate(chunk):
            im = Image.open(os.path.join(d, f)).convert('RGB').resize((tw, th))
            x, y = (i % cols) * tw, (i // cols) * (th + 26)
            sheet.paste(im, (x, y + 26))
            dr.rectangle([x, y, x + tw, y + 25], fill='black')
            dr.text((x + 6, y + 7), f[:-4], fill='white')
        p = os.path.join(out, f'sheet-{s//per + 1}.png')
        sheet.save(p)
        made.append((p, [f[:-4] for f in chunk]))
    for p, names in made:
        print(p, len(names), names[0], '->', names[-1])

if __name__ == '__main__':
    main()
