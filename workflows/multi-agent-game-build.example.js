// Template: one round of builders, players and a critic, repeated until the critic says yes.
//
// How to use it (Claude Code, which runs this file with its Workflow tool):
//   1. Copy it into your game project and write your game in GAME and your files in BUILDERS.
//   2. Ask: "Run the workflow in multi-agent-game-build.example.js".
//   With another tool, read it as a recipe: each agent(...) is one conversation with that text.
//
// It starts 17 agents in two rounds, so it uses a lot of your plan. Begin with ROUNDS = 1.
// This is a short, general version of the one we used for Marea Chispa. We checked its syntax,
// but we have not run this version from start to finish.
export const meta = {
  name: 'multi-agent-game-build',
  description: 'Builders with separate files, three players, one critic, then delivery',
  phases: [{ title: 'Build' }, { title: 'Play' }, { title: 'Judge' }, { title: 'Deliver' }],
}

const ROUNDS = 2
const GAME = `Project: the current folder. A one-finger browser game, portrait phone screen, no libraries.
The idea in one sentence: <WRITE IT HERE>. The player should feel: <WRITE IT HERE>.
Rules: original art, names and sounds only. No real money. Every random reward shows its odds.
Do not publish, send messages, spend money or read secrets. Work only inside this folder.
Edit only the files you own. Commit only those files, with a clear message.`

// One owner per file. Two agents in the same file undo each other's work.
const BUILDERS = [
  { key: 'rules', files: 'js/game.js', task: 'the main loop, controls, difficulty and end of a run' },
  { key: 'feel', files: 'js/fx.js, style.css', task: 'hit stop, shake, sparks and numbers, with a reduced-motion mode. 60 frames a second on a mid-range phone' },
  { key: 'sound', files: 'js/audio.js', task: 'effects and music, silent until the first tap, with a mute button that is remembered' },
  { key: 'menus', files: 'js/menu.js, index.html', task: 'title, pause, results and saved progress' },
]

const PLAYERS = [
  'impatient: 20 seconds of patience, one thumb',
  'careful: reads everything and looks for unfair odds',
  'breaker: turns the phone, taps fast, leaves and comes back',
]

const BUILT = { type: 'object', required: ['ok', 'summary'], properties: { ok: { type: 'boolean' }, summary: { type: 'string' }, needs_from_others: { type: 'string' } } }
const PLAYED = { type: 'object', required: ['bugs', 'boring', 'again'], properties: { bugs: { type: 'array', items: { type: 'string' } }, boring: { type: 'string' }, again: { type: 'boolean' } } }
const VERDICT = { type: 'object', required: ['pass', 'fixes'], properties: { pass: { type: 'boolean' }, fixes: { type: 'array', items: { type: 'string' } } } }

let fixes = []
let verdict = null
for (let round = 1; round <= ROUNDS; round++) {
  phase('Build')
  const built = await parallel(BUILDERS.map(b => () => agent(
    `${GAME}\n\nYou own ONLY: ${b.files}. Build or improve: ${b.task}.
${fixes.length ? `Fix what belongs to your files and ignore the rest:\n- ${fixes.join('\n- ')}` : 'This is the first round.'}
Open the game and play for 30 seconds without errors before you commit. If you need a change in another file, write it in needs_from_others.`,
    { label: `build ${round}: ${b.key}`, phase: 'Build', schema: BUILT })))

  phase('Play')
  const played = await parallel(PLAYERS.map((who, i) => () => agent(
    `You are a player, not a developer. Do not read the code. You are ${who}.
Serve the current folder on port ${8101 + i}, open it at 390x844 and play for five minutes. Save screenshots at 1, 5, 15, 30 and 60 s in shots/round-${round}-player-${i + 1}/. Stop your server at the end.
Report each bug with its steps and its screenshot, the most boring moment, and whether you would play again. If you did not see it, say so.`,
    { label: `player ${round}: ${who.split(':')[0]}`, phase: 'Play', schema: PLAYED })))

  phase('Judge')
  verdict = await agent(
    `You decide if this game goes out. You did not build it. Look at the screenshots in shots/ and at these reports.
Builders: ${JSON.stringify(built.filter(Boolean))}
Players: ${JSON.stringify(played.filter(Boolean))}
Score 0 to 10: understood in 5 seconds, feels good, looks finished, wants one more go. Without a screenshot as proof, the score is 0.
pass is true only if everything is 8 or more. Otherwise give up to five fixes, worst first, each one a single specific change.`,
    { label: `critic ${round}`, phase: 'Judge', schema: VERDICT })
  log(`Round ${round}: ${verdict?.pass ? 'pass' : 'back to the builders'}`)
  if (verdict?.pass) break
  fixes = verdict?.fixes ?? []
}

phase('Deliver')
const delivery = await agent(
  `${GAME}\n\nFor this step you may edit any file. Join everything, open the game from start to finish on 360x740 and 1280x720, and fix small breaks.
Open problems, tell them as they are: ${JSON.stringify(verdict?.fixes ?? [])}
Write HOW_TO_PLAY.md with the controls and what is still not right. Do not publish anything.`,
  { label: 'deliver', phase: 'Deliver', schema: BUILT })

return { passed: verdict?.pass ?? false, open_problems: verdict?.fixes ?? [], delivery }
