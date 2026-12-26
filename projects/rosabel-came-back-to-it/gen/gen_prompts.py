# -*- coding: utf-8 -*-
"""Reel 1 — "We Came Back To It". 9 frames, phrase-driven.

Host at the top and the turn, inserts for the history in between. The frame
that carries the gold-dotted-teeth line is the only one in any of the three
reels with a person who is not the lead, and it is drawn as a role — a
pre-colonial chieftain — never as the named ruler, who the fact-check notes was
Rajah Siagu of Butuan-Calagan rather than anyone in Cebu.

The chronicler frame is a trap: the script says he *wrote*, and a page is
exactly where the generator wants to put invented script. The page is specified
blank twice over, here and in the standing no-text clause.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build

S = [
    dict(frame='00-00.png', kind='host',
         bg="A single flat field of warm cream with a slight paper grain. No objects, no horizon.",
         img="She faces the viewer in three-quarter view, calm and warm, chin level, a small "
             "unhurried smile. Her gold earrings and the fine gold chain at her collarbone are "
             "clearly visible against the plain top. Nothing else in frame."),

    dict(frame='00-05.png', kind='insert',
         bg="A flat muted slate-blue field split by one simple horizon band of deeper blue-grey, "
            "the sea reduced to a single flat shape.",
         img="A single small sixteenth-century sailing ship in flat silhouette, three masts and "
             "plain square sails, sitting low on the horizon band toward the left of the frame. "
             "Large empty sky above it. No crew, no detail in the rigging, no flags."),

    dict(frame='00-10.png', kind='insert',
         bg="A flat muted terracotta field with slight grain.",
         img="An open leather-bound journal lying flat, seen slightly from above, with a simple "
             "quill resting diagonally across it and a small closed inkpot beside it. BOTH PAGES "
             "ARE COMPLETELY BLANK — no writing, no lines, no ink marks, no smudges, nothing that "
             "reads as script of any kind. Large empty space around the book."),

    dict(frame='00-14.png', kind='insert', figure=True,
         bg="A flat deep sage-green field with slight grain.",
         img="One adult man in three-quarter profile from the chest up, a pre-colonial Philippine "
             "chieftain: dark hair, bare shoulders with a simple woven cloth draped across one, "
             "and LARGE flat gold disc earrings at both ears, drawn as big simple warm-gold "
             "circles. Heavy flat gold beads at his throat. He is calm and dignified, lips parted "
             "in a small closed smile with two or three tiny flat gold dots on the front teeth — "
             "drawn simply and gently, not a grin, not grotesque, not a grimace. One figure only."),

    dict(frame='00-18.png', kind='insert',
         bg="A flat warm cream field with slight grain.",
         img="A handful of plain gold ornaments — two flat disc earrings, three simple bangles and "
             "a short string of round gold beads — left lying loosely and casually on a plain "
             "woven reed mat, as everyday things are left out rather than put away. Flat shapes, "
             "soft shadow, generous empty space. No box, no case, no cloth, no display stand."),

    dict(frame='00-20.png', kind='insert',
         bg="A flat dusty-rose field with slight grain.",
         img="A close, simple crop of one adult forearm and wrist resting on the edge of a woven "
             "reed mat, with three plain flat gold bangles on the wrist. The arm enters from the "
             "lower left and the hand is out of frame, so no fingers are drawn. Nothing else in "
             "the picture."),

    dict(frame='00-22.png', kind='host',
         bg="A flat slate-blue field with slight grain.",
         img="A closer crop than the opening frame: head and shoulders, looking straight at the "
             "viewer, steady and quietly certain, no smile. Her gold earring catches one soft "
             "flat highlight."),

    dict(frame='00-24.png', kind='host',
         bg="Bright mood: open warm daylight sky with two or three soft rounded flat clouds and "
            "one simple low band of foliage shapes along the bottom. Hopeful, uncluttered.",
         img="She is turned slightly away and looking off to the left, one hand raised lightly to "
             "touch her gold earring, with a small warm smile — the turn in the script. Hand kept "
             "simple, fingers together, no articulated knuckles."),

    dict(frame='00-26.png', kind='host',
         bg="A flat warm cream field with slight grain, the same background as the opening frame "
            "so the reel closes where it started.",
         img="She faces the viewer squarely, centred, open and friendly, both shoulders level, a "
             "clear warm smile. Gold earrings and chain clearly visible. Deliberately plain and "
             "uncluttered, because the editor lays the follow caption over this frame."),
]

build.emit("We Came Back To It", S)
