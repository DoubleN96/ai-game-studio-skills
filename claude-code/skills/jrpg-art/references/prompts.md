# Texts for image generators

If you draw by hand or with code, you do not need this page.

Fill in what is between braces. Describe what you want to **see**. Do not write names of artists, studios, games, films or series: you get a copy, and it is somebody's work.

- **Used by us:** the texts for reference, correction, walk, attack and portraits come from the ones we wrote for our RPG, in December 2026, with one generator (Nano Banana, in Google Flow).
- **Not tried yet:** direction, place, material and enemy. They follow the same rules, but we have no result to show.

Before you start: say how many images you need and ask if there is a cost. We used 8 or 9 for each character.

## The end of every figure text

Paste it at the end. We call it `{PIXEL}`.

```text
Low pixel resolution: uniform big square pixels, {dark violet} outline, 3 tones per material, big clean colour clusters, no dithering, no anti-aliasing, no gradients, no stray pixels. Flat pure green #00FF00 background, no ground, no shadow, no text, no numbers, no frame lines.
```

If the character wears green, use magenta `#FF00FF`. If you have an approved character, attach it and add *"same pixel art style and same pixel size as the reference"*.

## Direction (three times, with the same scene)

```text
Game screen, {phone upright | landscape}. {One character: shape, clothes, colour} stands in {place} and is about to {action}.
It should feel like {sentence of phase 1}.
Hour and light: {hour}, light from {side}, {warm | cold}; shadows tint towards {colour}.
Colours: {three or four}, and {accent} only on {what matters}.
Near: {frame}. Middle: {where you play}. Far: {horizon}, with less contrast.
The character is {a sixth} of the height of the screen and separates from the background also in black and white.
No interface, no text.
```

## Reference: four views

```text
Character sheet. FOUR views of the same person standing in one row: front, three-quarter, side facing right, back. Each figure exactly {60} pixels tall, head {16} pixels tall.
Who: {age, job, character in three words}. Silhouette like {one object}: {the big shape, and what sticks out to one side}. Clear gaps of background between {arm and waist}.
Hair: {one big mass}. Face: {shape, eyebrows, one thing that is not symmetrical}.
Clothes: {pieces, what is worn out}. Main colour {colour}; accent {colour}.
Posture: weight on {leg}, {what each hand does}, looking {where}.
{PIXEL}
```

Ask for the size, and measure it afterwards. We asked for 60 pixels and got 58.

## Correction

```text
Redraw the attached sheet with ONLY these changes:
1. {change}
2. {change}
3. {change}
Everything else stays the same: same face, same clothes, same size, same pixel size, same four views.
```

Three changes at most. If the fourth try is not better, the problem is in the card.

## Walk

```text
Sprite strip: walk cycle of the person of the reference, side view facing RIGHT. 8 frames in one row, evenly spaced, same size, same invisible ground line, every figure {60} pixels tall.
Their walk: {long steps | short and heavy}, {what the hands do}, {what swings late}.
1 contact, near leg forward. 2 weight down on the near leg. 3 passing. 4 high point. 5 contact, far leg forward. 6 weight down on the far leg. 7 passing. 8 high point. The far leg is darker.
{PIXEL}
```

Ours changed size and foot between drawings. Take the poses from it, and move one fixed trunk with code. That is why it asks for a side view. If the drawings go straight into the game, ask for three-quarters: a pure profile looks like a puppet. We have not tried that change.

## Attack

```text
Sprite strip: {first | second} half of an attack of the person of the reference, side view facing RIGHT. {5} frames in one row, very widely spaced, same figure size, same ground line.
Weapon: {one object, material, how long compared to the arm}, held {how}. Only one, and nothing on the back.
1 {guard: where the weight is}. 2 {leans back}. 3 {highest point}. 4 {step}. 5 {whip: what arrives late}.
The face is always visible. No motion trails, no effects.
{PIXEL}
```

## Portraits, two at a time

```text
Two large head-and-shoulders portraits of the same person of the reference, side by side, for a dialogue box. Each bust fills the height of the picture and is cut straight at the bottom. Both look towards the {left}.
Shadows in 2 or 3 flat patches with hard edges. Hair in big locks. One {warm} light from the upper {right}, {cool violet} shadows.
Same face, same clothes. {The mole | the scar} is under the eye on the {RIGHT} side OF THE PICTURE in both.
LEFT bust: {what this person wants: "looks for what is missing in her own face, not in yours"}; {eyebrows, eyelids, mouth, tilt}.
RIGHT bust: {the same for another intention}.
{PIXEL}
```

Say on which side of the **picture** a mark goes, and check it. We wrote "her left eye", and it jumped to the other cheek in three portraits of six.

## Enemy

```text
An original creature for a game: {what it was before | what it is made of}. Silhouette like {object}: {what sticks out}. It attacks with {part}, so that part is {bigger | brighter}.
THREE figures in one row, same size: resting, about to attack (the body goes the other way first), in pain (eyes, mouth and body all change).
{PIXEL}
```

## Place, only to choose light and colour

```text
{Place} seen from {angle}, with nobody in it. {Hour}, light from {side}. Near: {frame}. Middle: an empty strip where people walk. Far: {next place}, pale.
Four colours: {list}. Accent: {colour}, only on {thing}. What has just happened here: {trace}.
No text.
```

Use it as a painting to decide. Do not cut pieces out of it for the game.

## Material

```text
Flat square texture of {material} seen from the front, {32x32} pixels enlarged, that repeats without a visible seam. 4 tones. Even light, no shadow, no border, no perspective, no single stain that would be noticed when it repeats.
```

Put it in a 4 by 4 grid before you accept it.

## When you get it back

1. Look at it large. Fingers, arms, belt, marks, tool.
2. Is it somebody known? If you think of a name, change the shape and the costume, not only the colour.
3. Real pixels with a script, and `check_art.py`.
4. Keep the text and the picture together. You will need them for the next character.
