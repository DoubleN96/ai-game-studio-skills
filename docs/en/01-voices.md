# 1. Voices: characters who answer each other

[Español](../es/01-voces.md) · [All tutorials](../../README.md#tutorials)

> Run the commands from the `ai-game-studio-skills` folder, in a new terminal, with the [tools](../../README.md#tools-for-the-tutorials) installed.

You will go from a character card to a scene where four people talk, with subtitles and a mute button.

**Listen first.** All these voices were made with AI. No real person was recorded or imitated.

- [Twelve Plates, open models version](../../examples/voice-scene/doce-platos-open.mp3) (MP3, 43 s)

We also made it with ChatGPT / Codex Sound, which is what sections 2 and 3 explain. That audio is not here because we could not confirm that we may share it: see [section 6](#6-before-you-sell-anything).

The scene is in Spanish, from our RPG in development. English subtitles are in [scene.json](../../examples/voice-scene/scene.json). To see it with portraits:

```bash
python3 -m http.server 8000 --directory examples/voice-scene
# open http://localhost:8000 and press Ctrl+C here when you finish
```

## 1. Write the person, then the voice

Start with who they are. The voice comes from there.

| Card | Our cook, Eusebia |
|---|---|
| Who she is | 66. She has cooked for the whole village for forty years. |
| What she hides | Her husband died on a bridge and she knows more than she says. |
| How she speaks | Short orders. Kindness comes out as food. |
| What she never does | Cry in front of people. Raise her voice. |

### So that people recognise them without the name

In [our blind test](08-script-review.md#our-numbers), readers knew one character by the lines alone 91 % of the time, and another only 40 %. Before you write more dialogue, add these lines to the card. This is Pell, the old man in [our example scene](../../examples/dialogue-judge/stuck-lift.txt):

| Line of the card | Pell, 74 |
|---|---|
| What he always wants | Not to arrive. |
| How he builds a sentence | Long and polite. The sting comes at the end. |
| What he avoids saying, and what he says instead | "I'm afraid of losing my house." He says that the room is very pretty. |
| What he jokes about | His age and the theatre. Never the boy's fear. |
| How it changes when he tells the truth | The sentence gets short. |
| What he is not | A sweet old man who gives advice. |

Then write three lines that only he could say, and read them to somebody without the name.

**Do not fix it with a catchphrase.** It scores well in the test, and people get tired of it the third time. What makes a voice is what the person wants and what they step around.

Now turn it into sound: age, accent, pitch, texture, rhythm, attitude, and the recording.

> Woman, 66 years old, native speaker of Castilian Spanish from central Spain: clear theta for c and z, apical s, raspy j, tapped and trilled r, no English or Latin American traces. Dry, low female alto, around 155 Hz, audibly in her sixties, chest resonance with a faint worn grain. Measured rhythm and decisive downward endings. Quiet authority and dry, practical tenderness, never sugary or witch-like. Natural screen acting, close and calm. Clean dry studio recording, single speaker, no music.

Describe invented people only. Never ask for "a voice like" someone real.

What changed our results:

- **Name the accent with its sounds.** "Spanish accent" gave us an English speaker trying. "Clear theta, apical s, tapped r" gave us Spain.
- **Say what it must not be.** "Never sugary", "not a child".
- **A number for age can mislead.** Asking for 19 sounded like a child. Asking for a low voice of 22 or 23 sounded right.
- **Make the cast contrast.** If two voices share pitch and rhythm, change one.

## 2. Create the voice

We used the Sound plugin in Codex, with a ChatGPT Plus account, in December 2026. Names and limits may change.

```text
Use the Sound plugin. Create ONE voice with this description:
<your description>
Script hint: <a neutral sentence of 8 to 12 seconds that this person would say>
Give me the voice id and the audio. Do not buy anything.
```

The way we made the open version is in [section 6](#6-before-you-sell-anything): the same card, with other tools. The descriptions it used are in [scene.json](../../examples/voice-scene/scene.json).

Keep the id in your private notes, not in a public repository. Make two or three candidates and choose with your eyes closed.

## 3. Ask for lines in context

A lonely line such as "Sit down." loses accent and tone. Surround it with sentences the character would say just before, and throw those away later.

```json
"lines": ["Mi marido salía cada mañana a cruzar el puente, y yo le dejaba la cena hecha.",
          "¿Sabía usted adónde iba?", "Míreme."],
"keep": [1, 2]
```

Copy [takes.example.json](../../examples/voice-scene/takes.example.json), put in your voice id, and run:

```bash
python3 claude-code/skills/game-voices/scripts/plan_takes.py examples/voice-scene/takes.example.json takes
```

```text
eusebia_1: 28.3 s, 8 lines -> takes/eusebia_1.txt
```

The description in that file is not the one of the card. The card **creates** the voice. The take **directs** it, like telling an actor how to play the scene. For Eusebia we asked for someone older and lower than the card, and that is the take we chose.

Each `.txt` is a prompt ready to paste, with a start and an end for every line. The script allows about 14 letters a second. Give too much time and the voice drags. Give too little and it runs.

Now get the audio:

1. Open `takes/eusebia_1.txt` and copy everything.
2. Paste it into Codex, with the Sound plugin on. It uses quota from your plan.
3. Download the WAV from the link it gives you and save it as `takes/eusebia_1.wav`, the same name as the `.txt`.

Using open models? Skip this and the cutting in section 4: there, each line already comes in its own file. The steps are in [section 6](#with-open-models-step-by-step).

Other things we learned the slow way:

- **No stage directions in brackets.** `[whispers]` gave us breaths and noise. Put the mood in the description of the take.
- **Ask for two or three takes.** The same voice can change pitch between them. Choose the closest one to the rest.
- **For a line that matters, write it twice** in the same take and keep the better one.
- **Check every word.** Transcribe the take, compare it with the script, and then listen. Transcribers make mistakes too. Listen for z and c turning into s.

## 4. Put the scene together

First find where each good line starts and ends. A transcriber with timestamps saves time. We used [Whisper](https://github.com/openai/whisper) on our own computer. This is its standard command, which we have not tested here:

```bash
pip install openai-whisper
whisper takes/eusebia_1.wav --language es --output_format srt --output_dir takes
```

Now cut each line into its own file, with the number of the line as its name:

```bash
mkdir -p my-clips
ffmpeg -i takes/eusebia_1.wav -ss 10.45 -to 11.6 my-clips/03.wav
```

MP3 and WAV both work. If you prefer not to cut, leave the take whole, put `"clips": "takes"` in the scene and say where the line is:

```json
{"id": "03", "who": "eusebia", "text": "Míreme.", "file": "eusebia_1.wav", "from": 10.45, "to": 11.6, "pause_ms": 450}
```

Then describe your scene. Save this as `my-scene.json` in the `ai-game-studio-skills` folder, with one entry for each line:

```json
{
  "title": "The dinner",
  "clips": "my-clips",
  "lines": [
    {"id": "01", "who": "eusebia", "text": "¿Sabía usted adónde iba?", "pause_ms": 0},
    {"id": "02", "who": "olalla", "text": "No lo sabía.", "pause_ms": 800}
  ]
}
```

`"clips"` is the folder with your audio, and it is looked up **from where the `.json` is**. Here you need `my-clips/01.wav` and `my-clips/02.wav`.

`pause_ms` is the silence **before** the line. That is where the acting is. A quick answer is 250 to 500 ms. Someone who does not want to answer takes 1,000 or more.

Build yours:

```bash
python3 claude-code/skills/game-voices/scripts/assemble.py my-scene.json out/my-scene
```

No audio yet? Try it with ours. The complete scene is [scene.json](../../examples/voice-scene/scene.json):

```bash
python3 claude-code/skills/game-voices/scripts/assemble.py examples/voice-scene/scene.json out/doce-platos
```

```text
out/doce-platos.mp3: 43.4 s, -16.2 LUFS, peak -2.3 dBFS, 15 lines
```

It trims each clip, brings every voice to the same level, adds your pauses, limits the peaks and aims at −16 LUFS. It also writes `my-scene.vtt` with subtitles and `my-scene.json` with who speaks and when.

**Our voices have a pitch change.** They did not come out of the model like that. In the clips you hear, Jara is 3.5 semitones lower than in the original take; Eusebia, 1.8, and Fermín, 0.8. To do the same, add `"tune"` to your scene, next to `"clips"`, with the semitones for each character:

```json
"tune": {"jara": -3.5, "eusebia": -1.8, "fermin": -0.8}
```

It uses the `rubberband` filter of ffmpeg. To see if yours has it: `ffmpeg -filters | grep rubberband`. Start with 1 or 2 semitones: the more you move a voice, the more it shows. Do not add it to our `scene.json`, because those clips are already changed.

## 5. Put it in the game

Use one clip per line, already cut (the player ignores `from` and `to`), so people can skip and you can fix a line without touching the rest. [voice-player.js](../../examples/voice-scene/voice-player.js) has no dependencies:

```js
import { VoicePlayer } from './voice-player.js';
const voices = new VoicePlayer({
  base: 'clips-open/',
  onLine: line => drawSubtitle(line),            // null means: clear it
  duck: on => music.volume = on ? 0.35 : 0.8,    // music steps back while someone speaks
});
playButton.onclick = () => voices.play(scene.lines);
muteButton.onclick = () => voices.setMuted(!voices.muted);   // remembered next time
```

Subtitles always appear. If a clip is missing or the browser blocks sound, the scene goes on at reading speed. Start it from a tap, because browsers do not allow sound before one.

## 6. Before you sell anything

This is not legal advice. It is what we found on 23 December 2026.

**ChatGPT / Codex Sound.** We have **not found written confirmation that commercial use is allowed** for audio from this plugin. OpenAI's [terms](https://openai.com/policies/row-terms-of-use/) say you own your output. Its [service terms](https://openai.com/policies/service-terms/) limit "ChatGPT Voice Output" to non-commercial use and do not allow distributing it as a standalone recording. That text is about voice conversations, and we could not tell whether it covers the plugin. Ask OpenAI before you ship.

**OpenAI API.** It has its own terms, and it is the route made for products. We have read the documentation but **not tested it**. [Text to speech](https://developers.openai.com/api/docs/guides/text-to-speech) with `gpt-4o-mini-tts` is marked as deprecated and closes on 6 January 2027. [Voices created from a prompt](https://developers.openai.com/api/docs/guides/custom-voices) work with the live models only. You must tell people that the voice is AI.

**Open models.** This is the clearest route, and the one we would use for a game on sale.

| Model | What we used it for | Licence |
|---|---|---|
| [Qwen3-TTS VoiceDesign](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign) | Inventing the voice from the description | Apache-2.0 |
| [Chatterbox Multilingual](https://github.com/resemble-ai/chatterbox), with its [Castilian pack](https://huggingface.co/ResembleAI/Chatterbox-Multilingual-es-es) | Speaking the lines with that voice | MIT. Adds an inaudible watermark. |

Both ran on a free Colab without a graphics card. It is slow, and it works.

### With open models, step by step

[generate_open.py](../../claude-code/skills/game-voices/scripts/generate_open.py) joins our two scripts. **We have checked its syntax, but we have not run this joined version from start to finish.** It downloads several GB. Each model goes in its own Python environment, so their dependencies do not clash.

```bash
G=claude-code/skills/game-voices/scripts
cp examples/voice-scene/scene.json open-scene.json      # put in your own characters, descriptions and lines

python3 -m venv .venv-qwen
.venv-qwen/bin/pip install qwen-tts soundfile
.venv-qwen/bin/python $G/generate_open.py design open-scene.json voices
```

If your scene is not in Spanish, change `"language"` too (for example, `"en"`) and add `"model_language": "English"`.

You get four voices for each character, from `voices/eusebia_1.wav` to `voices/eusebia_4.wav`. Listen, and take the number off the one you choose. Do it for **every** character:

```bash
mv voices/eusebia_3.wav voices/eusebia.wav

python3 -m venv .venv-chatterbox
.venv-chatterbox/bin/pip install chatterbox-tts soundfile
.venv-chatterbox/bin/python $G/generate_open.py speak open-scene.json voices open-clips
python3 claude-code/skills/game-voices/scripts/assemble.py open-scene.json out/open-scene open-clips
```

**The accent will not match our sample.** This script loads the general Chatterbox model. We loaded the [Castilian pack](https://huggingface.co/ResembleAI/Chatterbox-Multilingual-es-es) by hand, and that is what gives that accent. Its page has the files.

Whatever you use, say in the game that the voices are made with AI.

## A real voice: only yours, or with permission

You can also use a recording instead of an invented voice. There are two cases, and no third one:

1. **Your own voice.**
2. **The voice of somebody who has said yes in writing**, before you record.

Never the voice of anybody else: not an actor, not a singer, not a friend "as a joke", not a clip from the internet. It does not matter that the tool lets you.

The permission should say, in plain words:

- who gives it and who receives it, with the date and a signature;
- which recordings, and that an AI model will use them to say **new lines**;
- where: this game, its trailer, other games or not;
- languages, how long it lasts and whether it is paid;
- what they do not want to say, and whether they hear the lines before they go out;
- how to change their mind, and what happens then with the recordings and the clips.

This is not legal advice. If there is money in it, ask a professional.

How to do it:

1. Record about ten clean seconds in the language of the game: a quiet room, no music, the calm tone of the character. The model copies the mood and the noise too.
2. Save it as `voices/<who>.wav` and use the `speak` step of [section 6](#with-open-models-step-by-step). You do not need `design`.
3. Make three takes of each line. Transcribe them, throw away those with wrong words and listen to the rest. The owner of the voice listens too.
4. Keep the recordings and the permission in a private place. **Never in the repository**, and not in the game files either.

**When you publish, say it.** In the game and on its page: "voice made with AI, with the permission of its owner". In a video, turn on the platform's own label for AI content as well. Leave the watermark where it is.

## Let your agent do it

Install the [`game-voices`](../../claude-code/skills/game-voices/SKILL.md) skill and ask: `/game-voices the argument in the kitchen`.

Next: [pixel characters](02-pixel-characters.md)
