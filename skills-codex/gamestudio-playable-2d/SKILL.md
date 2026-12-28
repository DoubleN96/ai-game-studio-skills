---
name: gamestudio-playable-2d
description: "Assemble a playable 2D minigame packaged in a single self-contained HTML file: wire the sprites and animated sets from sprite-2d/animate-2d onto a map from map-2d, add input, collision, a game loop and a runtime that plays the packaged frames, then play it in a headless browser and fix what is wrong before shipping. Use to turn finished 2D assets into one runnable HTML you can open or embed. Not for making the assets themselves (sprite-2d, animate-2d, map-2d)."
argument-hint: "[the minigame to assemble] or [a folder of finished 2D assets]"
user-invocable: true
allowed-tools: Read, Glob, Grep, Write, Edit, Bash, Agent, AskUserQuestion
model: sonnet
---

# Playable 2D

> Method ported from [agent-sprite-forge](https://github.com/0x0funky/agent-sprite-forge)
> by 0x0funky (MIT). See [NOTICE.md](https://github.com/DoubleN96/ai-game-studio-skills/blob/main/NOTICE.md).
> The original's Python scripts are not included here. The agent does those steps with its own code (Pillow, FFmpeg), or you install the original.

Take finished 2D assets and build one playable minigame in a **single
self-contained HTML file** — sprites, frames and data inlined or referenced
locally, no build step, runs in the browser with no sign-up. This is the last mile
after the art pipeline.

If no argument is given, explain usage and stop:
> Usage: `/playable-2d [what to assemble]`, e.g. `/playable-2d a one-screen arena with the lantern-keeper dodging gummies`, or point it at a folder of finished assets.

## Use when

- Finished sprites/animations ([sprite-2d](../gamestudio-sprite-2d/SKILL.md),
  [animate-2d](../gamestudio-animate-2d/SKILL.md)) and a map ([map-2d](../gamestudio-map-2d/SKILL.md))
  exist and the user wants something to actually play.
- You need a shareable, embeddable HTML build with no toolchain.

## Do not use when

- The assets are not made yet — make them first with the three skills above.
- A full engine project is wanted (Godot/Phaser export lives in `map-2d` and
  `sprite-2d`); this skill is for the single-file playable.

## Inputs it expects

- One or more packaged sprite sets with `animation.json` (durations, fps, source
  size and anchor) and a PNG sheet or fallback.
- A validated map bundle (collision, exits, spawns) or a baked scene plate, from
  `map-2d`.
- The game rules in one sentence: goal, input, win/lose, and one or two systems.

## Build

1. **Scope one screen.** Pick the smallest loop that is fun: one goal, one input
   scheme, one or two systems. Reuse the studio's `web-artifacts` approach — plain
   HTML + canvas, no heavy framework for a small game.
2. **Lay out the file.** One HTML document: a `<canvas>`, the game script, and the
   runtime that draws packaged frames. Keep art as local files beside the HTML, or
   inline small assets as data URIs when a truly single file is required.
3. **Load assets from their contracts.** Read `animation.json` for frame timing,
   `sourceSize` and `sourceAnchor`; read the map bundle for collision and spawns.
   Do not re-measure art by eye — the contracts carry the numbers.
4. **Wire the loop.** Fixed-timestep update, input, collision against the map
   data, sprite state machine (idle/walk/attack/hurt), camera, and draw. The game
   owns translation, hit timing and damage; the clips only supply poses.
5. **Mobile first.** Touch and keyboard, a responsive canvas, and a visible frame
   rate that holds on a phone.

## Play it (and fix what is wrong)

Do not claim it works because it loads. Drive it in a headless browser
(`chrome-devtools` MCP, or Playwright) and verify the real loop:

- The character spawns, moves, and cannot leave the collidable area.
- Each action plays its packaged frames at the right speed; no foot-slide, no
  frozen alpha, no missing frame.
- Win and lose conditions actually fire.
- No console errors; the frame rate holds.

Screenshot the running game. When something is wrong, fix the smallest thing —
most often a bad frame or a bad number goes back to `animate-2d` (re-make only that
frame) or `map-2d` (fix the collision data), not to this file.

## Ship

- A single HTML that opens and plays with no server step, or a tiny folder (HTML +
  assets) if inlining would bloat it.
- A short note of controls, the goal, and any remaining limits.
- Provenance for every asset (source, model, cost estimate) carried from the asset
  skills. Keep the credit line the studio uses in client builds; never embed
  secrets or keys.
- Report every check run and its result; never say it plays cleanly without having
  driven it.
