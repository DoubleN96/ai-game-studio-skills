#!/usr/bin/env python3
"""Who is talking? A blind test for dialogue. Python 3, nothing to install.

  python3 blind_test.py prepare script.txt [more.txt] out/ [--samples 10] [--blind 15] [--who ANA,LUIS] [--seed 1]
  python3 blind_test.py score out/key.json answers.json [more.json]
  python3 blind_test.py test

The script has one line for each speech, NAME: what they say. Lines with [camera], --- scene and * option are skipped.
'prepare' writes out/readers/samples.md and out/readers/blind.md for the readers, and out/key.json, which they must not see.
Answers are [{"n": 1, "who": "ANA"}, ...]. A file may hold several readers, like the result of dialogue_judge.js."""
import argparse, collections, json, pathlib, random, re, tempfile

SPEECH = re.compile(r'^\s*([^\W\d_][^:\[\]*]{0,30}?)\s*:\s+(\S.*)$')


def speeches(text, shortest=3):
    """who -> their different lines. A line that two people say, or with fewer than three words, proves nothing."""
    said = {}
    for row in text.splitlines():
        m = SPEECH.match(row)
        if m and len(m[2].split()) >= shortest:
            said.setdefault(m[2].strip(), set()).add(m[1])
    cast = collections.defaultdict(list)
    for line, who in said.items():
        if len(who) == 1:
            cast[who.pop()].append(line)
    return cast


def prepare(text, samples, blind, only=None, seed=1):
    cast = speeches(text)
    if only and (unknown := set(only) - set(cast)):
        raise SystemExit(f'not in the script: {", ".join(sorted(unknown))}')
    few = {w: len(l) for w, l in cast.items() if (not only or w in only) and len(l) < samples + blind}
    cast = {w: l for w, l in sorted(cast.items()) if (not only or w in only) and w not in few}
    if len(cast) < 2:
        raise SystemExit(f'two characters with {samples + blind} lines are needed. Too few lines: {few}')
    rnd = random.Random(seed)
    picked = {w: rnd.sample(l, samples + blind) for w, l in cast.items()}
    hidden = [(w, line) for w, l in picked.items() for line in l[samples:]]
    rnd.shuffle(hidden)
    known = '\n'.join(f'## {w}\n' + ''.join(f'- {line}\n' for line in l[:samples]) for w, l in picked.items())
    return known, ''.join(f'{n}. {line}\n' for n, (_, line) in enumerate(hidden, 1)), {str(n): w for n, (w, _) in enumerate(hidden, 1)}, few


def readers(node):
    """every list of {n, who} in the JSON is one reader"""
    if isinstance(node, list) and node and all(isinstance(a, dict) and {'n', 'who'} <= a.keys() for a in node):
        yield {str(a['n']): str(a['who']).strip().casefold() for a in node}
    else:
        for child in node.values() if isinstance(node, dict) else node if isinstance(node, list) else []:
            yield from readers(child)


def score(key, answers):
    """an answer that is missing counts as wrong"""
    right = [sum(a.get(n) == w.casefold() for n, w in key.items()) for a in answers]
    names = sorted(set(key.values()))
    each = {w: sum(a.get(n) == w.casefold() for a in answers for n in key if key[n] == w) / len(answers) / sum(v == w for v in key.values()) for w in names}
    mixed = collections.Counter((w, a.get(n, '(no answer)')) for a in answers for n, w in key.items() if a.get(n) != w.casefold())
    return right, each, mixed, 1 / len(names)


def report(key, answers):
    right, each, mixed, chance = score(key, answers)
    print(f'right: {", ".join(map(str, right))} of {len(key)} -> {sum(right) / len(right) / len(key):.0%} (by chance {chance:.1%})')
    for who, part in sorted(each.items(), key=lambda x: -x[1]):
        print(f'  {who}: {part:.0%}')
    for (who, said), times in mixed.most_common(5):
        print(f'  {who} taken for {said}: {times}')


def test():
    words = {'ANA': 'rope', 'LUIS': 'bread', 'EVA': 'clock'}
    text = '--- scene\n[camera: slow, very slow pan]\n* Option: yes, let us go\n' + ''.join(f'{w}: The {t} number {i} is mine.\n' for i in range(9) for w, t in words.items())
    text += 'ANA: We both say this.\nLUIS: We both say this.\nANA: Too short.\nPEP: Only one line here.\n'
    known, blind, key, few = prepare(text, 4, 5)
    assert few == {'PEP': 1} and len(key) == 15 and collections.Counter(key.values()) == dict.fromkeys(words, 5)
    assert not any(w in blind for w in words) and 'both say' not in known + blind and 'pan]' not in known + blind
    assert not {l[2:] for l in known.splitlines() if l[:2] == '- '} & {l.split('. ', 1)[1] for l in blind.splitlines()}
    assert prepare(text, 4, 5)[2] == key and prepare(text, 4, 5, seed=2)[1] != blind
    perfect = [{'n': int(n), 'who': w.lower()} for n, w in key.items()]
    lazy = [{'n': int(n), 'who': 'ANA'} for n in key]
    found = list(readers({'blind': [{'answers': perfect}, {'answers': lazy}], 'reports': [{'score': 7}]}))
    right, each, mixed, chance = score(key, found)
    assert right == [15, 5] and each['ANA'] == 1 and each['EVA'] == .5 and mixed['EVA', 'ana'] == 5 and chance == 1 / 3
    assert score(key, [{}])[0] == [0]
    with tempfile.TemporaryDirectory() as d:
        write(pathlib.Path(d), known, blind, key)
        assert {p.name for p in pathlib.Path(d, 'readers').iterdir()} == {'samples.md', 'blind.md'}
    print('ok')


def write(out, known, blind, key):
    (out / 'readers').mkdir(parents=True, exist_ok=True)
    (out / 'readers/samples.md').write_text(known, encoding='utf-8')
    (out / 'readers/blind.md').write_text(blind, encoding='utf-8')
    (out / 'key.json').write_text(json.dumps(key, ensure_ascii=False), encoding='utf-8')


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('do', choices=['prepare', 'score', 'test'])
    p.add_argument('files', nargs='*', type=pathlib.Path)
    p.add_argument('--samples', type=int, default=10)
    p.add_argument('--blind', type=int, default=15)
    p.add_argument('--who', type=lambda s: [w.strip() for w in s.split(',')])
    p.add_argument('--seed', type=int, default=1)
    o = p.parse_intermixed_args()
    if o.do == 'test':
        test()
    elif len(o.files) < 2 or min(o.samples, o.blind) < 1:
        p.error('give the files, and at least 1 in --samples and --blind')
    elif o.do == 'prepare':
        *scripts, out = o.files
        known, blind, key, few = prepare('\n'.join(f.read_text(encoding='utf-8') for f in scripts), o.samples, o.blind, o.who, o.seed)
        write(out, known, blind, key)
        print(f'{len(set(key.values()))} characters, {len(key)} blind lines -> {out}/readers')
        if few:
            print('left out, too few lines:', ', '.join(f'{w} ({n})' for w, n in few.items()))
    else:
        key, *files = [json.loads(f.read_text(encoding='utf-8')) for f in o.files]
        answers = [a for f in files for a in readers(f)]
        report(key, answers) if answers else p.error('no answers found')
