---
name: blender-to-unreal
description: "Build game scenery with Blender scripts and put it in Unreal without surprises: plan, grey box, one scripted prop at a time, baked textures, export checks, fixed cameras and a budget in milliseconds. Use when a level looks empty or flat, when a prop has to go from Blender to Unreal, or when a character arrives with a broken neck, hands or mouth."
argument-hint: "[place, prop or character to build]"
user-invocable: true
allowed-tools: Read, Glob, Grep, Write, Edit, Bash, AskUserQuestion
model: sonnet
---

# Blender to Unreal

If no argument is given, explain the usage and stop:
> Usage: `/blender-to-unreal [place, prop or character]`, for example `/blender-to-unreal the clockmaker's street`.

**One rule: nobody moves to the next phase while the current one fails.** Most ugly levels are a good phase 5 on top of a bad phase 1.

## Limits

- Blender runs in the background, from scripts saved in the project. Any piece can be made again.
- Open one heavy program at a time (Blender, Unreal, a model generator) if the machine has 16 GB of memory or less.
- Commit or copy the project before each phase. Stop the game before you edit. Touch nothing while Unreal compiles.
- Do not buy assets or credits. For free ones, write down the source and the licence of each file.
- If something you were asked for does not work, say it. Do not place it by hand in silence and call it procedural.

## Phase 1: Plan

Draw three very different layouts. For each one: what the player sees on arrival, which way leads to the goal, how they come back. Choose one landmark that can be seen from almost everywhere. Keep the chosen plan in a JSON file with positions, routes and sizes. That file is the truth.

## Phase 2: Grey box

Build it in Unreal with plain boxes and a character of real size. Walk it from end to end. No textures yet. If it is boring in grey, it will be boring in stone.

## Phase 3: One prop, one script

- Metres. The pivot at the centre of the base. Scale applied.
- The outline must be recognisable with everything in grey.
- Bake the material into textures. Unreal never sees the Blender nodes.
- Do not model what already exists. For rock, bark, soil and plants use CC0 scans ([Poly Haven](https://polyhaven.com/license), [ambientCG](https://docs.ambientcg.com/license/)). Spend the time on what only your game has.
- Make three or four variants of anything that repeats, and never put two equal ones together.

Start from [make_bench.py](../../../examples/blender-prop/make_bench.py): it models, bakes, exports, opens the exported file again and measures it.

## Phase 4: Import and measure

- Names: `SM_` for a mesh, `SK_` for a character, `UCX_` for its collision (`UCX_SM_Bench_00`).
- Measure an edge that you know. One metre in Blender must be 100 units in Unreal.
- Walk around it and into it. Look for holes, steps in the shadow and collisions that do not fit.

## Phase 5: Dress it, in this order

1. **Light.** 2. **Materials.** 3. **Effects.** Change one zone at a time and do not move the plan.

- **Break the stage set.** A row of fronts facing the camera looks like cardboard. Turn one house, push another forward, leave an alley.
- **A lit window needs a room behind it.** A flat colour gives it away. Use a false interior or a real one.
- **Grass covers the floor.** Its base takes the colour of the soil, its tips are lighter, and light goes through it. Get a 20 x 20 m patch right before you fill a hill.
- **One wind for everything.** The same large gust moves grass, trees, cloth, leaves and smoke.

## Phase 6: Prove it

Keep five fixed cameras in the map. Take the same picture before and after, with the milliseconds of each one. Take them **in the running game**, not in the editor: the game may load smaller textures, and a capture tool can change the brightness. Compare one of its pictures with a real frame before you judge the light. If you cannot see the improvement, undo it.

For a **character**, look at a full turn from close, the neck turning to both sides, arms up, walk, run, hit and talk. Go frame by frame, at full size and never on a sheet of small pictures: neck, shoulders, hands, mouth, clothes that cut the body, jumps between animations. **What they carry must not go through them**: measure the distance between the object and the body in every frame, and run that check on a bad version first to see it fail. A still mouth is better than one that moves badly. If the new version loses against the old one, keep the old one.

After two failed repairs of the same thing, go back to the last good copy and ask for something smaller.

## Phase 7: Hand over

Say what is finished, what was measured and on which machine, what you could not check, and the source and licence of every file that you did not make.
