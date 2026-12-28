# Mechanics you can touch

[Español](../es/mecanicas.md) · [Play them on the web](https://doublen96.github.io/ai-game-studio-skills/en/mechanics.html)

Twelve small ideas that change how a game feels. On the web, each one has a switch to play it with and without.

The values are starting points: the ones the demo uses and, in combat, those of [tutorial 3](03-combat.md). They are not laws. Change one, play, and look again.


## The parry
<!-- demo: parry -->
Wait for the blow and parry just before it lands. With a warning you see it coming. Without one, you can only guess.

- **Notice:** Watch the bar at the bottom: the yellow zone is the window that forgives, and the mark is your finger.
- **When to use it:** Duels, bosses and turn-based fights where you do not want the player to sit and watch.
- **Careful:** When many enemies attack at once, or the sound arrives late, as with wireless headphones. Always give another way to defend.
- **Values:** window of 180 ms · warning of 650 ms, never under 200 · uneven rhythm, so nobody parries from memory
- **In the repository:** [Tutorial 3, combat](03-combat.md) · [fighting](../../claude-code/genres/chipsets/fighting.md) · [soulslike](../../claude-code/genres/chipsets/soulslike.md)


## A hit with weight
<!-- demo: hit -->
The same blow, twice. In one of them the world stops for an instant, the dummy squashes and sparks fly.

- **Notice:** Take the pause down to zero and the shake alone has no weight. The pause is what convinces.
- **When to use it:** Any important impact: a hammer blow, a finisher, a fall.
- **Careful:** On every hit of a flurry: it is tiring. Stop only the one who hits and the one who gets hit, and keep reading the controls during the pause.
- **Values:** pause of 30 to 40 ms if light, 65 if heavy, 110 to 150 in a finisher · shake of 200 to 260 ms · flash of 50 ms, and never more than three per second
- **In the repository:** [Tutorial 3, combat](03-combat.md) · [hit-feel](../../examples/hit-feel/) · [team-combat](../../claude-code/skills/team-combat/SKILL.md)


## Coyote time and jump buffer
<!-- demo: coyote -->
It runs by itself; you jump. You can jump a little after leaving the edge, and a little before touching the ground.

- **Notice:** The flags mark the jumps you would have lost. Count them: you would hardly ever have noticed.
- **When to use it:** In every game with jumps. It is the cheapest help there is.
- **Careful:** If people notice the margin, it is too much. Above some 150 ms the character seems to float.
- **Values:** coyote of 100 ms · buffer of 120 ms · these are starting points: try them in your game
- **In the repository:** [platformer · forgiving-jump](../../claude-code/genres/chipsets/platformer.md) · [endless-runner](../../claude-code/genres/chipsets/endless-runner.md)


## Double jump
<!-- demo: double -->
Reach the star. Hold to go higher, and press again in the air.

- **Notice:** Change the strength of the fall. A jump that falls faster than it rises is easier to control.
- **When to use it:** To correct in the air, to explore upwards, or as a key that opens places already seen.
- **Careful:** If the level is measured in exact jumps: the second jump also jumps over your design.
- **Values:** the second jump, at 85 % of the first · the fall, 1.8 times stronger than the rise
- **In the repository:** [metroidvania](../../claude-code/genres/chipsets/metroidvania.md) · [platformer · jump-control](../../claude-code/genres/chipsets/platformer.md)


## Hits on the beat
<!-- demo: beat -->
Tap on each pulse. With the help, the whole set beats; without it, you can only count.

- **Notice:** Each dot is one of your taps: left is early, right is late. If they all fall on one side, move the delay.
- **When to use it:** Rhythm games, and also finishers and menus that land on the music without asking anything.
- **Careful:** If hitting is compulsory and nobody can calibrate the delay, you leave out players with wireless headphones.
- **Values:** window of ±90 ms · measure with the audio clock, not with frames · let people calibrate
- **In the repository:** [rhythm](../../claude-code/genres/chipsets/rhythm.md) · [game-music](../../claude-code/skills/game-music/SKILL.md)


## Go on or cash out
<!-- demo: luck -->
Each step pays more and may give way. Go down one more, or climb back with what you have.

- **Notice:** Hide the odds and notice the change: you are no longer deciding, you are betting blind.
- **When to use it:** Mines, fishing, dungeons: wherever there is something to lose and a place to return to.
- **Careful:** Never with real money. And if you show a number, it must be the one the code uses.
- **Values:** risk of 8 % that grows 6 points per step · the expected value tells you when it stops being worth it
- **In the repository:** [mining · greedy](../../claude-code/genres/chipsets/mining.md) · [fishing](../../claude-code/genres/chipsets/fishing.md)


## Difficulty curve
<!-- demo: curve -->
Dodge what falls for forty seconds. The graph is the game: it climbs, eases off and climbs again.

- **Notice:** Turn the curve off and you get the average difficulty from the first second. There is no more danger in total, but it is harder to get in.
- **When to use it:** When you order levels, waves or bosses. Draw the curve before the levels.
- **Careful:** A climb without rests is exhausting. A rest that lasts too long is boring.
- **Values:** start at 15 % · rests of one third · each rest, right after a peak
- **In the repository:** [difficulty-curve](../../claude-code/docs/templates/difficulty-curve.md) · [balance-check](../../claude-code/skills/balance-check/SKILL.md)


## Growing numbers
<!-- demo: idle -->
Tap to add and buy presses that add for you. The screen fills with what you have earned.

- **Notice:** Turn it off: the number grows just the same, but you do not know what for. Seeing the next purchase is what hooks you.
- **When to use it:** Incremental games, and the economy of any game with upgrades.
- **Careful:** If the price grows too little, buying is no longer a decision. If it grows too much, all you can do is wait.
- **Values:** each purchase costs 1.15 times the last one · always show how far the next one is
- **In the repository:** [idle-incremental](../../claude-code/genres/chipsets/idle-incremental.md) · [economy-model](../../claude-code/docs/templates/economy-model.md)


## A camera that looks ahead
<!-- demo: camera -->
Run and jump over the spikes. The camera shows more of what is coming than of what you leave behind.

- **Notice:** The map at the top shows the trick: the frame is what you see. Remove the look-ahead and the spikes come without warning.
- **When to use it:** Anything that moves fast: platforming, racing, chases.
- **Careful:** In rooms that fit on the screen, leave the camera still. And if it moves too much, people get dizzy.
- **Values:** look-ahead of 150 px, a quarter of the screen · smoothing of 0.35 s · dead zone of 40 px
- **In the repository:** [platformer · look-ahead](../../claude-code/genres/chipsets/platformer.md) · [metroidvania · room-camera](../../claude-code/genres/chipsets/metroidvania.md)


## Break it into pieces
<!-- demo: break -->
Tap the wall. Something is lit behind it.

- **Notice:** Without fragments, the brick vanishes and nothing has happened. With them, you know where the blow came from.
- **When to use it:** Walls, crates and bosses. Better if the hole is useful: to pass, to find, to drop something.
- **Careful:** On a phone, pieces are expensive. Set a limit and delete the oldest.
- **Values:** nine pieces per brick · thrown along the blow · 160 at once at most on this page
- **In the repository:** [sandbox · breaks-with-weight](../../claude-code/genres/chipsets/sandbox.md) · [sprite-2d](../../claude-code/skills/sprite-2d/SKILL.md)


## Weakness and guard break
<!-- demo: turns -->
Try the three attacks and find the one that hurts. When its shields run out, it loses a turn and takes double damage.

- **Notice:** Without a guard, the three buttons are the same button. With it, the order of the attacks matters.
- **When to use it:** Turn-based fights where the same attack is always the best option. This fixes it.
- **Careful:** If players must guess the weakness every time, it is a lottery. Keep it on screen once they find it.
- **Values:** three shields · double damage while broken · warn of the big blow one turn before
- **In the repository:** [turn-based-jrpg](../../claude-code/genres/chipsets/turn-based-jrpg.md) · [balance-check](../../claude-code/skills/balance-check/SKILL.md)


## Layers of depth
<!-- demo: layers -->
Walk along the street. Near things pass quickly, far ones hardly move, and the blur tells you where to look.

- **Notice:** Turn it off: the drawing is the same, but everything is stuck to the glass.
- **When to use it:** Pixel art on sets with a background: towns, woods, harbours. It is the base of the style people usually call HD-2D.
- **Careful:** With too much blur nobody can read the way. On a modest phone, paint it blurred into the picture.
- **Values:** four planes at least: something very near, the way, a background in view and the far distance · blur only away from the path
- **In the repository:** [map-2d](../../claude-code/skills/map-2d/SKILL.md) · [jrpg-art](../../claude-code/skills/jrpg-art/SKILL.md)
