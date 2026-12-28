---
name: gamestudio-sprite-2d
description: "Make game-ready 2D characters, creatures, bosses, props, items, icons and FX: approve one master still per character, then slice, register, scale, palette, QA and export frames for a game engine. Also small figures in up to eight directions, and props that turn, light from any side or break into pieces. HD finish by default, pixel on request. Use for any 2D character, prop or FX asset. Not for character animation clips (animate-2d), maps and scenes (map-2d), or code-drawn art (code-art-2d)."
argument-hint: "[character, creature, prop, icon or FX to make] or [existing frames to package]"
user-invocable: true
allowed-tools: Read, Glob, Grep, Write, Edit, Bash, Agent, AskUserQuestion
model: sonnet
---

# Sprite 2D

> Method ported from [agent-sprite-forge](https://github.com/0x0funky/agent-sprite-forge)
> by 0x0funky (MIT). See [NOTICE.md](https://github.com/DoubleN96/ai-game-studio-skills/blob/main/NOTICE.md).
> The original's Python scripts are not included here. The agent does those steps with its own code (Pillow, FFmpeg), or you install the original.

Make the smallest asset bundle the game needs, at its real display size, camera and
style. Game logic (collision, damage, timing) stays independent of the art.

If no argument is given, explain usage and stop:
> Usage: `/sprite-2d [what to make]`, e.g. `/sprite-2d the lantern-keeper, a hero facing right`, or `/sprite-2d review art/` to package existing frames.

## Use when

- A character, creature, prop, item, icon or FX is needed as a master still, a sheet or packaged frames.
- Frames already exist (generated, painted, code-drawn) and need slicing, palettes or an engine export.

## Do not use when

- Animating a character by clips: approve one master here, then [animate-2d](../gamestudio-animate-2d/SKILL.md).
- Maps, tiles, terrain, parallax or scene plates: [map-2d](../gamestudio-map-2d/SKILL.md).
- Code-drawn art the user asked for, or no image tool at all: [code-art-2d](../gamestudio-code-art-2d/SKILL.md).

## The image generator

This skill plans and processes; it does not paint. Wire an image (and, for
`animate-2d`, image-to-video) tool first — see
`.claude/docs/2d-image-generation.md`. Record
the source (`art_source`: `api`, `host_image`, `existing`, `code`) and name it in
your reply. Never claim a generation that did not happen. Generating images can
cost money or quota: say how many you need and ask first.

## Master still (every character starts here)

One approved master still per character, then animate it with
[animate-2d](../gamestudio-animate-2d/SKILL.md).

1. **Spec**: name, subject, a long and precise identity line, facing
   (left/right/front/back), class (hero/mob/boss/prop), finish (HD default;
   pixel or hi-bit only on request), an identity reference image (copied
   exactly), optionally a style reference (an approved peer sprite the new one
   must match — style and framing only).
2. **Generate** three takes with the image tool, keeping the identity reference
   attached. Show them side by side.
3. **Choose by looking**: identity, facing, nothing touching an edge, no text.
4. **Fix a near-miss by edit, never a re-roll**: edit the chosen take and name
   the one change.
5. **Approve**: key the still, crop with a small margin, scale to the class
   framing on a fixed canvas, and save `master.png` (opaque, pure key),
   `master_rgba.png` and a `master.json` recording identity, facing, finish,
   class, framing, key colour and the scale transform. Every later step reads
   `master.json` and never re-measures the still.

Mobs are no taller than the hero unless planned. Keep one accepted master and one
source-to-display scale per character.

## Plan the asset

Record identity and references, camera and facing, style, the game display size,
finish, action list, loop-or-one-shot, motion envelope, shared root and output
format. A grid is not smoothness: pose spacing, timing, the loop seam and ground
contact matter more.

- **Alpha**: keep real transparency; a painted checkerboard is not alpha. Use a
  flat magenta/green/blue key only when the subject has none.
- **Sampling**: Lanczos or a premultiplied area resize for generated art;
  nearest only for a verified pixel grid.
- **Shared root** is not a per-frame alpha-bbox bottom: keep intentional flight,
  jumps, bob and recoil.

## Build routes

| Need | Route |
|---|---|
| Character animation | Approve the master here, then [animate-2d](../gamestudio-animate-2d/SKILL.md): one clip per action, all from that master |
| FX, icon or prop **sheet** | Generate one 2x2 or NxM sheet (one action family at a time; keep wide slashes and projectiles off the body), check for parts crossing cell borders, then slice, register and scale each frame |
| **Pixel character** (pixel/hi-bit look) | Bring the approved master down to the planned height, have the model redraw that ruler cleanly, and build every pose/view from that 1x master so the look cannot drift. Never prompt the model for "a logical pixel grid"; the pixel look comes from the finish or from reading back a grid you laid down |
| **Small figure in up to eight directions** (top-down maps) | Build a plain posed guide figure (near limbs one colour, far limbs another), let the model paint each direction over it, then read back and join |
| A thing that **turns, lights from any side or breaks** | Build a plain form in code, let the model paint it, then turn (many angles), slice into light-able layers, or break into pieces |
| Engine export | Export `animation.json` plus PNG sheet; targets include Aseprite JSON, Godot SpriteFrames and Sprite3D |

## Finish (HD default, pixel on request)

- **HD**: full colour, clean alpha, one registration, a premultiplied area
  downscale to the game height. Never nearest, never an upscale.
- **Pixel**: one shared palette, binary alpha, no dither, a crisp cluster
  downscale that keeps lines and eyes, a 1 px selective outline, lone-pixel
  cleanup, temporal stability.
- **Hi-bit**: flat lineless art from the model, then one character palette, a
  majority-vote downscale and an outline colour taken from the image.

## Acceptance

- Review **at game size**: silhouette and identity, contact and flight, loop seam
  or one-shot recovery, alpha over light and dark, extremities, scale across
  actions, root and collider.
- Quote numbers for quality claims (matte QA, sheet QC, clip lints). Numeric QC
  finds symptoms; it never approves anatomy or motion — a person decides.
- Report every WARN or FAIL check verbatim; never say "all checks passed" when a
  check warns.
- Deliver accepted source art, runtime frames, preview, prompt and provenance
  (source, model, cost estimate), QA and remaining limits. Keep the last accepted
  bundle when revising.
