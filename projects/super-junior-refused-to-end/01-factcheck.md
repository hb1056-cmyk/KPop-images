# Fact-check — Super Junior Was Built to Be Replaced. They Refused to End. (KP-113)

Checked 2026-12-11 against the REWRITTEN tracker draft (1,212 words), with live
web search. The earlier KP-113 project (`super-junior-built-to-graduate`, for
the previous draft) was discarded; its verified facts were reused where the new
draft makes the same claim, and every claim was re-checked against the new
wording. **Verdict: sound. One correction (timing of the Super Junior 06
selection), one de-repetition pass for TTS, two items flagged not chased.**

## Repeat-subject check

`grep -rli "super junior" projects/*/01-script.txt` hits SHINee/TVXQ/BTS-EXO/
Lee Soo-man/EJAE pieces that only mention the group in passing, and one real
overlap:

- **`leeteuk-unnamed-job`** — same group, different subject AND event: a
  character study of Leeteuk absorbing three 2009 crises (Kangin's DUI,
  Hangeng's lawsuit, Kibum stepping back). This script is about the group's
  structural design (built-to-rotate, side careers, the 2023 agency split, the
  2025 anniversary). Not a conflict. Its settled dates are reused as ground
  truth: Hangeng's case ended by agreement 27 Sept 2011; Kibum's SM contract
  ended 18 Aug 2015; Kangin's departure statement 11 July 2019.
- **Naming trap (carried from the old fact-check):** searches for "Kibum
  pre-debut acting" return SHINee's Key (also Kim Ki-bum). The Kibum in this
  script is Super Junior's, who co-starred with Heechul in *Sharp 2* (2005).

## Corrected

**"Right after their first promotions ended, SM started picking members for
Super Junior 06."** → **"Within months of their debut, SM started picking
members for Super Junior 06."** The debut promotions were *Twins* (Nov-Dec
2005); the 06 selection began as promotions for the follow-up single
"Miracle" ended in spring 2006 (Wikipedia "Super Junior"/"Twins" history,
suju fan-wiki). "First promotions" points at the wrong cycle.

## TTS de-repetition (wording only, no fact changed)

Per the repetition-collapse skips found on KP-111/KP-112:
- Short-answer paragraph: "Super Junior" appeared four times in five
  sentences. The first two became "their"/"the group", keeping the closing
  chiasmus ("Super Junior was never carrying everyone. Everyone was carrying
  Super Junior.") intact.
- "In a group of thirteen ... split thirteen ways" → "In a group that big ...
  split thirteen ways."

## Verified as drafted

- Debut November 2005 (6 Nov, Inkigayo), as Super Junior 05, twelve members;
  "twenty-one years" as of Dec 2026.
- Rotation concept modelled on Morning Musume: members to "graduate" yearly,
  next generation to be Super Junior 06; SM prepared a list of members to
  graduate first.
- Kyuhyun added in 2006; his first release with the group, "U", gave Super
  Junior its first music show win; rotation dropped, "05" removed, thirteen
  members.
- Heechul and Kibum acting before debut (*Sharp 2*, 2005; Kibum also *April
  Kiss*, 2004); "most of the members had acting and TV broadcasting
  experience prior to their debut" (Soompi artist profile).
- Leeteuk and Eunhyuk hosted *Super Junior's Kiss the Radio* (from Aug 2006);
  members on variety shows; sub-units incl. Super Junior-T (trot, 2007) and
  Super Junior-M (Mandarin-language, 2008).
- Heechul said he earned more on *Knowing Bros* (regular since 2015) than from
  Super Junior's music income because the group's income was split thirteen
  ways while appearance fees were his alone (Herald Business / Kyunghyang,
  Aug 2026). His own account, framed as such.
- "Sorry, Sorry" (March 2009): hand-rubbing dance craze; MTV: flash mobs and
  dance covers "from Malaysia to Indonesia, and even from a prison in the
  Philippines"; 2009's best-selling album in South Korea.
- Departures: Hangeng 2011, Kibum 2015, Kangin 2019.
- 14 July 2023: SM announced six members (Leeteuk, Heechul, Yesung, Shindong,
  Siwon, Ryeowook) renewed; Donghae, Eunhyuk and Kyuhyun left SM for solo
  work but continue Super Junior activities with SM (Soompi, Philstar, IBTimes).
  Same-day announcement, so "in the same week" is accurate.
- 2025: twentieth-anniversary album *Super Junior25* (July), nine members
  (Leeteuk, Heechul, Yesung, Shindong, Eunhyuk, Donghae, Siwon, Ryeowook,
  Kyuhyun) incl. the three who left SM in 2023; *Super Show 10* opened with
  three sold-out nights at Seoul's KSPO Dome (22-24 Aug), about 30,000 fans
  (Korea Times). (Sungmin's SM contract ended April 2025; he is not among the
  nine and the script does not mention him, so "the three who had left SM"
  stays accurate.)

## Flagged, not chased

- **"The fans ... pushed back hard against replacing any of them. So SM
  changed course."** Every source agrees the rotation was dropped once Kyuhyun
  joined; the fan-opposition *cause* rests on fan histories, not a 2006 news
  report. It is the standard telling and kept, same treatment as the "list of
  who would go first" detail.
- "Three of the most popular members", "one of the funniest people on Korean
  TV": opinion, fine in channel voice.

## Pronunciation

All member names are already in `pronunciations.json` from
`leeteuk-unnamed-job` (2026-09-11) and the discarded KP-113 run (2026-12-04):
Leeteuk → "Eetuck", Kibum → "Kee Bum", Ryeowook → "Ryuh-wook"; Heechul,
Kyuhyun, Donghae, Eunhyuk, Hangeng, Kangin, Super Junior confirmed as written.
Reused, not re-probed. New: **E.L.F.** (fandom name, said "elf") — probed, see
manifest. "Super Junior 05/06/25" are written as spoken ("oh-five", "oh-six",
"twenty-five") per the house rule of spelling numbers out.

## TTS rewrites (stage 2, 2026-12-11)

Not factual corrections; wording changed because eleven_v3 dropped speech.

1. Source: "When SM Entertainment created this group, it wasn't supposed to
   last twenty years." Render 1 spoke "SM to last 20 years" (fresh-context
   reclip confirmed). Rewrite 1 ("...nobody planned for it to reach twenty
   years...") was dropped again in render 2. Final: "SM Entertainment never
   planned for this group to last twenty years. In fact, it wasn't even meant
   to make it to two." Same claim (the rotation plan), still supported by the
   2005 "Super Junior 05" generation framing above.
2. "And that turned out to be Super Junior's secret. / Super Junior's answer
   was..." — render 2 skipped the first sentence (two adjacent openings on
   "Super Junior's"). Final: "Their answer was to send members out to shine
   somewhere else."

Render 3 is clean on both lines (reclips at 70-92s and 255-277s).
