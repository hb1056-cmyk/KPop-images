# Source scene docs

The output of pipeline stage 4: one file per video, listing every scene with its timestamp and a description to be turned into a prompt.

| File | Video | Scenes | Header format |
|------|-------|--------|---------------|
| `01-kpop-contracts.md` | K-Pop Contracts | 26 | `**1. (0:00)**` |
| `04-grammy-bts.md` | Grammy Asian Pop Category | 31 + 3 optional | `**1. (0:00)**` |
| `05-exo-cbx.md` | The Paperwork Wall (EXO-CBX vs SM) | 90 | `**1. (0:00)**` |

**Missing:** the docs for video 02 (BTS Made K-pop Bigger) and 03 (SHINee Solo Careers) were pasted directly into chat rather than saved as files, and are not recoverable. Their finished images are in `images-bts/` and `images-shinee/`. Those two used a different header format that named the output file explicitly (`**Scene 12 — 04-56**`), which is why those sets use flat `MM-SS.png` naming.

Keep future docs as files in this directory.

## Anatomy of a good scene doc

The docs that produced the fewest defects share these traits:

- **A STYLE BLOCK at the top**, pasted ahead of every scene. Portable — it does not need to live in a Gem.
- **One timestamp per scene**, which becomes the filename.
- **A NOTES section at the end** flagging: spellings to enforce, recurring motifs that must match across scenes, which frame matters most, counts that carry meaning, and any scene likely to need a fallback.

That NOTES section does real work. It is what flags "generate these two back to back so the shelf matches" and "regenerate until the small figure is clearly tiny" — the things that are invisible from the scene text alone.
