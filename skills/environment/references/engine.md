# In the engine

Principles hold anywhere; examples are three.js r188 and Blender 4.5. Check the version first: lighting changed often. Details and code: [technology](research/light-technology.md), [baking](research/baking-pipeline.md), [environment side](research/environment-technology-and-performance.md).

## Colour, in the right order
Most "the colours are strange" problems are here, not in the lamps. Check this before touching lights.

1. Colour textures (base, emissive) are marked **sRGB**. Roughness, metal, normal, occlusion and masks are **data**.
2. Light is calculated in linear.
3. Bloom and exposure happen before the tone curve.
4. **One** tone curve, **one** conversion to the screen, at the end. With post effects these move into the final pass; do not keep a second one in a material or shader.
5. UI is drawn after that, or in HTML.

Quick test: an unlit patch of code 128 must come out as 128 with the tone curve off. About 188 means one conversion too many, about 55 one too few on the way back.

**Tone curve** changes every colour and must be chosen early, on your own swatches: skin, team colours, white cards, lamp, black cloth. In three.js: *None* for exact flat colours; *Neutral* keeps colours closest; *AgX* calm in very bright mixed light, paler; *ACES* strong contrast, may shift hot reds and blues. On one dark table scene Neutral kept felt and cards vivid, AgX showed more of the floor and paler colours, Cineon lost most of the room (**T**). Match mid grey between them before comparing. Changing it later means doing the light again.

## Choose the light system
| Situation | Use |
|---|---|
| Room or table, fixed lamps | Baked light, one live shadow light for people, local probes or tint |
| Outdoors, fixed hour | Sun live or baked, sky light, contact shade |
| Changing hour | Live sun and sky, soft baked occlusion without direction |
| Things that break or move a lot | Live light, few shadows, painted contact |
| Weak phones | Baked or vertex light, blobs, one shadow at most |
| Drawn styles | Unlit colour or steps, shade as a mask |

Bake what stays still. Never bake the shadow of something that will move: it stays behind.

## three.js facts that cost people hours
From the official migration guide, and checked in the r188 source code (**S**):
- `LightProbe` no longer adds light; use environment light or the probe grid, which works only inside its bounds.
- Sky and ambient light now also give highlights on standard materials; older scenes look shinier.
- Several old effect passes (SSAO, GTAO, SAO, SSR, TAA) are gone from the WebGL addons, so old snippets fail. Occlusion, screen reflections and light shafts now live in the node (TSL) set for WebGPURenderer. With WebGLRenderer, bake occlusion or bring your own pass.
- `SunLight` in the addons is a sun with built-in cascades for long outdoor views.
- `PCFSoftShadowMap` was replaced by `PCFShadowMap`.
- `RectAreaLight` has **no shadows**, needs its table initialised, and shines through walls.
- Point and spot lights are in candela, with inverse-square falloff. Old values are far too dark or bright.
- `scene.environment` lights **everything**, also closed rooms: the cellar receives daylight. A material's `envMapIntensity` does **not** change it; it works only for a map set as that material's own `envMap`. So give indoor materials their own `envMap`, or change `scene.environmentIntensity` for the whole scene.
- An emissive surface glows but does not light its neighbours. Add the pool yourself.
- A spot light aims at `target`, which must be in the scene.
- A light that is black or has zero intensity may still cost. Remove it or its shadow. Changing the **number** of lights rebuilds materials and causes a hitch.
- WebGPU uses node materials; old GLSL does not carry over. Its WebGL fallback must be tested by itself.

### Starting strengths (three.js r188, metres, Neutral, exposure 1)
Values that gave a readable evening room of 8 × 7 m in a test (**T**). Set the grey patch, then change them.

| Light | Type | Strength | Notes |
|---|---|---|---|
| Main shaded lamp, 2.3 m high | Spot, with shadow | 28 | decay 1.3; with true decay 2 start about twice as high |
| Sky or room return | Hemisphere | 0.7 (first try 0.45–0.7 was too dark) | ground colour = floor colour |
| Window at dusk | Spot from the opening | 19 | wide and soft |
| Picture lamp, wall lamp | Spot, no shadow | 12 | 0.7–1 m from what it lights |
| Stove opening | Spot, no shadow | 7 | aimed out of the opening |
| Sun outdoors | Directional | 3 | with hemisphere 0.5–1 |

**Match the light's shape to the lamp's opening.** A point light without shadow inside a shade, hood or stove shines through its back and lights the wall behind it: use a spot with the angle of the opening.

## Shadows
Fix in this order; each step often removes the need for the next.
1. **Fit** the shadow camera to where receivers and casters are. Size of a shadow pixel = width ÷ map size: 8 m on 1024 is 7.8 mm, 80 m is 78 mm.
2. **Depth range** short.
3. **Bias** from zero upward, tiny steps, normal bias too. Stripes: too little. Shadow separated from the foot: too much.
4. **Close the walls.** Leaks come from thin or open geometry; bias does not repair them.
5. **Resolution**, then cascades for long views.
6. **Steady:** move the shadow camera in whole shadow pixels, keep its size fixed, or the edges crawl.
- Leaves need the same cut-out and the same wind in the shadow pass.
- One point light shadow draws up to six views. Use a spot when the lamp has a shade.
- Bars, wires and rods thinner than about two shadow pixels give torn streaks, not shadows. Switch their casting off.
- For feet and small things a drawn contact shadow that follows height and slope is often better than a larger map.

## Occlusion (soft dark in corners)
Choose **one** main method: baked, screen-space or painted. Two together give dirty edges. It dims sky and bounce light, not the direct lamp. Radius in metres: about 0.1–0.3 for furniture.

## Baking a light map
1. Write what the map means: *bounce only*, *all still light*, *occlusion*, or *finished colour*. Mixing these up doubles light.
2. Work on a copy: metres, scale applied, triangles frozen, moving things hidden, neighbours visible.
3. Second UV set: no overlap, inside 0–1, wide gaps (start at 16 px each side for 1024), one island for a flat wall. Trial density: 64 px/m for a room, 128 where the player looks, 16–32 far away.
4. Check overlaps and density by script **before** the long bake.
5. Test at 16–32 samples, finish at 128 or more. Remove noise per island, then widen the borders.
6. Save linear float (EXR) as master. In Blender 4.5 set the generated image to **Non-Color** before `image.save()`. With "Linear Rec.709" the saved values changed from 0.26 to 0.54 in our test (**T**). Load the file again and compare a few values.
7. Export and check that the file has the second UV set.
8. In the engine: right UV channel (`map.channel = 1`), right row direction, linear, strength measured on a grey patch. For a Blender diffuse bake (direct + indirect, no colour) loaded with EXRLoader in three.js r188 this was: flip V (`repeat.y = -1, offset.y = 1`) and `lightMapIntensity = Math.PI`. Median error against the Cycles picture 1.2% (**T**, one matt room). Wrong row direction gave 100%. Do not add the baked lamp again as a live light.
9. Compare with the Blender picture from the same camera, without tone curve. Then with it.

Test map: a texture with letters in the corners shows a flipped or wrong UV set in one look.

Known traps: metal bakes black in diffuse; every material needs its target image selected; baking several objects into one image with "clear" on erases the former; AO and light map both darken corners.

Files: 2048 × 2048 half-float with reductions uses about 43 MB of memory, RGBA8 about 21 MB, compressed about 5 MB, whatever the download size. KTX2 for colour and simple light; look at dark gradients on the device after compression.

## Reflections
Local cube for a room (prefiltered), sky for outdoors, real mirror only for one flat important surface at reduced size. Screen reflections lose what is outside the view; blend to a cube. Hide what players must not see, such as hands and hidden things.

## Fog, glass, leaves
- Fog colour equals the light of the horizon. Check that glass, particles and sky are inside the same fog.
- Transparent things are sorted per object: split crossing panes, keep leaves as cut-outs, avoid many layers over each other.
- Cut-out leaves shrink at distance; keep coverage in the reductions, or use alpha to coverage.
- Keep near and far planes as close together as play allows (0.1–500 m outdoors). Two surfaces in the same place flicker at any setting: remove one.

## Export
Metres, Y up, one conversion only, applied scale, no negative scale, pivots at hinges, names that survive. What does not survive: procedural node graphs, Blender's view transform, lamps with the same strength, modifiers not applied, extra data unless exported. Bake or rebuild it, and prove it: [building.md](building.md) "Prove that the change arrived".

## Other engines
The same order works in Unity, Unreal and Godot; names, units and limits differ by version and rendering path. Read the page for the exact version and pipeline. Known examples: URP Forward and Forward+ count lights differently; Lumen and baked light do not add up; Godot's Mobile path allows eight spots and eight omnis per mesh (**S**).
