#!/usr/bin/env python3
"""Builds the website of this repository. Python 3 and nothing else.

    python3 docs/build.py            writes docs/*.html, docs/en/*.html, docs/404.html and docs/sitemap.xml
    python3 docs/build.py --check    fails if the published pages are older than the sources

What it reads:
  docs/es/*.md and docs/en/*.md      references, mechanics, tools and the Spanish catalogue
  docs/web/es/*.html, docs/web/en/   the text of the other pages, with {{names}} filled in here
  claude-code/                       skills, agents, genres, phases, gates and judges
A path that no longer exists, a skill without a Spanish line or a judge that changed stops the build or prints a warning.
"""
import datetime
import html
import json
import os
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
DOCS = Path(__file__).resolve().parent
ROOT = DOCS.parent
CC = ROOT / 'claude-code'
sys.path.insert(0, str(DOCS / 'web'))
import figures as fig  # noqa: E402

REPO = 'https://github.com/DoubleN96/ai-game-studio-skills'
SITE = 'https://doublen96.github.io/ai-game-studio-skills/'
esc = html.escape
warnings = []

# id: (Spanish file, English file, Spanish name, English name, paper colour)
PAGES = {
    'home': ('index', 'index', 'Portada', 'Cover', 'p'),
    'refs': ('referencias', 'references', 'Referencias', 'References', 'y'),
    'mech': ('mecanicas', 'mechanics', 'Mecánicas', 'Mechanics', 'p'),
    'art': ('arte', 'art', 'Arte', 'Art', 'k'),
    'story': ('guion', 'story', 'Guion', 'Story', 'y'),
    'flow': ('flujo', 'flow', 'Flujo', 'Flow', 'p'),
    'cat': ('catalogo', 'catalogue', 'Skills y agentes', 'Skills and agents', 'k'),
    'tools': ('herramientas', 'tools', 'Herramientas', 'Tools', 'y'),
    'credits': ('creditos', 'credits', 'Créditos', 'Credits', 'k'),
}
ORDER = list(PAGES)
HEAD = {
    'es': {
        'home': ('AI Game Studio Skills: el manual', 'Un estudio de videojuegos hecho de agentes de IA, gratis y abierto. Mecánicas para jugar, referencias, arte, guion y todas las piezas del repositorio.'),
        'refs': ('Referencias para estudiar juegos', 'Cuarenta juegos, películas y músicas: qué mirar en cada uno, qué lección se saca y su tráiler oficial.'),
        'mech': ('Doce mecánicas que se juegan aquí', 'Parada, coyote time, doble salto, golpes al compás, riesgo, curva de dificultad y más. Con y sin, y con los valores a mano.'),
        'art': ('Cómo se dirige el arte de un JRPG', 'De la silueta a la pantalla que se lee en el móvil: paleta, luz, planos, sprites, efectos y cinco jueces.'),
        'story': ('Cómo se escribe un guion con giros', 'Nueve fases, cinco jueces y una prueba ciega para saber si cada personaje habla con su propia voz.'),
        'flow': ('De la idea a publicar', 'Las fases del repositorio, qué se hace en cada una y qué puerta hay que pasar para seguir.'),
        'cat': ('Todas las skills, agentes y géneros', 'Buscador con cada pieza del repositorio y el enlace directo a su fichero en GitHub.'),
        'tools': ('Herramientas, precios y licencias', 'Motores, arte, audio y pruebas para hacer un juego, con su precio, su licencia y una alternativa gratis.'),
        'credits': ('Créditos y licencias', 'Quién hizo cada parte, qué puedes reutilizar y qué no.'),
    },
    'en': {
        'home': ('AI Game Studio Skills: the manual', 'A game studio made of AI agents, free and open. Mechanics to play, references, art, story and every piece of the repository.'),
        'refs': ('References to study games', 'Forty games, films and scores: what to look at in each one, the lesson to take, and its official trailer.'),
        'mech': ('Twelve mechanics you can play here', 'Parry, coyote time, double jump, hits on the beat, risk, difficulty curve and more. With and without, with the values at hand.'),
        'art': ('How to direct the art of a JRPG', 'From the shape to a screen that reads on a phone: palette, light, planes, sprites, effects and five judges.'),
        'story': ('How to write a story with twists', 'Nine phases, five judges and a blind test to know if each character speaks with their own voice.'),
        'flow': ('From the idea to the release', 'The phases of the repository, what happens in each one and the gate you pass to go on.'),
        'cat': ('Every skill, agent and genre', 'Search every piece of the repository, with a direct link to its file on GitHub.'),
        'tools': ('Tools, prices and licences', 'Engines, art, audio and testing to make a game, with price, licence and a free alternative.'),
        'credits': ('Credits and licences', 'Who made each part, what you can reuse and what you cannot.'),
    },
}
UI = {
    'es': dict(skip='Saltar al contenido', menu='Índice', repo='Repositorio', other='English', foot='Un producto de <a href="https://stratomai.com">Stratoma AI</a>',
               prev='Anterior', next='Siguiente', manual='Manual', trailer='Ver el tráiler', yt='Abrir en YouTube', load='Al pulsar se carga YouTube, que puede guardar datos tuyos.',
               file='Ver el fichero', all='Todo', skill='Skill', agent='Agente', genre='Género', rules='reglas, con su porqué y cuándo romperlas', codex='Codex',
               copy='Copiar', required='Imprescindible', optional='Si hace falta', gate='Puerta', updated='Última actualización'),
    'en': dict(skip='Skip to content', menu='Contents', repo='Repository', other='Español', foot='A product by <a href="https://stratomai.com">Stratoma AI</a>',
               prev='Previous', next='Next', manual='Manual', trailer='Watch the trailer', yt='Open on YouTube', load='Pressing loads YouTube, which may store data about you.',
               file='See the file', all='All', skill='Skill', agent='Agent', genre='Genre', rules='rules, each with its reason and when to break it', codex='Codex',
               copy='Copy', required='Needed', optional='If it helps', gate='Gate', updated='Last updated'),
}


# ---------- small helpers ----------
def gh(path):
    """Link to a file of the repository. It must exist."""
    p = ROOT / path
    if not p.exists():
        raise SystemExit(f'build.py: {path} is linked from the web and does not exist')
    return f'{REPO}/{"tree" if p.is_dir() else "blob"}/main/{path.rstrip("/")}'


def url(page, lang, frm=None):
    """Relative link between pages."""
    name = PAGES[page][0 if lang == 'es' else 1]
    target = ('' if lang == 'es' else 'en/') + ('' if name == 'index' else name + '.html')
    if frm is None:
        return SITE + target
    up = '' if frm == 'es' else '../'
    return (up + target) or './'


def inline(s, base):
    """Markdown inside one line. Relative links go to GitHub."""
    s = esc(s, quote=False)

    def link(m):
        text, href = m.groups()
        if not href.startswith('http'):
            path, _, frag = href.partition('#')
            href = gh(os.path.relpath((base / path).resolve(), ROOT)) + (f'#{frag}' if frag else '')
        return f'<a href="{esc(href)}">{text}</a>'
    s = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', link, s)
    s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s)
    return re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', s)


def front(path):
    """name and description of a skill or an agent."""
    head = path.read_text(encoding='utf-8').split('---')[1]
    d = re.search(r'^description:\s*(.*)$', head, re.M).group(1).strip().strip('"')
    return d


def first(s, limit=170):
    s = re.split(r'(?<=[.!?])\s', s)[0]
    return s if len(s) <= limit else s[:limit].rsplit(' ', 1)[0].rstrip(',;:') + '…'


# ---------- what the repository contains ----------
def read_repo():
    es = dict(re.findall(r'^- `([^`]+)`: (.+)$', (DOCS / 'es/catalogo.md').read_text(encoding='utf-8'), re.M))
    group, now = {}, ''
    for line in (CC / 'docs/skills-reference.md').read_text(encoding='utf-8').split('\n'):
        now = line[3:].strip() if line.startswith('## ') else now
        for name in re.findall(r'^\| `/([a-z0-9-]+)`', line):
            group.setdefault(name, now)
    items = []
    for p in sorted(CC.glob('skills/*/SKILL.md')):
        n = p.parent.name
        items.append(dict(kind='skill', name=n, en=first(front(p)), path=f'claude-code/skills/{n}/SKILL.md', group=group.get(n, 'Other names'),
                          codex=(ROOT / f'skills-codex/gamestudio-{n}').is_dir()))
    for p in sorted(CC.glob('agents/*.md')):
        items.append(dict(kind='agent', name=p.stem, en=first(front(p)), path=f'claude-code/agents/{p.name}'))
    for p in sorted(CC.glob('genres/chipsets/*.md')):
        rules = len(re.findall(r'^- \*\*[a-z0-9-]+\*\*:', p.read_text(encoding='utf-8'), re.M))
        items.append(dict(kind='genre', name=p.stem, en=p.stem.replace('-', ' ').capitalize(), path=f'claude-code/genres/chipsets/{p.name}', rules=rules))
    for i in items:
        i['es'] = es.pop(i['name'], None)
        if not i['es']:
            warnings.append(f"no Spanish line for {i['kind']} {i['name']} in docs/es/catalogo.md")
            i['es'] = i['en']
    if es:
        warnings.append('docs/es/catalogo.md has lines for things that do not exist: ' + ', '.join(es))
    phases, cur = [], None
    for line in (CC / 'docs/workflow-catalog.yaml').read_text(encoding='utf-8').split('\n'):
        if m := re.match(r'^  ([a-z-]+):\s*$', line):
            cur = dict(id=m.group(1), steps=[])
            phases.append(cur)
        elif cur and re.match(r'^      - id: ', line):
            cur['steps'].append(dict(id=line.split(': ')[1].strip()))
        elif cur and cur['steps'] and (m := re.match(r'^        (command|required): (.+)$', line)):
            cur['steps'][-1][m.group(1)] = m.group(2).strip().strip('"')
    gates = re.findall(r'^\| ([A-Z]{2})-[A-Z-]+ \|', (CC / 'docs/director-gates.md').read_text(encoding='utf-8'), re.M)
    return items, phases, gates


def judges(path, want):
    """The web explains the judges by hand: stop if the skill has others."""
    got = re.findall(r"\['(\w+)', '[^']*', `", (CC / path).read_text(encoding='utf-8'))
    if got != want:
        raise SystemExit(f'build.py: the judges of {path} are now {got}. Update docs/web/')


# ---------- pages made from Markdown ----------
def split(md, mark):
    parts = re.split(rf'^{mark} (.+)$', md, flags=re.M)
    return parts[0], list(zip(parts[1::2], parts[2::2]))


def bullets(s):
    return re.findall(r'^- \*\*(.+?):\*\* (.+)$', s, re.M)


def slug(s):
    s = s.lower().translate(str.maketrans('áéíóúüñ', 'aeiouun'))
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')


def intro_of(md):
    """Paragraphs and bullets before the first section, without the title and the language line."""
    out = []
    for b in re.split(r'\n\s*\n', md.strip()):
        if not b.startswith(('#', '[')):
            out.append(b)
    return out


def refs_page(lang):
    f = DOCS / lang / ('referencias.md' if lang == 'es' else 'references.md')
    intro, groups = split(f.read_text(encoding='utf-8'), '##')
    u, out, nav = UI[lang], [], []
    n = 0
    for title, body in groups:
        gid = slug(title)
        cards = []
        for name, text in split(body, '###')[1]:
            n += 1
            b = bullets(text)
            links = [x for x in text.split('\n') if x.startswith('- [')][0][2:]
            vid = re.search(r'watch\?v=([\w-]+)', links).group(1)
            links = ' · '.join(x for x in links.split(' · ') if 'youtube.com' not in x)
            channel = re.search(r'\[[^\]]*?, ([^\]]+)\]\(https://www\.youtube', text).group(1)
            why, look, lesson = b
            cards.append(f'''<article class="ref" id="{slug(name)}">
<div class="ref-pic">{fig.svg(re.search(r"fig: (.+?) -->", text).group(1))}
<button type="button" class="play" data-video="{vid}" data-title="{esc(name)}" aria-label="{u['trailer']}: {esc(name)}"><i aria-hidden="true"></i>{u['trailer']}</button></div>
<h3>{esc(name)}</h3>
<p>{inline(why[1], f.parent)}</p>
<p class="look"><b>{look[0]}</b>{inline(look[1], f.parent)}</p>
<p class="lesson"><b>{lesson[0]}</b>{inline(lesson[1], f.parent)}</p>
<p class="links">{inline(links, f.parent)} · <a href="https://www.youtube.com/watch?v={vid}">{u['yt']}<span class="vh">: {esc(name)}, {esc(channel)}</span></a></p>
</article>''')
        nav.append(f'<a href="#{gid}">{esc(title)} <span>{len(cards)}</span></a>')
        out.append(f'<section class="shelf" id="{gid}" aria-labelledby="{gid}-h"><h2 id="{gid}-h">{esc(title)}</h2><div class="refs">{"".join(cards)}</div></section>')
    paras = intro_of(intro)
    notes = ''.join(f'<li>{inline(x[2:], f.parent)}</li>' for p in paras for x in p.split('\n') if x.startswith('- '))
    lead = next(p for p in paras if not p.startswith('- '))
    return lead, f'<nav class="chips" aria-label="{PAGES["refs"][2 if lang == "es" else 3]}">{"".join(nav)}</nav>{"".join(out)}<aside class="note"><ul>{notes}<li>{u["load"]}</li></ul></aside>', n


def mech_page(lang):
    f = DOCS / lang / ('mecanicas.md' if lang == 'es' else 'mechanics.md')
    intro, items = split(f.read_text(encoding='utf-8'), '##')
    paras, out, nav = intro_of(intro), [], []
    known = set(re.findall(r'^  DEMOS\.(\w+) =', (DOCS / 'assets/demos.js').read_text(encoding='utf-8'), re.M))
    for i, (title, body) in enumerate(items, 1):
        demo = re.search(r'demo: (\w+)', body).group(1)
        if demo not in known:
            raise SystemExit(f'build.py: there is no demo called {demo} in docs/assets/demos.js')
        text = re.sub(r'<!--.*?-->', '', body).strip().split('\n\n')[0]
        rows = bullets(body)
        dl = ''.join(f'<div class="fact f{k}"><dt>{a}</dt><dd>{inline(b, f.parent)}</dd></div>' for k, (a, b) in enumerate(rows))
        nav.append(f'<li><a href="#{demo}"><b>{i}</b>{esc(title)}</a></li>')
        out.append(f'''<section class="mech" id="{demo}" aria-labelledby="{demo}-h"><div class="mech-head"><span class="big" aria-hidden="true">{i}</span><div><h2 id="{demo}-h">{esc(title)}</h2><p>{inline(text, f.parent)}</p></div></div>
<div class="mech-body"><div class="demo" data-demo="{demo}" data-title="{esc(title)}"><noscript><p>{"Esta demostración necesita JavaScript." if lang == "es" else "This demo needs JavaScript."}</p></noscript></div><dl class="facts">{dl}</dl></div></section>''')
    lead, note = paras[0], paras[1]
    return lead, f'<ol class="mech-nav">{"".join(nav)}</ol><p class="keys">{{{{keys}}}}</p>{"".join(out)}<aside class="note"><p>{inline(note, f.parent)}</p></aside>', len(items)


def tools_page(lang):
    f = DOCS / lang / ('herramientas.md' if lang == 'es' else 'tools.md')
    intro, groups = split(f.read_text(encoding='utf-8'), '##')
    paras, out = intro_of(intro), []
    for title, body in groups:
        rows = [[c.strip() for c in r.strip('|').split('|')] for r in body.split('\n') if r.startswith('|')]
        head, rows = rows[0], rows[2:]
        tags = ''.join(f'''<li class="tag"><h3>{inline(r[0], f.parent)}</h3><p>{inline(r[1], f.parent)}</p><p class="price{' free' if r[2] in ('Gratis', 'Free') else ''}">{inline(r[2], f.parent)}</p>
<dl><dt>{head[3]}</dt><dd>{inline(r[3], f.parent)}</dd>{'' if r[4] in ('Ya lo es', 'This one is free') else f"<dt>{head[4]}</dt><dd>{inline(r[4], f.parent)}</dd>"}</dl></li>''' for r in rows)
        out.append(f'<section class="shop"><h2>{esc(title)}</h2><ul>{tags}</ul></section>')
    last = re.split(r'\n\s*\n', groups[-1][1].strip())[-1]
    return paras[0], f'<p class="note-top">{inline(paras[1], f.parent)}</p>{"".join(out)}<aside class="note"><p>{inline(last, f.parent)}</p></aside>', 0


GROUPS_ES = {'Onboarding & Navigation': 'Empezar', 'Game Design': 'Diseño', 'Art & Assets': 'Arte', 'Story & Dialogue': 'Historia', 'Voices & Music': 'Voz y música', '2D & 3D Production': 'Producción 2D y 3D',
             'UX & Interface Design': 'Pantallas', 'Architecture': 'Arquitectura', 'Stories & Sprints': 'Tareas', 'Reviews & Analysis': 'Revisiones', 'QA & Testing': 'Pruebas', 'Production': 'Producción',
             'Release': 'Publicar', 'Creative & Content': 'Prototipos y contenido', 'Team Orchestration': 'Equipos', 'Other names': 'Nombres antiguos',
             'Game Feel & Sound': 'Sensación y sonido', 'Blender': 'Blender', 'Godot Guides': 'Guías de Godot', 'Roblox Guides': 'Guías de Roblox', 'Three.js Scenery': 'Escenario en Three.js', 'Trailer & Steam': 'Tráiler y Steam', 'Pixel Art Tools': 'Píxel'}


def cat_page(lang, items):
    u, out = UI[lang], []
    for kind in ('skill', 'agent', 'genre'):
        for i in (x for x in items if x['kind'] == kind):
            title = i['es'] if kind == 'genre' and lang == 'es' else i['en'] if kind == 'genre' else ('/' if kind == 'skill' else '') + i['name']
            text = f"{i['rules']} {u['rules']}" if kind == 'genre' else i[lang]
            g = i.get('group', '')
            g = GROUPS_ES.get(g, g) if lang == 'es' else g
            extra = (f'<span class="grp">{esc(g)}</span>' if g else '') + (f'<span class="grp cx">{u["codex"]}</span>' if i.get('codex') else '')
            words = esc(f"{i['name']} {i['es']} {i['en']} {g}".lower())
            out.append(f'<li class="it {kind}" data-k="{kind}" data-s="{words}"><a href="{gh(i["path"])}"><b>{esc(title)}</b></a><p>{esc(text)}</p><p class="meta"><span class="knd">{u[kind]}</span>{extra}</p></li>')
    return ''.join(out)


PHASE = {'concept': ('Idea', 'Idea', 'Eliges el juego y su tamaño.', 'You choose the game and its size.'),
         'systems-design': ('Reglas', 'Rules', 'Cada sistema, escrito antes de programarlo.', 'Each system, written before it is coded.'),
         'technical-setup': ('Cimientos', 'Foundations', 'Las decisiones técnicas y las primeras pruebas.', 'The technical decisions and the first tests.'),
         'pre-production': ('Prueba', 'Trial', 'Un trozo pequeño que se juega entero.', 'A small piece you can play from start to end.'),
         'production': ('Construir', 'Build', 'Tarea a tarea, y cada una se cierra comprobada.', 'Task by task, and each one is checked before it closes.'),
         'polish': ('Pulir', 'Polish', 'Medir, equilibrar y ver jugar a otros.', 'Measure, balance and watch others play.'),
         'release': ('Publicar', 'Release', 'El último repaso, y a la calle.', 'The last look, and out it goes.')}


def step(s, lang):
    c = s.get('command', '').strip('/')
    if not c:
        return ''
    return f'<li><a href="{gh(f"claude-code/skills/{c}/SKILL.md")}">/{c}</a></li>'


def flow_parts(lang, phases, gates):
    u, li = UI[lang], 0 if lang == 'es' else 1
    levels, seen = [], [p for p in phases if p['id'] != 'minimal']
    if [p['id'] for p in seen] != list(PHASE):
        raise SystemExit(f"build.py: the phases are now {[p['id'] for p in seen]}. Update PHASE")
    for n, p in enumerate(seen, 1):
        need = {s.get('command') for s in p['steps'] if s.get('required') == 'true'}

        def uniq(req, need=need):
            done, o = set(), []
            for s in p['steps']:
                if (s.get('required') == 'true') == req and s.get('command') not in done and (req or s.get('command') not in need):
                    done.add(s.get('command'))
                    o.append(step(s, lang))
            return ''.join(o)
        name, text = PHASE[p['id']][li], PHASE[p['id']][2 + li]
        opt = uniq(False)
        gate = f'<p class="gate"><a href="{gh("claude-code/skills/gate-check/SKILL.md")}">/gate-check</a></p>' if n < len(seen) else ''
        levels.append(f'<li class="level"><div class="node" aria-hidden="true">{n}</div><div class="lv"><h3>{name}</h3><p>{text}</p><h4>{u["required"]}</h4><ul class="cmds">{uniq(True)}</ul>'
                      + (f'<h4>{u["optional"]}</h4><ul class="cmds opt">{opt}</ul>' if opt else '') + f'</div>{gate}</li>')
    who = {'CD': ('creative-director', 'Dirección creativa', 'Creative direction'), 'TD': ('technical-director', 'Dirección técnica', 'Technical direction'), 'PR': ('producer', 'Producción', 'Production'),
           'AD': ('art-director', 'Dirección de arte', 'Art direction'), 'LP': ('lead-programmer', 'Programación', 'Programming'), 'QL': ('qa-lead', 'Pruebas', 'Testing'), 'ND': ('narrative-director', 'Historia', 'Story')}
    g = ''.join(f'<li><b>{gates.count(k)}</b><a href="{gh(f"claude-code/agents/{who[k][0]}.md")}">{who[k][1 + li]}</a></li>' for k in dict.fromkeys(gates))
    short = ''.join(step(s, lang) for s in next(p for p in phases if p['id'] == 'minimal')['steps'])
    return {'levels': ''.join(levels), 'gates': g, 'short': short, 'ngates': str(len(gates))}


# ---------- the shell of every page ----------
def shell(page, lang, lead, body, when):
    u, li = UI[lang], 2 if lang == 'es' else 3
    title, desc = HEAD[lang][page]
    n, other = ORDER.index(page), 'en' if lang == 'es' else 'es'
    root = '' if lang == 'es' else '../'
    full = title if page == 'home' else f'{title} · AI Game Studio Skills'
    nav = ''.join(f'<li><a href="{url(p, lang, lang)}"{" aria-current=page" if p == page else ""}><b>{i}</b>{PAGES[p][li]}</a></li>' for i, p in enumerate(ORDER) if p != 'home')
    data = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'WebPage', '@id': url(page, lang), 'url': url(page, lang), 'name': title, 'description': desc, 'inLanguage': lang, 'dateModified': when, 'image': SITE + 'assets/og.png',
         'isPartOf': {'@type': 'WebSite', 'name': 'AI Game Studio Skills', 'url': SITE}, 'publisher': {'@type': 'Organization', 'name': 'Stratoma AI', 'url': 'https://stratomai.com'}}]}
    if page == 'home':
        data['@graph'].append({'@type': 'SoftwareSourceCode', 'name': 'AI Game Studio Skills', 'codeRepository': REPO, 'license': 'https://opensource.org/license/mit', 'description': desc})
    else:
        data['@graph'].append({'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'AI Game Studio Skills', 'item': url('home', lang)}, {'@type': 'ListItem', 'position': 2, 'name': PAGES[page][li], 'item': url(page, lang)}]})
    head = '' if page == 'home' else f'<header class="chapter c-{PAGES[page][4]}"><div class="wrap"><p class="num" aria-hidden="true">{n}</p><div><h1>{esc(title)}</h1><p class="lead">{lead}</p></div></div></header>'
    prev, nxt = ORDER[n - 1] if n else None, ORDER[(n + 1) % len(ORDER)]
    turn = '' if page == 'home' else f'<nav class="turn" aria-label="{u["menu"]}"><a href="{url(prev, lang, lang)}" rel="prev"><span>{u["prev"]}</span>{PAGES[prev][li]}</a><a href="{url(nxt, lang, lang)}" rel="next"><span>{u["next"]}</span>{PAGES[nxt][li]}</a></nav>'
    demos = f'<script src="{root}assets/demos.js" defer></script>' if 'data-demo' in body else ''
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(full)}</title><meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url(page, lang)}"><link rel="alternate" hreflang="es" href="{url(page, 'es')}"><link rel="alternate" hreflang="en" href="{url(page, 'en')}"><link rel="alternate" hreflang="x-default" href="{url(page, 'en')}">
<meta property="og:type" content="website"><meta property="og:site_name" content="AI Game Studio Skills"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{url(page, lang)}"><meta property="og:image" content="{SITE}assets/og.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{esc(HEAD[lang]['home'][0])}"><meta property="og:locale" content="{'es_ES' if lang == 'es' else 'en_GB'}">
<meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#14186b">
<link rel="icon" href="{root}assets/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="{root}assets/icon-180.png">
<link rel="preload" href="{root}assets/fonts/dela-gothic-one.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{root}assets/style.css">
<script type="application/ld+json">{json.dumps(data, ensure_ascii=False).replace("</", "<" + chr(92) + "/")}</script>
</head>
<body class="pg-{page}">
<a class="skip" href="#main">{u['skip']}</a>
<div class="top"><a class="brand" href="{url('home', lang, lang)}"><svg viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="7" fill="#14186b"/><rect x="6" y="5" width="20" height="13" fill="#ffd800"/><circle cx="21" cy="24" r="3.4" fill="#ff4c65"/><path d="M8 22h3v-2h2v2h3v2h-3v3h-2v-3H8z" fill="#f3f5f7"/></svg>AI Game Studio Skills</a>
<details class="menu"><summary>{u['menu']}</summary><nav aria-label="{u['menu']}"><ol>{nav}</ol></nav></details>
<a class="lang" href="{url(page, other, lang)}" hreflang="{other}" lang="{other}">{u['other']}</a><a class="repo" href="{REPO}">{u['repo']}</a></div>
<main id="main">{head}{body if page == 'home' else f'<div class="wrap">{body}</div>'}</main>
{turn}
<footer class="foot"><div class="wrap"><p>{u['foot']}</p><p><a href="{REPO}">GitHub</a> · <a href="{url('credits', lang, lang)}">{PAGES['credits'][li]}</a> · {u['updated']}: <time datetime="{when}">{when}</time></p></div></footer>
<script src="{root}assets/site.js" defer></script>{demos}
</body>
</html>
'''


def art_parts():
    ramp = ['#0d1050', '#28479f', '#3f7fd6', '#8db8f0', '#e3efff']
    dull = ['#5b5f7a', '#666a86', '#707592', '#7a7f9c', '#8488a4']

    def lum(h):
        v = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
        v = [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in v]
        y = .2126 * v[0] + .7152 * v[1] + .0722 * v[2]
        return round(116 * y ** (1 / 3) - 16 if y > .008856 else 903.3 * y)

    def bar(cs):
        return '<svg viewBox="0 0 300 110" aria-hidden="true">' + ''.join(f'<rect x="{i*60}" width="60" height="74" fill="{c}"/><text x="{i*60+30}" y="100" text-anchor="middle" class="k t" font-size="20">{lum(c)}</text>' for i, c in enumerate(cs)) + '</svg>'

    def sp(mode, step=0, s=8, extra=''):
        return f'<svg viewBox="0 0 {17*s} {25*s}" shape-rendering="crispEdges" aria-hidden="true">{extra}{fig.sprite(s/2, s/2, s, mode, step)}</svg>'
    walk = '<svg class="walk" viewBox="0 0 640 200" shape-rendering="crispEdges" aria-hidden="true">' + ''.join(f'<g transform="translate({i*160} 0)">{fig.sprite(18, 6, 7.6, "full", i)}</g>' for i in range(4)) + '</svg>'
    burst = []
    for i, (r, k) in enumerate(((14, 'w'), (54, 'y'), (76, 'p'), (88, 'n'))):
        x = 80 + i * 160
        bits = ''.join(f'<rect class="{"y" if q % 2 else "p"}" x="{x + (r + 8 * i) * (.55 if i == 3 else 1) * __import__("math").cos(q * .785):.0f}" y="{100 + (r + 8 * i) * (.55 if i == 3 else 1) * __import__("math").sin(q * .785):.0f}" width="{12 - i * 2}" height="{12 - i * 2}"/>' for q in range(8)) if i > 1 else ''
        burst.append((fig.star(x, 100, r, k, 9, .4 if i < 2 else .7) if k != 'n' else '') + (fig.C(x, 100, 38, 'k') if i == 2 else '') + bits)
    fx = f'<svg viewBox="0 0 640 200" aria-hidden="true"><rect class="k" width="640" height="200"/>{"".join(burst)}</svg>'

    def plane(on):
        o = [('ph', fig.hills(110, 40, 'ph', 3)), ('b', fig.house(40, 140, 40, 34) + fig.house(110, 138, 54, 48, 'w', 'k') + fig.house(200, 140, 38, 30)), ('g', fig.R(0, 140, 320, 60, 'y') + fig.man(176, 172, 52)), ('n', fig.P('M0 200V150Q26 130 44 160T86 200ZM320 200V128Q286 136 276 164T226 200Z', 'k'))]
        return o
    pl = ''.join(f'<svg class="pl pl{i}" viewBox="0 0 320 200" aria-hidden="true"><rect width="320" height="200" class="{"p" if i == 0 else "n"}"/>{b}</svg>' for i, (_, b) in enumerate(plane(1)))
    light = lambda lit: f'<svg viewBox="0 0 220 220" shape-rendering="crispEdges" aria-hidden="true"><rect width="220" height="220" class="{"k" if lit else "w"}"/>' + (fig.C(30, 34, 20, 'y') + fig.P('M118 196H176L214 214H140Z', 'kl') if lit else '') + fig.sprite(54, 16, 7.5, 'full' if lit else 'flat') + '</svg>'
    return {'ramp': bar(ramp), 'dull': bar(dull), 'black': sp('black'), 'flat': sp('flat'), 'full': sp('full'), 'walk': walk, 'fx': fx, 'planes': pl, 'lit': light(True), 'unlit': light(False)}


def build():
    items, phases, gates = read_repo()
    judges('skills/jrpg-art/scripts/art_judges.js', ['figure', 'light', 'reading', 'together', 'own'])
    when = max(re.findall(r'\d{4}-\d{2}-\d{2}', (DOCS / 'web/date.txt').read_text()))
    count = {k: sum(i['kind'] == k for i in items) for k in ('skill', 'agent', 'genre')}
    for f in ('README.md', 'LEEME.md'):  # they say these numbers too
        t = (ROOT / f).read_text(encoding='utf-8')
        if f"{count['agent']} agent" not in t or f"{count['skill']} skills" not in t:
            warnings.append(f"{f} does not say {count['agent']} agents and {count['skill']} skills")
    files = {}
    for lang in ('es', 'en'):
        art = art_parts()
        fill = {**{k: str(v) for k, v in count.items()}, **art, **flow_parts(lang, phases, gates), 'repo': REPO, 'items': cat_page(lang, items),
                'tutorials': str(len(list((DOCS / 'en').glob('[0-9]*.md')))), **{f'n_{p}': url(p, lang, lang) for p in PAGES}}
        for page in PAGES:
            frag = DOCS / 'web' / lang / f'{page}.html'
            lead, body = '', ''
            if page in ('refs', 'mech', 'tools'):
                lead, body, n = {'refs': refs_page, 'mech': mech_page, 'tools': tools_page}[page](lang)
                fill[f'c_{page}'] = str(n)
                if page == 'mech':
                    body = body.replace('{{keys}}', frag.read_text(encoding='utf-8'))
            else:
                lead, _, body = frag.read_text(encoding='utf-8').partition('<!-- body -->')
            files[page, lang] = [lead.strip(), body]
        for page in PAGES:
            lead, body = files[page, lang]
            body = re.sub(r'\{\{gh:([^}]+)\}\}', lambda m: gh(m.group(1)), body)
            body = re.sub(r'\{\{fig:([^}]+)\}\}', lambda m: fig.svg(m.group(1)), body)
            body = re.sub(r'\{\{(\w+)\}\}', lambda m: fill[m.group(1)], body)
            lead = re.sub(r'\{\{(\w+)\}\}', lambda m: fill[m.group(1)], lead)
            files[page, lang] = shell(page, lang, lead, body, when)
    res = {url(p, lg).replace(SITE, '') or 'index.html': t for (p, lg), t in files.items()}
    res = {(k + 'index.html' if k.endswith('/') else k): v for k, v in res.items()}
    alt = lambda p: ''.join(f'<xhtml:link rel="alternate" hreflang="{x}" href="{url(p, x)}"/>' for x in ('es', 'en'))
    res['sitemap.xml'] = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + ''.join(f'<url><loc>{url(p, x)}</loc><lastmod>{when}</lastmod>{alt(p)}</url>\n' for p in PAGES for x in ('es', 'en')) + '</urlset>\n'
    res['404.html'] = (DOCS / 'web/404.html').read_text(encoding='utf-8').replace('{{site}}', SITE).replace('{{fig}}', fig.svg('orbitas'))
    return res, count


def main():
    check = '--check' in sys.argv
    if not check:
        (DOCS / 'web/date.txt').write_text(datetime.date.today().isoformat() + '\n')
    res, count = build()
    old = []
    for name, text in res.items():
        p = DOCS / name
        if check:
            if not p.exists() or p.read_text(encoding='utf-8') != text:
                old.append(name)
        else:
            p.write_text(text, encoding='utf-8')
    for w in warnings:
        print('warning:', w)
    if old:
        raise SystemExit('Run python3 docs/build.py. Out of date: ' + ', '.join(old))
    print(f"{len(res)} files {'up to date' if check else 'written'}. {count['skill']} skills, {count['agent']} agents, {count['genre']} genres.")


if __name__ == '__main__':
    main()
