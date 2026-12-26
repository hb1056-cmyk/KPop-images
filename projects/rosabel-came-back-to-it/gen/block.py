# -*- coding: utf-8 -*-
"""Standing clauses for the Rosabel reels. Byte-identical across projects.

Each project's gen_prompts.py asserts this file matches its siblings, the same
guard the Kpop All Day projects put on clauses.py. Style 4, Ref A rendering,
vertical 9:16 for Instagram Reels. See styles/style-4.md.
"""

STYLE = (
"Draw this as a single 2D digital illustration in the same soft, modern storybook "
"style we have been using: flat cel-shaded colour with gentle soft-edged shadows, a "
"subtle paper or canvas grain over the whole image, clean confident line work of even "
"weight, matte finish throughout.\n\n"
"Rendering rules:\n"
"- Flat colour fills with one soft shadow pass, no harsh cel edges and no smooth airbrush gradients\n"
"- No photorealism, no 3D render, no raytracing, no subsurface skin, no glossy highlights, "
"no neon, no heavy outlines, no anime style, no comic halftone\n"
"- Soft ambient light, no lens flare, no bloom, no depth of field\n"
"- Gold is rendered as flat warm yellow-gold shapes with at most one soft highlight. "
"Never metallic, never chrome, never sparkling, never raytraced"
)

# The editor places every caption. A frame that comes back with lettering is a
# reroll, not a keep - and for these three scripts that includes historical
# writing, which is exactly what the generator wants to invent.
NOTEXT = (
"Absolutely no text anywhere in the image. No words, no letters, no numbers, no signage, "
"no labels, no captions, no writing on objects, paper, stone, screens or clothing, no "
"watermark. No hieroglyphs, no inscriptions, no carved or painted characters of any "
"writing system, no runes, no symbols that read as writing. Any page, tablet, wall or "
"surface that could carry writing is completely blank. Captions are added later by the editor."
)

FRAME = (
"Composition: vertical 9:16 portrait frame for Instagram Reels, 1080x1920. Not horizontal, "
"not square. The subject sits in the middle band of the frame, roughly between 20% and 75% "
"of the height. Keep the top 15% and the bottom 20% clear of anything important, and keep "
"the right 15% clear of the face and hands. Do not crop the head or hands. Readable at a "
"glance on a phone."
)

# One lead, carried across all three reels and both earlier Rosabel reels.
HOST = (
"The character is the SAME young woman from the Rosabel illustrations. Draw her consistently:\n"
"- Warm medium-brown wavy hair in a half-up style: a small bun high on the head, the rest "
"falling loose and wavy past her shoulders, with soft strands framing her face\n"
"- A small rust-orange ribbon at the bun\n"
"- Large brown eyes with a heavy drawn upper lash line, thick dark eyebrows, small simple "
"nose, full lips\n"
"- Warm skin with soft rosy blush high on the cheeks\n"
"- A plain solid-colour top, no pattern, no logo\n"
"- Natural adult proportions, not chibi\n"
"- She wears plain gold jewellery: small simple gold earrings and a fine gold chain with a "
"small plain pendant. No gemstones, no logos, no maker's marks\n"
"One figure only. Hands stay simple - resting, or touching the pendant or an earring. "
"Nothing articulated, no counting fingers, no gestures that need precise knuckles."
)

# Inserts carry the facts. No lead, and no crowds - every extra face is another
# chance at drift, and these reels are too short to spend a frame recovering.
INSERT = (
"No people in this frame at all unless the scene explicitly describes a figure. No hands, "
"no faces, no silhouettes of people in the background. Objects are drawn as large simple "
"flat shapes with generous empty space around them, one clear subject only."
)

# Stated once here so no scene has to re-argue it: these scripts mention a king
# who took the throne as a child and a pharaoh who did the same. Neither is ever
# drawn. No child, anywhere, in any Rosabel frame.
NOMINORS = (
"Every person in this image is a clear adult. No children, no teenagers, no infants, no "
"youthful figures of ambiguous age."
)
