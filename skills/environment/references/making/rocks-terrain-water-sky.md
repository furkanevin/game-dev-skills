# Rocks, terrain, water and sky | Build a section through the landscape

> SOURCED = the linked page was read. OWN CONCLUSION and START VALUE = our reasoning, adjust by eye. Few of these recipes were built and tested; check each result with its own visual test. Take the parts the camera will meet; the rest is waste.

**OWN CONCLUSION** throughout except SOURCED passages. All dimensions and timing are **START VALUES**, in metres and seconds. Triangle counts are proposed per visible piece at near, middle and far detail, excluding shadow repeats. Roughness is an artistic 0–1 input, metalness zero. No performance or asset tests for this chapter. Use these numbers for a human-scale coastal study, then judge from the intended camera. Doubling an edge width doubles its projected highlight width at fixed distance, while halving grid spacing roughly quadruples faces over a fixed area.

## Evidence that changes the order of work

**SOURCED** [US National Park Service, Bryce Canyon Geodiversity Atlas](https://www.nps.gov/articles/nps-geodiversity-atlas-bryce-canyon-national-park.htm) describes differential erosion in the Claron Formation and spires, windows and fluted faces along fractures. That is a particular landscape. Borrow the relationship between weaknesses and surviving shapes. A basalt shore and a layered limestone wall need separate fracture drawings.

**SOURCED** [Maria Puchkova, Anna Kirilenko and Marina Chekhovskhih, Viking Village, 26 November 2019](https://80.lv/articles/001agt-stylized-viking-village-modeling-workflow-materials-lighting) describe an early rock sculpt becoming crumpled and illegible. They settled on a size inventory, basic forms in Maya, one major bevel and later sculpted cracks. Their water section describes calm-water foam decals and acknowledges the limitation in stronger waves. [Jack McKelvie, 9 September 2016](https://80.lv/articles/sculpting-desert-civilization-in-3d) describes transferring a reusable material setup to new rock meshes and rebaking. [Jakob Gavelli's Skylar & Plux breakdown as published by 80 Level, 7 September 2017](https://80.lv/articles/working-on-stylized-shaders-for-an-unreal-game) lists top deposition, world-scaled detail normals, elevation colour and a separate water-level tint. Use local geometry for breakage and world heights for shared deposits. Moving one rock uphill should take its fractures with it while leaving the old tide band behind.

**SOURCED** [Unity case study with Shedworks, Sable, 12 July 2022](https://unity.com/resources/shedworks-sable-modular-design-approach) describes low-poly models, hand-drawn textures and effects, and a noise shader automating aspects of terrain such as rocks. **OWN CONCLUSION** Keep the large fracture drawing explicit. Use the procedural layer to pick where subsidiary fragments appear along its foot. Compare a flat-colour silhouette with the shader disabled. If the cliff loses its direction, restore one long unbroken plane before adding marks.

### Working dimensions

| Piece and actual study dimensions | Build order and edge width | Triangles near / middle / far | Material and inspection |
|---|---|---|---|
| Angular block 1.8 × 1.25 × 1.1 | Parent slab, joint cuts, missing corner, .025–.065 bevel | 1600 / 340 / 54 | Roughness .76. Identify three dominant faces in grey. |
| Flat fallen slab 1.3 × .85 × .24 | Split along bed, snap end, .008–.022 chips | 560 / 120 / 24 | .8 dry, .43 wet. Thin edge must remain continuous. |
| Rounded cobble .24 × .16 × .10 | Flatten, abrade shoulders .025–.05, retain one flat | 160 / 44 / 0 | .55 wet. Contact shadow joins bed. |
| Cliff bay 8 wide, 6 high, 2–4 deep | Trace bedding, split joints, recess seams, .06–.18 lips | 6000 / 1300 / 190 | .82. Adjacent ledges meet at the same elevation. |
| Ground tile 16 × 16 | Drainage, ridge, bank, path, .2–.6 shoulder blend | 8192 / 2048 / 512 | .88. No light through shared edges. |
| Trail 8 × 1.25 | Cut shelf, tip across slope, soften .08–.22 | 640 / 160 / 32 | .73 compacted. Follow runoff across it. |
| Beach strip 12 × 8 | Bar, shallows, face, berm, .3–.9 transitions | 1536 / 384 / 96 | .85 dry to .32 wet. Expose a plausible bed at low tide. |
| Water patch 16 × 16 | Grid, displacement, fine normals, no bevel | 8192 / 2048 / 128 | .12–.28. Horizon continuous at tile swaps. |
| Foam reach 6 × .3 | Intersect, offset, taper, dissolve .04–.12 fringe | 192 / 48 / 0 | .6, broken coverage. No full white outlines. |
| Cloud study 120 × 68 × 46 | Base, rising volumes, eroded edge 3–9 | 2400 / 480 / 4 | Diffuse approximation .98 or unlit gradient. Silhouette reads against sun. |

## Decide which mass survived

Begin with a plan, a vertical section and a face drawing of one outcrop. Tilt a stack of beds by 7° toward the sea. Make one resistant bed .7 m thick, a softer separator .16 m, then another .38 m bed. In plan mark a dominant joint direction across the coast every 1.1–2.8 m and another oblique family at about 65° every 2–5 m. Vary spacing by changing where a fracture starts and stops. Keep orientation within roughly 8° inside a family. If every line crosses every other line, the result resembles manufactured paving. Terminate a thin crack at the next open joint and allow one large fracture to run across several beds.

For a different parent choose a massive block with few bed lines. Make the second joint family less frequent and leave broad quieter planes. For a broken shale-like verge compress the thickness and distribute many thin shards parallel to the source layers. For an abraded beach keep the parent proportions but remove protruding corners progressively. Stand the four variants beside each other without materials. If all become irregular balls, restore the largest intact face before adding surface detail.

### Cut a rock in five decisions

1. **Support.** Set a broad seated bottom and a narrower upper face offset toward the remaining parent wall. Draw an unequal five-to-seven-sided footprint. Extrude to two elevations with a shared tilt. Set one long edge almost straight and let the opposite side change direction twice. A symmetrical taper produces a pyramid. Move the top sideways before adding vertices.
2. **Fracture.** Use a plane through two marked edge points to slice off a wedge. In Blender bisect the mesh, clear the discarded side, close the boundary loop and check outward winding. Repeat with one steeper plane from the other family. Preserve the largest face at about a third of the visible area. If a front view resembles a jewel, reduce the number of similarly sized faces and keep adjacent coplanar triangles lit together.
3. **Missing material.** Near one joint intersection cut a smaller wedge out of the edge, leaving a fresh, relatively flat failure face. Duplicate its profile before removal to make a related fragment below. Carry the parent stripe through the fragment, then rotate it as one solid piece when it falls. A stripe that stays horizontal on every loose stone reads as paint projected through the whole pile.
4. **Edge history.** Bevel only the exposed shoulders first. Give old corners two or three cuts across a wider roll and a fresh fracture one narrow cut. Trim a short segment of the wide roll back to a flat plane. Keep creases where two sheltered surfaces meet. A complete luminous perimeter implies every edge received identical treatment. Look at the rock against the sky, then against its neighbour, to distinguish a real silhouette cut from a bright normal seam.
5. **Secondary relief.** On a high-detail duplicate use a flattening stroke constrained to a selected plane. Push vertices toward its average tangent surface over patches .12–.35 across. Protect the boundaries of major cuts. Carve a tapering crack at one weakness, starting at an open edge and narrowing from .035 to nearly zero over .45. Transfer shallow relief to a normal bake. Delete the entire relief layer and check that the rock still has the same identity. Noise that changes the main outline belongs in an earlier decision.

### Build a cliff from the same evidence

Block a continuous backing mass first so gaps reveal darkness or another face. Place the resistant ledge along the section. Set the weaker seam back .12–.35 where exposed and leave it almost flush inside shelter. Break the ledge where major joints intersect it. On one bay carry the crack upward and remove a column. On the next retain an overhang supported to either side. Walk the base looking up. A perfectly flat underside under every ledge means identical extrusion depth. Give one lower surface an inclined split matching the fallen slab.

Arrange the collapse by tracing possible paths. A detached block can stop against an obstacle on the first shelf. A smaller piece can pass through the gap and come to rest below. Put chips near the break, a related pile against the first obstruction and occasional pieces out on the apron. Avoid a universal size-to-distance rule. Place broad faces down on soft material, expose one corner above loose grit and let accumulating fines bury part of the contact. For a tilted slab point to two actual support positions and a third contact or embedment. If only the central pivot touches, the silhouette will float from a low camera.

Use three reusable bays with the same bedding elevations on both outside boundaries. Change what happens between them, such as an uninterrupted shelf, a deep cleft and a detached buttress. Keep one continuous material frequency across scales. A two-metre block should show more grain repetitions than a half-metre chip. Use upward orientation as one input to deposition, then remove deposits from exposed lips and surfaces under an overhang where the chosen material could not arrive. Uniform green frosting is a sign that slope alone controls growth.

## Terrain is a sequence of cross sections

Lay out a high divide, a receiving hollow and a continuous route to the sea before tessellating. Draw three transverse sections at the head, bend and outlet. Begin with a shallow rounded upper hollow, deepen the outside of the bend and spread the outlet into a low apron. Interpolate the long contours between these anchors. On a 16 m tile use .25 m spacing where the player walks. Spend additional edges on lips and banks. A vertical undercut needs a separate returning surface because one height at each horizontal position cannot describe both roof and floor. Hide its attachment inside the ground and sample the final collision surface from the actual traversable piece.

Release imaginary drops from the saddle, below the cliff and behind the house. At each step follow the steepest downhill neighbour. A loop or flat pocket needs a deliberate drainage outlet or visible standing water. If every route forms a straight ray down one direction, introduce a shallow spur that divides two flows and a concavity that reunites them. Keep a flatter shoulder where the path can actually be laid.

**SOURCED** [US Forest Service, Trail Maintenance and Construction Notebook, figure 2–5 and rolling contour notes](https://www.fs.usda.gov/sites/default/files/fs_media/fs_document/trail-maintenance-notebook.pdf#page=94) describes alternating rises and dips and a 3–5% outward tread slope. For a maintained 1.25 m hillside path that corresponds to roughly 4–6 cm across its width. This is a terrain reference for that kind of trail.

Cut a shelf through the hill, exposing a small uphill bank and rounding the downhill shoulder. Let the path climb, crest and dip before climbing again. Open a drainage exit at the dip. Bring material from the bank across the tread in a short fan there. In contrast a neglected sunken track can capture water lengthwise. Sink its centre .06–.14 and cut a small breach where flow escapes. A paired wheel track needs two depressions at the same axle spacing through each bend, with an elevated grassy middle where tyres seldom pass. If the route looks like a brown ribbon, disable colour. The cut, crossfall and worn exits should still explain travel.

## The moving boundary between sand and water

**SOURCED** [National Park Service, Beach Profile Changes](https://www.nps.gov/articles/beach-profile-changes.htm) describes calmer deposition building a berm, storm removal carrying sediment to offshore bars and energetic waves cutting a scarp. Draw the same beach in two states. A difference in foam alone will not carry the geological change.

For a sheltered reach, start offshore with a low submerged ridge, a shallow trough, an inclined wet beach face and a dry shelf above ordinary run-up. For a recent storm lower and widen the active face, interrupt the shelf with a short steep cut and move some displaced volume into the bar. Mark current water, recent maximum run-up and older debris separately. In plan follow elevation contours, allowing dark wet sand to reach farther inland through a hollow. Set glossy patches just exposed by a retreating wave, then dull them over 3–12 s. Keep a higher dull-dark band longer. If high tide lines all move with each ripple, separate the slow wetness memory from instantaneous depth.

At a rocky wall the same change of height travels only a short horizontal distance. On a shallow ramp it can sweep far inland. Locate the actual intersection by finding triangle edges whose endpoints lie on opposite sides of water height and interpolating the crossing. Join crossings along neighbouring faces. Test the steep and shallow sides together. Equal horizontal band width on both means the effect uses a fixed world outline. For moving waves update near crossings or use a depth comparison with the visible bed. Exclude water itself from that bed pass.

### Geometry, reflection and foam in order

**SOURCED** [Mark Finch, Cyan Worlds, GPU Gems chapter 1](https://developer.nvidia.com/gpugems/gpugems/part-i-natural-effects/chapter-1-effective-water-simulation-physical-models) describes Uru's combination of large geometric waves and finer dynamic normal detail, both derived from periodic components. Choose the dividing scale by whether a crest must move a silhouette or floating object.

Start a protected inlet with a 4 m wavelength, .08 m amplitude and 3 s period. Cross it with a weaker 1.8 m component at 24° and .025 m amplitude. Sample at least six to eight vertices per shortest visible geometric wavelength. Make finer .08–.3 m ripples tilt the reflected light without moving the hull. Derive surface tilt from the slopes of the same large waves. Look at the reflected lighthouse. A bright travelling pattern on a visibly flat crest means the displacement and lighting disagree. At far distance reduce the short geometric wave before thinning the grid.

First render what lies beneath. Compare water and bed distances along the same viewing ray in linear units. A small difference admits the bed colour. Over .4–2 m progressively absorb it toward the water colour. Then add stronger reflection at grazing angles and a broken highlight aligned to the light. In a stylised study replace this continuous depth response with two or three bands, retaining their correct order through shallows. If a foreground post acquires a bright refracted halo, reject samples whose depth falls in front of the water. When a second scene capture is too expensive use a sky gradient and selected silhouettes, checking that a large nearby wall does not reflect as open sky.

Foam needs a source and an end. On approach steepen the leading edge visually by concentrating bright broken shapes near the crest. At impact widen the band against the obstacle. Carry a few disconnected rafts away over .5–2 s, erode holes from within and fade the last fragments before the next front. In quiet water use a handful of hand-shaped decals near contacts. In surf move the active edge with run-up and leave older flecks drifting independently. A white ring around every rock usually means depth alone produces foam. Multiply proximity by arriving wave strength and exposure, suppressing the lee side. From overhead require at least one clear interruption and one detached patch per active reach.

## Sky geometry and style changes

**SOURCED** [US National Weather Service, glossary entry Cumulus](https://www.weather.gov/otx/full_weather_glossary) describes detached domes with a flattened bottom and bulging upper portion. [Guerrilla's SIGGRAPH 2015 cloud presentation abstract, Andrew Schneider and colleagues](https://advances.realtimerendering.com/s2015/) describes the Horizon requirement for evolving clouds responding to time of day and a 2 ms GPU target. The abstract describes a target, with no transfer to this phone budget.

For a mesh study mark a shared condensation level. Draw an irregular footprint, lift one tower to full height, a neighbouring rising shoulder to about 60% and a trailing broken edge to 20%. Unite overlapping masses before shading. Flatten only the lower portion and cut two recesses into the outline. The base should have depth when seen from below. If it becomes a saucer, remove the continuous rim and let part of the base dissolve before the main tower. Shade upward and sun-facing bulges separately from the broad cool underside. Move the whole bank across the sky while changing one rising edge more slowly. A scrolling highlight that crosses a stationary outline reads as projected texture.

For a volume, use the same footprint and vertical profile to bound density. Accumulate front-to-back opacity along a viewing ray. At each occupied interval estimate how much cloud lies toward the sun. Thick paths shade the interior, short paths brighten thin margins. Stop when almost opaque. Compare a low sample count against a doubled reference during a pan. If bands or temporal trails dominate, use layered captured meshes for that device. At sunset change the illuminated side along with water reflection. A permanently white edge facing away from the sun exposes painted lighting.

| Style | Retain, simplify and inspect |
|---|---|
| Realistic | Preserve joint scale, wetness history and separate wave scales. Remove surface noise until bedding reads at twilight. |
| Painterly | Make strokes follow beds, shore currents and rising cloud shoulders. Hold strokes in object space except drifting water. A pan must leave stone marks fixed. |
| Faceted and toon | Give each wall two main values and one chip accent. Use stepped depth and intermittent foam tongues. Reject any face brighter than every intended focal edge. |
| PS1 and PS2 inspired | Compare a painted 64² face with a 128² tiled face and actual bevels. Keep the shoreline silhouette stable when thin highlights disappear. |
| Voxel and pixel | Step strata consistently, animate foam in three connected shapes, move a cloud bank as one mass. If single cells blink independently consolidate them into two-cell runs. |
| Tabletop | Expose the ground section at the board edge, thicken overhangs and model a shallow tinted water inset. Check at board angle for uncovered seams and floating shore fragments. |
