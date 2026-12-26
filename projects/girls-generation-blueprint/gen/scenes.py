#!/usr/bin/env python3
"""Scene data for girls-generation-blueprint, style-5.

31 beats, one per 2-4 sentences of narration (~10-20s each), grouped from the
62-unit style-3 phrase breakdown in 03-chunks.json by merging consecutive
units up to a ~20s cap. Four branded spans are excluded (the intro, the two
mid-roll CTA units, the sign-off) - same spans the style-3 breakdown already
identified, re-verified against the merged groups rather than assumed. The
comment-engagement beat ("tell me in the comments") gets a frame, matching
house convention (newjeans-optional-floor precedent).

Each entry:
    n       - beat number in the final set (1..31)
    stem    - mm-ss filename stem, from the beat's start time
    start   - start time in seconds (float, from 03-chunks.json)
    text    - the narration this beat covers (for audit/reference only,
              never rendered)
    shot    - one of SHOT_DESCRIPTIONS' keys
    object  - the symbolic object/scene actually painted
    accent  - one of clauses.ACCENT's keys
    accent_note - set only where the accent choice is a judgement call,
              because the editor's 3-category taxonomy doesn't cleanly cover
              this beat; explains the reasoning rather than silently picking
    unresolved - True for an "open question" beat (styles/style-5.md's
              unresolved-image technique), False for a declarative one
    count   - (n_figures, year_note) if this beat depicts the group's
              headcount, else None
    label   - exact literal text to render, else None
"""

BEATS = [
    dict(n=1, stem="00-00", start=0.1,
         text="When a new girl group debuts today... fans overseas. That is the goal. "
              "And almost nobody remembers who wrote it down first.",
         shot="document",
         object=("An aged, unsigned architectural blueprint lying open on a dark wooden table, "
                  "its parchment curling at the corners, charcoal diagram lines across it, and "
                  "the corner where a signature should sit left conspicuously blank."),
         accent="teal",
         accent_note="No category fits cleanly; closest is teal (legacy/memory) since the beat "
                      "is about an unremembered origin, not a system or a conflict.",
         unresolved=True, count=None, label=None),

    dict(n=2, stem="00-16", start=16.6,
         text="Girls' Generation did. Back in 2009, they turned a girl group into something K-pop "
              "had never really had before. Not just a music act. A national brand. "
              "And nearly twenty years later, every girl group is still building from that blueprint.",
         shot="stage",
         object=("The same blueprint from the previous painting, now struck by a shaft of light "
                  "that reveals a glowing golden seal stamping itself into the blank corner. Behind "
                  "it, in the deep background, nine faceless silhouettes stand together on a distant, "
                  "dimly lit stage."),
         accent="cyan", accent_note=None,
         unresolved=False, count=(9, "2009, the group's original lineup"), label=None),

    dict(n=3, stem="00-33", start=33.3,
         text="And one of their records from 2009 stood for three years, until a song that changed "
              "the entire world finally broke it. Stay with me, because that record tells you "
              "exactly how big they got.",
         shot="symbolic",
         object=("A tall carved pillar standing in near-total darkness, a single indistinct glowing "
                  "mark near its top, not legible as any number or letter, the rest of the pillar "
                  "swallowed in shadow. At the very edge of the frame, a long shadow falls across the "
                  "pillar from something unseen and off-frame, taller than anything shown."),
         accent="yellow",
         accent_note="Closest fit is yellow (conflict): a record being challenged is a contest, "
                      "even though this beat isn't conflict in the interpersonal sense.",
         unresolved=True, count=None, label=None,
         noshow=("no horse-riding pose, no dance gesture, no rider silhouette, nothing that "
                  "identifies what is casting the shadow - this beat sets up a later reveal and "
                  "must not show it")),

    dict(n=4, stem="00-53", start=53.5,
         text="So what exactly is the blueprint? It has five parts. And the first one is the song "
              "everybody knows. In January of 2009, Girls' Generation released Gee. Within days, "
              "it was everywhere. It did not just win with fans. It won with everyone.",
         shot="document",
         object=("The blueprint parchment fully unrolled, showing five numbered zones in charcoal "
                  "outline. The first zone is beginning to glow and fill with golden light, a small "
                  "engraved record-disc shape appearing inside it. The other four zones remain dim "
                  "outlines, not yet filled."),
         accent="cyan", accent_note=None,
         unresolved=False, count=None, label="I   II   III   IV   V"),

    dict(n=5, stem="01-11", start=71.1,
         text="Gee spent nine consecutive weeks at number one on KBS's Music Bank, breaking the "
              "previous record of seven weeks. It went on to become the most popular song of the "
              "entire two thousands on Melon, Korea's biggest music platform.",
         shot="close",
         object=("A tall carved wooden chart bearing tally marks, a glowing golden '9' carved near "
                  "the top, and a fainter, shadowed '7' carved just beneath it, crossed through with "
                  "a single dark line."),
         accent="cyan", accent_note=None,
         unresolved=False, count=None, label="9   7"),

    dict(n=6, stem="01-26", start=86.5,
         text="And in 2023, Rolling Stone named it the greatest song in the history of Korean pop "
              "music. That is the first rule of the blueprint. Do not make a hit for your fandom. "
              "Make a hit for the whole country.",
         shot="wide",
         object=("The carved chart pillar from the previous painting, its glowing golden '9' and "
                  "the fainter crossed-through '7' beneath it both still clearly visible on the "
                  "pillar's face, shown together with the five-zone blueprint parchment in one wide "
                  "composition: a laurel wreath descending onto the pillar from above, while a "
                  "large red wax seal presses down directly onto the blueprint's first zone, "
                  "visibly covering and extinguishing the glowing record-disc shape that was there."),
         accent="teal", accent_note=None,
         unresolved=False, count=None, label="I"),

    dict(n=7, stem="01-41", start=101.7,
         text="But a hit song fades. So how do you stay in the public eye when you are not on "
              "stage? That is part two. Be everywhere. By 2010, Girls' Generation had won the "
              "Best Advertising Models award at the Korea Advertising Awards.",
         shot="symbolic",
         object=("A single stage spotlight dimming toward black on an empty stage, while in the far "
                  "background, through a doorway, a second light switches on unexplained - a "
                  "billboard-shaped glow coming alive in the deep darkness."),
         accent="teal",
         accent_note="Closest fit is teal (emotional/legacy): the dominant image is a fading-stage "
                      "mood, not the advertising award itself.",
         unresolved=True, count=None, label=None),

    dict(n=8, stem="01-57", start=117.5,
         text="In 2011, Intel chose them as the face of a new processor line, with a marketing "
              "campaign covering seven Asian countries. Their faces were on products people used "
              "every day, even people who had never bought an album.",
         shot="wide",
         object=("A glowing microchip resting on a dark pedestal, surrounded by the plain silhouettes "
                  "of ordinary household objects - a kettle, a radio, a lamp - arranged across a dark, "
                  "map-like floor with seven small points of light scattered across it."),
         accent="cyan", accent_note=None,
         unresolved=False, count=None, label=None),

    dict(n=9, stem="02-13", start=133.5,
         text="And that changes what a girl group is. Once a company trusts you to sell its "
              "products to the whole country, you are not only a music act anymore. You are a "
              "national brand. And that is why the honorific nickname stuck. The Nation's Girl Group.",
         shot="close",
         object=("A carved medallion resting on the edge of the blueprint parchment, a single "
                  "engraved phrase catching the light."),
         accent="cyan", accent_note=None,
         unresolved=False, count=None, label="THE NATION'S GIRL GROUP"),

    dict(n=10, stem="02-33", start=153.0,
         text="But how did they get the whole country to feel like they knew them? Part three. "
              "Let people see who you are off stage. Second generation idols were the ones who "
              "made variety shows a core part of the job.",
         shot="symbolic",
         object=("A dark theatre curtain pulled slightly aside at one edge, revealing a much warmer, "
                  "brighter, informal room glimpsed through the gap - the contrast between the "
                  "formal dark stage and the warm light behind the curtain."),
         accent="teal", accent_note=None,
         unresolved=False, count=None, label=None),

    dict(n=11, stem="02-48", start=168.9,
         text="Instead of only polished stages, viewers saw them joking, failing, and being "
              "themselves on entertainment shows. Girls' Generation had a string of their own "
              "reality programs from their earliest years. The stage made them stars. The variety "
              "shows made them familiar. And there is a reason that worked so well for this group "
              "in particular. Which brings us to part four. There were nine of them.",
         shot="stage",
         object=("Nine faceless silhouettes gathered in a close, warm huddle of candlelight, "
                  "unlike the distant formal stage shown earlier - close enough now to count."),
         accent="teal", accent_note=None,
         unresolved=False, count=(9, "the group's earliest years, pre-2014"), label=None),

    dict(n=12, stem="03-07", start=187.5,
         text="Fans and critics have pointed to a simple reason why that mattered. Being a nine "
              "member girl group meant almost anybody could find someone they related to. One was "
              "the dancer. One was the face of the ads. One was the funny one on variety. The "
              "group was not one image. It was nine ways in.",
         shot="wide",
         object=("A dark stone wall with nine small lit alcoves set into it, each holding a "
                  "different plain symbolic object - a music note, a product box, a comedy mask, a "
                  "dance shoe, and so on - never a face, never a figure, in any of the nine."),
         accent="cyan", accent_note=None,
         unresolved=False, count=(9, "the group's original nine-member design"), label=None),

    dict(n=13, stem="03-28", start=208.1,
         text="Today that sounds normal. A clear center, a main vocalist, a variety star. But "
              "Girls' Generation is one of the groups that made it the standard. Which brings us "
              "back to that record from the start.",
         shot="close",
         object=("A row of identical, empty modern picture frames hung on a gallery wall, the "
                  "blueprint parchment faintly reflected in each pane of glass."),
         accent="cyan", accent_note=None,
         unresolved=False, count=None, label=None),

    dict(n=14, stem="03-38", start=221.5,
         text="Gee's nine consecutive weeks at number one on Music Bank was not broken by another "
              "girl group. It was not broken by a boy group either. It stood until 2012, when "
              "PSY's Gangnam Style finally took it.",
         shot="symbolic",
         object=("The carved chart pillar from earlier, its golden '9' still glowing, and beside "
                  "it the shape that was only a shadow before now fully emerges: a second painted "
                  "monument bearing a single stylised rearing-horse silhouette motif, generic and "
                  "unnamed, no rider, no face, no likeness of any performer."),
         accent="yellow", accent_note=None,
         unresolved=False, count=None, label=None,
         noshow=("no recognizable likeness of any performer, no rider figure - the horse motif "
                  "alone carries the reference")),

    dict(n=15, stem="03-55", start=235.0,
         text="Think about that. The record Girls' Generation set was only beaten by the song "
              "that made the whole planet do the horse dance. That is how far past normal fandom "
              "they went. But a national brand only proves it is real when it works outside the "
              "nation. So what happened when they took the blueprint overseas?",
         shot="wide",
         object=("A world map painted on parchment, glowing at a single point over the Korean "
                  "peninsula in East Asia, with faint, unfinished light-trails beginning to reach "
                  "outward toward the map's edges, not yet arriving anywhere. The map's continents "
                  "and their relative positions must be geographically accurate, not invented or "
                  "rearranged."),
         accent="cyan", accent_note=None,
         unresolved=False, count=None, label=None),

    dict(n=16, stem="04-14", start=254.6,
         text="Part five. Export it. In 2011, Girls' Generation released their first Japanese "
              "album. In 2012, it became the first album by a Korean girl group to be certified a "
              "million by the Recording Industry Association of Japan.",
         shot="document",
         object=("The same world map, viewed from a closer angle centered on East Asia, with one "
                  "bright, continuous light-trail now fully connecting the Korean peninsula to a "
                  "second glowing point directly over the Japanese archipelago - the trail itself "
                  "clearly visible as an unbroken line of light across the sea between them, not "
                  "just a glow at each end. A large certified-gold medallion is stamped directly "
                  "onto the map at the Japanese point. The map's continents and their relative "
                  "positions must be geographically accurate, not invented or rearranged."),
         accent="cyan", accent_note=None,
         unresolved=False, count=None, label=None),

    dict(n=17, stem="04-30", start=270.3,
         text="In 2013, their song I Got a Boy won Video of the Year at the very first YouTube "
              "Music Awards in New York, beating nominees that included Justin Bieber, Demi "
              "Lovato, and Selena Gomez. And in 2017, Billboard named them the Top K-pop Girl "
              "Group of the Past Decade.",
         shot="close",
         object=("A golden trophy on a grand pedestal in a vast dark hall, several smaller, unlit "
                  "pedestals standing empty around it in shadow."),
         accent="cyan", accent_note=None,
         unresolved=False, count=None, label=None,
         noshow="no names, no likenesses or identifying marks on the empty pedestals"),

    dict(n=18, stem="04-50", start=290.7,
         text="A hit the whole country knows. Faces everywhere. A personality people feel they "
              "know. Roles that give every fan a way in. And a model that travels. That is the "
              "blueprint.",
         shot="document",
         object=("The blueprint parchment, all five zones now glowing - except the fifth, which "
                  "remains dim and unfilled, the only zone not yet complete."),
         accent="teal", accent_note=None,
         unresolved=False, count=None, label="I   II   III   IV   V"),

    # ---- branded span skipped: units 40-41 (mid-roll like/subscribe CTA) ----

    dict(n=19, stem="05-28", start=328.4,
         text="Because here is the complication. Girls' Generation did not build this alone. They "
              "debuted in 2007, the same year as Wonder Girls, whose song Nobody had set the "
              "record for the longest running number one on Mnet's chart.",
         shot="wide",
         object=("Two stone monuments standing side by side in the same shadowed hall, one lit "
                  "slightly ahead of the other - a second monument, unnamed and unlabeled, "
                  "introduced for the first time."),
         accent="yellow", accent_note=None,
         unresolved=True, count=None, label=None),

    dict(n=20, stem="05-46", start=346.8,
         text="Gee tied that record, then broke it. The two groups rose together, and it is fair "
              "to say the second generation of girl groups was built by more than one team.",
         shot="symbolic",
         object=("The same two monuments, one now glowing slightly taller and brighter than the "
                  "other - both still standing, neither toppled or darkened."),
         accent="yellow", accent_note=None,
         unresolved=False, count=None, label=None),

    dict(n=21, stem="05-59", start=359.9,
         text="And being the nation's girl group came with weight. In 2014, the group went from "
              "nine members to eight, after Jessica's departure.",
         shot="close",
         object=("The nine-alcove wall from earlier, now showing eight alcoves still lit and one "
                  "standing empty and dark, its symbolic object removed - handled plainly, with no "
                  "distress imagery, just the one quiet absence."),
         accent="teal", accent_note=None,
         unresolved=False, count=(8, "2014 onward, after the departure"), label=None),

    dict(n=22, stem="06-10", start=370.4,
         text="In an industry where female idols in their mid twenties have been written off as "
              "too old, the pressure to stay the nation's favorite never really lets up. So if the "
              "blueprint was so demanding, why are they still standing?",
         shot="symbolic",
         object=("An hourglass with its sand nearly run out, resting beside the blueprint "
                  "parchment, its glass visibly cracked but still standing upright, unbroken."),
         accent="yellow", accent_note=None,
         unresolved=True, count=None, label=None),

    dict(n=23, stem="06-27", start=387.7,
         text="Because the last part of the blueprint is the one most groups cannot copy. They "
              "never let the group end. Over the years, several members left SM Entertainment, the "
              "company that created them. But Girls' Generation never disbanded.",
         shot="document",
         object=("The blueprint parchment's fifth and final zone, left dim in an earlier painting, "
                  "now igniting with the same golden light as the other four."),
         accent="teal", accent_note=None,
         unresolved=False, count=None, label="V"),

    dict(n=24, stem="06-46", start=406.3,
         text="They came back together for their fifteenth anniversary album in 2022.",
         shot="stage",
         object=("Eight candle-like points of light being lit one by one around a round table in "
                  "the dark, converging into a single warm glow at the centre."),
         accent="teal", accent_note=None,
         unresolved=False, count=(8, "2022, the fifteenth-anniversary reunion"), label=None),

    dict(n=25, stem="06-52", start=412.4,
         text="And now, as their twentieth anniversary approaches in 2027, all eight members have "
              "reunited for a 2027 Season's Greetings package, their first as a full group in "
              "years. Members have said a full group comeback for the anniversary is already in "
              "the works.",
         shot="close",
         object=("The eight-candle table from the previous painting, now fully lit, a calendar "
                  "page in the foreground turning to a single carved numeral."),
         accent="teal", accent_note=None,
         unresolved=False, count=(8, "2027, the current full lineup"), label="2027"),

    dict(n=26, stem="07-08", start=435.1,
         text="And they are not the only SM group from that era still standing.",
         shot="wide",
         object=("A third monument rising in the same hall as the two seen earlier, newly lit, "
                  "the warm candle-glow from the previous painting visible faintly at its base."),
         accent="cyan", accent_note=None,
         unresolved=False, count=None, label=None),

    dict(n=27, stem="07-20", start=440.1,
         text="SHINee debuted just one year later, in 2008, and they are still performing together "
              "almost two decades on. That last generation before K-pop went fully global built "
              "groups that refused to expire.",
         shot="symbolic",
         object=("A plain stone monument standing beside the group's own, both glowing steadily at "
                  "equal height - not a contest this time, two monuments standing together on "
                  "equal footing."),
         accent="teal", accent_note=None,
         unresolved=False, count=None, label=None),

    dict(n=28, stem="07-37", start=457.6,
         text="So why does every girl group still follow Girls' Generation's blueprint? Because "
              "before them, a girl group was a music act.",
         shot="document",
         object=("The blueprint parchment, fully complete and glowing in all five zones, now "
                  "rolled closed and placed inside a glass display case, lit softly from below "
                  "like a museum artifact."),
         accent="cyan", accent_note=None,
         unresolved=True, count=None, label=None),

    dict(n=29, stem="07-46", start=466.6,
         text="After them, it was a national brand, with a song for everyone, a face on every "
              "screen, and a model the rest of the industry still uses.",
         shot="wide",
         object=("The blueprint in its glass case, with many faint glowing threads of light "
                  "extending outward from the case into the surrounding darkness, toward many "
                  "unseen points across the room."),
         accent="cyan", accent_note=None,
         unresolved=False, count=None, label=None),

    dict(n=30, stem="07-58", start=478.1,
         text="New groups change the sound, the styling, the platforms. But the shape of the "
              "dream is still the one Girls' Generation drew. Right now it is Girls' Generation. "
              "And for every girl group that debuts after them, it still is.",
         shot="close",
         object=("Several smaller, newer-looking parchment fragments scattered in the foreground, "
                  "each faintly echoing the same five-zone diagram as the original blueprint, "
                  "still visible glowing softly in its case behind them."),
         accent="teal", accent_note=None,
         unresolved=False, count=None, label=None),

    dict(n=31, stem="08-15", start=495.7,
         text="Now I want to hear from you. Which girl group today do you think follows Girls' "
              "Generation's blueprint the closest? Tell me in the comments.",
         shot="symbolic",
         object=("A blank open ledger page resting beside the glass display case, a pen laid "
                  "across it, waiting."),
         accent="teal",
         accent_note="No category fits a direct-address CTA cleanly; teal (emotional/legacy) is "
                      "the closest of the three for a warm, inviting closing tone.",
         unresolved=True, count=None, label=None),
]

# Independently-authored ground truth for the count audit in gen_scenes.py -
# stated separately from BEATS so the audit isn't just reading its own table
# back (house lesson: "an audit cannot read its own table").
EXPECT_COUNT = {2: 9, 11: 9, 12: 9, 21: 8, 24: 8, 25: 8}

# Beats skipped as branded, kept here only as a record of what was excluded
# and why - matches the style-3 breakdown's own findings for this script.
BRANDED_SKIPPED = {
    "intro": "Welcome to Kpop All Day... to understand why it mattered. (0:46-0:53)",
    "midroll_cta": "If you are a SONE... Next, the part of this story that is not so simple. (5:05-5:28)",
    "signoff": "And if you want to see the SM group... Thanks for watching Kpop All Day. (8:26-8:40)",
}
