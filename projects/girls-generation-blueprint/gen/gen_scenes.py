#!/usr/bin/env python3
"""Compose style-5 prompts for girls-generation-blueprint and audit them.

    python3 gen/gen_scenes.py           # audit only, prints findings
    python3 gen/gen_scenes.py --write   # also (re)writes ../03-scenes.md

Audits run here (see styles/style-5.md for why each one exists - there is no
reserved-colour system in this style, so none of these are pixel checks,
they are all checks on the composed PROMPT TEXT itself, before a single
frame is generated):

  1. Every beat's composed prompt names exactly one accent hex.
  2. Every beat's composed prompt carries the no-real-face clause.
  3. Every beat with a stated count matches EXPECT_COUNT (authored
     independently in scenes.py, not read back from BEATS itself).
  4. No two consecutive beats share a shot type.
  5. No REAL_PEOPLE name appears anywhere in a composed prompt (this also
     covers LABEL() text, since label_clause() output is part of the
     composed string).
"""
import json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import clauses
from scenes import BEATS, EXPECT_COUNT


def compose(beat):
    parts = [clauses.PREAMBLE, clauses.STYLE, clauses.NOFACE, clauses.FRAME,
             clauses.accent_clause(beat["accent"])]
    if beat["count"]:
        n, note = beat["count"]
        parts.append(clauses.count_clause(n, note))
    if beat["label"]:
        parts.append(clauses.label_clause(beat["label"]))
    else:
        parts.append(clauses.NOWORDS)
    parts.append(clauses.SHOT_DESCRIPTIONS[beat["shot"]])
    parts.append("The painting: " + beat["object"])
    if beat.get("noshow"):
        parts.append("Do NOT show: " + beat["noshow"] + ".")
    return " ".join(parts)


def audit(composed):
    """composed: list of (beat, prompt_text). Returns list of finding strings."""
    bad = []

    for beat, text in composed:
        n = beat["n"]
        hexes = set(re.findall(r"#[0-9A-Fa-f]{6}", text))
        if len(hexes) != 1:
            bad.append(f"beat {n}: expected exactly 1 accent hex, found {len(hexes)} {hexes}")
        if "No real or recognizable faces anywhere" not in text:
            bad.append(f"beat {n}: missing NOFACE clause")

    # Derived from `composed`'s own beats, not the module-level BEATS import -
    # negtest.py has to be able to inject a bad beat list and see the audit
    # actually look at it, not silently re-check the real, unmutated data.
    beats_in = [b for b, _ in composed]

    # A scene whose OBJECT text implies something legible (a number painted
    # on an object, an inscription, lettering) while label is None still gets
    # the blanket NOWORDS clause - the model then has to break one of the two
    # contradictory instructions, and on beat 3 (first real test batch,
    # 2026-12-03) it kept the "show a number" half and invented an arbitrary,
    # unpinned digit that didn't match anything in the story. Caught by eye,
    # not by this audit, which is why this check exists now: flag the
    # contradiction so it fails loud next time instead of shipping a wrong
    # number silently.
    legible_re = re.compile(
        r"glowing (number|numeral|digit|word|letter)s?|legible (number|numeral|word|text)"
        r"|inscription|engraved (word|text|letter)|lettering", re.I)
    for beat in beats_in:
        if beat["label"]:
            continue
        if legible_re.search(beat["object"]):
            bad.append(f"beat {beat['n']}: object text implies legible marks "
                       f"('{legible_re.search(beat['object']).group(0)}') but label is None, "
                       f"so NOWORDS is in force - pin a LABEL() or rewrite the object as non-legible")

    for n, expect in EXPECT_COUNT.items():
        got = next((b["count"][0] for b in beats_in if b["n"] == n), None)
        if got != expect:
            bad.append(f"beat {n}: count mismatch, EXPECT_COUNT says {expect}, BEATS says {got}")

    for a, b in zip(beats_in, beats_in[1:]):
        if a["shot"] == b["shot"]:
            bad.append(f"beats {a['n']},{b['n']}: same shot type '{a['shot']}' back to back")

    name_re = re.compile(
        r"\b(" + "|".join(re.escape(p) for p in clauses.REAL_PEOPLE) + r")\b"
    )
    for beat, text in composed:
        m = name_re.search(text)
        if m:
            bad.append(f"beat {beat['n']}: REAL_PEOPLE hit '{m.group(0)}' in composed prompt")

    return bad


def main():
    composed = [(b, compose(b)) for b in BEATS]
    findings = audit(composed)

    print(f"beats: {len(BEATS)}")
    shots = {}
    for b in BEATS:
        shots[b["shot"]] = shots.get(b["shot"], 0) + 1
    print("shot type distribution:", shots)
    accents = {}
    for b in BEATS:
        accents[b["accent"]] = accents.get(b["accent"], 0) + 1
    print("accent distribution:", accents)
    judgement_calls = [b["n"] for b in BEATS if b.get("accent_note")]
    print("accent judgement calls (beats):", judgement_calls)

    if findings:
        print(f"\nAUDIT FAILED ({len(findings)}):")
        for f in findings:
            print("   ", f)
        sys.exit(1)
    print("\naudit clean: 0 findings")

    out = {
        "prompts": [
            {"n": str(b["n"]), "file": b["stem"], "prompt": text}
            for b, text in composed
        ]
    }
    path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                         "..", "..", ".gemini-run", "prompts-gg-blueprint.json")
    path = os.path.normpath(path)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as fh:
        json.dump(out["prompts"], fh, indent=2)
    print(f"wrote {len(out['prompts'])} prompts -> {path}")

    if "--write" in sys.argv:
        write_scenes_md()


def write_scenes_md():
    lines = [
        "# Scenes — \"The Blueprint Every Girl Group Still Copies\" (style-5)",
        "",
        f"{len(BEATS)} beats, style-5 (dramatic oil painting). One image per 2-4 "
        "sentences of narration (~10-20s), grouped from the original 62-unit "
        "style-3 cut-point breakdown - NOT the same grain, re-chunked for this "
        "style per styles/style-5.md. Three branded spans excluded (see "
        "BRANDED_SKIPPED in gen/scenes.py): the intro, the mid-roll like/subscribe "
        "CTA, and the sign-off/next-video plug. The comment-engagement beat "
        "(\"tell me in the comments\") gets a frame, per house convention.",
        "",
        "This project is the first to use style-5. No reserved-colour cast system "
        "exists (see styles/style-5.md) - identity/continuity here comes from the "
        "recurring blueprint-parchment and chart-pillar motifs, not from colour or "
        "face.",
        "",
        "| # | time | file | shot | accent | object |",
        "|---|------|------|------|--------|--------|",
    ]
    for b in BEATS:
        m, s = divmod(int(b["start"]), 60)
        t = f"{m}:{s:02d}"
        note = " †" if b.get("accent_note") else ""
        lines.append(f"| {b['n']} | {t} | {b['stem']} | {b['shot']} | "
                      f"{b['accent']}{note} | {b['object'][:90]}... |")
    lines.append("")
    lines.append("† accent is a judgement call where the editor's 3-category "
                  "taxonomy doesn't cleanly fit; see each beat's `accent_note` in "
                  "gen/scenes.py for the reasoning.")
    path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                         "03-scenes.md")
    with open(path, "w") as fh:
        fh.write("\n".join(lines) + "\n")
    print(f"wrote {path}")


if __name__ == "__main__":
    main()
