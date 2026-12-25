export const meta = {
  name: 'dialogue-judge',
  description: 'Judge the conversations line by line, and test blind if each character can be recognised by the way they talk',
  phases: [{ title: 'Blind', detail: 'readers guess who says each line' }, { title: 'Conversations', detail: 'one judge for each part' }],
}
// For the Workflow tool of Claude Code. With another tool, read it as a recipe: each agent(...) is a new conversation.
// args = {
//   parts: [{ key: 'ch1', file: 'judge/ch1.txt', note: 'optional' }],
//   blind: { folder: 'judge/blind/readers', lines: 120, readers: 3 },   optional: made by blind_test.py prepare
//   kind: 'a comedy RPG, read in small boxes and recorded with voices',   language: 'English'
// }
// We ran a version of this with our own paths. This general one was only tried with pretend agents.
const A = typeof args === 'string' ? JSON.parse(args) : args || {}
if (!Array.isArray(A.parts) || !A.parts.length || A.parts.some(p => !p.key || !p.file)) throw new Error('args.parts needs at least one { key, file }')
if (A.blind && !(A.blind.folder && A.blind.lines > 0)) throw new Error('args.blind needs { folder, lines }')
const text = { type: 'string' }, number = { type: 'number', minimum: 0, maximum: 10 }
const list = (props, more) => ({ type: 'array', items: { type: 'object', required: Object.keys(props), properties: props }, ...more })
const object = props => ({ type: 'object', required: Object.keys(props), properties: props })
const quote = { type: 'string', description: 'literal, from one single line of the file' }
const PROBLEMS = ['explains', 'telegraphic', 'does not answer', 'line for effect', 'sounds written', 'joke does not land', 'not understood', 'anybody could say it', 'repeated']

const GUESSES = object({
  answers: list({ n: { type: 'integer' }, who: text }),
  confusions: { type: 'string', description: 'which characters sound the same, and why' },
})
const REPORT = object({
  score: number, sounds_like_people: number, funny: number, they_listen: number,
  summary: text,
  best: list({ scene: text, quote, why: text }, { maxItems: 5 }),
  weak: list({ scene: text, quote, problem: { type: 'string', enum: PROBLEMS }, rewrite: { type: 'string', description: 'the line again, in the voice of that character, or CUT' } }, { maxItems: 20 }),
  tics: list({ pattern: text, how_often: text, examples: { type: 'array', items: quote } }),
  not_needed: list({ scene: text, why: text }),
})
const base = `Read only: do not create, change or delete files. Open only the files named here. Write in ${A.language || 'the language of the script'}, clearly.\n\n`

const [guesses, reports] = await Promise.all([
  parallel(Array.from({ length: A.blind ? A.blind.readers || 3 : 0 }, (_, i) => () => agent(base + `Blind test ${i + 1}. ${A.blind.folder}/samples.md has lines of each character, with the name. ${A.blind.folder}/blind.md has ${A.blind.lines} lines without a name. Read both and say who says each one, only by the way of talking and by what that person cares about. Answer all ${A.blind.lines}, with the name written as in the samples. You are not told how many lines each one has.`, { label: `blind ${i + 1}`, phase: 'Blind', schema: GUESSES }))),
  parallel(A.parts.map(p => () => agent(base + `You write dialogue for film and theatre. You have a very good ear and you are demanding. You do not know the authors. Judge ONLY the conversations in ${p.file}, all of them, also the small and optional ones. Somebody else judges the plot. The work: ${A.kind || 'a story game, read in small boxes'}.

Read each conversation as if you heard it in a bar. Ask yourself: would a person say this? Does it answer what was just said, or does each one drop their own line? Is it really funny, or does it only have the shape of a joke? Do you understand it the first time, without having read the script? Can you say it aloud without tripping? Watch for the round line at the end of every box, for telegrams, and for dialogue where everybody is equally witty.

Scores from 0 to 10: 5 is correct and forgettable, 7 is a good film, 9 is among the best ever written. In doubt, the lower one. Quotes are literal: a program will check them. In "weak", choose the lines that do most harm and write each one again in the voice of that character, or CUT if it is not needed. Do not propose plot changes. ${p.note || 'Lines in square brackets are camera and sound. A line with "*" is an answer the player can choose.'}`, { label: `dialogue:${p.key}`, phase: 'Conversations', schema: REPORT }).then(r => r && { part: p.key, ...r }))),
])
const done = reports.filter(Boolean), missing = A.parts.map(p => p.key).filter(k => !done.some(r => r.part === k))
if (missing.length) log(`No report for: ${missing.join(', ')}`)
return { blind: guesses.filter(Boolean), reports: done, missing }
