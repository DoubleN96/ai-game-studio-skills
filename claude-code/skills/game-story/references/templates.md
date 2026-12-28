# Templates

Copy them and fill them in. There are two complete examples, [Left Luggage and The New Woman](https://github.com/DoubleN96/ai-game-studio-skills/tree/main/examples/game-story).

Everything goes in `design/story/story.md`, except the scenes (template 3). The five lines before a scene are working notes: do not keep them.

## 1. The plan: `design/story/story.md`

`check_story.py` reads the four tables under **Scenes**, **Twists**, **Clues** and **Facts**. Keep those headings and the names of the columns in English. The rest can be in any language, and you can add columns. Anything in `[brackets]`, `?`, `TBD` or `-` counts as empty.

````markdown
# [Title]

## Promise
- **Small idea:**
- **For the player:** [what they get, in one sentence without names]
- **Rule:** [one: what we see, and what is hidden]
- **Cost:** [what it takes, from whom, and how it is seen]
- **What everybody says:**
- **What is true, and in sight:**

## Twist candidates
| Candidate | We believed | It is | Who do we feel differently about? | What changes in play | Decision |
|---|---|---|---|---|---|

## Nearest works
| Work | What it shares | What is different | Checked, or from memory? |
|---|---|---|---|

## Characters
| Who | Wants | Hides, and from whom | Gets wrong | When there is a problem, they | Never |
|---|---|---|---|---|---|

## Scenes
| id | who | wants | obstacle | because | ends with | learns | uses |
|---|---|---|---|---|---|---|---|
| s1_name | ANA | [ ] | [ ] | [but / so / meanwhile] | [ ] | ANA: f1 | LUIS: f1 |

## Twists
| id | scene | believes | truth |
|---|---|---|---|

## Clues
| id | twist | scene | clue | innocent reason | channel | path | payoff |
|---|---|---|---|---|---|---|---|

## Facts
| id | fact | known by |
|---|---|---|
````

- **Scenes** go in the order in which they are played. The order of the rows is the time of the story.
- **learns / uses:** `NAME: fact`, separated by commas. *Uses* means that they say it, act on it or hide it. A fact learned in a scene can be used in the same one.
- **forgets:** an optional column, written in the same way. The fact is lost when that scene ends, until somebody learns it again.
- **who:** always the same name for the same person. In the script, use the name that the player sees at that moment.
- **Clues:** `twist` is `-` when the clue prepares something smaller. `path` is `yes` if everybody walks past it. `payoff` is the scene where it gets its real meaning.
- **Facts:** only secrets and news that matter. `known by` is who knows before the story starts.

The same in JSON: `{"scenes": [{"id": "s1", "who": "ANA", ...}], "twists": [], "clues": [], "facts": []}`.

## 2. Voices, before the dialogue

| | Gets bad news | Is asked for help | Is caught |
|---|---|---|---|
| ANA | | | |
| LUIS | | | |

Write what they **do** with words, not an adjective. If two rows are the same, change one.

## 3. A scene: `design/story/ch1.txt`

The three judges, `/script-judge` and the blind test of `/dialogue-judge` can read this shape.

```text
--- s1_name
[Place, hour, who is there and what they are already doing.]
[Vertical: what is near, what is behind, where the clue is.]
[Horizontal: who is on each side, where the clue is.]
[Music: which theme and in which version. Sound: what is heard in the place.]
ANA: One line for each box.
[Silence: how many seconds, and what the player can do.]
LUIS: He answers, or avoids it on purpose.
* An answer the player can choose
* Another one, that costs something too
```

## 4. A fight

- **What it wants, apart from winning:**
- **The rule that shows it:**
- **Half way, we understand that:**
- **Afterwards, what is different:**
- **If I change the enemy for a wolf, this breaks:**

## 5. A theme

- **Whose, and what it means:**
- **First time** (scene, instruments):
- **Crack** (scene, what changes):
- **Truth** (scene, what changes):
- **Where it is missing on purpose:**
- **What tells the same without sound:**

## 6. A chapter of a long game

| Chapter | Question it opens | Question it answers | What is lost | What the player can do that they could not before | Clues planted | Clues repeated in another form | Small turn |
|---|---|---|---|---|---|---|---|

## 7. The verdict of the judges

`judge/story-verdict.json`, if you do phase 8 by hand. The workflow returns this shape. `check_quotes.py` reads only `quote`, `quote_for` and `quote_against`, so do not change those names. Each quote is literal, from one line, or from one cell of a table.

```json
{
  "cold": [{"twist": "t1", "believes": "He is lazy.",
            "guesses": [{"what_happens_next": "She finds him awake.", "how_sure": "low", "quote": "Did you sleep?"}],
            "strange": [{"quote": "And he's a big man.", "why": "Nobody asked."}]}],
  "reports": [{"judge": "plot", "summary": "Three sentences.", "score": 6,
               "scores": [{"criterion": "price", "score": 5, "reason": "Nobody loses anything here.",
                           "quote_for": "You'd be asleep.", "scene_for": "s3_the_form",
                           "quote_against": "I expect I would.", "scene_against": "s3_the_form"}],
               "changes": [{"where": "s6", "change": "Write it", "why": "It is only told", "kind": "a scene that is missing"}]}],
  "missing": ["twists", "creativity"]
}
```

One report for each judge: `plot`, `twists` and `creativity`. Their criteria are in [story_judges.js](../scripts/story_judges.js), after the word `criteria`. The numbers above are invented.
