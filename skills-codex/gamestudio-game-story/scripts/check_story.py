#!/usr/bin/env python3
"""Check the plan of a story: clues, twists, wants and who knows what. Python 3, nothing to install.

  python3 check_story.py story.md [chapter2.md ...]
  python3 check_story.py story.json
  python3 check_story.py --boxes ch1.txt [ch2.txt ...]     lines of NAME: text over 80 (note) or 104 characters (FAIL)
  python3 check_story.py --selftest

In Markdown it reads the tables under the headings "Scenes", "Twists", "Clues" and "Facts", and nothing else.
JSON has the same four lists, with the names of the columns as keys. Several files count as one story, in that order.

  Scenes: id, who, wants, obstacle, learns, uses     learns and uses look like "ANA: f1, LUIS: f2"
          forgets (optional) is written like learns. The fact is lost when the scene ends
  Twists: id, scene
  Clues:  id, twist, scene, innocent reason, channel, path, payoff     "-" in twist is a clue for something smaller
  Facts:  id, known by                               who knows it before the story starts

FAIL ends with 1. A note is only advice. It counts and compares. It does not know if the story is good."""
import json, pathlib, re, sys

NEEDS = {'scenes': ['who', 'wants', 'obstacle'], 'twists': ['scene'],
         'clues': ['twist', 'scene', 'innocent reason', 'payoff'], 'facts': []}
ADVISED = {'scenes': ['learns', 'uses'], 'twists': [], 'clues': ['channel', 'path'], 'facts': ['known by']}
SPEECH = re.compile(r'^\s*([^\W\d_][^:\[\]*]{0,30}?)\s*:\s+(\S.*)$')  # the same as in blind_test.py
CHOICE = re.compile(r'^\s*(\*)\s+(.+)')
EMPTY = {'', '-', '–', '—', '?', '...', '…', 'tbd', 'todo', 'none', 'nothing', 'nobody', 'nada', 'nadie', 'ninguno', 'ninguna'}


def clean(cell):
    return re.sub(r'\s+', ' ', str(cell if cell is not None else '')).strip(' `*')


def empty(cell):
    return clean(cell).casefold() in EMPTY or bool(re.fullmatch(r'\[.*\]', clean(cell)))


def names(cell):
    """a cell or a JSON list -> its parts, without empty ones"""
    parts = cell if isinstance(cell, list) else re.split(r'[,;]', str(cell or ''))
    return [clean(p) for p in parts if not empty(p)]


def read_markdown(text):
    story, problems, section, header, fence = {k: [] for k in NEEDS}, [], None, None, False
    for n, line in enumerate(text.splitlines(), 1):
        line = line.strip()
        if line.startswith(('```', '~~~')):
            fence = not fence
        if fence:
            continue
        if title := re.match(r'#+\s+(.*)', line):
            name = re.sub(r'^[\d.)]+\s+|\s*:$', '', clean(title[1])).casefold()
            section, header = name if name in NEEDS else None, None
        elif section and line.startswith('|'):
            cells = [clean(c.replace('\\|', '|')) for c in re.split(r'(?<!\\)\|', line[1:].removesuffix('|'))]
            if header is None:
                header = [c.casefold() for c in cells]
            elif [c.casefold() for c in cells] == header or ('--' in line and all(re.fullmatch(r':?-+:?', c) for c in cells)):
                continue  # a second table under the same heading, or the line below the header
            elif len(cells) != len(header):
                problems.append(f'line {n}: {len(cells)} cells under {len(header)} columns')
            else:
                story[section].append(dict(zip(header, cells)))
    return story, problems


def read(path):
    text = pathlib.Path(path).read_text(encoding='utf-8')
    if not str(path).lower().endswith('.json'):
        return read_markdown(text)
    data = json.loads(text)
    if not isinstance(data, dict) or any(not isinstance(data.get(k, []), list) or any(not isinstance(r, dict) for r in data.get(k, [])) for k in NEEDS):
        raise ValueError('expected {"scenes": [{...}], "twists": [...], "clues": [...], "facts": [...]}')
    return {k: [{c.casefold(): v for c, v in row.items()} for row in data.get(k, [])] for k in NEEDS}, []


def check(story):
    """-> (problems, notes)"""
    bad, notes, ids = [], [], {}
    for kind, needs in NEEDS.items():
        ids[kind] = {}
        for n, row in enumerate(story[kind]):
            key = clean(row.get('id')).casefold()
            if empty(key):
                bad.append(f'{kind}: row {n + 1} has no id')
            elif key in ids[kind]:
                bad.append(f'{kind}: the id "{key}" is used twice')
            else:
                ids[kind][key] = n
            for column in needs:
                if empty(row.get(column)) and not (column == 'twist' and clean(row.get(column)) == '-'):
                    bad.append(f'{kind[:-1]} {key or n + 1}: "{column}" is empty')
    if not story['scenes']:
        bad.append('no scenes found: is the heading exactly "Scenes"?')
    for kind, columns in ADVISED.items():
        if not story[kind] and kind != 'scenes':
            notes.append(f'no {kind} found: is the heading exactly "{kind.capitalize()}"?')
        for column in columns:
            if story[kind] and not any(column in row for row in story[kind]):
                notes.append(f'{kind}: there is no column "{column}", so it was not checked')

    def when(kind, row, column):
        """the place of a scene in the story, or None. It reports a scene that does not exist"""
        value = clean(row.get(column)).casefold()
        if empty(value):
            return None
        if value not in ids['scenes']:
            bad.append(f'{kind} {clean(row.get("id"))}: the scene "{value}" does not exist')
        return ids['scenes'].get(value)

    planted = {key: [] for key in ids['twists']}
    turns = {clean(t.get('id')).casefold(): when('twist', t, 'scene') for t in story['twists']}
    for clue in story['clues']:
        name, at, paid = clean(clue.get('id')), when('clue', clue, 'scene'), when('clue', clue, 'payoff')
        if at is not None and paid is not None and paid <= at:
            bad.append(f'clue {name}: it is paid in {clean(clue["payoff"])}, which is not after {clean(clue["scene"])}')
        twist = clean(clue.get('twist')).casefold()
        if empty(twist):
            continue
        if twist not in planted:
            bad.append(f'clue {name}: the twist "{twist}" does not exist')
        elif None not in (at, turns[twist]) and at < turns[twist]:
            planted[twist].append(clue)
    for twist, clues in planted.items():
        if len(clues) < 2:
            bad.append(f'twist {twist}: {len(clues)} clue(s) before it, and it needs 2')
            continue
        if len(clues) < 3:
            notes.append(f'twist {twist}: 2 clues before it. We use 3')
        if len({clean(c.get('channel')).casefold() for c in clues}) < 2:
            notes.append(f'twist {twist}: all its clues use one channel')
        if not any(clean(c.get('path')).casefold() in ('yes', 'y', 'true', 'sí', 'si') for c in clues):
            notes.append(f'twist {twist}: no clue is on the path that everybody walks')

    # ponytail: one order of scenes. If the player chooses the order, check one file for each route.
    knows = {(who.casefold(), clean(f.get('id')).casefold()): [(-1, True)] for f in story['facts'] for who in names(f.get('known by'))}
    uses = []
    for n, scene in enumerate(story['scenes']):
        for column in ('learns', 'uses', 'forgets'):
            for pair in names(scene.get(column)):
                who, colon, fact = (p.strip() for p in pair.partition(':'))
                if not (who and colon and fact):
                    bad.append(f'scene {clean(scene.get("id"))}: "{pair}" in {column} should be NAME: fact')
                elif fact.casefold() not in ids['facts']:
                    bad.append(f'scene {clean(scene.get("id"))}: the fact "{fact}" does not exist')
                elif column != 'uses':  # what is forgotten can still be used in that scene
                    knows.setdefault((who.casefold(), fact.casefold()), []).append((n, True) if column == 'learns' else (n + .5, False))
                else:
                    uses.append((n, who, fact))
    for n, who, fact in uses:
        history, here = knows.get((who.casefold(), fact.casefold()), []), clean(story['scenes'][n].get('id'))
        before, later = [e for e in history if e[0] <= n], [at for at, known in history if known and at > n]
        if before and not before[-1][1]:
            bad.append(f'scene {here}: {who} uses {fact} after forgetting it in {clean(story["scenes"][int(before[-1][0])].get("id"))}')
        elif not before and later:
            bad.append(f'scene {here}: {who} uses {fact}, but learns it later, in {clean(story["scenes"][later[0]].get("id"))}')
        elif not before:
            bad.append(f'scene {here}: {who} uses {fact} and never learns it')
    if not uses:
        notes.append('nothing in "uses": who knows what was not checked')
    return bad, notes


def boxes(text):
    """-> the lines of dialogue and the choices (* text) over 80 characters: (line, who, length)"""
    said = ((n, SPEECH.match(row) or CHOICE.match(row)) for n, row in enumerate(text.splitlines(), 1))
    return [(n, m[1], len(m[2].strip())) for n, m in said if m and len(m[2].strip()) > 80]


GOOD = '''
# A story
## Scenes
| id | who | wants | obstacle | learns | uses |
|---|---|---|---|---|---|
| s1 | ANA | the key | LUIS has it | - | LUIS: f1 |
| s2 | ANA | to sleep | a noise \\| a light | ANA: f1 | - |
| s3 | LUIS | to leave | the door | - | ANA: f1, LUIS: f1 |
## Twist candidates
| this | table | is | not | read |
|---|---|---|---|---|
| x |
## Twists
| id | scene |
|---|---|
| t1 | s3 |
## Clues
| id | twist | scene | innocent reason | channel | path | payoff |
|---|---|---|---|---|---|---|
| c1 | t1 | s1 | a joke | talk | yes | s3 |
| c2 | t1 | s2 | a habit | image | no | s3 |
| c3 | t1 | s2 | the tutorial | play | no | s3 |
| c4 | - | s1 | he is tidy | object | no | s2 |
## Facts
| id | fact | known by |
|---|---|---|
| f1 | who has the key | LUIS |
```
## Scenes
| ignored |
```
'''


def selftest():
    def run(text):
        story, problems = read_markdown(text)
        bad, notes = check(story)
        return problems + bad, notes
    assert run(GOOD) == ([], []), run(GOOD)
    assert read_markdown(GOOD)[0]['scenes'][1]['obstacle'] == 'a noise | a light'
    assert run(GOOD.replace('| s2 | ANA', '\n| s2 | ANA').replace('| c3 |', '\n| ID | twist | scene | innocent reason | channel | path | payoff |\n|---|---|---|---|---|---|---|\n| c3 |')) == ([], [])
    broken = {  # change in the good story -> what it must say
        ('| c1 | t1 | s1 | a joke | talk | yes | s3 |\n| c2 | t1 | s2 |', '| c2 | t1 | s3 |'): 'it needs 2',
        ('| c4 | - | s1 | he is tidy | object | no | s2 |', '| c4 | - | s1 | he is tidy | object | no | - |'): 'clue c4: "payoff" is empty',
        ('object | no | s2', 'object | no | s1'): 'which is not after',
        ('object | no | s2', 'object | no | s9'): '"s9" does not exist',
        ('| c4 | - |', '| c4 | t7 |'): 'the twist "t7" does not exist',
        ('| the key |', '| ? |'): 'scene s1: "wants" is empty',
        ('| the door |', '| [what stops them] |'): 'scene s3: "obstacle" is empty',
        ('| s1 | ANA |', '| s1 | |'): 'scene s1: "who" is empty',
        ('| - | LUIS: f1 |', '| - | ANA: f1 |'): 'but learns it later, in s2',
        ('| ANA: f1 | - |', '| - | - |'): 'ANA uses f1 and never learns it',
        ('LUIS: f1 |\n| s2', 'LUIS: f8 |\n| s2'): 'the fact "f8" does not exist',
        ('LUIS: f1 |\n| s2', 'f1 |\n| s2'): 'should be NAME: fact',
        ('| s2 | ANA |', '| s1 | ANA |'): 'is used twice',
        ('| t1 | s3 |\n## Clues', '| t1 | s3 | more |\n## Clues'): '3 cells under 2 columns',
        ('## Scenes\n| id', '## The scenes\n| id'): 'no scenes found',
    }
    for (old, new), says in broken.items():
        assert GOOD.count(old) == 1, old
        found = run(GOOD.replace(old, new))[0]
        assert any(says in line for line in found), (says, found)
    assert run(GOOD.replace('| c3 | t1 |', '| c3 | - |').replace('| yes |', '| no |'))[1] == ['twist t1: 2 clues before it. We use 3', 'twist t1: no clue is on the path that everybody walks']
    assert run(GOOD.replace('## Scenes\n| id', '## 1. Scenes:\n| id')) == ([], [])
    assert any('no column "uses"' in line for line in run(GOOD.replace('| learns | uses |', '| learns | usa |'))[1])
    assert any('no clues found' in line for line in run(GOOD.replace('## Clues', '## The clues'))[1])
    forgets = GOOD.replace('| learns | uses |\n|---|---|---|---|---|---|', '| learns | uses | forgets |\n|---|---|---|---|---|---|---|').replace(
        '| - | LUIS: f1 |', '| - | LUIS: f1 | LUIS: f1 |').replace('| ANA: f1 | - |', '| ANA: f1 | - | - |').replace('ANA: f1, LUIS: f1 |', 'ANA: f1, LUIS: f1 | - |')
    assert run(forgets)[0] == ['scene s3: LUIS uses f1 after forgetting it in s1'], run(forgets)
    assert run(forgets.replace('| ANA: f1 | - | - |', '| ANA: f1, LUIS: f1 | - | - |')) == ([], [])
    assert boxes('ANA: ' + 'a' * 80 + '\n[Plan: ' + 'a' * 90 + ']\nLUIS: ' + 'a' * 81 + '\n* ' + 'a' * 90) == [(3, 'LUIS', 81), (4, '*', 90)]
    again = json.loads(json.dumps(read_markdown(GOOD)[0]))
    again['scenes'][2]['uses'] = ['ANA: f1', 'LUIS: f1']
    assert check(again) == ([], [])
    print('ok')


if __name__ == '__main__':
    files = sys.argv[1:]
    if files == ['--selftest']:
        selftest()
    elif files[:1] == ['--boxes'] and len(files) > 1:
        try:
            found = [(f, *box) for f in files[1:] for box in boxes(pathlib.Path(f).read_text(encoding='utf-8'))]
        except (OSError, ValueError) as error:
            raise SystemExit(f'cannot read: {error}')
        for file, n, who, size in found:
            print(f'{"FAIL" if size > 104 else "note"}: {file}, line {n}: {who} has {size} characters')
        print(f'{len(found)} boxes over 80')
        sys.exit(any(size > 104 for *_, size in found))
    elif not files or files[0].startswith('-'):
        raise SystemExit(__doc__)
    else:
        story, bad = {k: [] for k in NEEDS}, []
        for file in files:
            try:
                part, problems = read(file)
            except (OSError, ValueError) as error:
                raise SystemExit(f'cannot read {file}: {error}')
            story = {k: story[k] + part[k] for k in NEEDS}
            bad += [f'{file}, {p}' for p in problems]
        more, notes = check(story)
        for line in bad + more:
            print('FAIL:', line)
        for line in notes:
            print('note:', line)
        print(', '.join(f'{len(story[k])} {k}' for k in NEEDS), '->', f'{len(bad + more)} to fix' if bad or more else 'ok')
        sys.exit(bool(bad or more))
