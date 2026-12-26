---
name: drive-upload-via-browser-file-chooser
description: "Uploading the file set to the Drive owner's Drive must go through the dedicated file-upload tool, not setFiles inside run-code."
metadata:
  node_type: memory
  type: feedback
  originSessionId: 6bfa4382-191f-45ea-af2a-16dd8a337b6b
  modified: 2026-12-16T13:41:27.888Z
---

When uploading a project's files into Drive through the browser (signed in as the Drive owner, /u/1), trigger New → File upload, but hand the paths to the harness's dedicated **browser_file_upload** tool — calling `chooser.setFiles(...)` inside a run-code-unsafe block does not satisfy the MCP harness's modal tracking, so every later browser tool call then errors with "does not handle the modal state" until browser_file_upload is called.

**Why:** the file chooser is a modal the harness owns; an in-page setFiles leaves it unresolved from the harness's view.

**How to apply:** open the New menu and click File upload to raise the chooser, then call browser_file_upload with all absolute paths at once (`require`/`fs` are NOT available in run-code, so inline the path array or build it with a Bash step). Afterward verify by [[drive-list-is-virtualized]] harvest, never the toast; count duplicate names per [[drive-upload-can-duplicate-a-file]]; confirm owner = "me" in list layout per [[drive-folder-ownership-to-owner]]. Also: `.pwsend/` is gitignored but `drive.js` is tracked — stage it with `git add -f`.
