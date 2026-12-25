---
name: gamestudio-script-judge
description: "Judge the story of a game or film script on a fixed scale: eight criteria with literal quotes, one reader for each chapter and one for the arc, a final judge who corrects instead of averaging, and a program that checks the quotes. Use when a script needs an honest score, or to know what to rewrite first."
argument-hint: "[folder or files of the script]"
user-invocable: true
allowed-tools: Read, Glob, Grep, Write, Bash, Agent, Workflow, AskUserQuestion
model: sonnet
---

# Script Judge

If no argument is given, explain the usage and stop:
> Usage: `/script-judge [folder or files of the script]`, for example `/script-judge design/script/`.

This skill judges the **story**. For how people talk, use `/dialogue-judge`. They are apart because one hides the other: good lines make a hollow scene look finished.

## Limits

- The judge does not rewrite. It says what is wrong, where, and which change would help most.
- The score comes from language models. It is useful to find weak scenes and to order the work. It does not say if people will like the story.
- Compare with other works in your own words. Do not copy their text.
- It uses one agent for each chapter plus two. Say how many before you start.

## Phase 1: Prepare the texts

Put clean copies in one folder, for example `judge/`. One file for each chapter, with this shape:

```text
--- name_of_the_scene
[what we see, camera, sound]
ANA: What she says.
* An answer the player can choose
```

Keep the stage directions. Without them the readers call a scene empty when it is only silent. Take out your notes, the reasons for each scene and old scores: a reader who knows the intention scores the intention.

If there is a plan for the chapters that are not written, add it as another file.

## Phase 2: Fix the scale

Read [references/scale.md](references/scale.md). It has anchors (what a 3, a 5, a 7, an 8 and a 10 mean), eight criteria and eight craft checks. Change it now if the project needs it. After the first round it is frozen: if the scale moves, two rounds cannot be compared.

## Phase 3: Run it

With the Workflow tool, run [scripts/script_judge.js](scripts/script_judge.js) with your files in `args`:

```json
{
  "parts": [
    {"key": "ch1", "file": "judge/ch1.txt"},
    {"key": "ch2", "file": "judge/ch2.txt", "context": ["judge/ch1.txt"]}
  ],
  "plan": "judge/plan.md",
  "kind": "a comedy RPG about a village",
  "language": "English"
}
```

Give `scale` too if the file is not in `.claude/skills/script-judge/references/scale.md`.

Without the Workflow tool, do the same by hand: one new conversation for each `agent(...)` in the script, with that text.

- **One reader for each chapter, and one for the arc.** Nobody sees another report.
- **The final judge does not average.** It opens the texts, checks the scenes that weigh most, corrects the scores and explains each correction.
- **New judges each round.** They do not see old scores, and do not know what you changed. Somebody who knows what you fixed goes looking for it.

## Phase 4: Check the quotes

Save the result as `judge/verdict.json` and run:

```bash
python3 .claude/skills/script-judge/scripts/check_quotes.py judge/verdict.json judge/ch1.txt judge/ch2.txt judge/plan.md
```

A score with a quote that is not in the text does not count. First see if it was only cut in the middle. If it was invented, ask a new reader for that part again.

## Phase 5: Decide what to do

Show the user the verdict in three sentences, the score of each part, the corrections and the list of changes. Then separate that list in two:

1. **Scenes that are missing.** The hard moment happens off screen, or somebody tells it afterwards. These come first.
2. **Changes inside scenes that exist.** Cuts, a price for a decision, an earlier ending.

Do not promise that a change will raise the score. We made twelve and it stayed the same: [our numbers](https://github.com/DoubleN96/ai-game-studio-skills/blob/main/docs/en/08-script-review.md#our-numbers).

Judge once, work, and judge again when there are new scenes. A difference of one or two tenths may be only noise.

**Verdict: COMPLETE** if every part has a report, the quotes are checked and the user has the ordered list. **Verdict: BLOCKED** if a part has no report or its quotes are false. Say which one.

Next: `/dialogue-judge` for the conversations, `/team-narrative` to write the scenes that are missing.
