# Choose a visual language that survives play

Research checked 2026-12-28. [O] marks a maker speaking directly, including interview answers hosted elsewhere. [P] marks reporting or a case study written by others. [J] governs all unmarked prescriptions, numerical experiments, costs and interpretations. Reference games explain decisions. Do not import their recognizable content into a new set.

## A small test before a whole world [J]

Build a corner, an opening, a moving character, a collectible and a far landmark. Include one light-facing and one sheltered surface, a vertical and a curved edge, one moving occluder and a long view. Render still, pan, turn, zoom and return at game size. Keep this strip for every asset source. For a card game substitute table rail, hand, cursor, playable card and opponent. The question remains which marks belong to the world and which convey state.

Write a style contract with examples of an allowed and a rejected contour, internal edge, texture mark, wear patch, distant shape and animated accent. Specify the smallest persistent mark in output pixels at ordinary distance, the number of distinct depth bands and the materials allowed to carry sharp reflections. Set a rule for what disappears first. A new prop must pass in silhouette, unlit colour and the lighting partner’s final output. An attractive object that only works in a catalogue shot needs another pass.

Measure crops of equal area and depth from the character, adjacent floor and background. Convert display RGB to linear, compute luminance and count adjacent differences above a chosen threshold such as 0.10. Compare ratios with approved frames from the same game. A textured floor with five times the actor’s edge count deserves a blur or detail-off trial. A tracking game may need precisely that floor detail. Test whether the intended action improves. Never optimize the ratio alone.

## Style cards

### Realistic or photographic

[O] [Lushfoil Photography Sim developer interview](https://www.unrealengine.com/developer-interviews/solo-dev-uses-ue5-to-bring-vision-for-lushfoil-photography-sim-into-focus) describes contact shadows as a way to reveal small details. [J] Photography rewards unscripted inspection. A single perfect vista with empty sides fails its purpose. A fast racing game can spend most geometry on road edge and skyline instead.

Start with measured spans, plausible section thickness and construction order. Keep irregularity at joints and maintenance boundaries. Make a dry and damp sample of each porous family. Put high-frequency grain close to inspection, medium wear at touch, large changes at drainage or exposure. Keep skyline species and haze consistent with the ground. Use scans for local complexity only after removing incompatible lighting and matching scale. Fit sockets to ordinary props rather than sinking all legs. Cost is texture residency and transition work. If a door looks like a toy, compare hinge size and bevel width with a hand before increasing resolution. Photograph the back of every reachable hero object in-game.

### Painterly 3D

[O] [Call of the Sea team](https://www.unrealengine.com/developer-interviews/call-of-the-sea-features-a-beautiful-unconventional-take-on-the-lovecraft-formula) describes saturated hand-painted surfaces alongside physically based light, reflections and translucency. [J] That combination preserves material clues during exploration. A wash painted with fixed highlights can work for a locked viewpoint and turn into two suns under rotation.

Group a cliff into large value planes, then place directional strokes following strata. Use broad broken edges on stone and a few hard edges at contact or tools. Start with three mark widths in a 1, 3, 9 ratio. Bake brush-shaped masks from curves or oriented stamps in object space. Keep cast light separate unless time and camera are fixed. Paint clouds using the same grouping at a larger scale. Place props as colour masses with one crisp working edge. Avoid a whole-screen oil filter that swims across silhouettes. Cost comes from unique masks. Pan past a wall, freeze two frames and track a single stroke against a crack. If they separate, repair mapping.

### Cartoon and graphic adventure

[O] [Arise team](https://www.unrealengine.com/developer-interviews/arise-a-simple-story-uses-its-art-direction-to-tie-its-story-and-gameplay-together) connected rounded and sharp forms to different kinds of memory. [J] Use a similar association only if the game reinforces it. In a comedy about dangerous plush toys the safe and unsafe vocabulary may invert.

Choose one dominant curve family per district. Exaggerate taper and enlarge working ends of tools. Draw silhouettes with primitive unions, then add a shared bevel profile. Limit internal seams to cuts that explain assembly or play. Repeat large colour blocks, cluster tiny accents near interactions and leave the sky in two or three broad shapes. Decorative clouds with the same contour as pickups create false targets. Test at quarter width with colour removed. Smooth curvature costs vertices. Add segments where the projected outline kinks and keep hidden backs simple. A generic inflated look usually means every edge got the same roundover regardless of material or danger.

### Anime, cel and inked 3D

[O] [Guilty Gear Strive developers](https://www.unrealengine.com/developer-interviews/how-guilty-gear--strive--hits-an-ultra-combo-with-groundbreaking-visuals-and-gameplay) describe independent control of shading on body parts for intended appearance. [O] [Sable art director in direct remarks](https://www.gamedeveloper.com/marketing/how-shedworks-refined-the-art-of-sable-in-pursuit-of-readability) explains diminishing outlines with distance and using overlap and perspective cues. [J] A controlled fighting camera supports shot-specific cheats. A roaming desert demands a rule stable under arbitrary approach.

Choose which edges count as ink. Try silhouettes plus authored construction seams, with two diffuse bands on props and fewer lines on the horizon. Start near 1.5 output pixels and fade nonessential ink as projected feature width falls below 3 px. Use painted sky gradients and broad cloud cuts. Reduce tiny parallel lines on roofs. Reserve thin reflected accents for identifying materials. An expanded inverted hull can split at hard normals and cost another draw. Screen edges can ink unrelated depth breaks. Toggle each separately and pan across a doorway. Weld only the extrusion directions or use masks. Check outlines over bright sky and dark ground. Flat bands alone cannot repair overly realistic proportions.

### Low poly

[O] [Omno creator](https://www.unrealengine.com/developer-interviews/the-unbelievable-inspiring-story-behind-omno) explains using economical geometry with decisive silhouettes and softer treatment elsewhere. [J] Vast space benefits from a long clear contour. Random triangulation on every face turns the horizon into static.

Block each family with a characteristic cross section. Give a pine a tapered tier rhythm, a boulder a broken wedge and a shelter an asymmetric roof. Spend cuts at profile changes, material boundaries and bends. Compare flat and smooth normals on the same mesh. Keep a calm face between corners. Use a palette atlas or vertex tint with deliberate variations by habitat. Compose groups into one distant mass against a simple sky. Make close props identifiable by grip and tip. Cost often moves to object count. Combine static groups by visibility cell. If a decimated scan looks crumpled, redraw its convex masses and test a rotating black silhouette before further reduction.

### PS1-inspired survival spaces

[O] [Crow Country creative director](https://www.kakuchopurei.com/2024/06/crow-country-exclusive-interview-adam-vian-indie-sfb/) reports modelling and texturing through the final pixel reduction and distortion effect. [J] This matters when uncertainty helps horror. A precision puzzle with a tiny glyph needs a separate readable layer.

Try a 320 × 240 internal image for a 4:3 experiment. Compose at that size. Use chunky cutouts, strong value steps, low-resolution painted grime and dark recesses. Landmark rides break a compact skyline. Give handles and keys a broad backing shape. Keep fine text in an inspection view. Try nearest texture sampling, limited colour steps or slight vertex quantization separately. A stack of strong distortions can erase doors. Freeze the camera then move at walking speed. If stationary art is clear and moving art flickers, reduce snapping or restore mip filtering. Low resolution saves fill but an expensive full-resolution post pass can consume it.

### N64-inspired exploration

[O] [Cavern of Dreams developer](https://postmode.org/excavating-the-cavern-of-dreams-with-bynine-studio/) reports about 7,500 triangles in the largest world and sometimes using untextured characters. [J] This is one modern homage’s account. Its useful lesson is competition between small textures and shape.

Build curved hills from a few long contour rings. Use smooth vertex colour transitions, small filtered motifs and a generous gradient sky. Group collectables in arcs that teach movement. Break large bare areas with recognisable islands and billboard plants. Try 32 or 64 texel motif squares on a test wall. The failure is a muddy world with no exact landing edge. Restore edge contrast in geometry, compare the same jump on a small display and inspect a side pan for rotating flat trees. Prefer fixed crossed cards near turns. Budget alpha coverage before adding a forest.

### PS2-inspired layered streets

[O] In an [archived Silent Hill 2 producer interview](https://www.silenthillmemories.net/creators/interviews/2001.06_imamura_psm_en.htm), the producer describes raising vertical resolution and adding screen noise while working to suppress distracting polygon and texture jaggies. [O] In a [translated interview about ICO](https://shmuplations.com/ico/) the director describes developing a consistent castle over four years and wanting more spontaneous play in the next world. These are hosted transcripts. Original recordings were not verified.

[J] Reproduce the objective first. In a tense street retain the long sight line and coarse surface changes while suppressing high-frequency sparkle. In a linked castle preserve scale, shared construction and views back into familiar space. A racing game with critical distant signs may need cleaner sampling. Use longer street views, simple extruded facades, selective smooth bevels, trim bands, repeated signs, baked local shading and an illustrated distant city behind a restricted play volume. Try a 640 × 448 internal canvas corrected to the chosen display aspect. Keep the UI separately legible. Group props around entrances with a few moving cloth strips. A pixel filter over complex contemporary assets leaves tiny physically detailed edges competing with the player. Compare unfiltered silhouettes to a chosen period reference. Reduce material layers before lowering resolution. Transparent effects can still be costly. Test rain at night with reflections off and on.

### Voxel worlds

[O] [Minecraft Java 1.21.4 release notes](https://www.minecraft.net/ja-jp/article/minecraft-java-edition-1-21-4) tie atmospheric sound from hanging moss to particular supporting blocks. [J] Transfer the dependency. A biome is a set of neighbours and responses. Arbitrarily swapping cube colours cannot communicate the same ecology.

Choose a world cell, for example 0.5 m, and express doors, steps and reach in integer cells. Derive cliff terraces and cavities before surface substitutions. Use face direction, adjacency and moisture for top, side and exposed-root variants. Keep broad sky masses compatible with stepped outlines. Build large props from the same cells and declare a smaller fixed unit for tools. Remove hidden faces. Merge coplanar faces only when material, lighting and UV repeat agree. A change on a chunk boundary invalidates both sides. Dig a tunnel through a seam and relight. Watch for holes, texture stretch and rebuild stalls. Tiny voxels everywhere raise mesh and edit costs without improving distant shape.

### Pixel art and tiles

[O] [Eastward team interview](https://www.gamedeveloper.com/art/eastward-s-creators-share-insights-on-making-pixel-art-adventures) describes rebuilding assets in a 3D context and painting bump information for lighting. [J] This supports rich directional light where mood changes. A limited-palette puzzle may read better with authored ramps and no dynamic normal response.

Pick one logical grid. Try 16 px tiles and a 24 px actor in a 320 × 180 view. Draw shapes as connected clusters. Reserve single pixels for intentional points. Use shared shadow ramps and fewer contrast changes behind play. Break a sky into large contiguous colour areas. Place small props at supports, with foot anchors independent of sprite bounds. Snap the final rendered offset consistently for tiles and actors. Keep simulation continuous. At 1280 × 720 use 4× integer scale. On a mismatched screen choose letterboxing or a larger visible world after checking encounter visibility. A half-pixel scroll creates crawling seams. Test one logical pixel per frame, diagonals and fractional camera acceleration.

Encode terrain adjacency in four bits for north, east, south and west. Author all 16 cardinal states including isolated and surrounded. Add inner-corner overrides for missing diagonals where both adjacent sides connect. Separate walk collision from decorative overhang. Scatter variants by stable coordinate hash only within compatible edge sets. Paint larger overlays spanning tiles so the grid loses its visual beat. Exhaustively render neighbour masks, mirrored cases and boundaries beside empty chunks. Atlas bleed appears as foreign colour at shrinking scales. Extrude borders or disable inappropriate mip levels for a strictly integer presentation.

### Other 2D, cut paper and parallax

[O] [Convergence team](https://blog.playstation.com/2023/05/02/convergence-a-league-of-legends-story-reimagining-zaun/) describes multiple parallax layers to make a city feel inhabited. [P] [Card Shark production case study](https://unity.com/resources/card-shark-case-study) describes packing painted scene assets into atlases. [J] Use an illustrated background for high authored detail where camera travel is bounded. Keep the working edge clearer than a torn paper silhouette behind it.

Define screenX = layerX − cameraX × factor. Trial factors are 0 sky, 0.2 skyline, 0.6 workshops, 1 play and 1.15 near posts. For 1,000 px camera travel and a 640 px viewport the workshop strip needs at least 1,240 px before overscan if it never repeats. Include shake and zoom. Anchor props sharing a floor to the same factor. Reserve loops for nonunique clouds or fences. Different factors at the feet produce skating. Overdraw from large transparent sheets can dominate phones. Crop art to active rectangles. Check both endpoints, reversal and a paused jump against a dark and light sky.

### Isometric and oblique

[J] Decide whether metric projection or a pixel-friendly diamond matters. A true orthographic isometric view down a cube diagonal has equal projected axis lengths. A 64 × 32 diamond is a convenient 2:1 convention. For tile indices i,j place centres at ((i−j)32, (i+j)16 − heightPixels). Use the inverse on the ground for picking, then test raised faces front to back. Treat walls as bases plus removable tops. Use contact diamonds and common vertical strokes. Keep prop feet in the base and busy roof ornament above the play band. A flat colour field can replace sky. Sort simple actors by projected foot depth, split bridges and tall crossing objects into pieces or use a depth buffer. Walk a figure behind a counter, through an arch and under a bridge. A single centre sort fails cyclic overlap.

### Pre-rendered rooms

[P] [Report on Pillars of Eternity](https://www.gamedeveloper.com/art/how-obsidian-replicated-the-look-of-an-infinity-engine-game----in-2015) covers reconciling rendered environments with live elements. [J] Lock camera transform, projection, crop and lens shift. Render beauty, background without interactive pieces, depth with documented units, foreground masks, shadow receiver and collision proxies from the same file. Put a bright test pole at each navigation corner. Reproject and require about 1 px registration at target size. Hide a chair and verify a complete floor exists beneath it. Bake distant window sky and brush detail into the plate. Retain live doors, reflections that reveal actors and moving contacts as separate elements. Cost is per-view texture storage. A camera pan exposing missing sides calls for more geometry or constrained movement. Compare depth edges at hair, rails and alpha cutouts.

### Billboards and photographic backdrops

[J] A billboard saves modelling when the viewer stays far enough away. Place tree pivots at roots, constrain rotation to vertical for upright trunks and capture several azimuths for asymmetrical crowns. For a photo match horizon, vanishing directions, sun and contrast before adding foreground geometry. Remove baked people or vehicles that need to move. Continue paths across the join using a shallow projected mesh. Keep landmarks unique. Side motion exposes parallax error approximately f × baseline × abs(1/zNear − 1/zFar) in pixels for lateral translation and focal length f in pixels. At f = 600, baseline 1 m and depths 20 and 40 m the error is 15 px. Split layers or move the join. Orbit to test flatness and tilted horizons. Check rights independently.

### Clay, miniature and diorama

[O] [Harold Halibut studio press kit](https://press.slow-bros.com/harold_halibut/) documents traditional handmade model and sculpture work. [J] A code-based analogue needs evidence of assembly. Build rounded slabs from bevelled primitives, press shallow tool marks along seams, repeat a consistent thickness of rolled edges and flatten loaded bases. Limit fingerprint scale to the chosen model scale. Combine painted card sky, visible base and one deliberately crude fastening. In a cutaway room finish the exposed wall section. Do not let shallow focus hide the interaction layer. Blur off and inspect silhouette, support and surface response. A generic plastic look often comes from perfectly repeated curvature. Vary the profile at joins before adding noise. Bake shallow impressions for phones. Keep the contact ridge.

### Impossible and minimal spaces

[O] [Manifold Garden developer post](https://blog.playstation.com/2021/05/12/manifold-garden-to-receive-ps5-upgrade-on-may-20-and-physical-release/) places traversal through impossible architecture at the centre of the experience. [J] Decide which invariant survives. A player may lose conventional gravity but retain a stable local floor cue. Construct one cell with matching boundary transforms. On crossing, transform position, velocity, camera, carried items and audio together. Render a neighbouring copy until the seam clears. Keep repeated props aligned to local down. Use open sky as negative space and a single interruption as an orientation cue. Minimal spaces can remove texture altogether if proportions and shadow contacts carry scale. Missing detail without precise alignment reads as a prototype. Test backwards, diagonally and while looking away at the crossing. Cap recursion and compare repeated views for disappearing copies.

### Hybrid 2D and 3D

[O] [The Plucky Squire developers](https://www.unrealengine.com/developer-interviews/the-plucky-squire-blends-2d-and-3d-visuals-in-aesthetically-pleasing-and-mechanically-interesting-ways) describe play on paper, ceramic and plastic surfaces. [J] Make the host material explain the difference. A printed character shares page distortion and ink grain. A standing cutout needs thickness, pivot and contact. Map sprite coordinates through surface UVs, store the local tangent basis for facing and transform velocity at transitions. Test the binding and curved rim where UVs stretch. Use a common palette transform, shadow softness and edge width for objects sharing space. Split opaque body from fine transparent edges if depth sorting fails. Inspect both sides and shallow angles. Limit live render targets on phones. A plain projected texture works where nothing on the surface changes.

## Themes that modify any card [J]

- Horror. [O] [Crow Country interview](https://www.kakuchopurei.com/2024/06/crow-country-exclusive-interview-adam-vian-indie-sfb/) supplies a tested example of authoring through degradation. [J] Obscure identity while preserving an escape boundary. Make a familiar prop recur with one wrong orientation. Limit distant movement to a plausible source. If players increase brightness to find every door, test geometry masks before adding darkness.
- Cosy. [O] The [Bear and Breakfast design director](https://store.epicgames.com/news/best-cozy-games-why-cozy-feature-interview?lang=en-US) relates comfort to feeling safe while remaining engaged. [J] Put a visible unfinished task beside a protected rest space. Use nested shapes, visible storage, maintained paths and slow interruptions. Give each work station a finished result and a place to put tools. A pale noisy sky and identical rounded props erase priority. Check the next chore muted at thumbnail size. Restrict animated steam to active tasks.
- Science fiction. Assign each subsystem a section shape, connector and service route. Use broad hull plates outside and dense markings at access. Trace an energy path. If every seam glows, disconnect inactive circuits and inspect the unlit silhouette.
- Fantasy. Set a cost for magic. Let a floating tower cast debris, require access and affect local trade. Repeat its supporting geometry at smaller scales. A postcard sky cannot explain ordinary life. Walk from kitchen to supply dock.
- Sports and party. Preserve identical competitive measurements and team-independent edge clarity. Stage spectacle outside the ball or collision corridor. Test colour removal and full occupancy. Give celebration a short exclusive interval after scoring. Cut crowd motion first if frame time spikes.
- One room versus open world. Spend local variation on changing use in a room. Spend distant variation on navigation outside. A detailed shelf visible once may earn its cost in a room revisited ten times. Test a close interaction and the fastest complete traversal before replicating it.

## Top 15 rules

[J] Use these as review decisions.

Rule | Reason | Exception | Check
---|---|---|---
Test a strip | Finds mismatches early | Text only | Pan corner
Pick mark sizes | Controls noise | Deliberate grain | Count pixels
Protect silhouettes | Shapes survive distance | Hidden clues | Black mask
Bind strokes | Stops swimming | Screen effect | Track crack
Fade ink | Prevents far noise | Diagram | Pan roofs
Budget profile cuts | Saves geometry | Destruction | Orbit
Author through filters | Preserves symbols | UI | Read labels
Separate retro goals | Avoids filter piles | Glitch event | Toggle passes
Align cells | Prevents seams | Free tools | Edit border
Snap together | Stops crawl | Smooth vector art | Scroll slowly
Split depth | Preserves feet | Flat collage | Reverse pan
Lock plates | Prevents sliding | Reprojected mesh | Test poles
Design joins | Sells material | Seamless magic | Inspect contact
Preserve invariant | Enables learning | Short confusion | Reverse crossing
Test busiest state | Finds overload | Static game | Phone capture

## Numbers table

Value | Unit | Condition | Evidence
---|---|---|---
320 × 180 | logical px | pixel trial | [J]
16 | tiles | cardinal masks | [J]
7500 | triangles approximately | one largest homage world | [O] [interview](https://postmode.org/excavating-the-cavern-of-dreams-with-bynine-studio/)
15 | px | example plate error | [J]
1.5 | px | close ink trial | [J]

## Faults by appearance

[J] What you see | Possible causes | Test that separates them | Fix
---|---|---|---
Sticker actor | Edge or contact mismatch | Disable outlines | Match edge or add receiver
Dirty cel distance | Ink or bands | Disable ink | Fade or stabilize thresholds
Sliding floor | Parallax or pivot | Lock layers | Match factor or foot
Toy realism | Scale or focus | Disable blur | Correct bevels or focus
Popping bridge | Sort or depth | View depth | Split sprite or fix depth
Jittering text | Retro pass or scaling | Draw after post | Separate UI or integer scale

## Unknown or disputed

[J] Hardware-exact emulation, a first-hand example for every projection and theme, and universal pixel budgets were not verified. The maker examples concern particular decisions. The numerical recipes are independent experiments.

## Sources

Maker evidence is linked in each relevant card. [O] [Omno](https://www.unrealengine.com/developer-interviews/the-unbelievable-inspiring-story-behind-omno), [Harold Halibut](https://press.slow-bros.com/harold_halibut/), [Crow Country](https://www.kakuchopurei.com/2024/06/crow-country-exclusive-interview-adam-vian-indie-sfb/), [Cavern of Dreams](https://postmode.org/excavating-the-cavern-of-dreams-with-bynine-studio/), [Eastward](https://www.gamedeveloper.com/art/eastward-s-creators-share-insights-on-making-pixel-art-adventures), [The Plucky Squire](https://www.unrealengine.com/developer-interviews/the-plucky-squire-blends-2d-and-3d-visuals-in-aesthetically-pleasing-and-mechanically-interesting-ways), [Call of the Sea](https://www.unrealengine.com/developer-interviews/call-of-the-sea-features-a-beautiful-unconventional-take-on-the-lovecraft-formula), [Arise](https://www.unrealengine.com/developer-interviews/arise-a-simple-story-uses-its-art-direction-to-tie-its-story-and-gameplay-together), [Sable](https://www.gamedeveloper.com/marketing/how-shedworks-refined-the-art-of-sable-in-pursuit-of-readability), [Guilty Gear Strive](https://www.unrealengine.com/developer-interviews/how-guilty-gear--strive--hits-an-ultra-combo-with-groundbreaking-visuals-and-gameplay), [Convergence](https://blog.playstation.com/2023/05/02/convergence-a-league-of-legends-story-reimagining-zaun/), [Manifold Garden](https://blog.playstation.com/2021/05/12/manifold-garden-to-receive-ps5-upgrade-on-may-20-and-physical-release/), [Minecraft](https://www.minecraft.net/ja-jp/article/minecraft-java-edition-1-21-4), [Lushfoil Photography Sim](https://www.unrealengine.com/developer-interviews/solo-dev-uses-ue5-to-bring-vision-for-lushfoil-photography-sim-into-focus). [P] [Card Shark](https://unity.com/resources/card-shark-case-study), [Pillars of Eternity](https://www.gamedeveloper.com/art/how-obsidian-replicated-the-look-of-an-infinity-engine-game----in-2015).
