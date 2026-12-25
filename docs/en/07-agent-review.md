# 7. Review with player and critic agents

[Español](../es/07-revision-con-agentes.md) · [All tutorials](../../README.md#tutorials)

> Run the commands from the `ai-game-studio-skills` folder, in a new terminal, with the [tools](../../README.md#tools-for-the-tutorials) installed.

The agent that built the game thinks it is great. Ask somebody else.

We use three filters. Each one is cheaper than the next, so they go in this order.

## 1. A program

Does it open, does it react, does it stay free of errors on a phone screen? You do not need AI for that. In one terminal, serve the folder where the `index.html` is. Here, our hit lab:

```bash
python3 -m http.server 8000 --directory examples/hit-feel     # Ctrl+C to stop
```

In a second one, also from `ai-game-studio-skills`:

```bash
cd examples/playtest
npm install
node smoke.mjs http://localhost:8000/ shots
```

```text
360x740: ok
390x844: ok
1280x720: ok
```

[smoke.mjs](../../examples/playtest/smoke.mjs) taps at random, saves screenshots and fails if there are page errors, missing files or sideways scroll. It uses your Chrome. If it does not find it: `CHROME=/path/to/chrome node smoke.mjs …`.

## 2. Players

Several agents, each with a different way of playing. They have not seen the code or the plan. Give each one this:

```text
You are a player, not a developer. Do not read the code.
Who you are: <pick one: impatient, 20 seconds of patience, one thumb /
              careful, reads everything, looks for unfair odds /
              tries to break it: turns the phone, taps fast, loses the connection>
Open <url> in a 390x844 screen and play for five minutes. Take a screenshot at 1, 5, 15, 30 and 60 s.
Tell me, with the second and the screenshot:
1. What did you think you had to do? When did you know?
2. The best moment and the most boring one.
3. Every bug, with the steps to repeat it.
4. Would you play again? Yes or no, and one reason.
Do not suggest new features. If you did not see it, say so.
```

An agent looks at screenshots, not at a moving picture. It is good at finding hidden buttons, small text and broken steps. It is bad at saying if a jump feels nice. For that you need a person with a phone.

## 3. The critic

A different agent gets the players' reports and the screenshots, and can say no.

```text
You decide if this goes out. You did not build it.
Give 0 to 10 for: understood in 5 seconds, feels good, looks finished, wants one more go.
For each score, point to a screenshot. Without proof, the score is 0.
Anything under 8 goes back with ONE specific change.
List up to five problems, worst first. Say what you could not check.
```

## The round

```text
build → program → 3 players → critic → fix only what failed → repeat
```

- **Each builder has its own files.** Two agents in the same file undo each other's work.
- **Two or three rounds.** After that, let a person play.
- **Fresh eyes.** New players each round. The old ones already know where the button is.
- **Fix the cause.** If three players miss the button, the button is in the wrong place. Do not add a tutorial.

[multi-agent-game-build.example.js](../../workflows/multi-agent-game-build.example.js) puts it all together as a template: four builders with separate files, three players, a critic, two rounds and delivery. It says at the top how to use it. It is a short version of the one we used for Marea Chispa, and this short version has not been run from start to finish.

One player with Codex, allowed to write only in the current folder:

```bash
codex exec -s workspace-write "$(cat player.txt)" </dev/null
```

Without `</dev/null` it can wait for ever.

With the studio: `/playtest-report`, `/balance-check`, `/team-polish`.

Next: [review a script and its dialogue](08-script-review.md)
