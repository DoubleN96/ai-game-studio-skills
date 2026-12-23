#!/usr/bin/env python3
"""Join the chosen clips of a dialogue scene: trim, level, pause, limit. Needs ffmpeg and numpy.

  python3 assemble.py scene.json out/name [clips_dir]
  -> out/name.mp3, out/name.vtt (subtitles) and out/name.json (who speaks, from when to when)

scene.json = {"title", "clips": "folder", "lines": [{"id", "who", "text", "pause_ms": silence before it,
  "gain_db": intention, whisper -2 / shout +2, "file": optional (default <id>.mp3, or <id>.wav if there is no mp3), "from"/"to": optional cut in s}],
  "tune": {"who": semitones}}   # pitch change, start with 1 or 2"""
import json, pathlib, re, subprocess, sys
import numpy as np

SR, FRAME = 48000, 480          # 10 ms frames
VOICE_DB, LUFS, CEILING = -20.0, -16.0, 0.8


def ffmpeg(args, data=None):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-y", *map(str, args)], input=data, capture_output=True)
    if r.returncode:
        raise SystemExit("ffmpeg failed: " + r.stderr.decode()[-400:])
    return r


def read(path, a=0, b=None, semitones=0):
    if not path.exists():
        raise SystemExit(f"Missing clip: {path}")
    f = "highpass=f=70" + (f",rubberband=pitch={2 ** (semitones / 12)}:formant=shifted" if semitones else "")
    cut = ["-ss", a] + (["-to", b] if b else [])
    raw = ffmpeg(["-v", "error", "-i", path, *cut, "-af", f, "-ac", 1, "-ar", SR, "-f", "f32le", "-"]).stdout
    return np.frombuffer(raw, np.float32).copy()


def clip(folder, line):
    if "file" in line:
        return folder / line["file"]
    mp3, wav = (folder / (line["id"] + ext) for ext in (".mp3", ".wav"))
    return wav if wav.exists() and not mp3.exists() else mp3


def loudness(x):
    m = len(x) // FRAME
    return 20 * np.log10(np.sqrt((x[:m * FRAME].reshape(m, FRAME) ** 2).mean(1)) + 1e-9)


def trim(x):
    d = loudness(x)
    on = np.where(d > d.max() - 38)[0]
    x = x[max(0, on[0] * FRAME - 1440):(on[-1] + 1) * FRAME + 3840].copy()   # 30 ms before, 80 ms after
    x[:240] *= np.linspace(0, 1, 240)
    x[-2400:] *= np.linspace(1, 0, len(x[-2400:]))
    return x


def level(x, gain_db=0):
    d = loudness(x)
    d = d[d > d.max() - 20]                                # only while the voice is active
    active = 10 * np.log10((10 ** (d / 10)).mean())
    return x * 10 ** ((VOICE_DB - active + gain_db) / 20)


def measure(path):
    log = ffmpeg(["-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"]).stderr.decode().split("Summary:")[1]
    return float(re.search(r"I:\s+(-?[\d.]+)", log)[1]), float(re.search(r"Peak:\s+(-?[\d.]+)", log)[1])


def stamp(t):
    return f"{int(t // 3600):02}:{int(t % 3600 // 60):02}:{t % 60:06.3f}"


def main(scene_path, out, clips=None):
    scene_path, out = pathlib.Path(scene_path), pathlib.Path(out)
    scene = json.loads(scene_path.read_text(encoding="utf-8"))
    clips = pathlib.Path(clips) if clips else scene_path.parent / scene["clips"]
    parts, cues, n = [np.zeros(int(0.4 * SR))], [], int(0.4 * SR)
    for l in scene["lines"]:
        gap = int(l.get("pause_ms", 500) / 1000 * SR)
        x = read(clip(clips, l), l.get("from", 0), l.get("to"), scene.get("tune", {}).get(l["who"], 0))
        x = level(trim(x), l.get("gain_db", 0))
        parts += [np.zeros(gap), x]
        n += gap
        cues.append({"id": l["id"], "who": l["who"], "text": l["text"], "start": round(n / SR, 2), "end": round((n + len(x)) / SR, 2)})
        n += len(x)
    voice = np.concatenate(parts + [np.zeros(int(0.9 * SR))]).astype(np.float32)
    out.parent.mkdir(parents=True, exist_ok=True)
    raw, mp3, gain = ["-f", "f32le", "-ar", SR, "-ac", 1, "-i", "-"], out.with_suffix(".mp3"), 0.0
    for _ in range(3):                                      # fixed gain + limiter, corrected with the real measure
        ffmpeg([*raw, "-af", f"volume={gain}dB,aresample=192000,alimiter=limit={CEILING}:attack=2:release=60:level=false,aresample={SR}",
                "-map_metadata", -1, "-metadata", "comment=AI-generated voices", "-b:a", "128k", mp3], voice.tobytes())
        lufs, peak = measure(mp3)
        gain += LUFS - lufs
    out.with_suffix(".json").write_text(json.dumps(cues, ensure_ascii=False, indent=1), encoding="utf-8")
    out.with_suffix(".vtt").write_text("WEBVTT\n\n" + "\n".join(
        f"{stamp(c['start'])} --> {stamp(c['end'])}\n<v {c['who']}>{c['text']}\n" for c in cues), encoding="utf-8")
    print(f"{mp3}: {len(voice) / SR:.1f} s, {lufs} LUFS, peak {peak} dBFS, {len(cues)} lines")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    main(*sys.argv[1:4])
