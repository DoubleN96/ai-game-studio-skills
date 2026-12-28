---
name: gamestudio-game-story
description: "Turn a small idea into the script of a JRPG or action RPG: promise, one rule with a cost, twists that are planted before they fall, characters, chapters, and scenes with dialogue, framing, music and fights that tell something. A program checks the clues, and separate judges score plot, twists and creativity. Use when a game needs a story, a twist, a chapter plan or its first scenes."
argument-hint: "[the idea, in one sentence]"
user-invocable: true
allowed-tools: Read, Glob, Grep, Write, Edit, Bash, Agent, Workflow, AskUserQuestion
model: sonnet
---

# Game Story

If no argument is given, explain the usage and stop:
> Usage: `/game-story [the idea, in one sentence]`, for example `/game-story a station where you can leave your tiredness at the left luggage office`.

This skill **writes** the story. `/script-judge` and `/dialogue-judge` judge the script and the conversations, and they are used here as they are.

Read [references/twists.md](references/twists.md) before phase 3, [references/staging.md](references/staging.md) before phase 7, and copy from [references/templates.md](references/templates.md). For the craft of a single scene there is a short guide, [Writing a strange story that people believe](https://github.com/DoubleN96/ai-game-studio-skills/blob/main/docs/en/writing-craft.md).

## Limits

- The story is new. Study how a twist is built, and never copy a plot, a character, a line or a melody. No "in the style of" somebody. If the result is close to a work you know, say it and change it.
- Do not ask for scripts of other people's games or films, and do not paste them.
- If you name a fact about another work, give the source. If you have not read it, say "not checked".
- Real people do not appear without their permission. If the idea comes from somebody's life, ask what must stay out.
- Your scores come from language models. They find holes. They do not know if anybody will cry.
- Ask once before you write in `design/story/`, and show what you will create. Never overwrite a story that is already there: propose the changes.

## Size

Decide it first, because it changes everything else. These are our starting points, not measured rules. Between two sizes, use the closest column.

| | 20 minutes | 2 to 4 hours | 30 hours |
|---|---|---|---|
| Chapters | 1 | 3 to 5 | 10 to 15 |
| Scenes | 5 to 8 | 20 to 40 | Plan chapter by chapter |
| Big twists | 1 | 1 or 2 | One near the middle, one near the end |
| Small turns | 1 | 1 for each chapter | 1 every one or two chapters |
| Cast that talks a lot | 2 or 3 | 4 or 5 | 6 to 8, not all from the start |
| Write now | Everything | The plan and chapter 1 | The plan, the three hardest scenes and chapter 1 |

In a long game a clue has to survive two weeks without playing. Plant it again in another form.

Count the minutes too. If the thing the player does most is one line in the plan, the game is not written.

## Phase 1: The idea, in three questions at most

Look in `design/` first. Do not ask what is already written there. Then ask together, once, each question with two or three answers written by you for **this** idea, and one marked as recommended:

1. **Who has most to lose if this idea is true?** That is your lead, or somebody your lead loves.
2. **What should the player feel at the end, that they did not feel at the start?**
3. **How long is it, and what does the player do with their hands?** Fight, explore, talk, carry.

If the user says "you choose", take your recommendations, mark them as guessed and go on.

## Phase 2: Promise and world

Write five lines:

- **Promise:** what the player gets, in one sentence without names or places.
- **Rule:** one. A child can repeat what they saw after one scene. If half of it is hidden until the twist, write both halves.
- **Cost:** what it takes, from whom, and how it is seen. "My relief lands on somebody else" is the first idea of everybody, ours too. Look at others: I pay it myself, it is paid later, an option closes for ever, it takes time.
- **What everybody says about it.** Nobody has to be lying: they repeat what is comfortable.
- **What is true, and where it can be seen from the first scene.**

Test the rule in five cases: a fight, an animal, far from home, two people together, and the ending. If one of them needs another explanation, the rule is wrong. Ask also why the people who live with it still fall for it.

Then ask who has to clean, carry or pay for the wonder on an ordinary Tuesday. That answer gives you the places, the jobs and the side quests.

## Phase 3: Three candidates for each twist

Never keep the first one: it is usually the first for everybody. Write three that are **different in kind**, from the patterns in [twists.md](references/twists.md), and put them through the test. This is the only list:

1. What does the player believe just before?
2. Which three clues did they see, and what innocent reason had each one?
3. Who do we feel differently about, and what did we feel before?
4. Who lies? A character may. The game may not.
5. What does the player do differently afterwards: verb, route, companion, fight?
6. If you already know it, is it still worth playing?
7. Does it follow from the one rule, with nothing new to explain?
8. In a long game: is it understood two weeks after the clue?

A candidate is out if nobody changes in our eyes (3), if the game lies (4) or if it needs a new rule (7). Among the rest, choose the one that changes most in 5. If none passes, go back to phase 2.

**Are there two twists?** Read each clue of the second one as somebody who already knows the first. If that solves it, the second cannot be a fact. Make it a decision, a motive or a price.

**Is it ours again?** In our two complete examples, what relieves one person falls on another. If yours does that too, write one candidate where it does not. [The Last Channel](https://github.com/DoubleN96/ai-game-studio-skills/blob/main/examples/game-story/last-channel.md) is a plan with another shape.

**Nearest works.** Name three, what they share with yours, what is different, and whether you checked it or it is from memory. If they share the rule **and** the twist, go back to phase 2.

Show the table to the user with your choice and the reason. **This is their decision.** A story of 20 minutes needs one twist. Do not add another to look clever.

## Phase 4: Characters

One card for each person who talks: what they want this week, what they hide and from whom, what they get wrong, and **what they do when there is a problem**.

That last line is the voice. Before writing dialogue, make a table: three situations (bad news, somebody asks for help, they are caught) and what each character does with their words. Give orders, count, change the subject, ask about the other person, read the rule aloud. If two rows are the same, change one now. **Two people at most dodge the question.** At least one answers straight, and another says too much. Compare the table with your last story too. A catchphrase does not separate anybody.

Everybody who keeps a secret needs a reason to keep it, and a moment when they almost tell it.

## Phase 5: Map of chapters

One row for each scene: who wants what, what stops them, what is different at the end. In a long game the chapters have their own table (template 6), which says what is lost in each one, and `Scenes` has at least every scene with a clue, a twist or a decision. Join each row to the one before with **but**, **so** or **meanwhile**. An "and then" is joined, moved or cut. A calm that you put there on purpose can stay: write that it is one.

Then share out the story. Not everything is a cutscene:

| Place | What it does best | Do not ask it to |
|---|---|---|
| Scene | A decision with a price, face to face | Explain a rule we have seen |
| Fight | A relationship or a lie, turned into a rule | Hold a speech between blows |
| Exploring | What happened before we came | Hide something essential in one corner |
| Object | A contradiction: a date, an owner, a price | Tell the history of the kingdom |
| Camp | What has changed between two people | Sum up the chapter |
| Side quest | The same theme in another life | Be more urgent than the main story |

Compare how all the scenes end, in one list. If three of them end with a line that closes the subject, change two.

## Phase 6: Plant and pay

Fill the tables `Scenes`, `Twists`, `Clues` and `Facts` of [templates.md](references/templates.md) in `design/story/story.md`. For each big truth:

- three clues in different channels: talk, image, play, object, music;
- at least one on the path that everybody walks;
- each clue hides behind another use, a joke, a habit, a tutorial, and **both readings are true**;
- never only by ear. Many people play without sound;
- the two halves of a proof are not in the same scene;
- a clue with a silence, a cut in the music and a sudden gesture is not hidden;
- if we are looking for somebody, do not put a person without a name next to us. Give them a name and a job. A character may lie about it.

```bash
python3 .claude/skills/game-story/scripts/check_story.py design/story/story.md
```

It fails if a twist has fewer than two clues before it, a clue is never paid, a scene has nobody who wants something or nothing that stops them, or somebody uses a fact before learning it or after forgetting it. Fix every `FAIL`. Read every `note` and decide. For a long game give it the files of the chapters in order. If the player chooses the order, check one file for each route.

The program compares tables. It cannot see that a clue is too obvious, or that the table does not match the scene. Follow by hand the objects that matter (who has them in each scene) and what each choice of the player changes.

**Cold read, before you write the twist.** For each twist, make a file with only what comes before it. Where a scene is not written, put a summary of what the player sees and hears, with its clues, and without the truth or the innocent reason. Two new readers say what they expect: run [story_judges.js](scripts/story_judges.js) with `"only": "cold"`, or open two new conversations.

If most of them guess it and are sure, change the innocent reason or bring the twist forward. If you leave it easy to guess on purpose, write what else surprises. If you cannot open conversations, ask a person, or go on and finish as DRAFT.

## Phase 7: Scenes

**Write the hardest three first**, whole and on screen: usually the twist, the scene that prepares it, and the one that pays for it. With 20 minutes of game, two may be enough. In a long game, the scene of the last twist is always one of them. If somebody only tells the hard moment later, it is not written yet.

Then write **one whole round of what the player repeats**, with three variations that change something: three doors, three repairs, three customers. It is most of the game, and the easiest thing to leave in one line.

Before each scene, five lines: who wants what from whom, what stops them, what is not said, what the player does with their hands, what is different at the end. Then write it with the template, and with [staging.md](references/staging.md):

- **Dialogue.** People answer what they have heard, or avoid it on purpose. Aim for 80 characters in each box and never more than 104: `check_story.py --boxes design/story/ch1.txt` counts them. One piece of news in each line. Not every box ends in a clever line.
- **Framing.** Two for each shot, vertical and horizontal. A clue has to be seen in both.
- **Music, sound and silence.** What the theme says here, what is heard in the place, and where everything stops and for how long.
- **Fight.** What the enemy wants apart from winning, the rule that shows it, what we understand half way, what is different after it. Change the enemy for a wolf: if nothing breaks, the fight tells nothing.
- **Choices.** For each option, write what everybody knows, owes and feels afterwards, and check that the next scenes are true on both sides. If the result is the same, take the option out or change what it costs. Guilt cannot depend on an option that takes it away.

Propose to the user which lines to cut, and ask them to read the scene aloud. You cannot. Then check that the scene and the tables still say the same, and run the program again.

## Phase 8: Judges

Five, and each one looks at one thing.

| Judge | Looks at | Where |
|---|---|---|
| Plot | Cause, want, price, rhythm | [scripts/story_judges.js](scripts/story_judges.js) |
| Twists | Fair, surprising, felt, played | the same |
| Creativity | What is its own, and what is the first idea of everybody | the same |
| Script | Each scene as film and game | `/script-judge` |
| Dialogue | How people talk, and a blind test | `/dialogue-judge` |

Prepare clean copies in `judge/`: the plan **without the sections `Twist candidates` and `Nearest works`**, one file for each written chapter, and for each twist the file of the cold read, up to date. Leave the columns `truth` and `innocent reason`: the judge of twists needs them.

Say how many agents you will use before you start. For the five judges it is **8, plus 2 for each chapter file, plus 2 for each twist**. Three files and two twists are 18. The cold read of phase 6 is another 2 for each twist.

```json
{
  "story": "judge/story.md",
  "parts": [{"key": "ch1", "file": "judge/ch1.txt"}],
  "cold": [{"twist": "t1", "file": "judge/before_t1.txt"}],
  "kind": "a 20-minute action RPG about a railway station",
  "language": "English"
}
```

The `cold` readers stop just before the twist and say what they expect. Somebody who has read the plan cannot tell you if it surprises.

**Without the Workflow tool**, do the same by hand: one new conversation for each `agent(...)` in the script, with that text. If you cannot open new conversations, judge it yourself, one judge at a time, and tell the user that the author has judged their own work. That is worth less.

Save the result as `judge/story-verdict.json` ([its shape](references/templates.md#7-the-verdict-of-the-judges)) and check the quotes with the program of `script-judge` (`gamestudio-script-judge` in Codex):

```bash
python3 .claude/skills/script-judge/scripts/check_quotes.py judge/story-verdict.json judge/story.md judge/ch1.txt judge/before_t1.txt
```

A score with an invented quote does not count. Run `/script-judge` and `/dialogue-judge` only when there are scenes written.

The blind test needs two characters with 25 lines each, or 11 with `--samples 5 --blind 6`. Many stories of 20 minutes do not have them, and with only two characters a good result says little. Then use only the part of `/dialogue-judge` that reads the scenes. If somebody changes name with the twist, give them one name in the copy for this test.

## Phase 9: Fix

1. Take the weakest judge first. **Do not average**: a 9 in twists does not repair a 4 in plot.
2. Inside it, in this order: scenes that are missing, then structure and price, then changes inside a scene.
3. Run `check_story.py` again. A moved scene breaks clues.
4. New judges for the next round. They do not see old scores or know what you fixed.
5. **If two rounds do not move the score, stop retouching.** Change the scene, the price or the structure, or keep the story and test it with people.

## What we have not achieved

- Our own RPG got **6.5 out of 10, and 6.5 again**, in the two rounds we have published. Our bar was 7. Between them we made **twelve changes inside scenes that already existed**, and we rewrote the plan of the rest. The score did not move.
- In the blind test, readers knew who was talking 62 % of the time. Our goal is 70 %. Our two leads were taken for each other.
- We never scored the same text twice, so we do not know how much of a tenth is noise.
- All those judges were language models. [The numbers](https://github.com/DoubleN96/ai-game-studio-skills/blob/main/docs/en/08-script-review.md#our-numbers).
- This skill puts in order what we learned there. **It has not produced a finished game yet**, and the three new judges have scored one story, once: plot 6.5, twists 6.3, creativity 6.8. Two cold readers out of two guessed its twist, after we had already fixed it for that. [The round](https://github.com/DoubleN96/ai-game-studio-skills/blob/main/docs/en/10-from-idea-to-scene.md#one-real-round).

Tell the user this when they ask if the story is good.

## Finish

Give the user the promise, the chosen twist, the table of clues, the scenes, the score of each judge without an average, and the list of what is still weak.

- **Verdict: COMPLETE** if `check_story.py` has no `FAIL`, the hardest scenes are written, cold readers who are not the author read up to each twist, every judge is somebody else and has a report with checked quotes, and the user chose the twist. "You choose" counts, if they said it after seeing the table.
- **Verdict: DRAFT** if all that is missing is outside eyes: the author was the judge, or there were no cold readers.
- **Verdict: BLOCKED** if anything else is missing.

Say what is missing. A low score does not block: hiding it does.

Next: `/game-voices` to record it, `/game-music` for the theme, `/prototype` to play the first scene.
