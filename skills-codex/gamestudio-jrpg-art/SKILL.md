---
name: gamestudio-jrpg-art
description: "Art direction for a JRPG with pixel characters in a 3D world, and also for pure 2D or full 3D: three directions to choose from, fixed rules, characters, places, combat, menus, cost on a phone, and five judges who look at the pictures. Use when a game looks generic, when the pieces do not seem to belong together, when a character gets lost in the background, or before you produce art in quantity."
argument-hint: "[character, place or screen] or [folder with pictures to review]"
user-invocable: true
allowed-tools: Read, Glob, Grep, Write, Edit, Bash, Agent, Workflow, AskUserQuestion
model: sonnet
---

# JRPG Art

If no argument is given, explain the usage and stop:
> Usage: `/jrpg-art [character, place or screen]`, for example `/jrpg-art the bell-ringer and her village square`. To review what you have: `/jrpg-art review art/`.

This skill takes one character and one place from an idea to a screen that reads on a phone. When that screen works, you repeat it. `/art-bible` writes the whole document and `/asset-spec` the list of pieces: use them after phase 2, not before.

**To review existing art**, go straight to phase 8:

- Separate cut-out figures from screenshots. Choose the leads and the screen people see most, not the whole folder.
- No captures: make the sheet with `--figures` only, and write that composition and light were not judged.
- No `rules.md`: leave `rules` out. The judges then say if the pieces agree with each other.

## Limits

- **Learn why a known game works. Do not trace it.** No artists, studios or games in a prompt, no palettes taken from their screenshots. [references/principles.md](references/principles.md) has twelve principles, with sources.
- Generating images can cost money or quota. Say how many you need and ask first.
- The program measures and the judges point. A person decides.
- One finished screen before ten half-made ones.
- If something you were asked for does not work, say it, with the picture.

## How will you draw?

| You have | You do | Watch out for |
|---|---|---|
| Only an image generator | Reference first, then sheets, with [references/prompts.md](references/prompts.md). Then real pixels with a script | It ignores sizes and tones, and changes details between pictures |
| Somebody who draws | The same card and the same checks. Draw the shape in black first | Details nobody sees at real size |
| Code | The list below | Stiff poses, arms like tubes |

Mixing them is normal. We generate the drawing, and code cuts it out, cleans it and moves it.

**Drawing with code.** Skip 3c and 3d, and go in this order:

1. Palette in a file, with a name for each tone.
2. The whole shape in one colour, at x1. Do not go on until it says who it is.
3. Pieces from back to front: far arm and leg, trunk, near leg, head, tool, near hand. Each one with its pivot.
4. Tones inside each piece, then one outline around the whole figure.
5. Export at x1 with a transparent background. Enlarge only to look at it.

| Your game | What changes |
|---|---|
| Pixel characters in a 3D world | Everything here |
| Pure 2D | The planes are layers. Light is painted, with a few lights on top. Skip lens and turn (rule 3) and, in phase 7, blur and shadows. The white model is flat grey shapes |
| Full 3D | No pixel size: fix the detail per metre and a short list of materials. For the props, `/blender-to-unreal` |

## Phase 1: What should they feel?

Write one sentence about the person who is looking: *"I want to stay in this village, and something is wrong with it."* Not "beautiful" or "epic".

Then make **three directions that could not be confused**. If two share light and palette, they are one. For each:

- a name and one sentence
- the hour, and where the light comes from
- three or four colours and one accent
- what the figures look like, and how big they are
- what you give up: every direction has a price

Show each with the same scene: one character, one place, one thing to do. A rough sketch is enough. The user chooses. If nobody can, choose and write that it was you. Write down why, and what is out.

## Phase 2: The fixed rules

Put them in `design/art/rules.md`, on one page. Judges will read it.

1. **One size of art pixel.** Points per metre for floor, walls and people. Ours is 32, so a door of 1x2 m is 32x64. Only portraits and interface may differ, and always enlarged by a whole number.
2. **Height of the character**, in art pixels and as a part of the screen. Ours takes about 14 % upright and 27 % lying down: it is normal that they differ. If the background gains detail, the character gains it too.
3. **Camera.** Angle, lens, and how much it may turn. Every angle you allow is an angle you have to build. Choose the visible width so that an art pixel is a whole number of screen pixels.
4. **Palette for each place:** four colours and one accent, and the emotion they serve. Two places in a row share at least two colours. Keep one colour for the big moment.
5. **Colour for each person.** Nobody else wears it in large areas.
6. **Light.** Where it comes from, its colour, and the colour of the shadow. Three to five tones for each material. The outline is the darkest tone of the material, not pure black. Do not paint a hard light on a sprite if the game adds its own.
7. **What stands out:** first the character and the danger, then the way, then the decoration.

## Phase 3: One character

**a. Card.** Shape in one word, pose at rest, tic, face, hair, clothes, own colour, walk, attack, six portraits. For a first screen, fill in only shape, pose, face, clothes and colour; the rest can wait. Mark what must be seen at 60 pixels and what is only for the portrait. A mole on a small figure is dirt.

**b. Shape.** Fill the cast in black. A large shape, a gap or a tool must say who it is. A thing worn **in front of the body** disappears in black: put it to one side. If the shape fails, stop here.

**c. Reference.** Front, three-quarter, side and back, on a flat background, next to an approved character. Correct it with a short list: *"redraw the attached sheet with ONLY these changes"*.

**d. Real pixels.** What a generator calls pixel art is a big picture of pixel art. Cut out, reduce and give it one palette ([sheet_to_sprites.py](https://github.com/DoubleN96/ai-game-studio-skills/blob/main/examples/pixel-character/sheet_to_sprites.py)).

**e. Body, one drawing at a time and enlarged:**

- **Neck:** the head sits on it and does not dance between drawings.
- **Mouth:** a fixed colour, never "the darkest tone on the sheet".
- **Hands:** thumb, wrist, and a reason to be there. No outline between hand and handle.
- **Elbows:** a forearm that narrows towards the wrist. A sleeve that ends at the edge of the sheet needs closing.
- **Gaps** between arm and body: at least 3x5 pixels, or it all becomes a ball.
- **Marks:** a scar or a mole stays on its side in every portrait.
- **Tools:** one, not one on the back and another in the hand.

**f. Portraits.** Same person as the figure, same clothes. Six intentions, not six emotions: *"look for what is missing in your own face"*. Change eyebrows, eyelids, mouth and tilt. Shadows in two or three patches with a hard edge.

**g. Movement.** One trunk that does not change, and pieces that move. The tool is a single drawing that turns. The far leg is darker. A pure profile looks like a puppet: draw the body from three-quarters. The side view in our templates is only for taking poses. The timing of a blow is in [tutorial 3](https://github.com/DoubleN96/ai-game-studio-skills/blob/main/docs/en/03-combat.md). We have no table for the walk.

## Phase 4: One place

1. **White model.** Boxes with the real camera and a character of the right size. Decide route, shadows and framing. If it does not work in white, texture will not save it.
2. **Three planes.** Near, to frame. Middle, where you play: the most contrast. Far, with less contrast and detail. A road needs a horizon: let the next place be guessed. The base of a far thing touches the horizon, or something that is drawn. Fog under it does not hold it up.
3. **Materials**, few and repeated.
4. **Plants by rule, not by hand:** *"tall ones behind the path, none in front of the group, none next to a chest, a neighbour or an exit"*. If the path moves, the plants move.
5. **Weather that says something.** Dust when they are apart, petals when they meet. One wind for everything.
6. **Life.** Who works here, what is half done, what moves when nobody touches it.
7. **Interiors.** They need a reason for the light, things in use and a neighbour with something to do. Bring the camera closer, and check upright that a wall does not eat the lower third.

**Upright and lying down are two compositions.** Frame both. A roof or a tree over the character is a mistake in the map, even if you draw a hole in it.

## Phase 5: Combat and effects

- **Who hits whom**, in one still picture and in grey. The contact drawing has the longest line of the body.
- **The answer starts on the same drawing as the contact.** Face and body, not only a white flash. Never more than three flashes in a second ([WCAG 2.3.1](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html)).
- **Fewer things at once.** Sparks leave from the point where the weapon touches. The number does not cover the face.
- **The camera** comes closer to what matters and goes back. It does not turn for decoration.
- **Flashes:** no more than three in one second, a switch for them and for the shake, and `prefers-reduced-motion` respected.
- **At night or at sunset**, look at the fight in grey. It is where our heroine gets lost.

## Phase 6: Menus and letters

- One main colour and one shape that repeats, taken from the world. The important thing is lighter; the rest steps back.
- Interface at full resolution, even if the world is drawn smaller.
- Letters: check accents and every language. On a phone, start from 16 px for reading (our choice) and 44 px for anything you touch ([WCAG 2.5.5](https://www.w3.org/WAI/WCAG22/Understanding/target-size-enhanced.html)).
- A box never covers the person who is talking.
- Style last. First somebody finds "save" in three seconds.

## Phase 7: What it costs on a phone

Three qualities, **one composition**. Low loses effects, never the place or the way.

| | Low | Medium | High |
|---|---|---|---|
| Blur of the distance | Painted | Short, or painted | Yes |
| Glow | Painted on the texture | Small | Yes |
| Shadows | Characters and big pieces | Yes | Softer |
| Plants and petals | Half, same places | Yes | More |
| Lights that move | One | Two or three | More, if you measured |

That table is a starting point, not a measure. Paint what does not change; calculate what moves. Large blurs, glow and layers of transparency are usually the dear part, not the small figures. Give each dressed map a limit: ours costs at most 15 % more than the empty one. Say on which real phone you measured, or write **not measured**.

## Phase 8: Look at it

**a. Measure.** The scripts are in `scripts/`, next to this file. They need Python 3 with Pillow and numpy.

```bash
S=.claude/skills/jrpg-art/scripts
python3 $S/check_art.py hero.png friend.png                     # colours, pixel size, shape, and who looks like whom
python3 $S/check_art.py hero.png --background square.png --at 62,242   # and the contrast with the place
python3 $S/check_art.py fight.png --figure 430,218,125,195      # a screenshot, with the box around the figure
python3 $S/check_art.py hero.png friend.png --json > measures.json
```

For the contrast, the background has **no figures in it** and is at the same scale as the figure. `--at` is the top left corner of the figure file, in the place where it will stand. Repeat it for each figure. `--figure` uses an oval, and a few pixels can change the result: try several boxes.

It prints lines that start with `LOOK`. Go and look: they are not verdicts. **No LOOK does not mean it is good.** In a test it said nothing about a lighthouse that floated and a keeper with the shape of a wizard. It finds the size of the pixel in flat art. **In a screenshot of a tilted 3D world it does not**, because the camera bends the grid: compare the pieces before they go in.

**b. One sheet.** Capture the game upright and lying down:

```bash
python3 $S/sheet.py sheet.webp --wide wide.png --tall tall.png --figures hero.png friend.png --height 130
```

`--height` is the height of the tallest figure on the phone, in screen pixels. Phone upright, phone lying down, grey, black shapes and real size, in one picture. Open it with Read before anybody else.

**c. Five judges.** With the Workflow tool, run [scripts/art_judges.js](scripts/art_judges.js) with these `args`:

```json
{
  "sheet": "sheet.webp",
  "pictures": [{"key": "square", "file": "wide.png"}, {"key": "hero", "file": "hero.png"}],
  "rules": "design/art/rules.md",
  "measures": "measures.json",
  "kind": "a JRPG with pixel characters in a 3D world, on a phone",
  "language": "English"
}
```

`rules`, `measures` and `language` are optional. It uses five agents: say so before you start. **They have done one real round.** They did not know which version was the corrected one, and all five gave it a higher score. Half a point can be noise. [The scores](https://github.com/DoubleN96/ai-game-studio-skills/blob/main/docs/en/11-jrpg-art.md#the-first-real-round).

Without the Workflow tool, [references/judges.md](references/judges.md) has the texts to copy, one new conversation for each. If you cannot open any, do the five topics yourself, one after another, and write **one judge** on the report. It is worth less, and less still if you made the art.

| Judge | Looks at |
|---|---|
| figure | Shape, pose, neck, mouth, hands, elbows, dirt |
| light | Grey, direction of the light, palette, accent |
| reading | Order of the eye, upright and lying down, what covers what, what each thing stands on, the four edges |
| together | If the pieces belong to the same game, outline included |
| own | If it is too close to something known |

First they describe what they see, and then they give an opinion. If the description is wrong, that report does not count.

The problems are a closed list, so that you can count:

`mixed pixel size` · `too many colours` · `silhouette does not read` · `looks like another character` · `broken anatomy` · `stiff pose` · `stray pixels` · `portrait is somebody else` · `merges with the background` · `no clear light` · `colour without a plan` · `floats or has no ground` · `a plane is missing` · `empty area` · `something covers the character` · `eye goes to the wrong place` · `text does not read` · `hit does not read` · `does not belong with the rest` · `generic` · `too close to a known work`

Eight times "merges with the background" is one bad rule, not eight mistakes.

**d. What a still picture cannot show.** Watch it move, frame by frame, and on a real phone. The judge of originality compares from memory: finding nothing proves nothing.

## Phase 9: Fix

1. **The rule before the piece.** If a problem repeats, change the rule or the program, not each drawing. [references/failures.md](references/failures.md) has ours, with pictures.
2. **Shape, then light, then detail.** Another texture does not fix a bad shape.
3. **One family of problem at a time, from the same camera.** Keep the picture of before.
4. **Put the two sheets side by side** and write what is better, what is the same and what is worse, over the whole screen. Somebody who did not make the change does it. If something is worse, undo it or say why you accept it. New judges cannot see this: they do not know the old version.
5. **When you find a mistake, look for its brothers.** One blue mouth was three.
6. After two failed repairs, go back to the last good one and ask for something smaller.
7. New judges each round. They do not know what you changed.

When you publish, change the name of the art folder with its content. A phone that mixes old drawings with new code shows mistakes that you do not have.

**Verdict: COMPLETE** if the screen has its rules, both captures, the sheet, five reports and the user's decision on each high problem. **Verdict: COMPLETE, ONE JUDGE** if all is there but the five topics came from one judge. **Verdict: BLOCKED** if something else is missing. Say what, and also what did not turn out well.

Next: `/art-bible` to write it all down, `/asset-spec` for the list of pieces, `/asset-audit` for names and sizes.
