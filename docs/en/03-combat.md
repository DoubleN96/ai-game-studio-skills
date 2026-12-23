# 3. Combat: hits you can feel, and finishers

[Español](../es/03-combate.md) · [All tutorials](../../README.md#tutorials)

> Run the commands from the `ai-game-studio-skills` folder, in a new terminal, with the [tools](../../README.md#tools-for-the-tutorials) installed.

![A bell crashes down in a finishing move](../../gallery/rpg-in-development/09.webp)

A hit is not one effect. It is a lot of small ones in the right order, inside a third of a second.

**Try it.** Turn each one off and feel what goes missing:

```bash
python3 -m http.server 8000 --directory examples/hit-feel
# open http://localhost:8000 and press Ctrl+C here when you finish
```

![The same blow twice without effects, twice with them, and then a finisher](../img/hit-feel.gif)

It is [one HTML file](../../examples/hit-feel/index.html) and one sprite, without libraries. The numbers you will want to change are together at the top, in `T`.

## The order

| Moment | What happens | Start from |
|---|---|---|
| Wind-up | The body goes the other way | 160 ms for the player, 250 to 750 ms for enemies |
| Strike | One or two drawings, very fast | 50 ms |
| Contact | Everything stops | 30–40 ms light, 65 heavy, 110–150 finisher |
| | The target turns white | 50 ms |
| | It squashes and gets its shape back | 80–110 ms |
| | Sparks, away from the blow | 8 small, 18–24 heavy, 60 finisher |
| | The number pops, then rises | 1.3× or 1.5× to 1× in 120 ms |
| After | The target slides back and slows down | 120–280 px/s, ×0.85 per frame |
| | The camera shakes and calms down | 200–260 ms |

These are the starting points we use. They come from developers who publish their numbers and from our own tests. Tune them with your sprites on screen.

## Three rules that did the most

**Stop the world, not the camera.** During the hit stop, freeze characters and particles but let the shake go on. If everything freezes, it looks like lag.

```js
if (freeze > 0) { freeze -= ms; return; }   // the shake was already updated above this line
```

**Square the shake.** Keep a `trauma` value from 0 to 1, let it fall, and move the camera by `trauma * trauma`. Small hits barely move it. Big ones do.

**In a crowd, use less.** With forty enemies on screen, a 65 ms stop for each hit is unplayable. In our survivors game, normal hits and kills stop for 3 to 6 ms, with at least 95 ms between one stop and the next. Criticals (13 ms) and bosses (65 ms) skip that wait, because they are rare.

## Finishers

A finisher is a tiny film. Ours lasts about three seconds:

![Her eyes](../../gallery/rpg-in-development/06.webp)
![Her hands on the rope](../../gallery/rpg-in-development/07.webp)
![The bell arrives](../../gallery/rpg-in-development/08.webp)
![The picture breaks](../../gallery/rpg-in-development/10.webp)

1. **Silence.** Music drops and the background goes dark. Leave a tenth of a second with nothing.
2. **Close-up.** Eyes, hand, weapon. It says who is doing it.
3. **One flat colour behind.** The figure reads at once.
4. **The blow.** The longest stop of the fight, and only one.
5. **The way back.** Show the enemy and the result, and return control quickly.

Keep the long version for special moments, and let people skip it.

## Fair and comfortable

- An enemy attack needs a warning. We never go under 200 ms.
- Respect `prefers-reduced-motion`. The example turns shake and flashes off for those players.
- No more than three flashes in one second.
- Give a slider for the shake.

Ask your agent: *"Use `/team-combat` for the basic attack. Copy the order and the numbers in ../ai-game-studio-skills/docs/en/03-combat.md, then show me a capture every 50 ms."* That path works if your game is next to this repository.

Next: [music and sound](04-music-and-sound.md)
