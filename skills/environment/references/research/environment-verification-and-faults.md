# Verify a playable place before claiming success

Checked 2026-12-28. [O] marks opened official or first-hand material. [J] governs the complete test design, all thresholds and proposed regression checks. They are examples for a human-scale game with controllable cameras. Replace tolerances using measured asset scale and intentional distortion. The algorithms below are specifications for tests, not reports that a particular scene passed.

## A contract for evidence [J]

Write the scene’s purpose, the action that must remain possible, the image that should stay in memory and what a player must never see. For each promise name a counterexample that would disprove it. “The town feels occupied” becomes “a resident can carry goods between dock, scales and exit and show where waste goes.” “The player sees the trap” becomes “before the last reversible frame a first-time viewer can identify the unsafe tile.” For horror distinguish the promised uncertainty from required control information.

Make a manifest with stable object IDs, parent IDs, class, expected dimensions and units, interaction role, state, collision category, allowed overlaps, expected support relationship, local contact samples, text direction, UV channel, texel target, intended visibility, route IDs and source. Save camera matrices, time, seed, input trace, weather, exposure, quality, device, viewport and build alongside each capture. Missing metadata is an unknown. Never silently classify an untagged prop as decorative.

Use three outcomes. Pass needs positive evidence against a stated criterion. Fail needs a reproducible counterexample. Unverified covers missing cameras, target devices, expected answers or invalid instruments. Block release for a mandatory unverified criterion. A gate does not prevent continuing independent work.

### Make the test fail first

Build a tiny separate fixture with a level floor, slope, table, wall, angled sign, door, chair, plant, ledge, two rooms and an animated actor. Use a copy of the same materials and import path as production. Keep a clean version and a mutation manifest containing defect ID, changed fields, expected detector, affected region and valid exceptions. Run clean, inject one mutation, run again, revert and rerun. Expect a finding on the intended object pair and a clean recovery. Then combine faults. A floating stool above a hidden duplicate can fool a first-hit test. Record false negatives and false positives by class.

For each issue store object IDs, test revision, pose or frame, measured value, threshold, world-space witness points, screenshot crop, likely alternatives, separating test and repair. Attach an expiry condition to exceptions. A deliberate floating shrine can stay exempt from floor contact while remaining subject to cable clearance, camera occlusion and collision tests.

## Camera and state coverage [J]

1. Record a complete route at normal eye height with actual controls, animation, HUD and FOV. Add crouch, jump apex, sprint, aim, both shoulders and widest carried item. Capture entry, first evidence, commitment, action and recovery. Replay backward and from every legal entry.
2. At each room centre and accessible corner look toward each exit, then back at the camera’s previous position. Try the lowest and highest legal pitch. Walk along walls, under stairs and against railings. Include seams, map boundaries, dead ends, return routes and positions just before and after loading. A bird’s-eye diagnostic can find gaps. It cannot prove player visibility.
3. For a free camera sample walkable cells at 2 m spacing in a small room and eight yaw directions. Add points on both sides of every occluder and refine around any abrupt change in target coverage. A fixed camera needs trigger boundaries, transitions and reverse cuts. A tabletop needs every seat, full hands and longest labels. A side view needs jump arcs, scroll endpoints and aspect extremes.
4. Run slow pans, fast turns, diagonal crossings, repeated LOD threshold crossings and a stop after high speed. Use frame-by-frame playback around failures. Watch one full cycle of idle, weather, traffic and mechanisms. Capture before action, during, after, reload, reset and an interrupted version. Pairwise-cover optional state dimensions, then explicitly test critical combinations such as rain, open gate and crowd together.
5. Use actual smallest viewport and weakest supported device. Capture full game size and a thumbnail, then inspect native crops. Test warm sustained performance separately from screenshot recording. Record unsupported combinations as unverified. Do not conceal them in a desktop average.

Create a coverage matrix with rows for promised views or actions and columns for state, quality and device. Mark each cell with capture IDs. For each required object collect visible pixel count, largest connected visible area, time in view and view directions. Compare to an isolated rendering from the same pose. A bounding rectangle spanning the screen can belong to a completely occluded ladder. An intended secret should have a maximum permitted visibility before discovery as well as a minimum afterwards.

### Capture layers that separate causes

[J] Save final colour with UI, final without UI, unlit base colour, common matte material, silhouette, world normals, linear eye depth, unique object and instance IDs, collision, navigation, UV checker and material class. Render ID targets without colour conversion, blending or antialias mixing. Reproduce alpha clipping and deformation, or mark coverage uncertain. For glass keep both nearest shell and opaque target passes. Freeze animation and jitter for comparisons, then restore the real moving path for acceptance.

[O] [Playwright visual comparisons](https://playwright.dev/docs/test-snapshots) document screenshot expectations. [J] Pin renderer, fonts, browser, viewport, time and capture readiness. Wait for an explicit scene-ready flag including visible textures and a completed frame. Compare a scene with itself three times to establish the unstable pixel floor. Treat cross-device differences separately. A stable wrong baseline remains wrong. Never automatically replace a failing reference.

[O] [Khronos glTF Validator](https://github.com/KhronosGroup/glTF-Validator) supplies format validation. [J] Run locally if available, then compare authored, exported, imported, shaded and displayed versions of a calibration strip. Log the first stage that changes. A valid file can contain a backwards chair or no viable route.

## Ask about every pair [J]

Classify each pair of nearby objects as resting, fixed, growing, leaning, hanging, deliberately embedded, articulated, passing through, separate or unresolved. Include terrain, air-driven effects and offscreen structural supports. Treat a table and its legs as an assembly with internal interfaces. A book on the top has a separate relationship. For all pairs beyond the spatial broad phase, default to separate unless a declared link, cable, long sweep or sight line connects them. Keep a second graph for functional relationships such as tap to drain and sign to destination.

- Resting. Which surfaces carry load, is the centre of mass plausibly supported and can the lower object carry the whole stack? Follow contacts to a foundation. A cycle with no anchored member needs explanation.
- Fixed. Which socket, weld, joint or fastener transmits force? Are the frames aligned and is there enough material behind them? A screw entering air fails even if its head looks aligned.
- Growing. What substrate and depth receive roots? Does the trunk emerge at the correct contour and bend consistently with exposure? A hanging vine needs a high attachment.
- Leaning. Find the foot, upper contact and plausible friction or restraint. A ladder touching the wall at midspan with its top through the plaster fails.
- Hanging. Trace each endpoint through connector and support. Check slack, lowest point and swept clearance. A chain can sag but cannot extend farther than its available length.
- Separate. What must pass between objects? Check the entire motion and any required sight gap. A hairline visual separation can still be a collision.

### Geometry detectors

[O] [Box3](https://threejs.org/docs/pages/Box3.html) provides world-aligned bounds and intersection tests. [O] [Raycaster](https://threejs.org/docs/pages/Raycaster.html) warns that back-facing mesh triangles are normally missed and identifies instances. [J] Update world matrices, expand instances, evaluate animation at the test pose and exclude the object under test from its own support query. Use a spatial hash or bounding volume hierarchy for candidates, followed by exact tests. Bounds alone are not a contact verdict.

#### 1. Floating, sinking and unstable support

Input tagged foot samples, expected receiver IDs, gravity direction and allowed embedding depth. Cast from above each sample along gravity through a bounded search interval. Gather all hits, retaining the correct receiver surface and outward orientation. Compute signed gap dot(sample − hit, up). Positive means clearance. Negative means penetration. Begin with ±5 mm per hard furniture foot, larger explicit root allowances and a 1 px projected displacement warning. Keep physical failures even if invisible. A thin floor or stacked shelf requires checking the expected layer, not the nearest hit alone.

For a rigid unrestrained object project the estimated centre of mass into the support plane and test against the convex hull of contact patches. Flag outside as a plausibility review. Unknown mass, adhesive or a moving foot can invalidate this assumption. Use pose-specific planted-foot tags. Inject a stool 30 mm high, a single leg 20 mm through the floor and a stack shifted beyond the rim. On a slope compare all feet. Repair pose, receiver, pivot or terrain fit, then rerun with shadows disabled.

#### 2. Attachment and overlap

Input connector frames, allowed mate types, sampled swept transforms and proxy shapes. Compare socket distance and normal alignment, initially 2 mm and 2° for a hard socket. For hanging links check straight distance against available length. For leaning objects verify a low floor patch and a separated upper wall patch. Displace one bracket by 30 mm, shorten a rope below span and remove the ladder’s upper support. Flexible joints require declared ranges.

For unrelated pairs, expand bounds by clearance, then use oriented-box separating axes, convex distance or triangle intersection as appropriate. For two boxes test their six face axes and nine nondegenerate cross axes. Intersecting triangles miss a closed object entirely enclosed by another. Add point containment for watertight solids. Estimate penetration with a signed distance field or convex overlap depth. Start at 5 mm for hard props. Exempt exact declared interfaces only. Inject a skew chair with overlapping bounds but clear legs as a negative control, a crate 50 mm through a wall and a hidden box inside a pillar. Repair layout or simplify erroneous collision. Thin and open meshes need surface-specific tests.

#### 3. Duplicates, size and handedness

Hash geometry content independently of names, material identity and quantized world transforms. Start with 1 mm translation, 0.1° orientation and 0.1% scale buckets. Search neighbouring buckets and compare transformed sample points before declaring coincidence. For differently tessellated copies compare bidirectional nearest-surface distances and normal agreement. Duplicate a panel exactly and again 0.5 mm away. Exempt intended decal skins and render/collision pairs by role. Remove the extra owner and check that shadows and pick hits remain single.

Measure dimensions in a known local basis transformed into metres. Compare with source range and peers using median and median absolute deviation. Flag outside the declared interval or beyond three scaled deviations, using 1.4826 × MAD and a nonzero class tolerance floor. Few examples need a reference dimension. Inject a centimetre-to-metre error and a rotated correctly sized door. A world-axis box alone wrongly enlarges the rotated control.

[O] [Matrix4](https://threejs.org/docs/pages/Matrix4.html) documents determinant and inversion behaviour. [J] Flag negative world determinants and near-singular transforms. For a sign, project three ordered local glyph reference points through actual UV mapping and camera. Compare signed screen triangle orientation to a known readable control from the intended front. A mirrored mesh and reversed UV can cancel. Also render a known asymmetric string and compare glyphs with the source to catch baked mirrored pixels. Inject negative parent scale, flipped U and reversed texture separately. Check both sides of a hanging sign.

#### 4. Holes, seams and backfaces

Input evaluated triangles, boundary exceptions and neighbouring module pairs. Weld positions for analysis only within 0.1 mm in a metre-scale fixture. Count undirected edge incidence. One face indicates a boundary, more than two a possible nonmanifold edge and two traversals in the same direction suggest inconsistent winding. Ignore designated open sheets, sockets and intentional gaps. For neighboring chunks sample matching border polylines by arc distance and compare positions, normals and UV phase. T-junctions need point-to-segment distances as vertex counts may differ.

Render a bright diagnostic background and compare ordinary sidedness with a double-sided ID pass. A missing patch restored by two-sided rendering suggests winding. A gap present in both suggests missing geometry or clipping. Repeat through each LOD and compressed export. Delete a triangle, reverse another and shift a module 3 mm. Add a valid UV split as a negative control. Correct topology or shared boundary data. Global double-sided rendering can hide invalid interiors.

#### 5. Reachability, blocked paths and camera escape

[O] [Recast configuration](https://recastnav.com/structrcConfig.html) relates navigation radius to voxel units. [J] Construct a walkable graph per actor, slope, step and headroom. Sample height layers separately under bridges. Use grid cells at most one quarter of actor diameter for a first conservative probe. Inflate obstacles by radius once, forbid diagonal corner cutting and flood from each spawn. For a pickup require a reachable interaction pose with range, facing, line of sight and animation space. Test a deliberately accessible item behind a rail using legal reach. A target centre itself may lie outside navigation.

Model keys and switches as graph state. Search pairs of location and inventory flags. A key behind its own lock fails despite a connected all-open graph. Replay successful paths with actual swept capsules and moving blockers. Inject a too-low beam, a barrel blocking the return, a stranded spawn and a self-locked key. Log the first broken edge and minimum clearance. Include one-way routes with a declared end.

For camera, sweep the eye and near-plane corners between poses against solid proxies. Subdivide rotation until corner travel is below half the thinnest tested barrier or use continuous swept volumes. Compare room IDs of actor, desired eye and actual eye. Render forbidden-room IDs through closed walls. Inject a thin wall on an orbit and an offset shoulder passing a jamb. Mirrors, intentional cutaways and windows need permitted-view masks. Retract the arm or repair proxies, then verify no rapid oscillation.

### Image and pattern detectors [J]

#### 6. Texel density and surface outliers

For each visible triangle compute world area A and UV area U using absolute cross products divided by two. For a W × H texture density is sqrt(U × W × H / A) texels/m. Include UV transforms, repetitions and atlas scaling. Skip degenerate world triangles and report collapsed UV separately. Compare with class target and projected occupancy. Flag more than a factor of two above or below target. A square area ratio hides anisotropy. Compare the two singular values of the world-tangent to texel Jacobian or inspect a checker. Shrink one wall’s UVs to a quarter and stretch another fourfold on one axis while compressing the other. Exempt constant palette samples and procedural materials with independently measured mapping.

#### 7. Tiling and repeated things

Rectify a planar crop to remove perspective. Subtract broad illumination and compute normalized correlation at horizontal and vertical offsets from 8 px to one third of the crop. Use overlapping pixels only and skip nearly constant patches. Flag peaks above 0.7 repeated at two multiples as a review lead. Compare unlit and final passes. A shadow grid disappears unlit. A repeated stain persists. Test a tiled crack, a unique overlay and a deliberate brick bond. Retain structural rhythm while moving unique damage to an event layer.

For props build a labelled neighbour list per visible object with relative offsets quantized to 0.1 m and rotations to 5°. Count repeated groups of three or more in the same viewing corridor. Also count exact variants at regular projected intervals. Plant the same three-object trash group four times and compare a legitimate row of seats. Vary history and occupancy while preserving manufactured regularity.

#### 8. Empty, crowded and single-view regions

Divide screen into 6 × 4 cells and the level into functional zones. For each collect visible object count, edge fraction, dominant ID coverage, free floor fraction and action overlap. Compare like depths and zone roles against approved frames. Review cells below half or above twice the reference edge fraction where baseline is nonzero. Confirm with semantic review. A rest wall and a bare stockroom have different expectations. Clear one workbench, flood another with tools and preserve a quiet landing. Read the scene at actual size before deciding.

For each target compare visible ID area with isolated area at each required pose. Flag less than 50% at a decision as a trial warning. A keyhole may need only the identifying feature. Tag that submask explicitly. Rotate a one-sided tree, remove the rear of a building and hide a door behind the avatar only on the left shoulder. Plot visibility against yaw and route distance. Investigate sharp losses by disabling occluders, culling and LOD separately.

#### 9. Motion and unknown failures

Reproject static depth from frame t using recorded camera matrices into frame t+1. Compare expected and observed IDs where depths agree within a chosen tolerance, starting at 0.5% of view depth. Exclude disocclusions, animated objects and a one-pixel edge band. Flag persistent differences above the clean replay floor. A world-anchored surface changing colour at fixed ID may have screen-space texture swimming, unstable shadow or exposure. Lock exposure, then light, then material. Inject an alternating visible prop and a texture driven by screen coordinates. A camera cut requires resetting history.

Use property tests beyond named defects. Move the entire world and camera together by a known vector. Relative composition should remain stable apart from declared world-space effects. Reorder chunk loads, vary seed, restore it, reload saves and compare persistent IDs. Render with optimization off and on. Remove half the suspect groups, keeping supporting geometry, and repeat on the smallest failing subset. A failure requiring two groups can vanish in both halves. Recombine and test complements. Keep the smallest reproducible view and action as a permanent regression.

## Human-readable review [J]

Place a measured standing and seated rig near every unusual scale transition. Compare silhouettes at game size, greyscale from linear luminance and a 160 px wide thumbnail with mild blur. Ask which shape remains first, what can be stood on and where movement continues. Greyscale can reveal value merges. It cannot certify colour accessibility. Compare silhouettes with and without animated effects. If an action depends on a 1 px colour flicker, add a shape or timing cue and retest in motion.

Register the concept by landmarks, then compare a 3 × 3 region sheet. Record intended function, major mass, horizon, negative gap, edge direction, material family, density, human scale, motion and deviation rationale per region. Overlay outlines at half opacity. Mark crop change separately from content change. Add reverse and corner views with no concept reference. A match in the chosen shot cannot waive missing backs.

Ask what a resident would question. Where do I enter with groceries, sit, sleep, wash, dispose of waste and get out during trouble? What keeps the roof up? Which way does water drain? Who replaces a broken bulb? Where did this cart turn? What was here before the patch? For a fantasy answer require a visible consequence. For a board game ask where spent pieces go and what prevents a private card being read.

### Blind score sheet

Show five unfamiliar reviewers the actual game-size clip without a solution overlay or explanation of the desired answer. Record their first pointing response, time and exact words before follow-up. Randomize before and after order across reviewers. Avoid revealing the repair. Use 0 for wrong or missing, 1 for correct after prompting and 2 for spontaneous correct with visible evidence.

Prompt | Expected evidence
---|---
Where would you go first? | Correct route before commitment
What can you use or stand on? | Intended affordance without decoy
What is dangerous or blocked? | Correct boundary and state
Where are you relative to the start? | Stable landmark or route
Who uses this and what happened? | Plausible answer grounded in two traces
What looks out of place? | No unresolved physical contradiction, or correct deliberate anomaly

Set acceptable interpretations before testing. Trial pass is median at least 10/12 and at least four of five spontaneous correct responses on each mandatory action. Any reproducible blocked route, unintended reveal, unreadable required state or device failure remains a blocker. Five people are a small diagnostic sample. If no humans participate, record the blind test as unverified. An agent replaying its own explanation cannot substitute.

Deliver matched before, after, difference, ID and collision crops with frame numbers, one route strip, one motion clip and a measurement row per fix. Include regressions in adjacent regions. A successful fix restores the promised action under the original failing conditions and passes the clean control.

## Twenty first-hand failure and repair cases

[O] Each numbered link is the team’s own change note, development account or direct interview response. Cases count distinct failures. Several come from the same game. Patch rationales document interventions, not controlled proof of their success. [J] The test after each case is a proposed transfer to another game.

1. [O] [Fracture, defender circulation](https://playvalorant.com/en-gb/news/dev/controlled-ruptures-making-valorant-s-fracture/). A single rotation through spawn left defenders vulnerable to being sealed in by remaining attacker abilities. The team developed a safer rotation through spawn. [J] Block the strongest junction and time both teams’ alternatives. Preserve a deliberate siege if escape is not the promise.
2. [O] [Split, B entry](https://playvalorant.com/en-us/news/game-updates/valorant-patch-notes-2-01/). Entering forced a difficult choice between vertically separated risks. A material stack gave cover that separated those angles. [J] Count simultaneously exposed opposing positions along the entry path. Stacked threats can remain desirable when preceded by a scouting view.
3. [O] [Split, rafters](https://playvalorant.com/en-us/news/game-updates/valorant-patch-notes-2-01/). A rear corner required too much commitment to clear. Altering a sloping wall let players check it earlier from the rafters. [J] Mark the first frame of visibility and the point of irreversible descent.
4. [O] [Icebox, A defence](https://playvalorant.com/en-us/news/game-updates/valorant-patch-notes-4-04/). Defenders faced too many possible attacker angles. The team removed a small peek over pipes and adjusted back cover. [J] Sweep eye heights in small increments. A tiny visible head can matter more than a large decorative opening.
5. [O] [Bind, short A](https://playvalorant.com/en-us/news/game-updates/valorant-patch-notes-4-0/). Stacked cover enabled an unusually strong one-way smoke. The team changed the stack and added a bench for another entry option. [J] Place the actual effect at legal edges. Compare reciprocal visibility from seated, standing and elevated eyes.
6. [O] [Pearl, ramp](https://playvalorant.com/en-us/news/game-updates/valorant-patch-notes-6-11/). A screen and protected hiding spot gave attackers many ways to delay a retake. The screen became shorter, a jump replaced the ramp and the hiding spot went away. [J] Measure exposure while leaving cover as well as while entering it.
7. [O] [Sunset, B Main](https://playvalorant.com/en-us/news/game-updates/valorant-patch-notes-9-08/). A box gave excessive leverage after planting. The developers simplified cover while retaining the position as an option. [J] Replay the same space once with an approach objective and once with a timed defence. Geometry can fail only after a state change.
8. [O] [Lotus, breakable door](https://playvalorant.com/en-us/news/game-updates/valorant-patch-notes-8-0/). Fighting out of the connector was awkward after the door broke. The team added space beside it. [J] Sweep through every destruction state with a companion and inspect the newly exposed wall return.
9. [O] [Breeze, mid rotation](https://playvalorant.com/en-us/news/game-updates/valorant-patch-notes-7-04/). Large-scale traversal was complicated by many threat directions. One side of the central pillar closed and the nearby pocket narrowed. [J] Distinguish geometric distance from hesitation time by comparing an empty run against a contested run.
10. [O] [Fracture, A Rope](https://playvalorant.com/en-us/news/game-updates/valorant-patch-notes-5-07/). One smoke could dominate the route. The path changed to expand defensive options. [J] Rasterize the effective blocking footprint over the route graph. Count whether one placement dominates every useful approach.
11. [O] [Factorio, hazard concrete](https://www.factorio.com/blog/post/fff-214). Different paving transitions produced bad edge cases. The renderer first solved a shared concrete boundary and then the special marking transition. [J] Render every two-material corner adjacent to a third ground type. Separate broad terrain continuity from graphic overlays.
12. [O] [Factorio, crater rims](https://direct.factorio.com/blog/post/fff-386). Large crater art implied steep walls, while a rectangular collider blocked empty corners and the apparently usable centre. Developers formed rings of removable cliff sections. [J] Trace a circle with a placement ghost, including the middle and broken edges.
13. [O] [Factorio, acid terrain](https://direct.factorio.com/blog/post/fff-386). Liquid puddles conflicted with the dry world and made building on them look wrong. The art changed to dried remains. [J] Show valid and invalid placement screenshots without UI. Ask which ground looks usable.
14. [O] [Factorio, water and plateaus](https://www.factorio.com/blog/post/fff-401). Combining elevations reduced water. Raising water then flooded canyons and separated land. Mixing in ridge-based elevation supported connectivity. [J] Sweep water levels across seeds and plot largest reachable land fraction alongside wet area.
15. [O] [Factorio, starting biome](https://www.factorio.com/blog/post/fff-401). Undesired desert starts prompted a separate control for moisture near spawn. [J] Compare starting resources and vegetation at fixed seed with the control changed. Check distant terrain remains stable.
16. [O] [Factorio, resource boundaries](https://factorio.com/blog/post/fff-258). Noise added around a patch inflated total resources because the outside offered more area for gains. The developer subtracted a fraction of noise amplitude as compensation. [J] Integrate quantity across many regions before and after adding visual irregularity. Preserve the economic target independently of silhouette.
17. [O] [Factorio, constrained tracks](https://www.factorio.com/blog/post/fff-377). Existing track shapes made navigation through tight gaps restrictive. New curves and intermediate diagonal directions expanded routing options. [J] Build an obstacle fixture with offset parallel routes and test occupied footprints including signals.
18. [O] [Sable, flat-shaded depth](https://www.gamedeveloper.com/marketing/how-shedworks-refined-the-art-of-sable-in-pursuit-of-readability). The simplified world made distance and grounding hard to read. The team layered shadows, atmospheric depth and line treatment. [J] Compare landing predictions with each layer removed. Preserve graphic simplicity where cues already work.
19. [O] [Arise, environment iteration](https://www.unrealengine.com/developer-interviews/arise-a-simple-story-uses-its-art-direction-to-tie-its-story-and-gameplay-together). Distributed controls across sky, fog, lighting and post made changing the scene over time cumbersome. The team collected properties into one data asset and coordinating actor. [J] Scrub backwards and reload at intermediate states. Confirm background and play layer agree in every state.
20. [O] [Lotus, A Stairs](https://playvalorant.com/en-us/news/game-updates/valorant-patch-notes-8-0/). A vulnerable stack allowed repeated fire through cover. The team made it nonpenetrable. [J] Check whether players can tell resistant cover from fragile cover before testing it. Verify gameplay collision and material cues together.

## Top 15 rules

[J] Use these as review decisions.

Rule | Reason | Exception | Check
---|---|---|---
Define failure first | Makes success falsifiable | Exploratory pass | Name counterexample
Require controls | Catches broken tests | Manual discovery | Inject then revert
Track stable IDs | Connects evidence | Anonymous particles | Reload
Record unknowns | Prevents false passes | Optional content | Audit matrix
Classify pairs | Gives context | Far unrelated props | Inspect unresolved
Sample supports | Centres miss legs | Suspended object | Raise foot
Refine bounds | Avoids false overlap | Box-only world | Skew control
Verify orientation | Mirrors cancel | Abstract marks | Asymmetric glyph
Check topology | Reveals gaps | Open sheets | Double-sided pass
Use actual actor | Graph can lie | Static backdrop | Replay path
Test state reach | Keys alter access | Linear film | Lock own key
Compare motion | Stills hide pops | Fixed still | Reverse route
Preserve rest | Density varies | Pattern puzzle | Compare zone roles
Ask blind | Removes author hints | No reviewer means unknown | Save first answers
Retest neighbours | Fixes move faults | Isolated fixture | Repeat adjacent route

## Numbers table

Value | Unit | Condition | Evidence
---|---|---|---
5 | mm | hard support trial | [J]
2 / 2 | mm / degrees | socket trial | [J]
0.1 | mm | topology weld trial | [J]
2 | factor | density outlier | [J]
0.7 | correlation | repeated peaks review | [J]
160 | px | thumbnail width | [J]
10/12 | points | median blind trial | [J]
4/5 | people | each required action | [J]

## Faults by appearance

[J] What you see | Possible causes | Test that separates them | Fix
---|---|---|---
Floating boot | Rig or shadow | Section without shadows | Fix pose or receiver
Door seems locked | Path or visual grammar | Sweep then blind test | Widen or revise cues
Reversed sign | Parent, UV or image | Check basis and glyph | Correct offending stage
Sky pinholes | Missing face or winding | Double-sided ID | Fill or reorient
Flash on turn | Culling or loading | Force resident then visible | Prefetch or pad bounds
Moving stains | Projection or lighting | Freeze light then inspect UV | Anchor coordinates or shadow
Lost after reload | Stale state or orientation | Compare graph and landmark | Restore state or local bearing
Clean metrics, poor play | Wrong question or missing state | Watch fresh first run | Add counterexample and test

## Unknown or disputed

[J] Detector thresholds and scoring gates have not been calibrated against a labelled dataset. No production scene, phone capture, blind participants or detector execution is claimed. Cases cluster in competitive layouts and procedural terrain. Individual patch outcomes lack independent success measurements.

## Sources

[O] [Validator](https://github.com/KhronosGroup/glTF-Validator), [snapshot comparisons](https://playwright.dev/docs/test-snapshots), [bounds](https://threejs.org/docs/pages/Box3.html), [ray tests](https://threejs.org/docs/pages/Raycaster.html), [matrix operations](https://threejs.org/docs/pages/Matrix4.html), [navigation](https://recastnav.com/structrcConfig.html). First-hand case links appear beside each numbered intervention.
