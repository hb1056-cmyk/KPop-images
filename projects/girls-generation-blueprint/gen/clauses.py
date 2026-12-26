#!/usr/bin/env python3
"""Clause constants for girls-generation-blueprint, style-5.

Copied verbatim from styles/style-5.md where the file says "paste before
every scene" - PREAMBLE and STYLE are not retyped, they are the spec. This
project is the FIRST to use style-5, so unlike viviz-the-receipt or
shinee-idol-of-idols there is no prior project's gen/clauses.py to splice
house text from; there is no shared house block for this style yet.

No reserved-colour cast system exists in style-5 (see styles/style-5.md,
"NO CAST-COLOUR IDENTIFICATION SYSTEM"), so unlike every style-1/2/3 project
in this repo there is no CLASH table, no ROLES list, no AUTHORED()
clause-subtraction and no ground_for() rotation. The things that ARE audited
here are: exactly one accent-colour hex per beat, the no-real-face clause
present on every beat, a historically-correct figure count where a beat
depicts the group, no two consecutive beats sharing a shot type, and no real
person's name rendered as on-image text.
"""

PREAMBLE = (
    "Output ONLY the painting itself, filling the entire 16:9 frame edge to edge. "
    "No title, no header, no caption, no caption box, no subtitle bar, no frame, "
    "no border, no gallery label, no document layout, no explanatory paragraphs."
)

STYLE = (
    "STYLE: A dramatic classical oil painting in the manner of a Renaissance or "
    "Baroque master — visible brushstrokes, thick impasto highlights, a richly "
    "varnished surface. Strong chiaroscuro: one clear, directional light source, "
    "deep warm shadow everywhere else, warm golden highlights where the light "
    "catches. The background is dark and indistinct, never a flat colour field "
    "and never a second competing light source. Exactly ONE clear focal subject "
    "per painting — everything else recedes into shadow around it. This is a "
    "painting, not a photograph, not a 3D render, not a cartoon, not anime: no "
    "smooth digital gradients, no cel-shading, no flat vector colour, no glossy "
    "highlights, no photographic lens blur. "
    "Every painting in this set shares the same colour mood and the same painting "
    "style, so the set reads as one continuous series, not a mix of different "
    "artists."
)

NOFACE = (
    "No real or recognizable faces anywhere, on anyone, at any size. Figures are "
    "silhouettes, figures seen from behind, figures obscured in deep shadow, or "
    "stylized faceless painted figures with no distinguishing features — never a "
    "likeness, never a portrait, never identifiable features of any real person. "
    "No logos, no photographs, no watermarks."
)

FRAME = (
    "Horizontal 16:9 wide frame, not vertical, not square. Nothing important "
    "cropped at the edges."
)

NOWORDS = "There is no writing of any kind anywhere in this painting."

# Accent colours, as supplied by the editor - verbatim, and INCOMPLETE. See
# styles/style-5.md's own ACCENT COLOR section. Do not add a fourth entry
# here on invention; flag a gap back to the editor instead (see scenes.py's
# per-beat `accent_note` field for the judgement calls this project needed).
ACCENT = {
    "cyan":   "#00E5FF",   # systems, business, industry, investigation
    "teal":   "#00FFC3",   # emotional, legacy, memory
    "yellow": "#FFD400",   # conflict
}

def accent_clause(key):
    hexv = ACCENT[key]
    return (
        f"ACCENT: exactly one small, deliberate highlight area of this painting "
        f"carries a single accent colour, {hexv} ({key}), used nowhere else in "
        f"the frame — a glow, a rim-light, a single lit detail. Everything else "
        f"stays within the warm chiaroscuro palette described above. The accent "
        f"is a highlight within the painting's own light, not a flat sticker or "
        f"a digital overlay."
    )

def count_clause(n, year_note):
    return (
        f"THE GROUP IS SHOWN AS EXACTLY {n} FIGURES, no more and no fewer — "
        f"the historically correct number for this moment in the story ({year_note}). "
        f"Count the figures in the finished painting and make the total match."
    )

def label_clause(text):
    return (
        f"The only words anywhere in this painting are: \"{text}\" — lettered "
        f"as carved, engraved, painted or embossed text consistent with the "
        f"object carrying it, legible and spelled exactly as given, with no "
        f"other letters, numbers or marks added, dropped or changed anywhere "
        f"else in the frame."
    )

SHOT_DESCRIPTIONS = {
    "wide":      "A wide establishing view of the whole scene.",
    "close":     "A close-up on a single object, filling most of the frame.",
    "symbolic":  "A purely symbolic image with no literal depiction of the claim itself.",
    "stage":     "A crowd or stage composition.",
    "document":  "A document, chart or inscribed object composition.",
}

# Real people named or clearly implied in this script, for the REAL_PEOPLE
# audit in gen_scenes.py - word-boundary regex, not substring (a bare-substring
# check false-positives on short names the way it already did on KP-106's V
# and IU; this project has no stage names that short, but the house lesson
# is to default to word-boundary matching regardless).
REAL_PEOPLE = [
    "Taeyeon", "Jessica", "Sunny", "Tiffany", "Hyoyeon", "Yuri", "Sooyoung",
    "Yoona", "Seohyun",            # Girls' Generation's nine members
    "PSY", "Psy",
    "Justin Bieber", "Demi Lovato", "Selena Gomez",
]
