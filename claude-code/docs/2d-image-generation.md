# 2D image and video generation (tool-agnostic)

The 2D production skills (`sprite-2d`, `animate-2d`, `map-2d`, `playable-2d`)
plan, process and QA 2D assets, but they do **not** paint the pixels. The art
itself comes from an image (or image-to-video) generator you supply. This doc is
the one place that names the requirement, so each skill stays agnostic.

> Method ported from [agent-sprite-forge](https://github.com/0x0funky/agent-sprite-forge)
> by 0x0funky (MIT). See [NOTICE.md](https://github.com/DoubleN96/ai-game-studio-skills/blob/main/NOTICE.md).

## What each host needs

- **Claude Code** has no built-in image generator. You MUST wire one of:
  - an **image-generation / image-edit tool** exposed to the agent (any MCP
    image tool, e.g. a Gemini/OpenAI/fal image tool), or
  - a **CLI** the agent can run via Bash that writes a PNG from a prompt and
    optional reference images.
  - For `animate-2d`, you additionally need an **image-to-video** tool or CLI.
    Without one, animate a finished pixel sprite from painted key frames instead
    (see `animate-2d`), or fall back to `code-art-2d`.
- **Codex / Grok / Antigravity** already carry native image (and, for Grok,
  video) tools; use those directly.

No API keys live in this repository. A configured key on the host is the owner's
consent to spend; otherwise ask before any paid generation (studio rule: name
the count and the estimated cost, wait for OK).

## The contract the skills assume

Whatever generator you wire, the skills expect to be able to:

1. Send a **text prompt** plus zero or more **reference images** (the approved
   master still is a reference, not a sentence in prose).
2. Get back a **PNG** (or a short **MP4/WebM** for video) at a requested size.
3. **Look at the result** (Read the PNG in Claude Code) and keep going.

Record which generator made each asset (`art_source`: `api`, `host_image`,
`existing`, or `code`) and name it in your reply. Never claim a generation that
did not happen: if no generator is available, say so and offer `code-art-2d` or
a supplied-art path.

## If no generator is available

`code-art-2d` draws art from code with no image model (pixel specs, SVG, code
rigs and FX). It is the explicit last resort, always disclosed as code-drawn.
