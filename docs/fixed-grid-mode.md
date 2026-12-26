# Fixed-grid mode (alternate stage 4)

An alternate way to produce the scene doc. **The default remains cut-point
mode**; this is additive and either mode can be chosen per project.

| | cut-point mode (default) | fixed-grid mode |
|---|---|---|
| Scene boundaries | where the narration turns | every `STEP` seconds |
| Scene count (~12 min) | ~95–100 | ~72 at 10s |
| Each scene shows | the specific thing being said | the gist of that window |
| Branded intro/sign-off | skipped — the editor's own | **slotted anyway** |
| Frame N starts at | look it up | `N × STEP` seconds |

Recorded in `manifest.json` as `"scene_mode": "fixed-grid"` (absent or
`"cut-point"` means the default). Without that field a later reader cannot tell
a 72-scene grid from a 72-cut-point doc, and would draw the wrong conclusion
about why the scenes look loose.

## Why

To cut editing time. On the grid the editor never matches a frame to a moment:
frame 12 goes at 1:50 because it is frame 12. The trade is that a frame can
open mid-sentence and sit under a thought it only partly covers.

## How

    bin/chunk_10s.py projects/<slug>/02-alignment.json --json projects/<slug>/03-chunks.json

One scene body per window, from the words in that window, reusing the
project's `gen/clauses.py` unchanged — same style block, same reserved cast
colours, same audit. Only the *choice* of what each scene depicts changes.

Filename stems come from the chunker (`01_0-00`, `02_0-10`, …) and are
mechanical, so stage 5 and 6 need no changes at all.

## Rules that still bind

- **Reserved colours.** A cast colour appears exactly once, on its one named
  figure. The looser scene descriptions make clashes *more* likely, not less,
  because a window mentioning several people invites drawing several people.
  Run the colour-clash audit before generating a single frame.
- **No real names in prompts.** Unchanged, and the grid does not soften it.
- **Every window gets a frame, including under the intro and sign-off.** This
  is the one place fixed-grid mode deliberately contradicts the standing
  no-b-roll-for-branded-segments rule: a grid with holes in it stops being
  addressable by arithmetic, which is the only thing it is for. The editor
  discards those frames instead of the scene doc omitting them.

## Picking the window

`--step` is a knob, not a constant. 10s is the first thing to try. Shorter
grids cost more frames for less benefit; longer ones start showing a frame
under narration that has moved on.

## What three graded runs have shown

The two questions this section used to leave open are answered.

- **Quota. Do not plan around 100/day.** That number held for three runs and
  then did not: on 2026-09-29 an account stopped generating after **28 frames**
  in a single session, with "I can create more images as soon as your limit
  resets." The ceiling is not a documented constant and is not stable, so a set
  larger than about 60 frames should assume a mid-run account switch rather than
  treat one as an exception. Keep the overflow account signed in before starting.

  **An account can also stop without saying so.** On 2026-09-30 `/u/0/` went
  from working normally to returning *no reply node at all* — prompt accepted,
  nothing rendered, no status line, no quota message — after a run of code-shaped
  replies. That is indistinguishable from a silent stall on a single frame, so
  tell them apart by count: **one dead send is a stall and should be resent; two
  in a row on a thread that has just produced code is a dead account.** Switch
  rather than keep resending. The second account then ran 69 sends without
  trouble.
- **Size.** 64-65 frames is the observed size for a ~10-11 minute script; a
  13:24 script produced **81** and a 13:02 script **78**. Frames scale straight
  off runtime, so the script length decides the quota exposure.
- **Windows that straddle a topic change.** They read as *general*, not as
  wrong. The failure that was feared — a frame that contradicts the narration
  under it — has not appeared in three runs. What does happen is that a frame
  arrives a beat early or holds a beat late, which is exactly the trade the
  mode was chosen for.

One thing worth doing deliberately: because the grid decides the cut points,
the *bookend* has to be chosen by hand. Frames 1 and 64 here are the same
picture ten minutes apart, which a cut-point doc would have produced naturally
and a grid will not unless you write it that way.

## The two failures that cost sends

Neither is a content refusal, and neither is fixed by resending.

- **The thread starts writing code instead of drawing.** Twice in the 81-frame
  run the reply came back as a `image_generation_tool:generate_image` call
  rendered as JSON, and later as raw `<svg>` source with `feTurbulence` filters —
  Gemini answering the prompt as a *specification to implement* rather than an
  image to make. Resending into the same thread reproduced it. **Starting a fresh
  thread cleared it immediately, both times.** Treat a code-shaped reply as
  thread contamination and open a new thread on the first occurrence, not the
  second.

  **A fresh thread does not always clear it, and when it doesn't the prompt is
  the cause.** On 2026-09-30 one scene came back as SVG in *two different
  threads*, and a third variant — "I cannot generate images, I am a text-based
  AI" — appeared in between. The scene was a still-life of two abstract objects
  with **an arrow pointing from one to the other**: a description that reads as a
  specification for a vector diagram rather than a picture of anything. Six sends
  went on it. The fix was to rewrite the scene, not to keep re-opening threads.

  So the rule has two steps, in order: **new thread once**; if the *same scene*
  comes back as code in a clean thread, stop resending and **rewrite the scene as
  a concrete composition** — objects standing in a place, touching or resting on
  each other — instead of boxes joined by arrows. Arrows are not banned; several
  frames in the same set drew them correctly. The failure is an arrow *carrying
  the whole meaning* of a frame that has nothing else in it.
- **"Sorry, something went wrong."** Transient. A plain resend into the same
  thread worked.
- **The thread answers with a DIFFERENT scene's image, rendered correctly.**
  Not a refusal, not code — a clean, well-formed illustration that matches an
  *earlier* scene in the same doc rather than the one just sent. On
  2026-10-02, scene 59 (a two-bar chart) came back as scene 57's exact
  composition (a stage platform with a record sleeve) — twice, including after
  a same-thread resend, which is what proved it was drift rather than a
  one-off. The title Gemini gives the conversation is a fast tell: it kept
  reading "Cracked Red Sheet Illustration" / a stage-platform title instead of
  anything chart-shaped. A fresh thread produced the correct chart on the
  first send. **This is a new failure mode, distinct from the code-shaped
  reply above** — the output is a valid image, just the wrong one — so the
  only way to catch it is reading every frame against its own scene text
  rather than only checking that *an* image arrived. Likelier on two scenes
  that sit near each other in the doc and share surface vocabulary (both were
  "a plain scene with no people, one object, on a flat background").
- **A repeated bookend frame is not guaranteed to repeat the layout, even when
  the prompt text is byte-identical.** The closing half of the no-slot-to-fill
  puzzle bookend (frame 71, which must match frame 1) needed four attempts: a
  2x4 grid of eight pieces twice in one thread, then four pieces fully joined
  with no gap in a fresh thread, before the fourth attempt finally matched
  frame 1's single row of four pieces plus a gap. The generator's
  text-identity assertion on the two scene bodies was never the problem — it
  passed throughout — because it only proves the *prompt* is identical, not
  that two independent generations render the same picture. **Read a
  bookend's second occurrence by eye every time**, the same as any other
  frame; do not let a passing text-identity check stand in for a visual
  check.

Tell these apart from a quota stop by the reply text, which `polldl.tpl.js`
already returns on a failed poll. A quota stop names the limit; contamination
returns code; a transient error names itself. An *empty* reply means the
generation is still in flight — poll again before doing anything else.

- **The poll's image count includes the account avatar, so `N` must be
  `scene_number + 1`, not `scene_number`.** On 2026-10-05 baking `N` equal to
  the scene number caused `polldl.tpl.js`'s count check (`naturalWidth > 200 &&
  complete`, with no `blob:` restriction) to count the signed-in account's
  avatar thumbnail as one of the "images," so the loop reported `ready` one
  generation early. The first frame survived only because the script's
  separate "no download button" guard caught it before anything was clicked.
  The second frame did not: the avatar inflated the count to the target
  before the real second image had rendered, and the script clicked the only
  download button that existed — the first frame's — producing a byte-identical
  duplicate that `save_frame.py`'s md5 check caught and refused to save. Fixed
  by baking `N = scene_number + 1` from then on. `save_frame.py`'s duplicate
  check is what makes this a caught-and-retried failure rather than a silently
  wrong frame; treat a "stale download" error from it as this failure mode
  first, before assuming anything else went wrong.

- **A text-only "success" reply that correctly describes the scene but attaches
  no image at all.** On 2026-10-07, scene 22 (`onew-longest-way-back`) got back
  *"An illustration of three figures standing on a low platform has been
  generated... Here is the drawing:"* — describing the PREVIOUS scene (21), not
  the one just sent, with no image attached. A same-thread resend produced a
  second text-only reply, this time correctly describing scene 22's own content
  (*"torn and whole charcoal graphite grey paper sheets..."*) — closer to right,
  still no image. Both replies read as genuine success messages; neither is a
  refusal, code, or a quota notice, and the real `<img>` count (checked directly
  via `naturalWidth`, not just download-button count) stayed flat at the
  pre-send total both times. A fresh thread produced the correct image on the
  first send. **Treat a text-only reply with no accompanying `<img>` the same
  as a code-shaped reply**: one resend in-thread as a diagnostic, and if that
  also comes back without an image, switch threads rather than resend again —
  don't trust the reply text's own claim of success.
- **The account avatar does not always inflate the poll count.** The
  scene+1 avatar-offset fix from 2026-10-05 was necessary in that session but
  was not reproducible in a later one: baking `N = scene_number` (no +1) matched
  the real image count exactly for 20+ consecutive sends. Verify the offset
  empirically per session — grab a real `naturalWidth`/size breakdown
  (`1024x572` vs `64x64` etc.) rather than assuming last session's constant
  still holds — instead of carrying a fixed `+1` forward by default.

- **A scene can fail identically across completely fresh threads, which means
  the content itself is unsafe-adjacent, not the thread.** On 2026-10-07, scene
  39 (`onew-longest-way-back` — a torn/healing-themed video) was a single large
  isolated torn document on a plain background. It failed across **four separate
  fresh threads** with escalating refusal language ("Sorry, something went
  wrong" → "I'm having a hard time fulfilling your request" → a page titled
  "Illustration Generation Failure"), while a control send of an unrelated,
  previously-successful scene succeeded immediately in one of those same
  threads — proving the account and service were fine throughout. The content
  was innocuous on its face (a simple torn-paper motif used without incident
  elsewhere in the same project), but a large, solitary, torn object with
  nothing else in the frame reads as distress imagery once enough visual
  weight sits on it alone, and the classifier caught that even though no human
  reviewing the prompt text would. **The tell is the pattern, not any one
  reply**: when a fresh thread fails on the *same* scene a second time, stop
  opening more threads and rewrite the scene before trying a third. If you
  want to confirm it's content and not account health first, send one
  known-good scene's prompt in the same fresh thread as a control — a quick,
  cheap way to rule out a service-wide problem before spending more sends on
  rewrites.
- **The remedy is deliberately changing the visual idea, not just the words.**
  The first rewrite (dropping an adjacent question-mark symbol, keeping the
  torn document alone and "drawn large") still failed twice more. What worked
  was replacing the torn-document motif entirely with a different concrete
  object already in use elsewhere in the project (a door standing ajar) that
  carried the same narrative beat ("uncertain, not fully decided") without any
  destruction imagery. Softening the same motif's phrasing is not a safe
  substitute for picking a different motif.

- **The isolated-paper trigger is not limited to torn paper.** Later in the
  same `onew-longest-way-back` run, scene 56 — a single *whole, intact* `DOC`
  sheet, alone, large, centred — failed **five times** across five fresh
  threads and two background-colour changes, with failure modes ranging from
  generic errors to an outright "I am a text-based AI and cannot generate or
  display images" refusal. The exact same prompt text (same object, same
  "drawn large and upright" phrasing) had rendered without issue earlier in
  this same run, at scene 6, on a different background colour — which is what
  makes this worth recording as its own case: **a prompt that worked once is
  not proven safe**, and repeated failure on an unchanged prompt outweighs one
  earlier success. Changing only the background colour did not help. What
  worked was abandoning the isolated-single-sheet composition entirely — not
  pairing it with another object this time, but swapping the document for an
  institution-building-plus-speech-bubble composition that had already
  succeeded elsewhere in the same project. **The generalised lesson: any
  single sheet of "paper" standing alone as the entire subject of a frame is a
  risk, independent of whether it's torn, and independent of background
  colour** — budget for a pivot to a different motif, not just a cosmetic
  tweak, when a paper-alone scene fails twice.

- **An inherited object can be unrenderable, and the symptom looks like a bad
  thread.** On 2026-10-17 (`exo-cbx-two-verdicts`) scene 2 failed six times
  across two threads with the escalating language this file already describes
  ("I encountered an error" → "I'm having a hard time fulfilling your request").
  It was neither the thread nor the account. Every failing scene contained
  `exo-blueprint-problem`'s inherited `CONTRACT` clause — *a sheet of SAND BEIGE
  paper carrying a row of ruled lines standing in for text and a squiggle
  standing in for a signature* — and every succeeding scene did not. Twenty
  scenes, 30% of the video, used it, and **not one of them had ever
  succeeded**, which is the tell worth looking for: not "this scene fails" but
  "every scene sharing this object fails and no scene without it does."
  The diagnosis is cheap and should be run before any rewriting: send a
  known-good scene's prompt in the same fresh thread as a control. Here the
  control succeeded immediately after the suspect scene failed in that same
  thread, which rules out account and thread in one send.

  Worth noting *why*, because it generalises the isolated-paper rule rather
  than just adding a case to it: the house preamble says "no document layout,
  no explanatory paragraphs", and that object asks for a sheet covered in lines
  standing in for text. The scene is instructing the model to draw the thing
  the preamble forbids. **A paper object that carries simulated text is a
  standing risk even when it shares the frame with something else** — the
  earlier entries in this file were all about paper drawn *alone*, and that is
  not the boundary.

  The fix was the documented one — change the visual idea, not the words. The
  ruled lines and the signature went away entirely in favour of a plain blank
  card, modelled on a shape that had already rendered without trouble in
  another project. The three scenes that had failed most then succeeded first
  time and the remaining fifty-six ran at an eight-for-eight rate. **Keep the
  original constant defined and assert it is used in no scene**, so the
  byte-identical comparison against the sibling still proves it was replaced
  rather than quietly edited.

- **Deterministic download filenames collide across projects.** Saving frames
  as `.playwright-mcp/Gemini-Generated-Image-<scene>.jpeg` is race-free, which
  is why the previous run adopted it — but the files are not cleaned up, and
  the NEXT project numbers its scenes the same way. On 2026-10-17 a batch drain
  globbed `Gemini-Generated-Image-[0-9]*.jpeg` and wrote five leftover
  `taemin-left-without-leaving` frames into `exo-cbx-two-verdicts` as scenes
  10, 20, 30, 40 and 50. Nothing in the per-frame checks could see it: each
  file was a valid, correctly-sized, unique PNG. **Prefix the download name
  per project**, and make the end-of-stage audit MD5-diff the finished set
  against every other project's images, which is the only check that would
  have caught it.

- **Clicking the newest download button the instant the count rises re-saves
  the PREVIOUS frame.** The count increments before the new button is wired up,
  so `querySelectorAll(...)[last].click()` lands on the previous image. It
  produced a byte-identical copy of frame 6 under frame 8's name. A 4-second
  settle plus an explicit index fixed it. Related: `waitForEvent('download')`
  can time out and the file still lands afterwards, so the event is not proof
  either way — reconcile from disk, and wrap each frame in its own try/catch so
  one failure does not abort a whole batch.

## What the jonghyun-reply-songs run added (2026-10-19)

Six findings. The first two each cost a full regeneration of the set.

- **BATCHING SEVERAL SCENES INTO ONE THREAD SILENTLY MIS-ASSIGNS FRAMES.** This
  is the most expensive failure recorded in this file, because every per-frame
  check passes. Sending N scenes into one conversation and taking
  `querySelectorAll('button[aria-label*="Download"]')[count-1]` after each one
  works for roughly the first dozen and then quietly stops: once a thread grows
  long Gemini **virtualizes the conversation**, older turns unmount, and the
  download-button list stops growing monotonically. `count-1` then indexes into
  a shifting window and lands on an image from several sends earlier.

  In this run about twenty of seventy-seven frames held a *neighbouring scene's
  picture*. Each file was a valid, correctly-sized, uniquely-hashed PNG in the
  right style, so the size check, the gap check, the MD5 duplicate check and
  the cross-project contamination check all passed. Frames 17, 18, 19 and 20
  were four different renders of scene 16's composition, which is why the
  hashes differed and nothing caught it.

  **The only check that finds this is reading every frame against its own scene
  text.** Build contact sheets (PIL, 16 per sheet) and read them; it costs a
  handful of image reads instead of seventy-seven.

  **THE FIX IS TO SCOPE THE BUTTON TO THE LAST TURN, NOT TO ABANDON LONG
  THREADS.** The root cause is the *global index*, not the thread length:

      const last = page.locator('model-response').last();
      await last.locator('button[aria-label*="Download"]').first().click();

  Wait for `model-response` count to exceed its pre-send value, then take the
  download button **inside that last turn**. The newest turn is always mounted,
  so virtualization of older turns cannot move it, and the assertion becomes
  "the last turn has exactly one download button" — which is true regardless of
  how long the thread is. Verified on a seven-scene single-thread batch: all
  seven correct and distinct.

  One-fresh-thread-per-scene also works and was used for part of this run, but
  **do not reach for it by default**. It costs a page load per frame, it trips
  Google's 429 interstitial much sooner, and it leaves the account owner with
  one chat per frame to delete by hand — 77 of them here, which is a real cost
  that does not show up anywhere in the pipeline. Prefer long threads with a
  turn-scoped selector.

- **DOM INJECTION INTO THE COMPOSER DOES NOT SEND.** Building a text node and
  dispatching `InputEvent('input')` on `div.ql-editor` puts visible text in the
  box and leaves the editor's own model empty, so Enter submits nothing: the
  composer clears, no turn is created, and the poll waits out its whole budget
  against a conversation that does not exist. Two full prompt sends were lost
  to this before the tell was spotted — **no "Send message" button ever
  appears**, because that button is bound to the model, not the DOM. `innerHTML`
  is not available either; the page sets a TrustedHTML policy.

  Use `page.keyboard.insertText(prompt)` after clicking the box, then click
  `button[aria-label="Send message"]`. Checking that the send button exists
  before clicking is a free assertion that the text really landed.

- **AN INHERITED OBJECT THAT SHIPPED EIGHTY FRAMES CAN STOP RENDERING.** This
  file already says "a prompt that worked once is not proven safe"; this is the
  strongest case of it so far. `projects/jonghyun-blue-night` drew a plain white
  folded sheet with no writing on it throughout its eighty frames in August
  2026. Seven weeks later the same object cannot be generated at all. Every
  scene containing it failed and every scene without it rendered first time
  (scenes 13 and 15 at 25s and 15s; scenes 1, 5 and 62 erroring or never
  posting), and a minimal control — "one plain orange circle" — rendered in 15s
  in the same session, so the account and service were healthy throughout.

  The sibling's **byte-exact** `cast.json` wording was then tried on the theory
  that this project's heavier phrasing was at fault. It failed too. So the
  motif is dead, not the wording, and the documented remedy applies: change the
  visual idea. A blank sheet whose description is mostly a list of what is NOT
  on it became a **closed envelope** — same meaning, no blank surface — and
  rendered in ten seconds on the first send.

  Generalising the existing paper rules: **a sheet of paper is a risk whether it
  is torn, intact, alone, accompanied, carrying simulated text, or carrying
  nothing at all.** Prefer an envelope, a card or a closed book over a sheet.

- **AN OBJECT THAT CAN APPEAR MORE THAN ONCE PER FRAME MUST CARRY ITS OWN
  COLOUR.** The first envelope clause named no colour. In single-envelope
  frames the model chose white and all was well; in the frame drawing three of
  them it made one red, one blue and one ochre — red and blue being the lamp's
  and the host's reserved colours. An unpinned object gets varied to look
  decorative as soon as there are several of it. Name the colour in the
  constant, and prefer one that is **not on the free list** (white here) so it
  can never collide with a background.

- **THE NAMED FIGURE'S TROUSERS ARE THE DOMINANT RESERVED-COLOUR FAILURE.** Of
  five colour violations in sixty-one verified frames, every single one was
  trousers, and four were on a *named* figure wearing a second reserved colour
  below the waist — the host in teal (the other singer's colour) twice, in
  charcoal (the company's colour) once, and a crowd row carrying both teal and
  coral. The jacket colour was correct every time. `RES()` already warned that
  "trousers are the usual place this slips" and that was not enough; the clause
  now re-states the closed free list *at* the trouser instruction and says in
  as many words that a named figure in a coloured jacket has pale neutral
  trousers every single time.

- **QUOTA, AND THEN A NETWORK-LEVEL BLOCK.** The workspace account stopped at
  roughly a hundred images with "I can't create more images for you today";
  the overflow account stopped after about sixty more with "I can create more
  images as soon as your limit resets". A plain control prompt fails on a
  capped account, which is the cheap way to tell a quota stop from a content
  problem. `/u/2` and `/u/3` simply redirect to `/u/0` — there is no third
  account unless one is signed in deliberately.

  After the second cap, continued navigation earned an **HTTP 429 interstitial
  at `google.com/sorry`** — "unusual traffic from your computer network" — which
  is a rate limit on the whole session, not the image quota. **Stop sending
  when this appears.** One fresh thread per scene means a page load per frame,
  which makes this much easier to hit than the old batching did; pace the run
  or expect to finish it after a reset.

## The batching rule, corrected (2026-10-20)

Yesterday's entry concluded that scoping the download click to the last
`model-response` turn fixed the mis-assignment and that long threads were safe
again. **That was half right, and shipping on it cost sixteen frames.**

What the `jonghyun-permission-songs` run showed, with the turn-scoped selector
in place throughout:

- sends **1-14** in a thread: correct;
- sends **15 onward**: mis-assigned, in clusters — frames 21, 22 and 23 were
  three different renders of scene 20's composition, 26, 27 and 28 three of
  scene 25's;
- a **fresh thread** for sends 51-62: correct again;
- the sixteen bad frames, regenerated in fresh threads of eight: all correct.

So thread length is the variable, not the selector. The turn-scoped selector is
still right and should be kept — it is what made the first fourteen reliable —
but it is not sufficient on its own. The likely reason the gate fails is that
`document.querySelectorAll('model-response').length` is **not monotonic** once
the conversation virtualizes: older turns unmount, the count can fall as well
as rise, and a `count > countBefore` test can therefore fire on a re-render
rather than on a genuinely new turn, leaving `.last()` pointing at a stale
mounted node.

**THE RULE: a fresh thread every 8-12 sends, with the turn-scoped selector.**
Eight is what this run used for the repairs and it was clean. That is five or
six chats for a 62-frame video instead of sixty-two, which is the point — the
account owner deletes these by hand afterwards, and one chat per frame is a
real cost that nothing in the pipeline otherwise accounts for.

**And read every frame against its own scene text, every time.** This is now
the third consecutive run where that check was the only thing that found a
defect. The mechanical audit passed cleanly here too: 62/62, no gaps, every
stem matched, all 1024x572, all hashes distinct, nothing shared with another
project — and sixteen frames were still wrong. Contact sheets of sixteen
labelled thumbnails make it about five image reads per video.

## Two gaps the key-second-stage run closed (2026-10-22)

The fresh-thread-every-8-12 rule from 2026-10-20 held: **zero mis-assigned
frames in 60**, across six threads. These are different holes.

- **A SCENE WITH NO FIGURES HAS NO RESERVED-COLOUR GUARD AT ALL.** This is a
  structural hole that has been open since the generator was written and
  nothing had found it. `RES()` is emitted for scenes naming a cast member and
  `NOCAST()` for scenes with unnamed figures — but a scene described as having
  "no people in it at all" gets **neither**, so nothing in its prompt reserves
  anything.

  It surfaced because an unpinned object took the lead's colour: the garment
  came back **coral red**, the soloist's reserved colour, in exactly the three
  frames that had no figure in them, and in none of the frames that did. With
  a person present the model dressed the person in coral red and left the
  object neutral; with nobody present it put the reserved colour on the only
  thing available.

  The fix is a third clause, `NOOBJ()`, emitted for every no-figure scene,
  saying the reserved colours apply to the **objects** in that frame. The audit
  now requires it in every such scene, exactly as it requires RES or NOCAST in
  the others.

  **Generalised: an unpinned object will take a reserved colour whenever
  nothing else in the frame is using it.** This is the second time — the
  envelope did the same on 2026-10-19 when three shared a frame. Name the
  colour of every object that can appear without a figure, and prefer a colour
  that is **not on the free list** so it cannot collide with a background.

- **A DOWNLOAD EVENT IS NOT PROOF AN IMAGE ARRIVED.** When a thread produces a
  code-shaped reply, the reply still offers a download — of a
  `gemini-code-<timestamp>.json` file — and `page.waitForEvent('download')`
  fires on it exactly as it would for a picture. Four frames were recorded as
  successes this run while holding JSON, and only `sips` refusing to convert
  them revealed it downstream.

  Check the filename before saving:

  ```js
  const fn = dl.suggestedFilename();
  if (!/\.(jpe?g|png)$/i.test(fn)) { /* code-shaped reply, not an image */ }
  ```

  With that guard the same failure reports itself immediately and by name,
  which is what let the account switch below be diagnosed in one batch rather
  than three.

- **Code contamination can be ACCOUNT-level, not thread-level.** This file
  already says to open a fresh thread on the first code-shaped reply. Here a
  fresh thread cleared it for **two sends** and then it returned, and a second
  fresh thread did the same. Switching from `/u/0` to `/u/1` cleared it
  completely and the remaining 22 frames ran with one ordinary stall. So the
  escalation is: **new thread once; if code returns within a few sends of a
  clean thread, switch account rather than opening a third thread.**

## What the jennie-borrowed-cool run added (2026-11-01)

- **A monotonic device can be built from SCALE as well as from position.** This
  project's spine is which of two objects is taller: a slab for the fashion
  house and a figure for the subject, flipping exactly once. It audits the same
  way the previous project's hand-on-the-hook did — walk the frames, refuse a
  state that goes back, pin the flip to the window where the script dates it —
  and it renders unmistakably, which the contact sheets confirm at a glance.

  **The cost of a scale device is that its frames must be austere.** Both height
  clauses say "the larger of the TWO objects in this drawing", so any third
  object makes the prompt contradict itself, and the audit has to reject one. A
  spine of eighteen one-figure-one-object frames then risks the drift this file
  warns about, so they get **six fixed layouts**, each used once before any
  repeats, with no two slab frames adjacent — recorded by the scene builder
  rather than recovered from the prose, because the figure and the object are
  both clause constants and subtract to the same skeleton.

- **Mechanise the repeat-subject diff.** It has always been a stage-1 habit, and
  habits are not checks. This generator re-runs it on every build, grepping
  every other project's script and generator for the subject terms, with the
  known passing mentions listed explicitly so a third hit stops the build.
  It costs nothing and it is the rule that has cost most when missed.

- **A frame checker that does not know an object cannot check it.** `check_frames.py`
  requires a reserved colour only for objects named in `CHARCOAL_OBJECTS`, so
  this project's emblems — a ring and a loop — would have had the company
  colour unchecked in every frame that drew one alone. Extend that list with
  each project's objects, and **assert from the generator that the checker has a
  predicate for every cast colour**, which this project now does. That assertion
  is the one that would have caught the previous project's missing coral
  predicate at build time instead of after a whole set.

## What the bts-not-everyone-can run added (2026-11-02)

A 79-scene grid off a 13:07 script — the largest fixed-grid set so far — on a
subject this channel had **already shipped a video about**.

- **A SEQUEL NEEDS MECHANICAL SEPARATION FROM ITS SIBLING, NOT A PROMISE.**
  `scripts/04-grammy-bts.txt` covers the same news story. Deciding this one is
  a legitimate follow-up is a judgement, and judgements do not survive a
  rewrite, so the generator enforces both halves of the separation on every
  build: it greps `01-script.txt` for the **sibling's argument terms** and
  refuses to build on a hit, and it bans the sibling's **visual vocabulary** —
  that prompt doc leans on standalone doors ten times, plus shelves, boxes,
  trophies and a pile — from the authored prose. A tripwire also asserts the
  sibling's files still exist, so a future reader cannot fail to notice them.

  The device was then chosen under that constraint rather than in spite of it,
  which is the part worth copying: two trays and a disc, because every obvious
  container was already the other video's.

- **A DEVICE CAN ENCODE A RULE RATHER THAN A DIRECTION.** The previous two
  projects' spines were monotonic — a hand that moves once, a height that flips
  once — and audited by walking the frames and refusing a state that goes back.
  This script's spine is not a direction, it is a *constraint*: one track may be
  entered in one performance category. So the invariant is "one disc is never in
  two trays", and the audit enforces the constraint plus two orderings — nothing
  is placed in a tray before the window where the narration states the rule, and
  the two-disc state appears only in the section about the acts who entered.
  A constraint audits as well as a direction does, and suits an argument that
  is about a rule rather than about a change.

- **DO NOT COPY THE PREVIOUS PROJECT'S DRIFT RULE WITHOUT ASKING WHAT IT WAS
  FOR.** `jennie-borrowed-cool` refused two device frames in a row because its
  device was one figure and one object and eighteen such frames would have
  blurred together. Here the rule section **needs** consecutive device frames:
  the clearest statement of "one song, one slot" is the same trays twice with
  the disc moved, and scenes 27 and 28 are exactly that. The rule became "all
  nine layouts get used, and no two consecutive device frames share **both**
  layout and state", which serves the same purpose and does not forbid the best
  frame in the set.

- **A SMALL PINNED PROP NEEDS ITS OWN FRAME-CHECK THRESHOLDS.** `HI` and `LO`
  in `check_frames.py` are tuned to a figure **wearing** a colour. A single
  small disc measured 0.56–1.16% of the frame on the thirteen frames where it
  is plainly present, i.e. **under** the 1.2% "present" bar, so every correct
  frame came back `faint` and the colour carried no signal at all. The frames
  that genuinely lacked it measured 0.02% — a gap of more than an order of
  magnitude — so the prop got its own pair of thresholds taken from that gap.
  Any project whose cast colour lives on a prop rather than a jacket needs this.

- **AND THE PREDICATE ITSELF WAS WRONG, IN THE WAY THAT FILE KEEPS REDISCOVERING.**
  The gold predicate had no lower bound on `r-g`, so it matched **grass green**:
  with `g` above `r`, `(r-g)<48` is trivially true. It reported 11.6%
  "unexpected gold" on a frame whose only colour is two green jackets. That is
  the third time two colours have been confused because the predicate did not
  name what separates them (scarlet/coral, gold/ochre, now gold/green). When a
  project introduces a cast colour, **check it against every other predicate**,
  not just that a predicate exists.

- **A MEASURED BACKGROUND RULE BEAT AN EYEBALLED ONE.** One device frame put a
  pale gold disc on `warm taupe` and the checker read it as absent — correctly,
  at 0.02%, while the disc is plainly visible to a person. Measuring every
  device frame's modal luminance showed **warm taupe is the only free colour
  that renders as a mid-tone** (141–178 against 194–242 for the other five), so
  the device is now barred from it and the audit enforces that. Four other
  device frames on warm taupe would have passed; they were regenerated anyway,
  because **a rule the shipped frames do not obey is not a rule**.

- **DECLARE-AND-CROSS-CHECK WHEN A FACT IS NEEDED BEFORE IT CAN BE DERIVED.**
  The background function needs to know which scenes are device frames, but it
  runs as an *argument* to `addtray()`, so `LAYOUT` is still empty. The set is
  therefore declared by hand — and the generator asserts the declaration equals
  the frames `addtray` actually built, naming both differences. A hand-declared
  constant is fine as long as something refuses to build when it drifts.

## What the seventeen-paid-for-gaze run added (2026-11-08)

A 76-scene grid off a 12:37 script, on a subject that is new to the channel but
a **mechanism** that is not: `projects/dating-silence-dividend` already spends a
third of its runtime on protest trucks at HYBE, reserves `CORAL RED` for the
truck and draws the LED panel alone with rows of black lines standing in for
text.

- **A SIBLING CAN SHARE THE OBJECT RATHER THAN THE SUBJECT, AND THAT NEEDS A
  DIFFERENT SEPARATION.** The previous sequel (`bts-not-everyone-can`) banned
  the sibling's visual vocabulary outright, because nothing in that script
  needed a door. Here the shared object is the *subject of the video* - a video
  about protest trucks has to draw a truck - so banning the word would have been
  absurd and banning nothing would have made two videos look identical. The
  separation went on the two things that are the sibling's property rather than
  the story's: **the colour** (coral is barred everywhere) and **the
  composition** (the panel-drawn-alone frame). The second is enforced by
  asserting the word *panel* appears in no scene's AUTHORED prose, so the panel
  can only reach a frame through a truck constant. When a sibling owns an object
  you cannot avoid, separate on how it is drawn, not on whether it appears.

- **AN "X BELONGS ONLY TO Y" CLAUSE NAMES Y, AND A FRAME WITH NO Y DRAWS ONE.**
  This is the exact mirror of the trap this repo already documents, and it had
  been latent in every project with an accent colour. `NOOBJ()` told every
  people-free frame that the accent "belongs only to the large flat circle on
  the ground", in order to keep the accent off everything else. In a scene with
  **no circle in it**, that sentence was the only mention of a circle in the
  whole prompt, and two frames - the bookend and the sign-off, both people-free,
  both with a wide empty ground - drew a large ochre circle nothing had asked
  for, at 20.3% and 22.2% of frame.

  Same root as the audit version: **a clause cannot mention a thing neutrally.**
  There, naming a colour in order to forbid it made a scan fire on the clause;
  here, naming an object in order to reserve its colour makes the model draw it.

  The fix is a per-frame positive denial - `NOOBJ(circle=False)` says in as many
  words that there is no such shape and nothing in the drawing is that colour -
  with an audit that every people-free frame carries exactly one of the two
  variants. **Scope it to people-free frames, and scope it by measurement.** All
  49 non-device frames carrying `RES()` or `NOCAST()` measured 0.00-0.95% of the
  accent colour, i.e. no circle at all, which matches the rule this file already
  has: an unpinned object takes a reserved colour when *nothing else in the
  frame is using it*. With figures present there is something else.

- **"LIES FLAT RATHER THAN STANDING UPRIGHT" IS NOT AN INSTRUCTION A FLAT
  DRAWING CAN FOLLOW.** The device's invariant said the circle "always lies flat
  on the ground rather than standing upright, never tilted on its edge". That is
  a statement about **orientation**, and a flat storybook drawing has no
  orientation to read it against. Twenty-three of twenty-five device frames drew
  a correct wide ellipse - because something else in the frame (a crowd, a
  building, a row of bars) gave the ground a direction - and two drew a **perfect
  circle standing behind the figures like a disc on a wall**. Both failed that
  way twice, which is this file's own signal to stop resending.

  The fix was to state **proportions**, which a drawing can actually be checked
  against: *a wide flat ellipse, at least twice as wide as it is tall, its lower
  edge passing in front of the feet of anybody standing in it.* All twenty-five
  rendered correctly afterwards. Generalise: when a device has an orientation,
  specify its shape, not its attitude.

- **TWO NAMED FIGURES SIDE BY SIDE GET DRAWN AS A COUPLE.** Every frame that put
  the two cast figures **apart** rendered them correctly - coloured jacket, pale
  neutral trousers, the same short black hair on both. Every frame that put them
  **shoulder to shoulder** tended to come back with one of them in a chin-length
  bob and **both** in full-length outfits matching their jacket colours. `RES()`
  forbids both in as many words and it was not enough, because the composition
  is doing the arguing.

  **`check_frames.py` cannot catch this at all**, and that is the part worth
  keeping: the colour is *expected* in those frames, and the checker measures
  whether a colour is **present**, not which **garment** carries it. The pair
  clause now denies the couple reading itself. A rule that depends on where
  figures stand has to live in the clause that puts them there.

- **A `CLASH` ENTRY ADDED ON REASONING CONCEALED A REAL DEFECT WITHIN THE HOUR.**
  `SAND BEIGE` and `WARM TAUPE` were added to the accent colour's clash family
  on the plausible ground that a warm ground leaks matching pixels at
  anti-aliased edges. It was never measured. The first set it ran against proved
  it wrong twice over: frames that draw the circle measure **19.4-82.8%** of
  frame and frames that do not measure **0.00-0.95%**, so there was no leak to
  defend against - and the taupe entry **suppressed the report** on one of the
  two stray-circle frames while the identical defect on a cream ground was
  caught. Reverted. A `CLASH` entry stops a colour being checked across a whole
  family of backgrounds, so it needs the same measured gap any threshold does.

- **NEWER IS NOT AUTOMATICALLY BETTER; PICK PER FRAME FROM WHAT IS ALREADY ON
  DISK.** The pass that fixed the couple styling introduced a stray ring outline
  on one frame and a **floating disembodied head** on another, while fixing four
  others. With both accounts capped there was no third roll available - but the
  previous render of each was still sitting in the superseded directory, and for
  those two it was cleaner on every axis. Keeping superseded frames until the
  set ships costs nothing and bought two frames here.

- **BOTH ACCOUNTS CAN CAP IN ONE SESSION.** The main account stopped at about 95
  generations and the overflow at about 55, which left two frames holding their
  pre-fix renders. Four prompt revisions over one set is what did it: each one
  only regenerates the frames whose prompts changed, but they add up, and the
  arithmetic is worth doing before the third revision rather than after it.

- **The 429 interstitial arrives from NAVIGATION, not from generation.** It
  appeared during **thread cleanup** - twenty-one page loads in a row with no
  prompts sent at all - and the pages it returns still look like threads to a
  content check, so a verification loop will happily report them as "no marker,
  keep". Treat a 429 as invalidating every result after it, not just stopping
  the run.

## What the shinee-reference-problem run added (2026-11-11)

A 93-scene grid off a 15:30 script — the largest fixed-grid set so far — on the
channel's **most-produced subject**, where the thesis was new and a third of the
evidence was not.

- **A FRAME CHECKER'S PREDICATE CAN GO STALE AS THE MODEL CHANGES, AND IT FAILS
  QUIET.** `check_frames.py`'s `DEEP INDIGO` predicate (`b>85`, `b-r>30`) was
  tuned to a lighter indigo than the model now draws. This voice renders it
  around (48,48,72) to (72,48,96) — a dark blue-purple whose blue channel sits
  **at or below** the old floor. Six frames that plainly contain the jacket
  measured **0.00%**, and the tell was not those six: it was **frame 8**, four
  indigo figures filling the frame, which **passed on a 2.9% sliver** that
  happened to land one bucket higher than the rest of the garment.

  **A check that passes on a sliver has already stopped working; it just has not
  reported it yet.** The six failures were the predicate announcing itself, and
  the right response was to measure rather than to regenerate. Across the 93
  frames the 51 that REQUIRE indigo measure up to 45.0% under the retuned bounds
  and the 42 that FORBID it measure at most 0.63% — two orders of magnitude, so
  the retune comes from the gap and not from reasoning. Regression-tested
  byte-identical on five shipped sets, including the other indigo project.

  Generalising the rule this file already has about adding `CLASH` entries on
  reasoning: **a predicate is a measurement, and it expires.** When a cast
  colour reports missing on frames you can see it in, measure the rendering
  before you re-roll anything.

- **A STATE AND A LAYOUT CAN CONTRADICT EACH OTHER, AND THE MODEL RESOLVES IT BY
  DROPPING A FIGURE.** Layout T5 puts its second group on the RIGHT of the
  frame. The `JUNIOR_AT` state separately requires the other cast figure to
  stand "off at the far side of the frame on the bare ground". With three plain
  figures already occupying that far side there was nowhere for the cast figure
  to go, so **it was simply not drawn** — twice, in two fresh threads, which is
  this file's own signal to stop resending and change the picture.

  This is a new failure shape. It is not a thread problem, not a content
  problem, and not a wording problem: the prompt is internally inconsistent
  about **where a figure stands**, and both halves came from constants that are
  individually correct. The fix was a layout whose second group sits BEHIND the
  device, leaving both sides free.

  **The tell that it was structural rather than bad luck:** scene 28 is the same
  layout-plus-plain-group shape with an occupied state, and it rendered
  correctly. One frame failing twice while its twin succeeds is a latent
  conflict in both, not a defect in one. **Audit the combination**, or at least
  read the two clauses together when a device layout takes a second group.

- **READING THE SHEETS FOUND TWO DEFECTS NO COLOUR CHECK CAN SEE** — the fourth
  consecutive run where that was true. Frame 39 drew **two figures with bald
  white heads**, which `FIG` forbids in as many words; frame 83 drew **one of
  its three buildings in teal** where the clause pins all three to charcoal.
  Neither is visible to a checker that measures whether a CAST colour is
  present: a bald head has no colour, and teal is not in the cast.

- **ONE SUBSTITUTE COLOUR FOR TWO BARRED BACKGROUNDS COLLAPSES THE ROTATION.**
  The previous project substituted pale stone for both slots. With 31 device
  frames that produced **four pairs of byte-identical prompts by accident** —
  same layout, same state, same substituted background — and the
  no-accidental-duplicates audit refused the build. Give each barred slot **two**
  substitutes and alternate, choosing the pair so neither can collide with that
  slot's own neighbours in the rotation.

- **AN AUDIT CAN BE SATISFIED BY THE COMMENT EXPLAINING THE AUDIT.** The assert
  that `check_frames.py` knows about this project's device object searched for
  its needle **anywhere in the file**, and passed after the `OCHRE_OBJECTS`
  tuple had been emptied — because the explanatory comment above that tuple
  names the object. The negative test is what caught it. Scope an assert to the
  structure it is checking, not to the file that contains it.

- **ONE ACCOUNT CARRIED 108 GENERATIONS WITH NO QUOTA STOP**, the first set
  since the quota ceiling was first recorded that did not need the overflow
  account. Six sends came back text-only with no image and **every one of them
  succeeded on the next fresh thread**, so the "one resend, then switch threads"
  escalation handled all of them without a single rewrite.
