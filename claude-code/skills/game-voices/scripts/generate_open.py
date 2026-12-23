#!/usr/bin/env python3
"""Voices with open models. Adapted from the two scripts we ran on a free Colab CPU for our sample scene.
This merged version has not been run end to end: check the model pages if an import has changed.

  pip install qwen-tts soundfile && python3 generate_open.py design scene.json voices/
  (new environment)  pip install chatterbox-tts soundfile && python3 generate_open.py speak scene.json voices/ clips/

Each cast member in scene.json needs "voice_description" and "voice_sample" (a neutral sentence of 6-10 s).
Listen to voices/<who>_<seed>.wav, keep your favourite and rename it voices/<who>.wav before 'speak'.
Licences: Qwen3-TTS Apache-2.0, Chatterbox MIT (it adds an inaudible watermark: leave it there)."""
import json, pathlib, sys


def design(scene, voices):
    import soundfile, torch
    from qwen_tts import Qwen3TTSModel
    model = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign",
                                          device_map="cuda" if torch.cuda.is_available() else "cpu", dtype=torch.bfloat16)
    voices.mkdir(parents=True, exist_ok=True)
    for seed in range(1, 5):
        for who, c in scene["cast"].items():
            torch.manual_seed(seed)
            audio, rate = model.generate_voice_design(text=c["voice_sample"], language=scene.get("model_language", "Spanish"),
                                                      instruct=c["voice_description"], max_new_tokens=220)
            soundfile.write(voices / f"{who}_{seed}.wav", audio[0], rate)
            print(who, seed, flush=True)


def speak(scene, voices, clips):
    import soundfile, torch
    from chatterbox.mtl_tts import ChatterboxMultilingualTTS
    # We loaded the Castilian pack (ResembleAI/Chatterbox-Multilingual-es-es) by hand; this is the general model.
    model = ChatterboxMultilingualTTS.from_pretrained(device="cuda" if torch.cuda.is_available() else "cpu")
    clips.mkdir(parents=True, exist_ok=True)
    for who in scene["cast"]:
        model.prepare_conditionals(str(voices / f"{who}.wav"), exaggeration=0.5)
        for line in (l for l in scene["lines"] if l["who"] == who):
            torch.manual_seed(int(line.get("seed", 1)))
            wav = model.generate(line["text"], scene["language"][:2], exaggeration=line.get("emotion", 0.5), cfg_weight=0.5, temperature=0.7)
            soundfile.write(clips / f"{line['id']}.wav", wav.squeeze().cpu().numpy(), model.sr)
            print(line["id"], flush=True)


if __name__ == "__main__":
    mode, args = (sys.argv[1], [pathlib.Path(a) for a in sys.argv[2:]]) if len(sys.argv) > 1 else ("", [])
    if (mode, len(args)) not in {("design", 2), ("speak", 3)}:
        raise SystemExit(__doc__)
    data = json.loads(args[0].read_text(encoding="utf-8"))
    design(data, args[1]) if mode == "design" else speak(data, *args[1:])
