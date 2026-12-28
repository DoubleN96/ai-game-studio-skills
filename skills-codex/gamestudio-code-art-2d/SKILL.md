---
name: gamestudio-code-art-2d
description: "Explicit-only last resort: draw 2D game art from code with no image model — pixel sprites from a spec, flat vector props, UI and icons from portable SVG, rigged characters with planted feet, FX with a JS runtime, seam-proven autotiles, playable top-down layouts with collision, stylized parallax and ambient plate motion — palette-exact, with QA. Use only when the user explicitly asks for code-drawn art, or when no image or video tool is available. Always disclose the result as code-drawn. Not for painterly, detailed or likeness art, HD-2D plates or realistic fire, smoke or water."
argument-hint: "[the code-drawn asset to make] or [frames to QA]"
user-invocable: true
allowed-tools: Read, Glob, Grep, Write, Edit, Bash, AskUserQuestion
model: sonnet
---

# Code Art 2D

> Method ported from [agent-sprite-forge](https://github.com/0x0funky/agent-sprite-forge)
> by 0x0funky (MIT). See [NOTICE.md](https://github.com/DoubleN96/ai-game-studio-skills/blob/main/NOTICE.md).
> The original's Python scripts are not included here. The agent does those steps with its own code (Pillow, FFmpeg), or you install the original.

You write the art as text (a pixel spec, portable SVG, a rig, an FX spec, a
material, a layout or a parallax spec); code renders, checks and packages it. No
image model is involved. It is a declared art source (`art_source: "code"`), not a
placeholder.

If no argument is given, explain usage and stop:
> Usage: `/code-art-2d [what to draw in code]`, e.g. `/code-art-2d a pixel gem with three palette variants`.

## Use when

- The user **explicitly** asks for code-drawn art.
- No image tool is available
  (`.claude/docs/2d-image-generation.md` finds
  none). Say so, and offer to wire an image tool as well.
- Pose and layout guides that help an image model (support material, not final art).

## Do not use when

- Any art request while an image tool exists and the user did not ask for code art:
  [sprite-2d](../gamestudio-sprite-2d/SKILL.md), [map-2d](../gamestudio-map-2d/SKILL.md) or
  [animate-2d](../gamestudio-animate-2d/SKILL.md) generate it.
- Painterly, organic or identity-rich art, likenesses, portraits, HD-2D plates or
  textured terrain; realistic fire, smoke or water.
- Never trace licensed characters or other games' art into specs.

## Always disclose

Every result is reported as **"code-drawn, no image model"** and recorded with
`art_source: "code"`. Never present it as image-model output, and never substitute
it silently for generated art — tell the user when a request really needs an image
model.

## Routes

| Need | Route |
|---|---|
| Pixel character, prop or FX with palette variants | A pixel spec (grid, palette, layers), render to frames and build clips; review with pixel QA |
| Flat vector character, prop, UI or icon set | Portable SVG with palette classes, rendered at an integer zoom |
| Crisp pixel art drawn with SVG shapes | SVG with `shape-rendering="crispEdges"`, no gradients/filters |
| Small character that walks, idles or attacks with planted feet | A rig SVG plus an animation file, rendered to frames and clips |
| Slash, sparks, impact ring, hit flash, dust, projectile | An FX spec, baked to frames for pixel games or a timed JS runtime for gameplay |
| Terrain transitions (roads, water, paths, walls, ledges) | A material spec built into a seam-proven autotile set (Wang-16 / blob-47) |
| Playable top-down map with collision and reachability | A layout spec built into a map bundle, previewed and nav-checked |
| Stylized parallax; ambient motion on a static plate | A parallax or effects spec, validated with a sweep/preview |
| QA any pixel frames | Palette-check and onion-review the frames; quote the numbers |

Hand-offs: code-drawn clips go to [sprite-2d](../gamestudio-sprite-2d/SKILL.md) for engine
export; a code-drawn layout's map bundle goes to [map-2d](../gamestudio-map-2d/SKILL.md) for
validation, nav check and Tiled/Godot/LDtk export; code-drawn art can also feed
[playable-2d](../gamestudio-playable-2d/SKILL.md).

## Rules

- **Portable SVG** (lint-enforced): root width/height equal an integer viewBox
  (1 unit = 1 logical pixel); colours via `class="c-NAME"`; bones rotate with a
  rotate transform; no `<text>`, `<image>` or heavy filters; pixel art adds
  `shape-rendering="crispEdges"` and no gradients/masks/opacity.
- **Tilesets are seam-proven before publishing**: tiles assembled from the atlas
  are compared pixel-for-pixel against an independent global render over every
  adjacency the set allows. A strict check never passes without that proof.
- **Walk/run cycles**: give near and far legs a clear value contrast (far leg two
  or more shades darker), keep arms/forelegs visible, and fix a duplicated
  half-cycle rather than shipping a stride that does not read.
- For code-drawn frames, head-residual and torso-drift metrics are advisory (head
  and root are fixed in code); judge them by eye, and treat near-duplicate and
  leg-alternation warnings as real.

## Acceptance

- Look at the preview and review sheets **at game size and 1x** before reporting.
- Quote the QA status and every failed check verbatim; never say "all checks
  passed" when one warns.
- Deliver specs, rendered frames or tiles, clips or bundles, a meta file with
  `art_source: "code"`, and the disclosure line.
