---
name: environment
description: Design, build, light, fix and review the PLACES of a game - rooms, streets, nature, arenas, tables, backgrounds - with their lighting, atmosphere, sky, weather, materials, props and visual storytelling, in any style from realistic to low poly, voxel, retro, pixel art and layered 2D. Covers idea, layout, scale, scripted building, ready-made assets, baking, shadows, exposure, engine import and speed. Use for "make a level / room / map / background", "light this scene", "lighting is flat / too dark / washed out", "looks empty / generic", "characters look pasted in", "objects float", "shadows look wrong", "night / rain / fog", "turn this concept into a scene", "scene is slow on phones"; Turkish requests too - "ortam yap", "mekân yap", "sahne kur", "harita yap", "ışığı düzelt", "ışıklandırma", "atmosfer", "çok karanlık", "düz duruyor", "boş duruyor", "sahneye oturmuyor", "gölge bozuk", "eşya havada". Not for character modelling (character skill), motion (animation skill), or website and UI layout.
---

# Environment and light

Goal: a place the player believes, can use, and would recognise from one picture.

Principles hold in any engine. Worked examples use Blender and three.js.

**Core idea:** quality comes from **unity**, not from features. Walls, objects, wear, light, weather, sound and people are consequences of the same few facts. Neon, fog, puddles and warm lamps are results of an idea. Copied without it, they are decoration.

**Place and light are one job.** Openings decide the light, light decides which shapes matter, surfaces decide the colour of shade. Plan both from the first grey box; never "add lighting at the end".

## Three mistakes to avoid first
1. **Recipe thinking.** "Good scenes have beams and warm-cool contrast" describes a success afterwards. Ask what it *does* there, then find what does that job here. A game the user names is an example of a quality, not an order: [unity.md](references/unity.md).
2. **Adding instead of deciding.** A weak scene is rarely missing a lamp, a prop or an effect. Usually too many things compete, or the big shapes are wrong. Try removing first.
3. **Fixing only what was named.** When the user points at one fault, look for its **family** everywhere: one floating cup means every contact is unchecked. Do not wait to be told the next one.

## Which file
Open only what the task needs. `unity.md`, `alive.md`, `inspection.md` and `checks.md` matter in almost every task.

| Task | File |
|---|---|
| Idea, facts, story, making parts belong together, learning from references | [unity.md](references/unity.md) |
| Cameras, size, route, composition, grey boxes | [layout-and-scale.md](references/layout-and-scale.md) |
| Concept to space, contacts between objects, kits, textures, wear, dressing, scripts, ready-made and generated assets, licences | [building.md](references/building.md) |
| Ground, rock, water, plants, snow, sky, weather | [nature.md](references/nature.md) |
| Feelings: fear, liminal, home, island, awe and more: cause, building, neighbours, test | [feelings.md](references/feelings.md) |
| Conditions of a feeling, wind, movement, reactions | [alive.md](references/alive.md) |
| Light: order of work, direction, exposure, colour, people in light | [light.md](references/light.md) |
| Starting values for 37 places and for moods | [light-recipes.md](references/light-recipes.md) |
| What carries well-loved places; how tiny teams reach it | [loved-places.md](references/loved-places.md) |
| Choose and hold a style, retro, pixel, 2D | [styles.md](references/styles.md) |
| Colour pipeline, shadows, baking, reflections, export | [engine.md](references/engine.md) |
| Speed, quality levels, memory | [performance.md](references/performance.md) |
| "It feels wrong and I do not know why": movement, look, colour and difference maps | [maps.md](references/maps.md) |
| Model it well: [trees](references/making/trees.md), [plants and ground](references/making/plants-and-ground.md), [wind](references/making/wind-and-life.md), [rock, land, water, sky](references/making/rocks-terrain-water-sky.md), [props](references/making/props-and-furniture.md), [buildings](references/making/buildings-and-interiors.md) | open only the one you build |
| Find faults nobody named; tools | [inspection.md](references/inspection.md) |
| Review, score, seen → cause → test → fix | [checks.md](references/checks.md) |

Numbers marked **S** have a source in `references/research/`; **T** were measured with these tools. The rest are starting values: when one proves right or wrong in a real scene, note it beside the number.

**Widen the scope yourself.** When the user asks for "a room" or "better light", also settle: every camera and seat, the way back, day or night and other states, contact of all objects, people in the light, the weak device, sound and one thing that moves. Mention what you settled; ask only about taste and direction.

## Workflow
Do not start a step before the previous one passes. A wrong wall costs a minute at step 4 and the whole chain at step 8.

### 1. Read the game
Art rules, characters, existing places, camera code, light and renderer settings, past mistakes in the project's notes. Open pictures from the running game, not file names. Write down cameras, sizes on screen, device, engine version, what the player must read and how fast.

**Repairing an existing scene?** Save "before" pictures from all cameras first, run the tools, do step 9's inspection, then enter at the step where the largest fault was made. A layout fault is not repaired with light.

The short way for repairs: before pictures → what is wrong, largest first → **what stays** (three to five things that make it the user's place: landmark, route, colours, objects) → idea → big shapes and ground → contacts and story → light for each state → materials → phone and speed. Without the "what stays" list, a repair quietly becomes a different place.

### 2. Find the idea
Sentence with an action and a picture, a contradiction, the unity sheet, three or four facts followed through all layers: [unity.md](references/unity.md). Name the question the player will ask here and what answers it: [feelings.md](references/feelings.md). If it fits another game unchanged, it is not finished.

### 3. Style and light language
Write the contract for shape, detail, palette, shade, contrast and effects: [styles.md](references/styles.md). Characters and place obey the same one. Choose the light system (live, baked, drawn) now, because it decides how things are built: [engine.md](references/engine.md).

### 4. Grey boxes with the main light
True sizes, a person in the scene, the real camera and controls, one main light, **and the wind or other steady movement**: [alive.md](references/alive.md). Three greys at thumbnail size. Pass: a stranger knows where to look and go, everything required is visible in time, every seat and the way back work: [layout-and-scale.md](references/layout-and-scale.md).

### 5. Concept
Paint or generate over a picture of the grey box, so the camera is right. Three directions that differ in *idea*, not in colour. Choose with the user. Then more views, material close-ups and a list of what is guessed. If a concept already exists, rebuild its camera first: [building.md](references/building.md).

*No image generator or nobody to choose with?* Describe three directions in one sentence each, test the two best as grey boxes with one light, look at both thumbnails, choose, and write down why.

### 6. One finished corner
A corner with floor, wall, opening, one hero object, one person, final light, **in the engine, on the device**. Find the wrong rules here. Show this, not a full rough level.

### 7. Build outward
Big structure → openings → fixed things → use → traces → loose things. Relation list for every contact. Outer things from finished inner things. After each group: grey picture, tool, all cameras.

### 8. Light in order
Base → main light alone → fill → bounce → take away → contact → separation → visible lamps → materials → air → effects: [light.md](references/light.md). Keep one picture per step. Then bake or reduce for the device, and compare with the picture before.

### 9. Inspect in the game
Exported version, real game, moving, all cameras, states and quality levels: [inspection.md](references/inspection.md). Every finding is fixed or has a written reason. Measure speed: [performance.md](references/performance.md).

### 10. Show it or send it back
- Also look at the real game: menus, wrong answer, solved state, touch buttons, phone height. Clean fixed views hide these.
- A failing review row means it is not finished. Go back on your own; do not present it with excuses.
- The builder does not grade the work. Use a separate reviewer who sees pictures, not your explanation. The **lowest** of the scores decides. If no second pair of eyes exists: open only the pictures, in mixed order and small, answer the stranger's questions in [inspection.md](references/inspection.md) part 9 before looking at your notes, and call the score "own, unconfirmed".
- Two rounds without success on the same complaint: change idea, layout or method, not numbers.
- Present: before and after from the same camera, what changed, what remains, what was not tested. The user gives the final score.

## What makes a place work
In order of effect:
1. **One idea, and facts that agree**
2. **Readable action** from the player's real view
3. **Big shapes, size and gaps**
4. **Light:** direction, few groups of light and dark, exposure
5. **Contact:** everything stands, hangs, grows and presses
6. **One hand:** the same softness, detail, palette and shade on everything, characters included
7. **Difference between materials**
8. **Traces of people and time, with a cause**
9. **Something answers:** movement, sound, reaction. Late in this list, but the first thing missed when it is absent outdoors
10. Fine detail, then effects

Style changes how each is done, not the order.

## Limits
- AI agents are reliable at sizes, scripts, relations, measurement, baking and settings. They are weak at judging their own pictures, at organic shapes built by code, and at restraint. Plan a reviewer there.
- **Trees, plants and props built from bare primitives look like placeholders**, and more rounds of polishing do not change that. The method is wrong, not the number of rounds: study how the real thing grows or is made and how studios model it, then build it with that method. Good shapes by script are possible: build **rich first** (real forms, many small parts, ground and plants lying in each other), then reduce triangles and bake light and detail, with real surface textures where the style has them. Building only the low version directly often looks cheap. Examples read closely: [practitioner posts](references/research/practitioner-posts.md).
- Say which question a scene answers (idea, layout, light, or final look) and polish only that. A place can be right with placeholder models.
- Ask before downloading large files, creating accounts, renting a GPU or paying. Read licences on the official page on that day and keep a list per asset.
- Learn from admired games; do not rebuild their places. Do not copy protected designs, brands on signs, or a living artist's signature work.
- Treat sacred and real places with care: choose a specific source instead of mixing symbols.
- Flashing light is a health matter: [light.md](references/light.md) "Time and events".
- Project names and project lessons go in the project's own notes, not in this skill.
- Reasons, sources, full cards: `references/research/`.
