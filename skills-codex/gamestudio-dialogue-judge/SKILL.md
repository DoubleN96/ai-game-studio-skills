---
name: gamestudio-dialogue-judge
description: "Judge the conversations of a script: would a person say this, do they answer each other, is it funny, and a rewrite for each weak line. Includes a blind test that measures if each character can be recognised without the name. Use when dialogue sounds written, when everybody talks the same, or before recording voices."
argument-hint: "[files of the script]"
user-invocable: true
allowed-tools: Read, Glob, Grep, Write, Bash, Agent, Workflow, AskUserQuestion
model: sonnet
---

# Dialogue Judge

If no argument is given, explain the usage and stop:
> Usage: `/dialogue-judge [files of the script]`, for example `/dialogue-judge judge/ch1.txt`.

This skill judges **how people talk**. For the story, use `/script-judge`. Run it before you record voices: a line costs nothing to change until somebody has said it.

The scripts are in `scripts/`, next to this file. They need Python 3 and nothing else.

## Limits

- The rewrites are proposals. Somebody who knows the characters accepts them one by one.
- The readers are language models. They find lines that sound written and voices that sound the same. They do not laugh. Read the scene aloud with a person too.
- It uses one agent for each chapter and three for the blind test. Say how many before you start.

## Phase 1: Prepare the test

The script needs one line for each speech, `NAME: what they say`. Then:

```bash
python3 .claude/skills/dialogue-judge/scripts/blind_test.py prepare judge/ch1.txt judge/ch2.txt judge/blind
```

For each character it takes ten lines with the name and fifteen without it. It leaves out lines of one or two words and lines that two people say, and tells you who has too few. For a short script, use `--samples 5 --blind 6`.

`judge/blind/key.json` has the answers. Never give it to a reader.

## Phase 2: Run it

With the Workflow tool, run [scripts/dialogue_judge.js](scripts/dialogue_judge.js) with these `args`:

```json
{
  "parts": [{"key": "ch1", "file": "judge/ch1.txt"}, {"key": "ch2", "file": "judge/ch2.txt"}],
  "blind": {"folder": "judge/blind/readers", "lines": 120, "readers": 3},
  "kind": "a comedy RPG, read in small boxes and recorded with voices",
  "language": "English"
}
```

`lines` is the number that `prepare` printed. Without the Workflow tool, open one new conversation for each `agent(...)` in the script, with that text.

Each judge reads the scenes **as if they heard them in a bar**, and has a closed list of problems:

| Problem | What it means |
|---|---|
| explains | Says what we have just seen, or the rule of the game |
| telegraphic | Pieces of sentences where a person would say a whole one |
| does not answer | Ignores what was just said, and not on purpose |
| line for effect | Round and quotable. The author is talking |
| sounds written | Correct on paper, strange in a mouth |
| joke does not land | Has the shape of a joke and nobody laughs |
| not understood | You need to have read the script |
| anybody could say it | Change the name and nothing happens |
| repeated | We have heard it before |

The list is closed so that you can count. If half of the weak lines are "line for effect", you have a habit, not twenty mistakes.

Every weak line comes with a rewrite in the voice of that character, or `CUT`.

## Phase 3: Count

Save the result as `judge/dialogue.json`:

```bash
python3 .claude/skills/dialogue-judge/scripts/blind_test.py score judge/blind/key.json judge/dialogue.json
```

It prints the right answers of each reader, the percentage of each character, who is taken for whom, and what chance alone would give. With eight characters, chance is 12.5 %.

Then check the quotes with `check_quotes.py`, from the `script-judge` skill (`gamestudio-script-judge` in Codex).

Our goal for a chapter is 70 % for the whole cast and 60 % for each lead. We chose those numbers, and we have not reached them yet.

## Phase 4: Fix

1. **Habits first.** If every box ends in a clever short line, all the characters share one rhythm. Let some lines end open, so that the other person can answer.
2. **Then the voices with a low percentage.** Go back to the character card: what they always want, how they build a sentence, what they avoid saying. A catchphrase raises the percentage and makes the character worse.
3. **Then the lines.** Show the user the original and the rewrite together. Change only what they accept.
4. Leave some short, plain answers alone. "I didn't see it" can belong to anybody, and that is fine.

Use a new `--seed` and new readers for the next round.

**Verdict: COMPLETE** if every part has a report, the blind test is counted and the user has decided on each rewrite. **Verdict: BLOCKED** if a report or a decision is missing. Say which one.

Next: `/game-voices` to record it.
