# 10. From a small idea to a scene

[Español](../es/10-de-idea-a-escena.md) · [All tutorials](../../README.md#tutorials)

> Run the commands from the `ai-game-studio-skills` folder, in a new terminal. You only need Python 3.

You have one sentence. At the end you will have the plan of a story, a twist that was in sight all the time, and a scene with dialogue, framing, music and silence.

![The seven steps: idea, rule, twists, clues, cold readers, scene and judges](../img/story-steps-en.webp)

Skill: [`game-story`](../../claude-code/skills/game-story/SKILL.md). In Claude Code:

```text
/game-story a station where you can leave your tiredness at the left luggage office. 20 minutes, action RPG.
```

In Codex: *"Use gamestudio-game-story with this idea…"*, and the same text.

We invented that idea for this page. The result is in two files: [the plan](../../examples/game-story/left-luggage.md) and [two scenes](../../examples/game-story/left-luggage-scenes.txt). Nobody has built it, played it or judged it.

There is a second example, longer: [The New Woman](../../examples/game-story/the-new-woman.md), 30 minutes, with [all its scenes](../../examples/game-story/the-new-woman-scenes.txt). Agents wrote it with this skill, and its first page says what a judge did not like. [The Last Channel](../../examples/game-story/last-channel.md) is one page, with another kind of price.

## 1. Three questions, with answers

The agent asks three at most, all together, and proposes the answers. You correct them.

| Question | What it could propose |
|---|---|
| Who has most to lose if it is true? | Nela, 19, who works at the counter. Or somebody she loves |
| What should we feel at the end, and not at the start? | Ashamed of having laughed at somebody |
| How long, and what do the hands do? | 20 minutes. Queue, fight, rest at the counter |

## 2. One rule, one cost

> **Rule**, seen from the start: you hand in your tiredness, somebody signs the ticket, and you leave light.
>
> **Cost**, hidden until the twist: it does not disappear. Whoever signs, sleeps it.
>
> **What everybody says:** "It goes to the back."

Nobody lies. They repeat what is comfortable. That distance, between what is said and what is true, is where the twist fits.

## 3. Three twists, and two go in the bin

| Candidate | Who do we feel differently about? | |
|---|---|---|
| A creature in the back eats the tiredness | Nobody | Out: it is only a fact |
| The station mistress sells the sleep | Odile, a little | Out: it needs a second rule |
| The lazy grandfather signs every ticket, and sleeps it all | Bruno, and Nela, who used the counter every day | **In** |

The third one also changes the game. The counter gave you your strength back for free. From that moment it does not.

The [page about twists](../../claude-code/skills/game-story/references/twists.md) has twelve patterns, with games and films to study and when each one fails. It gives them all away.

## 4. People, by what they do

| | When there is a problem |
|---|---|
| Nela | Counts, and gives out tasks |
| Bruno | Asks about you, and tidies something that was tidy |
| Odile | Reads the rule aloud, and looks at the clock |

Not "funny", "kind" and "strict". An adjective does not write a line.

## 5. The clues, checked by a program

![Three clues, what we think of each one and what it really was](../img/story-clues-en.webp)

Each clue has another reason to be there:

| Clue | What we think |
|---|---|
| Every ticket is signed "B." | The sign on the office says Baggage |
| When you rest, the glass of the back room mists over | The old man snores |
| Bruno repeats "a whole week", and looks at the queue | He admires a big man |

```bash
C=claude-code/skills/game-story/scripts/check_story.py
python3 $C examples/game-story/left-luggage.md
```

```text
7 scenes, 1 twists, 6 clues, 3 facts -> ok
```

Now break it. Take out two clues:

```bash
mkdir -p out
sed '/^| c2 /d; /^| c3 /d' examples/game-story/left-luggage.md > out/broken.md
python3 $C out/broken.md
```

```text
FAIL: twist t1: 1 clue(s) before it, and it needs 2
7 scenes, 1 twists, 4 clues, 3 facts -> 1 to fix
```

And now nobody tells Nela the truth, but she goes on as if she knew it:

```bash
sed 's/| NELA: f1 | BRUNO: f1, ODILE/| - | BRUNO: f1, ODILE/' examples/game-story/left-luggage.md > out/broken.md
python3 $C out/broken.md
```

```text
FAIL: scene s6_half_past: NELA uses f1 and never learns it
7 scenes, 1 twists, 6 clues, 3 facts -> 1 to fix
```

It also looks for clues that are never paid, and for scenes where nobody wants anything or nothing stops them. It compares tables. It does not know if the story is good, or if the clue can be seen in the scene.

Your plan can be in any language. Keep in English only the headings and columns of the four tables that the program reads: they are in the [templates](../../claude-code/skills/game-story/references/templates.md).

## 6. The fight that tells something

The last unclaimed bag never hits Nela. It wants somebody to sign for it. It holds out its label and leans on her. Each blow makes it smaller. Half way, it stops looking at her and goes for the door of the back room, and slides under it.

We have won. The snoring stops.

**Check:** change the bag for a wolf. The end of the fight makes no sense, so the fight was telling something.

## 7. The scene

The hardest one first, and on screen. This is the middle of it:

![The same scene upright and on its side, with one close shot of the label](../img/story-frames-en.webp)

```text
[Vertical: from the floor up. A label, two boots, the luggage trolley where BRUNO lies, and shelves of tickets that do not end.]
[Horizontal: Nela small in the doorway, on the left. The shelves fill the rest. Then a close shot of the label.]
[Silence: five seconds, no music. The player can only walk, slowly.]
[BRUNO has his cap on his face and a pen in his hand. The label from the last fight hangs from his button. It is already signed: B. The ink is wet.]
[NELA reads the shelf with her finger. OAKES, ONE WEEK. OAKES, ONE WEEK. The low ones are brown. She pulls out the first.]
[We can read it: NELA. FOUR DAYS OLD. WILL NOT SLEEP. And the same B.]
NELA: Grandpa, what time is it? You always know what time it is.
[Silence: two seconds. One breath in. Much later, one breath out.]
BRUNO: Did you sleep?
```

- **Nobody explains it.** The label, the ink and the oldest ticket say it.
- **Two framings.** The label is seen in the vertical one because the camera goes up from the floor. In the horizontal one she is small and the label is lost, so it has its own close shot. Our first version did not have it.
- **The question was there before.** Bruno is the only one who asks "Did you sleep?". Two scenes before, it was good manners.
- **The music waits.** Nela's five notes come back when she has the pen, and for the first time they reach the end.

[How we write framing, music and silence](../../claude-code/skills/game-story/references/staging.md).

## 8. Five judges, one thing each

Plot, twists and creativity have a [new workflow](../../claude-code/skills/game-story/scripts/story_judges.js). Script and dialogue go to the [judges of tutorial 8](08-script-review.md).

Before you write the twist, two cold readers read only up to it and say what they expect. If they both guess it, it does not surprise. If nothing seems strange to them, the clues cannot be seen.

The blind test of voices needs two characters with 25 lines each, or 11 with `--samples 5 --blind 6`. *Left Luggage* does not have them. Then only the scenes are judged.

There is no average. The weakest judge goes first.

With another tool, read the workflow as a recipe: each `agent(...)` is a new conversation.

## One real round

We gave [The New Woman](../../examples/game-story/the-new-woman.md) to the three new judges and to two cold readers. They were five new conversations with the same model that wrote it. They did not know whose it was. They read the Spanish original.

| Who | Score | What they said |
|---|---|---|
| Cold readers | both guessed it, and were very sure | They knew who she was, and what had happened with his own letter |
| Plot | 6.5 | The doors add up, but they do not push each other |
| Twists | 6.3 | They move you (7.5) and hardly surprise (4) |
| Creativity | 6.8 | The idea is its own. The birthday that the father missed is not |

All 74 quotes were in the text. **The story does not reach our bar, which is 7.** And we had already fixed it once because the twist was easy to guess.

The useful part was something else. Nobody guessed that whoever reads the letter keeps the memory, so Amparo will not get her friend back. That is the good twist. We left the story as it was, so you can compare the text with what they said.

## What we have not achieved

- **Our own RPG got 6.5 out of 10, and then 6.5 again**, in the two rounds we have published. Our bar was 7.
- **What did not move the score:** twelve changes inside scenes that already existed, and a new plan for the rest.
- **Who is talking:** readers were right 62 % of the time. We want 70 %.
- We never scored the same text twice, so a tenth may be noise. All the judges were language models.
- **This skill is what we would do now. We have not proved that it works better.** The three new judges have scored only one story, once, and *Left Luggage* has no score.

[All the numbers](08-script-review.md#our-numbers). If you use it and your story does not improve, tell us in an issue. That is useful too.

Before you write, the [craft guide](writing-craft.md). When you have dialogue, [give it a voice](01-voices.md).

Back to the [start](../../README.md)
