# Review effects in the moving game

**OWN CONCLUSION** covers the procedure, table and interpretation. **START VALUE** applies to all trial numbers unless labelled **SOURCED** or **MEASURED**. Only the synthetic mask check was run here. No actual game, device or flash sequence was certified. This extends the local [environment maps](../../../../environment/references/maps.md) into event time. Preserve its fixed-view comparisons, then add changing state, deadlines and the intended observer.

## Make a capture that can answer a question

Pick a specific reported failure such as “I dodged outside and still took damage”. Write two competing explanations before opening a shader. Perhaps the edge moved between frames. Perhaps the feet appeared outside but the hurt volume still intersected. Record the action, input times, authoritative state, active query, camera pose and presentation times together. Give the replay a stable seed. Keep one broken version. A proposed test must expose the known failure before it can clear a revision.

Use three separate runs.

1. **Deterministic diagnostic.** Lock camera, simulation step, spawn order, exposure, resolution, random streams and lighting. Freeze changing backgrounds if they are irrelevant. Reset history buffers consistently and pre-roll enough frames for temporal effects. Capture before, during and after. A frozen particle simulator with a live shader clock is not a frozen effect.
2. **Matched variants.** Replay identical inputs with layers suppressed only at render time so random consumption and gameplay remain consistent. Save beauty, no effect, critical shape only, each secondary group alone, flat actor and effect IDs, opaque depth, live danger mask, submitted area and final display. Disable camera movement for one pair even if it is part of the effect. Label intermediate linear images separately from encoded images.
3. **Actual experience.** Restore final post effects, audio, interface, camera follow, adaptation, quality scaling and device timing. Repeat under load and with reduced settings. Keep an uninstrumented timing run. Diagnostics, copying images and extra passes can change the problem. Save both game timestamps and wall time for every presented frame.

**SOURCED [DK](https://www.lavanguardia.com/vida/20250710/10876902/donkey-kong-bananza-nintendo-switch-2-entrevista.amp.html) [REG](https://playvalorant.com/en-gb/news/dev/the-state-of-hit-registration/).** Takahashi distinguished deliberate emphasis through hit stop and slow motion from occasional performance loss during large voxel changes. Lee shows why the frame containing a tracer can be too late to reconstruct the aim sample. Together these accounts motivate separate clocks and event records.

**START VALUE.** Capture half a second before a quick hit and two seconds after, extending to the last remnant or return of control. Use original frames for contact and dropped-frame work. Make a second small strip at −100, −33, 0, +17, +50, +100, +200 and +500 ms, choosing the nearest real presentation and printing its actual offset. A missing frame is a finding. Interpolating it would conceal the problem.

## Maps for time and area

### Movement, appearance and disappearance

With a fixed camera compare adjacent luminance frames and also pairs about 100 ms and 500 ms apart. For each pixel store absolute change, sign and time of maximum. Show increases in warm tones and decreases in cool tones. Add a separate count of how often the pixel changed. A single clean wave should leave a travelling band. A fixed noisy square can reveal unstable dither, resampling or a shader acting outside its mask. Fast travel can produce separated old and new outlines. Inspect midpoint frames before concluding it teleports.

When the camera moves, compare against a simultaneous replay without effects. For tracking across frames, reproject static positions using depth and the two camera matrices, masking disocclusions. Use object motion for moving actors. A flat pan correction fails at different depths. Inspect an unlit static marker. If it lights up, fix registration first. Uniform surfaces can move invisibly except at their edges. A stationary light can change every pixel without any matter moving. Keep a path overlay of particle IDs to separate those cases.

### Screen share, overlap and duration

Define the viewport per player and a region of interest for the target, feet, reticle, route or resource counter. Compare three measures at every time t.

- **Submitted footprint.** Draw each primitive to a count target with matching vertex motion and clipping. Count the union of touched pixels and the sum of layers separately. A transparent corner still occupies potential work.
- **Optical coverage.** For source-over opacity use A = 1 − product(1 − alpha_i) across surviving layers. Mean A estimates obscuring coverage for that model. Additive light, distortion and tone mapping need the next measure.
- **Visible change.** Compare matched final images with and without the effect. Record the fraction with absolute linear luminance difference above a trial 0.03. Repeat at 0.01 and 0.08, and check a colour difference channel for equal-luminance tint. This is a sensitivity sweep, without a perceptual pass mark. A global exposure change is real in the final image even when the emitter occupies one corner.

Plot each over wall time. Record maximum, time above the chosen threshold, longest uninterrupted obstruction and integrated coverage in screen-seconds, summing fraction times actual interval. Do the same inside the target region with that region as denominator. Exclude absent targets as missing observations. Report when the effect intersects the decision interval. A large celebration after control ends and the same celebration during a parry window need different verdicts.

**MEASURED • in-memory binary-mask check.** Iterated all 6,000 integer pixels of a 100 by 60 grid. Target x from 40 through 59 and y from 25 through 34. Each trial mark occupied 200 pixels, about 3.33% of the screen. A mark at the upper left covered zero target pixels. Centred on the target it covered all 200. Shifted five pixels right it covered 150 and left 50 target pixels outside while adding 50 outside the target. This tests arithmetic only. The same overlap is desirable for an accurate warning and undesirable for a fully opaque cosmetic cloud.

### The boundary a player actually sees

Export the authoritative query at each active tick. If the rule is intersection with a player capsule, sample valid player-centre positions using that capsule on the local walkable surface. A raw attack disk and the set of dangerous foot positions differ. Record which convention the game teaches. Project both into the camera with the same occlusion and height limits. Test the cue before activation against the advertised future region, then against the current active region. Avoid comparing a warning for a future expansion to an empty current query.

Trace the edge a stranger thinks matters on a paused frame, without debug lines. Fill enclosed regions for comparison. Show missed dangerous positions in magenta, extra warned area in cyan and overlap in white. Count missed area divided by actual dangerous area, extra area divided by indicated area and intersection over union. If both are empty report inactive. If only one is empty report missing or stale. For thin lines also sample signed nearest-edge distances in ground units and display pixels. A narrow corridor can vanish in a good global overlap score.

Walk test points just inside and outside, including ends of a rectangle, sharp bends, two elevations and a moving platform. Log first visible warning, position lock, first damaging tick, last damaging tick and visible clearance. A lingering decorative edge may teach players to wait after safety returns. Remove the live pattern at expiry and repeat the same test.

### Value and focal order

**SOURCED [WC](https://www.w3.org/TR/WCAG22/).** For standard sRGB the W3C relative luminance definition linearises each normalised channel using division by 12.92 at or below 0.04045, otherwise raising ((c + 0.055) / 1.055) to 2.4. The resulting weights are 0.2126 red, 0.7152 green and 0.0722 blue.

Apply this to final SDR frames with known encoding. Do not decode a linear capture twice or treat HDR code values as sRGB. For points around the edge compare a narrow inside strip with adjacent outside ground and the matched background underneath. Keep signed contrast to find polarity flips and absolute contrast to find lost stretches. Report the weakest continuous arc and its duration alongside median separation. Averages miss a gap exactly where a player must exit.

Render the event on charcoal, pale sand, mid-grey, coloured grass, patterned stone, reflective water and a bright sky. Try both sun directions, the darkest playable room, adaptation at the door and every team colour. Shrink to actual phone size, then a 160 pixel wide diagnostic. Blur enough to lose the smallest detail. Name the first shape still visible. Compare with a binary silhouette and greyscale. If a halo wins, reduce its radius. If the target vanishes behind one bright edge, interrupt that edge locally. The test predicts possible failure. A person performing the task decides.

**SOURCED [PX](https://www.slynyrd.com/blog/2020/12/14/pixelblog-31-shmup-sprite-design) [PW](https://www.slynyrd.com/blog/2018/10/12/pixelblog-10-water-in-motion).** SLYNYRD discusses a double contour for visibility over varied backgrounds and describes a waterfall built from lip, flow and splash with falling bands breaking up. These suggest two useful inspections, contour survival and synchronisation between regions. The projectile article's flashing suggestion is excluded from the prescription.

### Layer ablation and time curves

Align a strip of images with plots of active radius, hot area, mean opacity, maximum target obstruction, sound onset, held pose and input release. Use wall time on the horizontal axis. Plot simulation time underneath. Compare the speed of the moving front with the derivative of area. A ring can cover more pixels even while radial speed decreases. Distinguish a curve for position from one for brightness. If all peaks coincide ask which carries the decision and which could move later.

Mute one layer at a time, then build up from only the boundary and result. Test no bloom, no local light, no distortion, no debris, no camera response and no sound. If removing any one of two layers changes nothing, remove both before declaring either redundant. A cue that doubles sound for deaf players has a job even when a hearing reviewer does not miss it. Keep a before and after paired by seed and present in mixed order.

## Loops, wind and performance

For a loop capture several complete periods at native presentation times. Measure last-to-first difference and compare with internal adjacent differences, including speed and direction across the seam. A duplicated frame can make the difference zero and still create a stutter. Follow one recognisable feature across the wrap. For nonperiodic emitters compare total area, centre of mass and birth counts instead. Start, stop and restart midway. A perfect loop can still fail when a nozzle closes.

Use the [wind strip](water-weather-nature.md) with isolated crops. Plot source gust and receiver response at each marker. For grass track median tip deflection, for flag measure extended length over cloth length, for tree use branch angle relative to rest, for particles use median downwind velocity after subtracting camera motion. Normalise each against its own calm and chosen strong reference, retaining raw units too. Compare arrival, peak and release. A later branch peak can be appropriate. Smoke returning to its old position with the branch is suspect. Compare direction with local shelter and altitude before changing response.

**SOURCED [T](https://developer.mozilla.org/en-US/docs/Web/API/EXT_disjoint_timer_query) [MD](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/WebGL_best_practices) [AND](https://developer.android.com/games/optimize/framerate) [OFF](https://developer.nvidia.com/gpugems/gpugems3/part-iv-image-effects/chapter-23-high-speed-screen-particles).** MDN describes asynchronous timing support, a distinct WebGL 2 timer extension and a disjoint status, and warns about synchronous reads. Android recommends looking beyond average FPS to slow frames. Cantlay demonstrates that one draw call can still involve tens of millions of particle pixels.

Render a diagnostic overdraw image by adding one per surviving fragment into a sufficiently precise target. First retain depth tests against opaque geometry and bypass cosmetic alpha rejection. Then repeat with material cutoffs. Show untouched black, one layer blue, two to four green, five to eight orange and higher red. Keep the numerical histogram. This is a model of raster overlap. Early depth rejection, shader complexity, sample count, tile behaviour, discarded fragments and bandwidth prevent conversion directly to milliseconds.

Replay 1, 5 and 20 events with both coincident and offset peaks. Face the camera into the cloud, pan past the edge and look away. Record device, render dimensions, scale, browser, power state, cold and warm first use, median and 95th and 99th percentile frame intervals. Use a supported GPU timer around relevant passes, read later when available and reject disjoint samples. If unavailable mark GPU time unknown. Compare reducing dimensions with reducing simulation records independently. Test sustained play after the device warms and return to the scene after unloading. Record resource counts before and after. A screenshot of the hottest overdraw pixel alone cannot locate a CPU stall.

## Flash triage before showing footage

**SOURCED [WC](https://www.w3.org/TR/WCAG22/) [X](https://docs.xbox.com/fr/build/game-principles/accessibility/xag-deep-dives/xag-118-photosensitivity).** WCAG's definition pairs opposing transitions, including a red test and a concurrent area condition in a visual field. Xbox also addresses spatial patterns and long exposure. See [criteria and scope](player-feedback.md).

Use the final presented order and timestamps at full resolution. Keep duplicates for their time contribution. Detect peaks and valleys across multiple frames, pair opposing excursions and examine every sliding second including loop boundaries. Evaluate general and saturated-red changes separately with an appropriate analyser. Combine simultaneous regions across emitters, interface, lightning, cutscenes, reflections, alternating shadow bands and abrupt camera cuts. Inspect local visual fields at relevant viewing distances. Downsampled thumbnails, global mean luminance and counts of individual bright frames miss hazards. Preserve HDR variants for qualified analysis.

Flag questionable intervals without replaying them to people. Replace rapid changes with stable contrasting shapes, remove repeated high contrast patterns and test again across random seeds and legal combinations. Do not recruit sensitive viewers to discover hazardous sequences. Record analyser, version, input encoding, assumptions, tested builds and untested paths. Passing an internal screen is no assurance of safety.

## Fault table • OWN CONCLUSION

Each cause is a hypothesis. A failed discrimination test sends the investigation back to the replay.

|Seen|Possible cause|Isolating test|Repair if confirmed|
|---|---|---|---|
|Outside yet hit|Capsule extends inward|Plot dangerous centres|Teach or draw centre convention|
|Looks hit but safe|Decorative edge overshoots|Hide fringe|Move ornament inside|
|Warning slides on hill|Flat projection|View slope sideways|Conform to reachable ground|
|Warning upstairs too|Projector crosses floors|Colour floor IDs|Limit receiver and depth|
|End of beam uncertain|Rounded cap exceeds query|Test endpoint ticks|Clip cap to legal end|
|Tracking seems fixed|Lock symbol early|Turn during charge|Switch symbol at lock|
|Safe too late visually|Live pattern persists|Compare expiry frame|Cut pattern, break residue|
|Interrupted cast explodes|Child timer survives|Cancel on each tick|Invalidate event generation|
|Foot cue behind thumb|Touch layout overlap|Capture actual hand positions|Expose perimeter outside touch area|
|Enemy disappears at range|Head impact too wide|Compare head width to mark|Shorten and shrink confirmation|
|Shoulder reads as head|Delayed world marker|Replay crouch with delay|Attach confirmed mark to body|
|Ally mistaken for foe|Hue carries ownership|Mute and remove colour|Add distinct contour rhythm|
|Skin suggests active buff|Idle motif reused|Compare idle and armed strips|Reserve live silhouette|
|Miss feels successful|Clip emits damage|Swing into air|Gate by confirmed result|
|Weak hit despite brightness|Pose glides through|Disable all effects|Restore resistance at contact|
|Heavy hit feels like hitch|Real frame gap during hold|Graph presentation and simulation|Fix stall separately from pause|
|Combo locks control|Accumulated hit stops|Log multi-target release|Bound shared pause|
|Shake never settles|Offsets accumulate|Plot stationary reticle|Return to stable base|
|Slash cuts through handle|Wrong sample pair|Trace both attachment points|Sample presented blade ends|
|Ribbon flips|View parallel to tangent|Orbit along path|Keep previous valid side|
|Line spans teleport|History continuous|Mark discontinuity tick|Start new strip|
|Pickup counted twice|Prediction replayed|Log receipt IDs|Deduplicate authority|
|Card target unclear|Burst precedes arrival|Solo traveller|Resolve accent at destination|
|Smoke forms coins|Centres too regular|View alpha only|Overlap irregular lobes|
|Smoke follows departing hand|All particles parented|Reverse prop motion|Detach released matter|
|Flame floats|Pivot above wick|Draw source local axes|Anchor base mask|
|Room strobes with fire|Light follows each tip|Plot light against birth rate|Smooth aggregate driver|
|Cup appears pressurised|Opaque jet and hiss|Mute and inspect silhouette|Break wisps and soften onset|
|Rain inside doorway|Vertical-only cover|Turn wind oblique|Sample upstream obstruction|
|Puddle rings on carpet|Missing water mask|Display receiver IDs|Gate by stored depth|
|Wake rotates with boat|Hull-space history|Turn sharply|Advect world samples|
|Waterfall splash out of time|Independent loops|Track one descending band|Trigger at common phase|
|Snow prints bridge steps|Single height receiver|Inspect stair side view|Stamp per tread|
|Trees in stronger weather|Trunk bends too early|Isolate trunk at gentle gust|Retune bend threshold|
|Leaves crawl down cliffs|Strict terrain following|Trace over falling ground|Use floor and uphill look-ahead|
|Particles march together|Shared seed and phase|Overlay birth traces|Vary local phase only|
|Puff pops at loop|Closing velocity mismatch|Compare seam derivatives|Redraw through boundary|
|Fire has dark fringe|Alpha applied twice|Composite over checker|Align association and blend|
|Atlas neighbour visible|Mip bleed|Freeze mip level|Extrude or isolate cells|
|Cards exchange order|Centre sort crosses|Orbit slowly with IDs|Split or order batches|
|Rocks cut smoke sharply|Mismatched depth units|Plot linear gap|Reconstruct both distances|
|Distortion bends interface|Wrong composition order|Disable scene copy pass|Composite interface later|
|Whole field turns milky|Bloom overdraw|Disable bloom alone|Limit energy and spread|
|First use freezes|Compile or decode|Cold versus warm trace|Prepare measured expensive variants|
|Dense fights slow at one draw|Fill cost|Halve each dimension|Trim and downsample haze|
|Slows off camera|Simulation still running|Count live updates|Cull or age dormant cosmetics|
|Hot phone loses warning|Quality drops primary layer|Force lowest tier|Reserve essential pass|
|Flash check misses hazard|Whole-frame averaging|Inspect local extrema|Analyse combined visual fields|
|Repeated pack hurts to read|Light peaks over item|Overlay text and peak masks|Move celebration off reward|
|Pause menu still moves|Shader uses wall clock|Freeze gameplay clock|Bind appropriate paused time|

## Stranger review

Show only screened, comfortable versions. Give a task without naming the effect. Randomise order and keep first attempts separate from trained attempts. Ask “Where would you stand?”, “When can you move?”, “Who did that?”, “What changed?”, “Can it still hurt you?”, “What did you receive?”, “Which way is the wind?”, “What made that feel heavy?” Ask for a point or action before an explanation. Record the visible frame, confidence, actual choice and whether the choice succeeded. An incorrect explanation with successful play may indicate another usable cue. Repeat without it.

Return the original capture, corrected capture, smallest map explaining the difference, exact build settings and remaining uncertainties. If nobody else has seen it, mark the result self-review only. Repeat the failed test in another encounter from the same family. A repaired torch means little if every other moving source still carries world smoke with it.

## Source key

- **DK** · Nintendo director Kazuya Takahashi, La Vanguardia, 2025-07-10, performance answer in Spanish
- **REG** · Riot, Kevin Lee, 2020-08-06, VALORANT, both case studies and tradeoffs
- **WC** · W3C, WCAG 2.2 Recommendation, 2024-12-12, 1.4.1, 2.3.1–3, general flash and red flash thresholds glossary
- **PX** · SLYNYRD, Pixelblog 31, 2020-12-14 URL, Projectiles and Explosions
- **PW** · SLYNYRD, Pixelblog 10, 2018-10-12 URL, waterfall and sparkle loop
- **T** · MDN contributors, 2026-10-30, timer query extension, availability and disjoint status
- **MD** · MDN contributors, 2026-10-31, WebGL best practices, memory, readback and back buffer
- **AND** · Android Developers, Frame Rate, stability scenarios 1 and 3
- **OFF** · Iain Cantlay, NVIDIA, GPU Gems 3 ch 23, off-screen rendering, edges and table 23-1, undated web edition
- **X** · Microsoft, 2026-12-07, Xbox 118, French edition, luminance, red and spatial patterns
