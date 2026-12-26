# -*- coding: utf-8 -*-
"""Reel 2 — "Made By Dying Stars". 14 frames, phrase-driven.

Ten inserts then four host frames: the science is carried entirely by objects
and the lead arrives only for the turn back to the viewer's own necklace. That
is the opposite shape to reel 1 and it is deliberate — nothing in the first
forty seconds of this script is about a person.

The hard part here is not composition, it is keeping a flat storybook style
while drawing space. Every cosmic frame says flat, says how many objects, and
says no glow, no lens flare, no nebula texture, because "space" is the single
strongest pull toward photorealism in the whole Rosabel set.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build

DEEP = ("A flat deep indigo field with slight grain and a scatter of small, plain, "
        "evenly-drawn flat star dots. No nebula texture, no gradients, no glow, no "
        "photographic star field.")

S = [
    dict(frame='00-00.png', kind='insert',
         bg=DEEP,
         img="The Earth as one simple flat circle, centred, drawn as two or three large flat "
             "shapes only — a soft blue ocean field with one or two plain green landmass shapes "
             "and a single thin cream cloud curve. No continents in detail, no city lights, no "
             "atmospheric glow around the rim."),

    dict(frame='00-04.png', kind='insert',
         bg=DEEP,
         img="One ordinary star, small, drawn as a plain flat pale-yellow circle with a single "
             "soft edge, sitting a little above centre with a great deal of empty indigo around "
             "it. Deliberately unimpressive. No rays, no spikes, no flare, no corona."),

    dict(frame='00-07.png', kind='insert',
         bg=DEEP,
         img="Our Sun as one large flat warm-yellow disc filling roughly the middle third of the "
             "frame, with a single soft lighter shape inside it. Still flat, still matte, still "
             "no corona, no rays, no flare. Large and plain rather than bright."),

    dict(frame='00-10.png', kind='insert',
         bg=DEEP,
         img="Two small, very dense spheres close together near the centre, drawn as flat "
             "blue-white circles noticeably smaller than the Sun in the frame before, with one "
             "thin simple curved line arcing between them to suggest they are bound to each "
             "other. Nothing else. No swirl, no accretion disc, no particle trails."),

    dict(frame='00-14.png', kind='insert',
         bg=DEEP,
         img="The same two dense blue-white spheres at the moment they meet, drawn as flat "
             "overlapping circles with a burst of simple straight flat rays radiating outward in "
             "warm gold and white — a hand-drawn starburst shape, not a photograph of an "
             "explosion. Violent in shape, still completely flat and matte. No glow, no bloom, "
             "no smoke, no debris cloud."),

    dict(frame='00-20.png', kind='insert',
         bg="A flat muted slate-grey field with slight grain, a plain lighter band across the "
            "lower third for a ground plane.",
         img="A plain ordinary teaspoon, seen from the side, holding one tiny flat blue-white "
             "sphere that is clearly far too heavy for it — the spoon's handle bends down under "
             "the weight. Behind and to the right, one simple flat mountain silhouette in a "
             "darker grey, drawn small, for scale. No sparkle, no energy lines."),

    dict(frame='00-23.png', kind='insert',
         bg=DEEP,
         img="Twenty or so small flat gold flecks of slightly different sizes, scattered loosely "
             "and unevenly across the whole frame, drifting apart from a sparser centre. Flat "
             "warm gold shapes, no trails, no motion blur, no sparkle."),

    dict(frame='00-26.png', kind='insert',
         bg=DEEP,
         img="The same scattered gold flecks, now far fewer and spread much wider and thinner, "
             "with large stretches of empty indigo between them — the same picture after a very "
             "long time. Quiet and nearly empty."),

    dict(frame='00-28.png', kind='insert',
         bg=DEEP,
         img="A broad flat spiral disc of dust seen at a shallow angle across the middle of the "
             "frame, drawn as two or three large flat dusty-rose and warm-grey bands curving "
             "around a plain pale centre, with small flat gold flecks caught in the bands. One "
             "small simple blue-and-green circle sits within the outer band, a planet gathering. "
             "No glow, no volumetric haze."),

    dict(frame='00-34.png', kind='insert',
         bg="A flat deep night-blue field with slight grain and a few plain flat star dots, and "
            "one simple dark band of low hills across the bottom fifth.",
         img="A single observatory reduced to large flat shapes: a plain pale dome with one "
             "straight dark slit opening, sitting on a simple squat base on the hills. Seen from "
             "slightly below. No telescope detail, no people, no light beams, no signage."),

    dict(frame='00-40.png', kind='host',
         bg="A flat deep slate-blue field with slight grain, carrying the night of the frames "
            "before it without the stars.",
         img="She faces the viewer in three-quarter view, chin lifted very slightly as though she "
             "has just looked up and back down again, calm and a little struck. Her gold earrings "
             "and the fine gold chain are clearly visible."),

    dict(frame='00-44.png', kind='host',
         bg="A flat deep indigo field with slight grain, no stars.",
         img="A closer, softer crop: she is looking down toward the pendant at her collarbone, "
             "eyes lowered, expression quiet. One hand rests lightly over the pendant, fingers "
             "together, nothing articulated."),

    dict(frame='00-47.png', kind='host',
         bg="Bright mood: open warm daylight sky with two or three soft rounded flat clouds, a "
            "clear turn away from the night of every frame before it.",
         img="She faces the viewer with a small, gently pleased smile, shoulders relaxed, the "
             "gold chain catching one soft flat highlight. Warm and unhurried."),

    dict(frame='00-52.png', kind='host',
         bg="A flat warm cream field with slight grain.",
         img="She faces the viewer squarely, centred, open and friendly, a clear warm smile. "
             "Deliberately plain and uncluttered, because the editor lays the save caption over "
             "this frame."),
]

build.emit("Made By Dying Stars", S)
