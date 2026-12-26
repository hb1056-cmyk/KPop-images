# Stage 1 fact-check — "Seventeen Fans Paid to Decide Who Gets Seen"

## Repeat-subject diff — CLEAN ON SUBJECT, NOT CLEAN ON MECHANISM

Ran against every `projects/*/00-source.md`, `projects/*/01-script.txt` and
`scripts/*.txt`.

**SEVENTEEN has never been covered.** Every hit for "seventeen" across the repo
is the number (two thousand seventeen, seventeen years, the seventeenth). No hit
at all for carat, pledis, joshua or woozi. The group is new to this channel.

**But protest trucks at HYBE are not.**
`projects/dating-silence-dividend` ("K-pop's Dating Rule Was Never About
Morality", 81 scenes, August 2026) spends roughly a third of its runtime on
them:

- Karina's truck at SM in February two thousand twenty-four, quoted at length;
- Jungkook's trucks at HYBE in December two thousand twenty-five, quoted at
  length, **including the observation that they were "presented as coming from
  the whole fandom when they weren't"** — which is this draft's closing
  argument, already delivered;
- a reserved cast colour, **CORAL RED, assigned to the protest truck itself**,
  which appears in four frames, one of them twice over;
- a signature frame: **the LED panel drawn alone, filling most of the frame,
  with rows of thick black lines standing in for text** (scenes 60, 61).

So this is a sibling on mechanism, not on subject or event. That video's thesis
is the economics of silence around dating; trucks are its evidence. This one's
thesis is who is permitted to be looked at; the trucks are the subject. The
separation is real but it will not survive a rewrite, so it is enforced
mechanically in `gen/gen_scenes.py`:

1. the build greps `01-script.txt` for the sibling's **argument terms** (silence
   dividend, dating ban, cost center, renewable asset, Karina, Lee Jae-wook,
   Jungkook, Winter, Winkook) and refuses to build on a hit;
2. the sibling's **visual property** is banned from the authored prose: coral in
   any form, and the panel-drawn-alone composition. The truck here is never
   coral and its screen is never the sole subject of a frame;
3. a tripwire asserts the sibling's files still exist, so a later reader cannot
   fail to find them.

The device was then chosen under that constraint. See `gen/clauses.py`.

---

## THE CENTRAL CORRECTION — the draft's two best quotes are not truck screens

The draft presents these as messages on the screens:

> One message read: "Ignoring the fans' demands = disqualified idols." Another
> warned that the group could fall from stadiums back to the basement.

Neither is sourced to a truck.

Both come from **a single X post by @_lia0019 dated the twenty-seventh of
October two thousand twenty-six**, translated on a fan aggregator
(pannchoa, rendering a theqoo thread). The aggregator reproduces the Korean
("팬 요구 무시 = 아이돌 실격"; "백댄서 관련 문제를 계속 목인하다간 스타디움에서
지하실로 떨어진다") but does not say the lines appeared on a truck. Fashion
Times, the only outlet to touch the first of them, **paraphrases rather than
quotes** it: "a translated message warned that ignoring fans' requests would
amount to failing supporters." The Korea Herald, the only mainstream outlet on
the story, does not carry either line.

This is the same provenance level as the Japan-submissions claim cut from the
previous project: one social post, aggregated, uncorroborated.

**The draft's beat survives, because the truck photographs carry harder lines.**
The aggregator also reproduces four messages as photographs, and one of them is
independently confirmed by the Korea Herald, which is what gives the image set
corroboration the lone tweet lacks:

| message | sourcing |
|---|---|
| "Why did fans buy concert tickets? To see Seventeen, not backup dancers." | **Korea Herald, quoted directly** |
| "Staff members are not artists. Stop blurring the lines and overstepping boundaries." | **Korea Herald, quoted directly.** The aggregator's photo translation of the same screen reads "Staffs aren't artists. Stop blurring your identity and crossing the line" — the same screen, two translations, which is the corroboration |
| "Attention seeking backdancer team OUT / Backdancer outfit, styling, hair / prohibit backup dancers from stealing excessive attention" | photograph, aggregator translation |
| "If you're an idol, debut, if you're a backdancer, just stay at the back. If you can't even keep your position, then [expletive] off" | photograph, aggregator translation |
| "Do you want to revert back to the Incheon side's basement?" | photograph, aggregator translation |

So the "basement" line **is** real and **is** on a screen; it is a taunt about
Incheon, not a warning about stadiums, and it is sharper than the draft's
version. The script uses the photographed lines and attributes the
disqualified-idols line to circulating protest posts rather than to a screen.

## THE BIGGEST THING THE DRAFT IS MISSING

The protesters stated the paid-for gaze themselves, in English, on a display:

> **"LOVE for staffs & dancers. MONEY from CARATS. FAME on SEVENTEEN."**

Fashion Times places this on an English-language display among the protest
material; the aggregator has the same words inside the X post. The two disagree
on whether it was a screen or a caption, so the script says "one of the
messages that circulated with the protest" rather than naming the surface. It is
the thesis of the video written by the people it is about, and the draft does not
have it.

## THE SECOND BIGGEST — the shield and the weapon were in the same week

The draft's structure is "2025 shield, 2023 weapon, two years apart." The real
version is tighter by two orders of magnitude.

While the dancer trucks were being photographed on the twenty-sixth and
twenty-seventh of October, **a second Seventeen truck campaign was running at
the same building**: fans demanding PLEDIS act on the cyberbullying of Woozi.
Topstarnews has it outside HYBE on the twenty-ninth and thirtieth of October and
back for a third day on the second of November.

So the same fandom had a shield truck and a weapon truck on the same street in
the same week. And **Woozi enlisted in September two thousand twenty-five and is
not due out until March two thousand twenty-seven** — he is not on the stage the
other protest is about.

## OTHER CORRECTIONS

- **"neither HYBE nor Pledis has made a public statement" — no longer true.**
  On the second of November two thousand twenty-six PLEDIS posted a Weverse
  notice on legal action over infringement of artists' rights: monitoring
  malicious posts, collecting evidence, and civil and criminal action where
  illegality is established, with no leniency or settlement over abuse of the
  member in military service. It covers Seventeen as a whole and says nothing
  about the dancer trucks, and it does not confirm the individual complaint the
  fandom asked for. The claim is rescoped rather than dropped, because the
  silence that matters to the argument is the silence about the dancers.

- **The 2025 truck was not purely a shield.** Reported in June two thousand
  twenty-five, and the grievance fans led with was the long wait for physical
  copies of the album, alongside the company's inaction against defamers. One
  screen warned that the next truck would park outside the shareholders'
  meeting. The draft's "that truck was a shield" reading survives, but it was
  also a consumer complaint, and saying so is what keeps the contrast honest.

- **The 2023 Joshua truck: cut "alleged lip-syncing."** August two thousand
  twenty-three, over alleged dating. No source supports a lip-syncing
  allegation. Sources also split on whether the truck stood at PLEDIS or at
  HYBE's building in Yongsan, so the script says "the company's headquarters."
  PLEDIS never confirmed or denied the relationship, and counter-campaigns ran
  under hashtags defending him.

- **"aimed at their outfits and their bodies" — narrowed.** Criticism of
  clothing, hair and styling is well sourced. The only claim about a dancer's
  body is an allegation that she performed without a bra, and Fashion Times
  states plainly that the claims "have not been established as facts" and that
  "the available reporting does not establish that the dancer violated any dress
  code." The specific allegation is out. The gendered pattern stays, because it
  is sourced: Fashion Times' own headline is "Female Dancers Under Attack," and
  a forum commenter says complaints about the female dancers were the most
  severe.

- **"Even their agency describes them as a self-producing group" — unsourced as
  written.** The description is near-universal in the press and on reference
  sites, but I could not find PLEDIS's own wording for it. Replaced with what is
  checkable: the group is routinely described as self-producing, and the debut
  EP carried five songs written by the members. The script also stops short of
  claiming the members staged these particular performances, which no reporting
  establishes.

- **The dating rumour member stays unnamed.** Reporting names him. Nothing is
  confirmed. Naming him in order to say we will not speculate is the
  speculation, so the draft's choice to leave him out is kept deliberately.

- **Who paid is unknown, and the nationality claim is not imported.** Fashion
  Times hedges the Chinese-fandom attribution ("the identities of the organisers
  and the extent of their involvement have not been independently established");
  the aggregator asserts it in a headline its own body never supports. No source
  gives a truck count, a cost for this campaign, or a payer. The draft does not
  claim any of it and the script keeps it that way.

- **The hashtag is confirmed**, by the Korea Herald's own account:
  #SEVENTEEN의_무대에_백댄서는_필요없다, glossed in English as
  "#SEVENTEEN_Doesnt_Need_Backup_Dancers_On_Stage." The draft's translation is
  accurate.

- **Location.** The Korea Herald's photo caption puts a truck outside HYBE's
  headquarters in Yongsan-gu; Fashion Times notes the precise location was not
  independently verified. Yongsan is used, with the Herald as the source.

- **The "some Koreans partly agreed" beat is real** and the forum material is
  more specific than the draft: dancers positioned in front of members in some
  performances, styling "way too flashy," dancers dyeing their hair "like they
  were idols," outfits similar to the group's.

## UPGRADES FOUND

- **The dancers-as-artists beat gets names.** Mnet's *Street Woman Fighter*
  (two thousand twenty-one) is the show the Korea Herald credits with raising
  dancers' profiles. Gabee, leader of the crew La Chica, has become a
  variety-show regular. Emma, another contestant, debuted in two thousand
  twenty-four in the seven-member group Badvillain as rapper and main dancer.
  The draft asserts the change; these three make it a fact.

- **THIS IS NOT A SEVENTEEN STORY, AND THAT IS THE STRONGEST THING IN THE
  FILE.** In May two thousand twenty-three, ENHYPEN fans sent LED trucks to
  HYBE's building demanding that **female** backup dancers be cut from "Bite
  Me": "Remove the paired choreography with the female backup dancers
  completely. Only put the seven members on stage." Same building, same demand,
  three years earlier, a different HYBE label. International fans sent a
  counter-truck reading "Bite Me choreography the best!" In the same month there
  were at least three truck fleets, including one at SM asking for two EXO
  members to be removed from the group. The protest is a format, not an
  argument, and the video now says so.

- **The truck has a price.** An LED truck rents for roughly two hundred and
  twenty dollars a day, per the chief executive of an advertising firm quoted in
  the Korean press in two thousand twenty-three. That turns the draft's closing
  line from an assertion into arithmetic.

- **The performance-director detail.** The ENHYPEN campaign demanded the removal
  of a performance director, and a forum commenter on the Seventeen thread asks
  whether the group's performance director is still the same person. Not used as
  fact, but it is why the script says the demand reaches past the dancers to
  whoever stages the show.

## CUT

- **"[Optional commentary]"** — the editor's slot, not narration.
- **"Another warned that the group could fall from stadiums back to the
  basement."** Replaced with the photographed Incheon line.
- **"alleged lip-syncing."**
- **"and their bodies."**
- **"Even their agency describes them as a self-producing group."**

## OPEN ITEMS

- No outlet has established who organised or paid for the dancer trucks, how
  many there were, or what the campaign cost. The script says so rather than
  guessing.
- PLEDIS has not addressed the dancer trucks as of the eighth of November two
  thousand twenty-six. If it does before publication, the final act needs a
  line.
- Whether the members staged the performances at issue is unestablished. The
  script argues from their credited role across the catalogue instead.
