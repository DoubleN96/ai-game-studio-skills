# 2. Pixel characters with a personality

[Español](../es/02-personajes-pixel.md) · [All tutorials](../../README.md#tutorials)

> Run the commands from the `ai-game-studio-skills` folder, in a new terminal, with the [tools](../../README.md#tools-for-the-tutorials) installed.

![Attack animation of a bell-ringer in pixel art](../img/bell-ringer-preview.gif) ![Attack animation of an ice cutter in pixel art](../img/jara-attack.gif)

The first version of our heroes was correct and nobody remembered them. This is the method we used to give them a character. The new sheets are **tests for our RPG in development**, not final art.

| Before | After |
|---|---|
| ![Old village square](../img/square-before.webp) | ![Square with the new characters](../img/square-after.webp) |

![Six old portraits above, and the same six expressions redrawn below](../img/portraits-before.webp)
![The new portraits](../img/portraits-after.webp)

## 1. Write the card

Copy this and fill it in before you draw anything:

```text
In one sentence:   what she does, and what she is hiding
Silhouette:        the shape you would know in black, from far away
Pose at rest:      where her weight and her hands are
Tic:               a small gesture, repeated, with its timing
Face:              shape, nose, eyebrows, eyes, mouth, and one thing that is not symmetrical
Hair:              one big mass, one medium, one small
Clothes:           what has worn out, and why. What did she inherit?
Colour:            one colour that nobody else in the cast uses
Attack:            how does she move the weight? What does her job teach her?
Six expressions:   what she wants in each one, not just "sad" or "angry"
```

Our bell-ringer, for example: a coil of rope as big as her torso. She smiles with one side of her mouth. Her fingers tap the rope: long, long, short. She does not swing her clapper like a sword. She lets it fall and follows it.

Mark what must be **visible at 60 pixels** and what belongs **only in the portrait**. A mole on a tiny sprite is dirt.

## 2. Test the silhouette

![Four black silhouettes, large and at game size](../img/silhouettes.webp)

Fill the cast in black and shrink it to real size. If you cannot tell who is who, go back to the card. Colour will not save it.

## 3. Generate one good reference, then the animations

We used [agent-sprite-forge](https://github.com/0x0funky/agent-sprite-forge) (MIT, by 0x0funky) with image generation from Codex. It uses your plan's quota. Without `--execute` it only shows what it would do.

First make the **master**: the character from the front and the side. Download the tool next to this repository and copy our two texts as a start:

```bash
git clone https://github.com/0x0funky/agent-sprite-forge ../agent-sprite-forge
cp examples/pixel-character/bell-ringer-master-prompt.txt ../agent-sprite-forge/master.txt
cp examples/pixel-character/bell-ringer-attack-prompt.txt ../agent-sprite-forge/attack.txt
cd ../agent-sprite-forge
python3 skills/generate2dmedia/scripts/cli_media.py image --route codex-cli \
  --prompt-file master.txt --output-dir gen/master --project-dir . --execute
```

Write your own character in `master.txt`. Correct it until it is right, one short list of changes at a time, with a new `--output-dir` for each try. Then use the picture as the reference for every animation:

```bash
python3 skills/generate2dmedia/scripts/cli_media.py image --route codex-cli \
  --prompt-file attack.txt --reference gen/master/generated.png --output-dir gen/attack --project-dir . --execute
cd ../ai-game-studio-skills
```

If you do not want to spend quota, go to step 4: our finished sheet is in this repository.

These are the real texts for the animation above: [master](../../examples/pixel-character/bell-ringer-master-prompt.txt) and [attack](../../examples/pixel-character/bell-ringer-attack-prompt.txt). What makes them work:

- One sentence for each frame: ready, load, load, top, whip, hit, hold, recover.
- Where the **weight** is, and what arrives late: hair, skirt, rope.
- A flat `#00FF00` background, a grid of 4 by 2, and room around each figure.
- What it is not: "never a sword pose".

## 4. Turn the sheet into sprites

Image models draw "pixels" that do not fit a grid. This script cuts out the background, shrinks to real pixels, puts every foot on the same line and gives all frames one palette.

```bash
python3 examples/pixel-character/sheet_to_sprites.py \
  examples/pixel-character/bell-ringer-attack-sheet.webp out/bell-ringer \
  --grid 4x2 --height 64 --colors 28 --ms 140,120,120,160,50,90,120,140
```

```text
8 frames of 78x80, 28 colours, green background -> out/bell-ringer/
```

![The eight finished frames](../img/bell-ringer-strip.png)

With your own sheet, change the first path to `../agent-sprite-forge/gen/attack/generated.png`. You also get `silhouettes.png` and `preview.gif`. The script looks at the corners to see if the background is green (`#00FF00`) or magenta (`#FF00FF`). With any other colour it stops and tells you. Choose the one your character does **not** wear: magenta for someone in green, green for someone in pink or purple.

## 5. Timing is the personality

Look at the numbers after `--ms`. The top of the swing lasts 160 ms and the whip 50. That difference is the blow. Same drawings, equal times, and she looks like a puppet.

The full sheets, with walk, portraits and silhouettes: [bell-ringer](../img/sheet-olalla.webp), generated with the tool above, and [ice cutter](../img/sheet-jara.webp), drawn with our own code.

## 6. Check it

- Play it at real size, over the real background.
- Cover the face. Is it still her?
- Put two characters doing the same thing side by side. They should do it differently.
- Look for a sixth finger, a belt that changes sides, a scar that jumps to the other cheek.

Next: [combat that you can feel](03-combat.md)
