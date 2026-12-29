# Nature, sky and weather

Natural things look false when they are scattered. They look true when they are **sorted by a cause**. Cards for 37 places with sizes and sounds: [places and nature](research/places-and-nature.md).

## Order of causes
rock and slope → water → soil → light and wind → plants → animals and people → weather today

Build in that order, even in a tiny garden. Each layer reads the one before it. Keep simple maps: height, slope, wetness, exposure, distance to path, date of the last disturbance.

## Ground and rock
- The ground is never one flat plane with a texture. It has a fall for water, a worn path, a raised edge, a hollow.
- Give a rock mass **one structure**: direction of layers, direction of cracks, hard and soft bands. Continue it around corners and across gaps.
- Loose stones have a parent. They lie below the scar they fell from, large ones furthest, with the same colour and angles.
- Stones sit in the soil with dirt and grass at the edge. Three sizes, few large, many small. One in ten standing on its tip destroys the rest.
- Where two grounds meet, something happens: grass thins, gravel spreads, mud darkens. A sharp line needs a builder.

## Water
- Water lies level in rest, runs downhill, and joins. Start from there: draw where a drop goes.
- Rivers cut the outer bank and leave a bar on the inner one (**S**). Both sides alike means nobody asked.
- The edge sells it: darker wet band, foam where it breaks, float line on posts, sorted shells and rubbish at the last high level.
- Colour comes from depth and bed, brightness from sky. Still water shows what is really there; do not let it mirror a missing world.
- Wet ground is darker and shinier; puddles sit in low places and stay under no roof.

## Plants
- Choose by wetness, light, soil and care. The same mix everywhere is a carpet.
- Place parents, then groups around them, then rare strays. Seedlings in the clearing, few under dense shade, dead wood where nobody removes it.
- Shape a tree as trunk, main branches, **masses of leaves with gaps**, then edges. It carries lean, wind and neighbours in its shape. Check from below and from above.
- Grass: ground colour close to grass colour, clumps with gaps, bent on paths, taller at posts and walls. It is thin where feet pass.
- Leaf cards need clean edge colour, cut close to the leaves, no flat side visible on the main path, and a shadow made from the same shape.
- Wind has one direction and travels across the field. Roots stay, tips move, heavy things follow later. Everything swaying in step is a curtain. How to build it: [alive.md](alive.md).

## Snow, sand, mud, dust
They fall or blow, so they have a direction. They collect in shelter, leave edges bare and round things off. White on undersides, or equal thickness all over, betrays a height mask. Feet, wheels and doors clear them.

## Sky
The sky is the largest light and often the largest shape in the picture.
- Decide sun height, haze and cloud layer once, and give the same answer to light, shadows, fog, reflections and sea.
- Clouds are layers with bases at the same height, larger overhead and thinner bands at the horizon; groups and clear areas, not cotton balls spread evenly.
- Keep it quiet behind anything the player must follow.
- Look for the seam, the pinched top, a visible repeat and a horizon that does not meet the ground.

## Distance
Near: shapes and contact. Middle: groups. Far: two or three flat ridges that lose contrast and drift toward the sky colour. Far things keep a **recognisable outline** and lose everything else. Repeat no far mountain in one view.

## Weather as a sequence
Rain is not a particle effect. It is: light changes → wind → first drops → sound on each roof → wet surfaces → gutters → puddles → drip after it ends → drying from exposed places first. Pick the parts the scene needs and keep their order. No rain under roofs, on lenses indoors, or in reflections of dry rooms.

## Living things and movement
Give each moving thing a reason, a pause and a reaction. Birds leave when the player comes and return after quiet. One near reaction is worth more than ten loops far away. Watch at double speed: loops that start together become visible.

## People in nature
Paths follow the least effort and cut corners. Fences follow property, then lean where the ground is soft. Houses stand above water level, with steps, drains and a dry way to the door. A village needs reasons for its place: water, crossing, road, trade.

## Building nature in code
How each thing grows or breaks, and how to model it step by step: [trees](making/trees.md), [plants and ground](making/plants-and-ground.md), [rock, land, water, sky](making/rocks-terrain-water-sky.md). Read the one you build.

Most code-built nature fails in the same places. Each row was seen in a real test.

| Part | Trap | Do this |
|---|---|---|
| Open ground sheet | Automatic normals turn it upside down; a sunny hill goes black | Force every face to point up, then check back faces |
| Ground meets sea | Straight sheet edge, rings of foam around single stones, foam on one side only | Follow the real line where ground height equals sea level; one uneven band all round; look from above |
| Natural and cut stone | One shared material puts brick joints on a cliff | Separate materials for grown and built things |
| Scattered plants | Grass grows through steps, boxes and barrels | Keep-out list with every hard object, not only path and house |
| Shrubs and heather | One faceted ball reads as a gemstone | Several unequal lumps with gaps, sunk in the ground, base darker, colour close to the grass, a few twigs breaking the outline |
| Grass tufts | Loose pale spikes with equal gaps | Clumps of 5–9 blades fanning from one point, base in ground colour, dense near walls and posts, none where feet pass |
| Wind-shaped trees | Every tree has the same layered crown | Trunk leans away from the wind, crown short on the windy side; vary height, lean, gaps; two or three shapes, turned and scaled |
| Clouds | One flat disc looks like a saucer | 3–5 overlapping lumps with one common base, none in the middle of a key view |
| Stars | A lit grid cell becomes a square | Small round distance inside each cell, uneven brightness, few bright ones |
| Light beam | Hard disc at the end of the cone | Fade along the length and toward the outline; test from the side and from behind |
| Low sun or moon on water | White clipped block, or visible large triangles | Lower the strength, broken streaks, finer mesh near the camera |
| Doors and gates on a slope | Bottom rail cuts the uphill ground | Test the whole swing |
| Old lamp glass, windows | Everything called "glass" glows at night | List what is powered tonight; only that gives light |

**Golden hour:** the side facing away from the sun is most of what the player sees. If grass, tree sides and path in the foreground are nearly black, raise the light from sky and ground, not the sun. A late sun makes long shadows; it does not make the afternoon dark.

## Quick faults
| Seen | Cause | Fix |
|---|---|---|
| Rocks like potatoes in a field | No parent, no embedding | One crack structure, sink, add small debris |
| Forest like a plantation | Equal age and spacing | Groups, gap, fallen tree, young ones in light |
| Plastic lawn | One green, one height | Large soft colour areas, wear, clumps, edges |
| Water like glass or jelly | No edge, no depth, wrong movement size | Shore band, depth colour, smaller slower waves |
| Hill like a wrinkled cloth | Noise as terrain | Ridges and valleys that drain |
| Objects float on the slope | Centre used for placement | Several contact points, foundation or embedding |
