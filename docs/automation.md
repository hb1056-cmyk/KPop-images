# Automating stage 5 (Gemini via Playwright)

Notes on driving `gemini.google.com` to generate a full image set unattended. Roughly 45 seconds per frame, three tool calls per scene.

---

## Sign-in

**Do the Google sign-in by hand.** Google fingerprints automated browsers on the login flow; feeding a password into a Playwright-driven Chrome is a good way to trigger a "suspicious sign-in blocked" challenge, which on a Workspace account can mean a lockout mid-project. Manual login takes fifteen seconds and never fails.

Sessions expire between working days — expect to sign in again each session.

**This is about signing in, not about choosing an account.** Several accounts can be
signed in at once, and the `/u/N/` index in a Google URL selects between those live
sessions with no login flow at all, so switching by index is safe and should be done
directly rather than asked for. But the index is assigned by **sign-in order**, so
which number maps to which account changes between sessions and must be discovered,
never assumed or carried over — see
[drive-upload.md](drive-upload.md#accounts-discover-the-index-never-assume-it).

## The clipboard encoding trap — avoidable entirely

**Use Playwright's `fill` (the `browser_type` tool) instead of the clipboard and
this whole section becomes moot.** `fill` sets the value directly; the pasteboard
is never involved, so the `LC_CTYPE` mojibake below is structurally impossible
rather than something to remember to check. A 90-frame set was driven this way
with zero encoding incidents. The first-paste verification is still worth running
once per session as a cheap tripwire — it confirmed len 7130 / 10 em-dashes /
0 mojibake — but it is no longer guarding a live hazard.

The original clipboard route and its trap, kept because `pbcopy` is still the
fallback if `fill` ever stops working:

### The original trap

Prompts are ~5,000 characters, so they are pasted rather than typed: put the
text on the clipboard and send a real `Cmd+V`. Use
[bin/copy_prompt.py](../bin/copy_prompt.py) to do it, never a bare `pbcopy`.

`pbcopy` honours `LC_CTYPE`, and this machine's shell runs with `LC_CTYPE="C"`.
Under that locale pbcopy does not treat its input as UTF-8, and the browser
decodes the pasteboard as MacRoman: **every em-dash arrives as `‘Äî`**. The
style block alone carries nine of them, so all 89 prompts would have gone out
corrupted.

**The obvious test passes.** Piping back through `pbpaste` round-trips
perfectly -- it decodes with the same wrong locale pbcopy encoded with, so the
two errors cancel and the bytes look clean. This was caught only because the
mojibake was visible on screen.

Verify against the page, which is the only third party in the chain:

```js
() => { const d = document.querySelector("div[aria-label='Enter a prompt for Gemini']");
        const t = d.innerText;
        return { len: t.length, emdash: (t.match(/\u2014/g)||[]).length,
                 mojibake: (t.match(/\u2018\u00c4\u00ee/g)||[]).length }; }
```

`mojibake` must be 0 and `len` must match what `copy_prompt.py` printed. Check
it on the first paste of every session and after any new thread.

## The loop

Three calls per scene:

1. **Type the prompt.** Target `div[aria-label='Enter a prompt for Gemini']` with `submit: true`.
   Do *not* use `textarea, div[contenteditable='true']` — it matches both the editor and a hidden clipboard div, and Playwright's strict mode rejects it.

2. **Poll and extract in one call**, keyed on the expected cumulative image count `N`:

   ```js
   async () => {
     const N = <expected_count>;
     const big = () => Array.from(document.querySelectorAll('img'))
       .filter(i => i.naturalWidth > 200 && i.complete && i.currentSrc.startsWith('blob:'));
     for (let t = 0; t < 85; t++) {
       const im = big();
       if (im.length >= N) {
         const img = im[im.length - 1];
         const c = document.createElement('canvas');
         c.width = img.naturalWidth; c.height = img.naturalHeight;
         c.getContext('2d').drawImage(img, 0, 0);
         return { count: im.length, w: img.naturalWidth, h: img.naturalHeight,
                  b64: c.toDataURL('image/png').slice(22) };
       }
       await new Promise(r => setTimeout(r, 1000));
     }
     return { error: 'timeout', count: big().length };
   }
   ```

   Write the result to a file (`filename: "img.json"`) rather than returning it inline — the base64 payload is large. The file lands in the project root, not in `.playwright-mcp/`.

3. **Decode and save** to the target filename.

### Why canvas instead of fetch

`fetch()` on a Gemini blob URL throws `TypeError: Failed to fetch`. Drawing the `<img>` to a canvas and calling `toDataURL` is the way to get the bytes.

### Why filter to `blob:`

Gemini occasionally serves a generated image from `lh3.googleusercontent.com` instead of a blob URL. That image is unusable:

- `toDataURL` throws `SecurityError: Tainted canvases may not be exported`
- a credentialed in-page `fetch` is blocked by CORS
- reloading it with `crossOrigin='anonymous'` fails — no CORS headers
- `curl` on the URL returns 403 (needs the session cookie)

There is no recovery. **Regenerate the scene** — the next attempt normally comes back as a blob. Filtering the counter to blob URLs keeps the tainted image from being picked up or counted.

---

## Failure modes

### Silent stall (~1 in 15)

The prompt is accepted, no image is produced, no error appears. The only signal is the image count failing to advance. Distinguish it from slowness by reading the page:

```js
() => document.body.innerText.slice(-200)
```

A status line like *"Assessing the Composition"* means it is still working — keep polling. No status line and no image means it died: **resend the identical prompt.** The dead attempt produces no image, so the counter stays aligned.

### A stall can hold a live status line for six minutes

The documented advice is that a status line like *"Assessing the Composition"*
means it is still working, so keep polling. That is right, but there is no upper
bound implied and there should be: one frame sat on **"Constructing the Scene"**
through four consecutive 90-second polls — about six minutes — with the image
count never moving and the reply node empty.

Resending the identical prompt produced the frame in forty seconds. So the rule
is *keep polling while a status line is present*, **up to about three minutes**;
past that, treat it as a stall even with a live status line. The dead attempt
produced no image, so the counter stayed aligned exactly as with a silent stall.

### Public-figure refusal

```
There are a lot of people I can help with, but I can't depict some public figures.
Do you have anyone else in mind?
```

**Never put a real person's name in a prompt.** Not the idol, not the group, not
the host. A scene doc names its cast for the editor; the scenes themselves must
refer to people only by role label and jacket colour — "THE ONE WHO ANSWERS, one
figure in a deep crimson red jacket" — exactly as the earlier docs did with "THE
OFFICIAL LEADER" and "THE OTHER ONE".

The trap is that **it refuses inconsistently.** On the Minho set the names passed
eight frames in a row and then blocked the ninth, so a clean opening run proves
nothing. Grep the scene body for every real name before starting a set:

```bash
python3 -c "
import re; b=open('projects/<name>/03-scenes.md').read().split('## SCENES',1)[1]
for n in ['Minho','Onew','Key','SHINee']: print(n, len(re.findall(rf'\b{n}\b', b)))"
```

A refusal also **looks exactly like a stall** if you check the page the lazy way.
`document.body.innerText.slice(-160)` returns the page footer — the privacy
notice and a leftover status line — not the reply. Read the reply itself:

```js
() => Array.from(document.querySelectorAll('message-content')).slice(-1)[0].innerText.slice(0,300)
```

Six minutes were spent re-polling a "stall" that was a refusal sitting in plain
sight. A refusal produces no image, so like a stall it leaves the counter
aligned — but resending the identical prompt will simply be refused again.

### Daily quota

```
I can't create more images for you today, but I can still find images from the web.
```

A hard stop, and it looks exactly like a silent stall until you read the page text. Hit at ~99 images in one day on a Workspace Pro account. A separate personal account has its own quota and is a viable overflow — the style block travels fine without a Gem (see [prompting.md](prompting.md#portability)).

**Confirmed a fourth time 2026-09-12**, on a 98-frame set: the wall came down at
exactly 100 generated images again, and the message was the older wording —
*"I can't create more images for you today, but I can still find images from the
web."* Frames 94-98 plus one reroll ran on the personal account in a fresh
thread, style matching with no prompt adjustment. 98 frames cost **110 sends**
(eight rerolls, one stall, one quota-refused send).

**Confirmed a third time 2026-09-11**, on a 95-frame set: the wall came down at exactly 100 generated images on the Workspace account (frame 88 of 95, after eleven rerolls), and the personal account carried the last seven plus three more rerolls with the style matching and no prompt adjustment. The message wording varies - this time it was *"Sorry, I can't generate more images for you today, but come back tomorrow and we can make more."* Budget on the reroll rate, not the frame count: 95 frames cost 111 sends.

**Confirmed 2026-09-09: the limit is exactly 100 generated images**, and the
overflow works. Frames 1–86 ran on the Workspace account; the 101st send returned
the quota message; frames 87–90 were generated on the personal account at a
freshly discovered `/u/N/` index, in a new thread (so the counter restarts at 0),
and the output style matched the existing set with no prompt adjustment. Budget
for this: a 90-frame set with a normal reroll rate lands right at the ceiling.

### Thread contamination: the model locks onto a composition and repeats it

Distinct from counter drift, and worse, because the counter stays perfectly
aligned the whole time.

On the 65-frame Fit Test set, frame 37 (a row of figures plus the lead standing
apart) came back off-style: brown hair instead of the mandated flat black, pink
blush that FIG bans by name, and a generally more naturalistic rendering. An
identical resend produced the same drift. A third send with the scene reworded
produced it again. Then **frame 38 — a people-free scene of a document and three
musical notes — came back as another copy of frame 37's row of figures.**

That last part is the diagnostic. A prompt with no people in it returning a
picture full of people is not prompt weakness or model variance; the thread
itself has locked onto an attractor and is now conditioning on its own recent
output rather than on the prompt.

**The fix is a new thread, and nothing else works.** Frame 37 regenerated
perfectly on the first send in a fresh conversation, with the *original*
wording — proving the wording was never the problem and the three reroll sends
were wasted. Frames 38-65 then ran clean.

**Recognising it early is the whole saving.** Two tells, in order of how fast
they appear:

1. Two identical resends produce the same off-style result. Model variance
   would have moved something. Stop rerolling at two.
2. A prompt returns something that contradicts its own content — most sharply,
   a people-free scene coming back with figures in it.

Either tell means open a new thread rather than send again. **Remember the
counter resets to zero in the new thread** — `before` must be re-read from the
page, not carried over.

Cost when missed: four wasted generations against the 100/day quota, and two
frames that had to be deleted and redone.

### Counter drift

The count is per-thread. A new thread resets it to zero. Watch the URL in tool results; if it changes, reset `N`.

**The dangerous variant:** if extraction fails and you resend *the wrong scene's prompt*, you skip a scene silently and every later frame still saves correctly. This happened once and was caught only by the end-of-run gap check. If an extraction fails, re-read which scene you were on before resending.

**The worse variant: a stalled prompt that renders anyway, late.** A scene stalled,
was resent per the rule above, and *then the stalled attempt completed* — putting
an extra image in the thread. From that point every capture grabbed the previous
scene's picture. Thirteen files were wrong: correctly named, correct dimensions,
no gap in the sequence, no duplicate filenames. **The gap check cannot see this**,
because nothing is missing. It was caught only by opening a frame and looking at it.

Two consequences:

1. **Never poll on the scene number.** Poll on `(current thread image count + 1)`
   and take the last image. The thread count runs ahead of scenes saved whenever
   there is a late stall render or a reroll.
2. **A stall recovery invalidates the counter until you re-verify.** After any
   resend, check the thread count against scenes saved before trusting the next
   capture.

Independently, one frame came back holding a *stale* image with the counter
perfectly aligned — the "last blob image" was not the newest. So the ordering
assumption is not fully reliable even without a stall.

**The only check that works is reading every frame.** Not a sample. A correctly
named file containing the wrong picture is invisible to every automated check in
this pipeline. Read each frame as it is saved; it costs one tool call and it is
the sole defence against the failure mode most likely to reach the editor.

---

---

## Sending the prompt without retyping it

Three routes, in order of preference:

1. **`bin/copy_prompt.py` + a real `Cmd+V`.** One small shell call puts the prompt
   on the clipboard correctly encoded; a short *static* Playwright snippet pastes,
   verifies and submits. Because the snippet never changes, driving 111 sends costs
   almost nothing in transcript size. This is what a 95-frame set was run on.
2. **Playwright `fill` with the prompt inline.** Works, but the prompt is echoed
   back in the tool result every time, so a long set is enormously verbose.
3. **`pbcopy` by hand.** Don't - see the encoding trap above.

The paste snippet is worth keeping as a file because it doubles as a tripwire. It
aborts *before* pressing Enter if the pasted text is under 4,000 characters or
contains the mojibake sequence, so a clipboard failure can never reach the model:

```js
const chk = await page.evaluate(() => { /* len, emdash count, mojibake count */ });
if (chk.mojibake > 0 || chk.len < 4000) return { ABORT: true, chk };
await page.keyboard.press('Enter');
```

It also returns the image count *before* submitting, which is the number the next
poll must exceed - see counter drift above. Across 111 sends this reported
`mojibake: 0` every time and never aborted.

**Note on the snippet file's location.** `browser_run_code_unsafe` will only load
a file from inside the allowed roots (the repo and `.playwright-mcp/`), not from a
system temp directory, and the code has no filesystem access of its own - neither
`require('fs')` nor `await import('node:fs')` works. Keep the snippet in a
gitignored folder in the repo.

### The abort tripwire must not be a fixed character floor

`send.js` aborted any paste under **8,000 characters**. That number was tuned to
one project's prompts and is not a property of the pipeline: a fixed-grid project
whose people-free scenes are short produces prompts of ~6,600 characters, so the
floor would have refused to send a third of the set — failing safe, but failing.

Raising the floor per project is the wrong fix, because the number then has to be
re-tuned every time and a too-low floor silently stops guarding anything.

**Check the tail instead.** Every prompt in a project ends with the same clause
(here the NOWORDS sentence, "...and no numbers."), so:

```js
if (chk.mojibake > 0 || chk.len < 6000 || chk.tail !== 'and no numbers.') {
  return { ABORT: true, chk, before };
}
```

A truncated paste — the actual hazard the floor was standing in for — cannot pass
this at *any* length, and the check stays static across projects, which is what
keeps the snippet cheap to re-send (see below). Across 66 sends it reported
`mojibake: 0` every time and never aborted.

## Safety when overwriting

When regenerating a frame that already exists, **save the candidate to a scratch path, look at it, then move it into place.** A bad generation writing straight over the only copy is unrecoverable — particularly when regenerating on a different account where the style might not match.

---

## Cost and the API alternative

Browser automation is free under an existing Gemini subscription but slow, needs a manual login, and carries the stall and quota failure modes above.

The image API removes all of it: no login, no DOM polling, no stalls, parallel generation, and the style block moves into a version-controlled file instead of living inside a web UI. It is metered — on the order of a dollar or two per video at ~90 frames — and that is the trade.

### A long thread repeats itself and ignores corrections (2026-10-05)

On the Rosabel "Quietly Real" run, Gemini served **Flash-Lite** rather than the
usual image model, and the first frame came back **letterboxed** — a squarish
illustration padded with grey bars top and bottom instead of filling the 9:16
canvas.

Telling it not to did nothing. A prompt carrying an explicit, emphatic
full-bleed clause ("fills the entire canvas edge to edge, no bars, no inset
panel") produced a **byte-for-byte similar image, bars and all**. The thread was
repeating its previous output rather than generating against the new prompt.

**Starting a fresh thread fixed it on the first send, with weaker wording.**

So when output stops responding to corrections, the thread is the suspect, not
the prompt. Open a new one before rewriting. The cost is character continuity,
which a sufficiently specific character description recovers — the same project
re-established its lead from description alone across an account switch and a
thread change with no visible drift.

That run also stalled far more often than usual on Flash-Lite: three ~6-minute
stalls on "Creating your image" in ten frames, each cleared by a plain resend.
If stalls suddenly become frequent, check which model the reply is labelled
with — a silent downgrade is the likely cause.

### The letterbox check false-positives on flat backgrounds

The obvious automated test for letterboxing is "are the top and bottom rows of
pixels uniform". **On this style that test is close to useless**, because a frame
whose background is a flat colour field is uniform at *every* row, including the
middle. It reported letterboxing on four frames that were correctly full bleed.

Use it only on frames with a scene in the background, and check flat-field
frames by eye.

---

## A saved frame can hold a DIFFERENT scene's image (2026-10-25)

Known in the weaker form: "past ~12 sends a thread saves the wrong scene's
frame." This run showed it is not about thread length. **Eight of 72 frames came
back holding an earlier scene's image, and several were in batches of eight that
reported no failures at all.** Scene 24 arrived as scene 20's two sheets of
paper; scene 55 arrived as scene 51's row of figures.

**Root cause:** the driver took

```js
const turn = page.locator('model-response').last();
```

`.last()` can resolve to an **earlier** turn while the new one is still being
inserted, so the download button clicked belongs to a previous scene. Fix:
capture the turn count before sending and index the new turn explicitly.

```js
const before = await page.locator('model-response').count();
// ... send ...
await page.waitForFunction(c => document.querySelectorAll('model-response').length > c, before);
const turn = page.locator('model-response').nth(before);   // the NEW turn, not the last one
```

**A second, separate bug made this much worse.** One stalled send leaves the
composer wedged, and every later send in that batch then fails because the
"Send message" button never appears. Six dead scenes, one actual cause. The
driver now starts a fresh thread after **any** failure, and checks the page for
quota language before continuing rather than grinding through the rest of the
batch.

### Why nothing already in the pipeline caught it

Every wrong frame is still a *valid* frame: right style, right palette, right
object vocabulary. A contact sheet does not flag it, dimension and md5 checks do
not flag it, and the filename-versus-chunker check does not either, because the
filename was assigned from the loop variable and is correct — it is the *image*
that is wrong.

### The check that does catch it: bin/check_frames.py

Each scene's prompt already states which reserved colours it **requires** and
which cast colours it must not contain. So read that out of the prompt, test the
saved PNG for each colour, and compare:

- a **required** colour absent → the frame belongs to another scene
- a **cast** colour present that the scene never named → same conclusion, and
  this is the stronger signal of the two

It flagged 8 frames; all 8 were confirmed wrong by eye and regenerated clean.
Run it after every image set, before the contact sheets.

**One caveat worth more than the check itself.** The first run reported 23
mismatches, because MUTED GOLD ~(197,164,86) and WARM OCHRE ~(204,145,60) are
close enough that one predicate caught both. Separating them on `r-g` (gold is
yellower, small r−g; ochre is more orange) cut 23 raw flags to 11 real ones.

**A failing check is as likely to be wrong as the thing it is checking.**
Confirm a flagged frame by eye before regenerating it, and confirm a *clean*
result by perturbing something and watching the check fail.

---

## Delete each thread as soon as its frames are on disk (2026-10-28)

A 67-frame set opens roughly a dozen threads, and they pile up in the user's
Gemini sidebar alongside their real work. Clearing them by hand is tedious
enough that the user started doing it *mid-run*, which is also how we learned it
is harmless: the capture reads the open page, never the history, so a thread
deleted after its frames are saved costs nothing.

So the driver now cleans up after itself. Two rules make it safe:

1. **Confirm the bytes first.** Delete only after `/state` lists every frame the
   batch claims to have saved. If anything is missing the thread is kept, because
   the thread is the only remaining copy.
2. **Match the row by its href, never its title.** The sidebar is full of the
   user's own chats and Gemini titles threads from their content, so a title
   match is a live risk of deleting their work. The conversation id is in the
   page URL and in exactly one row:

```js
const cid = page.url().split('/app/')[1];
const row = page.locator(`[data-test-id="conversation"]:has(a[href*="/app/${cid}"])`);
if (await row.count() !== 1) return 'not-found';   // never guess
await row.hover();
await row.locator('button[aria-label^="More options"]').click();
await page.locator('button[data-test-id="delete-button"]').click();
await page.locator('mat-dialog-container').getByRole('button', { name: /^Delete$/ }).click();
```

There is a confirm dialog ("Delete chat?") with Cancel and Delete.

## The driver should serve itself from a local HTTP server

The Playwright sandbox has no `require`/`fs`, so it cannot read the prompt file
or write a PNG, but it does have `fetch`. A small server
([.gemini-run/server.py](../.gemini-run/server.py)) bridges the gap:
`GET /next?count=8` returns the next prompts **whose PNG does not yet exist**,
and `POST /img/<file>` writes the base64 image straight to disk.

Two properties fall out of this and both matter more than the plumbing:

- **The driver code is byte-identical on every batch.** Nothing is baked in, so
  re-sending it costs almost nothing in transcript size.
- **The run is crash-safe and resumable.** Each frame is written the moment it
  renders, and `/next` is computed from the directory, so a tool timeout, a
  wedged composer or a quota wall loses at most the frame in flight. Re-sending
  the same block picks up exactly where it stopped.

## A failed scene should not kill the batch

The earlier driver returned on the first failure, so one stubborn scene cost the
other seven. It now records the failure, opens a fresh thread (still the right
cure for a wedged composer and for thread lock-on) and continues with the
remaining items. The failed scene stays unsaved, so `/next` simply hands it back
on a later pass. Three scenes that failed twice each came back clean this way
without any prompt change.

## check_frames.py must report what it actually read

Run against a partially generated set it crashed on the first missing PNG.
Skipping missing frames is right, but the summary line still printed
`scenes checked: 67` on a 41-frame set — a clean verdict covering 26 files that
did not exist. It now prints `41 of 67` and lists what is not yet generated.

## The stale bridge server, and why the stems did not give it away (2026-10-31)

**The most expensive failure in this file.** Fifty-four frames were generated
from *a different project's prompts*, and every per-frame check passed, because
each one was a valid, correctly sized, uniquely hashed PNG in the right style.
It cost the account's whole daily image quota and left the real set unfinished.

What happened: the batch bridge from the **previous session** was still running
and still bound to port 8731, serving that project's 55 prompts. This session's
server was started backgrounded with its output going to a log, printed
`OSError: [Errno 48] Address already in use`, and died. Nothing read the log.
Every `/next` and `/img/` request went to the old server for the rest of the run.

**The tell that was missed, and why it was invisible.** The run opened with what
looked like a careful sanity check: `GET /next?count=2`, which returned
`['01_0-00', '02_0-10']`. That is exactly right — and it is exactly right for
*every project in this repo*, because **the fixed grid names every window
`NN_m-ss`**. The filenames are a function of the runtime, not of the content, so
they can never identify which project a server is serving. A check that cannot
fail is not a check.

It surfaced only at the end, when `/state` reported **55 saved against 54
prompts** and an extra stem, `55_9-00`, appeared — a scene number this project
does not have. Without that off-by-one the whole set would have gone to the
frame checker, which would have reported the cast as absent and been argued
with rather than believed.

**Confirm a wrong-project suspicion two ways before acting**, both cheap:

```bash
curl -s "http://127.0.0.1:8731/one?file=08_1-10" | grep -o 'CORAL RED\|DEEP MAGENTA'
```

and measure the saved pixels with the frame checker's own predicates. Here the
prompt came back naming the other project's cast colour, and the frame measured
11.2% coral red against 0.0% deep magenta. Two independent confirmations, one of
the input and one of the output.

**The two fixes, both negative-tested.**

- **`/whoami`**, returning the prompts path, the count and a sha256 of the
  concatenated prompt texts. **The driver asserts that sha before it sends
  anything** and aborts the whole batch on a mismatch. The prompt *set* is the
  identity; the filenames are not.
- **The server refuses to start when the port is busy**, loudly, with exit
  code 3 and a message naming the likely cause. Do not background a bridge
  server and assume it came up — read the log, or call `/whoami`, before the
  first send.

**Probe for a LISTENER by connecting, not by binding.** The first version of the
guard bound a probe socket, which is *stricter* than `HTTPServer` — that sets
`allow_reuse_address`, a bare socket does not — so it reported a fatal conflict
on the `TIME_WAIT` socket left by the server that had just been killed, and
refused to start on a port that was in fact free. `connect_ex(...) == 0` tests
the thing actually meant: is something answering?

## Three driver bugs from the same run

- **The composer must be cleared before every send, and the clear asserted.**
  After a failed send the prompt stays in the box, and `keyboard.insertText()`
  **appends** to it. One early failure made the following sends carry 20k, 31k,
  41k and finally 69k characters — the whole backlog, every time. The symptom in
  the log is a paste-length tripwire whose numbers climb monotonically up the
  batch; the cause is always the send before the first one that tripped.

- **Wait for the IMAGE, not for the turn node.** `model-response` count rises as
  soon as the reply *starts* — while it still reads "Creating your image" — which
  is minutes before a picture exists. A fixed sleep after the turn appears
  reports "no image" on frames that were rendering perfectly well. Poll inside
  the turn for a `blob:` image with `naturalWidth > 200` until a deadline.

- **The page cannot fetch `127.0.0.1` at all.** Chrome's Private Network Access
  blocks an `https://` origin from reaching a local address, and
  `page.evaluate(() => fetch('http://127.0.0.1:...'))` fails with a bare
  `TypeError: Failed to fetch` that looks like a dead server. CORS headers do
  not help. Use **`page.request`**, which runs in Node rather than in the page
  and is not subject to PNA.

## Two operational notes

- **`bin/save_frame_from.py` REMOVES the source when it promotes a frame**, so
  `.gemini-run/raw/` empties as soon as a batch is promoted and the bridge's
  `/next` cheerfully re-offers work that is already finished. The server now
  takes the project's `images/` directory as a second argument and treats a
  frame as done if it is in **either** place.
- **Run ONE batch of eight per tool call.** Two or three batches run past the
  MCP idle timeout (~35-45 minutes), which aborts the tool call. The browser
  work carries on and the frames do land, so the abort is survivable — ask the
  bridge for `/state` rather than assuming the batch was lost — but the result
  log is gone and with it every error message the batch produced.

## Serve the driver to itself (2026-11-02)

`browser_run_code_unsafe` echoes its code back into the transcript on **every**
call — inline or loaded from a file, it makes no difference. A 140-line driver
run eleven times over a 79-frame set is eleven copies of the driver in the
transcript, which is the cost the "static snippet" advice above was meant to
avoid and does not.

Give the bridge a `/driver` endpoint that serves the driver file, and run a
six-line shim:

```js
async (page) => {
  const src = await (await page.request.get('http://127.0.0.1:8731/driver')).text();
  return await eval(src)(page);
}
```

One copy instead of eleven, and the driver can still be edited between batches
without re-pasting it.

## Run log — Why BTS Walked Away From the Grammys (2026-11-02)

79 frames plus six regenerations, **85 images on one account in one session
with no quota wall at all**. docs/fixed-grid-mode.md says to assume a mid-run
account switch above about sixty frames; that was right to plan for and did not
happen. The ceiling is not a constant — plan for the switch, do not expect it.

Eleven threads, fresh every eight sends, turn-scoped selector, **zero
mis-assigned frames**. Five sends returned no image: one mid-reply stall
("Generating a visual representation"), two "Sorry, something went wrong", one
"I encountered an error", one "I'm having a hard time fulfilling your request".
All five cleared on a fresh thread with no prompt change, so none was content.
The two that read as refusals are worth noting precisely because they were not:
the escalating-language tell in this file means content only when the **same
scene** fails again in a **clean** thread.

One thread was legitimately kept because frames were missing from it, and so
survived the run. It was deleted at the end after its **content** — not its
title — identified it as the pipeline's: the sidebar also held four of the
account owner's own chats, and a title match is never grounds to delete
anything.

## Thread cleanup is where the 429 comes from (2026-11-08)

`docs/fixed-grid-mode.md` records the `google.com/sorry` interstitial arriving
after a long generation run. This run got it somewhere else entirely: during
**thread cleanup**, after twenty-one consecutive page loads with **no prompts
sent at all**. Navigation is what the rate limit counts.

Two practical consequences:

- **A 429 invalidates every result after it, not just the current step.** The
  cleanup loop was opening each thread and checking its text for the prompt
  preamble before deleting it. Once the interstitial starts being served, that
  check reads the 429 page, finds no marker, and reports **"not a pipeline
  thread, keep"** - a safe-looking answer that is simply the wrong page. A
  verification loop that navigates needs to assert it is on the expected origin
  before it trusts what it read.
- **The sidebar row is not mounted on a direct thread URL.** Deleting by
  navigating to `/app/<id>` and then looking for
  `[data-test-id="conversation"]` finds nothing, which is what made the loop
  navigate twice per thread and hit the limit twice as fast. Verify content in
  one pass, then delete from a single `/app` load without navigating between
  rows.

### And the content check itself was wrong (2026-11-08)

The loop above verifies a thread by searching its text for the prompt preamble
before deleting it. Searching `document.body.innerText` **reported the account
owner's own chats as pipeline threads.**

The sidebar lists every conversation title, and one of this run's threads was
titled *"Output ONLY the drawing itself, filling the entire 16:9 frame…"* —
Gemini names a chat after its first prompt, and the first prompt *starts with
the marker*. So the marker was present on every page in the account, and the
check could only ever return true. It would have deleted two of the user's
chats.

Scope the search to the conversation:

```js
const turns = Array.from(document.querySelectorAll('user-query, model-response'));
const convo = turns.map(t => t.innerText).join('\n');
return convo.includes(MARKER);
```

Scoped, the same ids split correctly — the personal chats read KEEP, the
pipeline ones PIPELINE. Two further guards worth keeping, because this is a
destructive and irreversible step: carry an explicit **KEEP list** and refuse
any id on it whatever the content check says, and **list what remains**
afterwards rather than trusting the per-row results.

Final state of that run: 19 threads deleted on the main account leaving the
owner's 2, and 12 on the overflow account leaving the owner's 31.

## The text-only reply is transient more often than it is content (2026-11-11)

Across 108 generations in the `shinee-reference-problem` run, **six sends came
back with a reply node and no image** — the failure this file records as
"a text-only 'success' reply". The escalation it prescribes (one resend, then a
fresh thread) cleared **every one of them on the first fresh thread**, with no
rewrite and no account switch.

Worth stating plainly, because the entries above are all drawn from the cases
that *were* content and that bias the file: at roughly **six per hundred**, a
text-only reply is ordinary service noise. It only becomes a content signal when
the **same scene** does it twice in two clean threads. One occurrence is not
evidence about the prompt.

The same run had **no quota stop at all** on one account, which has not happened
since the ceiling was first recorded.

## Delete threads from the sidebar, not by navigating to each one (2026-11-11)

Thread cleanup after the `shinee-reference-problem` run tripped the **HTTP 429
interstitial at `google.com/sorry`** on its very first delete, because the
verification pass immediately before it had loaded eighteen thread pages in a
row. This file already records that the 429 arrives from **navigation**, not
from generation; the fix is to stop navigating.

**Every row is in the sidebar on every page**, so the whole delete loop can run
without a single `page.goto`:

```js
const row = page.locator(`[data-test-id="conversation"]:has(a[href*="/app/${id}"])`);
await row.hover();
await row.locator('button[aria-label^="More options"]').click();
await page.locator('button[data-test-id="delete-button"]').click();
await page.locator('mat-dialog-container').getByRole('button', {name:/^Delete$/}).click();
```

Seventeen threads deleted in one pass, zero navigations, no 429. The earlier
attempt — one `goto` per thread — was blocked on thread one.

**The verification pass still has to navigate**, since the content check must
read each conversation's own turns. So: verify all of them, then wait, then
delete from the sidebar. Budget the navigations for the verification and spend
none on the deletion.

**The origin assertion is what made this safe.** The 429 page still looks like a
page to a content check, and the delete loop's first act was to assert
`https://gemini.google.com/` and abort. It fired, nothing was touched, and the
only cost was the wait.

**The cooldown is longer than it looks.** Eight minutes was not enough; the
limit cleared somewhere past half an hour.

**A blank page is not a clean account.** Probing `/u/1` afterwards returned zero
conversations — which reads as "nothing to clean" — while the account label was
also absent and `document.body.innerText` was 427 characters.

**Cause, confirmed by the account owner: the password had been changed, so that
account was signed out.** A signed-out Gemini index renders as a blank app shell
at the same URL rather than redirecting to a sign-in page, so it is
indistinguishable from a signed-in account with an empty history *unless you
check the account label*. That is the whole check: if the label does not
resolve, the zero means nothing. Treat it as "could not read" and say so, never
as "clean".

This also means an account can silently drop out of the overflow rotation
between sessions. `docs/drive-upload.md` already says to probe the `/u/N`
mapping every session rather than carrying it over; the same applies on Gemini,
and a missing label is the tell that an index needs signing in by hand before
the run rather than during it.

---

## The daily image cap is a hard wall, and it arrives mid-set

On 2026-11-18 a 166-frame set stopped at **96 frames** when the account hit
Gemini's daily image-generation limit. The tell is unambiguous and costs nothing
to check: the thread title becomes **"Image Generation Limit Reached"** (also
seen as "Generation Limit Exceeded" and "Generation Limit Reached"), and the
driver reports `sent: 8` with nothing saved.

Three things worth knowing.

**It does not look like a failure from the driver's side.** The sends go
through, the composer accepts them, and the batch simply returns no images. A
loop running several batches per call will burn its whole timeout producing
nothing — the run that hit this spent 1800 seconds and saved zero frames before
the state endpoint showed the total had not moved. **Check `/state` between
calls, not just the driver's return value.**

**Work out the per-set budget before starting.** Ninety-six frames was the cap
reached in one sitting here. A set materially larger than that will not finish
on one account in one day, and that is a scheduling fact to know at stage 3
rather than discover at frame 97.

**This is what the overflow account is for, and it has to be signed in
BEFORE the run.** The `/u/1` account was still signed out from a password change
(see above), so there was no overflow to fall back on. A signed-out Gemini
account renders as a blank app shell rather than a sign-in page, so the only way
to know is to probe the account label at the *start* of a run. Probe both
accounts before generating, not when the first one runs out.

### Resuming

Nothing is lost. The bridge's `/next` returns only what is still missing, and it
treats a frame as done if it is in `raw/` **or** already promoted into the
project's `images/`, so a resumed run picks up exactly where it stopped:

```bash
python3 .gemini-run/server.py .gemini-run/prompts-<set>.json projects/<name>/images &
curl -s http://127.0.0.1:8731/whoami     # assert the sha before generating
```

Stop the server when a run pauses rather than leaving it listening. The `/whoami`
assertion exists because a stale bridge once served the wrong project's prompts
for fifty-four frames, and a server left running overnight is exactly how that
happens again.

### One batch per tool call — a timeout does not stop the loop

When the MCP tool call running the driver aborts on its idle timeout, **only the
client call ends. The script carries on running in the browser.**

On 2026-11-18 two three-batch and two-batch calls timed out on the overflow
account. Both loops kept going: they kept opening threads and kept spending
image quota long after the tool had reported failure, which is part of why that
account hit its limit so fast. From the transcript it looked like nothing was
happening at all. The account owner spotted threads still appearing and asked
why something was still generating.

**Run one batch per call.** A single batch returns in a few minutes, well inside
the timeout, so there is never a loop left to orphan. Driving several batches
from one call saves a few tool calls and costs the ability to stop.

If a multi-batch call does time out, treat it as still running:

1. **Stop the bridge.** The driver asserts `/whoami` and fetches `/next` before
   every batch, so a dead bridge ends the orphan at the next batch boundary.
2. **Confirm it has stopped** before doing anything else: count the sidebar
   threads twice across a thirty-second gap and check the composer is empty. A
   static count and an empty composer together mean it is done.
3. **Then diff the thread list against a baseline** captured before the run, and
   delete only what the run created.

That last point is why the baseline is captured at all. On a shared or
secondary account the sidebar is full of the owner's own chats, and "delete the
pipeline's threads" is only a safe instruction if you can say exactly which
ones those are.

### Pin the model, and assert it every send

Gemini's mode picker defaults to **Hydrogen Thinking**, and nothing in the
driver used to touch it. On 2026-11-18 a 166-frame set was found to have been
generated across **three different models**: Pro 3.1 on one account, "Gemini
Auto" on a second and Hydrogen Thinking on a third, purely according to whatever
each account's picker happened to be set to.

**It is visible.** The Auto frames came back softer and rounder with a larger
head and a lighter outline, and next to the Pro frames in sequence they read as
a different hand. One of them drew the two trouser legs in different colours.

**Hydrogen is also mechanically worse for this.** It returned a text reply
instead of an image on 3 of 8 sends, twice over, against roughly 1 in 8 on Pro —
and a text reply is what makes the driver's image scan pick up the *previous*
turn's picture. It did exactly that once, saving scene 119's image under scene
126's filename. Only `save_frame_from.py`'s md5 dedup caught it, because the two
files were byte-identical. Had the model redrawn it even slightly differently,
the duplicate would have passed every check in the pipeline — `check_frames.py`
compares colour fingerprints, and both scenes draw the same cast.

The driver now treats the model exactly like the prompt-set sha:

- `ensureModel()` selects "3.1 Pro" after each `newThread()` and **aborts the
  batch** if it cannot.
- The model is re-read **before every individual send**, so a silent revert
  mid-batch cannot mix models inside one thread, which is the hardest version of
  this to spot afterwards.
- The model is reported in the batch's return value, so the transcript records
  what each frame was generated under. It cannot be recovered from the PNGs.

Check the picker when adding any new account. It is per-account, and a fresh
account will not be on the model you want.

---

## Google retired the 3.x models (2026-11-22)

The standing instruction since 2026-11-18 was to pin generation to **3.1 Pro**
and abort rather than generate on anything else. That pin can no longer be
honoured: the mode picker does not offer 3.1 Pro at all. On this date it offers
exactly three models, on every account checked:

| Picker row | Model |
|---|---|
| Everyday help | 4 Hydrogen |
| Complex problems | 4 Hydrogen Thinking |
| Deeper analysis | 4 Neon *(New)* |

**Do not match the word "Pro" on the page.** The only remaining "Pro" is the
account's *subscription tier*, rendered in the account chip as
`ACCOUNT @example.com / Work / Pro`. A selector looking for "Pro" will find it,
select nothing, and report success.

### 4 Neon cannot generate images

Probed on three frames of newjeans-optional-floor. All three came back with
text and no picture:

> "I cannot generate or output images directly. To create this illustration,
> you can paste your prompt into an image generation tool (such as Imagen,
> Midjourney, or DALL-E) that supports 16:9 aspect ratios."

Neon is a reasoning tier, not an image model. It is the *closest slot* to where
3.1 Pro sat, which is exactly why it was probed first and exactly why the probe
mattered: picking it by position would have produced ninety text replies.

So the only models that can draw are **4 Hydrogen** and **4 Hydrogen Thinking**
— and Hydrogen is the model whose output the channel owner rejected on
2026-11-18 as "softer, rounder", with mismatched trouser legs. There is no
longer an option that is both image-capable and previously approved, so the
model choice is now a decision for the owner rather than a pin to enforce.

`.pwsend/drive.js` is parameterised accordingly: `__MODEL_LABEL` is what the
picker button reports, `__MODEL_OPTION` is the menu row to click, `__U` is the
account index and `__BATCH` the batch size. It still aborts rather than
generating on a model it did not select.

### What actually changed: image generation is a TOOL now, not something the chat model does

Researched 2026-11-22 after three frames came back wrong in a way no colour
check would catch.

**The model change.** Google retired the 3.x line in a quiet rollout around
2026-11-18. Gemini 4 Neon replaced 3.1 Pro — the developer upgrade table now
points `gemini-3.1-pro-preview` at `gemini-4-neon`. The app picker offers
4 Hydrogen, 4 Hydrogen Thinking and 4 Neon, and nothing else.

**The important part.** Those are TEXT models. Images are produced by the
**Nano Banana** family (Nano Banana 2 / 2.1 in the app, Nano Banana Pro =
`gemini-3-pro-image`), reached through an explicit tool:

    "Upload & tools" (the + beside the composer)  ->  "Create image"

`Create image` is a `menuitemcheckbox` — a TOGGLE that stays on. Turning it on
switches the composer to a "Create images" surface. The mode picker still shows
the text model, because it is still selecting the text model.

That is why **4 Neon answered in words**: "I cannot generate or output images
directly." It is a reasoning model and the image tool was off. It was never a
quota problem or a refusal.

**And why the Hydrogen frames were subtly wrong.** With the tool OFF, Hydrogen
still auto-routes an obviously-image-shaped request, but it does not hand the
prompt to the image model verbatim — it produces its own idea of the picture.
Three frames generated this way, from three DIFFERENT specs, came back as the
SAME drawing: an upright sheet carrying seven charcoal bars in a 2-2-2-1 group.

| frame | asked for | got |
|---|---|---|
| beat 1 | 7 bars, 3 empty positions | 7 bars, 3 gaps — correct |
| beat 3 | 6 bars, 3 empty, **and five GRASS GREEN figures** | 7 bars, **no figures at all** |
| beat 4 | **5** bars, arrow from the LOWEST bar | 7 bars, arrow from the second-lowest |

The house style survives — flat, wobbly outlines, correct ground colours, no
text — which is exactly what makes this dangerous. `check_frames.py` samples
colour, so a frame that drops an entire cast while keeping the palette passes.
Beat 3 losing its five performers is the whole subject of that beat.

**So: never rely on auto-routing.** Toggle `Create image` on and assert it is
on, the same way the model is asserted. An auto-routed frame is the chat model
paraphrasing a prompt, and a paraphrase of a 9,000-character prompt loses the
constraints that took the whole generator to express.

### The working sequence, verified in the UI (2026-11-22)

Found by the channel owner by hand, then read back out of the live thread.

**A fresh thread refuses the first image request.** The reply is:

> "I cannot generate images directly as I do not have an image generation tool
> available in this environment. However, here is an SVG code representation…"

It then offers SVG, which is why the thread gets auto-titled *"SVG Code for
Storybook Illustration"*. That title in the sidebar is the tell.

**The thread has to be PRIMED, and priming is a resubmit, not a new send.**

1. New thread. `Upload & tools` (+) → tick **Create image**.
2. Set **Aspect ratio → 16:9** and **Format → Image**. Neither has a default.
3. Paste the prompt and send. Expect the refusal above.
4. On that user turn click **Edit** (`button[aria-label="Edit"]` inside
   `user-query`), append a single space, and click **Update**.
5. An image appears, 1024x572 — exactly the house frame size.
6. **Every later send in that same thread then works normally.** Verified on
   the live thread: turns 1, 2 and 3 each returned one 1024x572 image, and only
   turn 0 needed the edit-and-update.

So the cost is one wasted send per thread, not per frame.

### Selectors that actually hold

| what | selector |
|---|---|
| tools menu | `button[aria-label="Upload & tools"]` |
| the tool | `[role="menuitemcheckbox"]` whose text is `Create image`, read `aria-checked` |
| ratio, once set | `button[aria-label="Aspect ratio, 16:9"]` |
| format, once set | `button[aria-label="Format, Image"]` |
| ratio/format options | `[role="menuitemradio"][aria-label="16:9"]`, `…[aria-label="Image"]` |
| edit a sent prompt | `user-query button[aria-label="Edit"]` |

**Never match these by text.** Three separate failures on this one day:

- `hasText: /^16:9$/` matched nothing, because the row's `textContent` is
  `" 16:9 "` with padding while its `innerText` is `"16:9"`. Playwright's
  `hasText` regex tests `textContent`, so an anchored pattern silently finds
  zero rows and the control is never set.
- `hasText: 'Image'` matched the **"Images" tool chip** instead of the Format
  control, so "verifying" the format clicked the chip and switched the image
  tool back OFF.
- `Cancel` could not be clicked by a text locator for the same whitespace
  reason; it had to be found by walking the DOM and trimming `innerText`.

Match on `aria-label`, or walk the DOM and compare trimmed `innerText`.

### One frame per tool call

An interrupted tool call does not stop the browser-side loop — see
`mcp-timeout-does-not-stop-the-browser`. A batch of eight is eight sends an
interrupt cannot reach, and on this run an orphaned loop populated the
composer while the owner was using the browser by hand. One frame per call
caps the damage at one in-flight image.
