---
name: gemini-image-tool-not-model
description: Gemini images come from an explicit Create image tool plus two selectors with no defaults, not from the chat model; 3.1 Pro is gone and Neon cannot draw.
metadata:
  type: reference
---

Images are NOT produced by the chat model. The sequence, verified 2026-11-22:

1. `Upload & tools` (the + by the composer) → tick **Create image** (a toggle;
   a fresh thread resets it to off).
2. **Aspect ratio → 16:9** and **Format → Image**. NEITHER HAS A DEFAULT. A send
   with them unset is what produces "I seem to be encountering an error".
3. Model: **4 Hydrogen Thinking**. Google retired the 3.x line, so the old
   "pin 3.1 Pro" rule is dead. **4 Neon cannot generate images at all** - it
   replies in words. Do not match "Pro" on the page: the only Pro left is the
   subscription tier in the account chip.

`https://gemini.google.com/images` opens this surface directly.

**With the tool OFF, Hydrogen auto-routes and PARAPHRASES the prompt** into its
own picture. Three frames from three different specs came back as the same
drawing, one missing its entire cast, all in correct house style - so the colour
check passed them.

**A conversation has a hard image cap of about six**, stated outright: "I've
reached the maximum limit for generating images in this conversation." Match the
shape of that message, not one wording - it also appears as "maximum number of
image generations in this session". Rotate to a fresh thread every ~4 frames.

**Never match these controls by text.** Menu rows' textContent carries padding
(`" 16:9 "`), and `hasText:'Image'` matches the **Images tool chip**, so
"verifying" the format switches the image tool back off. Match `aria-label`.

See [[frames-can-hold-the-wrong-scene]] and [[mcp-timeout-does-not-stop-the-browser]].
