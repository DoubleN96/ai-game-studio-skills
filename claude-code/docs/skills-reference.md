# Available Skills (Slash Commands)

159 slash commands, three of them old names, organized by phase. Type `/` in Claude Code to access any of them.

> **Renamed in 1.3.0:** `/help` is now `/next-step`, `/settings` is now
> `/project-settings` and `/changelog` is now `/write-changelog`, because other
> AI tools keep those three names for commands of their own. The old names still
> work: each prints one line naming the new name, then runs it.

## Onboarding & Navigation

| Command | Purpose |
|---------|---------|
| `/start` | First-time onboarding — asks where you are, then guides you to the right workflow |
| `/next-step` | Context-aware "what do I do next?" — reads current stage and surfaces the required next step |
| `/project-stage-detect` | Full project audit — detect phase, identify existence gaps, recommend next steps |
| `/setup-engine` | Configure engine + version, detect knowledge gaps, populate version-aware reference docs |
| `/adopt` | Brownfield format audit — checks internal structure of existing GDDs/ADRs/stories, produces migration plan |
| `/project-settings` | View or change project config — the effective merged values, or a local override in `project.local.yaml` |

## Game Design

| Command | Purpose |
|---------|---------|
| `/brainstorm` | Guided ideation using professional studio methods (MDA, SDT, Bartle, verb-first) |
| `/map-systems` | Decompose game concept into systems, map dependencies, prioritize design order |
| `/design-system` | Guided, section-by-section GDD authoring for a single game system |
| `/quick-design` | Lightweight design spec for small changes — tuning, tweaks, minor additions |
| `/review-all-gdds` | Cross-GDD consistency and game design holism review across all design docs |
| `/propagate-design-change` | When a GDD is revised, find affected ADRs and produce an impact report |

## Art & Assets

| Command | Purpose |
|---------|---------|
| `/art-bible` | Guided, section-by-section Art Bible authoring — creates visual identity spec before asset production begins |
| `/asset-spec` | Generate per-asset visual specifications and AI generation prompts from GDDs, level docs, or character profiles |
| `/asset-audit` | Audit assets for naming conventions, file size budgets, and pipeline compliance |
| `/jrpg-art` | Art direction for a JRPG: three directions, fixed rules, characters, places and combat, with a program that measures and five judges |

## 2D & 3D Production

| Command | Purpose |
|---------|---------|
| `/sprite-2d` | Characters, props, icons and FX from one approved master still, cut and exported for the engine |
| `/animate-2d` | Turn an approved master into all its animations, one clip per action, and re-make only the broken frame |
| `/map-2d` | Plan and build 2D maps and scenes, with collision and a playable preview |
| `/playable-2d` | Put finished art into a minigame in one HTML file |
| `/code-art-2d` | Draw 2D art with code, when you ask for it or there is no image generator |
| `/blender-to-unreal` | Build scenery with Blender scripts and take it to Unreal, measuring each step |

## Story & Dialogue

| Command | Purpose |
|---------|---------|
| `/game-story` | From a small idea to a plan and its first scenes, with twists whose clues are checked |
| `/script-judge` | Score a script scene by scene, with literal quotes as proof |
| `/dialogue-judge` | Judge conversations, and test if each character is recognised without the name |

## Voices & Music

| Command | Purpose |
|---------|---------|
| `/game-voices` | From the character card to a finished scene with voices and subtitles |
| `/game-music` | From a five-note motif to music that loops in the game |

## Game Feel & Sound

| Command | Purpose |
|---------|---------|
| `/juice-principles` | Game feel principles that hold in any medium, with starting values |
| `/juice-scan` | Audit a game's code for feel and write a prioritised report |
| `/juice-apply` | Implement one of those suggestions behind a toggle |
| `/sfxwright` | Plan, make, check and document sound effects, with the licence of each file |

## Blender

| Command | Purpose |
|---------|---------|
| `/blender-core` | Run Blender from the agent, find the right tool and plan a whole asset |
| `/blender-scene-setup` | Set up a scene with the right units, frame rate and colour |
| `/blender-hardsurface-modeling` | Model hard-surface objects |
| `/blender-sculpting` | Sculpt organic shapes |
| `/blender-retopology-uv` | Rebuild clean topology and unwrap UVs |
| `/blender-pbr-materials` | Build PBR materials with believable values |
| `/blender-texture-baking` | Bake detail into textures |
| `/blender-geometry-nodes` | Build procedural tools with geometry nodes |
| `/blender-environment-kits` | Modular kits, terrain and scattering for levels |
| `/blender-character-rigging` | Rig characters and check how they deform |
| `/blender-facial-shapekeys` | Facial shape keys |
| `/blender-clothing` | Make garments that fit a character |
| `/blender-hair-grooming` | Groom hair and fur |
| `/blender-animation` | Animate, retarget and check loops |
| `/blender-simulation` | Cloth, fluid, smoke and rigid-body simulation |
| `/blender-weather-fx` | Rain, snow and weather on surfaces |
| `/blender-lighting-lookdev` | Light and judge the look of an asset |
| `/blender-camera-framing` | Frame shots and move the camera |
| `/blender-rendering` | Set up and run renders |
| `/blender-compositing` | Composite render passes |
| `/blender-video-editing` | Edit video in Blender |
| `/blender-stylized-npr` | Toon and painted looks |
| `/blender-gaussian-splats` | Work with Gaussian splats |
| `/blender-game-optimization` | Measure meshes and make levels of detail |
| `/blender-export-pipelines` | Export to game engines and check the result |
| `/blender-asset-qa` | Check an asset before it ships |
| `/blender-pipeline-automation` | Batch and automate Blender jobs |
| `/blender-addon-development` | Write and check Blender add-ons |

## Godot Guides

| Command | Purpose |
|---------|---------|
| `/scenario-godot-expert` | Entry point of the Godot guides: traps of version 4 and the review loop |
| `/scenario-godot-architecture` | Project structure, scenes and data |
| `/scenario-godot-gameplay` | Gameplay systems |
| `/scenario-godot-2d` | 2D controllers, tiles and cameras |
| `/scenario-godot-3d-world` | 3D levels and worlds |
| `/scenario-godot-animation` | Animation players, trees and blending |
| `/scenario-godot-shaders` | Shaders |
| `/scenario-godot-rendering-lighting` | Rendering and lighting |
| `/scenario-godot-vfx` | Particles and effects |
| `/scenario-godot-audio` | Music, sound effects and buses |
| `/scenario-godot-ui` | Menus and on-screen information |
| `/scenario-godot-multiplayer` | Multiplayer |
| `/scenario-godot-performance-export` | Performance and exporting the game |
| `/scenario-godot-pipeline-automation` | Headless runs and automation |

## Roblox Guides

| Command | Purpose |
|---------|---------|
| `/scenario-roblox-expert` | Entry point of the Roblox guides: current traps and the review loop |
| `/scenario-roblox-architecture` | Structure of a Roblox experience |
| `/scenario-roblox-luau` | Luau code |
| `/scenario-roblox-gameplay` | Gameplay systems |
| `/scenario-roblox-networking` | Server, client and remotes |
| `/scenario-roblox-data` | Saving player data |
| `/scenario-roblox-ui` | Interface |
| `/scenario-roblox-animation` | Animation |
| `/scenario-roblox-environment` | Maps, terrain and lighting |
| `/scenario-roblox-assets` | Importing and organising assets |
| `/scenario-roblox-vfx-audio` | Effects and sound |
| `/scenario-roblox-performance` | Performance |
| `/scenario-roblox-monetization` | Selling inside the game without losing or doubling purchases |
| `/scenario-roblox-tooling` | Tools, tests and publishing setup |

## Three.js Scenery

| Command | Purpose |
|---------|---------|
| `/threejs-water-optics` | Water near the coast and in pools |
| `/threejs-sky-atmosphere-and-haze` | Sky, atmosphere and haze |
| `/threejs-scalable-real-time-shadows` | Real-time shadows at large scale |
| `/threejs-visual-validation` | Prove with captures that the image does what it claims |

## Trailer & Steam

| Command | Purpose |
|---------|---------|
| `/review-game-trailer` | Plan or audit a game trailer |
| `/audit-steam-store-page` | Audit a Steam store page |
| `/optimize-steam-tags` | Choose and order Steam tags |

## Pixel Art Tools

| Command | Purpose |
|---------|---------|
| `/pixelfx` | Pixel art effects in code with the pixelfx library |
| `/codixel` | Pixel art from a reference image, checked step by step |

## UX & Interface Design

| Command | Purpose |
|---------|---------|
| `/ux-design` | Guided section-by-section UX spec authoring (screen/flow, HUD, or pattern library) |
| `/ux-review` | Validate UX specs for GDD alignment, accessibility, and pattern compliance |

## Architecture

| Command | Purpose |
|---------|---------|
| `/create-architecture` | Guided authoring of the master architecture document |
| `/architecture-decision` | Create an Architecture Decision Record (ADR) |
| `/architecture-review` | Validate all ADRs for completeness, dependency ordering, and GDD coverage |
| `/create-control-manifest` | Generate flat programmer rules sheet from accepted ADRs |

## Stories & Sprints

| Command | Purpose |
|---------|---------|
| `/create-epics` | Translate GDDs + ADRs into epics — one per architectural module |
| `/create-stories` | Break a single epic into implementable story files |
| `/dev-story` | Read a story and implement it — routes to the correct programmer agent |
| `/sprint-plan` | Generate or update a sprint plan; initializes sprint-status.yaml |
| `/sprint-status` | Fast 30-line sprint snapshot (reads sprint-status.yaml) |
| `/story-readiness` | Validate a story is implementation-ready before pickup (READY/NEEDS WORK/BLOCKED) |
| `/story-done` | 8-phase completion review after implementation; updates story file, surfaces next story |
| `/estimate` | Structured effort estimate with complexity, dependencies, and risk breakdown |

## Reviews & Analysis

| Command | Purpose |
|---------|---------|
| `/design-review` | Review a game design document for completeness and consistency |
| `/code-review` | Architectural code review for a file or changeset |
| `/balance-check` | Analyze game balance data, formulas, and config — flag outliers |
| `/content-audit` | Audit GDD-specified content counts against implemented content |
| `/scope-check` | Analyze feature or sprint scope against original plan, flag scope creep |
| `/perf-profile` | Structured performance profiling with bottleneck identification |
| `/tech-debt` | Scan, track, prioritize, and report on technical debt |
| `/gate-check` | Validate readiness to advance between development phases (PASS/CONCERNS/NOT ASSESSED/FAIL) |
| `/consistency-check` | Scan all GDDs against the entity registry to detect cross-document inconsistencies (stats, names, rules that contradict each other) |
| `/security-audit` | Audit the game for security vulnerabilities: save tampering, cheat vectors, network exploits, data exposure, and input validation gaps |

## QA & Testing

| Command | Purpose |
|---------|---------|
| `/qa-plan` | Generate a QA test plan for a sprint or feature |
| `/smoke-check` | Run critical path smoke test gate before QA hand-off |
| `/soak-test` | Generate a soak test protocol for extended play sessions |
| `/regression-suite` | Map test coverage to GDD critical paths, identify fixed bugs without regression tests |
| `/test-setup` | Scaffold the test framework and CI/CD pipeline for the project's engine |
| `/test-helpers` | Generate engine-specific test helper libraries for the test suite |
| `/test-evidence-review` | Quality review of test files and manual evidence documents |
| `/test-flakiness` | Detect non-deterministic (flaky) tests from CI run logs |
| `/skill-test` | Validate skill files for structural compliance and behavioral correctness |
| `/skill-improve` | Improve a skill using a test-fix-retest loop — diagnose, propose fix, rewrite, verify |

## Production

| Command | Purpose |
|---------|---------|
| `/milestone-review` | Review milestone progress and generate status report |
| `/retrospective` | Run a structured sprint or milestone retrospective |
| `/bug-report` | Create a structured bug report |
| `/bug-triage` | Read all open bugs, re-evaluate priority vs. severity, assign owner and label |
| `/reverse-document` | Generate design or architecture docs from existing implementation |
| `/playtest-report` | Generate a structured playtest report or analyze existing playtest notes |
| `/cut` | Finish the game: proposes cuts from the brief and what is built (you pick each), keeps a polish list, and for a game to sell records a release date and a feature freeze |

## Release

| Command | Purpose |
|---------|---------|
| `/release-checklist` | Generate and validate a pre-release checklist for the current build |
| `/launch-checklist` | Complete launch readiness validation across all departments |
| `/write-changelog` | Auto-generate changelog from git commits and sprint data |
| `/patch-notes` | Generate player-facing patch notes from git history and internal data |
| `/hotfix` | Emergency fix workflow with audit trail, bypassing normal sprint process |
| `/day-one-patch` | Prepare a focused day-one patch for known issues discovered after gold master but before or at public launch |

## Creative & Content

| Command | Purpose |
|---------|---------|
| `/prototype` | A few questions, a one-page brief, then a playable browser game built from it at the session's effort and given a short scripted check before handover; with an engine set, a throwaway engine or paper prototype (Phase 1) |
| `/vertical-slice` | Pre-Production validation — production-quality end-to-end build before committing to Production (Phase 4) |
| `/onboard` | Generate contextual onboarding document for a new contributor or agent |
| `/localize` | Localization workflow: string extraction, validation, translation readiness |

## Team Orchestration

Coordinate multiple agents on a single feature area:

| Command | Coordinates |
|---------|-------------|
| `/team-combat` | game-designer + gameplay-programmer + ai-programmer + technical-artist + sound-designer + qa-tester |
| `/team-narrative` | narrative-director + writer + world-builder + level-designer |
| `/team-ui` | ux-designer + ui-programmer + art-director + accessibility-specialist |
| `/team-release` | release-manager + qa-lead + devops-engineer + producer |
| `/team-polish` | performance-analyst + technical-artist + sound-designer + qa-tester |
| `/team-audio` | audio-director + sound-designer + technical-artist + gameplay-programmer |
| `/team-level` | level-designer + narrative-director + world-builder + art-director + systems-designer + qa-tester |
| `/team-live-ops` | live-ops-designer + economy-designer + community-manager + analytics-engineer |
| `/team-qa` | qa-lead + qa-tester + gameplay-programmer + producer |

## Overlap with Claude Code's bundled skills

Claude Code ships its own skills, and one name collides with Claude Code Game Studios'.

| You type | You get | Use it for |
|---------|---------|-----------|
| `/code-review` | **Claude Code Game Studios'** — project skills take the bare name | Architectural review against this project's coding standards, SOLID, testability and the control manifest. Knows about ADRs, stories and `docs/architecture/`. |
| `/review` | **Claude Code's bundled** review — the alias of its `/code-review`, which Claude Code Game Studios' skill shadows | Reviewing a pull request or a plain diff for correctness bugs, with no knowledge of Claude Code Game Studios' design documents or gates. |

Both are useful; they answer different questions. Reach for the Claude Code Game Studios one during
`/dev-story` and before `/story-done`, because it checks the things the gates
later check. Reach for the bundled one when you want a general review of a diff
that has nothing to do with a story.

Claude Code Game Studios does **not** turn the bundled skills off. `disableBundledSkills` would
remove all of them, including `/debug`, `/security-review` and `/simplify`,
which are worth keeping. If you want a bundled skill hidden, use
`skillOverrides` in your own `.claude/settings.local.json` rather than disabling
the whole set.
