# AI Game Studio Skills

[Español](LEEME.md) · **[The web](https://doublen96.github.io/ai-game-studio-skills/en/)** · [Play our games](https://stratomai.com/en/games) · [Gallery](GALLERY.md) · [Tutorials](#tutorials)

![Clips from our games: a pixel art village, a giant bell finisher, a lighthouse crab, sliced gummies and a one in 769,231 catch](docs/img/hero.gif)

**A game studio made of AI agents, and everything we learned using it.** 49 agents, 159 skills and eleven step-by-step tutorials, for Claude Code and Codex. Free and open.

You bring the idea and the taste. The agents design, write code, draw, test and argue with each other.

<p>
<a href="https://stratomai.com/juegos/marea-chispa/jugar/"><img src="gallery/marea-chispa/02.webp" width="120" alt="Marea Chispa: a jellyfish surrounded by elite enemies"></a>
<a href="https://stratomai.com/juegos/gomi-asedio/jugar/"><img src="gallery/gomi-asedio/02.webp" width="120" alt="Gomi Asedio: a giant gummy boss over a cake"></a>
<a href="https://stratomai.com/juegos/chispa-abisal/jugar/"><img src="gallery/chispa-abisal/02.webp" width="120" alt="Chispa Abisal: a secret rainbow jellyfish, one in 111,112"></a>
<a href="https://stratomai.com/juegos/prototipos/bolas-de-feria/"><img src="gallery/bolas-de-feria/04.webp" width="120" alt="Bolas de Feria: a supernova fills the fairground stall"></a>
<a href="https://stratomai.com/juegos/prototipos/aaa-1/"><img src="gallery/maralta/05.webp" width="120" alt="Maralta: the open heart of the lighthouse crab"></a>
<a href="https://stratomai.com/juegos/zarpitas/jugar/"><img src="gallery/zarpitas/cover.webp" width="120" alt="Zarpitas: an orange cat runs along the harbour wall"></a>
</p>

Click one and play. They run in the browser, with no sign-up. [See all the screenshots](GALLERY.md).

## Play the ideas

[The web of this repository](https://doublen96.github.io/ai-game-studio-skills/en/) is an instruction booklet you can play. It has twelve mechanics with a switch to feel the difference, 40 games and films to study, how we make art and stories, and a search for every skill and agent.

## Hear it: four characters, one dinner

We wrote four people, gave each one a voice and sat them at a table.

- ["Twelve Plates"](examples/voice-scene/doce-platos-open.mp3), made with open models. MP3, 43 seconds. GitHub may download it instead of playing it.
- [How to make yours](docs/en/01-voices.md), and see it with portraits and subtitles

It is in Spanish. All voices are made with AI, and nobody real was recorded or imitated. Before you sell something with voices, read [what we found about licences](docs/en/01-voices.md#6-before-you-sell-anything).

## Start here

You need [Claude Code](https://claude.com/claude-code) or [Codex](https://developers.openai.com/codex), and `git`.

**1. Get it**

```bash
git clone https://github.com/DoubleN96/ai-game-studio-skills.git
```

**2. Install it in a new project**

With Claude Code:

```bash
mkdir -p my-game/.claude
cp -r ai-game-studio-skills/claude-code/. my-game/.claude/
cp ai-game-studio-skills/CLAUDE.md ai-game-studio-skills/project.yaml my-game/
cp -r ai-game-studio-skills/project-docs my-game/docs
cd my-game && git init && claude
```

With Codex:

```bash
mkdir -p ~/.codex/skills my-game/.claude
cp -r ai-game-studio-skills/skills-codex/. ~/.codex/skills/
cp -r ai-game-studio-skills/claude-code/. my-game/.claude/
cp ai-game-studio-skills/project.yaml my-game/
cp -r ai-game-studio-skills/project-docs my-game/docs
cd my-game && git init && codex
```

**3. Ask for something small**

```text
/prototype a one-finger game where a cat catches falling fish.
One HTML file, no libraries, playable in 30 seconds. Portrait phone screen.
```

It asks you a few questions and writes a one-page summary before it builds. The first screen may suggest `/start`: you can leave that for later.

The `.claude` folder goes in both cases: the Codex skills use its scripts and guides.

In Codex: *"Use gamestudio-prototype to make…"*, and the same text.

**4. Play it.** Then say what you felt, not what to program: "the first fish takes too long", "I do not notice when I catch one". That is your job, and the best part.

For something bigger, go in this order: `/brainstorm` → `/quick-design` → `/scope-check` → `/prototype` → `/playtest-report`.

The Claude Code files include hooks, which are small scripts that run by themselves, and a list of allowed commands. Have a look at `claude-code/hooks/` and `claude-code/settings.json` before you install them, as with any tool. If your project already has a `.claude` folder, copy with care: these files can replace yours.

## Keep it up to date

In the folder of this repository:

```bash
git pull
bash tools/update.sh /path/to/my-game
```

It shows what changes and asks before it copies. It does not overwrite files that you edited, or remove old ones.

This is a copy and not a Claude Code plugin on purpose: most skills need the scripts and guides inside your project's `.claude` folder, and a plugin does not put them there.

Where each skill comes from is in [SOURCES.md](SOURCES.md). Once a week a [GitHub Action](.github/workflows/sources.yml) looks at the originals and opens an issue if they changed. Nothing is merged by itself: these are instructions that agents run, so someone reads them first.

## Tutorials

Each one has commands to copy and an example you can open. Tutorial 6 uses the voice scene. Install the [tools](#tools-for-the-tutorials) first.

| | You will make | Try it now |
|---|---|---|
| 1. [Voices](docs/en/01-voices.md) | Characters with a voice, who answer each other, with subtitles | [Scene](examples/voice-scene/) |
| 2. [Pixel characters](docs/en/02-pixel-characters.md) | From a personality card to an animated sprite | [Sheet and script](examples/pixel-character/) |
| 3. [Combat](docs/en/03-combat.md) | Hits you can feel, and finishers | [Hit lab](examples/hit-feel/) |
| 4. [Music and sound](docs/en/04-music-and-sound.md) | A loop and four effects from nothing | [Synthesiser](examples/sound/) |
| 5. [Multiplayer](docs/en/05-multiplayer.md) | Rooms with a four-letter code | [Relay](examples/relay/) |
| 6. [From web to APK](docs/en/06-web-to-apk.md) | Your game on Android | [Voice scene](examples/voice-scene/) |
| 7. [Agent review](docs/en/07-agent-review.md) | Players and critics who say no | [Smoke test](examples/playtest/) |
| 8. [Script review](docs/en/08-script-review.md) | Judges for the story and the dialogue, and our own scores | [Blind test](examples/dialogue-judge/) |
| 9. [Blender to Unreal](docs/en/09-blender-to-unreal.md) | One prop made by a script, measured, and a street with its real cost | [Stone bench](examples/blender-prop/) |
| 10. [From idea to scene](docs/en/10-from-idea-to-scene.md) | The plan of a story, a twist with its clues checked, and a scene | [Left Luggage](examples/game-story/left-luggage.md) and [The New Woman](examples/game-story/the-new-woman.md) |
| 11. [The art of a JRPG](docs/en/11-jrpg-art.md) | One character and one place, from the idea to a screen that reads on a phone | [Pictures to measure](docs/en/11-jrpg-art.md#3-the-character) |

Also: [how to write a strange story that people believe](docs/en/writing-craft.md), with films to study, [the same pixel art made with GPT, Gemini and code](docs/en/pixel-art-comparison.md), compared, and [how we animate one drawing with a skeleton](docs/en/animate-one-drawing.md), with the full prompts.

For trailers and animated scenes we have another open repository: [Make Your Own Anime Studio](https://github.com/DoubleN96/make-your-own-anime-studio).

### Tools for the tutorials

The commands are for a Mac or Linux terminal. On Windows, install [WSL](https://learn.microsoft.com/windows/wsl/install) and follow the Linux line.

```bash
brew install python ffmpeg                             # Mac, with Homebrew
sudo apt install python3 python3-venv ffmpeg           # Linux and WSL
```

Then, in a **new terminal**, so your agent stays open in the other one:

```bash
cd ai-game-studio-skills          # this repository, not your game
python3 -m venv .venv
source .venv/bin/activate         # repeat this line in each new terminal
pip install numpy pillow
```

Run every tutorial from that folder. Tutorials 5, 6 and 7 also need [Node](https://nodejs.org) 22.

## How our games were really made

The way of working is shared: small teams of agents, each with its own files, then others who play and complain. The tools change from game to game. **Not every game used the skills in this repository**, so here is what we could check in our notes and code:

| Game | Our skills | Art and sound |
|---|---|---|
| [Marea Chispa](https://stratomai.com/en/games/marea-chispa) | Yes, several | **Art:** Google Flow and code<br>**Sound:** Flow Music, for music and effects |
| [Chispa Abisal](https://stratomai.com/en/games/chispa-abisal) | Yes, for balance | **Art:** Google Flow<br>**Sound:** Mirli, Flow Music |
| [Zarpitas](https://stratomai.com/en/games/zarpitas) | In the build plan | **Art:** Google Flow<br>**Sound:** Our code, Mirli |
| [Arrecife Chispa](https://stratomai.com/juegos/prototipos/proto-1/) (prototype) | Yes | **Art:** Code<br>**Sound:** From Marea Chispa (Flow Music) |
| [Gomi Asedio](https://stratomai.com/en/games/gomi-asedio) | No record | **Art:** Google Flow<br>**Sound:** Our code, Mirli |
| [Bolas de Feria](https://stratomai.com/en/games/bolas-de-feria) | No record | **Art:** In code<br>**Sound:** Our code |
| [Pulse Ward](https://stratomai.com/en/games/pulse-ward) | No record | **Art:** In code<br>**Sound:** Our code |
| [Maralta](https://stratomai.com/en/games/maralta) | No record | **Art:** 3D in code, with three.js. Built by Claude Opus 5.6<br>**Sound:** Our code |
| [Your Legend](https://stratomai.com/en/games/your-legend) | No record | **Art:** Not shown here<br>**Sound:** Not checked |
| The other prototypes | No record | **Art:** Mixed<br>**Sound:** Mixed |

Most of the code was written by Codex and Claude Code. People chose the ideas, played, and threw a lot away.

## What is inside

```text
claude-code/    agents, skills, rules, hooks, scripts and guides (copy it to .claude/)
skills-codex/   the same skills for Codex, with the prefix gamestudio-
docs/           tutorials in English and Spanish, and the web (python3 docs/build.py makes it again)
examples/       small things that run
gallery/        screenshots
project-docs/   engine notes the skills read (copy it to docs/ in your game)
workflows/      a multi-agent template
```

New here: [`game-voices`](claude-code/skills/game-voices/SKILL.md), which takes you from the character card to the finished scene, and [`game-music`](claude-code/skills/game-music/SKILL.md), from a five-note motif to music that loops in the game. For the story, [`game-story`](claude-code/skills/game-story/SKILL.md) goes from a small idea to a plan and its first scenes, [`script-judge`](claude-code/skills/script-judge/SKILL.md) scores it with proof, and [`dialogue-judge`](claude-code/skills/dialogue-judge/SKILL.md) tests if each character can be recognised without the name. For 3D scenery, [`blender-to-unreal`](claude-code/skills/blender-to-unreal/SKILL.md) goes from the plan to a measured level.

For the art, [`jrpg-art`](claude-code/skills/jrpg-art/SKILL.md) goes from three directions to a finished screen, with a program that measures and five judges who look.

Also here, from other authors: game feel (`juice-scan`, `juice-apply`), sound effects (`sfxwright`), 28 `blender-*` skills, guides for Godot and Roblox (`scenario-*`), water, sky and shadows in `threejs-*`, trailer and Steam page reviews, and two pixel art skills. Every skill description takes some context, so delete the folders you do not need.

For 2D production, five skills take art all the way into a game: [`sprite-2d`](claude-code/skills/sprite-2d/SKILL.md) (characters, props, icons and FX from one approved master still), [`animate-2d`](claude-code/skills/animate-2d/SKILL.md) (one clip per action, with QA that re-makes only the broken frame), [`map-2d`](claude-code/skills/map-2d/SKILL.md) (maps and scenes with collision, motion and a playable preview), [`playable-2d`](claude-code/skills/playable-2d/SKILL.md) (a minigame packaged in a single HTML) and [`code-art-2d`](claude-code/skills/code-art-2d/SKILL.md) (code-drawn art when no image tool is available). They are agnostic about the image generator — see [`claude-code/docs/2d-image-generation.md`](claude-code/docs/2d-image-generation.md).

## Credit and licence

The studio is the work of **[Donchitos](https://github.com/Donchitos/Claude-Code-Game-Studios)** (MIT). We added the Codex version, `game-voices`, `game-music`, `game-story`, `jrpg-art`, `script-judge`, `dialogue-judge`, `blender-to-unreal`, the tutorials, the examples and the gallery. The 2D production skills (`sprite-2d`, `animate-2d`, `map-2d`, `playable-2d`, `code-art-2d`) are a method port of [agent-sprite-forge](https://github.com/0x0funky/agent-sprite-forge) by **0x0funky** (MIT); see [NOTICE.md](NOTICE.md). The origin of each skill is in [SOURCES.md](SOURCES.md). We also include reviewed copies, pinned to a commit, of: [game-juice](https://github.com/m4bwav/game-juice) (Mark Rogers, MIT), [sfxwright](https://github.com/m4bwav/sfxwright) (Mark Rogers, MIT), [blender-skills](https://github.com/EL4CTEO/blender-skills) (EL4CTEO, MIT), [scenario-labs/skills](https://github.com/scenario-labs/skills) (Scenario Inc., MIT), [indie-game-marketing-skills](https://github.com/GarrettPetersen/indie-game-marketing-skills) (GarrettPetersen, MIT), [threejs-complete-set-of-skill](https://github.com/linegel/threejs-complete-set-of-skill) (Three.js WebGPU Skill Pack contributors, ISC), [pixelfx](https://github.com/patch-gg/pixelfx) (Patch, Hugo Duprez, MIT), [codixel](https://github.com/mankidev/codixel) (mankidev, MIT). Each folder keeps its licence. If these help you, give the originals a star too.

- **Code and texts:** MIT. See [LICENSE](LICENSE).
- **Screenshots, characters and portraits:** © Stratoma AI, not MIT. They are here to show the result. Do not use them in your game. Make your own, which is the fun part.
- **Voices:** samples made with AI, and not for reuse. [Which tool made each one](LICENSE-ASSETS.md).
- The bell-ringer sheet was made with [agent-sprite-forge](https://github.com/0x0funky/agent-sprite-forge) by 0x0funky (MIT).

Made something with it? Open an issue with a link. We want to play it.
