# -*- coding: utf-8 -*-
"""Reel 3 — "It Still Shone". 11 frames, phrase-driven.

Seven inserts then four host frames. Two constraints shape this one:

1. **The boy is never drawn.** The script's first line says he became king as a
   boy, and the fact-check flags it as art direction rather than a fact problem:
   an empty throne carries "became king" with no child in it, and the mask
   carries the rest. build.py refuses any image text that describes a minor.

2. **No hieroglyphs.** An Egyptian tomb is the strongest invitation in the whole
   Rosabel set for the generator to invent writing, and invented hieroglyphs are
   both a text-clause breach and nonsense. Every stone surface here is specified
   bare, on top of the standing clause.

The mask appears three times — 00-03 in shadow, 00-09 as the hero frame, 00-22
brighter for the payoff. Same object, three states, so "it still shone" lands as
a change in the picture rather than a new subject.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build

MASK = ("an ancient Egyptian pharaoh's golden burial mask of the famous New Kingdom kind, "
        "reduced to large flat shapes: a broad striped headdress falling either side of the "
        "face in alternating flat gold and deep blue bands, a calm idealised adult face in "
        "flat warm gold with simple dark-outlined eyes, and a wide banded collar across the "
        "chest. No gemstones picked out, no filigree, no engraved detail, NO HIEROGLYPHS and "
        "no markings of any kind anywhere on it")

BARE = ("Every stone surface is completely bare — no hieroglyphs, no carvings, no painted "
        "figures, no inscriptions, no markings at all.")

S = [
    dict(frame='00-00.png', kind='insert',
         bg="A flat muted sand-beige field with slight grain and one plain darker band across "
            "the lower quarter for a floor.",
         img="A single empty ceremonial chair seen slightly from the side, drawn as large simple "
             "flat shapes: a tall plain back, a flat gold frame, a deep blue seat cushion, and "
             "two simple animal-paw feet. It is unoccupied, and the emptiness is the point. "
             "Nobody in the frame. " + BARE),

    dict(frame='00-03.png', kind='insert',
         bg="A flat deep charcoal field with slight grain, very little light.",
         img="The same burial mask seen lying flat and face-up, from slightly above, in low muted "
             "light so the gold reads as dim ochre rather than bright: " + MASK + ". The eyes are "
             "closed. Quiet and still. Nothing else in frame."),

    dict(frame='00-06.png', kind='insert',
         bg="A flat deep charcoal field with slight grain.",
         img="A sealed stone doorway at the end of a plain corridor, drawn as three or four large "
             "flat shapes: two simple wall planes receding, and a plain rectangular slab of "
             "sandstone sealing the far end, with one flat band of darker mortar around its edge. "
             "A single warm pool of light on the floor in front of it. No people, no torches, no "
             "objects. " + BARE),

    dict(frame='00-09.png', kind='insert',
         bg="A flat deep charcoal field with slight grain, so the gold is the only warm thing in "
            "the picture.",
         img="The hero frame: " + MASK + ", seen front-on, centred, filling the middle band of "
             "the frame, with one single soft flat highlight down one cheek of the headdress. "
             "Calm, symmetrical, monumental. Nothing else in frame."),

    dict(frame='00-14.png', kind='insert',
         bg="A flat deep charcoal field with slight grain.",
         img="A flight of plain sandstone steps descending from the top of the frame into a dark "
             "rectangular opening at the bottom, drawn as a simple flat stack of large shapes "
             "seen from above and slightly to one side. One small warm lantern glow at the "
             "threshold, drawn as a soft flat pool of ochre light, no lamp visible. No people, no "
             "tools, no rubble. " + BARE),

    dict(frame='00-17.png', kind='insert',
         bg="A flat warm-grey field with slight grain.",
         img="A plain undyed linen cloth draped over something, with one corner lifted and folded "
             "back to reveal a single broad band of flat warm gold underneath — enough to read as "
             "gold, not enough to show what the object is. Soft flat folds drawn as large simple "
             "shapes. No hands lifting it, nobody in frame, no dust, no tools."),

    dict(frame='00-22.png', kind='insert',
         bg="A flat deep charcoal field with slight grain, identical to the hero frame so the two "
            "read as the same picture in two states.",
         img="The payoff: " + MASK + ", again front-on and centred exactly as before, but now in "
             "clearly brighter, warmer gold, with two clean soft flat highlights instead of one. "
             "The same object, unmistakably brighter. Nothing else in frame."),

    dict(frame='00-24.png', kind='host',
         bg="A flat warm cream field with slight grain — a deliberate break from the charcoal of "
            "every frame before it, because the script leaves the tomb here.",
         img="She faces the viewer in three-quarter view, matter-of-fact and unhurried, no smile, "
             "stating something plain. Small simple gold earrings and the fine gold chain clearly "
             "visible."),

    dict(frame='00-27.png', kind='host',
         bg="A flat sage-green field with slight grain.",
         img="A closer crop, head and shoulders: she looks straight at the viewer with a slight "
             "tilt of the head, steady and a little dry, as though correcting a small "
             "misunderstanding."),

    dict(frame='00-31.png', kind='host',
         bg="A flat dusty-rose field with slight grain.",
         img="She faces the viewer, one hand raised lightly to rest over the gold chain at her "
             "collarbone, fingers together and simple, with a calm confident expression."),

    dict(frame='00-35.png', kind='host',
         bg="A flat warm cream field with slight grain, matching frame 00-24 so the reel closes "
            "on the same note it turned on.",
         img="She faces the viewer squarely, centred, open and friendly, a clear warm smile. "
             "Deliberately plain and uncluttered, because the editor lays the follow caption over "
             "this frame."),
]

build.emit("It Still Shone", S)
