#!/usr/bin/env python3
"""Measure the things an eye forgets in pixel art. Needs Pillow and numpy.

  python3 check_art.py hero.png                                  one figure: colours, pixel size, silhouette
  python3 check_art.py hero.png friend.png rival.png             and compare their silhouettes in pairs (same scale)
  python3 check_art.py hero.png --background place.png --at 62,242   and the contrast with the place where it stands
  python3 check_art.py shot.jpg --screen --figure 440,235,60,125 a screenshot, with the box around the figure
  python3 check_art.py "strip.png@128,0,64,80"                   only that box (x,y,width,height) of the picture
  python3 check_art.py --selftest

A figure needs a transparent background, or a flat one (green, magenta or any colour the figure does not wear).
It prints numbers and lines that start with LOOK. A LOOK is a place to look at, not a verdict: this program cannot
see if a drawing is good, and no LOOK does not mean that it is. The limits are ours, chosen by eye. Change them with the options. --json for a file."""
import argparse, itertools, json, os, sys
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')      # one core is enough, and the rest of the machine will thank you
import numpy as np
from PIL import Image

TILE, BIGGEST = 128, 16                                 # the pixel size is measured in tiles of 128, up to 16 px
SMALL = 48                                              # height of the silhouette test
NOT_SEEN = 'No LOOK does not mean it is good. Not checked: anatomy, things that float, direction of the light, generic shapes, composition.'


def load(path):
    """RGBA picture. 'file.png@x,y,w,h' takes only that box."""
    name, _, box = path.rpartition('@')
    if not name or not box.replace(',', '').isdigit():
        name, box = path, ''
    try:
        picture = Image.open(name).convert('RGBA')
    except OSError as e:
        raise SystemExit(f'{name}: cannot open it as a picture ({e.strerror or "unknown format"})')
    return picture.crop(corners(box, picture.size)) if box else picture


def corners(box, size):
    x, y, w, h = map(int, box.split(',')) if isinstance(box, str) else box
    if w < 1 or h < 1 or x + w > size[0] or y + h > size[1]:
        raise SystemExit(f'the box {x},{y},{w},{h} is outside the picture, which is {size[0]}x{size[1]}')
    return x, y, x + w, y + h


def cutout(picture):
    """True where there is figure. None if the background is neither transparent nor flat."""
    a = np.asarray(picture).astype(int)
    if (a[..., 3] < 128).any():
        return a[..., 3] >= 128
    n = max(2, min(a.shape[:2]) // 60)
    spots = [a[y, x, :3].reshape(-1, 3) for y in (slice(n), slice(-n, None)) for x in (slice(n), slice(-n, None))]
    middle = np.median(np.array([np.median(s, axis=0) for s in spots]), axis=0)
    if sum(np.abs(s - middle).max(1).mean() < 8 for s in spots) < 3:
        return None
    far = np.abs(a[..., :3] - middle).max(-1)
    return far > (90 if np.ptp(middle) > 200 else 24)   # a pure green or magenta stains the outline: cut more


def lab(rgb):
    c = np.asarray(rgb)[..., :3] / 255.
    c = np.where(c > .04045, ((c + .055) / 1.055) ** 2.4, c / 12.92)
    xyz = c @ np.array([[.4124, .2126, .0193], [.3576, .7152, .1192], [.1805, .0722, .9505]]) / [.9505, 1, 1.089]
    f = np.where(xyz > .008856, np.cbrt(xyz), 7.787 * xyz + 16 / 116)
    return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)


def period(edges):
    """Size of the art pixel in one direction: how well the edges fall on a comb. None if they do not."""
    edges = np.where(edges > edges.max() * .08, edges, 0) if edges.max() > 0 else edges
    n, spots = len(edges), np.flatnonzero(edges)
    if len(spots) < 8:
        return None
    f = np.arange(1 / BIGGEST, .5 + 1 / n, 1 / (6 * n))
    fit = np.abs(np.exp(2j * np.pi * np.outer(f, spots)) @ edges[spots]) / edges.sum()
    good = np.flatnonzero(fit > .75)
    if not len(good):
        return None
    end = good[0]
    while end + 1 < len(fit) and fit[end + 1] > .75:
        end += 1
    size = 1 / f[good[0] + fit[good[0]:end + 1].argmax()]
    return size if len(np.unique(np.round(spots / size))) >= 8 else None


def pixel_sizes(picture):
    """{size: share} of the tiles where a grid was found, and how many tiles had one."""
    a = np.asarray(picture).astype(int)
    a = np.where(a[..., 3:] < 128, 0, a[..., :3])
    h, w = a.shape[:2]
    found, tiles = [], 0
    for y in range(0, max(1, h - TILE // 2), TILE):
        for x in range(0, max(1, w - TILE // 2), TILE):
            t = a[y:y + TILE, x:x + TILE]
            across, down = (np.abs(np.diff(t, axis=k)).max(-1) for k in (1, 0))
            across, down = (np.where(d > 14, d, 0) for d in (across, down))
            if across.max(initial=0) == 0 or down.max(initial=0) == 0:
                continue                                # a flat tile says nothing
            tiles += 1
            one, two = period(across.sum(0)), period(down.sum(1))
            if one and two and abs(one - two) < .12 * max(one, two):
                found.append((one + two) / 2)
    groups = []
    for size in sorted(found):                          # sizes closer than 15 % are the same size
        if groups and size < np.median(groups[-1]) * 1.15:
            groups[-1].append(size)
        else:
            groups.append([size])
    return {round(float(np.median(g)), 1): len(g) / len(found) for g in groups}, len(found), tiles


def colours(picture, mask):
    """(exact colours, colours that matter). Tones that nearly match count as one, and crumbs under 0.1 % do not count."""
    p = np.asarray(picture)[..., :3][mask]
    _, times = np.unique(p // 8, axis=0, return_counts=True)
    return len(np.unique(p, axis=0)), int((times >= max(1, len(p) * .001)).sum())


def trim(mask):
    ys, xs = np.flatnonzero(mask.any(1)), np.flatnonzero(mask.any(0))
    return mask[ys[0]:ys[-1] + 1, xs[0]:xs[-1] + 1]


def scaled(mask, height):
    w = max(1, round(mask.shape[1] * height / mask.shape[0]))
    return np.asarray(Image.fromarray(mask.astype(np.uint8) * 255).resize((w, height), Image.Resampling.BOX)) >= 128


def silhouette(mask):
    """How much of the shape survives at 48 px, and how much of its box it fills."""
    big = trim(mask)
    little = scaled(big, SMALL)
    back = np.asarray(Image.fromarray(little).resize(big.shape[::-1], Image.Resampling.NEAREST))
    return (big & back).sum() / (big | back).sum(), little.mean()


def overlap(a, b):
    """What two silhouettes share with the feet together: 1 is the same shape. Their heights are kept: a short one is short."""
    a, b = trim(a), trim(b)
    tall = max(len(a), len(b))
    a, b = (scaled(m, max(1, round(SMALL * len(m) / tall))) for m in (a, b))
    wide = 2 * max(a.shape[1], b.shape[1])
    one, two = np.zeros((2, SMALL, wide), bool)
    for board, m in ((one, a), (two, b)):               # centred by weight, not by the box: a staff must not move it
        x = int(np.clip(wide // 2 - round(np.nonzero(m)[1].mean()), 0, wide - m.shape[1]))
        board[SMALL - len(m):, x:x + m.shape[1]] = m
    return (one & two).sum() / (one | two).sum()


def strays(mask, size):
    """Points of the figure with one side touching it, or none, as x,y in the file. The tip of a nose is one too: look at them."""
    k = round(size)
    if abs(size - k) > .05:
        return []                                       # the art pixel is not a whole number: nothing to count
    small = np.pad(mask[k // 2::k, k // 2::k], 1).astype(int)
    near = sum(np.roll(small, step, (0, 1)) for step in ((0, 1), (0, -1), (1, 0), (-1, 0)))
    return [(int(x - 1) * k, int(y - 1) * k) for y, x in np.argwhere((small == 1) & (near < 2))]


def grow(mask, n):
    for _ in range(n):
        p = np.pad(mask, 1)
        mask = p[1:-1, 1:-1] | p[:-2, 1:-1] | p[2:, 1:-1] | p[1:-1, :-2] | p[1:-1, 2:]
    return mask


def contrast(picture, mask):
    """(difference of light, difference of colour) between the figure and what is just around it, in Lab units.
    The colour one leaves the light out, so the two can be read apart."""
    ring = grow(mask, max(3, int(np.ptp(np.flatnonzero(mask.any(1)))) // 8)) & ~mask
    a = lab(np.asarray(picture))
    inside, around = np.median(a[mask], axis=0), np.median(a[ring], axis=0)
    return abs(inside[0] - around[0]), float(np.linalg.norm((inside - around)[1:]))


def guess(figure, background):
    """In the middle and near the bottom."""
    return (background.width - figure.width) // 2, int(background.height * .9) - figure.height


def place(figure, mask, background, at):
    """The figure on the background, and its mask there."""
    w, h = figure.size
    x, y = at
    if x < 0 or y < 0 or x + w > background.width or y + h > background.height:
        raise SystemExit(f'the figure ({w}x{h}) does not fit at {x},{y} in the background ({background.width}x{background.height})')
    board, where = background.copy(), np.zeros(background.size[::-1], bool)
    board.paste(figure, (x, y), Image.fromarray(mask.astype(np.uint8) * 255))
    where[y:y + h, x:x + w] = mask
    return board, where


def check(path, o, background=None, at=None):
    picture, r, look, notes = load(path), {'file': path}, [], []
    mask = None if o.screen or o.figure else cutout(picture)
    if mask is not None and not mask.any():
        raise SystemExit(f'{path}: empty, or the figure has the colour of the background')
    sizes, found, tiles = pixel_sizes(picture)
    r['pixel_sizes'], r['tiles_with_grid'] = sizes, f'{found} of {tiles}'
    common = [s for s, share in sizes.items() if share >= o.mixed]
    if len(common) > 1:
        look.append(('mixed pixel size', ' and '.join(f'{s} px in {sizes[s]:.0%}' for s in common) + ' of the tiles with a grid'))
    if mask is not None:
        r['figure'] = [int(n) for n in trim(mask).shape[::-1]]
        r['colours_exact'], r['colours_that_matter'] = colours(picture, mask)
        if r['colours_that_matter'] > o.colors:
            look.append(('too many colours', f'{r["colours_that_matter"]}, and the limit is {o.colors}'))
        kept, full = silhouette(mask)
        r['shape_kept_at_48'], r['box_filled'] = round(float(kept), 2), round(float(full), 2)
        if kept < .8:
            look.append(('silhouette does not read', f'only {kept:.0%} of the shape survives at {SMALL} px: thin parts get lost'))
        if full > .8:
            look.append(('silhouette does not read', f'it fills {full:.0%} of its box: a block, with no gaps'))
        r['loose_points'] = strays(mask, max(sizes, key=sizes.get, default=1))
    scene = None
    if o.figure:
        # ponytail: an oval inside the box, not the real outline. Cut the figure out and use --background to be exact
        x, y, right, down = corners(o.figure, picture.size)
        yy, xx = np.mgrid[:picture.height, :picture.width]
        oval = ((xx - (x + right) / 2) / ((right - x) / 2)) ** 2 + ((yy - (y + down) / 2) / ((down - y) / 2)) ** 2 <= .6
        scene = picture, oval
    elif background is not None and mask is not None:
        if not at:
            at = guess(picture, background)
            notes.append(f'no --at: the figure was put at {at[0]},{at[1]}, and the contrast depends on it. Give the place where it stands')
        r['at'] = list(at)
        mine, theirs = (max(s, key=s.get, default=1) for s in (sizes, pixel_sizes(background)[0]))
        if abs(mine - theirs) > .15 * max(mine, theirs):
            notes.append(f'the art pixel is {mine:g} px in the figure and {theirs:g} px in the background: they may not be at the same scale')
        scene = place(picture, mask, background, at)
    elif background is not None:
        notes.append('--background was not used: there is no figure to cut out')
    if scene:
        light, colour = contrast(*scene)
        r['light_difference'], r['colour_difference'] = round(float(light), 1), round(colour, 1)
        if light < o.light:
            how = f'only the colour separates it ({colour:.1f})' if colour > 1.5 * o.light else f'and the colour does not help much ({colour:.1f})'
            look.append(('merges with the background', f'light difference {light:.1f}, under {o.light:g}: {how}'))
    r['look'], r['notes'] = [{'problem': p, 'why': w} for p, w in look], notes
    return r, mask


def options(args=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    numbers = lambda n: lambda s: tuple(map(int, s.split(','))) if s.count(',') == n - 1 else p.error(f'{s}: {n} numbers with commas')
    p.add_argument('pictures', nargs='*')
    p.add_argument('--background', help='the place with no figures in it, at the same scale as the figure')
    p.add_argument('--at', type=numbers(2), action='append', help='x,y of the top left corner of the figure file on that background. One for all, or one for each picture, in order')
    p.add_argument('--screen', action='store_true', help='it is a screenshot: do not look for a figure')
    p.add_argument('--figure', type=numbers(4), help='x,y,width,height of the figure in a screenshot')
    p.add_argument('--colors', type=int, default=48, help='most colours for one figure (48)')
    p.add_argument('--light', type=float, default=12, help='least difference of light with the background, from 0 to 100 (12)')
    p.add_argument('--alike', type=float, default=.75, help='two silhouettes that share more than this are too alike (0.75)')
    p.add_argument('--mixed', type=float, default=.15, help='share of tiles that makes a second pixel size count (0.15)')
    p.add_argument('--json', action='store_true')
    p.add_argument('--strict', action='store_true', help='end with 1 if there is any LOOK')
    p.add_argument('--selftest', action='store_true')
    o = p.parse_args(args)
    if not o.selftest and not o.pictures:
        p.error('give a picture')
    if o.at and len(o.at) not in (1, len(o.pictures)):
        p.error('give one --at, or one for each picture')
    if o.at and not o.background:
        p.error('--at needs --background')
    if o.background and (o.figure or o.screen):
        p.error('--background is for a figure that is cut out, not for a screenshot')
    return o


def run(o):
    background = load(o.background) if o.background else None
    spots = (o.at or [None]) * (1 if o.at and len(o.at) > 1 else len(o.pictures))
    done = [check(path, o, background, at) for path, at in zip(o.pictures, spots)]
    pairs = []
    for (a, m), (b, n) in itertools.combinations([d for d in done if d[1] is not None], 2):
        share = round(float(overlap(m, n)), 2)
        pairs.append({'a': a['file'], 'b': b['file'], 'share': share, 'alike': share > o.alike})
    return {'pictures': [r for r, _ in done], 'pairs': pairs, 'not_seen': NOT_SEEN}


def show(result):
    for r in result['pictures']:
        print(r['file'])
        sizes = ', '.join(f'{s} px ({share:.0%})' for s, share in r['pixel_sizes'].items()) or 'no grid found (drawn 1:1, or smooth)'
        print(f'  art pixel: {sizes}, in {r["tiles_with_grid"]} tiles')
        if 'figure' in r:
            print(f'  figure: {r["figure"][0]}x{r["figure"][1]}, {r["colours_that_matter"]} colours that matter ({r["colours_exact"]} exact)')
            print(f'  at {SMALL} px: {r["shape_kept_at_48"]:.0%} of the shape survives, {r["box_filled"]:.0%} of the box is full')
            if r['loose_points']:
                print('  loose points or thin tips, look if they are dirt: ' + ' '.join(f'{x},{y}' for x, y in r['loose_points'][:12]))
        elif 'light_difference' not in r:
            print('  no figure to cut out: only the pixel size was measured')
        if 'light_difference' in r:
            print(f'  against the background: light {r["light_difference"]}, colour {r["colour_difference"]}')
        for n in r['look']:
            print(f'  LOOK {n["problem"]}: {n["why"]}')
        for n in r['notes']:
            print(f'  NOTE {n}')
    for p in result['pairs']:
        print(f'{"LOOK looks like another character: " if p["alike"] else ""}{p["a"]} and {p["b"]} share {p["share"]:.0%} of the silhouette')
    print(result['not_seen'])


def selftest():
    rnd = np.random.default_rng(1)
    noise = lambda h, w: Image.fromarray(np.dstack([rnd.integers(0, 6, (h, w, 3)) * 50, np.full((h, w), 255)]).astype(np.uint8))
    big = lambda i, k: i.resize((round(i.width * k), round(i.height * k)), Image.Resampling.NEAREST)
    # pixel size: whole numbers, a size that is not whole, two mixed sizes, and a smooth picture
    for k in (2, 3, 5, 10.3):
        sizes, found, tiles = pixel_sizes(big(noise(90, 90), k))
        assert found and max(sizes, key=sizes.get) == min(sizes, key=lambda s: abs(s - k)) and abs(max(sizes, key=sizes.get) - k) < .15, (k, sizes)
    assert pixel_sizes(noise(256, 256))[0] == {}                                   # drawn 1:1
    mixed = Image.new('RGBA', (512, 256))
    mixed.paste(big(noise(128, 128), 2), (0, 0)); mixed.paste(big(noise(64, 64), 4), (256, 0))
    smooth = noise(16, 16).resize((512, 512), Image.Resampling.BICUBIC)
    assert set(pixel_sizes(mixed)[0]) == {2., 4.} and pixel_sizes(smooth)[0] == {}
    # figures: one with arms, one block, one like the first with another hat
    def figure(kind, colour=(200, 60, 60)):
        m = np.zeros((60, 60), bool)
        m[0:14, 23:37] = m[14:40, 20:40] = m[40:60, 20:27] = m[40:60, 33:40] = True
        if kind == 'arms':
            m[16:20, 4:56] = m[16:34, 4:9] = True
        if kind == 'block':
            m[:, 12:48] = True
        if kind == 'hat':
            m[2:5, 18:42] = True
        a = np.zeros((60, 60, 4), np.uint8); a[m] = (*colour, 255)
        return Image.fromarray(a)
    plain, arms, hat, block = (cutout(figure(k)) for k in ('plain', 'arms', 'hat', 'block'))
    assert overlap(plain, plain) == 1 and overlap(plain, hat) > .85 > .75 > overlap(plain, arms)
    assert silhouette(block)[1] > .8 > silhouette(arms)[1] and silhouette(arms)[0] > .8
    hairs = np.zeros((480, 200), bool); hairs[:, 80:120] = hairs[::12, :] = hairs[1::12, :] = True
    assert silhouette(hairs)[0] < .8                                               # lines that vanish at 48 px
    # a flat background is cut out like a transparent one, and a scene is not
    for flat in ((0, 255, 0, 255), (75, 69, 104, 255)):
        board = Image.new('RGBA', (80, 80), flat); board.alpha_composite(figure('arms'), (10, 10))
        assert (cutout(board)[10:70, 10:70] == arms).all() and cutout(board).sum() == arms.sum()
    assert cutout(noise(80, 80)) is None
    assert colours(figure('arms'), arms) == (1, 1)
    dirty = arms.copy(); dirty[50, 2] = True
    assert strays(arms, 1) == [] and strays(dirty, 1) == [(2, 50)] and strays(np.kron(dirty, np.ones((3, 3), bool)), 3) == [(6, 150)]
    # contrast: same light and another colour, then a clear one
    grey = lambda v: Image.new('RGBA', (100, 100), (v, v, v, 255))
    same, clear = (contrast(*place(figure('arms'), arms, grey(v), (20, 30))) for v in (118, 240))
    assert same[0] < 12 < same[1] and clear[0] > 30
    import pathlib, tempfile
    with tempfile.TemporaryDirectory() as d:
        d = pathlib.Path(d)
        figure('arms').save(d / 'a.png'); figure('hat').save(d / 'b.png'); figure('plain').save(d / 'c.png'); grey(118).save(d / 'g.png')
        out = run(options([str(d / n) for n in ('a.png', 'b.png', 'c.png')] + ['--background', str(d / 'g.png')]))
        assert [n['problem'] for n in out['pictures'][0]['look']] == ['merges with the background']
        assert [p['alike'] for p in out['pairs']] == [False, False, True]
        assert load(f'{d / "a.png"}@0,0,30,60').size == (30, 60)
        assert 'no --at' in out['pictures'][0]['notes'][0]
        two = run(options([str(d / 'a.png'), str(d / 'b.png'), '--background', str(d / 'g.png'), '--at', '0,0', '--at', '40,40']))['pictures']
        assert [r['at'] for r in two] == [[0, 0], [40, 40]] and not two[0]['notes']
        big(noise(50, 50), 2).save(d / 'n.png')
        assert 'same scale' in run(options([str(d / 'a.png'), '--background', str(d / 'n.png'), '--at', '0,0']))['pictures'][0]['notes'][0]
        assert 'not used' in run(options([str(d / 'n.png'), '--background', str(d / 'g.png')]))['pictures'][0]['notes'][0]
        try:
            load(str(d / 'nothing.png')); raise AssertionError('a file that is not there')
        except SystemExit:
            pass
        shot = run(options([str(d / 'g.png'), '--figure', '20,20,30,60']))['pictures'][0]
        assert shot['light_difference'] == 0 and 'figure' not in shot
        json.dumps(out)
    print('ok')


if __name__ == '__main__':
    o = options()
    if o.selftest:
        selftest()
    else:
        result = run(o)
        print(json.dumps(result, ensure_ascii=False, indent=1)) if o.json else show(result)
        sys.exit(o.strict and (any(r['look'] for r in result['pictures']) or any(p['alike'] for p in result['pairs'])))
