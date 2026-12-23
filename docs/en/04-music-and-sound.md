# 4. Music and sound

[Español](../es/04-musica-y-sonido.md) · [All tutorials](../../README.md#tutorials)

> Run the commands from the `ai-game-studio-skills` folder, in a new terminal, with the [tools](../../README.md#tools-for-the-tutorials) installed.

Sound is half of a good hit. You can start with nothing but Python and `numpy`.

```bash
python3 examples/sound/synth.py out/sounds
```

```text
out/sounds/loop.wav: 8.57 s
out/sounds/hit.wav: 0.60 s
out/sounds/coin.wav: 0.40 s
out/sounds/jump.wav: 0.16 s
out/sounds/error.wav: 0.35 s
```

[Listen to the loop](../../examples/sound/loop.mp3). It is simple on purpose. Everything comes from [one short script](../../examples/sound/synth.py) with no samples, so there is no licence to worry about. Change the chords, the tempo and the notes, or ask your agent to do it.

We made all the music and effects of [Bolas de Feria](https://stratomai.com/en/games/bolas-de-feria) this way, with a longer script.

## A hit has three layers

1. **Click:** a very short noise. It gives precision.
2. **Body:** a low note that falls quickly. It gives weight.
3. **Tail:** dust, metal, wood. It says what you hit.

Play it with the pitch moved a little each time, between 0.95 and 1.05. The same sound repeated a hundred times becomes a machine gun.

```js
source.playbackRate.value = 0.95 + Math.random() * 0.1;
```

## Mixing in a game

- **Eight sounds at once is plenty.** If more arrive, drop the oldest quiet one.
- **Music steps back** when someone speaks or a finisher starts. The [voice player](01-voices.md#5-put-it-in-the-game) has a `duck` function for that.
- **Rising notes for combos.** Each hit in a chain goes up one note of the scale. When the chain breaks, start again.
- **Measure loudness.** We aim at about −16 LUFS for the **whole mix**, with everything playing. The loop alone must stay under that, to leave room for effects and voices. Ours gives −19.8:

```bash
ffmpeg -hide_banner -i out/sounds/loop.wav -af ebur128 -f null - 2>&1 | grep "I:" | tail -1
```

- **Loops without a gap.** Use Web Audio with `source.loop = true` and WAV or OGG. MP3 adds a little silence at the ends.
- Separate buttons for music, effects and voices. Remember the choice.
- Nothing sounds before the first tap. Stop everything when the tab is hidden.

## What we used in each game

| Tool | Where | Check before you sell |
|---|---|---|
| Our own scripts | Bolas de Feria, music in Zarpitas and Gomi Asedio | Nothing. It is your code. |
| [Mirli Soundbox](https://github.com/mirli-ai/soundbox), effects from a description | Zarpitas, Gomi Asedio, Chispa Abisal | Its licence and the one of the model it downloads |
| Google Flow Music | Marea Chispa (music and effects), Chispa Abisal | Your plan's terms on commercial use |

A free sound is not always a sound you can upload to a public repository. Many licences let you use it inside a game but not share the loose file. That is why this repository only contains sounds made here.

With the studio: `/team-audio boss fight`.

Next: [multiplayer](05-multiplayer.md)
