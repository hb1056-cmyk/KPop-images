# -*- coding: utf-8 -*-
"""Build one Rosabel reel's prompt files and scene doc, and refuse if an audit fails.

Byte-identical across the Rosabel projects, like block.py. Each project's
gen_prompts.py supplies only its own SCENES list and calls emit().
"""
import json, os, re, sys

import block

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(PROJ))

SIBLINGS = ('rosabel-came-back-to-it', 'rosabel-made-by-dying-stars',
            'rosabel-it-still-shone')

# Real people the script names but the art must never attempt. Likeness is not
# the issue for figures this old - invention is. A generated "chronicler" is a
# costume; a generated portrait of a named man is a fabrication presented as a
# record. Scenes describe roles and objects instead.
BANNED = ['Magellan', 'Pigafetta', 'Antonio', 'Tutankhamun', 'Tutankhamen', 'King Tut',
          'Humabon', 'Siagu', 'Siawi', 'Howard Carter', 'Carter']

MINOR = re.compile(r'\b(child|children|kid|kids|boy|boys|girl|girls|baby|babies|'
                   r'teenager|teenagers|toddler|infant|young prince)\b', re.I)


def _shared_identical():
    """The shared files must not drift between the three reels."""
    for fn in ('block.py', 'build.py'):
        mine = open(os.path.join(HERE, fn), 'rb').read()
        compared = 0
        for other in SIBLINGS:
            p = os.path.join(ROOT, 'projects', other, 'gen', fn)
            if os.path.abspath(p) == os.path.abspath(os.path.join(HERE, fn)):
                continue
            if os.path.exists(p):
                assert mine == open(p, 'rb').read(), f"{fn} has drifted from {other}"
                compared += 1
        assert compared >= 1, (f"no sibling {fn} found to compare against - the "
                               f"shared-file audit cannot pass by finding nothing")


def _prompt(scene):
    parts = [block.STYLE, "Rendering rules continued:\n- " + block.NOTEXT,
             block.FRAME,
             "Background: " + scene['bg'] + "\nRender the background in the same flat "
             "style, clearly behind the subject and never competing with it. Keep detail "
             "low and shapes large."]
    parts.append(block.HOST if scene['kind'] == 'host' else block.INSERT)
    if scene.get('figure'):
        parts.append(block.NOMINORS)
    parts.append("The image: " + scene['img'])
    return "\n\n".join(parts) + "\n"


def emit(title, scenes):
    _shared_identical()

    phrases = json.load(open(os.path.join(PROJ, '03-phrases.json')))
    want = [p['frame'] for p in phrases['phrases']]
    got = [s['frame'] for s in scenes]
    assert got == want, (f"scene frames do not match 03-phrases.json\n"
                         f"  doc:    {got}\n  phrases:{want}")

    for s in scenes:
        assert s['kind'] in ('host', 'insert'), f"{s['frame']}: bad kind {s['kind']!r}"
        assert s.get('bg'), f"{s['frame']}: no background declared"
        assert s.get('img'), f"{s['frame']}: no image described"
        p = _prompt(s)
        assert block.NOTEXT in p, f"{s['frame']}: lost the no-text clause"
        assert block.FRAME in p, f"{s['frame']}: lost the 9:16 clause"
        for w in BANNED:
            assert not re.search(r'\b' + re.escape(w) + r'\b', p, re.I), \
                f"{s['frame']}: prompt names {w!r} - describe the role, not the person"
        m = MINOR.search(s['img'])
        assert not m, f"{s['frame']}: image describes a minor ({m.group(0)!r})"
        if s['kind'] == 'insert' and not s.get('figure'):
            assert 'No people in this frame' in p, f"{s['frame']}: insert lost its no-people clause"

    # write the prompts
    for n, s in enumerate(scenes, 1):
        open(os.path.join(HERE, f'prompt-{n:02d}.txt'), 'w').write(_prompt(s))
    json.dump([{'num': n, 'file': s['frame'], 'kind': s['kind']}
               for n, s in enumerate(scenes, 1)],
              open(os.path.join(HERE, 'scenes.json'), 'w'), indent=1)

    # write the scene doc
    rt = phrases['runtime_s']
    hosts = sum(1 for s in scenes if s['kind'] == 'host')
    by_frame = {p['frame']: p for p in phrases['phrases']}
    lines = [
        f"# Scene doc — {title} (Rosabel)", "",
        "Style: **[Style 4 — Rosabel](../../styles/style-4.md)**, Ref A rendering.",
        "Format: **vertical 9:16, 1080x1920, Instagram Reels.**",
        f"Narration: `02-narration.mp3`, {rt:.1f}s. Frames: **{len(scenes)}** "
        f"({hosts} host, {len(scenes) - hosts} insert). Naming `MM-SS.png`.",
        "",
        "**Scene mode: phrase-driven.** A new frame starts at each change of phrase, "
        "taken from `03-phrases.json`, which measures each phrase's true start in the "
        "ElevenLabs character alignment. This is not the fixed grid the Kpop All Day "
        "projects use — the frames are not addressable by arithmetic, so every frame is "
        "verified against the list below before upload rather than by spotting a gap in "
        "the numbering. Where a phrase held longer than about six seconds it was "
        "re-broken in `03-cuts.txt`, which may move boundaries but is audited against "
        "`01-script-tagged.txt` and may never change a word.",
        "",
        "**The CTA is narrated and gets frames.** It is part of the script, not an "
        "editor overlay, so it is rendered and illustrated like every other phrase.",
        "",
        "---", "",
        "## Standing clauses — every frame", "",
        "- **No text of any kind**, and for these scripts that explicitly includes "
        "hieroglyphs, inscriptions and anything that reads as writing on paper, stone or "
        "cloth. The generator will invent them otherwise.",
        "- Reels safe area: subject in the 20%–75% height band; top 15%, bottom 20% and "
        "right 15% clear of anything important.",
        "- Flat cel-shaded, soft shadow pass, canvas grain, matte. Gold is flat warm "
        "yellow-gold with at most one soft highlight — never metallic, chrome or sparkling.",
        "- Inserts carry **no people at all** unless the scene says otherwise; no stray "
        "hands, faces or background silhouettes.",
        "- **No minors in any frame.** Both this reel's siblings and this one mention a "
        "ruler who took the throne as a child; none of them draw one.",
        "- Prompts never name a real historical person. They describe the role or the "
        "object. Audited in `gen/build.py`.",
        "", "---", "", "## FRAMES", "",
    ]
    for n, s in enumerate(scenes, 1):
        ph = by_frame[s['frame']]
        nxt = (phrases['phrases'][n]['start'] if n < len(scenes) else rt)
        lines += [
            f"**{n}. `{s['frame']}`** — starts {ph['start']:.2f}s, holds "
            f"{nxt - ph['start']:.1f}s · *{s['kind']}*", "",
            f"> {ph['spoken_clean']}", "",
            f"- **Background:** {s['bg']}",
            f"- **Image:** {s['img']}", "",
        ]
    open(os.path.join(PROJ, '03-scenes.md'), 'w').write("\n".join(lines) + "\n")
    print(f"{title}: wrote {len(scenes)} prompts, scenes.json and 03-scenes.md "
          f"({hosts} host, {len(scenes) - hosts} insert, {rt:.1f}s)")
