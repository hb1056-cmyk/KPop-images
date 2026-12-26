#!/usr/bin/env python3
"""Verify each frame actually depicts ITS OWN scene, by reserved-colour fingerprint.

    bin/check_frames.py <project-dir>

Gemini's turn-scoped download is not reliable: a frame can be saved holding an
EARLIER scene's image, and it happens in batches that report no failures at all.
Position in the download order proves nothing, and a contact sheet will not
catch it either, because every frame looks like a valid frame - just the wrong
one.

So each scene's prompt is read for which reserved colours it REQUIRES and which
it FORBIDS, and the saved PNG is tested for each. A required colour that is
absent, or a forbidden one that is present, means the frame belongs to a
different scene.
"""
import json, os, re, sys
from PIL import Image

def pred(name):
    # MUTED GOLD ~(197,164,86) and WARM OCHRE ~(204,145,60) are genuinely close.
    # They separate on r-g: gold is yellower (small r-g), ochre is more orange.
    # THE GOLD PREDICATE HAD NO LOWER BOUND ON r-g, so it matched GRASS GREEN:
    # a muted green ~(128,160,96) satisfies r>130 is false... but ~(144,176,112)
    # passes r>130, 120<g<210, b<130, g-b>45, and (r-g)<48 is trivially true
    # when g EXCEEDS r. On 2026-11-02 that reported 11.6% UNEXPECTED gold on a
    # frame whose only colour is two green jackets. Gold is yellow-to-orange, so
    # r is at least as high as g; green is the opposite. Third instance of the
    # failure this function's own comments already describe twice - two colours
    # confused because the predicate does not name what separates them.
    # b<150 WAS TRIED AND REVERTED. The disc renders paler on a warm brown
    # ground - ~(200,180,130) against ~(192,160,88) on cream - and widening b
    # to 150 did let that frame through. It ALSO introduced a 9.3% false
    # positive on a shipped project's scene 6, which is a worse trade: a
    # predicate that stops reporting a real absence has stopped being a check.
    # The pale-disc frame was fixed where it belonged instead, by moving it off
    # the hue-adjacent background (docs/prompting.md 28).
    def gold(r,g,b):    return r>130 and 120<g<210 and b<130 and g-b>45 and 0<=(r-g)<48
    # SCARLET RED ~(200,50,45) and WARM OCHRE ~(204,145,60) both satisfy a
    # naive "red" test. They separate on g-b: scarlet is red (g and b close),
    # ochre is orange (g well above b). Yesterday it was gold vs ochre; the
    # lesson repeats - two reserved colours in the same hue family will be
    # confused unless the predicate names what distinguishes them.
    # CORAL RED ~(240,105,85) and SCARLET RED ~(200,55,45) are the SAME hue
    # family and the old scarlet predicate matched both, so a coral project
    # silently had no lead-colour check at all. They separate on GREEN: coral
    # is far lighter (g 85-150), scarlet is deep (g under 85). Sampled from
    # shipped frames rather than guessed.
    # (g-b)>-10 ADDED 2026-11-30, MEASURED. The old predicate had no lower
    # bound on g-b, so DEEP MAGENTA - which can run (160,32,88), g-b=-56 -
    # satisfied it too (r-g=128>70, r-b=72>70, g-b trivially <42, g=32<85).
    # Real SCARLET RED receipt pixels across seven viviz-the-receipt frames
    # measure g-b 8-24, always positive; -10 sits well clear of both.
    def scarlet(r,g,b): return r>120 and r-g>70 and r-b>70 and -10<(g-b)<42 and g<85
    def coral(r,g,b):   return r>200 and 85<g<150 and b<140 and (r-g)>90 and 0<=(g-b)<58
    # DEEP INDIGO WIDENED 2026-11-11, MEASURED. The old bounds (b>85, b-r>30)
    # were tuned to a lighter indigo than the model now draws. On
    # shinee-reference-problem the voice renders it around (48,48,72) to
    # (72,48,96) - a dark blue-purple whose blue channel sits AT OR BELOW the
    # old b>85 floor - so six frames that plainly contain the jacket reported
    # 0.00% and a seventh passed only because 2.9% of its pixels happened to
    # land one bucket higher. A check that passes on a sliver is not a check.
    #
    # The new bounds were taken from the gap, not reasoned: across 93 frames,
    # the 51 that REQUIRE indigo measure up to 45.0% and the 42 that FORBID it
    # measure at most 0.63%, so the separation is two orders of magnitude.
    # g<130 keeps it clear of PEARL AQUA (g>140); b-g>14 and b-r>18 keep it
    # clear of CHARCOAL (all three channels within 22) and of GRASS GREEN
    # (g above b); b>60 keeps it off black outlines. Regression-tested
    # byte-identical on bts-not-everyone-can, the other project with an indigo
    # cast.
    # r<130 WAS LOOSE ENOUGH TO MATCH SLATE BLUE, discovered 2026-11-30 when
    # viviz-the-receipt put Taemin (indigo) and CBX/INB100 (slate) in the same
    # project for the first time. SLATE BLUE's real jacket pixels there measure
    # r 88-112; DEEP INDIGO's real jacket pixels (both there and in the
    # (48,48,72)-(72,48,96) range this file already measured for
    # shinee-reference-problem) top out at r=72. r<85 sits in that gap -
    # regression-tested byte-identical on bts-not-everyone-can and
    # shinee-reference-problem, the two prior indigo-cast projects.
    def indigo(r,g,b):  return b>60 and b-r>18 and b-g>14 and r<85 and g<130
    def grass(r,g,b):   return g>85 and g-r>30 and g-b>30
    def aqua(r,g,b):    return b>140 and g>140 and r<g-25 and r<b-25
    def magenta(r,g,b): return r>110 and b>75 and r-g>55 and b-g>25 and not (b<g)
    # g<180 added 2026-11-30, MEASURED. PEARL AQUA BLUE's real pixels (the
    # gavel-and-scale, present in nearly every viviz-the-receipt frame) run
    # g,b 200-216 - much paler than MUTED TEAL's real jacket pixels there
    # (g,b 144-160, beat 51) - and the old bound let aqua's edge-blend pixels
    # satisfy teal too, reporting UNEXPECTED MUTED TEAL at up to 81% on frames
    # with no teal at all. g<180 sits in the measured gap. Regression-tested
    # byte-identical on every prior MUTED TEAL project with real frames
    # (bts-not-everyone-can, key-second-stage, jennie-borrowed-cool,
    # seventeen-paid-for-gaze, shinee-reference-problem).
    def teal(r,g,b):    return g>80 and b>80 and g<180 and g-r>18 and b-r>12 and abs(g-b)<60
    # WARM OCHRE vs WARM BROWN, SEPARATED 2026-11-18, MEASURED. The old
    # (g-b)>45 floor matched ordinary warm brown, which is a FREE clothing
    # colour and the pinned colour of several props (a stage, a doorway, a
    # game board). On lee-soo-man-return that reported UNEXPECTED WARM OCHRE
    # at 6-10% on five frames whose pictures were entirely correct - a brown
    # doorway, brown trousers, a brown board. Fourth instance of this file's
    # recurring failure: two colours in one hue family confused because the
    # predicate does not name what separates them.
    #
    # They separate on g-b, the same axis that already separates scarlet from
    # ochre. Ochre is yellower: sampled on this project, brown runs
    # (144,96,40)-(176,128,80), g-b at most 63; intended ochre runs
    # (192,144,56)-(208,160,80), g-b 72-88. Across the two shipped projects
    # that use ochre, 98.8% and 98.0% of ochre pixels sit at g-b >= 64, so a
    # floor of 60 keeps a 4-point margin over brown and discards ~1-2% of the
    # thinnest ochre tail. Regression-tested byte-identical on both.
    def ochre(r,g,b):   return r>140 and 95<g<190 and b<125 and (r-g)>40 and (g-b)>60
    # r>80 added for the same reason and from the same measured gap as
    # indigo's r<85 above: without it, DEEP INDIGO's dark jacket pixels
    # (r 32-72) satisfied this predicate too on viviz-the-receipt's Taemin
    # frames. CBX/INB100's real slate pixels there measure r 88-112.
    # r<120 (narrowed from 165) added 2026-12-02, MEASURED. A sky-blue
    # background's own grain/anti-aliasing satisfied the old wide ceiling on
    # shinee-idol-of-idols (no slate cast at all in those frames, confirmed
    # by eye): real slate JACKET pixels there measure r 96-112; the sky-blue
    # noise measures r 128-152. 120 sits in that gap and still clears every
    # measured real slate sample in both projects that use this colour.
    def slate(r,g,b):   return b>95 and b-r>25 and b-g>8 and 80<r<120
    def charcoal(r,g,b):
        return abs(r-g)<22 and abs(g-b)<22 and 55<r<150
    return {'MUTED GOLD':gold,'DEEP MAGENTA':magenta,'MUTED TEAL':teal,
            'WARM OCHRE':ochre,'SLATE BLUE':slate,'CHARCOAL GRAPHITE GREY':charcoal,
            'SCARLET RED':scarlet,'CORAL RED':coral,'DEEP INDIGO':indigo,'GRASS GREEN':grass,
            'PEARL AQUA BLUE':aqua}[name]

def modal(px,W,H,step=4):
    """The background colour. These frames are full-bleed, so the single most
    common quantised colour IS the background."""
    import collections
    c=collections.Counter()
    for y in range(0,H,step):
        for x in range(0,W,step):
            r,g,b=px[x,y]; c[(r//16,g//16,b//16)]+=1
    (r,g,b),_=c.most_common(1)[0]
    return r*16+8, g*16+8, b*16+8

def frac(px,W,H,test,step=3,bg=None):
    """Fraction of NON-BACKGROUND pixels matching a predicate.

    Testing every pixel meant a soft coral background scored 97% "scarlet red"
    and every bluish ground scored as a jacket that does not exist in this
    project. Excluding pixels near the modal colour removes that entirely.
    """
    n=t=0
    for y in range(0,H,step):
        for x in range(0,W,step):
            r,g,b=px[x,y]
            if bg and abs(r-bg[0])<34 and abs(g-bg[1])<34 and abs(b-bg[2])<34:
                continue
            t+=1
            if test(r,g,b): n+=1
    return n/t if t else 0.0

MARKS = {
    # A tuple, not a bare string: shinee-idol-of-idols puts MUTED GOLD on a
    # JACKET ('MUTED GOLD jackets'), sharing no substring with the disc
    # phrasing other projects use. 'MUTED GOLD jacket' (singular) covers the
    # plural too. See mark_in() below for how a tuple mark is checked.
    'MUTED GOLD':   ('MUTED GOLD discs', 'MUTED GOLD jacket'),
    'DEEP MAGENTA': 'DEEP MAGENTA jacket',
    # Singular, not plural: 'MUTED TEAL jackets' never matched a solo-cast
    # project (viviz-the-receipt's Younha is one figure), and the singular is
    # a substring of the plural anyway so this is safe for every prior project.
    'MUTED TEAL':   'MUTED TEAL jacket',
    'WARM OCHRE':   'WARM OCHRE jacket',
    'SLATE BLUE':   'SLATE BLUE jacket',
    'SCARLET RED':  'SCARLET RED jacket',
    'CORAL RED':    'CORAL RED jacket',
    'DEEP INDIGO':  'DEEP INDIGO jacket',
    'GRASS GREEN':  'GRASS GREEN jacket',
    'PEARL AQUA BLUE': 'PEARL AQUA BLUE',
}

def mark_in(mark, text):
    """A MARKS value is usually one phrase, but a colour used on a jacket in
    one project and an object in another (no shared substring) needs more
    than one - stored as a tuple, checked here with 'any'."""
    return any(m in text for m in mark) if isinstance(mark, tuple) else mark in text

# charcoal appears via several objects, so look for any of them.
# THE LIST HAS TO GROW WITH THE PROJECTS. A charcoal object that is not named
# here is a charcoal object this script does not require, so a frame drawing
# only that object has its company colour unchecked - the same shape of hole as
# the missing CORAL RED predicate on 2026-10-30, where the printed cast line was
# the only hint. The ring and the loop are jennie-borrowed-cool's emblems.
CHARCOAL_OBJECTS = ('CHARCOAL GRAPHITE GREY building', 'CHARCOAL GRAPHITE GREY slab',
                    'CHARCOAL GRAPHITE GREY paper', 'CHARCOAL GRAPHITE GREY ring',
                    'CHARCOAL GRAPHITE GREY loop', 'CHARCOAL GRAPHITE GREY disc',
                    'CHARCOAL GRAPHITE GREY tray', 'CHARCOAL GRAPHITE GREY ground line',
                    # viviz-the-receipt's Big Planet Made / One Hundred nested
                    # buildings: 'agency building' and the umbrella/tower shapes
                    # that describe the larger structure, none of which are a bare
                    # contiguous "...GREY building" substring.
                    'CHARCOAL GRAPHITE GREY agency', 'CHARCOAL GRAPHITE GREY tower',
                    'CHARCOAL GRAPHITE GREY corporate-tower',
                    'CHARCOAL GRAPHITE GREY umbrella-shaped')

# MARKS maps MUTED GOLD to the PLURAL 'MUTED GOLD discs', so a frame drawing a
# SINGLE gold disc had the accent colour unchecked - which in bts-not-everyone-can
# is most of the set, because the device is one disc and two trays. Same shape of
# hole as CHARCOAL_OBJECTS above, so it gets the same shape of fix. The plural is
# a superstring of the singular, so this subsumes the MARKS entry rather than
# conflicting with it.
GOLD_OBJECTS = ('MUTED GOLD disc', 'MUTED GOLD round coin disc')

# WARM OCHRE's MARKS entry is 'WARM OCHRE jacket', so a project whose ochre
# lives on an OBJECT rather than a garment had the colour required in no frame
# and tested in none - seventeen-paid-for-gaze's device is a large ochre circle
# and nobody in it wears ochre at all. Third instance of the hole that
# CHARCOAL_OBJECTS and GOLD_OBJECTS already patch one colour at a time, so the
# three are now one table instead of three branches.
# 'WARM OCHRE upright post' is shinee-reference-problem's device. Same shape of
# entry as the circle above and for the same reason: nobody in that project
# wears ochre either, so without it the accent would be required in no frame.
# The two needles are deliberately different objects rather than one loose
# 'WARM OCHRE' - a bare colour match would require the accent in any frame whose
# prose happened to mention it, including the frames whose NOOBJ() variant says
# in as many words that nothing in them is that colour.
OCHRE_OBJECTS = ('WARM OCHRE circle', 'WARM OCHRE upright post',
                 'WARM OCHRE pipe', 'WARM OCHRE coin disc',
                 'WARM OCHRE round coin disc', 'WARM OCHRE discs')

# lee-soo-man-return's accent lives on a money PIPE between two buildings and on
# stacks of COIN DISCS, and nobody in that project wears ochre either, so the
# same hole would have opened a fourth time. Four needles rather than one loose
# 'WARM OCHRE' for the reason stated above: a bare colour match would require
# the accent in any frame whose prose merely mentions it, including the frames
# whose NOOBJ() variant says in as many words that there is no pipe and there
# are no coins in them.
# viviz-the-receipt's thematic hinge object is the receipt/settlement-statement
# paper slip, never a garment, so SCARLET RED needs the same object-table
# treatment as gold and ochre above rather than the jacket-only MARKS entry.
SCARLET_OBJECTS = ('SCARLET RED rectangular',)

# shinee-idol-of-idols' ranking/citation evidence devices - CORAL RED's
# MARKS entry is jacket-only, never a garment in this project.
CORAL_OBJECTS = ('CORAL RED ranked-scroll', 'CORAL RED ranking-list-board',
                  'CORAL RED three-step podium')

# Colours whose presence is established by an OBJECT rather than by a garment.
# Charcoal is deliberately absent: it has no MARKS entry, so it can never enter
# CAST, and a charcoal entry here would start reporting grey anti-aliasing as an
# unexpected company colour on every frame that draws no charcoal object.
OBJECT_COLOURS = {'MUTED GOLD': GOLD_OBJECTS, 'WARM OCHRE': OCHRE_OBJECTS,
                   'SCARLET RED': SCARLET_OBJECTS, 'CORAL RED': CORAL_OBJECTS}

# Colours that only ever appear on a small prop, and their own thresholds.
# Measured, not guessed: present = 0.56-1.16% of frame, absent = 0.02%.
SMALL_OBJECT_COLOURS = {'MUTED GOLD'}
SMALL_HI, SMALL_LO = 0.004, 0.0015

def main():
    proj = os.path.abspath(sys.argv[1])
    sys.path.insert(0, os.path.join(proj, 'gen'))
    import scenes
    stem = {w['n']: w['stem'] for w in json.load(open(os.path.join(proj,'03-chunks.json')))['windows']}
    d = os.path.join(proj, 'images')
    # thresholds: present if above HI, absent if below LO; between is inconclusive
    HI, LO = 0.012, 0.002
    # Derive the cast from the scene text. Hardcoding one project's cast made
    # every bluish pixel in a project that has no blue jacket read as a
    # violation of a colour nobody in it wears.
    alltext = " ".join(r[-1] for r in scenes.S)
    CAST = [c for c, mark in MARKS.items()
            if (mark_in(mark, alltext)
                or any(o in alltext for o in OBJECT_COLOURS.get(c, ())))
            and c != 'PEARL AQUA BLUE']
    print("cast in this project:", CAST)
    bad, unsure, skipped = [], [], []
    # scenes.S is (n, label, body) in some projects and (n, body) in others
    for row in scenes.S:
        n, body = (row[0], row[-1])
        comp = body.split('EVERY FIGURE IS BUILT')[0].split('EVERY OBJECT IS DRAWN')[0]
        comp = comp.split('background.',1)[-1].split('background with no people in it at all.',1)[-1]
        need = {c for c, mark in MARKS.items() if mark_in(mark, comp)}
        if any(o in comp for o in CHARCOAL_OBJECTS):
            need.add('CHARCOAL GRAPHITE GREY')
        for _c, _objs in OBJECT_COLOURS.items():
            if any(o in comp for o in _objs):
                need.add(_c)
        path = os.path.join(d, stem[n]+'.png')
        if not os.path.exists(path):
            # A partial set is worth checking: the run that generates the rest
            # should not have to wait for a verdict on what is already here.
            skipped.append(n)
            continue
        im = Image.open(path).convert('RGB')
        W,H = im.size; px = im.load()
        bg = modal(px,W,H)
        seen = {}
        for c in list(MARKS) + ['CHARCOAL GRAPHITE GREY']:
            seen[c] = frac(px,W,H,pred(c),bg=bg)
        for c in need:
            # A SMALL PINNED PROP CANNOT BE JUDGED ON A JACKET'S AREA. HI and LO
            # are tuned to a figure wearing a colour, which covers a percent or
            # two of the frame. bts-not-everyone-can's device is a single small
            # disc: on the thirteen frames where it is plainly present it
            # measures 0.56-1.16%, i.e. UNDER the 1.2% "present" bar, so every
            # correct frame came back 'faint' and the signal was useless. The
            # frames that genuinely lack it measure 0.02%, a gap of more than an
            # order of magnitude, so the prop gets its own pair of thresholds
            # taken from that gap rather than from the jacket numbers.
            hi, lo = (SMALL_HI, SMALL_LO) if c in SMALL_OBJECT_COLOURS else (HI, LO)
            if seen[c] < lo:
                bad.append((n, 'MISSING', c, round(seen[c]*100,3)))
            elif seen[c] < hi:
                unsure.append((n, 'faint', c, round(seen[c]*100,3)))
        # a CAST colour that is present but not called for is the stronger signal
        # A background that is hue-adjacent to a cast colour will always leak
        # some matching pixels at anti-aliased edges, however well the modal
        # colour is excluded. Soft coral reads as scarlet red; that is exactly
        # why the scene audit refuses to put the scarlet figure on it. So skip
        # the unexpected-colour test for any cast colour whose own clash family
        # contains this frame's background.
        CLASH = {
            'SCARLET RED':  ('SOFT CORAL', 'WARM TERRACOTTA', 'CHOCOLATE BROWN'),
            'CORAL RED':    ('SOFT CORAL', 'WARM TERRACOTTA', 'SAND BEIGE', 'WARM TAUPE'),
            'DEEP INDIGO':  ('DEEP NAVY BLUE', 'DEEP PLUM', 'DEEP TEAL'),
            'GRASS GREEN':  ('MUTED OLIVE GREEN', 'DEEP TEAL'),
            # SAND BEIGE and WARM TAUPE WERE ADDED HERE ON 2026-11-08 AND REVERTED
            # THE SAME DAY, which is worth more than the entry would have been.
            # The reasoning was plausible - ochre needs r-g>40 and g-b>45, and a
            # warm ground sits near that - but it was NOT MEASURED, and the
            # first set it ran against proved it wrong twice over. Measured:
            # frames that draw the ochre circle score 19.4-82.8% of frame;
            # frames that do not score 0.00-0.95%. There is no anti-aliasing
            # leak at this hue to defend against. Worse, the taupe entry
            # immediately CONCEALED A REAL DEFECT: scene 76 had drawn a circle
            # its prompt never asked for, at 22.2% of frame, and the suppression
            # meant it was not reported while scene 1 - the identical defect on
            # a cream ground - was. A CLASH entry stops a colour being checked
            # on a whole family of backgrounds, so it needs the same measured
            # gap any threshold does. Do not add one on reasoning alone.
            'WARM OCHRE':   ('GOLDEN YELLOW', 'SOFT BUTTER YELLOW', 'WARM TERRACOTTA'),
        }
        # Even after g<180 above, MUTED TEAL's predicate is still the
        # loosest-shaped of the set (no object at this hue has a sharp
        # directional bias the way scarlet/indigo/magenta do), so pencil-grain
        # edge noise from PEARL AQUA BLUE still leaks a few percent on frames
        # that draw no teal at all. Measured on viviz-the-receipt: the one
        # frame that NEEDS teal (beat 51, Younha's jacket) reads 13.3%; the
        # noisiest frame that does NOT measures 6.65%. 9% sits in that gap.
        # Every other cast colour keeps the original 5% bar.
        UNEXPECTED_THRESH = {'MUTED TEAL': 0.09}
        # THIS REGEX NEVER MATCHES, discovered 2026-12-02. It was written for
        # an older "on an ALL-CAPS NAME background" phrasing; every project at
        # least since bts-exo-doors (and viviz-the-receipt, and this one)
        # actually says "background is a flat pale/soft <name> field" in
        # lowercase, so framebg is '' and CLASH is a no-op for every project -
        # it has not suppressed a single frame since whichever project last
        # used the old phrasing. NOT fixed here: every project currently
        # shipped was verified clean (or with known, separately-investigated
        # findings) under CLASH being inert, so making five dormant entries
        # live in one pass, on every project at once, with no per-project
        # re-verification, is a bigger and less legible change than this
        # project's own SLATE BLUE/SKY BLUE collision needs. That one is
        # fixed below the same way MUTED TEAL vs PEARL AQUA BLUE was fixed on
        # viviz-the-receipt: a measured predicate tightening, scoped to the
        # one project that needs it, regression-tested the same way.
        import re as _re
        _m = _re.search(r'on an? ([A-Z][A-Z ]+?) background', body)
        framebg = _m.group(1).strip() if _m else ''
        for c in CAST:
            if framebg in CLASH.get(c, ()):
                continue
            if c not in need and seen[c] > UNEXPECTED_THRESH.get(c, 0.05):
                bad.append((n, 'UNEXPECTED', c, round(seen[c]*100,3)))
    # Report what was actually read. "67 checked" on a 41-frame set is the kind
    # of clean result that is worse than no result at all.
    print(f"scenes checked: {len(scenes.S) - len(skipped)} of {len(scenes.S)}")
    if skipped:
        print(f"NOT YET GENERATED ({len(skipped)}): {skipped}")
    print(f"\nMISMATCHES ({len(bad)}):")
    for row in bad: print("   ", row)
    print(f"\ninconclusive, worth an eye ({len(unsure)}):")
    for row in unsure: print("   ", row)
    print("\nscenes to regenerate:", sorted({r[0] for r in bad}))

if __name__ == '__main__':
    main()
