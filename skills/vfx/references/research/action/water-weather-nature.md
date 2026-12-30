# Weather that agrees at every distance

**OWN CONCLUSION** governs all procedures, interpretations and predicted faults. **START VALUE** covers all trial quantities except explicit **SOURCED** passages. Directions below point where material travels. Convert any weather input named for the direction it comes from once at entry.

## One wind at one strength

**SOURCED [G](https://blog.playstation.com/2021/01/12/how-stunning-visual-effects-bring-ghost-of-tsushima-to-life/).** Sucker Punch tuned many receivers together. A particle-driven displacement that looked good on grass cost too much and read poorly on larger vegetation. A scrolling coarse gust shared with trees and shrubs plus a smaller travelling pattern improved agreement. Local displacement remained valuable for passing characters. The team also describes uphill look-ahead, letting particles drift out over falling ground, disc-like leaves contacting surfaces and persistent leaves disturbed again after settling.

**SOURCED [B](https://www.weather.gov/media/pah/Skywarn/BEAUFORTSCALEHANDOUT.pdf#page=1).** In the NWS land descriptions, force 1 shows in smoke before appreciable flag motion. At 3 leaves and small twigs keep moving and flags extend. At 4 loose dust lifts and small branches move. At 5 small leafy trees begin swaying. At 6 large branches move continually. At 7 whole trees move. The speed columns refer to 10 m above ground. This is an observational ordering, with no game response constants.

**OWN CONCLUSION.** The reported viewer saw stronger wind in trees than in grass and flag despite a shared input. A single number controls the cause. The viewer infers the cause from many outputs, including how often something goes slack, how long it leans, how much of it moves, and what becomes airborne. A tree with a long lever can move through many pixels on a modest bend. Equal tip displacement or equal shader multipliers would obscure that distinction.

### Calibrate a gust before scattering anything

1. Put a flag of known length, grass patch, flexible twig, trunk, smoking pot, loose leaves and rain in one exposed strip at the same depth. Place duplicates behind a wall with a visible gap. Include a ground grid, a fixed side camera, a view along the wind and the gameplay view. Disable camera sway and individual random gust generators. Keep each object's static posture as a baseline.
2. Choose an observable row. For a gentle breeze require an extended light flag and restless leaves while the heavy structure is quiet. Draw a calm, chosen and next-stronger frame side by side. Set branch bends before adding leaf flutter. If the tree alone says gale, inspect how far down its trunk the animation starts, projected silhouette change and how long the crown stays displaced.
3. Store a horizontal vector, scrolling broad field, optional small turbulent component and shelter factor per position. Apply shielding using an upwind obstruction test or authored exposed regions, softened downstream. Associate the wall gap with a local stream. Add passing bodies as brief local displacements. Keep a separate upward term for hot matter and downward term for fall. The flag and a puff next to it should receive the same large gust at the same instant.
4. For free matter drive horizontal velocity toward local air velocity. A useful update is v += (air − v) × (1 − exp(−dt / responseTime)). Integrate position with the new velocity. Apply settling separately. For a tethered thing drive a bend target and damp its return. A free puff keeps moving after the gust. A bent stem returns. Sampling wind only on birth makes old particles deaf to a new gust.
5. Send a single front across the strip. Start a crest at one marker, let its pattern travel 5 m/s and watch a second marker 10 m away receive it two seconds later. This pattern speed is chosen independently of material velocity. Use a 1 s rise and 2 s fall before adding irregularity. Restore fine flutter only after the broad response agrees.
6. Capture isolated crops without labels. Ask for a wind category and direction independently, then show the ensemble. Compare the exposed group first, sheltered group second. If isolated answers agree but the ensemble still seems wrong, inspect perspective, screen coverage and which receiver moves at the highest contrast. A near bright flag can dominate a distant canopy. Correct readability alongside motion.

**SOURCED [Drop](https://ntrs.nasa.gov/api/citations/20180002207/downloads/20180002207.pdf#page=15) [Snow](https://acp.copernicus.org/articles/25/16729/2025/acp-25-16729-2025.html).** Terminal speed is the steady fall speed relative to air. NASA gives roughly 2 m/s for 0.5 mm rain, 7 near 2 mm and 9 for drops above about 4–5 mm. Snow case 3 gives an inferred median of 0.6 m/s and middle half of 0.4–0.8 across 86,086 flakes. Replace the old 0.9 trial for that comparison. **START VALUE.** Other speeds and response times below are tuning inputs.

|Receiver|First trial|Read the strength from|When it appears too stormy|
|---|---|---|---|
|Smoke above the hot stem|0.25 s response, 1.5 m/s rise|Centreline drift per metre risen|Check rise speed and source attachment before reducing horizontal drive|
|Pollen and fine dust|0.12 s, settle 0.05 m/s|Group drift between two posts|Reduce turbulent amplitude and stop permanent ground emission|
|Dry detached leaves|0.35 s, settle 0.7 m/s|Downwind travel, hang and occasional lift|Raise lift threshold, reduce number loose, keep falling direction|
|Feather|0.5 s, settle 0.35 m/s|Broadside glide separated by little stalls|Lengthen each turn and reduce independent lateral loops|
|Snow|0.3 s response trial, descend 0.6 m/s from case 3 below|Tilt and drift of a group|Remove camera motion and narrow speed spread|
|Rain|0.6 s, descend 7 m/s|Streak tilt against a vertical pole|Remove extra slant baked into the texture|
|Flag and grass|0.15 and 0.1 s to start yielding|Time extended and fraction bent|Restore sag and rooted lower portions|
|Bough and trunk|0.5 s for bough, trunk nearly fixed at gentle|Frequency of whole-crown shifts|Lock roots, cut trunk rotation first, reduce slow amplitude|

### A worked disagreement

Assume a steady 2 m/s lateral flow at the test strip after shelter and a stationary side camera. Fully entrained material with 1 m/s descent travels about 2 m sideways per metre fallen, while a 7 m/s streak travels about 0.29 m. A 2 m/s rising column tends toward a one-to-one lean. Matching the angles would imply different winds. A freshly emitted drop may not have reached the local lateral speed. Initialise high incoming rain with an upstream velocity or allow a hidden settling distance. Measure the middle of tracks, excluding birth and collisions. In camera space subtract the motion of nearby static markers at the same depth. Looking along the flow, use ground contacts and side view instead.

If the flag still hangs while branches heave, freeze the crest and examine flag weight, pinned vertices, cloth stiffness and the fraction of time fully extended. Then reduce the broad crown drive if the whole tree moves too soon. Inspect grass edge-on. Grass can bend correctly yet look still when every blade shares the same colour. Reveal the passing wave with changing normals or alternating exposed undersides. Do not fix this by increasing wind everywhere. Save the working response curves per material and test the transition back to calm as carefully as the peak.

## Rain starts at the receivers

**SOURCED [WET](https://seblagarde.wordpress.com/2012/12/10/observe-rainy-world/) [RAIN](https://seblagarde.wordpress.com/2012/12/27/water-drop-2a-dynamic-rain-and-its-effects/).** Lagarde notes streaks depend on exposure and light, ripples need enough water, and different accumulations disappear at different times. His implementation separates numerous nearby splashes from individual airborne drops, uses an overhead depth representation with artist control, supports special drips and discusses sky occlusion. His reported PS3 example gives about 0.32 ms for a 256 × 256 depth map and 0.33 ms for heavy rain splashes. These are historical results for that workload.

Build dry, starting, steady, ending and drying states. Give each surface exposure, water storage, drainage direction and material response. Increase stored water with exposed rainfall, reduce it by drainage and drying, divert overflow to the next receiver. Use the same state for sound and footprints. A single rain amount driving everything directly makes the road dry as the last drop falls.

### In the air

For a walking camera start with a near region extending about 3 m, middle out to 15 m and a farther veil. In the nearest metre keep few high-speed marks and fade them near the eye. Generate middle streaks in world cells around the view. Recycle cells beyond visibility with deterministic seeds. Clip lengths at contact, fade far density into lower contrast and let a distant shower obscure the hill in a shaped band. A constant screen overlay attached to a turning camera reads as scratches. Pan past a pole to check parallax.

Compute a streak from the projected start and end during a selected exposure, including camera movement. At 7 m/s and 1/100 s start around 7 cm in world length. Dim or narrow lengthened streaks so changing the shutter does not multiply total light. Use local lighting for visibility near street lamps. At noon let a dark doorway reveal falling water. At night resist outlining every drop against black. For heavy rain increase receiver activity, ambient sound and distant veiling before filling the sight line.

Test cover along the fall direction. An overhead height field works for open roofs but misses multiple floors and sideways entry. For an underpass split volumes by deck, or cast toward upstream sky against simplified roofs and walls in a local grid. Give openings their actual shape. Walk under a canopy, turn toward the rain and look down. Verify dry overhead space, a narrow windward intrusion, drip at the lip and a wet transition along the threshold. Do not let the indoor camera disable the outdoor view.

### At contact

Use statistical placement for dense small impacts nobody can individually follow. Sample exposed surface points, reject steep faces for upward crowns and orient by normal. Begin with a tiny dark interruption, then 2–4 pale strokes lifting a few centimetres and gone in 80–160 ms. On dirt use a dark spot and nearly no crown. On corrugated metal let the sound supply much of the event. On standing water depress the centre, form a tiny crown and launch an expanding ring from that exact point. A visible isolated drip demands a traced landing. Random splashes beside it reveal the trick immediately.

For a ring, store centre, birth, initial amplitude and speed. Start at 0.35 m/s and let amplitude fall over 0.8 s. Draw a neighbouring positive and negative slope in the normal field so a reflected line bends then returns. Let the radius keep growing while contrast goes. Restrict rings to connected water, clipping at stones. Mix slopes before shading overlapping waves. Equal bright outlines crossing a dry stone suggest a targeting interface. In a flat game alternate a light and a darker broken arc and remove the far side first.

Let porous paving darken unevenly before reflecting a coherent sky. Fill cracks and hollows according to stored water. Move from scattered highlights to a smoother upper layer and a quieter underlying bump pattern where depth increases. Keep rough dry ridges. On stopping rain suppress new rings first, allow uneven drying around edges and retain low puddles. Check a bright sign reflected at grazing angle. If every surface reads as black plastic, compare dry and wet diffuse separately from the reflection and restore variation by material.

### Glass, roof, leaf

On window glass work in pane coordinates. Spawn small pinned beads on exposed areas, grow a few until they merge and release a larger runner down the tilted pane. Leave a tapering wet path with a few stationary beads along it. Distort the scene behind the pane only inside the drop with opposing edge offsets and a small reflected light. Keep foreground hands and lettering on their correct side. Watch the window during a side step. Beads moving with the eye belong on a lens. A distant window can use a slow moving highlight and streak texture instead.

Feed gutter low points from the roof catchment. Let the drop swell against the lip, narrow at the top, break, accelerate downward and trigger a landing. For a heavy shower join neighbouring points into intermittent strips, broken by gutter brackets. Keep late drips after the rain stops. Place a stronger sound under exposed metal and a slower irregular plink at a leaking corner. If all corners drip together, vary reservoir capacity and initial fill.

Put leaf beads on the moving tip. Bend the tip under an accumulating bead, release with the tip's current velocity on a shake and let it spring back. A second leaf may intercept the drop. Use this chain near a player or sheltered seat where individual tracks can be watched. In a wide forest move to a few representative clusters and darker patches beneath. Follow a single falling bead frame by frame. Check the exact switch from leaf coordinates to world coordinates.

## Snow has a memory

**SOURCED [SN](https://colinbarrebrisebois.com/wp-content/uploads/2022/06/s4614-dx11-rendering-gameworks-batman-arkham-origins.pdf#page=7).** The Batman slides describe runtime displacement height maps, console relief mapping and dynamic allocation for rooftops and streets according to size, actors and visibility. The design explicitly includes sliding, falls and fights beyond footprints.

Give flakes three populations. Small distant marks soften into haze. Mid-distance clumps drift across vertical reference lines. A few larger near shapes cross rapidly in projection and lose focus before filling the eye. Vary spin so the projected area changes without each flake blinking out. Against a bright sky use a slightly darker underside. Under street light let flakes appear in the beam and leave it again. If the field resembles stars, reduce contrast, separate drift from shimmer and inspect from a moving camera.

**SOURCED [Tracks](https://blog.playstation.com/2025/10/23/ghost-of-yotei-tech-deep-dive/).** Ghost of Yōtei draws interacting geometry and particles into a buffer storing surface displacement. Disturbed branches can shed snow. **OWN CONCLUSION.** Keep a map of depth on exposed surfaces. Press it down along a swept sole or rolling body, release loose material at the rim and refill gradually under snowfall. Cross the map boundary twice and check whether the track jumps.

For a cheap version stamp a shaded print with direction, compressibility and age. For a nearby hero field store depression and loose rim separately, update normals after stamping and allow fresh fall to soften old edges. Persist important tracks outside the local cache if they guide play. Turn back after crossing a streaming boundary. Tracks that vanish can break a pursuit. A snow-covered stair needs separate tread receivers so one footprint does not bridge empty air.

## Water in motion

**SOURCED [W](https://developer.nvidia.com/gpugems/gpugems/part-i-natural-effects/chapter-1-effective-water-simulation-physical-models) [SEA](https://history.siggraph.org/wp-content/uploads/2022/09/2018-Talks-Ang_The-Technical-Art-of-Sea-of-Thieves.pdf#page=1).** Finch separates large geometric undulations from small normal detail and discusses steepening crests with lateral displacement. Rare describes peak and intersection foam, repeated blur with feedback, authored texture and sea-state changes. Calm water in that account keeps intersection foam. Its shallow-water section describes projecting depth into the simulation for objects interrupting a fall or standing in a stream.

### Splash and wake

Locate the first crossing of the moving water surface, including the wave height. Decompose entry into downward speed and sideways travel. Start with a hollow or dark break, throw a crown around the displaced area, allow its rim to break into droplets, bring the crown down and send a weaker return up the middle. Launch the first ring at contact and smaller rings when large droplets return. Give shallow entries a forward fan. A fast skim leaves several directional skips. A body rising out trails sheets attached briefly to edges, then hanging drops.

**SOURCED [Jedi](https://simonschreibt.de/gat/jedi-fallen-order-splishy-splashy/) [Crown](https://public.websites.umich.edu/~rddeegan/PDF/CrownSplash.pdf#page=3).** Trümpler found shaped mesh particles and small drops in Fallen Order. A laboratory crown in silicone oil is visible at 1.85 and 3.15 ms. Neither frame supplies a boot splash duration. **Change.** Replace the fixed boot schedule with filmed contact landmarks. Start the sheet at entry, split its rim into droplets as it thins and cut an opening where the foot exits. Test front and back occlusion. For boats keep old foam on the water after turns.

### Open water and shore

**SOURCED [Sea](https://simonschreibt.de/gat/zelda-wind-waker-hyrule-travel-guide/).** Trümpler and Warby describe Wind Waker's subdivided water following the boat. The finite detailed area can become visible. **OWN CONCLUSION.** Spend geometry on nearby crests that cut the horizon or touch the hull. Move the patch under the camera while sampling wave phase in world coordinates. Freeze time and sail. A crest travelling with the boat exposes the error.

Create foam only where the water breaks, compresses or meets an object that disturbs it. Carry a previous coverage field forward by surface flow, inject fresh patches, soften and decay existing values, then cut larger islands with an authored cellular texture. Try bright compact foam at birth and broken translucent flecks over 1–4 s. Hold an occasional older patch in a sheltered eddy. A sharp unchanging white collar around every post reveals a depth threshold. Break it downstream and keep a history as waves recede.

At shore drive a wet edge up the slope, slow it, leave foam stranded and return a thinner stream between stones. Delay the darkest wet line behind the highest reach. Time the broad crash to breaking and the hiss to return. A flat side-scroller can use three offset contour strips with the same arrival times. For low poly use changing crest faces and sparse cutout fragments. For pixel art move a connected highlight cluster, split it around a rock and leave one darker sand band. Avoid shifting the entire water tile in lockstep with foam.

### Waterfall and mist

Start the stream upstream of the lip and carry horizontal momentum over it. Curve downward, increase spacing between travelling marks as speed grows and narrow the coherent sheet before separating strands. Place darker gaps behind the main ribbons so depth reads. At impact turn a portion upward as spray, a portion outward as churning whitewater and the rest into downstream current. Pin mist generation to the actual contact line. Drift it with local air after release. Under a moving outlet move the impact after travel time, leaving the old plume alive.

For a character in the sheet carve a temporary silhouette in flow coordinates, split around the shoulders, add short outward fans and allow the gap to close downstream. The low-cost version uses a moving capsule mask in the falling sheet and two emitters on its sides. Check from behind. Cutting only a screen-shaped hole gives the game away. Place the dominant roar at the basin and finer sound near the lip. When hiding behind the fall, damp the appropriate sound and retain nearby drops.

## Short events in moving air

**SOURCED [L](https://www.weather.gov/safety/lightning-science-return-stroke) [TH](https://www.weather.gov/safety/lightning-science-thunder).** NWS identifies the bright return stroke after channel connection and describes thunder arriving from different parts of a channel, with roughly five seconds of sound travel per mile. These are weather observations. They do not establish acceptable display flash limits.

For distant lightning build a branching path with one continuous trunk and thinner interrupted offshoots. Reveal as a single event, keeping the cloud response broader and less intense. Show which side of roofs catches the light and where reflections appear. A distant one-mile event can yield a low rumble about five seconds later. Preserve a local warning before any damaging strike. Use an independent no-flash presentation with a steady cloud opening, persistent path and spatial sound or caption. Test the combined final sequence using [the accessibility review](player-feedback.md), including repeated strikes and reflected sky.

Give fallen leaves a resting orientation from the receiver normal and a lift threshold dependent on dryness. A passing foot pushes a few sideways, a gust catches one edge, the surface rolls into air and the leaf settles on the next actual surface. Let it float on water, collect at a kerb or briefly circle behind a post. A feather can lag behind the source, tip from one broadside to the other and skid after first contact. Keep small oscillations around net downwind motion. Check a long exposure of tracks for identical sine waves.

Release pollen from a flowering patch during disturbance. Make light reveal the cloud and end it before every path fills. For sand separate a thin fast layer of skipping grains from a larger soft drifting veil with delayed settlement. Break emission at wet ground and shelter. Carry colour from the source dune into the veil. Insects need intention. Give each group a feeding point and radius, brief hovering, short trips and a startle response. A small flying insect can correct against mild wind and seek shelter when it cannot maintain position. If it behaves exactly like pollen, show a landing and deliberate return.

## Final route

Run from a dry room through a door, under a tree and across a flooded road. Stop moving during a gust. Look back after the rain ends. Verify which surface changed first, which remained dry, which sounds crossed the door and which small things continued after the main event. On the lowest tier keep shelter, contact, travel direction, surface memory and any decision-relevant mark. Trade individual droplets for a few readable chains, distant geometry for value change and elaborate fluid motion for a shared field. Recheck the isolated wind categories after every reduction. Removing the flag's flutter while preserving full tree movement can reintroduce the original fault.

## Pixel waterfall comparison

**SOURCED [SLYNYRD, Pixelblog 10, 2018-10-12 URL, waterfall and sparkle loop](https://www.slynyrd.com/blog/2018/10/12/pixelblog-10-water-in-motion).** The artist's vertical bands sag and darken as they descend and break near the splash. The adjacent sparkling surface example uses a six-frame loop. **SOURCED [supplied X notes](../practitioner-posts.md), Deepnight Games, May 2021, author's account.** A moving particle birth position driven by cosine and additive rendering can suggest a wave within a limited palette.

**OWN CONCLUSION.** Compare two thumbnails. In the first carry a broken band down the waterfall and schedule the splash on its disappearance. In the second move only the birth points across the lip and let recently released pixels fall straight down. The latter leaves a history of the lip's motion. If the whole curtain swings like fabric, check whether older pixels are still parented. For additive points on pale water reserve a darker backing locally or switch to an opaque cluster. A limited palette does not decide whether the final image must remain indexed. Ask which of those two art constraints actually applies.

## Source key

- **G** · Sucker Punch, Matt Vainio, 2021-01-12, Ghost of Tsushima, Wind, animals, Leaves and Duels, biome placement
- **B** · NWS Paducah, undated, Beaufort handout p1, land rows 0–7
- **WET** · Sébastien Lagarde, 2012-12-10, Water drop 1, puddles, ripples and lighting
- **RAIN** · Sébastien Lagarde, Dontnod, 2012-12-27, Water drop 2a, splashes, drops, edges and intensity
- **SN** · Barré-Brisebois, WB Games Montréal, 2014 Batman rendering slides, Deformable Snow Surfaces, Our Approach 1–2
- **W** · Mark Finch, GPU Gems ch 1, undated NVIDIA web edition, two simulations and Gerstner Waves
- **SEA** · Ang, Catling, Cifariello Ciardi and Kozin, Rare, SIGGRAPH 2018 talk paper, water paragraphs
- **L** · NOAA NWS, undated, Understanding Lightning, Return Stroke opening
- **TH** · NOAA NWS, undated, Understanding Lightning, Thunder paragraphs 2–4
