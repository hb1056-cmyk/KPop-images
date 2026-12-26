# Scripts

Stage 1 output: the fact-checked narration script, marked up with ElevenLabs v3 emotion tags.

These are the input to stage 2 (TTS) and, via the alignment data that comes back with the audio, the basis for the scene timestamps in `../prompts/`.

## Emotion tags

Inline bracket tags steer delivery and are read by the **v3** model only:

> [curious] So why did the one group with the most to gain from it say no?
>
> [dry] They fixed the word. They kept the shelf.

Use them sparingly and at the start of a line. They do not appear in the spoken output.

## Why the script is frozen once audio is rendered

Scene timestamps are derived from the render. Editing a script after the audio exists invalidates the alignment, the scene list, and every image generated from it. Get sign-off here — it is the last cheap moment in the pipeline.

## Missing

Only the Grammy script survives as a file. Earlier scripts were pasted into chat. Save every future script here.
