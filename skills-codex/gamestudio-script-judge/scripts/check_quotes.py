#!/usr/bin/env python3
"""Check that the quotes in a verdict are really in the script.

  python3 check_quotes.py verdict.json ch1.txt ch2.txt plan.md
  python3 check_quotes.py test

It looks at every "quote", "quote_for" and "quote_against" in the JSON, at any depth. Spaces, line breaks and the
style of quotes, dashes and dots do not matter. The words do. It ends with 1 if a quote is missing."""
import json, pathlib, re, sys

KEYS = {'quote', 'quote_for', 'quote_against'}
SAME = str.maketrans({'“': '"', '”': '"', '«': '"', '»': '"', '‘': "'", '’': "'", '–': '-', '—': '-', '…': '...', '\u00a0': ' '})


def plain(text):
    return re.sub(r'\s+', ' ', text.translate(SAME)).strip()


def quotes(node):
    if isinstance(node, dict):
        for key, value in node.items():
            if key in KEYS and isinstance(value, str):
                yield value
            else:
                yield from quotes(value)
    elif isinstance(node, list):
        for value in node:
            yield from quotes(value)


def missing(verdict, texts):
    texts = [plain(t) for t in texts]
    return [q for q in quotes(verdict) if not (p := plain(q).strip('"\' ')) or not any(p in t for t in texts)]


def test():
    script = 'ANA: “Leave the ladder…\n  where it is.”\nLUIS: No.'
    good = {'a': [{'quote_for': 'Leave the ladder... where it is.'}, {'quote': '"No."'}]}
    assert missing(good, [script]) == []
    assert missing({'quote': 'Leave the ladder there.'}, [script]) == ['Leave the ladder there.']
    assert missing({'quote': ' '}, [script]) == [' ']
    print('ok')


if __name__ == '__main__':
    if sys.argv[1:] == ['test']:
        test()
    elif len(sys.argv) < 3:
        raise SystemExit(__doc__)
    else:
        verdict, *texts = [pathlib.Path(f).read_text(encoding='utf-8') for f in sys.argv[1:]]
        verdict = json.loads(verdict)
        bad, total = missing(verdict, texts), len(list(quotes(verdict)))
        for q in bad:
            print('NOT FOUND:', q)
        print(f'{total - len(bad)} of {total} quotes found')
        sys.exit(bool(bad) or not total)
