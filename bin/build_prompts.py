#!/usr/bin/env python3
"""Turn a scene doc into ready-to-paste Gemini prompts.

    python3 bin/build_prompts.py projects/<name> > /tmp/prompts.json

Assembles, per scene: the anti-document preamble, the style block for the
project's style and palette, the scene text, and the people-free additions
where the doc lists that scene as having no people.
"""
import json, os, re, sys

PREAMBLE = ("Output ONLY the drawing itself, filling the entire 16:9 frame edge to edge. "
            "No title, no header, no caption, no caption box, no subtitle bar, no style block, "
            "no border, no gray panel, no document layout, no explanatory paragraphs.")

# The style block is one string with a palette clause in the middle. Splitting it
# means Style 2 and Style 3 cannot drift apart as the shared rules get edited.
_STYLE_HEAD = ("STYLE: A hand-textured digital illustration in a storybook style, like a colored-pencil "
               "drawing scanned from a printed book. Strong visible colored-pencil grain and crosshatching "
               "everywhere, wobbly hand-drawn black ink outlines of uneven weight. No smooth digital "
               "gradients, nothing glossy, no 3D, no flat clean vector look. Every person's head is a plain "
               "white circle with soft pencil shading at the edge, never any skin tone, no nose, no blush. "
               "The face is two small black dot eyes, thin black eyebrows and one small curved line for a "
               "mouth. Every figure is male with short flat black hair \u2014 no long hair, no ponytails, nobody "
               "who reads as a woman, unless the scene says otherwise. Clothing is present-day Korean "
               "dress in solid flat colour with black outlines. Absolutely no long trench coats, no "
               "ankle-length coats, no period robes, no hanbok, no fedoras, no bowler hats, no flat caps. "
               "Hands are tiny rounded white mittens with no "
               "fingers and no thumbs \u2014 never black gloves, never dark hands. ")

_STYLE_TAIL = ("No real people, no likenesses, "
               "no logos, no photographs, no watermarks. Horizontal 16:9 wide frame, not vertical, not "
               "square. Keep the lower middle of the frame uncluttered. Nothing important cropped at the "
               "edges.")

# Style 2 keeps bare black line legs: the finished 82-frame Onew set is drawn
# that way, so any later Style 2 frame has to match it.
_LIMBS2 = ("Arms and legs are thin bare black lines like stick-figure limbs, attached to the solid "
           "clothed body, and legs are bare black lines not trousers, except on a suited business "
           "figure, and no shoes on the black line legs. ")

# Style 3 clothes the legs. Bare legs read as stylisation against a muted
# palette; against full colour they read as a figure with no trousers on.
_LIMBS3 = ("ARMS ARE SLEEVED. Every figure's jacket has full sleeves in the same solid flat colour as the "
           "jacket body, with black outlines, and each sleeve ends in a tiny rounded white mitten hand with "
           "no fingers and no thumbs. Never thin bare black stick-figure arms, never bare arms, never a "
           "sleeveless vest or gilet. This applies to the lead figures, to background figures and to crowds "
           "alike. "
           "Legs are always properly clothed: every figure wears narrow, simple, full-length trousers in "
           "a solid flat colour with black outlines, ending in small simple shoes. Never bare black line "
           "legs, never bare legs, never shorts. No figure may ever look as though it is not wearing "
           "trousers. A figure's trousers are usually a different colour from its jacket. ")

_PALETTE2 = ("Use only these five colours, all at similar saturation: slate blue, cool grey, desaturated "
             "teal, muted gold, off-white. No colours outside this list. ")

# Style 3 opens the palette up but keeps the cast colours reserved. Without the
# reserve clause the lead stops being findable in a frame, which is the whole
# reason Style 2 restricted colour in the first place.
_PALETTE3 = ("Colour: a full, warm picture-book range \u2014 clear reds, corals, blues, indigo, grass and "
             "olive greens, yellows, ochre, plum and warm cream. Rich saturated colour, but always laid "
             "down as coloured pencil on cream paper: never neon, never fluorescent, never glossy digital "
             "colour. Backgrounds, skies, floors, furniture, props and scenery may use any of these "
             "colours freely, and different scenes should not all look alike. "
             "This freedom is about COLOUR, not clutter. Never add scenery the scene has not asked "
             "for: no extra buildings, villages, trees, hills, clouds, crowds or landscape detail. "
             "Compositions stay sparse and mostly empty, exactly as the scene describes them \u2014 an "
             "empty frame is still an empty frame, just a coloured one. "
             "CLOTHING IS MODERN. Every jacket is plain contemporary streetwear \u2014 a zip or button jacket, "
             "a bomber, a hoodie, a plain shirt \u2014 with a straight vertical front opening. Never a hanbok, "
             "never a wrap-over or crossed diagonal collar, never a sash, never a robe, never any "
             "traditional or historical Korean dress. Bright colour must not turn the clothing "
             "traditional: these are people in modern clothes drawn in bright colours. "
             "RESERVED COLOURS. The lead figure's jacket colour and each building's named colour are "
             "reserved: no other FIGURE may wear the lead's jacket colour, and no other BUILDING may take "
             "a building colour that belongs to a different building. Small graphic accent marks drawn "
             "over the picture \u2014 brackets, arrows, question marks, crosses, labels \u2014 are a separate layer "
             "and may be gold even where gold is a jacket colour. Every other figure wears one of the free colours above, and a crowd should be "
             "visibly varied rather than all one colour. "
             "The colour freedom does not change how a figure is built: hands are still tiny white mittens "
             "and heads are still plain white circles with no skin tone. "
             "Where a colour is named as grey, draw it as a true neutral grey with no blue in it, so it "
             "stays clearly distinct from anything drawn in blue. ")

STYLE2 = _STYLE_HEAD + _LIMBS2 + _PALETTE2 + _STYLE_TAIL
STYLE3 = _STYLE_HEAD + _LIMBS3 + _PALETTE3 + _STYLE_TAIL

STYLES = {"2": STYLE2, "3": STYLE3}

NOPEOPLE2 = ("This drawing has no people in it. Not an infographic, no chart software look. "
             "Plain flat off-white background with visible paper texture.")

# Style 3's whole point is colour, so a people-free frame must not be forced
# back onto an off-white ground or half the test set comes back colourless.
NOPEOPLE3 = ("This drawing has no people in it. Not an infographic, no chart software look. "
             "Give it a flat coloured background drawn in coloured pencil with visible paper "
             "texture, chosen to suit the subject \u2014 not white, not off-white.")

NOPEOPLE_BY_STYLE = {"2": NOPEOPLE2, "3": NOPEOPLE3}

# A scene doc names recurring elements by shorthand ("the leader", "the slab").
# Gemini has no memory of the doc, so every reference is expanded inline. This
# is what keeps a motif identical across frames generated hours apart.
CAST = {}
CAST_FILE = "cast.json"


def expand(text, cast):
    """Replace shorthand cast references with full descriptions. Longest first,
    so 'the company building' is not partly eaten by 'building'."""
    for k in sorted(cast, key=len, reverse=True):
        text = re.sub(re.escape(k), cast[k], text)
    # An expansion already names the figure's colour, so a colour phrase the
    # scene text kept for the shorthand now reads twice: "the young man in the
    # slate blue jacket in slate blue". Drop the redundant trailing phrase.
    text = re.sub(r'(jacket|shoes)((?:,[^.]*?)?),? in (slate blue|muted gold|desaturated teal|'
                  r'cool grey|cornflower blue|charcoal grey|deep green|coral red)\b(?! jacket)',
                  r'\1\2', text)
    return text


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    flags = [a for a in sys.argv[1:] if a.startswith("--")]
    style_key = "2"
    for f in flags:
        if f.startswith("--style"):
            style_key = f.split("=", 1)[1] if "=" in f else "3"
    if style_key not in STYLES:
        sys.exit(f"unknown style {style_key!r}; known: {sorted(STYLES)}")
    style_block = STYLES[style_key]
    proj = os.path.abspath(args[0])
    doc = open(os.path.join(proj, "03-scenes.md")).read()
    cast_path = os.path.join(proj, CAST_FILE)
    cast = json.load(open(cast_path)) if os.path.exists(cast_path) else {}

    # scenes listed in NOTES as having no people
    # The house phrasing is 'Scenes with no named cast member: 1, 2, ... and N.'
    # (see any recent fixed-grid 03-scenes.md). The older 'Scenes X have no people'
    # form this used to match has never actually appeared in a shipped doc, so this
    # branch has been silently inert - match both so neither phrasing goes unseen.
    m = (re.search(r'Scenes with no named cast member[^:]*:\s*([\d,\sandb]+)\.', doc) or
         re.search(r'Scenes ([\d,\sandb]+) have no people', doc))
    nopeople = set()
    if m:
        nopeople = {x.strip() for x in re.split(r',|\band\b', m.group(1)) if x.strip()}

    body = doc.split('## SCENES', 1)[1].split('\n---\n', 1)[0]
    out = []
    # Fixed-grid mode (docs/fixed-grid-mode.md) appends the filename stem to
    # the header for readability - "**64. (10:30) -- `64_10-30.png`**" - which
    # the cut-point header never has. Match both without changing which
    # filename wins: it is always reconstructed from num/mm/ss below, which
    # fixed-grid's own stems are built to agree with byte-for-byte.
    for num, mm, ss, text in re.findall(
            r'^\*\*(\d+b?)\. \((\d+):(\d+)\)(?: \S+ `[^`]+`)?\*\*\n(.+?)(?=\n\n|\Z)', body, re.M | re.S):
        text = expand(' '.join(text.split()), cast)
        parts = [PREAMBLE, style_block]
        if num in nopeople:
            parts.append(NOPEOPLE_BY_STYLE[style_key])
        parts.append("The drawing: " + text)
        pad = num.zfill(3) if num.endswith('b') else num.zfill(2)
        out.append({"n": num, "file": f"{pad}_{mm}-{ss}", "prompt": "\n\n".join(parts)})
    json.dump(out, sys.stdout, indent=1)


if __name__ == "__main__":
    main()
