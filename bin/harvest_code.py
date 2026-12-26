#!/usr/bin/env python3
"""Print the Drive-verification script for ONE project, ready for Playwright run_code.

    python3 bin/harvest_code.py projects/<slug>

The folder id comes from the project's manifest (stages.4_drive.folder_id), and
the expected file list comes from a fresh directory walk (bin/upload_list.py).
Nothing is hand-edited per project, so the check cannot be pointed at the
previous project's folder. The script returns verdict PASS/FAIL with missing,
extra, duplicate names, whether the folder page shows the manifest title, and
how many rows are not owned by "me". Paste the output into browser_run_code_unsafe.

The Drive account must be the one that owns the folder (u/1 = drive-owner).
"""
import json, os, subprocess, sys

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if len(sys.argv) != 2:
    sys.exit(__doc__)
proj = os.path.abspath(sys.argv[1])
m = json.load(open(os.path.join(proj, "manifest.json")))
fid = (m.get("stages", {}).get("4_drive") or {}).get("folder_id")
if not fid:
    sys.exit("manifest has no stages.4_drive.folder_id - record the folder id after creating the folder")
paths = subprocess.run([sys.executable, os.path.join(root, "bin", "upload_list.py"), proj],
                       capture_output=True, text=True, check=True).stdout.split("\n")
names = sorted(os.path.basename(p) for p in paths if p.strip())
title = m["video_title"].rstrip(".")
tpl = open(os.path.join(root, ".pwsend", "harvest_list.template.js"), encoding="utf-8").read()
print(tpl.replace("__FOLDER_ID__", fid)
         .replace("__EXPECTED__", json.dumps(names))
         .replace("__TITLE__", json.dumps(title)))
