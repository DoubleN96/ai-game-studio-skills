#!/usr/bin/env python3
"""Sheet on flat green or magenta from an image model -> clean game sprites. Needs Pillow and numpy.
The background colour is read from the corners of the sheet.

  python3 sheet_to_sprites.py sheet.png out/ --grid 4x2 --height 64 --colors 28 --ms 140,120,120,160,50,90,120,140
  -> out/strip.png (all frames, feet on the same line), out/silhouettes.png, out/preview.gif"""
import argparse, pathlib
import numpy as np
from PIL import Image


SCREENS = {"green": ([1], [0, 2]), "magenta": ([0, 2], [1])}           # channels that shine, channels that do not


def excess(a, screen):
    """How bright the screen colour is, and how much it stands out over the other channels."""
    lit, dark = SCREENS[screen]
    bright = a[..., lit].min(-1)
    return bright, bright - a[..., dark].max(-1)


def find_screen(sheet):
    a = np.asarray(sheet.convert("RGB")).astype(int)
    corners = np.array([np.median(c.reshape(-1, 3), axis=0) for c in (a[:8, :8], a[:8, -8:], a[-8:, :8], a[-8:, -8:])])
    for screen in SCREENS:
        bright, over = excess(corners, screen)
        if ((bright > 90) & (over > 45)).sum() >= 3:
            return screen
    raise SystemExit("The corners are not flat green (#00FF00) or magenta (#FF00FF): ask for the sheet again with one of them")


def cut(cell, screen, keep_spill=False):
    a = np.asarray(cell.convert("RGB")).astype(int)
    bright, over = excess(a, screen)
    solid = ~((bright > 90) & (over > 45))
    if not keep_spill:                                                 # the screen stains the outline
        a[..., SCREENS[screen][0]] -= np.maximum(over, 0)[..., None]
    return np.dstack([a, solid * 255]).astype(np.uint8), solid


def shrink(rgba, scale):
    """Each small pixel takes the middle colour of its block, so there are no blurry edges."""
    h, w = (max(1, round(n * scale)) for n in rgba.shape[:2])
    ys, xs = np.linspace(0, rgba.shape[0], h + 1).astype(int), np.linspace(0, rgba.shape[1], w + 1).astype(int)
    out = np.zeros((h, w, 4), np.uint8)
    for y in range(h):
        for x in range(w):
            block = rgba[ys[y]:max(ys[y] + 1, ys[y + 1]), xs[x]:max(xs[x] + 1, xs[x + 1])].reshape(-1, 4)
            solid = block[block[:, 3] > 0]
            if len(solid) * 2 >= len(block):
                out[y, x] = [*np.median(solid[:, :3], axis=0), 255]
    return out


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("sheet"); p.add_argument("out", type=pathlib.Path)
    p.add_argument("--grid", default="4x2"); p.add_argument("--height", type=int, default=64)
    p.add_argument("--colors", type=int, default=28); p.add_argument("--ms", default="120")
    p.add_argument("--keep-spill", action="store_true", help="do not clean the background tint from the figure")
    o = p.parse_args()
    cols, rows = map(int, o.grid.split("x"))
    sheet = Image.open(o.sheet)
    screen = find_screen(sheet)
    W, H = sheet.width // cols, sheet.height // rows
    cells = [cut(sheet.crop((c * W, r * H, (c + 1) * W, (r + 1) * H)), screen, o.keep_spill) for r in range(rows) for c in range(cols)]
    if not all(s.any() for _, s in cells):
        raise SystemExit("A cell is empty: check --grid")
    if max(s.mean() for _, s in cells) > 0.9:
        raise SystemExit(f"A cell is almost all figure: the {screen} background is not flat, or --grid is wrong")
    boxes = [(np.where(s.any(1))[0], np.where(s.any(0))[0]) for _, s in cells]
    scale = o.height / (boxes[0][0][-1] - boxes[0][0][0] + 1)          # frame 1 stands at the real height
    small = [shrink(a[y[0]:y[-1] + 1, x[0]:x[-1] + 1], scale) for (a, _), (y, x) in zip(cells, boxes)]
    fh, fw = max(s.shape[0] for s in small) + 2, max(s.shape[1] for s in small) + 2
    strip = np.zeros((fh, fw * len(small), 4), np.uint8)
    for i, s in enumerate(small):                                      # feet on the same line, centred
        x = i * fw + (fw - s.shape[1]) // 2
        strip[fh - 1 - s.shape[0]:fh - 1, x:x + s.shape[1]] = s
    mask = strip[..., 3] > 0
    pixels = Image.fromarray(strip[mask][None, :, :3])                 # one palette for every frame
    strip[mask, :3] = np.asarray(pixels.quantize(o.colors, kmeans=4, dither=Image.Dither.NONE).convert("RGB"))[0]
    o.out.mkdir(parents=True, exist_ok=True)
    Image.fromarray(strip).save(o.out / "strip.png", optimize=True)
    shadow = np.zeros_like(strip); shadow[mask] = [28, 20, 48, 255]
    Image.fromarray(shadow).save(o.out / "silhouettes.png", optimize=True)
    ms = [int(m) for m in o.ms.split(",")]
    ms = ms if len(ms) == len(small) else [ms[0]] * len(small)
    frames = []
    for i in range(len(small)):
        bg = Image.new("RGBA", (fw, fh), "#4b4568"); bg.alpha_composite(Image.fromarray(strip[:, i * fw:(i + 1) * fw]))
        frames.append(bg.convert("RGB").resize((fw * 4, fh * 4), Image.Resampling.NEAREST))
    frames[0].save(o.out / "preview.gif", save_all=True, append_images=frames[1:], duration=ms, loop=0)
    print(f"{len(small)} frames of {fw}x{fh}, {len(np.unique(strip[mask, :3], axis=0))} colours, {screen} background -> {o.out}/")


if __name__ == "__main__":
    main()
