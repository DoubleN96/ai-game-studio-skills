export const meta = {
  name: 'script-judge',
  description: 'Judge a script on a fixed scale: one reader for each part, one for the whole arc, and a final judge who corrects them',
  phases: [{ title: 'Read', detail: 'one reader for each part and one for the arc' }, { title: 'Verdict', detail: 'checks the scenes, corrects the scores and orders the changes' }],
}
// For the Workflow tool of Claude Code. With another tool, read it as a recipe: each agent(...) is a new conversation.
// args = {
//   parts: [{ key: 'ch1', file: 'judge/ch1.txt' }, { key: 'ch2', file: 'judge/ch2.txt', context: ['judge/ch1.txt'], note: 'optional' }],
//   plan: 'judge/plan.md',      optional: the plan of the whole story. Without it, the arc reader reads every part
//   scale: 'path/to/scale.md',  optional
//   kind: 'a comedy RPG about a village',   language: 'English'
// }
// We ran a version of this with our own paths. This general one was only tried with pretend agents.
const A = typeof args === 'string' ? JSON.parse(args) : args || {}
if (!Array.isArray(A.parts) || !A.parts.length || A.parts.some(p => !p.key || !p.file)) throw new Error('args.parts needs at least one { key, file }')
const SCALE = A.scale || '.claude/skills/script-judge/references/scale.md'
const text = { type: 'string' }, number = { type: 'number', minimum: 0, maximum: 10 }
const list = (props, more) => ({ type: 'array', items: { type: 'object', required: Object.keys(props), properties: props }, ...more })
const object = props => ({ type: 'object', required: Object.keys(props), properties: props })
const CRITERIA = ['conflict', 'subtext', 'voices', 'humour', 'emotion', 'structure', 'image', 'clarity']
const quote = { type: 'string', description: 'literal, from one single line of the file' }

const REPORT = object({
  summary: text,
  scores: list({ criterion: { type: 'string', enum: CRITERIA }, score: number, quote_for: quote, scene_for: text, quote_against: quote, scene_against: text, reason: text }, { minItems: 8, maxItems: 8 }),
  best: list({ scene: text, why: text }),
  worst: list({ scene: text, problem: text, quote }),
  comparison: list({ work: text, what_it_does_better: text, where_we_hold: text }),
  craft_checks_that_fail: list({ check: text, scene: text }),
  changes: list({ scene: text, change: text, impact: { type: 'string', enum: ['high', 'medium', 'low'] } }),
  score: number,
})
const VERDICT = object({
  verdict: { type: 'string', description: 'three clear sentences for somebody who does not write scripts' },
  reaches_the_bar: { type: 'string', enum: ['yes', 'almost', 'no'] },
  parts: list({ part: text, score: number, reason: text }),
  global_score: number,
  corrections: { type: 'string', description: 'which scores you changed and why' },
  comparison: list({ work: text, what_separates_us: text, where_we_hold: text }, { maxItems: 3 }),
  already_there: list({ scene: text, quote, why: text }),
  changes: list({ where: text, change: text, why: text, new_art: { type: 'boolean' } }, { maxItems: 10 }),
})

const base = `You read scripts for a film studio. You are demanding, fair, and you gain nothing by being kind. You do not know the authors.
The work: ${A.kind || 'a story game'}. Read ${SCALE} first and apply its scale and its rules to the letter.
Read only: do not create, change or delete files. Open only the files named here. If you come across earlier scores or reviews, do not read them.
Read the whole text, in pieces if you need to. Quotes are literal: a program will check them. Write in ${A.language || 'the language of the script'}, clearly.\n\n`
const files = A.parts.map(p => `${p.key}: ${p.file}`).join('\n')
const jobs = A.parts.map(p => [p.key, `Judge this part: ${p.file}.${p.context?.length ? ` For context, skim first: ${p.context.join(', ')}. Do not score those.` : ''} ${p.note || ''}`])
jobs.push(['arc', A.plan
  ? `Judge the arc of the whole story: ${A.plan}. It is a plan, not dialogue. Look at the premise, the question that keeps us going, how people change, how it grows, the turns, schemes that repeat, and the ending. In "voices" and "humour" score what is on the page, and say that it is a plan. Say where it sags.`
  : `Judge the arc of the whole story. Read every part in order:\n${files}\nLook at the question that keeps us going, how people change, how it grows, the turns, schemes that repeat, and the ending. The scenes one by one are for other readers. Say where it sags.`])

phase('Read')
const reports = (await parallel(jobs.map(([key, job]) => () => agent(base + job, { label: `read:${key}`, phase: 'Read', schema: REPORT }).then(r => r && { part: key, ...r })))).filter(Boolean)
const missing = jobs.map(j => j[0]).filter(k => !reports.some(r => r.part === k))
if (missing.length) log(`No report for: ${missing.join(', ')}`)
if (!reports.length) return { reports, missing, verdict: null }

phase('Verdict')
const verdict = await agent(base + `You are the final judge. Below are ${reports.length} reports by readers who did not talk to each other.${missing.length ? ` There is no report for: ${missing.join(', ')}. Say so.` : ''}
Do not average. Open the texts and check the scenes that weigh most: the best, the worst and those where readers disagree. Correct any score that is too high or unfair, and put every part on the same scale.
Then answer one question: does it reach the bar, a 7? Give at most ten changes, ordered by how much each one would raise the score. Say when a change means writing a scene that is missing, and when it needs new art.
TEXTS:\n${files}${A.plan ? `\nplan: ${A.plan}` : ''}\nREPORTS:\n${JSON.stringify(reports)}`, { label: 'verdict', phase: 'Verdict', schema: VERDICT })
return { reports, missing, verdict }
