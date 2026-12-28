# 11. The art of a JRPG: one character and one place

[Español](../es/11-arte-jrpg.md) · [All tutorials](../../README.md#tutorials)

> Run the commands from the `ai-game-studio-skills` folder, in a new terminal, with the [tools](../../README.md#tools-for-the-tutorials) installed.

![The same valley, before](../img/jrpg-valley-before.webp)
![And after](../img/jrpg-valley-after.webp)

Same map, same people. The palette, the plants and the angle of the camera changed, from 30° to 18°. It all comes from one decision: what this place has to make you feel. This is the whole road, with the pictures of our RPG in development, and also with what is still wrong.

Skill: [`jrpg-art`](../../claude-code/skills/jrpg-art/SKILL.md). In Claude Code: `/jrpg-art the bell-ringer and her square`. In Codex: *"Use gamestudio-jrpg-art for…"*. It works for pixel characters in a 3D world, for pure 2D and, with fewer rules, for 3D.

## 1. One sentence, and three directions

*"I want to stay in this village, and something is wrong with it."* That sentence decides more than any palette.

Before you draw, ask for three directions that could not be confused, with the same scene in all three. If two share light and colours, you have two, not three. Choose one and write down what you give up.

## 2. The rules that do not move

One page. These are ours:

| Rule | Ours |
|---|---|
| Art pixel | 32 for each metre, on floor, walls and people |
| Character | About 60 pixels tall |
| Camera | 30° down, 18° on the roads. It does not turn |
| Width you see | 14 floor tiles lying down, 6 upright |
| Outline | The darkest tone of the material. Not black |
| Tones | 3 to 5 for each material |
| Colour for each lead | Blue, copper, green, garnet. Neighbours do not wear it in large areas |

## 3. The character

First the [card](02-pixel-characters.md#1-write-the-card) and the black shape, from tutorial 2. Then one reference, with four views:

![Four views of the bell-ringer on green: front, three-quarter, side and back](../img/jrpg-reference.webp)

This is part of the real text. The skill has [the templates](../../claude-code/skills/jrpg-art/references/prompts.md):

```text
FOUR views of her standing in one row: front, three-quarter, side facing right, back.
Each figure exactly 60 pixels tall, head 16 pixels tall and 14 wide.
[...] Posture: weight on one leg, hip slightly tilted, one hand touching the rope, chin low, looking far away.
[...] uniform big square pixels, dark violet outline, 3 tones per material, big clean colour clusters,
no dithering, no anti-aliasing, no gradients, no stray pixels. Flat pure green #00FF00 background
```

It looks like pixel art. Measure it:

```bash
S=claude-code/skills/jrpg-art/scripts
python3 $S/check_art.py docs/img/jrpg-reference.webp@60,30,350,700
```

```text
docs/img/jrpg-reference.webp@60,30,350,700
  art pixel: 10.8 px (100%), in 10 of 15 tiles
  figure: 312x624, 138 colours that matter (28999 exact)
  at 48 px: 94% of the shape survives, 64% of the box is full
  LOOK too many colours: 138, and the limit is 48
No LOOK does not mean it is good. Not checked: anatomy, things that float, direction of the light, generic shapes, composition.
```

The pixel measures 10.8, which is not a whole number. So she is 58 pixels tall, not the 60 we asked for. And there are thousands of colours where the eye sees twenty. The numbers after `@` are the box of the first figure.

After [cutting and reducing](02-pixel-characters.md#4-turn-the-sheet-into-sprites) with code, and some work by hand, this is what goes in the game:

![Eight drawings of her attack](../img/jrpg-attack.webp)

```bash
python3 $S/check_art.py docs/img/jrpg-attack.webp@0,0,256,160
```

It has 23 colours that matter. The pixel measures 2 because we enlarged the picture for this page.

The generator's walking strips changed size and foot between drawings. We kept one trunk and moved the legs with code.

### Six portraits

![Six portraits of the bell-ringer](../img/jrpg-portraits.webp)

Each one is something she wants, not an emotion. "Alarm" is *"look for what is missing in your own face, not in theirs"*. In one of the six, a hand comes in.

Look at the mole. It changes cheek. We saw it while we wrote this page: [the picture, large](../img/jrpg-mole.webp).

### In her place

| Before | After |
|---|---|
| ![Four characters standing in the same way](../img/jrpg-cast-before.webp) | ![The same four, with their own pose and shape](../img/jrpg-cast-after.webp) |

Only the four in front changed. Before, they all stood with their arms down. Now the pose says who they are.

Behind them you can see a mistake of ours: a neighbour in blue and two with green, colours that we had reserved. And the neighbours have almost no outline. They look like another game.

## 4. The place

**First, white.** The real camera, the real shadows, and boxes. Here you decide the way and the frame:

![The square as grey boxes](../img/jrpg-square-1-grey.webp)

**Then materials.** It is correct, and nobody lives there:

![The square with stone, wood and tiles](../img/jrpg-square-2-materials.webp)

**Then life.** Neighbours, fruit, plants, a table with the plates still on it:

![The square with neighbours, flags, plants and food](../img/jrpg-square-3-life.webp)

The heroine in these three is the old one. The square came first.

**On a road you need a horizon.** Before, the wheat reached the top edge. We lowered the camera and added what is far away:

| Before | After |
|---|---|
| ![Wheat up to the edge](../img/jrpg-path-before.webp) | ![Sky, houses and hills behind the wheat](../img/jrpg-path-after.webp) |

**A palette is a decision about the story.** The valley at the top of this page was earth on earth. It is where our characters find each other, so we kept the pink for it. Plants follow rules, not coordinates: tall ones behind the path, none in front of the group. If the path moves, they move. The white cloud is a character, but it is the lightest thing in the picture: the eye goes to it before the heroine, and it covers the creature behind. Not fixed.

**Upright is another composition.** The same place, at the same time:

![The valley on an upright phone](../img/jrpg-valley-upright.webp)

Half of the screen is treetops. The mantis that waits on the left in the wide picture is not here.

## 5. The blow

![The bell-ringer hits a creature at sunset](../img/jrpg-hit.webp)

The longest line of her body points at the creature. But look at the mallet: its head is on the ground, and the sparks leave from much higher. **The weapon does not touch where it shines.** The centre of the flash belongs at the tip of the weapon. It is not fixed. Timing, pauses and shake are in [tutorial 3](03-combat.md).

Look at it in grey too, or ask the program. The box goes around her:

```bash
python3 $S/check_art.py docs/img/jrpg-hit.webp --figure 430,218,125,195
```

```text
docs/img/jrpg-hit.webp
  art pixel: no grid found (drawn 1:1, or smooth), in 0 of 25 tiles
  against the background: light 10.4, colour 24.3
  LOOK merges with the background: light difference 10.4, under 12: only the colour separates it (24.3)
No LOOK does not mean it is good. Not checked: anatomy, things that float, direction of the light, generic shapes, composition.
```

Only the blue separates her from the field. That is not solved.

It also says that there is no pixel grid, and you can see one. The camera is tilted and bends the grid, so the program does not find it. **It measures the size of the pixel in flat art, not in a screenshot of a 3D world.**

## 6. What it costs

![The road in low quality](../img/jrpg-path-low.webp)

This is low quality. Compare it with the one above: you lose the blur, some plants and some shadows. The place and the way are the same.

Dressing the valley took it from 59 to 70 drawing calls, and from 132,338 to 184,492 triangles, in medium quality. Our limits are 180 and 250,000. **We have not checked how smooth it is on an ordinary phone.** A budget is not a measure.

## 7. The sheet, and the five judges

```bash
python3 $S/sheet.py out/sheet.webp --wide docs/img/jrpg-valley-after.webp --tall docs/img/jrpg-valley-upright.webp \
  --figures docs/img/jrpg-attack.webp@0,0,256,160 docs/img/jrpg-attack.webp@1792,0,256,160 --height 120
```

This is the one we made with the whole cast:

![Phone upright and lying down, in colour and in grey, the cast in black and at real size](../img/jrpg-judges-sheet.webp)

Look at the black shapes for a minute. Only half of the bell-ringer's ring of rope is left, and it looks like an arm on the hip: it hangs in front of the dress. The cook was drawn as a pot with two handles, and the handles are not there. In colour we had not noticed.

The skill gives this sheet to [five judges](../../claude-code/skills/jrpg-art/scripts/art_judges.js): figure, light, reading on a phone, pieces that belong together, and originality. They choose problems from a closed list, so you can count them. Eight times "merges with the background" is one bad rule, not eight mistakes.

### The first real round

An agent drew this scene with the skill, only with code. First the first version, then the corrected one (the text is in Spanish):

![A lighthouse keeper with a staff, and a far lighthouse on a rectangle of fog](../img/jrpg-test-before.webp)
![The same scene: the lantern hangs from a short hook and the rectangle is gone](../img/jrpg-test-after.webp)

We gave each version to five different judges, and did not tell them that there was another one. Another five looked at our RPG:

| Judge | First version | Corrected | Our RPG |
|---|---|---|---|
| Figure | 5.5 | 6.5 | 6.5 |
| Light | 6 | 6.5 | 6.5 |
| Reading on a phone | 5 | 6 | 6 |
| Pieces that belong together | 5.5 | 6.5 | 6 |
| Originality | 5.5 | 6.5 | 6.5 |

- **They saw what the program cannot see.** In the first version, two judges pointed at the staff, which makes her look like a wizard, and the ones who looked at the lighthouse saw the rectangle under it. `check_art.py` had said nothing.
- **They also saw what we did not fix well.** Upright, the corrected lighthouse still floats in the sky.
- **In our RPG** they found things we already knew, like the cloud, the neighbours and the mallet. And others that we did not: in the attack the bell-ringer loses her scarf and her rope, and the old man with the crook is too close to a very well-known wizard.
- **No score reaches 7**, which for these judges means "could be sold today".

It is one round, and the judges are the same language model. Half a point can be noise. We do not know what a person would say.

## What we did not get

- **The black shapes of two leads** do not keep their best idea.
- **The mole** changes cheek in three of six portraits.
- **The fight at sunset and the valley at night** do not read well in grey. At night the difference of light is about 7, and our limit is 12.
- **The blow:** the sparks do not leave from where the mallet touches.
- **The neighbours** wear reserved colours and have almost no outline.
- **The cloud** takes the eye in the valley and on the road.
- **On the road** we won a horizon, but the character does not stand out more than before.
- **Upright**, some streets still have [roofs over the character](../img/jrpg-roofs.webp). That picture is from 27 December.
- **Feet** still slide a little when they walk.
- **A real phone:** not measured.
- Our limits (48 colours, 12 of light, 75 % for shapes that are alike) come from looking at our own pictures. They are not a standard.

All of them, with the reason and the fix: [our failures](../../claude-code/skills/jrpg-art/references/failures.md). Why known games work, with sources: [twelve principles](../../claude-code/skills/jrpg-art/references/principles.md).

The pictures are © Stratoma AI and are not under the MIT licence. Make your own.

Back to the [start](../../README.md)
