---
name: gamestudio-game-voices
description: "Give game characters a voice: personality card, voice description, takes with context, a scene where they answer each other, mix, subtitles and mute button. Use when a game needs voiced dialogue, voice casting or a voice-over scene."
argument-hint: "[scene or character to voice]"
user-invocable: true
allowed-tools: Read, Glob, Grep, Write, Edit, Bash, AskUserQuestion
model: sonnet
---

# Game Voices

If no argument is given, explain the usage and stop:
> Usage: `/game-voices [scene or character to voice]`, for example `/game-voices the argument in the kitchen`.

The scripts live next to this file, in `scripts/`. They need Python 3, `numpy` and `ffmpeg`.

## Limits

- Invent the people. Never imitate a real person, an actor or a character from another work, and never clone a recording without that person's written permission. The user's own voice is fine. Ask to see the permission, and keep it and the recordings out of the repository.
- Do not spend credits, buy anything or create more voices than agreed. Say what each step uses before you run it.
- Voice ids and account data stay out of the repository.
- The game must say that the voices are made with AI. In a video, turn on the platform's AI label too. Keep any watermark.
- Commercial use depends on the tool. We found no written confirmation for the Sound plugin of ChatGPT/Codex. Tell the user before they sell, and offer the open route: Qwen3-TTS (Apache-2.0) and Chatterbox (MIT).

## Phase 1: Card

Look for the characters in `design/` and the existing dialogue. For each speaker, write: who they are, what they always want, what they hide, how they build a sentence, what they avoid saying and what they say instead, what they never do. No catchphrases. To test whether each one is recognised without the name, use `/dialogue-judge`. If something is missing, propose it and ask once, with all the characters together.

## Phase 2: Voice description

One paragraph for each speaker, in English, in this order: age and sex, native accent **named by its sounds**, pitch in Hz, texture, rhythm and sentence endings, attitude, what it must not be, and `Clean dry studio recording, single speaker, no music.`

Compare the cast. If two voices share pitch and rhythm, change one. For a young adult, describe a low voice of 22 or 23: a smaller number often sounds like a child.

## Phase 3: Create the voices

Ask the user which route they want:

1. **ChatGPT/Codex Sound.** One voice per call, with a neutral sentence of 8 to 12 seconds.
2. **Open models.** `scripts/generate_open.py design scene.json voices/`

Make two or three candidates each. The user chooses by ear.

## Phase 4: Script and takes

Write the scene. People interrupt, avoid the question and answer something else. Read it aloud and cut a third.

Create `takes.json` (the format is at the top of `scripts/plan_takes.py`):

- Two or three sentences of **context** before the line you need, in the same mood. They are thrown away.
- No stage directions in brackets. The mood goes in `direction`.
- Repeat important lines. Ask for two takes when the pitch matters.

```bash
python3 scripts/plan_takes.py takes.json takes/
```

Run each prompt, or give them to the user. Then check every take: transcribe it, compare word by word, and listen for the accent. Discard, do not patch.

## Phase 5: Assemble

Write `scene.json` (the format is at the top of `scripts/assemble.py`). Put the acting in `pause_ms`: 250 to 500 for a quick answer, 1000 or more for someone who does not want to speak.

```bash
python3 scripts/assemble.py scene.json out/scene
```

Accept it only if the output says about −16 LUFS, the peak is under −1 dBFS and the number of lines is right. Fix level differences with `gain_db`, and small pitch differences with `tune` (semitones for each speaker, needs the `rubberband` filter in ffmpeg). Start with one or two. Our own sample goes as far as −3.5 on one voice. Tell the user which voices you changed.

## Phase 6: Into the game

- One clip per line, started by a tap.
- Subtitles always on, with the name of the speaker.
- A mute button for voices only, remembered between visits.
- The music goes down while someone speaks.
- If a clip is missing, the text stays for the reading time and the scene goes on.
- Skip and replay.

Reuse the game's audio system if it has one. If not, there is a player without dependencies in the `examples/voice-scene/` folder of https://github.com/DoubleN96/ai-game-studio-skills.

Test it with sound, muted, with one clip deleted and at 390x844.

## Phase 7: Report

Give the user the MP3 or the page to open, the list of lines with their take, the tool and licence of each voice, and what you could not check by ear.

**Verdict: COMPLETE** if the scene plays from start to finish with subtitles. **Verdict: BLOCKED** if a voice, a licence decision or a take is missing. Say which one.

Next: `/team-audio` for music and effects, `/playtest-report` to see if people listen to the end.
