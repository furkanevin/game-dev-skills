# From a picture to a maintainable set

Checked 2026-12-28. [O] denotes an opened official or first-hand page. [S] is a search lead only. [J] applies to all unmarked instructions, budgets, proposed algorithms and failure tests. Units below assume metres and final output pixels. Judge assets after export in the actual camera.

## Recover a buildable plan [J]

Obtain a front three-quarter view, a reverse view and a plan or high view if possible. Add an elevation for stacked interiors and a detail beside a known length. Three views are a useful request, never a proof of consistency. Label observations, inferred geometry and deliberate departures in separate colours. If only one concept exists, preserve its framing as one regression view. Draw the unseen service side from the action and construction requirements. Avoid extending a facade texture into a room the camera can enter.

1. Save original dimensions, crop and any lens metadata. Mark lines belonging to each family of parallel edges in the world. Extend at least three long lines per useful family. Fit intersections robustly by trying pairs and counting other lines near the intersection. Use normalized lines so residuals are in pixels. Short strokes amplify error. A different horizon per building suggests rotated buildings, a collage or a drawing with local perspective.
2. For square pixels, zero skew and estimated principal point c, two orthogonal vanishing points u and v imply f² = −(u−c)·(v−c). Use image pixel coordinates for all three. Horizontal field of view is 2 atan(width/(2f)). Reject a nonpositive answer. Try several plausible crop centres. Parallel projections, heavy distortion or unknown orthogonality defeat this solve. [O] [fSpy](https://fspy.io/) documents deriving camera parameters for matching. [J] A solver cannot determine a hidden room.
3. Form rays from inverse intrinsics. Normalize directions to the vanishing points, orthogonalize the second against the first, then take their cross product. Verify handedness, upward axis and image Y convention with a cube. Place an origin on a visible floor corner. Scale the reconstruction using a known segment on that plane. Intersect other rays with the floor using t = dot(n, planePoint−origin) / dot(n, ray). Discard near-parallel rays and negative distances. Recover heights by fitting a vertical line through the known base to the projected top.
4. Draw plan, elevation and section with a dimension chain. Mark wall thickness, ceiling voids, stair landings, door swings and camera paths. Put character and load proxies in first. A painted roof may imply a stair that cannot fit beneath it. Resolve the playable section and record the departure.
5. Render plain boxes at the concept aspect. Overlay at half opacity and flicker between frames. Compare at least eight named anchors spread over near and far planes. Try median error below 1% of image width and worst required anchor below 3%. Coherent drift suggests crop or rotation. Error increasing with depth suggests lens or mislocated planes. One wrong window suggests modelling. Hold out two anchors during fitting. Walk behind everything before adding detail.

## Make a small kit earn repetition

[O] [Fallout 4 modular design session description](https://gdcvault.com/play/1023202/-Fallout-4-s-Modula) connects modular production and iterative layouts to the number of locations a team must build. [J] Choose a kit when routes change or construction repeats. A unique warped shrine may be faster as one shell with reusable hardware. Charge the kit for its test room, junctions and material variants before counting savings.

Start with 0.25 m placement increments, 2 m bays, 3 m storeys and a separate thickness such as 0.20 m. Decide whether dimensions run between centre lines or finished faces. Use one convention per family. Put wall pivots at the lower start on the reference line, floors at a grid corner, rotating parts at physical pins and props at stable supports. Store socket ID, type, position, outward normal, up vector and allowed mates. To connect, map the child socket onto the parent with opposing normals and common up. Apply parentWorld × parentSocket × halfTurnAboutLocalUp × inverse(childSocket). Test determinant and transformed endpoints.

Create straight, short filler, inside and outside corner, T, end cap, opening, vertical transition and damaged termination. A corner must own the thickness once. Draw ownership in plan. Recess a jamb into an opening module and keep collision separate from decorative trim. Build a rectangular loop, offset corridor, stair return and stacked corner. Rotate each piece four times. Compare final socket error to 1 mm in the local test room. A uniform gap equal to wall depth means competing conventions. A widening gap suggests nonuniform scale or accumulated angles. Fix the rule before covering seams.

Use repetition at believable intervals. Structural bays repeat. Signs follow tenants. Wetness follows exposure. Provide two or three interchangeable infills and a continuous trim datum. Keep a long sight line test of ten bays. If the same broken tile is visible ten times, remove it from the base, assign rare damage by event and use a district-level overlay. A regular barracks can retain identical construction. Vary occupancy rather than architecture.

## Spend texture where the camera can see it [J]

For a perpendicular metre of surface use P = viewportHeight / (2 × axialDepth × tan(verticalFov/2)). At 1080 px and 60° this gives 468 px/m at 2 m, 187 at 5 m and 47 at 20 m. Try 1–1.5 source texels per projected pixel at the nearest sustained view. An inspectable sign needs a separate target. A wall four metres wide at 5 m needs about 748–1122 horizontal texels if unique. Tiling reuses storage. Compare facing and grazing views with a numbered checker. Foreshortening needs filtering, not simply larger maps. Measure the visible UV derivatives or project triangles where depth varies.

### Trim, tile or unique

- Trim sheet. Use for repeated rails, reveals, panel lips and cornices. Allocate strips by physical widths and density. A 0.1 m band at 512 texels/m needs about 51 texels across before padding. Orient UV length along the uninterrupted axis. Reserve cap islands. Bake bevel normals and colour-neutral wear on an aligned high-detail strip. Never mirror lettering. Test minified strips against a saturated neighbour. A four-level reduction shrinks 16 base pixels to one. Dilate gutters, limit unsafe mips or use separate repeating textures. The cost is constrained proportions and junction work.
- Tiling surface. Build a seamless square containing material, not a unique event. Wrap it in a 4 × 4 preview and inspect all channels. A repeated dark stain is visible long before repeated sand grain. Split broad variation into a larger mask controlled by drainage or construction. Preserve brick course and grain orientation. Random rotation is expensive and wrong for directional materials.
- Triplanar. Use on rough continuous rocks and difficult terrain cuts. Compute weights from abs(unitNormal) raised componentwise to a trial exponent 4, divided by their sum. Sample the three perpendicular planes at common physical scale. Correct negative-face handedness. Rotate decoded tangent normals into the common space before blending and normalizing. A three-map material can require nine texture reads instead of three before extra layers. Use object coordinates for moving pieces. World projection swims on a rolling stone. Bake or unwrap hero faces where seams cross lettering.
- Vertex masks. Put coarse dirt, wetness or moss weights on a mesh whose vertices can resolve the boundary. Try edge lengths below half the narrowest transition width. Normalize weights and reserve a clean default. A 0.1 m puddle cannot be described by vertices 2 m apart. Switch to a small mask decal. Verify colour attributes are treated as data and remain available after simplification.
- Decals. Use for a unique scrape, leak, label or footprint. Clip a projection volume to the receiving layer and reject steeply opposing faces. Start with a 0.5–2 mm local lift on a metre-scale nearby prop only if using overlay geometry. Check distance flicker and side gaps. Prefer depth-aware projection or baked compositing when the camera can graze. Sort overlapping paint by event time. Repeated translucent layers cost fill and can leak across corners.

### Edge and wear

A bevel gives a real profile and a changing reflection. Try 1–3 mm on close folded hardware, 10–30 mm on worn stylized stone, one segment for a cut and two or three for a visible roll. Clamp below half the narrowest adjacent span. Apply intended scale first. Recalculate normals after topology changes. Weight broad adjacent faces more heavily when computing shared corner normals so a narrow strip does not bend the apparent large plane. Preserve required sharp splits. This changes reflection, never silhouette. Under a moving test highlight, pinched corners point to overlapping bevels or skinny triangles. A bowed flat panel with sound topology calls for a normal split or weighting change. Freeze triangulation before normal baking and compare the exported version under the same light.

Generate wear as source, transport, receiver and age. For rain cast from sky toward exposed ledges, accumulate downhill, stop beneath overhangs and streak below outlets. For touch sample hand arcs on the handle, reduce loose dust and vary roughness. For sun integrate exposed orientation over the intended season, then preserve unfaded shapes under removed fixtures. For soot start at an outlet, rise and deflect under a lintel with the air current. For feet accumulate actual route samples, widen by stance and reduce a dirt reservoir after each clean step. Cavity masks locate protected buildup. They do not explain every exposed edge turning white. Toggle each driver and verify the corresponding marks vanish together. Bake stable maps for phones.

## Thin, moving and deceptive surfaces [J]

Object | Build and use | Cost, failure and separating check
---|---|---
Glass | Give a nearby pane a frame, edge thickness and reflection cue. Use one lightly tinted proxy for distant windows. Keep opaque mullions separate. | Nested transparent layers sort poorly. Orbit past a second pane. If objects swap order, separate panes, simplify or use opaque room art.
Water | Start with an opaque tinted bed and moving normal surface. Tie foam to impacts and shallow boundaries. Use real displaced vertices only where silhouettes or floats demand them. | Reflection views and depth sampling cost more than colour. Freeze waves, check shore contact and disable refraction to isolate halos.
Leaf cards | Cut the polygon close to clusters, leave colour dilation around transparent texels and put the stem at the pivot. Author backs for views from below. | Large transparent rectangles waste pixels. Replace with solid diagnostic panels and inspect overlap from ground level. Trim or group crowns.
Grass and fur-like fibres | Build a base colour mass and sparse tapered wedges at silhouettes. Pack root-to-tip weight. Bend tips along a shared gust field. | Hairline coverage sparkles. Walk sideways at reduced resolution. Widen fewer clumps and fade detail into the base.
Cloth | Define pins, gravity, tension lines and thickness at hems. Shape broad suspended folds with curves. Reserve simulation for contact that affects play. | Uniform sine waves move pins. Freeze wind and draw attachments. Multiply displacement by distance from anchors.
Cables | Store endpoints and local connector tangents. Use a sampled curve with a downward term 4s t(1−t) for chosen sag s, t from 0 to 1. Sweep a tube with parallel-transported frames. | Quadratic sag is an approximation. Check floor and door clearance along every segment. Subdivide until projected chord error is below 1 px or bake distant lines.
Signs | Reserve a plain field. Keep translated text live where length varies. Render baked art from verified strings and licensed fonts. Orient front and baselines explicitly. | Tiny strokes and mirrored UVs destroy reading. Test the longest label at decision distance. Try 12–16 px cap height as a starting experiment, then require actual reading.
Interior mapping | For unreachable windows transform view ray to facade space. Offset into the room, intersect the nearest positive exit plane of a repeated box and sample the hit wall, ceiling or floor. Vary occupancy by window ID. | No real entry, cast shadow or correct free-standing furniture. Oblique views expose repeated boxes. Switch to shallow geometry on the ground floor.
Sky | Separate distant direction-only sky from nearer translating cloud or hill layers. Match horizon, exposure, sun vector and reflection source with lighting. | An infinite background cannot supply close parallax. Translate sideways then rotate 360°. Repair dome seams and split nearer ridges.

## Deterministic construction [J]

Keep a neutral manifest. Each record holds stable ID, parent, source, dimensions in metres, local matrix, collision proxy, socket frames, material family, variant seed, generation version and authored override. Store source and generated output separately. Regenerate a fresh collection, compare it with the previous one, then swap references. Never clear unrelated user objects. Put exclusions, forced placements and locked sight lines ahead of decorative scatter. Save rejection reasons per cell. A changed seed should never move a hand-placed clue.

### Common generator sequence

1. Snap input plan vertices once. Reject zero edges and self-crossing outlines. Offset wall lines using a bounded miter. Split at openings and crossings. For each local wall rectangle subtract the union of opening intervals per vertical band, then extrude remaining rectangles. Cancel coincident internal faces. Build lintels, reveals and caps with the same opening IDs. Test adjacent doors and an opening at a corner.
2. For a simple gable choose ridge direction, project footprint to a local rectangle, take half-span times tan(pitch) for rise and add overhang before finalizing eaves. Split complex footprints into documented wings. Intersect roof planes and trim valleys. A stack of complete roofs leaks into rooms. Send runoff along each slope to a real gutter. Inspect interior section and aerial view.
3. Resample road centre lines by curvature. Offset by half width on the ground plane, bevel sharp miters, union junction patches and reconcile shared heights. Assign UV length by cumulative arc distance. Smooth grade over a vehicle wheelbase and cut or fill verges. Test camber and wheels on tight corners. Markings crossing the outside edge identify a bad offset.
4. Build an exclusion field from paths, foundations, water, camera and gameplay volumes. Hash world seed, integer cell, species and candidate index into separate streams for position, size and variant. Never use generation order as identity. Sample environmental suitability before any expensive overlap work. Place large parents, clusters, edge plants and traces in that order.
5. Use a spatial hash of occupied footprints. Check all cells touched by the candidate expanded by maximum neighbour radius. Reject distances below the sum of protected radii, then test oriented proxies where circles waste space. Give adjacent chunks a shared candidate halo. Resolve conflicts by stable priority over the same neighbourhood on both sides. Test loading in opposite orders.
6. Cast down to tagged ground from above the local maximum. Test centre and support corners. Limit tilt for buildings, align stones partly to normal and keep tree trunks mostly vertical. Fit a base plane and reject residuals larger than a chosen support tolerance. A buried root and a table leg need different rules. Run a swept volume for moving items. Draw accepted and rejected examples in separate colours.

### Implementing the same data

[O] [Blender source](https://github.com/blender/blender/blob/main/scripts/modules/_bpy_types.py) defines from_pydata with vertices, edges, faces and optional flat shading. [J] Blender Python design sketch for an existing writable collection and validated right-handed arrays. API execution and version compatibility not verified. Keep mesh vertices local and face winding outward. Use explicit data references, separate shared mesh data from object transforms and inspect evaluated modifier output before export.

```python
def add_piece(bpy, collection, key, vertices, faces, matrix):
    mesh = bpy.data.meshes.new(key)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(key, mesh)
    collection.objects.link(obj)
    obj.matrix_world = matrix
    obj["source_id"] = key
    return obj
```

[O] [Blender 4.4 Distribute Points on Faces](https://docs.blender.org/manual/de/4.4/modeling/geometry_nodes/point/distribute_points_on_faces.html) documents minimum-distance Poisson placement. [J] In Geometry Nodes use a tagged surface selection, multiply density by habitat masks, distribute, select instances by stable ID, align locally and remap scale within the family. A single minimum distance cannot guarantee clearance for mixed sizes. Process large and small sets separately and validate in script. Preserve instances during editing. On export test one repeated tree and one attribute-driven clump. If the destination loses variation, bake transforms and supported attributes or export placements separately.

[J] In three.js terms, convert coordinates once on import, group by cell, geometry and material, compose one matrix per accepted placement, upload once and recompute group bounds. Keep a reverse index from instance slot to stable ID. Use individual objects for frequently manipulated heroes. A material variation encoded only in a Blender node graph needs a baked texture or an equivalent runtime shader. Compare exported triangle counts, UVs, tangents, material slots, pivots and IDs against the manifest. See the technology report for versioned calls.

## Generated and sourced assets

[O] As checked 2026-12-28, [Adobe’s feature list](https://helpx.adobe.com/creative-cloud/apps/generative-ai/creative-cloud-generative-ai-features.html) identifies Text to Texture and Text to Material in Substance Sampler. [Adobe’s Firefly FAQ](https://helpx.adobe.com/id_id/firefly/web/get-started/learn-the-basics/adobe-firefly-faq.html) permits commercial projects using non-beta Firefly outputs. [J] Verify the actual model and feature terms before release. Do not extend this statement to every partner model, input, beta or Sampler output.

[J] Use generated images to compare massing and mood. Request consistent lens, dimensions and landmark IDs across views. Treat invented backs, illegible text, contradictory vanishing points and impossible supports as hypotheses to repair. For texture proposals inspect a tiled preview, remove baked light, reconstruct independent roughness and check normal direction under rotating light. For generated meshes inspect cross sections for fused handles, hollow bottoms, duplicate shells and excessive triangles. Rebuild moving parts, unwrap, bake from the original and make simple collision. Reject if rebuilding exceeds a clean primitive kit.

[J] A generated world can suggest sight lines or provide a distant plate. Test lateral motion, backside, depth edges, navigation, editable surfaces and export before investing. A convincing camera path can hide holes at every other angle. Keep editable local structure and rights evidence. [O] On 2026-12-28 [World Labs’ discontinuation notice](https://docs.worldlabs.ai/discontinuation) schedules Marble and its API to end 2027-01-08. [J] This illustrates dependency risk. Output licence for that service was not verified.

### Source ledger, checked 2026-12-28

[O] Official evidence for the named scope only. Recheck the exact listing and agreement at acquisition. No purchase price is implied by a licence.

Source | Verified scope | [J] Production action
---|---|---
[Poly Haven](https://polyhaven.com/license) | Assets under CC0, separate website terms | Keep asset record apart from site imagery
[ambientCG](https://docs.ambientcg.com/license/) | CC0 assets | Retain physical tile scale and map conventions
[Kenney Furniture Kit](https://kenney.nl/assets/furniture-kit) | Listing indicates CC0 | Check each additional pack
[Quaternius Simple Nature](https://quaternius.com/packs/simplenature.html) | Listing indicates CC0 | Verify other kits separately
[Fab](https://www.fab.com/eula) | Standard summary allows modification and distribution incorporated into projects, excludes standalone redistribution. Reference-Only has no source format. CC BY is separate. | Keep raw Standard assets out of public sample repositories
[Meshy](https://help.meshy.ai/en/articles/16102098-can-i-use-meshy-assets-commercially) | Free-plan generated models use CC BY 4.0 with Meshy credit. Paid-plan guidance allows private models without that credit. | Record generation plan and input rights
[Creative Commons BY 4.0](https://creativecommons.org/licenses/by/4.0/) | Credit, link licence, indicate changes and retain supplied required notices | Generate credits from ledger

[O] [Epic’s Sketchfab library documentation for Twinmotion](https://dev.epicgames.com/documentation/twinmotion/sketchfab-assets-in-the-twinmotion-library) describes CC0, BY, BY-SA and BY-ND entries. It locates the licence under Read more and describes a CSV export of asset information. [J] This covers that library only. Keep ShareAlike and NoDerivatives records separate for review before adapting anything.

[S] [Sketchfab licence filter article](https://sketchfab.com/blogs/community/refine-downloadable-model-searches-with-new-license-filters/) could not be opened. Current controls and terms not verified. [J] Where available, narrow by downloadable status and desired licence. Verify each model’s own terms and creator provenance before use. Do the same on OpenGameArt. Do not treat a free download as permission to publish source files. Record URL, author, date, exact licence version, permitted uses, third-party marks, required credit, modifications and release location. Quarantine uncertain assets.

[J] Normalize imports in a staging room. Match units, origin, axis, physical function, bevel family, palette, texel density, gloss range and damage history in that order. Replace an incompatible material with a shared master before grading the whole scene. Preserve one characteristic difference that says who made the prop. Compare all objects under neutral light, production light and greyscale at near and far distance. A collage still obvious with materials disabled needs proportion or shape changes. Repeat the phone tour after atlas packing.

## Top 15 rules

[J] Use these as review decisions.

Rule | Reason | Exception | Check
---|---|---|---
Solve camera early | Avoids warped sets | Abstract collage | Holdout anchors
Draw a section | Reveals impossible stairs | Flat backdrop | Follow route
Own corners once | Prevents overlap | Nested trim | Close loop
Store sockets | Enables revision | Unique sculpture | Rotate and join
Budget by projection | Saves maps | Inspection zoom | Checker
Separate unique dirt | Hides repeats | Printed pattern | Ten bays
Pad trims | Stops bleed | Separate textures | Shrink
Protect profile | Carries scale | Distant plate | Black mask
Trace wear | Explains age | Abstract play | Disable source
Bind roots | Keeps weight | Loose debris | Wind freeze
Clip projections | Prevents leaks | Wraparound paint | Reverse view
Seed by ID | Saves edits | Full remix | Regenerate
Reserve heroes | Protects clues | Random treasure | Change seed
Test export | Finds lost data | Offline still | Compare manifest
Record terms | Preserves provenance | Self-authored originals | Audit credits

## Numbers table

Value | Unit | Condition | Evidence
---|---|---|---
1 | mm | local socket trial | [J]
468 / 187 / 47 | px/m | 1080 px, 60°, depth 2/5/20 m | [J]
1–3 | mm | folded hardware trial | [J]
12–16 | px | sign cap height trial | [J]
2027-01-08 | date | scheduled Marble closure | [O] [notice](https://docs.worldlabs.ai/discontinuation)

## Faults by appearance

[J] What you see | Possible causes | Test that separates them | Fix
---|---|---|---
Leaking corners | Pivot or thickness | Measure gap along wall | Correct reference line
Shiny warped panel | Normals or topology | Flat normals | Weight or rebuild
Paint on wrong wall | Deep projection or UV overlap | Hide decal | Clip or unwrap
Hair fringe | Alpha colour or sampling | View RGB under alpha | Dilate and filter
Hanging trees | Wrong hit or support slope | Plot hits | Filter and fit
Identical dirt | Tile or seeded variant | Show base only | Move marks into event layer

## Unknown or disputed

[J] Blender snippet unexecuted. Sketchfab controls, OpenGameArt terms, generator rights beyond named scope, and specific output quality benchmarks not verified. The GDC abstract supports production rationale only.

## Sources

[O] [Kit session](https://gdcvault.com/play/1023202/-Fallout-4-s-Modula), [fSpy](https://fspy.io/), [Blender 4.4](https://docs.blender.org/manual/de/4.4/modeling/geometry_nodes/point/distribute_points_on_faces.html). Official licensing pages appear beside each ledger entry. [S] Sketchfab lead above.
