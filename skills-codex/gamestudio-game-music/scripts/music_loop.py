#!/usr/bin/env python3
"""Measure music for a game and cut a seamless loop from it. Needs numpy and ffmpeg.

  music_loop.py measure --bpm 92 take1.wav take2.wav     tempo, how steady the beat is, notes, loudness
  music_loop.py loop --bpm 92 song.wav out/song.m4a      best loop, whole bars long, at -16 LUFS
      --start 2 20 --end 100 117   seconds where the loop may start and end (default: first and last third)
      --bar 4                      beats in a bar
      --fade 0.25                  cross-fade in seconds
  music_loop.py test                                     checks itself on a made-up tune

--bpm is the tempo you asked the generator for: the real one is searched within 3 % of it.
`loop` prints the line for your sound data. Play it with loopStart and loopEnd: the file goes on 0.4 s
after the end of the loop, so the padding that AAC adds does no harm.
"""
import argparse, json, re, subprocess, sys
from pathlib import Path
import numpy as np

SR, HOP, WIN, TAIL, LUFS = 48000, 480, 4096, .4, -16.0
FPS = SR / HOP                                     # 100 measurements a second
NAMES = 'C C# D Eb E F F# G Ab A Bb B'.split()
RAW = ['-f', 'f32le', '-ar', str(SR), '-ac', '2']


def ff(args, data=None):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-y', *args], input=b'' if data is None else data, capture_output=True)
    if r.returncode:
        sys.exit(r.stderr.decode()[-1500:])
    return r


def load(path):
    return np.frombuffer(ff(['-i', str(path), *RAW, '-']).stdout, np.float32).reshape(-1, 2)


def features(x):
    """per 10 ms: loudness in 48 bands, strength of the 12 notes, and how much starts at that moment"""
    m, w, f = x.mean(1), np.hanning(WIN), np.fft.rfftfreq(WIN, 1 / SR)
    band = np.digitize(f, np.geomspace(60, 9000, 49))
    # below 250 Hz the notes are closer together than this window can tell apart
    note = np.where((f > 250) & (f < 2500), np.round(69 + 12 * np.log2(np.maximum(f, 1) / 440)).astype(int) % 12, 12)
    n = (len(m) - WIN) // HOP
    bands, notes = np.zeros((n, 48)), np.zeros((n, 12))
    for i in range(n):
        s = np.abs(np.fft.rfft(m[i * HOP:i * HOP + WIN] * w))
        bands[i], notes[i] = np.bincount(band, s, 50)[1:49], np.bincount(note, s * s, 13)[:12]
    bands = np.log1p(bands * 4)
    on = np.r_[0, np.maximum(0, np.diff(bands, axis=0)).sum(1)]
    return bands, np.sqrt(notes), on - np.convolve(on, np.ones(101) / 101, 'same')


def pulse(on, bpm):
    """complex pulse of the song at that tempo: its size is the strength, its angle the place of the beat"""
    return (on * np.exp(-2j * np.pi * np.arange(len(on)) / FPS * bpm / 60)).sum()


def tempo(on, asked):
    """real tempo, second of the first beat, and how far the beat walks from an even grid (ms)"""
    bpm = max(np.arange(asked * .97, asked * 1.03, .01), key=lambda b: abs(pulse(on, b)))
    beat = 60 / bpm
    first = -np.angle(pulse(on, bpm)) / (2 * np.pi) * beat % beat
    step, span = int(8 * FPS), int(10 * FPS)
    p = [pulse(np.r_[np.zeros(i), on[i:i + span]], bpm) for i in range(0, max(1, len(on) - span), step)]
    r = abs(np.mean([z / (abs(z) + 1e-9) for z in p]))              # 1: every part agrees where the beat is
    return float(bpm), float(first), float(np.sqrt(-2 * np.log(max(min(r, 1), 1e-9))) / (2 * np.pi) * beat * 1000)


def loudness(x):
    e = ff([*RAW, '-i', '-', '-af', 'ebur128=peak=true', '-f', 'null', '-'], x.astype(np.float32).tobytes()).stderr.decode()
    e = e[e.rindex('Summary'):]
    return tuple(float(re.search(k + r':\s+(-?[\d.]+)', e)[1]) for k in ('I', 'Peak'))


def find_loop(bands, notes, on, bpm, bar, start, end, fade):
    """the two most alike moments, a whole number of bars apart: compares 1.5 s before and 2.5 s after each"""
    z = np.c_[(bands - bands.mean(0)) / (bands.std() + 1e-6), 2 * (notes / (notes.max(1, keepdims=True) + 1e-6) - .4)]
    around, length, best = np.arange(-int(1.5 * FPS), int(2.5 * FPS), 4), bar * 60 / bpm, None
    for a in np.arange(max(start[0], fade + .05), start[1], .04):
        ia = int(round(a * FPS))
        for bars in range(max(1, int(np.ceil((end[0] - a) / length))), int((end[1] - a) / length) + 1):
            ib = int(round((a + bars * length) * FPS))
            w = around[(ia + around >= 0) & (ib + around < len(z))]
            if len(w) < 60:
                continue
            p, q = z[ia + w], z[ib + w]
            alike = (p * q).sum() / np.sqrt((p * p).sum() * (q * q).sum())
            score = alike + .03 * min(on[ia], on[ib]) / on.max()     # rather on a beat
            if best is None or score > best[0]:
                best = (score, float(alike), float(a), float(a + bars * length), bars)
    if best is None:
        sys.exit('No whole number of bars fits between --start and --end. Widen them.')
    return best[1:]


def cut(x, a, b, fade):
    """the end of the loop melts into what comes before its start, so the jump lands on the same sound"""
    i, j, n = round(a * SR), round(b * SR), round(fade * SR)
    y = np.concatenate([x[:j], x[i:i + int(TAIL * SR)]])
    t = np.linspace(0, np.pi / 2, n, dtype=np.float32)[:, None]
    y[j - n:j] = x[j - n:j] * np.cos(t) + x[i - n:i] * np.sin(t)
    return y


def level(y):
    """one gain for the whole file, so the seam does not pump, and a limiter for the peaks"""
    gain = LUFS - loudness(y)[0]
    for _ in range(2):                                              # the limiter eats a little: correct once
        z = (y * 10 ** (gain / 20)).astype(np.float32).tobytes()
        out = np.frombuffer(ff([*RAW, '-i', '-', '-af', 'alimiter=limit=0.8:level=disabled:latency=1', *RAW, '-'], z).stdout, np.float32).reshape(-1, 2)
        got = loudness(out)
        gain += LUFS - got[0]
    return out, got


def measure(files, asked):
    for f in files:
        x = load(f)
        _, notes, on = features(x)
        bpm, _, drift = tempo(on, asked)
        top = ' '.join(NAMES[i] for i in np.argsort(-notes.sum(0))[:5])
        i, peak = loudness(x)
        print(f'{Path(f).name}: {len(x) / SR:.1f} s, {bpm:.2f} bpm, beat walks {drift:.0f} ms, notes {top}, {i:.1f} LUFS, peak {peak:.1f} dB')


def loop(src, dst, o):
    x = load(src)
    sec = len(x) / SR
    bands, notes, on = features(x)
    bpm, first, _ = tempo(on, o.bpm)
    start, end = o.start or (1, sec / 3), o.end or (sec * 2 / 3, sec - 3)
    alike, a, b, bars = find_loop(bands, notes, on, bpm, o.bar, start, (end[0], min(end[1], sec - .1)), o.fade)
    y, (i, peak) = level(cut(x, a, b, o.fade))
    Path(dst).parent.mkdir(parents=True, exist_ok=True)
    ff([*RAW, '-i', '-', '-map_metadata', '-1', *(['-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart'] if dst.endswith('.m4a') else []), dst], y.tobytes())
    print(f'{bars} bars, likeness {alike:.2f} (1 = identical), {i:.1f} LUFS, peak {peak:.1f} dB, {b * SR * 8 / 2 ** 20:.0f} MB once decoded', file=sys.stderr)
    print(json.dumps({'file': Path(dst).name, 'bpm': round(bpm, 2), 'beat': round(first, 3), 'loop': [round(a, 4), round(b, 4)]}))


def test():
    """eight bars at 121 bpm that repeat four times: it must find the tempo and a loop of 8, 16 or 24 bars"""
    beat, t = 60 / 121, np.arange(int(SR * 64 * 60 / 121 * 2)) / SR
    n = (t / beat).astype(int)
    hz = 220 * 2 ** (np.array([0, 3, 7, 5, 8, 2, 10, 12])[n // 4 % 8] / 12)
    x = np.sin(2 * np.pi * hz * t) * np.exp(-5 * (t % beat)) * .3
    x = np.repeat(x[:, None], 2, 1).astype(np.float32)
    bands, notes, on = features(x)
    bpm, _, drift = tempo(on, 120)
    alike, a, b, bars = find_loop(bands, notes, on, bpm, 4, (2, 12), (30, 60), .25)
    assert abs(bpm - 121) < .1 and drift < 15, (bpm, drift)
    assert bars % 8 == 0 and alike > .9, (bars, alike)
    y = cut(x, a, b, .25)
    i, j = round(a * SR), round(b * SR)
    assert abs(y[j - 1] - x[i - 1]).max() < .01 and np.array_equal(y[j:j + 100], x[i:i + 100])
    assert abs(level(y)[1][0] - LUFS) < .5
    print('ok')


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('do', choices=['measure', 'loop', 'test'])
    p.add_argument('files', nargs='*')
    p.add_argument('--bpm', type=float)
    p.add_argument('--bar', type=int, default=4)
    p.add_argument('--fade', type=float, default=.25)
    p.add_argument('--start', type=float, nargs=2)
    p.add_argument('--end', type=float, nargs=2)
    o = p.parse_intermixed_args()
    if o.do == 'test':
        test()
    elif not o.bpm or not o.files or (o.do == 'loop' and len(o.files) != 2):
        p.error('give --bpm and the files')
    elif o.do == 'measure':
        measure(o.files, o.bpm)
    else:
        loop(*o.files, o)
