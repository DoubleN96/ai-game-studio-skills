#!/usr/bin/env python3
"""One picture with everything the judges have to look at. Needs Pillow and numpy, and check_art.py next to it.

  python3 sheet.py sheet.webp --wide wide.png --tall tall.png --figures hero.png friend.png
  python3 sheet.py sheet.webp --wide wide.png --figures "strip.png@0,0,128,104" --height 80
  python3 sheet.py sheet.webp --figures hero.png friend.png          only figures, with no screen
  python3 sheet.py --selftest

Top: the phone upright (390x844) and lying down (844x390), in colour and in grey. Below: each figure large, in black,
in black at 48 px, and at real size. If there is only one capture, the other shape is a crop and the sheet says so:
two shapes are two compositions, so capture both when you can.
--height is how tall the tallest figure is on the phone, in screen pixels and not in art pixels. Without it, the size of its file."""
import argparse, pathlib, sys, tempfile
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps
import check_art

TALL, WIDE, GAP, LABEL, LARGE = (390, 844), (844, 390), 24, 32, 208
PAPER, INK = (128, 127, 130), (16, 14, 20)              # a middle grey: it does not help dark or light drawings


def screen(own, other, size, name):
    """The capture at that size. A little is cut from the edges if the shape is not exactly the same."""
    picture = own or other
    keep = min(picture.width / size[0], picture.height / size[1]) ** 2 * size[0] * size[1] / picture.width / picture.height
    note = '' if own and keep > .9 else ' - CROP, not a real capture'
    return ImageOps.fit(picture.convert('RGB'), size, Image.Resampling.LANCZOS), f'{name} {size[0]}x{size[1]}{note}'


def grey(picture):
    return Image.fromarray(np.uint8(check_art.lab(np.asarray(picture))[..., 0] * 2.55)).convert('RGB')


def figure(path):
    picture = check_art.load(path)
    mask = check_art.cutout(picture)
    if mask is None or not mask.any():
        raise SystemExit(f'{path}: no figure found. It needs a transparent or a flat background')
    ys, xs = np.flatnonzero(mask.any(1)), np.flatnonzero(mask.any(0))
    a = np.asarray(picture).copy()
    a[..., 3] = mask * 255
    return Image.fromarray(a[ys[0]:ys[-1] + 1, xs[0]:xs[-1] + 1])


def at(picture, factor):
    how = Image.Resampling.NEAREST if factor >= 1 else Image.Resampling.BOX
    return picture.resize((max(1, round(picture.width * factor)), max(1, round(picture.height * factor))), how)


def black(picture):
    return Image.merge('RGBA', [Image.new('L', picture.size, v) for v in (12, 10, 16)] + [picture.getchannel('A').point(lambda v: 255 * (v > 127))])


def build(wide, tall, figures, height):
    places, x, y = [], 0, 0
    if wide or tall:
        up, up_name = screen(tall, wide, TALL, 'phone upright')
        flat, flat_name = screen(wide, tall, WIDE, 'phone lying down')
        places = [(up, up_name, 0, 0), (grey(up), 'the same in grey', TALL[0] + GAP, 0),
                  (flat, flat_name, 2 * (TALL[0] + GAP), 0), (grey(flat), 'the same in grey', 2 * (TALL[0] + GAP), TALL[1] - WIDE[1])]
        y = TALL[1] + GAP + LABEL
    if figures:
        tallest = max(f.height for f in figures)
        big = max(1, LARGE // tallest) if tallest <= LARGE else LARGE / tallest
        for name, factor, how in (('figures, large', big, None), ('only the shape', big, black),
                                  (f'shape at {check_art.SMALL} px', check_art.SMALL / tallest, black),
                                  (f'real size, {height or tallest} px', (height or tallest) / tallest, None)):
            for i, f in enumerate(figures):             # all with the same factor: a short one stays short
                f = at(how(f) if how else f, factor)
                places.append((f, '' if i else name, x, y + LARGE - f.height))
                x += f.width + GAP
            x += 2 * GAP + max(0, 150 - f.width)
    right = max(p[0].width + p[2] for p in places)
    bottom = max(p[0].height + p[3] for p in places)
    sheet = Image.new('RGB', (right + 2 * GAP, bottom + 2 * GAP + LABEL), PAPER)
    draw, font = ImageDraw.Draw(sheet), ImageFont.load_default(18)
    for picture, name, px, py in places:
        spot = (px + GAP, py + GAP + LABEL)
        sheet.paste(picture, spot, picture if picture.mode == 'RGBA' else None)
        top = (y if picture.mode == 'RGBA' else py) + GAP + LABEL
        draw.text((spot[0], top - 26), name, INK, font)
    return sheet


def selftest():
    wide = Image.new('RGB', (1280, 591), (200, 40, 40))
    hero = Image.new('RGBA', (40, 80)); hero.paste((40, 80, 200, 255), (10, 10, 30, 70))
    with tempfile.TemporaryDirectory() as d:
        hero.save(pathlib.Path(d, 'hero.png'))
        man = figure(str(pathlib.Path(d, 'hero.png')))
    assert man.size == (20, 60)
    sheet = build(wide, None, [man, at(man, .5)], 60)
    assert sheet.width >= 2 * TALL[0] + WIDE[0] and sheet.height > TALL[1] + LARGE
    assert sheet.getpixel((GAP + 100, 300)) == (200, 40, 40) and len(set(sheet.getpixel((TALL[0] + 2 * GAP + 100, 300)))) == 1
    assert 'CROP' in screen(None, wide, TALL, '')[1] and 'CROP' not in screen(wide, None, WIDE, '')[1]
    assert build(None, None, [man], None).height < TALL[1]
    assert (12, 10, 16) in {c for _, c in sheet.getcolors(1 << 20)}
    print('ok')


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('out', nargs='?', type=pathlib.Path)
    p.add_argument('--wide', help='capture with the phone lying down')
    p.add_argument('--tall', help='capture with the phone upright')
    p.add_argument('--figures', nargs='+', default=[], help='figures at the same scale. file.png@x,y,w,h takes a box')
    p.add_argument('--height', type=int, help='height in px of the tallest figure on the phone')
    p.add_argument('--selftest', action='store_true')
    o = p.parse_args()
    if o.selftest:
        sys.exit(selftest())
    if not o.out or not (o.wide or o.tall or o.figures):
        p.error('give the file to write, and at least one of --wide, --tall and --figures')
    if o.height is not None and o.height < 1:
        p.error('--height must be at least 1')
    wide, tall = (check_art.load(f) if f else None for f in (o.wide, o.tall))
    sheet = build(wide, tall, [figure(f) for f in o.figures], o.height)
    o.out.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(o.out, quality=88)
    print(f'{sheet.width}x{sheet.height} -> {o.out}')
