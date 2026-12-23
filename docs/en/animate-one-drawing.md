# Animate one drawing with a skeleton, and ask for pain

One AI drawing, cut into pieces, and a skeleton in code that moves it. The image generator does not animate anything: it only gives us the missing faces and views.

## First version

![First version: she turns with her whole body and the monster barely reacts](../img/animation-v1.gif)

The brief was a fluid combo. Her turn worked. The monster took three hammer blows with the same face.

## Second version

![Second version: the monster folds, howls and staggers](../img/animation-v2.gif)

The correction was one sentence: "The enemy needs to react to the pain". That gave us two new sheets and a table of reactions:

| Hit | What the monster does |
|---|---|
| 1 | Eyes squeezed shut, folds towards the hit, hand to its belly |
| 2 | Mouth open, full spin, staggers |
| 3 | Squashed, thrown back, falls to its knees and fails its first try at getting up |

The reaction starts on the same drawing where the hammer lands. Arms and twigs arrive a little late, and every hit knocks some straw loose.

## The full prompts

Both were sent to GPT with a reference image: the approved character.

### The monster: pain, dazed, exhausted and back view

```text
Expression and turn-around sheet of the straw scarecrow monster in the attached reference image. Exactly FOUR figures in one single row, left to right, wide green gaps, same monster, same size, same proportions, same straw body with a stitched pale patch on the belly, violet scarf, pale shoulder patches, twigs and spiky straw hair, arms on hips, legs in the same place in all four.
Figure 1: PAIN. Same front pose. Both eyes squeezed tightly shut into thick dark slanted creases ( > < ), brows crushed together over them, mouth WIDE OPEN in a howl: a big dark irregular hole in the straw with a few broken straw teeth, cheeks pushed up.
Figure 2: DAZED. Same front pose. One eye shut tight, the other half open with its small pupil looking away, mouth crooked and half open, brow lifted on one side.
Figure 3: EXHAUSTED. Same front pose. Heavy eyelids covering most of both eyes, brows sloping sadly outwards, mouth a drooping open line, panting.
Figure 4: BACK VIEW of the same monster: only straw on the head and back, no face, the violet scarf knotted behind, a sewn patch, the twigs growing from its back.
No blood, no tears, no wounds.
PIXEL FORMAT: true low-resolution game sprite enlarged, same chunky pixel art technique as the attached reference; every art pixel is one large uniform square, no smoothing, no blur, no dithering, no text, no numbers, no grid lines, no shadow, no effects, flat pure #00FF00 green background everywhere including inside holes. Each figure is about 66 art pixels wide and 99 art pixels tall. Wide landscape image.
```

### Her: effort, shout and concentration

```text
Head sheet of the young woman in the attached reference image (all four figures are the same character). Only her HEAD, cut at the neck, no scarf, no body. A grid of 5 columns x 3 rows, wide green gaps, every head the same size, the same face, the same long black hair cut off just under the jaw.
Columns are the turn of the head, each exactly 45 degrees more: column 1 FRONT, column 2 THREE-QUARTER looking right, column 3 exact PROFILE looking right, column 4 THREE-QUARTER BACK (seen from behind her, only cheek edge and ear, looking away to the right), column 5 BACK.
Rows are the face. Row 1 EFFORT: brows down hard, eyes narrowed, clenched teeth showing. Row 2 SHOUT: brows down, eyes open and fierce, mouth wide open. Row 3 CONCENTRATION: calm lowered brows, steady narrowed eyes, lips closed and firm.
She is an adult woman, beautiful and determined.
PIXEL FORMAT: true low-resolution game sprite enlarged, same chunky pixel art technique as the attached reference, each head only about 15 art pixels wide and 15 art pixels tall; every art pixel is one large uniform square, no smoothing, no blur, no dithering, no text, no numbers, no grid lines, no shadow, flat pure #00FF00 green background everywhere. Wide landscape image.
```

## What changed in how we asked

- **From "fluid" to specific gestures.** "Both eyes squeezed into thick dark creases, mouth a big dark hole in the straw" can be drawn. "Make it hurt" cannot.
- **Every face on one sheet.** They come out the same size, so you can swap them without the head jumping.
- **Write down what must not change.** Same body, same pose, same legs.
- **Give the size in real pixels.** The generator gets close but does not obey: you still have to fix it with code.

## Be careful

This is one test with two characters. A straw body forgives a lot; one with clothes and hair costs much more. The skeleton code is not in this repository yet.
