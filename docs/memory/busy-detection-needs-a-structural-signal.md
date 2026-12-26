---
name: busy-detection-needs-a-structural-signal
description: "Gemini's \"generating\" caption text varies and can't be enumerated — detect busy state via the \"Stop response\" button, not text matching, or real in-progress generations get wrongly interrupted."
metadata:
  node_type: memory
  type: feedback
  originSessionId: f01c1338-5496-4e18-9cac-cbe72932ec13
  modified: 2026-11-26T21:20:42.547Z
---

On bts-exo-doors, the image-generation driver checked whether Gemini was
still busy by matching the status caption against a fixed phrase list
("Creating your image", "Thinking", "Working on it"). Hydrogen (High
thinking) cycles through many different captions while genuinely still
working — "Refining the Doorways", "Defining the Color Palette", "Examining
Composition Details" were all seen live, and there are presumably more never
seen yet. Each time the caption wasn't on the list, the driver concluded the
response had gone idle/stalled and "recovered" by clicking Edit, appending a
space, and clicking Update — which interrupts and restarts the model's
thinking from scratch. This cost three real, correct generations (confirmed
by hand afterward: the image was sitting there, fully correct, just not
finished yet) before being caught.

**Why:** caption text is decorative UI copy that can change per release and
cannot be reliably enumerated. The page has one structural signal that is
true if and only if a response is actively generating, independent of
wording: a `button[aria-label="Stop response"]` exists. Also watch for the
mirror failure — a caption string ("Creating your image") can appear as
static placeholder chip text on a *blank* composer with zero turns, so a
check against `document.body.innerText` can read "busy" on a page that was
never sent anything. Scope any text check to the last response element only.

**How to apply:** for any browser-driven generation loop (Gemini, or any
similar chat UI), use `querySelector('button[aria-label="Stop response"])')`
(or that UI's equivalent control) as the primary busy signal. Treat a
response as genuinely stalled only when that button is gone AND no new
output appeared AND a recognized terminal phrase (error/cap text) is present
— and even then, prefer extending the wait over interrupting, since the cost
of waiting a few more minutes is far lower than the cost of restarting a
generation that was about to finish. [[thread-context-bleeds-into-frames]]
[[mcp-timeout-does-not-stop-the-browser]]
