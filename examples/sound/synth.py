#!/usr/bin/env python3
"""Make a music loop and four game sounds from nothing. Needs numpy.   python3 synth.py out/"""
import pathlib, sys, wave
import numpy as np

SR = 44100
rng = np.random.default_rng(7)


def note(n):                                       # MIDI number -> Hz
    return 440 * 2 ** ((n - 69) / 12)


def tone(freq, seconds, decay, harmonics=(1, .5, .25, .12)):
    t = np.arange(int(seconds * SR)) / SR
    phase = 2 * np.pi * np.cumsum(np.broadcast_to(freq, t.shape)) / SR
    wave_ = sum(a * np.sin(phase * (k + 1)) for k, a in enumerate(harmonics))
    return wave_ * np.exp(-t / decay) * np.minimum(1, t / .004)


def noise(seconds, decay, smooth=1):
    x = rng.uniform(-1, 1, int(seconds * SR))
    return np.convolve(x, np.ones(smooth) / smooth, "same") * np.exp(-np.arange(len(x)) / SR / decay)


def mix(length, *parts):                           # (start in s, sound, volume); tails wrap around so the loop has no seam
    out = np.zeros(int(length * SR))
    for start, x, vol in parts:
        np.add.at(out, (int(start * SR) + np.arange(len(x))) % len(out), x * vol)
    return out


def save(path, x, peak=.8):
    x = np.tanh(x / np.abs(x).max() * 1.2)
    data = (x / np.abs(x).max() * peak * 32767).astype("<i2")
    with wave.open(str(path), "wb") as f:
        f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes(data.tobytes())
    print(f"{path}: {len(x) / SR:.2f} s")


def sweep(a, b, seconds):
    return a * (b / a) ** np.linspace(0, 1, int(seconds * SR))


def loop(bpm=112):
    beat, parts = 60 / bpm, []
    for bar, root in enumerate((57, 53, 48, 55)):  # Am F C G
        minor, at = bar == 0, bar * 4 * beat
        chord = (root, root + (3 if minor else 4), root + 7, root + 12)
        for k in range(8):
            parts.append((at + k * beat / 2, tone(note(chord[(k * 3) % 4] + 12), .5, .16), .22))
        for k in (0, 1.5, 2.5):
            parts.append((at + k * beat, tone(note(root - 12), .6, .3, (1, .3)), .5))
        for k in range(4):
            parts.append((at + k * beat, tone(sweep(120, 45, .2), .2, .07, (1,)), .8 if k % 2 == 0 else 0))
            parts.append((at + (k + .5) * beat, noise(.05, .015), .12))
            if k % 2:
                parts.append((at + k * beat, noise(.18, .05, 3), .4))
    return mix(16 * beat, *parts)


def hit():                                         # click + body + tail: the three layers of a good hit
    return mix(.6, (0, noise(.02, .006), .7), (0, tone(sweep(210, 45, .3), .3, .09, (1, .3)), 1), (.01, noise(.5, .12, 12), .9))


if __name__ == "__main__":
    out = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "sounds")
    out.mkdir(parents=True, exist_ok=True)
    save(out / "loop.wav", loop(), .6)
    save(out / "hit.wav", hit())
    save(out / "coin.wav", mix(.4, (0, tone(note(83), .1, .05), .6), (.07, tone(note(88), .33, .1), .8)))
    save(out / "jump.wav", tone(sweep(260, 620, .16), .16, .08, (1, .2)))
    save(out / "error.wav", mix(.35, (0, tone(note(52), .15, .06), .8), (.13, tone(note(47), .2, .08), .8)))
