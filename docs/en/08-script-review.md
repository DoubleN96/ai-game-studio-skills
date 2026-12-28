# 8. Review a script and its dialogue

[Español](../es/08-revision-de-guion.md) · [All tutorials](../../README.md#tutorials)

> Run the commands from the `ai-game-studio-skills` folder, in a new terminal. You only need Python 3.

The agent that wrote your story thinks it is moving. This is how we get an honest answer, and what happened when we asked for it.

There are two judges, and they never mix. One looks at the **story**. The other listens to the **conversations**. Good lines hide a hollow scene, and a good scene hides characters who all talk the same.

## 1. The story

Skill: [`script-judge`](../../claude-code/skills/script-judge/SKILL.md).

- **A fixed scale with anchors.** 7 is a good studio film that could be shot almost as it is. 5 is correct, and a studio would ask for a new draft. Without anchors, everything gets an 8. [The whole scale](../../claude-code/skills/script-judge/references/scale.md).
- **Eight criteria:** conflict, subtext, voices, humour, emotion, structure, image and clarity.
- **Two literal quotes for each score**, one for and one against. [A program](../../claude-code/skills/script-judge/scripts/check_quotes.py) looks for them in the text. An invented quote means a score that does not count.
- **One reader for each chapter and one for the arc.** They do not see each other.
- **A final judge who corrects.** No averages: it opens the texts, checks the scenes that weigh most and explains each score it changes.
- **New judges every round.** They do not see earlier scores or know what you fixed.

In Claude Code: `/script-judge design/script/`. The [workflow](../../claude-code/skills/script-judge/scripts/script_judge.js) takes your files as `args`. With another tool, read it as a recipe: each `agent(...)` is a new conversation.

Is a quote really there? Try the program with a small verdict of two quotes:

```bash
mkdir -p out
echo '[{"quote": "Nobody touch the panel."}, {"quote": "I am so afraid of lifts."}]' > out/verdict.json
python3 claude-code/skills/script-judge/scripts/check_quotes.py out/verdict.json examples/dialogue-judge/stuck-lift.txt
```

```text
NOT FOUND: I am so afraid of lifts.
1 of 2 quotes found
```

## 2. The conversations

Skill: [`dialogue-judge`](../../claude-code/skills/dialogue-judge/SKILL.md).

The judge reads each conversation **as if they heard it in a bar**. Would a person say this? Does it answer what was just said? Each weak line gets one problem from a closed list, and a rewrite or `CUT`. The list is closed so that you can count and find your habits.

Then comes the test we like most: **who is talking?** Readers get some lines of each character with the name, and others without it.

Try it with [a scene we wrote for this](../../examples/dialogue-judge/stuck-lift.txt): three people in a lift, and none of them wants it to start.

```bash
B=claude-code/skills/dialogue-judge/scripts/blind_test.py
python3 $B prepare examples/dialogue-judge/stuck-lift.txt out/blind --samples 5 --blind 6
```

```text
3 characters, 18 blind lines -> out/blind/readers
```

Open `out/blind/readers/samples.md` and `out/blind/readers/blind.md`, and guess. Or give them to an agent, in a new conversation:

```text
Open only samples.md and blind.md. Say who says each line in blind.md, only by the way of talking.
Answer all of them, as JSON: [{"n": 1, "who": "PELL"}, ...]
```

Save the answer as `out/answers.json` and count:

```bash
python3 $B score out/blind/key.json out/answers.json
```

It prints the percentage of each character, who is taken for whom, and what you would get by chance. Do not give `key.json` to the reader.

## Our numbers

They come from our RPG in development, in December 2026. All the judges were language models. No person has scored it yet.

**The story: 6.5, and then 6.5 again.** Our bar was 7.

| Part | Round 1 | Round 2 |
|---|---|---|
| Chapter 1 | 6.7 | 6.7 |
| Chapter 2 | 6.4 | 6.3 |
| Chapter 3 | 6.6 | 6.8 |
| Chapter 4 | 6.8 | 6.7 |
| Plan of the rest | 5.8 | 5.9 |
| **Whole** | **6.5** | **6.5** |

Between the two we made twelve changes that the first judge had asked for: a decision that now costs something, lines that explained too much, scenes that end earlier. We also rewrote the plan. The scenes may be better. The score did not move.

We have never scored the same text twice, so we do not know how much of a tenth is noise. Do not celebrate a tenth.

**The conversations: 7, 7, 7 and 7.3**, one for each chapter. The same habit showed up in all four: too many boxes end in a short clever line, so everybody shares one rhythm.

**Who is talking: 62 % right.** Eight characters, 120 lines, three readers. Chance is 12.5 %. The best character reached 91 % and the worst, 40 %. That one is a lead. Readers kept taking our two leads for each other, because both ask short, dry questions.

**What we learned:**

- **Retouching did not raise the score.** Both judges said that the hardest moments happen off screen, or somebody tells them later.
- **So the next thing we are trying is to write the scenes we avoided.** We have no result yet. When we do, it will go here, also if it is bad.
- A judge that says no is useful even when the number does not move. It gave us a list, in order.

## What it does not do

It does not laugh, get bored or cry. It finds an empty scene and two characters with the same voice. To know if the story matters to somebody, sit next to a person and watch their face.

Before you judge, write: [the craft guide](writing-craft.md) has the seven ideas we check in every chapter. If you only have an idea, [start with tutorial 10](10-from-idea-to-scene.md).

Back to the [start](../../README.md)
