# Making it: means, textures, shaders, light

## What must still be able to change after the start?
Choose the cheapest thing that allows it; add a second only for a named gap.

| Needed | Means | First weakness |
|---|---|---|
| Many single specks | Particles (instanced cards, points) | Overlap, order |
| A special silhouette over time | Drawn or rendered sheet (flipbook) | One viewing direction, countable loop |
| An exact, moving border | Mesh: ring, wedge, beam, shell with moving mask | Intersections, seams |
| Memory of a path | Ribbon from stored points | Teleport, twisting |
| A mark on a thing | Decal or painting into its texture | Corners, bending bodies |
| Something to walk through | Volume, or several soft layers | Price |
| Reacts to everything | Live simulation in a small grid | Price, control |
Good effects are usually **three simple means with separate jobs,** not one clever one: mesh for shape, sheet for turbulence, few particles for accents.

## Particles, properly
- Birth: per second for a source at rest, **per metre** for a moving one, all at once for an event; divided along the way within a frame. Remainders are carried over.
- Place: from the real surface, gap or edge. In a disc: radius × √random, or the middle gets too full.
- Speed: outwards from the source shape + a part of the source's own speed. Slow down by drag.
- Size, colour, opacity, turning: curves over life, each its own. Life spread by ±30 %.
- Random numbers with a seed: the same bug can be seen twice.
- A particle never appears or ends at full strength, except a spark at its event.
- Reused particles: clear *every* value.
- Hidden tab, slow frame: limit the time step; do not catch up on missed births.
- Few and well drawn beats many. If a hundred are needed to hide the shape of one, draw a better one.

## Sheets
- 16, 36 or 64 pictures; the *shape change* must be visible at play size. 8 × 8 pictures of 128 pixels in a 1024 sheet was enough for explosions in Skull & Bones' development **(S)**.
- Same centre in every picture, empty border of a few pixels, check smaller mip levels: neighbours bleed.
- Holds instead of equal time; fast at the start.
- Between pictures: fade (soft smoke), motion vectors (large, costly), or nothing (drawn styles).
- Start copies at different pictures, mirror them, choose from two or three sheets.
- **Hide the loop (T).** Record about a quarter more pictures than needed and fade the surplus end over the beginning (fade colour × alpha, not colour alone). Lay several cards with *unrelated* lengths over each other (say 2.11, 1.67, 1.49 s): each repeats, the sum does not visibly. Place them at different depths so that logs or posts really stand between them. Price: gaps fill up, the body becomes calmer than the original (overlap after 33 ms 0.90 instead of 0.75), so record it a little livelier than wanted.

**Make it in Blender.** *Quick:* 5–9 lobes as spheres with displacement, moving out from one origin, key light from one side; camera orthographic, background transparent, view transform Standard for colour and Raw for masks. *Simulated:* small domain, low resolution first, choose movement and scale, save the cache, then detail. Separate pictures for density, light from left, right, above, below (front, back), heat. Bakes and versions: try the current manual.

**Make it by script.** Compose *distance fields*: circles joined (minimum), bites taken out (maximum with the negated cutter), stroke = distance to a bent line minus a thinning width. Then edge noise. Look at it in black, small. A round gradient with noise stays a round gradient. Tiling noise: wrap the grid; view 3 × 3.
**Image generators** are good for hand-drawn single shapes and key drawings; weak at constant sequences. Clean the edge, put onto the same centre.

## Five shader moves that cover most
1. **Flow.** Scroll two copies at different speed and size and multiply. Bending: a second slow noise shifts the coordinates. Along a painted direction: two phases, each faded out before it stretches.
2. **Erosion.** `alpha = smoothstep(t − w, t + w, noise × shape)`, t rises over life. Holes grow, thin necks tear. Gives also hot edges (second threshold). Better than fading for almost everything except fine mist.
3. **Gradient mapping.** Store grey (heat, density); colour comes from a small strip. One sheet becomes fire, poison, dust, and can be changed at runtime.
4. **Rim light** (view against normal): balls of energy, shields. Flat surfaces have no rim.
5. **Soft intersection:** fade over 5–30 cm where the card meets a surface. With flat ground a fade by *height above the ground* costs nothing and is enough **(T)**; comparing with scene depth needs the depth picture (extra pass or depth texture), so use it only where walls and objects cut the smoke. Keep something solid at the contact, or it floats.
Also: distortion of the picture behind (small, soft mask, never over text), push by a round field when someone walks through.

## A small volume: one body instead of many cards
What finally gave connected smoke and flames that tear, after puffs and crossed cards had failed **(T)**. A box around the effect; for each pixel a ray walks through it in 40–50 steps and adds up density and light. Order of work, also for other engines:
1. **Skeleton first.** Smoke: 12–20 points that leave the chimney one after another, *each keeps its own drift* and widens with age. The body is the distance to this line. Bend and gust are thus history, not a trick. Fire: 3–5 bodies on fixed places in the wood, joined foot.
2. **Subtract from the skeleton,** do not decorate it. A 3D noise that travels *with the material* (up, downwind) takes lobes out of it, about a third of the width; a second, finer one frays only the edge. The threshold rises with age or height: bottom firm, top torn. For fire this alone cuts necks and lets tips leave.
3. **Roll.** The middle runs ahead of the edge (shift the noise along the line, more in the centre). Without this the plume slides past like a printed tube.
4. **Light in the body.** Smoke: at each step ask density at two points towards the sun (near for folds, far for the whole). Bright side, blue-grey belly, a little light everywhere. First versions without this were a pale, smooth hose. Fire: colour from *depth inside the body*, not from height only; dark red thin edge, hottest place small and low.
5. **Contact.** Rays stop at logs or pot; density fades over 2 cm there.
6. **Paint it at half size,** starting point of the rays shifted per pixel, then blur by one pixel while putting it together, or a dot pattern stays.
**Price:** measured 10–12 ms per picture for *one* such effect filling the view at 1280 × 800 on a GTX 1650 **(T)**: two thirds of a frame. A later fire of clear, simple shape took 3.8 ms for the whole picture, place included (25–35 steps; samples outside the hot column skipped; ray stopped at the depth of solid things), and 1.7 ms at half resolution with 13 steps. So: one hero effect near the camera, never ten of them; on phones only with such a small setting and after measuring there, which we have not done. For everything else **record it**: play the volume from the needed side with fixed camera, save density and light directions as a sheet (above), and use cards. That way the good movement also reaches the weak device.

**Fire example, same scene, GTX 1650, 1280 × 800 (T):** volume at three-quarter size 6.4 ms for the whole picture, recorded as three sheets on five cards 2.6 ms, the place itself included (the maker's measurement). Record sheets **as light, not as paint**: saving through an ordinary picture canvas divides by transparency, cuts off bright values and bakes in grey edges. Read the raw pixels and add them at play. Not measured on a phone.

## Trails
Points with *time*; width and wear by age; cross direction from path and view, or real blade width; cut at teleport; texture along the metres, not over the whole length.

## Blending: glow or cover?
- **Cover** (alpha): smoke, dust, water, paint. **Add:** fire core, sparks, light. Added light cannot darken and burns out on bright ground, so test at noon.
- **Premultiplied alpha** does both in one material: colour × alpha for covering, alpha small with bright colour for glowing. A flame that turns to smoke needs only alpha to rise. Never divide by alpha before tone mapping for glowing things: thin parts turn into grey film **(T)**. three.js: `premultipliedAlpha: true` with colour already multiplied (custom blending ONE, ONE_MINUS_SRC_ALPHA).
- Dark or white fringes: wrong or double multiplication, or colour under empty pixels. Fill colour outwards into the empty border.
- Order: solid things first; transparent ones from far to near, depth *test* on, depth *write* off. Things that pass through each other: split, or cut-out with dithering.
- Colour textures sRGB; masks, noise, normal, flow, heat **not**. Calculate linear; tone mapping once at the end. Interface after distortion and bloom.

## Light on effects
Unlit smoke in a lit world is what makes effects look foreign.
- *Cheapest:* tint with ambient + sun colour × one value per system, changing in time and at the door.
- *Better:* light and shade drawn into the picture, turned with the light only for small angles.
- *Good:* **directional light sheets.** The same cloud lit from 4 or 6 sides, saved in colour channels; at runtime mix by direction to the lamp. Moving suns and torches work, backlight too with six. Used in Skull & Bones' development (four + heat) and found in Battlefront II (six) **(S)**. Normal maps on volumes give a stone-like look.
- Fire and smoke in one: smoke light + heat through a colour strip.
- *The effect as a lamp:* one real light per event with short life, no shadow; or paint its light into ground decal and near objects. Set colour from the middle, not from the white core.
- Bloom supports a bright thing that already has a shape. Without it, it must still be good.

## three.js notes (December 2026; read the current docs)
- A raw `ShaderMaterial` gets **no** tone mapping and **no** conversion to the screen by itself. End the fragment shader with `#include <tonemapping_fragment>` and `#include <colorspace_fragment>` (or do both once in the output pass of a composer), or colours come out dark or washed.
- Instances inside one `InstancedMesh` are **not** sorted. For covering smoke: write the instances from far to near each frame (cheap up to some thousands), or birth order when all drift away from the camera.
- `InstancedMesh` or instanced geometry with own attributes: one draw call per material. `Points` are square, size-limited, disappear when the centre leaves the picture.
- `WebGLRenderer` + `ShaderMaterial`/`onBeforeCompile`; `WebGPURenderer` uses TSL node materials, falls back to WebGL 2, and does **not** take classic ShaderMaterials or the old EffectComposer. Choose at project start.
- GPU particles: TSL `compute`; own example shows 200 000 records but promises no speed on phones **(S)**. Under a few thousand, plain JavaScript is easier.
- Library *three.quarks* (MIT, batched particles). Check licences of sample textures separately.
- `DecalGeometry` distorts at corners. `renderer.compileAsync` before first use: [performance.md](performance.md).
- Freeze moving bounds: set `frustumCulled = false` or correct bounding spheres, or effects vanish at the picture's edge.
- One clock for all, handed over by the game; pause and slow motion then work by themselves.

## Living together
Prefix, folder and *one* place for wind, time, seed, quality and comfort settings. An effect has `start, update, stop (let it finish), kill`. Position from the outside, rules never from the picture. Each one can be played alone on a test page with grey, bright and dark ground.
