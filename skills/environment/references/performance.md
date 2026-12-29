# Fast enough

More: [light](research/light-performance-and-verification.md), [environment](research/environment-technology-and-performance.md).

## Budget
60 pictures per second leave 16.7 ms, 30 leave 33.3 ms. Plan for about 80% of it, because phones get warm. No list of "maximum triangles" is valid for all phones; measure yours, with the real game running, characters and UI included.

Decide first what must **never** be cut: readable goals, contact under people, the same visibility for all players, text.

## Usual order of cost on phones
1. Pixels: screen resolution, layers of transparent things, full-screen effects
2. Shadows: extra drawing of the whole scene, then filtering
3. Many live lights on large surfaces
4. Number of draw calls
5. Texture memory (crashes, not slowness)
6. Triangles

**Measured on one desktop card** (**T**: GTX 1650, 800 × 450, small yard, three.js r188 WebGL). Use the relations, not the numbers; phones differ.

| Added | ms per picture |
|---|---|
| 1 / 4 / 8 point lights without shadow | 0.2 / 0.3 / 0.5 |
| One spot with shadow, 512 to 2048 map | about 0.65–0.7, size hardly mattered |
| One **point** light with shadow, 1024 | about 1.0 |
| Bloom | +0.18 |
| Simple screen occlusion | +0.35 |

So: the first shadow costs more than many lamps, and a point light's shadow costs clearly more than a spot's.

**500 equal boxes** (same card, 960 × 540): separate, merged, instanced and batched all took the same graphics time (0.08 ms). Whole-frame time was 0.55 ms for 500 separate draws, 0.13 merged or instanced, 0.25 batched. So merging saves **processor** time; it does nothing for a scene that is slow because of pixels.

## Find it, do not guess
Change **one** thing and compare on the same camera path.

| Try | Big gain means |
|---|---|
| 70% of width and height | Pixel work: effects, overdraw, heavy materials |
| All in one simple material | Material or light cost |
| Shadows off | Shadow drawing; then try fewer casters before a smaller map |
| Half the objects, same area | Draw calls or script |
| Transparent things off | Overdraw |
| Nothing helps | Script, physics, waiting, or a frame cap |

Report the median **and** the slow frames (95% and 99%). Measure after warming up and again after 15 minutes. A picture counter that stays at 60 hides everything below it. State device, resolution, quality and scene with every number.

## Cheap ways to keep the look
- Bake light; use one live shadow light where people are.
- Same object many times → instancing. Different small still things that are always seen together → merge **per room or area**, never the whole map. Same material, different shapes → batching.
- **Helper functions that add a box each time also add a draw each time.** One small scripted room had 398 draws; sharing materials and merging still parts per material and room brought 202 with the same picture (**T**). Look at the count in the first hour.
- One texture sheet for a family of props. Fewer materials.
- Drawn light pools, contact blobs, painted glow around lamps.
- Fake rooms behind windows, painted far view, flat trees far away.
- Half-size bloom, no screen occlusion on low, fog by distance instead of volumes.
- Limit pixel ratio before cutting content. A phone with ratio 2 can draw **more** pixels than a desktop window; 1.5, a 512 shadow map and no multisampling took one test from 100 ms to 17 ms (**T**, phone size on a desktop card). Always measure at the phone's real ratio.
- Particles: fewer, smaller empty area, away from the camera.
- Update far animation and reflections less often.

## Levels
Build **low** first and make it good. Then add. High must not show anything that decides the game.

| | Low | Middle | High |
|---|---|---|---|
| Resolution | 0.7 | 0.85 | 1 |
| Shadows | Blobs, maybe one 512 map | One fitted 1024 | 2048 or cascades |
| Light | Baked | Baked, local probes | Plus reflections |
| Effects | Fog by distance | Half-size bloom | Air volumes, occlusion |

Choose automatically by measured time, change one thing at a time, wait before going back up, never in a decisive moment.

## Loading
Show something true quickly: shapes and colour first, details after. Prepare materials and effects before the first shot, not during it. Free textures, geometry and targets when leaving; go in and out five times and see whether memory returns.
