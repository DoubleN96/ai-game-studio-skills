---
name: gamestudio-map-2d
description: "Plan and build 2D game maps and scenes: top-down and side-scrolling levels, tilemaps, prop packs, parallax backgrounds and HD-2D plates, with collision and reachability checks, environment motion (wind, water, lamps, day/night), a playable HTML preview and export to Tiled, Godot 4 or LDtk. Map art is image generation; map data (layout, collision, exits, spawns) is written and validated as data. Use for any map, level, room, scene, background, terrain or prop kit. Not for characters, items or FX (sprite-2d), character animation (animate-2d) or code-drawn tiles (code-art-2d)."
argument-hint: "[map, level, room, scene or prop kit to build] or [map data to validate]"
user-invocable: true
allowed-tools: Read, Glob, Grep, Write, Edit, Bash, Agent, AskUserQuestion
model: sonnet
---

# Map 2D

> Method ported from [agent-sprite-forge](https://github.com/0x0funky/agent-sprite-forge)
> by 0x0funky (MIT). See [NOTICE.md](https://github.com/DoubleN96/ai-game-studio-skills/blob/main/NOTICE.md).
> The original's Python scripts are not included here. The agent does those steps with its own code (Pillow, FFmpeg), or you install the original.

Build the smallest scene bundle the request needs, in the game's art, camera,
renderer and data conventions. A background picture needs no game system; a
playable map needs explicit geometry and data beyond a painting.

If no argument is given, explain usage and stop:
> Usage: `/map-2d [what to build]`, e.g. `/map-2d a harbour town to walk through, top-down`, or `/map-2d validate level.json`.

## Use when

- A playable map, level, room set, tilemap, terrain or prop kit, with collision and exits.
- A parallax background, a battle/title/story backdrop, or an HD-2D plate with lights and motion.
- Map data must be validated, previewed or exported to Tiled, Godot or LDtk.

## Do not use when

- Actors, items and attack FX: [sprite-2d](../gamestudio-sprite-2d/SKILL.md). Character motion: [animate-2d](../gamestudio-animate-2d/SKILL.md).
- Code-drawn tiles, layouts or parallax the user asked for: [code-art-2d](../gamestudio-code-art-2d/SKILL.md).

## The image generator

Map **art** (terrain, tiles, props, plates, parallax layers) comes from an image
tool (`.claude/docs/2d-image-generation.md`);
map **data** is written, not painted. Record each asset's source and name it. Ask
before paid generation.

## Plan before art

Record viewport and logical resolution, world extent, origin, camera and zoom,
actor scale and footprint, routes, landmarks, interactions, exits and render
order. **Source pixels are not world units**: measure returned sizes and declare a
uniform scale and anchors. Choose a mode by behaviour:

- **scene** — one authored area, town or arena: terrain + props + explicit geometry.
- **tile / grid** — repeated or editable terrain or cell rules: tiles + layer data.
- **room chunks** — connected rooms from a shared kit with door sockets.
- **side-scroll** — side-view scenery or a playable platform stage with movement geometry.
- **baked scene** — a complete battle/title/story picture, optional hotspots or bounded motion.

**A look of its own.** For every painted scene, show three or four far-apart
manners of one place of this game before painting in quantity, and let the user
choose. Take no palette, sentence or number from another game. A project that
already has its look keeps it.

Split objects into their own sprites only when interaction, depth, reuse, editing
or motion needs it.

## Pipeline

Block out navigation, make art and kit, place it, validate the data, preview,
then export.

| Need | Route |
|---|---|
| Props from a sheet | Slice the sheet into a prop pack with per-prop anchor points; place by anchor |
| Terrain fills, overlays, iso/hex, Wang edges | Extract terrain tiles; use a seamless edge policy only for art meant to tile |
| Draw order / placement audit | Compose a layered preview with a debug overlay and read the audit |
| Validate a playable map | Validate the bundle (fill hashes), then check navigation/reachability; review the nav debug image; test one spot or move |
| Walk the map, check every route | Build a scene preview that verifies every route reaches its target |
| Environment motion | Build a motion mask from an envelope clip, then bake water/fire/mist/cloth or lamp flicker onto the still plate; QA the decoded loop |
| Lights, shadows, atmosphere; night/damaged variants | Extract and curate a lights file; check that a variant edit stayed inside its box |
| Parallax | Declare the camera pivot and the aspect ratios you ship, then validate the layers |
| Export | Tiled (with an embedded variant for Phaser), Godot 4, or LDtk |

For a **living top-down map** or a **lit side-scrolling level** to run in the
browser, plan one map/level file, generate each painting from written view/light
guides, pack what nobody can reach, build the page, and let its own `play` walk or
run through it and name what is wrong before you ship. This is also the handoff
into [playable-2d](../gamestudio-playable-2d/SKILL.md).

## Acceptance

- A playable map is accepted only after validation and the navigation check pass,
  and the preview reports every route ok. Reachability is proven from data, not
  from the painted art — compose a representative actor at game scale and check
  spawn clearance, collider vs canopy, reciprocal portals, joins, repeat seams and
  camera coverage.
- With a plate, the best status is "needs visual review"; quote the loop QA numbers
  before calling a seam seamless. Native alpha must keep its key colour; an RGB
  checkerboard is not transparency. Test devices before claiming mobile performance.
- Deliver originals and prompts with provenance (source, model, cost estimate),
  runtime assets and data, the preview and the checks run, with remaining limits.
- Report every WARN or FAIL verbatim; never say "all checks passed" when one warns.
