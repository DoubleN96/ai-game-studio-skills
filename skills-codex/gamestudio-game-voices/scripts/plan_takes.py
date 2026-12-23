#!/usr/bin/env python3
"""Turn a cast + context lines into timed takes, and write the prompt for each one.

  python3 plan_takes.py takes.json [out_dir]     # writes out_dir/<take>.txt and out_dir/plan.json

takes.json = {"language": "...", "cast": {"mara": {"voice": "VOICE_ID or name", "description": "..."}},
              "takes": [{"id", "who", "direction", "pace": letters per second, "gap": seconds,
                         "lines": [...], "keep": [indexes of the lines you will use]}]}
Timing matters: with too much time the voice stretches the line, with too little it rushes."""
import json, pathlib, sys

CAPTION = ("Clean, dry, close studio recording for a dramatic game. One speaker: {direction}. {language}. "
           "Natural film acting, spoken to a real person, never read aloud. No music, no noise, no reverb.")


def timed(lines, pace=14, gap=0.8, start=0.4):
    out, t = [], start
    for text in lines:
        length = 0.35 + len(text) / pace
        out.append({"start": round(t, 1), "end": round(t + length, 1), "text": text})
        t += length + gap
    return out, round(t + 0.2, 1)


def plan(data):
    result = []
    for take in data["takes"]:
        who = data["cast"][take["who"]]
        lines, seconds = timed(take["lines"], take.get("pace", 14), take.get("gap", 0.8))
        bad = [k for k in take.get("keep", []) if not 0 <= k < len(lines)]
        if bad:
            raise SystemExit(f"{take['id']}: 'keep' points at lines that do not exist: {bad}")
        result.append({"id": take["id"], "who": take["who"], "voice": who["voice"], "seconds": seconds, "lines": lines,
                       "keep": take.get("keep", []),
                       "caption": CAPTION.format(direction=take.get("direction", who["description"]), language=data["language"])})
    return result


def prompt(take):
    script = "\n".join(f'{l["start"]}-{l["end"]}: {l["text"]}' for l in take["lines"])
    return (f"Use the Sound plugin. Make ONE extend_audio call. Do not create voices, buy credits or retry.\n"
            f"voice_id: {take['voice']}\nseconds: {take['seconds']}\ntranscript_mode: transcript\n"
            f"caption.description: {take['caption']}\n"
            f"transcript (start-end: words; do not change a single letter):\n{script}\n"
            f"When it finishes, give me the link to the WAV. If anything asks for payment or approval, stop and tell me.\n")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    out = pathlib.Path(sys.argv[2] if len(sys.argv) > 2 else "takes")
    out.mkdir(parents=True, exist_ok=True)
    takes = plan(json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")))
    (out / "plan.json").write_text(json.dumps(takes, ensure_ascii=False, indent=1), encoding="utf-8")
    for t in takes:
        (out / f"{t['id']}.txt").write_text(prompt(t), encoding="utf-8")
        print(f"{t['id']}: {t['seconds']} s, {len(t['lines'])} lines -> {out / (t['id'] + '.txt')}")
