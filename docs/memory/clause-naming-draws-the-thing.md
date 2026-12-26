---
name: clause-naming-draws-the-thing
description: A reserved-colour clause that names the object owning a colour makes a frame without that object draw one; the mirror of the audit-fires-on-the-clause trap.
metadata:
  type: project
---

A clause of the form "X belongs only to Y" **names Y**, and in a frame that has
no Y, that sentence is the only mention of Y in the prompt and the model draws
one. Found 2026-11-08 in `seventeen-paid-for-gaze`: `NOOBJ()` told every
people-free frame that the accent colour belonged only to the circle, and the
two frames with a wide empty ground and no circle each drew one, at 20% of frame.

**Why:** this is the exact mirror of the trap this repo already knows — there,
naming a colour in order to *forbid* it made an audit fire on the clause doing
the forbidding. Same root both ways: **a clause cannot mention a thing
neutrally.**

**How to apply:** give the guard clause a parameter for whether the object is
present, and have the absent variant deny it positively ("there is no such shape
here and nothing in this drawing is that colour"). Audit that every frame of the
class carries exactly one variant. Scope it by measurement, not by instinct —
here the frames with figures were all clean, because an unpinned object only
takes a reserved colour when nothing else in the frame is using it.
See [[checks-fail-wrong-as-often]] and [[pin-every-object-colour]].
