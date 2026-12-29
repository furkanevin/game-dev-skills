# Building it

How to go from an approved layout and concept to objects that hold together. Deeper: [methods](research/building-methods.md), [engine side](research/environment-technology-and-performance.md).

## From a concept picture to a space
A concept is one view. It has no back, and parts of it may be impossible.

1. Mark in three colours: what is **seen**, what is **guessed**, what you **change on purpose**.
2. Find the camera: extend long parallel lines to their vanishing points, solve lens and tilt (fSpy or the formulas in the research). Lines that do not agree mean the picture is not one real camera. Generated pictures often are not.
3. Draw plan and section with sizes. Wall thickness, floor thickness, stairs, door swings. Impossible stairs show up here.
4. Render plain boxes from the same camera and lay them over the concept. Compare at least eight named points, near and far. Start by looking into anything above 1% of picture width on average or 3% at worst.
5. Then walk behind everything and design what the concept never showed.

"Close but not the same" is measured, not argued: overlay, flicker between the two, list differences **region by region** (3 × 3 grid: main shape, gap, edge direction, value, colour, density). Fix the largest first. Repeat after every round.

Ask for or generate more views when you can: from the front corner, from behind, from above, plus close-ups of materials. Separate pictures contradict each other; settle each conflict in writing before building.

## Order
Big structure → openings → fixed equipment → furniture → what is used → traces → small things → loose things. Finish one small corner completely, in the engine, with a character, before spreading out. It shows wrong rules while they are cheap.

## How parts meet
Most ugly scenes fail here, not in the models. Give **every pair** of touching or near objects one relation, in a list:

| Relation | Must be true |
|---|---|
| Rests on | All loaded feet touch the **right** surface; weight is over them; soft things give way |
| Fixed to | There is a bracket, screw, weld or joint, with material behind it |
| Hangs from | An upper support exists; length and sag fit; it clears what is below |
| Leans on | It has a foot, an upper contact and a reason not to slip |
| Grows from | It comes out of soil, crack or wood, not out of tile or air |
| Embedded in | The edge shows it: grout, soil, frame, snow |
| Passes through | There is a hole, a ring or a sleeve |
| Moves against | The whole sweep is free: doors, drawers, lids, wheels |
| Apart | A visible gap on purpose, no accidental crossing |

Then:
- **Outer things are built from finished inner things.** Cloth from the table's real edge, snow from the roof's real shape, a frame from the real opening. Modelling them separately and pushing them together gives gaps or crossings.
- Between "gap" and "crossing" there is a designed joint: overlap a little where it is hidden, fold or roll the outer edge over the contact, and keep visible what matters. Test from low, high and close, not only from the front.
- Things on a slope: check every foot. Level the furniture, step the foundation, let trees stay upright.
- Dirt, water, paint and wear stay on the surface they belong to. They do not run across onto a neighbour, or over something that lies on top.
- Contact changes both sides: dent, dust line, stain, shadow, worn paint, bent grass.

How single things are really made, used and worn: [props and furniture](making/props-and-furniture.md), [buildings and interiors](making/buildings-and-interiors.md).

## Kits and unique pieces
Use a kit when parts repeat or the layout still changes. Make it unique when it is seen once and close.
- One grid, one pivot rule, one wall-thickness rule. Trial: 0.25 m steps, 2 m bays, 3 m storeys.
- Needed parts: straight, short filler, inner and outer corner, T, end, opening, step, broken end. The corner owns the thickness once.
- Close a loop with four turns; the last piece must meet the first within 1 mm.
- Look along ten bays. If one stain appears ten times, take it out of the texture and place it once.

## Edges, normals and thin things
- Perfectly sharp edges look unreal, equal rounding on everything looks inflated. Rounding follows material and use: folded metal 1–3 mm, worn stylised stone 10–30 mm.
- Shade flat faces flat: bevel plus face-weighted normals. Look at them with a moving highlight.
- Give paper, cloth, glass and leaves a visible thickness or an edge highlight where the camera comes close.
- Cables sag between real ends; cloth hangs from real points and never waves where it is pinned; ropes are tight only under load.
- Glass needs frame, edge and reflection before transparency. Mirrors and shiny floors must not show missing rooms.
- Hanging cloth, coats and flags need at least three unequal layers or a bent mesh. A cone with a ball reads as a skittle.
- Lamps, signs, shelves and handles show **what holds them**: arm, bracket, chain, screws. The shade meets the arm, and the pool of light begins at the shade.
- Text: check spelling, mirroring and direction from the player's side. Draw it from real letters, not from an image generator.

## Textures
- Choose density from the **screen**: about 1–1.5 texture pixels per screen pixel at the closest lasting view. With 1080 px and a 60° view, one metre covers about 468 px at 2 m, 187 at 5 m, 47 at 20 m.
- Neighbours share the same density. More than twice or less than half stands out.
- Pick the method: **tiling** for large plain areas, **trim sheet** for edges, frames and rails, **unique** for heroes, **vertex colour or masks** for broad change, **decals** for single events.
- Wood grain runs along the length of each piece. Posts and rails need different directions; on a counter or panel compare the grain with a hand, or it turns into stripes.
- Puddles, stains and damp have uneven, soft edges. A circle or rectangle of one opacity looks like a lid.
- A tiling texture contains material only. No stain, no knot, no light, no shadow.
- Leave wide borders in atlases, wider for textures seen from afar. A 16 px border is 1 px after four reductions.
- Three-plane projection hides seams on rock, costs up to three times the reads and must follow moving objects.

## Materials
In plain grey light, without colour, each family must still be different: through **edge, roughness, highlight shape and large relief**.
- Roughness carries more truth than colour. Vary it by touch, dust, damp and polish.
- Base colour holds no shadow and no highlight, except in styles that paint them on purpose.
- Metal is worn where it is handled and rusts where water stays. Wood darkens at the hands and greys in the sun. Plaster breaks at corners and stains below openings.
- **Wear needs four words: source, path, receiver, age.** Water: from the gutter, down the wall, stops at the ledge, two winters. Noise over everything is dirt without a cause. White edges everywhere are the best known sign of an automatic mask.
- Remove one cause in your mind; all its marks must disappear together.

## Dressing
- Place by use: the hand reaches from here, so the cup is there. Put down what a person needs for one task, then remove what they would put away.
- Vary in groups: three close, one apart, one missing. Even spacing and random rotation both look mechanical. Factory-made rows stay regular.
- Same object twice in one view: change its use, state or side, not only its angle.
- Leave empty places. A shelf with a gap is used; a full one is a catalogue.
- Move, colour or size nothing so that it looks like a pickup, unless it is one.

## Scripted building
First results of scripted scenes repeat the same faults. Two test places needed two repair rounds each. Look for these before anyone else does:

| Seen in the first version | Repair | Rule |
|---|---|---|
| Roof turned inside out | Sign of the angle | Look at every rotated part from two sides |
| Path ends beside the door | Path aimed at the house, not the entrance | Connect uses, not objects |
| Lamp covers the menu | Placed in plan, never checked from the camera | Check overlaps in the picture, not in the plan |
| Five cups in a row, evenly spaced | One loop, one distance | Group by use: two waiting, one in use, one with a trace |
| Walls bare, no ceiling, no outside | Only the asked objects were made | A room needs a top, an opening and something behind it |
| Boxes standing for objects | Placeholder survived | List all placeholders and replace or remove each |
| New prop hides an older one | Added in the last round | After every addition look at all cameras again |

- Keep a list with a stable name, parent, size, position, relation and source per object. Output is made from it and can be remade without touching hand-placed things.
- The same seed gives the same place. Randomness is tied to position, not to order, so one change does not move everything.
- Place big before small, forbidden zones first (paths, doors, views, play space), then clusters, then single exceptions.
- Turn first, tilt second: put the turned object in a parent, tilt the child, then set it down again. One combined rotation sinks a corner.
- Lay out signs and tables with the **longest** word measured, not with the first one.
- Set objects down with several rays at their feet, on the tagged surface, not one ray at the centre.
- After running, look. Scripts make even spacing, equal sizes and right angles unless told otherwise.

## Generated and ready-made assets
- Images from generators are good for mood, big shapes and textures; they invent supports, text and backs. Meshes from them are good for far or organic things; check hidden holes, melted parts, triangle count, baked light. Rebuild moving parts and anything touched.
- Bring everything through one room before use: size, pivot, edge softness, density, palette, roughness, age, naming. Then compare beside a finished asset in grey light.
- If fixing takes longer than building from boxes, build.
- Read the licence on the official page on the day of use. Keep a list: address, author, licence, date, changes, required credit. Free to download is not free to publish.
- Ask before downloading large files, creating accounts or paying.

## Prove that the change arrived
After every export: open the **exported file**, not the source. Compare part count, sizes, positions, texture slots, normals and one picture from the same camera. Check in the game that the new version is loaded (file time, cache, a visible marker). Many "fixed" faults were fixed in a file nobody was looking at.
