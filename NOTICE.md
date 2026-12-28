# Third-party notices / Avisos de terceros

## agent-sprite-forge (2D production method)

The 2D production skills in this repository —
[`sprite-2d`](claude-code/skills/sprite-2d/SKILL.md),
[`animate-2d`](claude-code/skills/animate-2d/SKILL.md),
[`map-2d`](claude-code/skills/map-2d/SKILL.md),
[`playable-2d`](claude-code/skills/playable-2d/SKILL.md) and
[`code-art-2d`](claude-code/skills/code-art-2d/SKILL.md) — are a method port,
adapted to this repository's prose-skill format, of
[agent-sprite-forge](https://github.com/0x0funky/agent-sprite-forge).

- **Original project:** agent-sprite-forge, a 2D art studio for coding agents.
- **Author:** 0x0funky.
- **License:** MIT. Copyright (c) 2026 0x0funky. Full text below.

These skills describe the same pipeline (approve one master still; animate per
action; build props, maps and a playable HTML; QA that re-makes only the broken
frame) in our own words and format. They do **not** bundle agent-sprite-forge's
Python toolchain; install that project directly if you want its exact scripts.

### MIT License (agent-sprite-forge)

```
MIT License

Copyright (c) 2026 0x0funky

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

### pixelfx (optional, referenced only)

agent-sprite-forge's hi-bit FX route can call
[pixelfx](https://github.com/patch-gg/pixelfx) (MIT, by Patch), a separate
project the user clones. Our `sprite-2d` skill mentions it as an optional,
code-drawn FX route; no pixelfx code is included here. If you render with it,
keep its `CREDITS.txt` beside the frames and credit pixelfx in your game.
