# Pixel art for an RPG: GPT, Gemini and code

![The same pieces made with GPT, with Gemini and drawn by code](../img/pixel-art-gpt-gemini-codigo.png)

Test from 23 December 2026: two enemies, two villagers, a market stall, a floor and a wall, made in three ways from the same art guide.

| Route | Tool | Best at | Weak spots |
|---|---|---|---|
| Gemini | Nano Banana 3, in Google Flow | Clean, regular pixels, distinct faces, calm floors and walls | Ignores the size you ask for; repeats the same leg when walking |
| GPT | Codex image generation | Strong poses and lots of character | Noisier textures |
| Code | Sprites drawn with Python | Full control of size and palette | Less life; only one enemy was finished |

**Our pick today:** Gemini with Nano Banana 3 for the base drawing. Code is still needed to cut out, reduce the palette, clean the outline and animate.

## What worked

- Describe the silhouette first and the materials second. If it does not read in black at a small size, it is not good enough.
- Flat magenta background (`#FF00FF`), no floor and no shadows, so cutting out is painless. If something in the drawing is pink or purple, use green (`#00FF00`). [Our script](02-pixel-characters.md#4-turn-the-sheet-into-sprites) cuts both.
- Give the palette in hex, split by material.
- To get several figures at the same size, ask for them together on one sheet and use earlier ones as reference.
- Always convert the result to real pixels with code: what looks like pixel art often does not sit on a grid.

## Take it with care

This is a single test with few pieces, and each route used its own prompt. These are standalone drawings, not yet seen with the game's light or movement.
