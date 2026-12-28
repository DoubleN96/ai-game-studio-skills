---
name: gamestudio-animate-2d
description: "Turn one approved master still into a character's whole animated sprite set: one image-to-video clip per action (idle, walk, run, attack, jump, hurt, cast), all from that still, then gate, key, register, loop or retime, finish and package fixed-canvas frames with engine metadata. The QA re-makes only the broken frame (foot-slide, changed weapon, stray pixels). Without a video tool, animate a finished pixel sprite from painted key frames. Use for character and creature animation. Not for first making the master or FX sheets (sprite-2d), maps (map-2d) or code-drawn animation (code-art-2d)."
argument-hint: "[character with an approved master] or [a supplied clip to process]"
user-invocable: true
allowed-tools: Read, Glob, Grep, Write, Edit, Bash, Agent, AskUserQuestion
model: sonnet
---

# Animate 2D

> Method ported from [agent-sprite-forge](https://github.com/0x0funky/agent-sprite-forge)
> by 0x0funky (MIT). See [NOTICE.md](https://github.com/DoubleN96/ai-game-studio-skills/blob/main/NOTICE.md).
> The original's Python scripts are not included here. The agent does those steps with its own code (Pillow, FFmpeg), or you install the original.

An approved still sets identity and geometry, a video model supplies motion, and
deterministic steps prepare it for the engine. Video is not promised to be
smaller, seamless or cheaper than sheets.

If no argument is given, explain usage and stop:
> Usage: `/animate-2d [character]` once its master still is approved via `/sprite-2d`, or `/animate-2d [clip.mp4]` to process a supplied clip.

## Use when

- Animating a character or creature: every action comes from **one** approved
  master still, one clip per action.
- Idle breathing, walks, runs, attacks, casts, hair, capes, creatures.
- A supplied clip must become transparent, registered, looped frames.

## Do not use when

- Making the master or FX/icon/prop sheets: [sprite-2d](../gamestudio-sprite-2d/SKILL.md).
- A still scene with water/fire/mist: [map-2d](../gamestudio-map-2d/SKILL.md).
- Code-drawn animation the user asked for: [code-art-2d](../gamestudio-code-art-2d/SKILL.md).

## The video generator

You need an **image-to-video** tool or CLI
(`.claude/docs/2d-image-generation.md`).
If none exists, take the **painted key-frames** route below instead, or fall back
to [code-art-2d](../gamestudio-code-art-2d/SKILL.md). Record the source and name it. Generating
clips can cost money or quota: say how many and ask first.

## A whole set from one still

Default actions: `idle, walk, run, attack, jump, hurt`. For each action:

1. **Plan**: read `master.json`; write a motion prompt beginning "The same
   &lt;identity&gt;…", the negatives and the numeric gates. Jump gets headroom; idle and
   attack pin the end frame back to the master. Keep every action's body height
   from the master's rest pose.
2. **Generate** the clip from the master (as the reference image) plus the prompt.
3. **Gate (numeric)**: area in range, feet planted, identity kept, no zoom, no
   turning around, no edge touch, no new background objects, motion present, end
   pose, no colour bleed, one-shot timing. Up to 3 takes; each retake carries the
   fix clause for the gate that failed. If every take fails, keep the best usable
   window.
4. **Key** with a soft matte (same keying across a character's clips); protect any
   design colour near the key.
5. **Register** to the master (one fixed transform per clip; lock feet for walks,
   fx profile for spell/hit effects).
6. **Loop or retime**: walks/runs/idles pick a cycle by measurement, not by eye,
   then confirm by eye (walks never ping-pong). Attacks/casts retime to their
   impact and hold (e.g. attack ~0.7 s with the hit at 40%).
7. **Finish** (HD default; pixel or hi-bit on request), with a colour lock to the
   master for HD and pixel.
8. **Package** fixed-canvas frames plus `animation.json`, a poster and a PNG
   fallback; transparent WebM and a packed MP4 (RGB left, alpha right) are optional
   transports.

Resume safely: nothing is generated twice.

## Self-repairing QA (re-make only the broken frame)

Numeric QA and your own eyes find the fault; you re-make **only** what broke, not
the whole clip:

- **A tear in a fast strike frame** (hands or weapon smear): mark just those
  frames, have the model paint those key drawings again, and drop them back into
  place. The good frames are untouched.
- **A changed weapon, a covered face, stray text, a turn-around**: reject the take
  with the matching fix clause (`weapon-shape`, `face-visible`, `no-text`,
  `never-turn`) and regenerate that action only.
- **Foot-slide** on a walk: re-measure the stride and re-pick the loop; a border
  touch means regenerate, never pad.
- **Stray pixels / specks**: lone-pixel cleanup that keeps eyes; report how many
  were removed.

## Painted key frames (no video model)

A finished pixel sprite moves without a clip: from the sprite and one sentence,
the image model paints the **key drawings** of a move and what lies between them;
read each back onto the sprite's own grid and palette, check, then join. Take this
route when there is no video model, when hands and weapon must not change, or on
four legs. A walk is built from a side/front/back view and its measured footfalls.

## Motion and geometry rules

- One clip, one action. The game owns translation, hit timing, damage, state.
- One fixed transform per clip; never crop or resize frames to their own alpha
  bounds (it pumps size and pins airborne feet). Never freeze the still's alpha
  over moving RGB.
- All actions of one character share one body height from the master's rest pose;
  never upscale a finished sprite.

## Acceptance

- Order: package, verify, validate. Inspect at game scale: face and silhouette
  stability, contact, moving alpha edges over light and dark, loop seam,
  readability.
- Keying claims quote the matte numbers and stay "needs visual review".
- Verify real device playback before claiming alpha or frame rate; compare bytes
  and decode cost before replacing sheets with video.
- Name the source that made each clip. Never call an action approved before you
  have looked at its contact sheet and final frames.
