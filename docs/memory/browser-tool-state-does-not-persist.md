---
name: browser-tool-state-does-not-persist
description: "globalThis in the Playwright run-code tool does not survive between separate tool calls — thread/batch continuity must be returned explicitly and carried forward by the caller, never assumed to persist."
metadata:
  node_type: memory
  type: feedback
  originSessionId: f01c1338-5496-4e18-9cac-cbe72932ec13
  modified: 2026-11-26T21:20:53.241Z
---

The Gemini image-generation driver tracked which thread it was continuing
and how many sends it had made in that thread (for the "fresh thread every
8-12 sends" rule) in `globalThis.__THREAD` / `globalThis.__IN_THREAD`,
written once and read back on the next call. Confirmed by direct test: a
counter set with `globalThis.__X = (globalThis.__X||0)+1` in one
`browser_run_code_unsafe` call reads back as `undefined` on the very next
call. Each call runs in a fresh JS context. Relying on this meant every
*separate tool call* silently started a brand-new Gemini thread instead of
continuing the primed one — confusing to debug because a batch of 4 frames
sent *within one call* (N>1) still worked correctly, since globalThis does
persist for the duration of a single call; the break is specifically at the
call boundary.

**Why:** there is no session-level JS state behind this tool — "unsafe" code
execution is scoped per invocation. Any design that assumes a browser
automation tool's script-level globals persist across separate tool calls
will quietly reset on every call.

**How to apply:** have the driven script return whatever state matters
(thread id, in-thread count, skip list, etc.) in its result, and have the
calling agent read that result and pass it back in explicitly as the next
call's input (e.g. setting `globalThis.__THREAD` fresh each time from the
*previous result*, not assuming it carried over). This applies to any
multi-call browser-automation loop, not just Gemini image generation.
[[busy-detection-needs-a-structural-signal]]
