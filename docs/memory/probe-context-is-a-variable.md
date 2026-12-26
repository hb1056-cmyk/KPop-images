---
name: probe-context-is-a-variable
description: When every pronunciation candidate fails, suspect the probe before the spellings; a matched pair inside one probe tells them apart.
metadata:
  type: feedback
---

`docs/pronunciation.md` says a probe where every candidate fails means the
candidate set was built on a wrong assumption. There is a second cause and it is
commoner: **the probe itself**. On 2026-11-11, `suneung`, `Taeil` and `Shawol`
each failed unanimously in round one and each turned out to be correct as
plainly written. Round two decoded spellings that differed from round one's by
one character completely differently, which no spelling effect can explain.

**Why:** the transcriber reads the whole clip, so a four-option request and a
five-option request have different prosody and can decode the same audio
differently. Nine names were probed this run and **zero** respellings were
needed; trusting round one would have written three wrong entries into a
permanent glossary.

**How to apply:** before rebuilding a candidate set, put the plain spelling and
the best respelling in ONE probe, twice each —
`probe_pronunciation.py out.mp3 "suneung" "soo-nuhng" "suneung" "soo-nuhng"`.
If they decode the same, the spelling was never the variable. Related:
[[always-probe-pronunciation-before-tts]], [[asr-homophones-are-not-defects]].
