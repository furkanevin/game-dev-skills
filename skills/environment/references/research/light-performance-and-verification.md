# Performance and verification for an agent that cannot trust its eye

Evidence checked 2026-12-28. [O] is official or first-hand. [P] is another opened source. [J] marks original recommendations, derivations, pseudocode and triage thresholds without external URLs. Unless individually cited, every test below is [J]. Numerical flags request investigation. They do not prove artistic quality, accessibility or safety. Keep results separated by camera, device and quality tier. Never pass a missing measurement.

## Define a contract and a budget [J]

Before optimizing write one record per decision. Include verb, intended first and second reads, target IDs, legal hiding states, earliest reveal, last safe input, minimum display size, expected background, allowed visual exceptions, critical sound, player speed, reference image and baseline build. Example for a runway is identify the next illuminated gate before steering becomes irreversible. A high whole-image contrast score cannot prove that.

For target frequency F, ideal interval is 1000/F ms. At 30, 60, 90 and 120 Hz that gives 33.33, 16.67, 11.11 and 8.33 ms. Distinguish simulation, main thread submission, GPU completion and actual presented intervals. CPU and GPU can overlap. Adding times can overestimate wall time. A queue can preserve throughput while input latency grows. Measure both tracks and the final cadence. A frame just over budget can miss a whole refresh.

A proposed 60 Hz mobile experiment allocates 13 ms of GPU work with spare time for variation. Begin with 5 ms opaque geometry and lighting, 2 shadows, 2 alpha and atmosphere, 2 post, 1 UI and 1 remaining. CPU should separately fit with headroom. The numbers are test allocations. Reallocate after measurement. A turn-based card game may prefer a stable 30 Hz with crisp ranks. A rhythm game may prioritize higher refresh and consistent input over every reflection. Never halve simulation-dependent cue durations when changing render frequency.

## Published observations and their limits

[O] The Khronos [Subpasses](https://docs.vulkan.org/samples/latest/samples/performance/subpasses/README.html) sample compares separate rendering and merged phases on Mali-G76. It reports 614.7k versus 262.2k physical tiles per second and describes an approximate 55% reduction. [J] Direct division gives about 57.3%. Counters per second also depend on frame rate. Compare per frame under equivalent workloads. This is evidence for examining attachment traffic, not an expected speedup for a three.js game.

[O] [MSAA](https://docs.vulkan.org/samples/latest/samples/performance/msaa/README.html) reports about 3% bandwidth increase in its favourable on-tile 4× example and about 5 GB/s additional traffic for separate resolve in the illustrated Mali-G76 case. [J] Its printed intermediate byte units are inconsistent. At 2168 × 1080 × 4 bytes × 60/s the result is 561,945,600 bytes/s, approximately 562 MB/s decimal. Four samples give about 2.25 GB/s. Writing then rereading that attachment adds roughly 4.50 GB/s before other traffic. Treat the sample's rounded observation and this ideal arithmetic separately. Browser render passes may behave differently.

[O] [Apple](https://developer.apple.com/videos/play/tech-talks/604/) describes keeping intermediate work inside tile memory on A11 through Metal 2 tile shading. [Fog](https://dev.epicgames.com/documentation/en-us/unreal-engine/volumetric-fog-in-unreal-engine) gives examples of 1 ms on PS4 High and 3 ms on GTX 970 Epic with eightfold voxel count at Epic. [J] Both hardware and setting changed. This cannot isolate a scaling exponent. [O] [Remedy](https://www.remedygames.com/article/alan-wake-2-on-playstation-5-pro---behind-the-scenes) lists Alan Wake 2 PS5 Pro quality at 30 fps with 2176 × 1224 internal resolution and performance at 60 with 1536 × 864, both presenting 3840 × 2160. [J] These are maker mode specifications. They are not our frame-time traces. Record internal and displayed resolution separately.

## Measure the whole route [J]

Make two runs of the same deterministic replay. One collects timing without screenshots, readbacks, debug shading or developer overlays. The other collects evidence with exact simulation ticks. Save hardware, OS, browser, renderer and actual backend, pixel ratio, resolution, refresh, frame cap, power mode, battery state, ambient conditions, brightness, network state and build hash. Avoid storing private device identifiers. Use a clean launch for loading measurements. Warm representative shaders and effects for steady-state measurements. Include first use in a separate cold report.

Log CPU start, end of update, end of submission, presentation proxy, draws, instances, triangles, shadow views, light counts, target reallocations, uploads, render scale and active effects per frame. [O] [WebGLRenderer](https://threejs.org/docs/pages/WebGLRenderer.html) describes disabling renderer.info.autoReset for multi-pass accounting. [J] Reset once before the whole frame and sample after all views. Check whether instrumentation covers auxiliary views. An animation callback interval is a pacing proxy. It cannot establish photon arrival or exact GPU work.

[P] [Timer](https://developer.mozilla.org/en-US/docs/Web/API/EXT_disjoint_timer_query) distinguishes the WebGL 2 EXT_disjoint_timer_query_webgl2 variant. [J] If exposed, allocate a ring of query objects. Start a TIME_ELAPSED_EXT query before a chosen GPU region and end it after submission. Poll older queries in later frames for QUERY_RESULT_AVAILABLE. Reject outstanding measurements on GPU_DISJOINT_EXT. Read available nanoseconds divided by one million. Do not nest elapsed queries or stall waiting. Measure whole frames and individual passes on separate replays. Use supported timestamp tooling on other backends. If unavailable record unknown GPU time and compare end-to-end cadence with controlled toggles. A JavaScript stopwatch around render is not a GPU timer.

Use at least three repeated 60-second steady routes per setting as an initial sample. Alternate A/B then B/A. Report count, median, p95, p99, worst interval, missed intervals and longest consecutive miss run. Sort samples and use nearest-rank ceiling(p × n) with one-based indexing. Report p99 cautiously for small datasets. Mark pause, focus loss, resize, compilation and streaming. Keep player-visible stalls in a separate inclusive summary. Do not quietly discard inconvenient frames. Flag a regression when paired median cost rises over 10% and exceeds twice the typical baseline run-to-run change. Confirm on a fresh run. A flat 60 Hz cap can hide expensive changes. Inspect GPU times and thermal drift.

[O] [Thermal](https://developer.android.com/games/optimize/adpf/thermal?authuser=9) describes changing Android headroom, potential throttling and proactive workload reduction. [J] On the weakest supported phone run a 20–30 minute worst ordinary loop, longer if time has not stabilized. Compare first and final five minutes, sampled at the same route points. Record thermal data when supported. Browser access is not assumed. Keep brightness and charging state consistent. Stop at OS warnings and avoid forced heat. A slowdown can also be a memory leak. Compare resource counts and repeat after cooling. Test recovery after backgrounding and screen rotation. Require a sustained low tier before advertising the target.

## Find the limiting work [J]

Use a diagnostic build that changes one dimension per run. Save images with each timing delta. Confirm that the intended work actually changed using counts. Turning a light black may leave its loop and shadow rendering intact.

- Halve width and height while maintaining camera and drawing order. Pixel count becomes one quarter. A large GPU change implicates fill, texture traffic or screen passes. Little change can mean CPU submission, fixed shadow targets, vertex work, cap or synchronization. Also test a cheap opaque shader with identical geometry.
- Replace repeated opaque objects by instances under a common material. Keep visibility and triangle totals comparable. Improved CPU submission suggests draw overhead. For static objects merge within visibility cells. Merging a whole map defeats culling. Check shadow draws too. A tiny number of draws can still cover the screen many times.
- Separate opaque, alpha-tested and blended passes. Draw additive unit coverage into a float diagnostic target with depth writes disabled and relevant depth tests retained. Sum covered fragments divided by display pixels and graph the 95th percentile per-pixel layer count. Repeat with depth disabled to estimate geometric overlap. This is a proxy. Hardware rejection, shader discard and multisampling alter real work. Check smoke, foliage, glass and UI separately. Tighten particle quads and replace opaque interiors first.
- Count bytes per full pass. At 1920 × 1080 an RGBA16F read and write move nominally 33.18 MB per frame or 1.99 GB/s at 60 Hz without reuse. Blur taps, depth, mip chains and history add work. Compression, cache and on-chip reuse change physical traffic. On tilers minimize unnecessary attachment stores, reloads and mid-frame readbacks. Fuse compatible pointwise operations. A neighbourhood filter may require another pass. Profile before adding a depth prepass, which resubmits geometry.
- Disable shadow updates while retaining sampling. Then remove sampling in a second run. Distinguish caster submission from receiver filtering. Compare map size, coverage, cascade count and animated caster count. Repeat for point versus spot with equivalent framing. A six-view point shadow can dominate an otherwise small room. Cache only while lights, casters and coverage remain valid.
- Hold resolution fixed and remove lights in groups. Compare unshadowed counts with real overlap. Inspect shader variant warmup. Then isolate SSAO, reflections, depth blur, bloom, temporal resolve and colour transform. Switch off pairs if individual savings fail to predict combined savings. Removing one effect can eliminate a shared depth buffer or trigger a different pipeline.

### Trial tiers

Tier | Initial configuration | What must survive
---|---|---
Low | 0.7 linear render scale, one 512² critical caster or none, baked fill, simple fog, blobs, limited alpha, display-resolution UI | Same routes, hidden threats, card ranks and ball tracking
Middle | 0.85 scale, one fitted 1024² shadow, local probes, half-size bloom, selected contact | Stable hand and foot contact in motion
High | Native trial, 2048² or fitted cascades, selective planar or screen reflection, bounded volume | No new glare, ghosting or information advantage

[J] Scale refers to internal width and height relative to chosen presentation raster. Pixel art uses discrete integer scaling instead. Set a cap on device pixel ratio by measured workload. When overloaded for two seconds drop one reversible setting. Hold at least ten seconds before considering a rise with sustained spare capacity. Keep these delays independent of frame rate. Step down distant shadows, volume resolution, reflection refresh and particle coverage according to the measured bottleneck. Avoid reallocating targets every frame. Verify a forced downgrade during the most important action.

## Capture protocol for weak visual judgement [J]

Use a machine-readable manifest and identical filenames across variants. For each frame store seed, simulation time, camera world and projection matrices, near and far, viewport, exposure, light states, animation poses, weather, quality, transparent ordering, colour encoding and reference ID. Keep complete final PNG, scene-only PNG, linear float before tone, depth in metres, normalized world normals, object and material IDs, and optional motion vectors. Render IDs without blending, colour conversion, dithering or multisample mixing. Write a separate coverage mask for transparent subjects. Validate vertical orientation by a labelled top-left patch. Store per-frame hashes and capture failures.

Build cameras from navigation and play data. Include spawn facing forward and back, first sight, last safe decision, close interaction, overshoot, comeback, low and high stance, each seat or team spawn, edge of map, grazing floor, camera against wall, backlit face, highest on-screen effects and worst transparent stack. For open terrain add route intersections, elevation extrema and streaming boundaries. For 2D include extreme aspect crops, zoom levels and subpixel pan. Sample night, transition, overcast and power failure. Use pairwise coverage of camera, state and tier initially. Exhaustively cover critical combinations. Include stops, slow pans, rapid spins, sprint, cuts and return after loading.

Build a contact sheet with fixed rows by camera and columns for reference, before, after, greyscale, blurred, low tier and amplified difference. Lock crop and normalization. Provide full-size crops alongside thumbnails. Show both signed and absolute errors with a scale. Include frame number, target, exposure and version outside the image. Never replace captured pixels with a generated reconstruction. Randomize A/B for human review.

## Script 1. Values, clipping and local readability

[O] [Luma](https://www.w3.org/WAI/WCAG22/Understanding/relative-luminance.html) supplies the sRGB transfer and luminance weights. [J] Input is opaque final SDR sRGB with a verified profile. Composite alpha against the real background first. For each channel u = code/255, decode u/12.92 when u ≤ 0.04045, otherwise ((u+0.055)/1.055)^2.4. Compute Y = 0.2126R + 0.7152G + 0.0722B. Inverse encode Y for a greyscale preview. For linear buffers skip decoding and establish primaries. Never run this SDR conversion on PQ or unknown HDR screenshots.

1. Generate global and per-ID histograms. Bin output codes in 256 bins and positive linear values by quarter stops relative to 0.18. Count zero, negative, NaN and infinity separately. Record p1, p5, p50, p95 and p99. False-colour the pre-tone image with log2(max(Y,0.000001)/0.18) after declared exposure. Use distinct bins below −5, −5 to −2, −2 to +2, +2 to +4 and above +4 stops. Include a legend. Mark nonfinite samples magenta. These zones describe energy, not clipping.
2. Count any channel ≥254, all channels ≥254, all ≤2 and runs at exactly 0 or 255. Report by region and connected area. Flag more than 1% near-white or black on a detailed task surface initially. Saturated UI, ink, voids and bulb cores may intentionally qualify. Re-render at half and double exposure. Recovered structure suggests mapping range. A flat raw texture remains flat. Test with an inserted white square occupying 4% of the task mask, a red-only patch and a dark checker.
3. Compute subject mask from IDs. Compare an eroded interior to a 3–12 pixel outside ring at 720p, scaling by height. Exclude occluders using a separate target-only depth render. Keep visible background and report overlaps separately. Thin objects can vanish under erosion. Fall back to boundary normals and one-pixel pairs. At evenly spaced contour samples take small median patches inside and outside. Record signed difference, absolute difference, (higher Y + 0.05)/(lower Y + 0.05), polarity and fraction with ratio below 1.5. Flag if over one third of a critical contour fails or median falls below 2. These are gameplay triage numbers, not WCAG text requirements. Test identical-grey target, black-on-white target and alternating bright and dark surround. Global means miss the last case.
4. Blur linear Y with Gaussian sigma 1% then 3% of image height. Downsample to 160 pixels wide. Compare target-region contrast with largest unrelated bright and dark components. Small buttons can disappear while remaining legible at native size. Test them separately. Save hue-independent silhouettes, simulated colour-vision variants and unmodified game-size views. If a bright advertisement outranks the turn, mask it and retest actual route choices.

Measure projected visible area divided by unobstructed target area from a target-only pass. Track first frame where visibility and contrast remain above authored thresholds for the required response duration. Subtract this time from the last safe input. Negative margin is an actionable failure. A hidden enemy can be a success until the reveal event. Store visibility expectations by state.

## Script 2. Isolate contribution and find unknown faults [J]

Freeze time, jitter, auto gain, random seeds, particles and histories. Save two identical baseline renders to measure repeat noise. For each source group render all-on, all-minus-group, group-only and all-off. Include environment, baked layers, sky, practical mesh, AO, reflection, fog and post. In linear space compute signed deltas and total absolute influence per ID. Compare expected receivers and forbidden rooms. A lamp that changes only its sprite has missing spill if the plan requires a pool. A lamp changing distant walls through a sealed corridor suggests a leak. Deltas after tone mapping cannot be summed as physical energy.

For additive test paths compare full minus dark against the sum of each solo minus dark. Flag residual over 3% of local signal or five times repeat noise, whichever is larger, with a small absolute floor of 0.002 in normalized working values. Occlusion, temporal history, reflections, nonlinear post and changing exposure create valid interactions. If a difference persists split source groups in half, repeat with complementary halves and test pairs. Keep a map of the earliest pipeline stage where a difference appears. Inject a duplicate fill and a frozen practical reflection. A duplicate additive term can still sum perfectly. Detect it by contribution ledger and switching the supposed circuit off.

Run white clay around 0.8 linear diffuse and middle clay 0.18 with high roughness and zero metal. Preserve cutout and displacement logic. Include a chrome ball, a rough grey ball, a vertical post, a stepped wedge and a one-metre grid. Inspect environmental rotation, light direction, bounce and contact. If clay reads and final fails, restore base, normals, roughness, metallic, emissive and transparency independently. A perfect clay pass cannot prove readable material identity.

Render caster IDs, light-frustum bounds, normalized shadow depth, receiver-minus-stored depth, cascade IDs, visibility before and after filtering, and contact-only overlays. For leak search place paired test points behind closed partitions using known wall normals. Trace toward the isolated direct source through collision-independent render triangles, accounting for cutouts. For faces predicted occluded, compare direct-only response to a nearby unblocked facing witness. Investigate values above 5% away from penumbra. Translucency, bias, finite area sources and intentional portals are exceptions. Insert a missing ceiling face, excessive bias and a probe across a thin wall. Direct leak, detached edge and indirect contamination should fail different views.

For unexpected problems collect per-region vectors of luminance percentiles, edge density, visible area, hue family, clipping and temporal residual. Compare similar camera states and approved frames using robust median and median absolute deviation. Flag differences above four scaled deviations with a minimum practical tolerance. Group adjacent failures by object and time. Inspect the worst and one random unflagged frame from each group. Stable bad art can be statistically ordinary. Always retain absolute task tests.

## Script 3. Motion, bands and safety [J]

Use timestamps and a lossless or verified capture of actual presented output. Record normal and maximum rates, dynamic resolution, repeated frames, all quality tiers and worst combinations. For ordinary shimmer reproject previous world positions into the current camera using depth and transforms or reliable motion vectors. Reject disoccluded, out-of-frame and mismatched IDs. Start with a 1% depth consistency check. Compare absolute Y differences and p95 over static diffuse regions. Flag above 0.03 for three frames beyond repeat noise. Inspect fixed-camera and moving-camera variants with and without temporal history. Reflections and animated foliage may legitimately change. Inject an alternating shadow offset and a single bad LOD. Keep synthetic tests offline.

For banding select smooth sky or wall regions using normal and depth continuity. Along expected gradients inspect 8-bit code profiles. Flag sequences of at least four plateaux wider than eight pixels at 720p separated by one to three codes. Check multiple directions and a higher-precision pre-output capture. Illustration bands, JPEG blocks and flat geometry can mimic the pattern. Inject a quantized ramp and compare against a float ramp with final-stage dither. If the float buffer already shows plateaux, repair the input or intermediate precision. Late grain can conceal a fault without recovering information.

[O] [WCAG](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold) defines general and red flash thresholds for SC 2.3.1. [AAA](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes) gives the stricter frequency criterion. [Xbox](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/118) uses its own area, red and pattern guidance. [J] For early screening keep the screen fixed. Never motion-compensate away flashes the viewer sees. Work offline before human viewing.

- At every pixel accumulate monotonic changes between local extrema, including changes spread over several frames. Track both directions and pair opposing transitions without double-counting a shared transition. For general flash candidates require both excursions at least 0.10 relative luminance with darker states below 0.80. Also retain smaller repeated reversals for review. Track transitions involving saturated red R/(R+G+B) ≥0.8, with black handled separately. Flag any repeating saturated-red candidate for specialist analysis even if luma barely moves.
- Aggregate concurrent masks by timestamp and region. Count paired events in sliding one-second windows starting at every event, across repeated clips and frame boundaries. Also screen the union of alternating regions. Escalate over three flashes in any window, uncertain pairing, broad sustained variation, repeated stripes or red candidates. Store masks and timelines, not autoplay previews. Run the platform-specific analysis separately. A 20% whole-screen rule cannot substitute for WCAG visual angle. Given viewing distance d, a 10-degree field spans roughly 2d tan(5 degrees) on a flat screen. Convert with physical pixel pitch and scan overlapping apertures for triage only.
- Unit-test using synthetic numeric arrays with steady grey, a slow ramp, four opposite-change pairs crossing a whole-second boundary, equal-luma red changes and alternating adjacent regions. Verify missed frames invalidate a safety pass. No script here certifies safety. Remove suspect sequences or submit to qualified evaluation under the applicable standard. Keep reduced effects available from startup.

## Reference, display and reviewer [J]

Segment the authorized reference and candidate by semantic region, for example face, hands, exit, sky, floor, distant clutter. Record crop and camera differences. Compare relative area, luminance p10/50/90, edge-strength percentiles, fraction of warm versus cool midtones under one declared white point, and silhouette contrast. Use aligned pixel errors only for matching geometry. Compare orderings for different games. A reference may require attention on a villain while this level requires an exit. Reject a closer histogram if it harms the decision. Test by shuffling two equal-area regions while keeping the histogram identical.

[O] [HDR](https://learn.microsoft.com/windows/win32/direct3darticles/high-dynamic-range) distinguishes Windows advanced-colour reference levels and SDR white matching. [J] Preserve HDR metadata, primaries, transfer function and paper-white settings. A tone-mapped SDR screenshot cannot verify HDR clipping. Compare real HDR and SDR devices independently with dark steps, bright detail, UI and transitions. Inspect cheap LCD at an angle, OLED near black, a dim phone in a bright environment and a poorly adjusted monitor. Record visible steps from a 0–32 neutral code strip and 224–255 highlights. Simulate lifted blacks by adding 0.04 linear veiling light and simulate crush by mapping codes below 12 to black, only as stress tests. Actual glare, adaptation, automatic brightness and panel behaviour need hardware. Provide calibration using meaningful game symbols. Never force a player to maximize brightness.

After safety review show randomized clips at the actual game size without design notes. Ask what moved first, where they would go, what could be touched, who was dangerous, which hand held the item and when they noticed the change. Record first input, error, response time, confidence and explanation. Include unfamiliar players and relevant accessibility experience. Compare both spawn directions. A small panel finds failures. It does not establish population-wide success.

Archive a decision table of passed, failed and unmeasured requirements with evidence paths, responsible cause, repair and next regression trigger. Include the worst frame, ordinary frame and low tier. Re-run every deliberately broken control after script changes. Never present a proposed threshold as measured success.

## Top 15 rules

[J]

Rule and reason | Exception | Check
---|---|---
Budget milliseconds for pacing | Offline rendering | Frame interval distribution
Separate capture from timing for valid costs | Measuring capture | Paired replay
Record backend to reproduce results | Deterministic offline math | Run manifest
Test hot hardware for sustained play | Short cold launch measured separately | Last five minutes
Change one cost to isolate limits | Suspected interaction | Paired toggles
Count auxiliary views for real work | Isolated pass study | Reset once per frame
Use IDs to locate failures | Transparent target needs coverage | Labelled fixture
Linearize luminance for meaningful ratios | Already linear data | Grey patch
Measure edges for recognition | Deliberate concealment | Ring samples
Track deadline for play | No timed decision | First safe cue
Freeze gain for light attribution | Testing adaptation | Duplicate baseline
Reproject for shimmer | Never for flash screening | Static wall pan
Test actual displays for crush | Synthetic triage | Visible steps
Seed faults to verify detectors | No exception for automated gates | Broken fixtures
Report missing evidence for honesty | Irrelevant requirement explicitly excluded | Audit manifest

## Numbers table

Value | Unit | Condition | Evidence
---|---|---|---
16.67 / 33.33 | ms | 60 / 30 Hz ideal | [J] arithmetic
614.7k / 262.2k | physical tiles/s | Mali-G76 sample | [O] [Subpasses](https://docs.vulkan.org/samples/latest/samples/performance/subpasses/README.html)
About 5 | GB/s additional | separate MSAA resolve example | [O] [MSAA](https://docs.vulkan.org/samples/latest/samples/performance/msaa/README.html)
1 / 3 | ms | PS4 High / GTX 970 Epic fog | [O] [Fog](https://dev.epicgames.com/documentation/en-us/unreal-engine/volumetric-fog-in-unreal-engine)
0.04045 | sRGB normalized | transfer breakpoint | [O] [Luma](https://www.w3.org/WAI/WCAG22/Understanding/relative-luminance.html)
20–30 | minutes | initial thermal trial | [J]
1.5 | local ratio | contour triage only | [J]
0.03 | relative Y | static residual trial | [J]

## Faults by appearance

[J]

What you see | Possible causes | Test that separates them | Fix
---|---|---|---
Smooth then choppy | Throttle or leak | Cool replay and allocation trend | Reduce sustained load or release resources
Hitch at first fire | Compile or texture upload | Log warm pass and upload | Prewarm or stream
Slow smoke scene | Fill or simulation | Reduce pixel size then freeze particles | Tighten quads or batch updates
Dark target despite bright image | Surround or exposure | Local ring and gain lock | Quiet background or constrain meter
White plate loses detail | Clipping or flat input | Lower exposure | Compress highlights or fix art
Crawling bars | Coverage or history | Freeze camera then disable history | Broaden bars or stabilize sample grid
Bright sealed wall | Map, geometry or probe | Direct-only ray comparison | Tighten fit, close wall or split grid
Bands on phone only | Panel or path | Compare captured pixels elsewhere | Increase precision or tune fallback
Exit missed in motion | Late reveal or occlusion | Target-only area timeline | Move cue upstream or relocate blocker

## Unknown or disputed

[J] The [desktop lab](light-tools-tests.md) added GPU timer queries and frame tests. No local phone, calibrated display, reviewer session or platform certification was obtained. Published Vulkan and Metal behaviour cannot guarantee browser pass merging. Independent frame-time measurements of these recipes, HDR flash analysis and device-specific black levels remain not verified. Heuristic detectors need validation on the actual game and false-positive review.

## Sources

- Subpasses <https://docs.vulkan.org/samples/latest/samples/performance/subpasses/README.html>
- MSAA <https://docs.vulkan.org/samples/latest/samples/performance/msaa/README.html>
- Apple <https://developer.apple.com/videos/play/tech-talks/604/>
- Fog <https://dev.epicgames.com/documentation/en-us/unreal-engine/volumetric-fog-in-unreal-engine>
- Remedy <https://www.remedygames.com/article/alan-wake-2-on-playstation-5-pro---behind-the-scenes>
- WebGLRenderer <https://threejs.org/docs/pages/WebGLRenderer.html>
- Timer <https://developer.mozilla.org/en-US/docs/Web/API/EXT_disjoint_timer_query>
- Thermal <https://developer.android.com/games/optimize/adpf/thermal?authuser=9>
- Luma <https://www.w3.org/WAI/WCAG22/Understanding/relative-luminance.html>
- WCAG <https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold>
- AAA <https://www.w3.org/WAI/WCAG22/Understanding/three-flashes>
- Xbox <https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/118>
- HDR <https://learn.microsoft.com/windows/win32/direct3darticles/high-dynamic-range>
