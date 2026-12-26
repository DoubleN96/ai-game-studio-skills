# 9. From Blender to Unreal with an agent

[Español](../es/09-blender-a-unreal.md) · [All tutorials](../../README.md#tutorials)

> Run the commands from the `ai-game-studio-skills` folder. You need [Blender](https://www.blender.org/download/) 4.2 or later. For the last part, Unreal Engine 5.

We are making a game on a gaming laptop: RTX 4070 with 8 GB, and 16 GB of memory. Claude Code writes scripts, Blender runs them with no window, and Unreal receives the result. This is the first day, with the numbers and the mistakes.

| Before | After |
|---|---|
| ![A street with two simple houses, sparse dark grass and bare ground](../img/unreal-street-before.webp) | ![A street with a clockmaker's house, stone walls, roof tiles, a fountain and cobbles](../img/unreal-street-after.webp) |

Same engine and same machine. These two are frames of the running game, not touched up. Our first pictures were much lighter, and they were wrong. Section 3 tells how we found out.

## 1. Make one prop

A stone bench, from nothing. The [script](../../examples/blender-prop/make_bench.py) models it, bakes the stone into two textures and exports it. Then it **opens the exported file again and measures it**.

```bash
blender -b --factory-startup -P examples/blender-prop/make_bench.py -- out
```

On a Mac, write `/Applications/Blender.app/Contents/MacOS/Blender` instead of `blender`. On Windows, the path to `blender.exe`.

```text
size 1.60 x 0.45 x 0.48 m, 564 triangles, 2 textures
ok
```

![The stone bench](../img/blender-bench.webp)

You will find `SM_Bench.glb` in `out`. It does not need a graphics card. It took about ten seconds on our laptop.

Now break it. Change the pivot line to `(0, 0, 0.3)` and run it again:

```text
FAIL: the pivot is at (0.0, 0.0, 0.3), not at the centre of the base
```

Our first version of the check did **not** see this mistake: the bench looked right and stood on the floor. In a game, every bench would have been buried or floating. We only found out because we broke it on purpose. Do that with every check your agent writes.

## 2. Ask for the next one

```text
Read examples/blender-prop/make_bench.py. With the same structure, write make_lamp.py:
an iron street lamp, 3.2 m high, for a town that repairs clocks.
- One script, run in the background. Metres, pivot at the centre of the base.
- Its outline must be recognisable with everything in grey.
- Limit: 6,000 triangles, 1024 textures.
- Reopen the exported file and check size, floor, pivot, triangles and textures.
- Break the script on purpose once and show me that the check fails.
Render one picture and look at it before you tell me it is finished.
```

One prop for each request. In Claude Code, the whole method is a skill: `/blender-to-unreal the clockmaker's street`.

## 3. What our street cost

| Piece | Faces | Baking | File |
|---|---|---|---|
| House with the clock | 176,065 | 37 s | 78 MB |
| Blue house | 156,418 | 37 s | 80 MB |
| Ground with cobbles | 591,589 | 40 s | 123 MB |
| Fountain | 17,628 | 7 s | 13 MB |
| Bench | 4,234 | 2.5 s | 3 MB |
| Lamp | 1,620 | 2.3 s | 2 MB |

Two minutes of baking is nothing. **Almost 300 MB for one street is too much**, and the ground alone has more than half of the faces. The next version repeats a small piece of cobbles instead of modelling every stone.

Then we ran the game at 1920 x 1080, with the same still camera and no fight on screen:

| Street | Middle frame | Worst 1 % |
|---|---|---|
| Before | 11.2 ms | 12.4 ms |
| From Blender | 10.7 ms | 13.0 ms |

Both fit in the 16.7 ms that 60 frames per second allow. It is one run of each, and the new street replaces the old houses, so it does not prove that the new one is lighter.

**Measuring found two things that the pictures hid:**

- In the game everything was darker. The street was fine: our capture tool was wrong. We compared a picture with a real frame, point by point, and the tool was correcting the brightness twice. We had been judging the light on a false picture.
- The worn patches of plaster were missing in the game. It was loading small versions of the textures. Now it loads the full ones, and we have to measure the street again, because it may cost more.

Before you judge any light, compare one picture from your tool with one frame of the running game.

## 4. Keep the old one if it wins

The same day we also made the hero again in Blender. These two pictures still come from the tool that made everything too light.

| We kept this one | We threw this one away |
|---|---|
| ![The current hero, with a tense pose and a lively face](../img/unreal-hero-kept.webp) | ![The new hero, stiff, with inflated shoulders and hard hands](../img/unreal-hero-rejected.webp) |

The new one has 339,045 triangles, inflated shoulders and stiff hands. It lost. A script is very good at houses and bad at people.

Put both versions in the same engine and choose with your eyes, not by how much work each one took.

## 5. Look at the animation large, then measure it

Three days later we had a scene: our clock repairer runs down the street with a giant key while his neighbour throws a slipper at him.

![The hero runs with the key held away from his body, and his angry neighbour runs behind him](../img/unreal-chase.webp)

The first version was approved by two agents, and it was wrong: **the key went through his neck while he ran**. One agent had looked at the face. The other had looked at a sheet of small pictures, where it could not be seen. A person saw it at once, watching the video.

When we looked again, large and frame by frame, there was more. The backpack floated behind his back. When he looked over his shoulder, a hole opened between neck and shirt. When he braked, the key went into his thigh.

Now a program measures the distance between the key and the body in every frame, and fails if they touch. We ran it first on the rejected version, to be sure that it failed. Then on the new one: 3,371 frames of video and 2,522 of play, with no contact. In the video, the key is never closer than 25 cm to his neck.

```text
Animation review of <scene>.
1. Open the frames at full size, one by one where something moves fast. No contact sheets.
2. For each frame: neck, hands, mouth, what they carry, clothes, and what is behind.
3. Write a check that measures the distance between <object> and the body in every
   frame of the video and of a real game. Run it first on the bad version: it must fail.
4. Tell me what the check cannot see.
```

The last line matters. The check knows nothing about faces: in this same scene, the neighbour's arm crosses her face for a moment, and only looking finds that.

## 6. What still looked wrong on the first day

- **The front of the houses and the hero are too dark.** With the true brightness, the low sun leaves them in shadow.
- **The street is a stage set.** The houses stand in a row and face the camera. One should turn and another should step forward.
- **The lit windows are flat yellow.** There must be a room behind the glass.
- **The grass is dark spikes on bare ground.** It has to cover the soil, take its colour at the base and let the light through.
- **The leaves in the air are yellow squares** when they pass close to the camera.

Write this list for your own level before you add anything new.

## More skills for this

We read these two free collections and installed 22 of their skills. They are instructions in text, and none of the ones we chose runs anything by itself:

- [blender-skills](https://github.com/arjun988/blender-skills) (MIT): export, collisions, levels of detail, UVs, textures, rigging.
- [awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) (Apache-2.0): Niagara, Blueprints, C++ and behaviour trees in Unreal.

Read a skill before you install it, always. It is text that your agent will obey.
