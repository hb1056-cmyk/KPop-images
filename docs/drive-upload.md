# Uploading to Google Drive

The final stage: get a finished project folder into the shared **Kpop All Day images** Drive folder, one subfolder per video.

Target parent: `1jNx537xNMo-vgNLX8i_yVMCxNQ9JnEjC`

---

## Accounts: discover the index, never assume it

Several accounts are signed in in the same browser profile at once, and the
`/u/N/` index in a Google URL selects which one you act as. Switching between
them needs no login — see the note below.

**The index is assigned by sign-in order, not by account.** Whichever account was
signed in first is `/u/0/`, the next is `/u/1/`. That order changes whenever the
user signs in again, so any written mapping of index to account is true only for
the session it was written in. **Do not record one, and do not carry one over
from a previous session** — a stale mapping that looks authoritative is worse
than no mapping, because it invites skipping the check.

Instead, probe at the start of each session and use what comes back:

```js
// visit https://drive.google.com/drive/u/0/my-drive, /u/1/, /u/2/ … and read:
[...document.querySelectorAll('[aria-label*="Google Account"]')]
  .map(e => e.getAttribute('aria-label'))
```

Then use whichever index turned out to hold the account that stage needs —
the image-generation account for Gemini, the personal account for Drive.
Re-read the label on the page you are actually about to act on, because Google
also silently redirects between indices.

The verification is not a safety check layered on top of a known mapping. It
*is* how the mapping is established.

**This does not contradict [automation.md](automation.md)'s "do the Google
sign-in by hand."** That warning is about *authenticating* — feeding credentials
through an automated browser risks a suspicious-sign-in challenge and, on a
Workspace account, a lockout. Selecting between sessions that are **already
authenticated** involves no login flow and carries none of that risk. The two
were conflated here for several runs; they are separate things.

---

## Use the browser

The Drive folder lives in **Shared with me**, not in anyone's My Drive. That single fact rules out the two obvious approaches:

| Route | Result |
|-------|--------|
| Google Drive MCP connector | `Requested entity was not found` — connector is authorised to an account without access |
| `rclone` | Cannot see the folder **and does not say so** |
| Browser via Playwright | Works, no setup |

**The rclone failure is the dangerous one.** Passing an unreachable `--drive-root-folder-id` does not error — rclone silently falls back to the remote's root:

```
--drive-root-folder-id=1jNx537xN...   → 8 dirs: ACCOUNTING, Workspace Videos, …
--drive-root-folder-id=BOGUSbogus123  → the same 8 dirs
```

Identical output for a deliberately invalid ID. An upload would have scattered 91 PNGs across the root of a shared team drive and exited 0. If rclone is ever used here, **always run the bogus-ID control first** and confirm the two listings differ.

## The flow

Same browser session as stage 5, so no extra sign-in.

1. Navigate to the parent folder ID.
2. `New` → `New folder`, type the video title, Enter.
   - Button: `button[guidedhelpid="new_menu_button"]`
   - Field: `input[aria-label="New folder"]` — do *not* target `[role=dialog] input[type=text]`, it also matches a hidden "Search transcript" box and trips strict mode.
3. Read the new folder's ID from its row (`.closest('[data-id]')`) and navigate straight to it. Double-clicking the row is less reliable.
4. `New` → `File upload`, then `browser_file_upload` with the absolute paths. Playwright intercepts the native chooser — the tool result confirms with `[File chooser]: can be handled by browser_file_upload`. Calling `browser_file_upload` with no paths cancels it safely.
5. Poll `document.body.innerText` for `N uploads complete`.

91 files in one call took under ten seconds. **Folder upload** also exists and is the better option once project folders hold script, audio and alignment too — it creates the destination subfolder itself.

## Verify by listing, not by the toast

The upload toast is not proof. Reload the folder and diff the actual filenames against the local set.

Drive **virtualises its rows**: a naive scrape returns only what is currently rendered. The first attempt here returned 50 of 91 with a contiguous missing tail (51–90) — the signature of a failed scroll, not a failed upload. Find the real scroll container before harvesting:

```js
const sc = Array.from(document.querySelectorAll('*'))
  .filter(e => /auto|scroll/.test(getComputedStyle(e).overflowY)
            && e.scrollHeight > e.clientHeight + 200)
  .sort((a, b) => b.scrollHeight - a.scrollHeight)[0];
```

Then scroll it in steps, harvesting `[data-tooltip]` / `[aria-label]` names into a Set after each step, and stop only when the count stalls *and* you are at the bottom. Diff that Set against `ls` output.

A contiguous missing **tail** means the scrape failed. A contiguous missing **head** also means
the scrape failed — that one is not obvious, and it looks far more alarming, because the files
reported missing are the ones you uploaded first. Scattered gaps mean the upload failed.

**Start the harvest at the top and creep.** Setting `sc.scrollTop = 0` and waiting before the
first harvest matters: the list does not reliably begin at the top, and striding down at 70% of
the viewport outruns row rendering. Steps of ~35% with a ~700ms settle after each one, plus a
final harvest at the bottom, returned all 90 where the coarse pass returned 50.

**Strip the type suffix before diffing.** A row's `data-tooltip` is the filename followed by a
file-type word — `01_0-00.png Image`, `00-source.md Markdown`, `02-narration.mp3 Audio`,
`02-alignment.json Unknown` — not the `Shared file` this doc previously assumed. Diffing
without stripping it reports *every* file missing, which reads like a catastrophic upload
failure and is really a string-matching bug. Strip repeatedly: folder rows carry two suffixes.

## Log

| Date | Folder | Files | Result |
|------|--------|-------|--------|
| 2026-08-23 | `EXO-CBX vs SM` | 91 | All 91 verified by name |
| 2026-08-27 | `K-pop's Dating Rule Was Never About Morality` | 91 | All 91 verified by name |
| 2026-08-29 | `The K-pop Industry Wasn't Built to Hear This` | 90 | All 90 verified by name |
| 2026-08-28 | `The Part of Being an Idol No One Prepares For` | 76 | All 76 verified by name |
| 2026-08-29 | `BTS Calls Him a Co-Leader. He Won't Take the Title.` | 91 | All 91 verified by name |

| How Minho Actually Talks About His Members | 99 | 89 frames + 10 project files | `1kBOLh_vl5OT1I7NWWRYfEnDLYw7L1-Wj` | verified 99/99 by name || 2026-09-02 | `Two KATSEYE Members Are Gone. The Group Won't Call It Permanent.` | 102 | 10 project files + 92 frames | `1p1Ag4ZngS13k-7Vwyf26sWw7KDyppbOg` | verified 102/102 by name |

---

## Run log — Key Was Gone Six Months (2026-09-06)

100 files (10 project + 90 frames) into
`1qX_UYlwfyfcLPLXVVGNOGvaSAMc9aXVB`. Verified by name: 137 rows harvested,
100/100 matched, none missing.

**Run `clean_transcript.py` before uploading, not just before stage 3.** The
timed transcript still held `Ohnyu` and `Haennim`. Uploading it as-is would have
put the respellings in front of the editor — exactly what that script exists to
prevent. It is now part of the upload prep, and both the raw and clean
transcripts ship.

**Ownership transfer.** The recipient must already have access: drive-owner@
was inherited as Editor from the parent, so the flow was Share → the person's
role dropdown → **Transfer ownership** → **Send Invitation**. Drive says
"You'll be the owner until this person accepts", the row then reads
**Pending owner**, and the transfer only completes when they accept. Do not
report a transfer as done on the strength of the toast alone.

---

## Run log — Four Solo Careers That Didn't Need SHINee (2026-09-09)

100 files (10 project + 90 frames) into `1fSE9Md99Anc5sAidtYv4M32ONX4jwKIC`.
Verified by name: 298 rows harvested, 100/100 matched, none missing.
Ownership transfer to drive-owner@ sent; row shows **Pending owner**.

Indices this session (discovered, not assumed): `/u/0/` = account-a@example.com,
`/u/1/` = account-b@example.com. Drive work done as `/u/1/`.

**The Share button cannot be driven the obvious way.** Two things bite:

- The **toolbar** Share button reports `aria-hidden="false"` and
  `aria-disabled="false"` with a row selected, and Playwright still refuses it as
  "not visible". Don't fight it.
- **JS-dispatched clicks silently fail.** Dispatching synthetic `MouseEvent`s at
  the row and the Share control opens *empty* `[role=dialog]` nodes — three of
  them — and nothing usable. Drive wants trusted input.

What works is a real Playwright click on the row's **More actions** button, then
`Share`, then the **`Share ⌥⌘A`** item in the submenu that appears (the first
`Share` only opens the submenu).

**The share dialog lives in an iframe.** `document.querySelector('[role=dialog]')
.innerText` returns empty and reads like the dialog failed to open. It did open —
query into the frame, or use the snapshot/find tooling which crosses frames
automatically.

Then: the person's role dropdown → **Transfer ownership** → **Send Invitation**.

---

## Run log — Super Junior Survived Two Exits (2026-09-11)

105 files (10 project + 95 frames) into `14fsNmGtgLPXoiJehSwTuUTJ5jLF27Iyn`.
Verified by name: 105 rows harvested, 105/105 matched, 0 missing, 0 extra.
Ownership transfer to drive-owner@ sent; row confirmed reading **Pending owner**.

Indices this session (discovered, not assumed): `/u/0/` = account-a@example.com,
`/u/1/` = account-b@example.com — same as the last run, but re-probed rather than
carried over.

**The row's own Share button is still a trap, and now there are two of them.**
With a row selected there is a `Share (⌥⌘A)` button *on the row* and a
`Share ⌥⌘A` button *in the selection toolbar*. The row one reports enabled and
Playwright refuses it as "not visible" — the same failure as the toolbar button
last run. The working path is unchanged and worth following exactly:

row **More actions (Alt+A)** → `Share` → the **`Share ⌥⌘A`** item in the submenu
that appears (the first `Share` only opens the submenu).

Two selector details that cost time:

- `[data-id="<id>"]` matches **three** elements per row (the `tr`, a hover div and
  a tooltip div) and trips strict mode. Use `tr[data-id="<id>"]`.
- `[aria-label="More actions (Alt+A)"]` matches **two** (a toolbar div and the
  button). Use `button[aria-label="More actions (Alt+A)"]`.

The dialog is still inside an iframe, so `document.querySelector('[role=dialog]')`
still looks empty. The snapshot/find tooling crosses frames and is the easy way in.

**The harvest needed no scrolling this time** — 105 rows came back on the first
pass because the new folder's own listing is short. Do not take that as a licence
to skip the creep-and-harvest: it is the folder's row count that decides, and the
failure mode (a contiguous missing head or tail) looks exactly like a failed
upload.

---

## Run log — SHINee Didn't Decide To Keep Going Once (2026-09-12)

108 files (10 project + 98 frames) into `1o4ej80clijsB6djxH-l_0F-oQ2eJMgGF`.
Verified by name: 108/108 matched, 0 missing. Ownership transfer to drive-owner@
sent; row confirmed reading **Pending owner**.

Indices this session (discovered, not assumed): `/u/0/` = account-a@example.com,
`/u/1/` = account-b@example.com. Drive work done as `/u/1/`. Same as the last two
runs, and re-probed anyway.

The documented path worked unchanged and first time: row
**More actions (Alt+A)** → `Share` → the **`Share ⌥⌘A`** item in the submenu →
the person's role dropdown → **Transfer ownership** → **Send Invitation**, with
`tr[data-id=…]` and `button[aria-label="More actions (Alt+A)"]` to dodge the two
strict-mode traps. The dialog is still inside an iframe and the find/snapshot
tooling still crosses it automatically.

**The type suffix has grown a second word: `Shared`.** Rows now come back as
`01_0-00.png Image Shared`, `02-narration.mp3 Audio Shared`,
`00-source.md Markdown Shared`. The existing advice to "strip repeatedly" is
what saved this — the harvest returned 216 rows for 108 files, i.e. every file
twice, once stripped clean and once still carrying ` Shared`. That looks alarming
in a diff (108 "extras") and is purely a stripping artifact.

Make the stripper loop over a suffix set that includes `Shared`, and treat a
result where `extras == expected` as the signature of an unstripped suffix rather
than a duplicate upload. The check that matters is **MISSING: none**.

---

## Run log — The Trainee Who Owed Half A Million Dollars (2026-09-24)

77 files (13 project + 64 frames) into `10AwI3RPMXDE4eVQa0AHwzMxUMLNkfWkd`.
Verified by name: 77 rows harvested, 77/77 matched, 0 missing, 0 extra.
Ownership transfer to drive-owner@example.com sent; row confirmed reading
**Pending owner**, dialog confirmed **"Invitation sent."**

Indices this session (discovered, not assumed): `/u/0/` = account-a@example.com,
`/u/1/` = account-b@example.com. Drive work done as `/u/1/`. Same as recent runs,
re-probed anyway rather than carried over.

The documented row-level path worked first time, unchanged: row
**More actions (Alt+A)** → `Share` → the **`Share ⌥⌘A`** item in the submenu →
the person's role dropdown → **Transfer ownership** → **Send Invitation**,
using `tr[data-id="…"] button[aria-label="More actions (Alt+A)"]` to dodge the
strict-mode trap and the iframe-crossing find tooling for the dialog itself.

**The virtualized-list harvest needed a more patient loop than the documented
one.** A first pass using the `scrollTop >= scrollHeight - clientHeight`
break condition stopped after 40 of 77 rows — the container's `scrollHeight`
changes as rows mount/unmount, so a break computed once per iteration against
a value read before the scroll can fire early. The fix: recompute the scroll
container fresh each iteration, track "stall" as *neither the row count nor
scrollTop advancing* rather than a single bottom check, and only stop after
several consecutive stalled iterations. No `Shared` suffix to strip yet on a
freshly-uploaded, not-yet-accepted folder — that appears after acceptance, per
the SHINee run's note.

This was the first fixed-grid-mode project (docs/fixed-grid-mode.md): 64
frames instead of the ~95-100 a cut-point doc of this length would produce,
plus 3 extra project files (`03-chunks.json`, `HANDOFF.md`) that cut-point
projects don't have.

## Run log — The Fit Test (2026-09-26)

77 files (12 project + 65 frames) into `1lvqeKh99Ef6govjw0vToKT9zzSUYNPUh`.
Verified by name: 77 rows harvested, 77/77 matched, 0 missing, 0 extra.
Ownership transfer to drive-owner@example.com sent; row confirmed reading
**Pending owner**, dialog confirmed **"Invitation sent."**

Indices this session (discovered, not assumed): `/u/0/` = account-a@example.com,
`/u/1/` = account-b@example.com. Drive work done as `/u/1/`. Same as the last two
runs, re-probed anyway rather than carried over.

**The patient harvest loop from the previous run worked unchanged** — 26
iterations, all 77 rows. Worth keeping as the default; the early-termination
bug it fixed does not reappear.

**Two small corrections to the documented share path**, both of which cost a
round trip here:

1. **The role control is found by `aria-label`, not by text.** Matching a button
   whose `innerText` is exactly `Editor` finds the wrong element and the menu
   never opens — the dialog's people rows are themselves `role=menuitem` and
   pollute a text-based search. The reliable selector is
   `button[aria-label="Editor. change permission"]`. The general-access control
   next to it is `Restricted change general access`, so the labels disambiguate
   cleanly where the text does not.
2. **The menu closes between tool calls.** Opening `More actions` in one call
   and clicking the submenu in the next fails with a 30s timeout — the menu is
   dismissed when the call ends. Row menu → hover `Share` → click the
   `Share ^⌥⌘A` submenu item must happen **inside a single script**.

Also worth noting for future runs: the target account may already appear in the
dialog as an **Editor**, inherited from the parent folder. That is not a
problem and does not need removing first — transfer ownership is offered from
that existing row's dropdown directly.

This was the second fixed-grid project: 65 frames, 12 project files (no
`HANDOFF.md` this time, since the run was not split across models).

## Run log — We Will Always Be Five (2026-09-27)

75 files (11 project + 64 frames) into `1fNIMVmpSce2NSC6HvvWhpJKVL4-VGZNH`.
Verified by name: 76 rows harvested (75 files plus the parent-folder row),
75/75 matched, 0 missing, 0 extra. Ownership transfer to drive-owner@example.com
sent; row confirmed reading **Pending owner**, dialog confirmed
**"Invitation sent."**

Indices this session (discovered, not assumed): `/u/0/` = account-a@example.com,
`/u/1/` = account-b@example.com. Drive work done as `/u/1/`, and the account label
was re-read on the page being acted on rather than trusted from the probe.

**Correction: the role dropdown needs a trusted click too, exactly like the
Share button.** The previous run recorded the right *selector*
(`button[aria-label="Editor. change permission"]`) but the helper clicked it
with an in-page `el.click()`. That returns `ok: true` and does nothing — the
menu never opens, and the only symptom is that a follow-up probe finds no role
options and the person still reads "Editor". This is the same "Drive wants
trusted input" failure already documented for the Share control, and it costs a
round trip because the JS click *reports success*.

Use a Playwright click inside the frame:

```js
const f = page.frames().find(fr => fr.url().includes('drivesharing/driveshare'));
await f.locator('button[aria-label="Editor. change permission"]').click();
await page.waitForTimeout(2000);
await f.getByRole('menuitem', { name: /Transfer ownership/ }).first().click();
```

**And it must be one script**, for the same reason the row menu must be: the
role menu is dismissed when the tool call ends, so opening it in one call and
clicking `Transfer ownership` in the next fails with a 30s timeout on an
element Playwright can see but calls "not visible".

Two further notes:

- `f.getByText('Transfer ownership', { exact: true })` resolves to the inner
  `<span>`, which is never "visible" to Playwright. Match the `menuitem` role,
  not the text node.
- A `[role=menuitem]` locator filtered by `hasText` matches the whole **person
  row** first (it contains the submenu's text), so `.first()` clicks the wrong
  thing silently. `getByRole('menuitem', { name: /Transfer ownership/ })` picks
  the right one.

the Drive owner again appeared already as **Editor**, inherited from the parent, and
transfer was offered straight from that row's dropdown. The patient harvest
loop worked unchanged: 26 iterations, all rows, no scrolling artifacts. No
`Shared` suffix to strip on a freshly-uploaded folder, as expected.

Third fixed-grid project: 64 frames, 11 project files.

## Run log — Taemin Came Back Different (2026-09-29)

93 files (12 project + 81 frames) into `1QHBGVJlBtZ9uN79ve5OFjrwL_828RgV6`.
Verified by name: 93 rows harvested, 93/93 matched, 0 missing, 0 extra.
Ownership transfer to drive-owner@example.com sent; row confirmed reading
**Pending owner**, dialog confirmed **"Invitation sent."**

Indices this session (discovered, not assumed): `/u/0/` = account-a@example.com,
`/u/1/` = account-b@example.com. Drive work done as `/u/1/`, and the account label
re-read on the parent-folder page itself immediately before acting.

The documented path worked first time and unchanged, share dialog through
ownership transfer. Nothing new to add to it.

**One URL form to know.** `drive.google.com/u/N/drive/my-drive` returns a bare
404 that looks exactly like "not signed in". The working form puts the index
*after* `drive`: `drive.google.com/drive/u/N/my-drive`. A probe written the
first way will report every account signed out and send you off to fix an
authentication problem that does not exist.

## Run log — SHINee Never Replaced Jonghyun (2026-09-30)

89 files (11 project + 78 frames) into `1PueHKPvC1OG764BI7050oTqb8T4LLImy`.
Verified by name: 89 rows harvested after stripping the type suffix, 89/89
matched, 0 missing, 0 extra. The harvest also returns the parent-folder
navigation row (`Kpop All Day images`) — expected, and excluded from the diff.

Indices this session (discovered, not assumed): `/u/0/` = account-a@example.com,
`/u/1/` = account-b@example.com. Drive work as `/u/1/`, label re-read on the
parent-folder page immediately before acting.

**The "Share" context-menu entry is a submenu, not the action.** Both the
right-click menu and the row's More-actions menu list `Share` twice: a bare
`Share` that only opens a submenu, and inside it a second `Share` carrying the
`^⌥⌘A` shortcut, which is the one that opens the dialog. Clicking the bare one
opens the **Organize / move picker** instead — a `[role=dialog]` with empty
innerText and no `driveshare` iframe, which looks like a share dialog that
failed to load rather than the wrong dialog entirely. Select on the suffix:

```js
page.getByRole('menuitem', { name: /Share/ }).filter({ hasText: '⌥⌘A' }).first()
```

The keyboard shortcut is not a workaround — sending `Control+Alt+Meta+a` to the
selected row did nothing at all.

**When the target already has access, ownership transfer is a role change, not
an invite.** the Drive owner inherits Editor from the parent folder, so typing her
address into the "Add people" box is the wrong path. Open her existing row's
permission dropdown (`[aria-label="Editor. change permission"]`), choose
**Transfer ownership**, then **Send Invitation** in the confirmation. The row
then reads **Pending owner** and the dialog shows **"Invitation sent"**. Both
confirmations appear only after a few seconds of "Saving / Updating
permissions", so read the frame twice before concluding it failed.

## Build the upload list with `bin/upload_list.py`, never by hand

**The narration mp3 went missing from a shipped folder on 2026-10-05, and the
verify step reported 97/97 anyway.**

What happened: the upload set was assembled by running `ls -1 *.md *.txt *.json`
and copying the eleven names it printed into the upload call. That glob cannot
match `.mp3`, so `02-narration.mp3` — the one file the editor actually cuts
against — was never sent. Every earlier project had shipped it correctly; this
was a one-run regression caused by typing the list out instead of walking the
directory.

**Why the verification did not catch it.** The post-upload diff compared the
Drive listing against *the same hand-built list*, so the two agreed perfectly.
A file missing from the build list is invisible to any check that reuses the
build list. The check was not weak — it was circular.

So the rule has two halves, and both matter:

    python3 bin/upload_list.py projects/<slug>            # the paths to upload
    python3 bin/upload_list.py projects/<slug> --count    # sanity-read it first

- **Build from the directory.** `upload_list.py` globs every top-level file,
  drops `.DS_Store` and other junk, adds `images/*.png`, and refuses to emit
  anything at all if `02-narration.mp3`, `03-scenes.md`, `01-script.txt` or
  `manifest.json` is absent. A missing narration now fails loudly at list-build
  time instead of silently in Drive.
- **Verify against an independent walk.** Diff the harvested Drive listing
  against `upload_list.py`'s output — not against whatever list was passed to
  the uploader. If those two can ever be the same hand-typed object, the
  verification proves nothing.

The harvest returns one extra name, the parent folder's breadcrumb (`Kpop All
Day images`); discard it before diffing. Expect `frames + project files`, e.g.
86 frames + 12 files = **98**.

---

## Verifying the upload: the list is virtualized, and a partial harvest looks like a failure (2026-10-24)

The standing rule is to diff Drive's own row list against a **fresh** directory
walk rather than against the list that drove the upload. That rule is right and
it held again. What nearly broke on this run was the *harvest*, not the diff.

Drive's file list recycles DOM nodes. Scrolling it with `mouse.wheel` and
collecting `c-wiz div[data-id]` as you go returned **28 rows out of 75**, twice,
by two different strategies — once with a wheel loop, once by finding the scroll
container and setting `scrollTop` directly. The second attempt could not even
find a scroll container (`scrollHeight` never exceeded `clientHeight`), so the
whole approach was addressing something that was not the scroller.

**The failure mode is what makes this dangerous.** A partial harvest does not
look like a broken harvest. It looks like a confident, specific answer: "28 of
your 75 files are on Drive, and here is exactly which ones." The names that came
back were a plausible contiguous block (08, 24, 40–64, manifest.json), which is
exactly what a genuinely interrupted upload would look like.

**What works:** render the entire list at once instead of scrolling it.

```js
await page.setViewportSize({ width: 1280, height: 9000 });
await page.goto(`https://drive.google.com/drive/u/1/folders/${FOLDER}`);
await page.waitForTimeout(10000);
// then collect c-wiz div[data-id], keyed BY ID so a duplicate NAME is two rows
await page.setViewportSize({ width: 1280, height: 900 });   // put it back
```

That returned all 75 on the first pass.

**Key the map by `data-id`, not by name.** Counting names with multiplicity is
what catches Drive uploading one file twice; keying a Map by name would silently
collapse exactly the defect you are looking for.

**And treat a short harvest as a harvest bug until proven otherwise.** Before
reporting missing files, re-harvest by a different mechanism. Two scroll-based
attempts agreeing with each other proved nothing here — they shared the same
wrong assumption.

## Clicking inside the sharing iframe

`locator.click()` on the share dialog's buttons resolves the right element and
then times out: "element is not visible", for a button that is plainly on
screen. Use `page.mouse.click()` at the button's frame coordinates **plus the
iframe element's bounding box**, which is the method already documented for the
role dropdown. It applies to `Send` and `Send Invitation` too, not just the
dropdown.

Also note the share dialog opens reliably from the **keyboard shortcut**
(select the row, then `Alt+Meta+a`). Right-clicking the row gives a context menu
with *two* entries matching `Share`, and clicking the first one opens nothing.

---

## Ownership transfer is removed. Upload as the recipient instead. (2026-10-30)

The transfer route never delivered. A Drive ownership transfer is only ever an
*invitation* — ownership does not move until the recipient accepts — so three
consecutive projects were reported "invitation sent", which was true, and none
of them became hers. The folders stayed owned by the sending account.

**Create the folder while signed in as the recipient.** The creator is the
owner, so she owns it from the moment it exists and there is nothing to accept,
nothing to chase, and no "Pending owner" state to misread.

Run log — *Why Nobody Dresses Like Key*, 2026-10-30: 67 files (55 frames + 12
project files) into `1x_kbs6xqoicfm4rvtEw3vjYhsFuaz2vq`, created and uploaded as
`drive-owner@example.com` at `/u/3/`. 67 rows harvested, 67 distinct, zero
duplicates, diffed against an independent directory walk.

### Check what is already there before uploading anything

The same run was briefed that three earlier projects had never arrived. Listing
the parent **from her account** showed all three present, populated, and owned
by *her* — they had been re-uploaded by hand. Re-sending them on the strength of
the brief would have produced three duplicate folders.

The owner column is the thing to read, and it is per-row: folders she owns say
**me**, folders the sending account owns say the sender's name. A folder she can
*see* and a folder she *owns* look identical until you read that column.

### Two guards worth keeping in the create step

- **Re-read the account label on the folder page itself**, not just on the probe
  page — Google silently redirects between `/u/N/` indices.
- **Refuse to create a folder whose name already exists** in the parent. One
  line, and it is the difference between a no-op and a duplicate.

### The Drive path shape is not the Gemini one (2026-11-01)

`https://drive.google.com/u/3/drive/folders/<id>` returns a **404**. The account
index goes in the middle for Drive:

    https://drive.google.com/drive/u/3/folders/<id>

Gemini's is `https://gemini.google.com/u/3/app`. Discovering the index on Gemini
and reusing the number is correct; reusing the *URL shape* is not, and the 404
looks exactly like a folder that does not exist or an account that cannot see
it. Hitting `https://drive.google.com/` bare and reading where it redirects is
the reliable way to land in the right account.

Run log — *Why JENNIE Makes Everything Look Cool*, 2026-11-01: 66 files
(54 frames + 12 project files) into `1E5I3ik0eueO2A9mTJiJRiH5QZXjYLjEp`, created
and uploaded as `drive-owner@example.com`. Both create-step guards ran; the parent
held 40 folders and none collided. 66 rows harvested, 66 distinct names, 66
distinct ids, zero duplicates, diffed against an independent `find` walk.

## Run log — Why BTS Walked Away From the Grammys (2026-11-02)

90 files (79 frames + 11 project files) into `13OFJGfzoIRUltmHBI3SVsry_I3UlDJZE`,
created and uploaded as `drive-owner@example.com` at `/u/3`. 90 rows harvested at a
9000px viewport, 90 distinct ids, 90 distinct names, zero duplicates, diffed
against an independent `find(1)` walk. Owner column reads **me**.

**The parent already held the sibling video's folder**, `Kpop and Grammys`,
owned by *Jeff* — the pre-2026-10-29 transfer-era residue, sitting one row from
three folders owned by *her*. Two things follow:

- The collision guard passed on a name check and that was not the whole
  question. When a project is a **follow-up**, the new folder has to be
  distinguishable from the sibling's by a human scanning forty-two rows, not
  merely unequal to it as a string. `Why BTS Walked Away From the Grammys`
  against `Kpop and Grammys` is fine; something like `Kpop and Grammys 2` would
  have passed the same guard and been useless.
- That row is also the clearest available demonstration of the owner column
  doing its job: same list, same parent, one folder she owns and one she only
  sees, and they look identical until the column is read.

**Folder naming convention, stated since it has never been written down:** the
folder takes the **editor's draft title**, not the script's title. All
forty-one existing folders follow it, and it is the name the editor will look
for — this project's script is titled *BTS Walked Away From the Grammys. Not
Everyone Can.* and its folder is not.

## Run log — Seventeen Fans Paid to Decide Who Gets Seen (2026-11-08)

88 files (76 frames + 12 project files) into `1r21XmuNKw4gwTWiWMOxr2EjlyxiZiwpx`,
created and uploaded as `drive-owner@example.com` at `/u/3`. 88 rows harvested at a
1500x9000 viewport, 88 distinct names, 88 distinct ids, zero duplicates, diffed
against an independent `find(1)` walk. Owner column reads **me**. The parent held
43 folders; the collision guard found no match and nothing near one.

Indices this session (discovered, not assumed): `/u/0` account-a@example.com,
`/u/1` account-b@example.com, `/u/2` account-c@example.com, `/u/3` drive-owner@example.com.
`/u/2` is new to the list and is why probing beats carrying a mapping over.

**The folder name came from the manifest, not the draft, and that is a gap in
the convention.** The 2026-11-02 entry states the folder takes the *editor's
draft title*. This draft arrived **untitled** — it is unheaded prose — so there
was no draft title to take, and the folder uses the title written at stage 1.
The convention should read: the editor's draft title where there is one,
otherwise the stage-1 title, which is what the editor will see in the script
anyway.

**Strip the type suffix in a loop, not with one pass.** A single
`.replace(/…(Folder|Shared|…)$/)` leaves `Seventeen Fans Paid to Decide Who Gets
Seen Shared` — the suffix is two words and the regex only eats one. Repeat until
the string stops changing. This is the third time this file has recorded the
suffix growing; a loop is immune to it growing again.

## Run log — No One Has Replaced SHINee in 18 Years (2026-11-11)

104 files (93 frames + 11 project files) into `1831NAG_-qX3rzgYHu5-EW18s_EPBBZ0Z`,
created and uploaded as `drive-owner@example.com` at `/u/3`. 104 rows harvested,
104 distinct names, 104 distinct ids, zero duplicates, diffed against an
independent `find(1)` walk: **zero missing, zero extra**. Owner column reads
**me** on all 104 files and on the folder's own row in the parent.

Indices this session (discovered, not assumed): `/u/0` account-a@example.com,
`/u/2` account-c@example.com, `/u/3` drive-owner@example.com. `/u/4` redirects to
`/u/0`, so there are four accounts and probing one past the last is how you
learn that.

**The owner check had a control this time, and it is worth copying.** The same
screen shows `Kpop and Grammys` reading **Jeff** — pre-2026-10-29 transfer-era
residue — one column across from the new folder reading **me**. Reading a column
that says the right thing proves nothing on its own; reading it next to a row
that says the *wrong* thing proves the column is live.

### Three ways the harvest lied, all of them new

- **A bare `[data-id]` selector matches a script tag.** Drive's page carries
  `window.WIZ_global_data` on an element with a `data-id` attribute, and
  harvesting `[data-id]` dumped roughly a hundred kilobytes of Google config
  into the transcript as the "first row". Filter on the **shape of the id** —
  20–60 characters, `[A-Za-z0-9_-]` only — not on the attribute's presence.

- **The type-suffix strip loop is not enough, and this is the fourth time this
  file has recorded the suffix changing.** The loop exists because the suffix
  grew from `Folder` to `Shared folder`. Inside a folder the suffixes are
  `Image`, `Audio` and `Unknown`, and **no loop over the old word list can
  remove a word that is not in it** — a loop is immune to the suffix getting
  *longer*, not to a *new* suffix word. It reported 94 of 104 files missing
  while every one of them was present.

  **Anchor the name on a known extension instead**, which is immune to both:

  ```js
  const EXT = /^(.*?\.(?:png|mp3|md|txt|json))\b/i;
  const m = EXT.exec(el.getAttribute('data-tooltip').trim());
  ```

- **The owner column only exists in LIST layout.** Drive opened in grid layout,
  where a row carries its name and nothing else. Three successive attempts to
  read the owner returned `(none)` — which reads exactly like *a folder with no
  owner* rather than like *a column that is not being rendered*, and that is the
  dangerous part. Switch layout first, then read. The toggle's label is
  `List or Grid layout (⌥V then L)` and it is a two-button pair, so clicking the
  control toggles rather than selects; click the list icon's coordinates.

  **The column order differs between the parent and a folder.** In the parent a
  row is `Name | Owner | Modified`, so the owner is the second token. Inside a
  folder it is `Name | Shared | Owner | Modified`, so the owner is the **third**.
  Taking `[1]` in both places tallies 104 files as owned by "Shared".

### Naming: the collision guard needs a near-neighbour test, not just equality

This draft arrived **untitled**, so by the convention the folder takes the
stage-1 title, `No One Has Replaced SHINee`. The parent already holds **`SHINee
Never Replaced Jonghyun. There Was No Slot to Fill.`** — a different video,
about a member's place rather than the group's position. The exact-match guard
passed, and would have passed on a name a human could not tell apart at a
glance, which is what the 2026-11-02 entry warns about in the abstract.

So the guard now runs **two** tests: exact equality after normalisation, and a
near-neighbour scan for folders sharing the distinctive phrase. The folder
shipped as **`No One Has Replaced SHINee in 18 Years`**, the suffix taken from
the script's own closing line.

---

## Run log — The Father of K-pop Lost His Company. Now He's Back. (2026-11-18)

178 files (12 project + 166 frames) into `1fmeYguoBYU-f9EDXdkMre9CgAnpH2Iww`.
178 rows harvested, 178 distinct ids, zero duplicate names, diffed clean against
an independent `upload_list.py` walk.

### Uploaded as the sender, by the owner's explicit call

The standing rule since 2026-10-30 is to create the folder **as the Drive owner**, because
a transfer is only an invitation. That could not be done here: the Playwright
browser profile held exactly one account, `account-b@example.com`, and every `/u/N`
index redirected to `/u/0`. The account switcher confirmed it — one account, not
a stale index mapping.

The sign-in is a human step (automation.md: never drive a Google sign-in), so the
run stopped on that one point and the channel owner chose to upload as Jeff and
sort ownership himself. **The folder is owned by the sending account.** That is a
deliberate exception, not the rule changing.

### Check the account switcher, not just the `/u/N` probe

Probing `/u/0` … `/u/4` and finding they all land on the same account looks
identical to *the other accounts being signed out* and to *Google collapsing the
indices*. Opening the switcher distinguishes them in one click, and it is the
difference between "the index moved" (retry elsewhere) and "she is not signed in"
(a human has to act). Do it before concluding anything about an index.

### The create-step collision guard read a partial list

The guard harvested 39 rows at default viewport height where the earlier
tall-viewport pass had read 45. It happened not to matter — the full 45-row
listing had already cleared the name — but **a collision guard running against a
virtualized list can pass because the duplicate was never rendered.** Harvest
tall before the guard, as the verify step already does.

### Verify the mp3 by bytes, not only by name

A name in the listing does not prove the bytes arrived. Account storage read
`8.47 GB` before the upload and `8.53 GB` after, against a 67.5 MB local set; a
failed 23.9 MB narration would have landed near 44 MB and shown `8.51`. Cheap,
independent of the row list, and it catches the one file this doc already records
going missing once.

---

## Run log — The Doors K-Pop Groups Were Built to Walk Through (2026-11-26)

106 files (13 project, including both the raw and clean timed transcripts +
93 frames) into `1awzXjI9YDk7YmLm1pGNOfmgCh0yGRc1O`, created and uploaded as
`drive-owner@example.com` at `/u/2`. 107 rows harvested at a 1500x9000 viewport
in list layout (106 files + the parent breadcrumb row), 107 distinct ids,
106/106 matched against an independent `upload_list.py` walk, zero missing,
zero extra, zero duplicate names. Owner column read **me** on sample rows
(an image and the narration mp3). The mp3 also checked by byte size: 11.4 MB
local, 11.4 MB on Drive.

Indices this session (discovered, not assumed): `/u/0` account-a@example.com,
`/u/1` account-b@example.com, `/u/2` drive-owner@example.com — a new mapping, not the
`/u/3` seen in every prior log entry, confirming the standing warning that the
index is assigned by sign-in order and must be re-probed every session rather
than carried over.

Ran `bin/clean_transcript.py` before building the upload list, per the
standing rule — it found two respellings (`Shuga`→`Suga`, `Thad`→`THAAD`) and
both the raw and clean transcripts shipped.

---

## Run log — Why VIVIZ Had to Prove They Weren't Paid (2026-11-30)

79 files (13 project, both raw and clean timed transcripts + 66 frames) into
`1grgBn5XS9RVsqXCE-Wp-8myj_SNIBrmX`, created and uploaded as
`drive-owner@example.com` at `/u/2` — same mapping as the 2026-11-26 run, but
re-probed fresh rather than assumed, per the standing rule. Checked the
parent folder's 48 existing folder names for a collision before creating
this one; none. 79 rows harvested at a 1500x9000 viewport in list layout, 79
distinct ids, 79/79 matched against an independent `upload_list.py` walk,
zero missing, zero extra, zero duplicate names. Every sampled row read
**Owned by me**. The mp3 checked by byte size too: 9.46 MB (9,922,395 bytes)
local, 9.5 MB on Drive.

Ran `bin/clean_transcript.py` before building the upload list — it found
three respellings this time (`Shin-Bee`→`SinB`, `Taeminn`→`Taemin`, `I N B
one hundred`→`INB100`); both transcripts shipped.

---

## Run log — Why SHINee Is Your Favorite Idol's Favorite Idol (2026-12-02)

58 files (13 project, both raw and clean timed transcripts + 45 frames) into
`1pZ3trcsupV6cIZN4AyTa_s_OJ6yihYg4`, created and uploaded as
`drive-owner@example.com` at `/u/2` — same mapping as both prior runs, re-probed
fresh rather than assumed. Checked the parent folder's 49 existing folder
names for a collision first; none. 58 rows harvested at a 1500x9000 viewport
in list layout, 58 distinct ids, 58/58 matched against an independent
`upload_list.py` walk, zero missing, zero extra, zero duplicate names. Every
sampled row read **Owned by me**. The mp3 checked by byte size too: 6.35 MB
(6,661,059 bytes) local, 6.4 MB on Drive.

Ran `bin/clean_transcript.py` before building the upload list — it found one
respelling this time (`Taeminn`→`Taemin`, 7 occurrences); both transcripts
shipped.

---

## Run log — The Blueprint Every Girl Group Still Copies (2026-12-04)

44 files (13 project, both raw and clean timed transcripts + 31 frames) into
`1soL_nFgZNda5ngyFA_N--EHGhgmDJDAh`, created and uploaded as
`drive-owner@example.com` at `/u/2` — same mapping as every prior run, re-probed
fresh rather than assumed. Checked the parent folder's 50 existing folder
names for a collision first; none. Her Drive read **85% full (12.75 GB of 15
GB)** at upload time — checked deliberately before uploading, since a near-
full account is a new risk this doc hasn't logged before; this project's 44
files total only ~33 MB, comfortably within the ~2.25 GB headroom, but a
larger future project should check this number again rather than assume
there's room. 44 rows harvested at a 1500x9000 viewport in list layout, 44
distinct ids, 44/44 matched against an independent `upload_list.py` walk,
zero missing, zero extra, zero duplicate names. Every sampled row read
**Owned by me**. The mp3 checked by byte size too: 7.94 MB (8,327,462 bytes)
local, 7.9 MB on Drive.

Ran `bin/clean_transcript.py` before building the upload list — it found one
respelling this time (`So-won`→`SONE`, 1 occurrence); both transcripts
shipped.

This was also the first style-5 (dramatic oil painting) project's Drive
upload — no style-specific difference in the upload process itself, since
stage 5 only cares about the files on disk, not which style generated them.
