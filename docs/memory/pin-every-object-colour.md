---
name: pin-every-object-colour
description: Name the colour of every drawn object; an unpinned one takes a reserved cast colour whenever no figure in the frame is using it.
metadata:
  type: project
---

**Every object constant must name its own colour.** An object whose colour is
unstated will be given a **reserved cast colour** as soon as nothing else in
the frame is using it.

Twice now:

- 2026-10-19, `jonghyun-reply-songs`: an unpinned envelope came back red, blue
  and ochre in the one frame that drew three of them.
- 2026-10-22, `key-second-stage`: an unpinned garment came back **coral red**,
  the lead's reserved colour, in exactly the three frames that had **no figure
  in them** — and in none of the frames that did.

**Prefer a colour that is NOT on the free list** (white has worked twice), so
it can never collide with a background either.

**The deeper hole that second case exposed: a scene with no figures had no
reserved-colour guard at all.** `RES()` goes to scenes naming a cast member and
`NOCAST()` to scenes with unnamed figures; a scene with "no people in it at
all" got **neither**, so nothing in its prompt reserved anything. The fix is a
third clause — `NOOBJ()` — emitted for every no-figure scene, stating that the
reserved colours apply to the OBJECTS, with the audit requiring it just as it
requires RES or NOCAST elsewhere. Carry that clause into new projects.

See [[gemini-one-thread-per-scene]].
