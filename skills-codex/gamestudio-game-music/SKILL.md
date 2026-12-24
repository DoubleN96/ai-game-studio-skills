---
name: gamestudio-game-music
description: "Make original music for a game with an AI music generator: own motif, briefs without other people's names, measuring tempo and loudness, seamless loops, loading it without filling the memory, and a record of where each track comes from. Use when a game needs a theme, battle or exploration music, or when a track does not loop or keep time."
argument-hint: "[scene or moment that needs music]"
user-invocable: true
allowed-tools: Read, Glob, Grep, Write, Edit, Bash, AskUserQuestion
model: sonnet
---

# Game Music

If no argument is given, explain the usage and stop:
> Usage: `/game-music [scene or moment that needs music]`, for example `/game-music the last phase of the boss`.

The script lives next to this file, in `scripts/`. It needs Python 3, `numpy` and `ffmpeg`. Check it first with `python3 scripts/music_loop.py test`.

## Limits

- Make your own music. Do not copy, cover or "redo" an existing soundtrack, and do not upload one as a reference. Studying how a score is built (one melody that returns in different clothes, a theme for each character) is fine.
- No names of games, films, composers, bands or singers in a brief. Never imitate a real singer: ask for an invented voice and an invented language.
- Do not spend credits or buy anything without agreement. Say how many tracks you will ask for and what they use.
- Read the terms of the generator for the user's plan before release: commercial use, credit, watermark. Keep a dated copy. If something is unclear, tell the user. This is not legal advice.
- The game and its store page must say that the music is made with AI. Keep any watermark.
- You cannot listen. Numbers find a bad loop or a wrong tempo, not a bad song. A person approves every track by ear.

## What went wrong for us

- We asked for "strictly steady 92 BPM" for the last phase of a boss. The instrumental take was at 92 on average, but its beat walked about 70 ms. **The average tempo hides this.** The sung take walked about 22 ms, so we used that one.
- That sung take was at 91, not 92. Over a minute that is a whole beat. We stretched it.
- We decoded a sung loop of more than two minutes at first. Our memory test failed, and we streamed the whole piece instead.
- One loop was so long that two tracks together went over the limit. Looking for an earlier end was enough.
- Our browser check counted the voice player as music and failed. The game was right and the check was old.

## Phase 1: Motif and list

Look in `design/` for the places, the characters and the fights. Then write:

1. **One motif** of four to six notes that a child could hum, with its answer. Ours was D, A, G, B flat, E, and back down A, G, F, E, D. Everything grows from it.
2. **A list of cues**: where each one plays, what the player should feel, whether it loops, its tempo, and how it uses the motif. Start with three or four.

If the game has a rhythm (blows that fall on a pulse, for example), its tempo is fixed by the game and the music must obey. Mark those cues.

Show the list and ask once for approval before generating.

## Phase 2: Briefs

One paragraph for each cue, in this order:

1. `Exactly one track`, what it is for, key, time signature, **tempo in BPM** and length.
2. The motif, note by note with octaves.
3. The structure in time order: what plays first, what enters, where it falls silent, how it ends.
4. The instruments by name and what each one does. "Solo cello, very close" is useful. "Epic" is not.
5. The feeling, in one human sentence: "a gigantic storm that is really an old man's grief".
6. What it must not have: `no synths, no drum kit, no real words`.

For a cue that loops, add `steady tempo from the first bar to the last, no rubato` and `the last bar leads back into the first`. For a sung one: `one solo female voice, an invented singer, in an invented language, no real words`.

Example:

> Exactly one track. Original exploration music for a frozen well where voices are kept in ice, D minor, steady 66 BPM, about 2 minutes 30. Harp harmonics and celesta fall like drops. A solo cello sings slowly, very close, a melody that starts D4, A4, G4, B flat 4, E4 and waits. A distant wordless women's choir answers, each time a little nearer. In the second half warm low strings enter, then it cools to harp and one far bell. Mysterious and tender, never frightening. No drums except one soft heartbeat every two bars, no synth pads, no words.

The generator may not play your motif. Say that you asked for it, not that it is there, until somebody has heard it.

## Phase 3: Generate and measure

Ask for two takes of the cues that must keep time. Download the lossless file (WAV or FLAC), not the MP3, and measure all of them:

```bash
python3 scripts/music_loop.py measure --bpm 92 take1.wav take2.wav
```

- **bpm** is the real tempo. It is searched within 3 % of the one you asked for. If the music has another tempo, this number means nothing.
- **beat walks** says how far the beat strays from an even grid. Choose the steadiest take for anything tied to the game.
- **notes** are the five strongest, as a hint of the key. It does not prove that the motif is there.
- Loudness and peak, to compare takes.

Then the user listens and chooses. Do not fix a song that nobody likes.

If the tempo is close but the game needs it exact, stretch it without changing the pitch (92 wanted, 91 measured):

```bash
ffmpeg -i take2.wav -af "rubberband=tempo=92/91:pitchq=quality" fixed.wav
```

Without the `rubberband` filter, use `atempo=92/91`. One or two per cent is hard to notice. For more, generate it again.

## Phase 4: Loop and level

```bash
python3 scripts/music_loop.py loop --bpm 92 --start 2 20 --end 100 117 fixed.wav out/boss_3.m4a
```

It looks for the two most alike moments that are a whole number of bars apart, joins them with a short cross-fade, levels everything to −16 LUFS with one gain, and prints the line for your sound data (`bpm`, `beat`, `loop`).

- Keep `--start` after the introduction and `--end` before the final chord or the fade.
- Likeness goes up to 1. Below about 0.5, try other ranges and listen to the join with care. Use `--fade 0.8` for slow music.
- Waltz or 6/8: set `--bar`.
- A theme that should be heard whole does not need a loop: change only its volume and let it start again.

## Phase 5: Into the game

- **Long pieces are streamed**, with an `<audio>` element connected to the mixer. **Short loops are decoded**, with `loopStart` and `loopEnd`, because only they jump on the exact sample.
- Decoded sound is large: 22 MB for each minute of stereo at 48 kHz. Set a limit, keep the current track and the last one, and drop the oldest. Ours is 76 MB.
- Ask for nothing before the first touch. Fetch the music of the next phase when the fight begins, not when the phase does.
- Cross-fade between place and battle, and go back to the place where it was left.
- Lower the music when somebody speaks. Give it its own volume control.
- If a file fails, the game goes on in silence and tries again later.

## Phase 6: Test in the browser

Write a check that opens the built game and reads the sound state. It must prove that:

1. nothing is downloaded before the first touch;
2. each place, fight and phase plays its own track;
3. a stream starts again at the end, and stops when the page is hidden;
4. a failed download does not break the game, and the next touch brings the music back;
5. the decoded megabytes stay under your limit.

Then a person listens on a phone and with headphones: every join, every change, and the volume against effects and voices.

## Phase 7: Record

Keep a table in the game's docs with, for each track: title, tool and plan, date, the brief, the source file and its SHA-256, what was changed (stretched, cut, levelled), where it plays, and who approved it. Keep the masters out of git and in a backup.

Give the user the files to listen to, that table, and what you could not check.

**Verdict: COMPLETE** if every cue on the list plays in the game, the checks pass and a person approved the sound. **Verdict: BLOCKED** if a track, an approval or a licence decision is missing. Say which one.

Next: `/game-voices` for the dialogue, `/team-audio` for effects and the mix.
