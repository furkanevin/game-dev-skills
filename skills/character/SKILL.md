---
name: character
description: Design, build, fix and review how a game character LOOKS - concept, personality, silhouette, proportions, face, hands, hair, fur, clothing, topology, textures, shading, cast variety, cosmetics, rig readiness and engine import - in any style, from realistic, painterly, anime and cartoon to animals, plush, low poly, voxel, clay, PS1/N64/PS2 retro, pixel art and other 2D. Covers modelling by script, AI image-to-3D and ready-made bases. Use for "make a character", "design a cast", "this model looks bad / generic / AI-made", "it has no personality", "it does not fit the game", "dead eyes", "make the eyes alive", "clothes look like rubber", "plastic skin", "which art style", "turn this concept into a model", "too heavy for phones"; Turkish requests too - "karakter yap", "karakter modeli", "karakter tasarla", "model kötü duruyor", "ruhu yok", "gözler ölü", "kıyafet kumaş gibi durmuyor", "oyuna uymuyor", "hangi tarz". Not for motion, gestures or facial acting over time (use the animation skill), environments, or logos and UI icons.
---

# Character

Goal: a character people believe in, remember, and could not move to another game without losing something.

Principles hold in any engine. Worked examples use Blender and three.js.

**Core idea:** quality comes from **unity**, not from features. A good character is one idea that its body, face, clothes, materials, motion and world all agree on. A big head, a funny hat or a red scarf is a *result* of that idea. Copied without the idea, it is decoration.

## Two mistakes to avoid first

1. **Recipe thinking.** "Memorable characters have an odd object on the head" describes a success after the fact. Never turn an observation about one character into a rule for another. Ask what the feature *does* in its own game, then find what does that job in yours. Method: [cohesion.md](references/cohesion.md).
2. **Detail as quality.** Detail raises the ceiling of a design that already works and exposes one that does not. Simple characters with a clear idea beat detailed ones without it. Match the detail to the style, the camera and what the team can finish.

## Which file

Open only what the task needs. `cohesion.md`, `checks.md` and `inspection.md` matter in almost every task.

| Task | File |
|---|---|
| Idea, fit with the game, learning from references, personality, cast | [cohesion.md](references/cohesion.md) |
| Choose or understand a style | [styles.md](references/styles.md) |
| Body, head, face, hands, hair, fur, clothes, topology | [form.md](references/form.md) |
| Eyes, lids, pupil, gaze, lips, mouth interior | [eyes-and-mouth.md](references/eyes-and-mouth.md) |
| Colour, texture, shaders, light, what survives export | [materials.md](references/materials.md) |
| Concept sheets, AI generators, scripted modelling, ready-made bases, licences | [making.md](references/making.md) |
| Budgets, shared skeleton, outfits, rig readiness, engine | [game-ready.md](references/game-ready.md) |
| Pixel art, voxel, pixelated 3D, retro consoles, drawn and puppet 2D | [2d-voxel-retro.md](references/2d-voxel-retro.md) |
| Review questions, automatic checks, symptom → fix | [checks.md](references/checks.md) |
| "Close but not the same": measure a render against the drawing | [making.md](references/making.md), "Measure and overlay", and [its script](scripts/compare_to_sheet.py) |
| Flecks, holes or odd patches after baking | [making.md](references/making.md), "Bake and clean", and [its script](scripts/clean_bake.py) |
| Find faults nobody named: parts, poses, conversions, difference from the concept | [inspection.md](references/inspection.md) and its script |

Numbers marked **S** have a source in `references/research/`. The rest are starting values. When one proves right or wrong on a real character, note it beside the number.

**Widen the scope yourself.** When the user asks for "a character", also settle: the view the player really has, the back and side, the resting face, what the hands do, how it sits beside the rest of the cast, and what it must be able to do when animated.

## Workflow

Do not start a step before the previous one passes. A wrong proportion costs minutes at step 4 and the whole chain at step 8.

### 1. Read the game
- Read the project's art rules, existing characters, environment, UI and past mistakes. Open screenshots; do not work from file names.
- Write down: camera distances and angles, character height on screen in pixels, target device, tone, what the player must read at a glance, which skeleton and clips exist.
- No game yet? Write one paragraph about the world first. A character designed for nowhere looks like it.

### 2. Find the idea
Fill in the unity sheet in [cohesion.md](references/cohesion.md): world, person, contradiction, and the one thing all parts serve. Do not list costume items yet. If the sheet would fit a different game unchanged, it is not finished.

### 3. Choose style, then route
- Style by camera, tone, genre and what the team can finish: [styles.md](references/styles.md).
- Route by style and tools: [making.md](references/making.md).
- Write the style rules in one place: head ratio, edge softness, texture density, palette, shading model, outline. Every later asset obeys them.

### 4. Concept and turnaround
- Explore 3 or more directions that differ in *idea*, not in accessories. Choose with the user.
- Then front, side and back at one scale, neutral pose, flat light, an 8-view head sheet, plus eye, mouth, hand and material close-ups. Generated views disagree with each other; settle each conflict in writing. How many and why: [making.md](references/making.md).
- List how the parts meet: resting on, worn over, growing from, held by. Outer layers are built from the finished inner ones. See [inspection.md](references/inspection.md).

### 5. Blockout and silhouette
- Big masses only, at real scale, beside a finished character and in the real camera.
- Pass: black silhouette tells who it is and which way it faces; the posture already gives the attitude. If grey blobs have no character, texture will not add it.

### 6. Build form
- Big → medium → small. Face and hands first among the details; calm areas stay calm.
- Render front, side, back, three-quarter and top in plain grey after every change. Compare with the concept at the same angle and size, **region by region and in profile too**. When it is close but not the same, stop judging by eye and measure: [making.md](references/making.md), "Measure and overlay".
- Run the inspector on the grey model. A wrong relation between parts is cheapest to fix here.
- Bend it with a quick skin **before** texturing.

### 7. Colour, material, light
Flat colours → greyscale check → gradients and occlusion → material differences → wear with a cause. Finish shading **in the engine**, under the game's light.

### 8. Make it game-ready
Skeleton, weights, sockets, face set, cloth folds that answer the joints, budget, export: [game-ready.md](references/game-ready.md). Then the animation skill takes over.

### 9. Look at it in the game
Real scene, camera, light, UI and other characters, on the target device, **moving**. A turntable on grey is not the game. Turn the camera behind, above and close, as a player would.
- Run the full [inspection](references/inspection.md) on the exported file, in the game's own poses. Every finding is fixed or has a written reason. Then use the review in [checks.md](references/checks.md).

### 10. Show it or send it back
- If a review row fails, do not present it as finished.
- Never write "matches the concept" or "no faults" without the comparison and the inspection behind it. List the differences that remain.
- The builder does not grade its own work. Use a separate reviewer who sees the images and the style rules, not your explanation.
- If two rounds do not fix the same complaint, change the **idea, form or route**, not the numbers.
- Say what was not tested. The user gives the final score.

## What makes a character work

In order of effect:
1. **One idea everything serves,** and a world where it belongs.
2. **Attitude in the resting body and face,** before any animation.
3. **Shape:** silhouette, proportion, rhythm of big, medium and small.
4. **The face,** at the size the player sees it.
5. **Consistency:** the same softness, density, palette and shading on every part and every neighbour.
6. **Value and colour** that lead the eye.
7. **Motion the design was made for.** A plain model with performed motion feels more alive than a detailed one that slides.
8. Material truth: cloth, skin and metal behave differently.
9. Fine detail, last.

Style changes how each is done, not the order.

## Limits
- AI agents are reliable at simple forms, scripts, clean-up, measurement and export. They are weak at hands, appealing faces, organic sculpting by code and judging their own images. Plan human or reviewer time there.
- Ask before downloading large models, creating accounts, renting a GPU or paying.
- Read a tool's licence on its official page on the day you use it, and keep a licence list per asset.
- Learn from admired characters; do not reproduce them. Do not copy a protected character, a living artist's signature work or a real person's likeness without permission.
- Do not upload a person's private images to a service without their approval.
- Project names and project lessons go in the project's own notes, not in this skill.
- Reasons, sources and full style cards are in `references/research/`: [styles and appeal](references/research/styles-and-appeal.md), [eyes and cloth](references/research/eyes-and-cloth.md), production [1](references/research/production-and-pipeline.md), [2](references/research/production-and-pipeline-2.md), [3](references/research/production-and-pipeline-3.md).
