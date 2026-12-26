# Adjudicating a pronunciation probe

> **This whole procedure is unattended.** Every check below is a machine check
> that runs without a human in the loop, and none of them is a checkpoint to stop
> at. When the machine checks come back inconclusive, decide by judgement and
> record why — see *Where this leaves adjudication*.

`bin/probe_pronunciation.py` renders candidate respellings cheaply. The harder
question is which one won — and that must **not** be settled by asking somebody
to listen and pick, because the person listening may not know the correct
pronunciation either, and a confident wrong answer gets written into the
glossary permanently.

Decide it by **ASR round-trip** instead. Feed the probe to a speech-to-text
model and see which candidate comes back as the target word. It is an objective
test with an objective answer.

```bash
uvx --from mlx-whisper mlx_whisper \
  --model mlx-community/whisper-large-v3-turbo \
  --language en --output-format txt probe-<name>.mp3
```

No install needed — `uvx` fetches it per run, and the machine already has `mlx`.

## Decode twice, in two languages

Run it once with `--language en` and once with `--language ko`. They answer
different questions and both matter:

- **`--language ko`** is the sharper test for a Korean name. The model emits
  Hangul, so the check becomes "does this audio come back as 대구?" — a direct
  comparison against the real word rather than a judgement about English
  spelling.
- **`--language en`** catches the failures that *aren't* about Korean at all:
  the plain spelling of `Showterview` came back as "shorter view", and
  `Yoo Jae-suk` came back as "You J suck". Neither shows up in a Korean decode.

## Use the large model

**`whisper-small` will lie to you.** On the Daegu probe it reported 태구 for two
of five candidates and 대구 for the other three — an apparently decisive result
that was pure small-model noise. `large-v3-turbo` decoded all five as 대구, which
is correct: the plain spelling was fine all along. A small model's disagreement
between candidates is not evidence.

Symmetrically, when the large model returns **the same** transcription for every
candidate, that is a real result: it means the plain spelling is safe, and the
name belongs in `_confirmed_as_written` rather than getting an entry.

## When every candidate fails

It happens — the first `maknae` probe returned "makne" for all five, and the
first `Yoo Jae-suk` probe returned "You J suck" for all five. That is not a
reason to pick the least-bad one. It means the candidate set was built on a
wrong assumption. Work out what the assumption was, and probe again:

- `maknae` is 막내, whose surface form assimilates to **[mang-nae]**. Every
  candidate had a `k` in it. The second round, all ng-based, round-tripped as
  망네 across the board.
- `Yoo Jae-suk`'s final syllable was being read as the English word "suck". Every
  `-seok`/`-suhk` form in the second round round-tripped as 유재석.

Two cheap probes beat one confident guess.

## When ASR snaps to a real word: the matched minimal pair

The round-trip fails on a name whose sound is close to an ordinary English
phrase, because the transcriber's language model prefers the real phrase no
matter what the audio says. `Showterview` cost three probes to this: whisper
wrote **"shoulder view"** for every candidate in every carrier — including for a
deliberate control spelled `Show Ter View` as three separate words, which cannot
contain an L. When even the control comes back wrong, the transcript carries no
information and must be abandoned as evidence.

Compare the audio directly instead, against a **minimal pair you render
yourself**:

1. Render the candidate and a copy differing *only* by the disputed sound, in an
   identical carrier sentence — `Shohterview` against `Shohlterview`. Identical
   prosody, one phoneme apart.
2. Request `with-timestamps` and cut each word by its character offsets. Do not
   cut by silence detection; it lands in the wrong place.
3. Compare log-mel spectrograms under DTW, per-band normalised so loudness and
   pitch drop out.

The pair itself is the calibration: it tells you what the disputed sound is
*worth* in distance. For `Showterview` the L was worth 0.142, and the real
narration sat at 0.152 from the forced-L version but 0.064 from the flapped one
— no L, verdict clear.

**Do not use a reference with different prosody.** An earlier attempt compared
the narration against `Show Ter View` spoken as three stressed words and got a
confident, wrong answer: three words differ from one word in ways that swamp a
single phoneme. The references must differ *only* in the thing being tested.

The answer here, incidentally, was that nothing was broken. American English
flaps an intervocalic `t`, so a correct `Showterview` genuinely sounds like
"show-der-view" — which is exactly what the unforced full-file transcript said,
and what "shoulder view" was a snap away from.

## Final check: diff the whole render against the script

Once a render exists, transcribe the entire file and diff it word-by-word
against `02-transcript-timed-clean.txt`. It is free, it takes a few minutes, and
it is the only check that covers dropped sentences and garbled passages rather
than just the names you thought to probe.

Expect ~96% similarity on a clean render. Every real difference should be
orthographic — `k pop`, `18` for `eighteen`, `center` for `centre`, `shiny` for
`SHINee`, `ki` for `Key` — all of which mean the audio was right. Anything that
is *not* explainable that way is a defect, and this is where you will find it.

## Measure the noise floor before trusting a minimal pair

**`eleven_v3` is not deterministic, and the minimal-pair DTW method above can
measure that variance instead of the pronunciation.** Rendering the *same*
spelling twice in one request gave per-frame DTW distances up to **0.259**,
while two *different* spellings came as close as **0.122**. Within-spelling
noise overlapped between-spelling difference completely.

That means a minimal-pair margin is worthless on its own. Before believing one,
render the same spelling three times alongside three of the contrast spelling in
a single request, and compute within-spelling against between-spelling distance:

    uv run --with numpy python noise_floor.py <out-base>

If the worst within-spelling pair is not clearly *below* the best
between-spelling pair, the comparison carries no information — the same rule
already applied to a transcript whose control comes back wrong.

The `Showterview` result predates this check. Its margin (0.152 against 0.064,
calibration 0.142) is wide relative to the noise floor measured here, so it
still stands, but it was never verified against one.

**Where this leaves adjudication.** Two independent methods can now fail on the
same name: the transcript snaps to a real word, and DTW drowns in render noise.
When both fail, there is no machine answer.

An earlier version of this doc stopped here and handed the call to a human
listening to a labelled A/B, once the target had been established in writing from
an outside source. **That step is gone** (2026-09-08, at the channel owner's
direction): the pipeline runs unattended start to finish, and the only human
review is of the finished output. Do not stop and ask.

The first half of that fallback survives, because it is the half a machine can do:
**establish the target pronunciation from an outside source, in writing, first.**
A dictionary, a Hangul spelling and its surface form, a native speaker's recorded
reading — whatever pins down what the word is supposed to sound like. Then decide
by judgement against that written target, and write the reasoning into the
entry's `note` field, stating that the call was a judgement rather than a clean
round-trip.

That note is the whole safety net. A wrong entry in `pronunciations.json` applies
to every later script, so the failure is not one bad render — it is a plausible
mispronunciation propagating silently. The note is what makes it findable when
somebody eventually hears it.

## Whisper lies at both ends: use energy, not another transcript

Last time the full-file transcript hallucinated a duplicated sentence and the
**isolated window** was the thing that proved the audio clean. This run the same
check failed in the opposite direction, so the window is not a trusted arbiter
either.

On the Key render the sign-off looked missing. Three signals disagreed:

- the full-file pass emitted `The end of the day was set by the end of the day`
  three times where the sign-off belongs — a repetition loop;
- a 15 s and then a 20 s clip of the tail transcribed the sentence *before* the
  sign-off and then simply stopped, returning nothing for the remaining 13 s;
- the alignment ran to 603.63 s against a 605.12 s file, which is normal
  trailing silence and leaves no room for missing speech.

Two of three said the sign-off was gone. Both were wrong.

**Settle it with the signal, not with another decode.** Half-second RMS over the
tail showed unbroken speech-level energy (−12 to −20 dBFS) through 604.5 s, and
a `showspectrumpic` render showed clean voiced formants with ordinary sentence
pauses. The audio was complete the whole time.

```bash
ffmpeg -i 02-narration.mp3 -ss <start> -ar 16000 -ac 1 -f wav clip.wav
ffmpeg -i clip.wav -lavfi showspectrumpic=s=1600x480:legend=1:scale=log spec.png
```

An ASR transcript is a *model's guess*, and near a clip boundary it is a bad
one in both directions — it invents text on long files and drops it on short
ones. Energy and a spectrogram are measurements. When a transcript claims
content is missing, measure before re-rendering: a re-render costs credits to
fix a defect that may not exist.

## When the control comes back wrong, say so in the entry

Two ways a probe ends without a machine answer, both seen in one run:

**The candidates all fail and a deliberate control fails with them.** Every
spelling of `Kibum` — including a control spelled `Kee Boom`, which cannot be
pronounced any other way — transcribed identically as "Kee-boom". Identical output
across a set *including* a control that should have been distinguishable means the
transcript carries no information, exactly as with `Showterview`. Abandon it,
establish the target in writing (Revised Romanisation: 기범 is Gi-beom, the second
vowel is the one in English "bum", never "boom"), choose the spelling that forces
a real English word carrying that vowel, and write into the `note` that the call
was a judgement. The finished render later transcribed as "keybum", not "keyboom" —
first independent evidence the judgement was right, and the kind of thing worth
appending to the entry when it arrives.

**The candidate set was built on a wrong assumption.** Round one for `Leeteuk`
failed on all five, returning three syllables (리트익) for a two-syllable name: the
final k was being released as its own syllable. That is a set-design error, not a
close call. Round two closed the vowel with English `-uck` and included a control
(`Lee Took`) that *should* differ — it came back with its L intact while the
L-less forms did not, proving the decode was discriminating and the result real.

**A control that fails to discriminate is not fatal on its own** if other
candidates in the same probe do. `Hangeng` round two returned three distinct
outputs (한궁, 한광, 한경) across five candidates, so the decode was clearly
working, even though one control could not be separated from the target. Record
the caveat in the entry rather than discarding the result.

**Establish which language the target is in before choosing it.** `Hangeng` is a
Chinese artist: the written target is the pinyin *Hán Gēng*, whose `-eng` is
roughly the `-ung` of English "sung" — **not** the Korean adaptation 한경, which is
what a Korean-language decode will happily hand you. The plain spelling already
produced the pinyin target, so it needed no entry at all. Recording *why* in
`_confirmed_as_written` is what stops a later run "correcting" it to the Korean
reading.

## A clip that ENDS at the boundary lies the same way the full file does

The Key render taught that a full-file transcript drops a tail and that energy is
the arbiter. This run added the other half of the lesson.

The sign-off was missing from the full-file decode — 26 words, the whole
"Thanks for watching" span. The natural check is to decode a clip of the tail,
and that clip **reproduced the defect exactly**: 703 s +13.3 s returned only the
sentence before the sign-off and then nothing for the remaining eight seconds.

Two decodes agreeing that content is missing looks like corroboration. It is not.
It is one model failing the same way twice, because both windows *end* at the
same place — and the drop happens at the end of the window, not in the file.

**Cut a clip that STARTS inside the span you think is missing.** 708.3 s to EOF
returned the sign-off complete and verbatim, in the right place, in two clean
segments. The half-second RMS had already settled it — unbroken speech-level
energy from 708.5 s to 716.0 s with a single inter-sentence dip at exactly the
timestamp the transcript gives for the sign-off — but the start-inside clip is
the cheap confirmation that reads as proof to someone reviewing later.

Order of operations when a tail looks missing: **energy first, then a clip that
starts inside the gap.** Never a clip that ends at it.

---

## Whisper invents at the end of a file as readily as it drops there

The previous video's scare was whisper **dropping** the 26-word sign-off at the
end of a decode window. This video's was the mirror image: the full-file decode
**appended** the sentence "She's a great guy." **twenty-six times** after the
real final line — about 104 words of pure invention, which dragged the
script-vs-ASR similarity down from 97.5% to 94.3% and made a complete file look
defective.

Both failures sit at the end of the window. Neither tells you anything about the
audio. So the rule is symmetric, and it is the same rule either way:

**A full-file transcript's word count is not evidence about the tail. Energy is,
and so is a clip that STARTS inside the region.**

Here that was: half-second RMS showing unbroken speech-level energy (−11.2 to
−21.6 dBFS) from 635.54s to the 641.04s end of file with no trailing silence at
all — so there was nothing the loop could have been transcribed *from* — and
then a clip decode starting at 635.2s returning the closing line verbatim as one
clean segment with nothing after it.

Two practical consequences:

- **Strip an obvious hallucination loop before computing similarity.** A
  repeated identical sentence at EOF is not a diff, it is noise in the metric.
  Report both numbers so the raw one is not mistaken for a defect later.
- **A low similarity score is a prompt to look, not a verdict.** On this file
  every one of the four remaining differences was whisper writing a numeral for
  a spelled-out number ("two thousand nine" → "2009"), which is *positive*
  evidence that the number was spoken correctly.

## When the ASR is missing a whole PHRASE, not a word (2026-10-22)

Every other entry in this file is about a word coming back *differently*. This
one is about a phrase not coming back at all, which is a different problem with
a different test.

On `key-second-stage`, the script read *"Most idols try to build one. Very few
build one that carries any weight on its own."* and the ASR returned *"Most
idols try to build one. / That carries any weight on its own."* — with an
orphan "One." on the line before. Four words gone.

**DO NOT USE `02-alignment.json` TO SETTLE THIS.** The first thing I did was
check the timed transcript, see

    [1:27.20] Most idols try to build one.
    [1:29.23] Very few build one that carries any weight on its own.
    [1:33.62] The usual version is a few guest spots...

and conclude that a real 4.4-second slot meant the audio must contain it. That
is wrong. **The alignment is ElevenLabs' character timing for the text that was
SENT.** It is not recognition of the audio that came back, and it will
cheerfully allocate timestamps to characters the model then declines to speak.
The alignment can confirm what was *requested*. It can never confirm what was
*spoken*.

**The test that works is duration.** Cut the exact window the alignment claims
and measure the speech in it:

```bash
ffmpeg -ss 89.0 -to 93.8 -i 02-narration.mp3 /tmp/w.mp3
uvx --from mlx-whisper mlx_whisper --language en /tmp/w.mp3     # what is there
ffmpeg -i /tmp/w.mp3 -af "silencedetect=noise=-35dB:d=0.3" -f null -   # how much
```

Here the window held ~2.3s of speech decoding as the short phrase; the full
phrase needs nearer 4s. The words were never spoken. That is conclusive in a
way no amount of re-reading the transcript is.

**Suspect a repeated n-gram first.** The skipped text sat across
*"build one. Very few build one that"* — a three-word repetition spanning a
sentence boundary, exactly the shape a TTS model deduplicates. **Rewrite to
remove the repetition rather than re-rendering the same text and hoping**;
the reworded line came back complete on the first attempt.

**And check the word counts.** Script and ASR totals matching exactly is strong
evidence nothing was dropped; a deficit on the ASR side is the cheapest
possible flag that something was. On the shipped render here both were 1,476.

### A homophone can be worth fixing even when the audio is right

Separately on the same project: *"gone inside a fortnight"* decoded as *"gone
inside of Fortnite"*. By this file's usual test that is an orthography artifact
and nothing is wrong with the audio — the two are near-homophones.

It was changed anyway, to "two weeks", because the line is **in the hook**. If
a model trained on this much speech reaches for the video game, a K-pop
audience plausibly does too, and a viewer confused 35 seconds in is a real cost
that no transcript metric measures. The ASR had also shifted "a" to "of", which
suggests the articulation was genuinely ambiguous rather than merely ambiguously
spelled.

**The rule: a homophone in the first thirty seconds is worth re-rendering for,
even when the audio is defensible.** Elsewhere in a script, leave it.

---

## A whisper loop is evidence about whisper, not about the audio (2026-10-24)

Already covered for the **end** of a file. This run it happened twice in the
**middle**, and the second loop ran past the end of file as well, so a single
full-file pass produced 3,438 words against a 1,561-word script.

```
loop A  from 01:13   "The show must be the first time."   (x~20)
loop B  from 04:33   "Part N on the 11th of June."        (x~330, to 10:52
                                                           on a 10:36 file)
```

**Both fired immediately after narration with internal repetition nearby** —
"the show must go on", and the three "Part one / Part two / Part three … of May
/ of June / of June" lines. That is the same n-gram neighbourhood that caused
the *genuine* TTS skip on key-second-stage, so the suspicion was correct to
have. It just had to be settled on the audio.

**How to settle it, in order of cost:**

1. `silencedetect` over the whole file. No gap anywhere, at any threshold down
   to 0.4s, means continuous speech energy — a skipped span would show.
2. Clip the suspect window out and transcribe it **in a fresh context**. Both
   windows came back verbatim. A fresh context is the whole point: the loop is a
   decoder state, and it does not survive being handed only the audio in
   question.
3. Only then compute a similarity figure, and compute it from **loop-free
   segments**.

**Check each segment for repetition before you use it.** The stitched figure
here was built from three segment transcripts; a four-way split of the same file
had a *third* loop in its 320–482s segment. Cheap detector:

```python
c = collections.Counter(' '.join(w[j:j+6]) for j in range(len(w)-6))
print(c.most_common(1))     # a count above ~3 on a 6-gram means a loop
```

Discard a looping segment and re-cut; do not try to patch the loop out of it.

**Do not let the loop inflate or deflate the headline number.** The naive
full-file diff here reported 91.0% with a scary-looking block in it. The
correct figure, from clean segments, was 96.9% with every difference
orthographic.

## When the name is a famous brand, the transcript is worthless by construction

`Calvin Klein`, `Coachella` and `Odd Atelier` all round-tripped perfectly on the
first probe. That result meant nothing, and a control proved it: deliberately
misspelled `Calvin Kleen`, `Calvin Kline`, `Odd Attelyay`, `Odd Atteleer`,
`Co a chella` and `Kotchella` **all transcribed back as the correct brand
spellings**. Whisper snaps a well-known proper noun to its canonical form
whatever the audio says, exactly as it did for `Showterview`.

So run the control **first** on any name a transcriber already knows. If the
forced-wrong spellings come back right, the transcript carries no information
about that name and no amount of re-probing will change it.

### Measure the vowel, not the word

DTW over a whole word drowns in `eleven_v3`'s render noise. But a specific
disputed phoneme can have a specific measurable signature, and then the margin
is enormous rather than marginal.

`Klein` is /ai/ or /ii/, and those differ grossly in **F2**: /ii/ is high and
flat, /ai/ starts low and rises. Measuring F2 at the onset and offset of the
stressed vowel, in one request with a matched carrier sentence:

| spelling | F2 start | F2 end |
|---|---|---|
| `Klein` | 1024 | 1448 |
| `Klein` (same spelling, second render) | 1134 | 1431 |
| `Kline` | 1000 | 1425 |
| `Klyne` | 1012 | 1459 |
| `Kleen` | 1647 | 2669 |
| `Kleene` | 2472 | 2699 |

**The noise floor is in the table**, which is the point: the same spelling twice
differs by 110 Hz at onset and 17 Hz at offset, against a 600-1400 Hz gap
between the groups. Verdict is unambiguous — it says *Kline*, which is correct.

Render the same spelling twice in every such probe. A measurement without its
own noise floor is the failure this file already documents for DTW.

### Syllable counting does NOT survive the noise floor

The same approach applied to `atelier` (three syllables with a final /jei/, or
four with a final "-ee-er") failed completely. Counting syllable nuclei as peaks
in the low-frequency energy envelope gave **1 and 3 for two renders of the same
spelling**, against 6 for the deliberately four-syllable pole. Within-spelling
variance swamped the difference. Reported as no result, not as a weak one.

Both methods having failed, `Coachella` and `Odd Atelier` went the documented
route: establish the target in writing from an outside source, decide by
judgement, and write the reasoning and **the failure mode to listen for** into
the glossary note. For `atelier` that target is WordReference's US entry,
/ˌætəlˈjeɪ/, and the note says in as many words that the thing to catch on
review is a final "-ee-er".

## F2 at the vowel onset settles a vowel the transcript cannot (2026-11-02)

`Calvin Klein` established the method: when ASR snaps to a real word and carries
no information, and the dispute is about a **vowel**, measure a formant instead
of decoding again. `Unang Kilig` is the second case and a cleaner one, because
the two candidate readings differ in exactly one thing.

The only thing that could be wrong in `Unang Kilig` is the first vowel: Tagalog
*unang* is **oo**-nahng, and an English reader defaults to **yoo**-nang. /u/
against /ju/ is a gross F2 difference — a palatal glide starts high and falls.

Three spellings, three renders each, one request: the plain spelling, an
explicit `Oonang`, and a forced `Yoonang` pole. F2 measured by LPC at the first
vowel onset, skipping a leading `Y` where present:

| spelling | F2 at onset (Hz) | mean |
|---|---|---|
| `Unang` (plain) | 1899 1884 1813 1674 1858 1866 | **1832** |
| `Oonang` | 1789 1736 1800 1840 1782 1791 | **1790** |
| `Yoonang` | 2025 2384 2619 2722 1931 2210 | **2315** |

**Noise floor measured, as this file requires**: within-spelling spread was 225
Hz (plain) and 104 Hz (`Oonang`), against a 483 Hz gap to the wrong pole — while
plain and `Oonang` sit **42 Hz apart, inside the noise**, i.e. indistinguishable.
Two of the `Yoonang` windows lost F1 altogether, which is what a high-F2 glide
looks like. The voice already says oo-nahng; no respelling needed.

Note the shape of the result: the useful finding is not "plain is correct in the
abstract", it is "**plain is the same as the explicit respelling and different
from the wrong pole**". That comparison needs no absolute reference value, which
is what makes it robust where an absolute formant target would not be.

## Duration can rule a reading out without ruling one in

`SB19` is letters plus a number, and the transcript collapsed all four
candidates — including a control that can only be read as letters — to `SB19`.
Duration over three tokens in a matched carrier: plain **1.013s**, the spaced
control `Ess Bee Nineteen` **1.293s**, a deliberately single-word control
`Sbeenineteen` **1.120s**.

Plain is the shortest of the three, so it is not paying for inter-letter pauses
— but it is **not separable from the one-word pole**, so the measurement rules
out one degenerate reading without confirming the right one. Recorded as a
judgement with the failure mode to listen for ("sbee-nineteen"), which is the
honest form for a test that answers half the question.

## Two techniques the seventeen-paid-for-gaze probes added (2026-11-08)

Both are for the case this file already names as the hard one: **ASR snaps to a
real English word**, so the round-trip returns the same string for every
candidate and carries no information. The answer is not to guess - it is to
measure something the transcriber is not deciding for you.

### Zero-crossing rate separates a stop from a fricative

`ENHYPEN` decoded as "en-hyphen" for all four candidates, including
`En-Hy-Pen`, which spells the P out. That looks like a /f/ error and is **not
one**.

Settled with a **minimal pair under my own control** - `ENHYPEN` against
`ENHYFEN` - and then measured, 5 ms frames, in the low-energy region before the
final syllable:

| spelling | energy in the gap | ZCR in the gap | reading |
|---|---|---|---|
| `ENHYPEN` | 0.002-0.011 of peak | **0.05-0.19** | silence, i.e. a STOP CLOSURE |
| `ENHYFEN` | 0.005-0.015 of peak | **0.21-0.39** | low-amplitude noise, i.e. FRICATION |

**Energy alone cannot tell a stop closure from a weak fricative** - both are
quiet. ZCR can: a closure is silence and scores low, a fricative is noise and
scores high. The voice distinguishes the two spellings and reads `ENHYPEN` with
a P. Whisper's "hyphen" was pure orthographic snapping. Confirmed as written.

Useful control: the carrier sentence already contains a known /p/ (in "Option")
and a known /ʃ/, so the two profiles can be calibrated inside the same clip.

### Formants separate two vowels the transcriber spells the same

`Gabee` (가비, GAH-bee) decoded as "Gabby" for **all four** candidates in both
languages. LPC F1/F2 at the first vowel, three windows each:

| spelling | F1 | F2 | vowel |
|---|---|---|---|
| `Gabee` | 376-529 Hz | 2213-2315 Hz | front - "gay-bee" or "gab-ee" |
| `Gah-bee` | 788-902 Hz | 1631-1748 Hz | open back - 가, correct |

Within-spelling spread is 102 Hz and 117 Hz on F2 against a **570 Hz** gap, and
F1 moves 400 Hz the other way. That is signal, not noise, and it is the opposite
of what the transcript said: the audio differs substantially while whisper
writes the same word for both.

### And one case where there is nothing to fix

`Carats` decoded as "carrots" in both languages. **Not a defect**: *carat* and
*carrot* are homophones in standard English, so the transcriber is choosing the
commoner spelling of a sound that is already right.

The same thing happened to this video's **key term**. "Gaze" decoded as "gays"
in three of its five occurrences in the finished render, which looks alarming in
a `verify_asr` diff and is the same homophone case - /ɡeɪz/ either way. **A term
that is homophonous with another word will show up as a recurring ASR error for
the whole length of a script. Check it once, record it, and do not chase it
again** - and do not let it drag the similarity figure into looking like a bad
render.

## When every candidate fails *for the other reason* (2026-11-11)

This file already says that a probe where **every** candidate fails means the
candidate set was built on a wrong assumption, and gives `maknae` and
`Yoo Jae-suk` as the cases. There is a second cause, and on this run it produced
**three false failures out of three**.

`suneung` was probed against `soo-nung`, `soo-neung` and `Soonung`. All four
decoded as **수는** — the wrong word, missing the final velar nasal — in both
languages. A second round of five different respellings decoded **every one**
as **수능**, correctly, including spellings that differed from round one's by a
single character. That is not a spelling effect. Nothing about `su-nung` can be
right when `soo-nung` is wrong.

**A matched pair inside ONE probe settles it.** Render the plain spelling and
the respelling interleaved in a single request, each appearing twice:

    probe_pronunciation.py out.mp3 "suneung" "soo-nuhng" "suneung" "soo-nuhng"

Both decoded 수능, in `en` and in `ko`, at both of their occurrences. The plain
spelling was right all along and round one was **probe-context noise** — the
prosody of a four-option request differs from a five-option one, and the
transcriber is reading the whole clip.

Re-run the same way, `Taeil` (first probe: 태유 for all four, losing the final
liquid) and `Shawol` (first probe: 샤올) both came back correct against their own
respellings, and `Haechan` decoded 혜찬 in one probe and 해찬 in another **for
the identical spelling**.

**Net result: nine names probed, zero respellings needed.** Trusting round one
would have written three unnecessary entries into a permanent glossary —
precisely the failure this file was written to prevent, arriving from the
opposite direction. The existing rule said a unanimous failure means rebuild the
candidate set; the rule now has a second branch:

> When every candidate fails, do not rebuild the candidate set yet. **Put the
> plain spelling and your best respelling in one probe, twice each.** If they
> decode the same, the spelling was never the variable and the probe was.

It costs one probe of a few hundred characters, and it is the only thing that
separates "this voice cannot say the word" from "that clip happened to decode
badly".
