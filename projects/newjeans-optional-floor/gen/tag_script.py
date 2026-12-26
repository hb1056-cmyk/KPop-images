#!/usr/bin/env python3
"""Rebuild 01-script-tagged.txt from 01-script.txt with this project's tags.

Kept as a file rather than done by hand, because the script was re-cut after
the first render and the tags had to be reapplied identically. Branded
paragraphs (the intro, the mid-roll call to action, the sign-off) take NO tag:
they are the editor's read, and they also get no frame at stage 3.
"""
import io, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(HERE)

BRANDED = {3, 27, 53}
TAGS = {
 0:'serious', 1:'serious', 2:'curious',
 4:'curious', 5:'explaining', 6:'measured', 7:'thoughtful', 8:'emphatic',
 9:'curious', 10:'serious', 11:'dry', 12:'curious', 13:'curious',
 14:'measured', 15:'dry', 16:'curious', 17:'serious', 18:'measured',
 19:'quietly', 20:'serious', 21:'candid', 22:'quietly',
 23:'emphatic', 24:'serious', 25:'measured', 26:'quietly',
 28:'curious', 29:'measured', 30:'candid', 31:'thoughtful',
 32:'measured', 33:'candid', 34:'curious', 35:'serious',
 36:'serious', 37:'measured', 38:'serious', 39:'measured', 40:'quietly',
 41:'curious', 42:'thoughtful', 43:'serious', 44:'emphatic', 45:'measured',
 46:'thoughtful', 47:'quietly', 48:'serious', 49:'emphatic',
 50:'thoughtful', 51:'quietly', 52:'warm',
}

src = io.open(os.path.join(PROJ, '01-script.txt'), encoding='utf-8').read()
paras = [p for p in src.split('\n\n') if p.strip()]
if len(paras) != 54:
    sys.exit(f"expected 54 paragraphs, found {len(paras)} - the tag map is "
             "indexed by paragraph and must be revisited before re-tagging")
if set(TAGS) & BRANDED:
    sys.exit("a branded paragraph has been given a tag")
if set(TAGS) | BRANDED != set(range(len(paras))):
    sys.exit("every paragraph must be either tagged or branded")

out = [f"[{TAGS[i]}] {p}" if i in TAGS else p for i, p in enumerate(paras)]
io.open(os.path.join(PROJ, '01-script-tagged.txt'), 'w',
        encoding='utf-8').write("\n\n".join(out) + "\n")
print(f"{len(paras)} paragraphs, {len(TAGS)} tagged, branded untagged: {sorted(BRANDED)}")
