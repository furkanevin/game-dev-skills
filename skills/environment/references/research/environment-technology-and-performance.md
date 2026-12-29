# Environment runtime engineering and evidence-based budgets

Checked 2026-12-28. [O] marks opened official documentation or a named vendor’s own measurements. [J] covers all unmarked design recommendations, algorithms, estimates and tests. Examples target [O] [three.js r188](https://github.com/mrdoob/three.js/releases/tag/r188), the revision returned by the release page during research, with ES modules and WebGLRenderer. Live documentation can change. Pin core, addons, workers and decoder files together. Code below is designed for an existing application. It has not been run against the library or a GPU.

## Buy a frame with measured work [J]

Choose a device matrix before geometry budgets. Include the oldest actual supported phone, an integrated laptop and the intended desktop. Record model, SoC if known, OS and build, browser version, backend, refresh rate, CSS viewport, drawing buffer dimensions, device pixel ratio, quality, battery mode, plugged state, temperature if available, level seed and build. A desktop emulation viewport tests layout. It cannot establish phone thermal or memory behaviour.

At 60 Hz one interval is 16.67 ms. At 30 fps it is 33.33 ms. Measure frame presentation intervals and CPU and GPU work separately. CPU and GPU can overlap. Adding their complete durations can double count. A 16 ms animation callback interval may include waiting. For an initial 60 Hz experiment reserve 20% headroom and target about 13.3 ms of work on the limiting track. For 30 fps try 26.7 ms. Reject a build with repeatable severe stalls even when its mean looks good. Set the actual gate from the product.

1. Replay a 60 s route through a dense view, a rapid turn, a foliage close-up, a reflective view, a doorway, a streaming boundary and a combat or crowd peak. Keep simulation seeds and camera timestamps fixed. Do one cold load, three warm runs and a 15 minute sustained loop. Record the final minute separately.
2. Collect median, p95, p99 and maximum frame intervals, missed presentation slots, CPU update and submit time, GPU pass timings where available, texture and geometry counts, loaded cells, calls and triangles. Sort samples, use index ceil(p × n) − 1 for each percentile. Keep frame IDs and corresponding images. Avoid synchronous readback during timing. Capture pictures on a matching replay.
3. Make a baseline with characters, UI and game simulation but cheap environment proxies. Restore terrain, structures, vegetation, water, shadows and effects one at a time. Measure the resulting change on the limiting track. Recheck full build minus each suspect because costs interact. A depth-writing building can save more fragments than it costs.
4. Reduce drawing buffer width and height to 70% while keeping camera and content. About 49% of the pixels remain. A large improvement implicates pixel work or memory traffic. Little change suggests submission, simulation, geometry, synchronization or a frame cap. Try a cheap opaque material override, then fewer draws with similar triangle count, then half the triangles at similar draws. Check for changed visibility in every comparison.
5. With passing quality, sweep cell sizes, visible clumps, shadow distance and resolution until the first missed target. Back off one tested step. Save a budget as a combination of conditions and observations. A phone model, target scene and buffer dimensions belong beside any draw or triangle limit.

### Published evidence and its limits

[O] [Android developer case study on NEW STATE Mobile](https://developer.android.com/stories/games/new-state-mobile) reports 22% lower GPU usage, attributing 19% and 3% to depth and shadow work respectively. Vegetation overdraw mattered at battle distances. The prepass targeted LOD0 with large coverage. [J] Test a selective depth pass only when expensive visible fragments overlap enough to repay duplicate geometry and mask reads. GPU usage is not frame rate. Device model for this comparison not verified.

[O] [Unity and Arm profiling example](https://unity.com/blog/games/tackling-profiling-for-mobile-games-with-unity-and-arm) reports an action RPG moving from 17 to 28.9 average fps after combined work. [J] That still falls below 30 on average. The result cannot isolate one shader choice. [O] [Unity’s Grand Cross case](https://unity.com/resources/netmarble-grand-cross-mobile-performance-case-study) gives Galaxy Note 10+ CPU frame time of 32.98 to 24.40 ms, with the start-of-cutscene freeze reported separately at 108.37 to 1.17 ms. [J] A 60 fps headline or target cannot make 24.40 ms fit a 16.67 ms serial CPU interval. Workload, measurement scope and device matter. None of these is a measured three.js browser limit.

### Whole-frame sampling

[O] [WebGLRenderer](https://threejs.org/docs/pages/WebGLRenderer.html) documents manual statistics reset across render calls. [O] The [r188 statistics source](https://github.com/mrdoob/three.js/blob/r188/src/renderers/webgl/WebGLInfo.js) exposes the counters used below. [J] Wrap all passes once. Include shadow and post work submitted through that renderer. Read the counts before another frame resets them. The CPU number below times submission including any waits, not completed GPU execution.

```js
// three.js r188, one renderer, synchronous drawAll callback
export function makeSampler(renderer) {
  const info = renderer.info;
  info.autoReset = false;
  return function sample(drawAll) {
    info.reset();
    const t = performance.now();
    drawAll();
    const submitMs = performance.now() - t;
    const { calls, triangles } = info.render;
    const { geometries, textures } = info.memory;
    return { submitMs, calls, triangles, geometries, textures };
  };
}
```

[J] For frame intervals separately record consecutive requestAnimationFrame timestamps. Exclude hidden-tab runs and log interruptions. Validate counters with one known cube before a complex route. The counts are not bytes. A shader compilation stall can leave triangle counts unchanged.

## Keep the asset contract small

[O] [glTF 2.0 specification](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html) specifies right-handed coordinates, +Y up, asset front +Z and linear distances in metres after world transforms. [J] A camera looking down local −Z and an asset facing +Z can coexist. Export a 1 m cube, labelled asymmetric arrow, hinged door, normal-map test patch, cutout leaf and emissive swatch. Transform landmarks into world coordinates on both sides. Test units by distance, orientation by signed basis and pivots by a 90° swing. Avoid a second manual axis conversion after the importer has already done one.

Use stable IDs such as zone03_gate02_leaf, with roles render, collider, socket, navigation and trigger recorded explicitly in the manifest. Keep collision and spawn metadata independently if the importer loses custom fields. Preserve source transforms for animated pivots. Apply modelling scale before bevel or bake. Reject accidental negative determinants on text and instanced transforms. Compare triangles after triangulation, vertex splits across seams, UV sets, normals, tangent sign, alpha mode, sidedness and material slot counts.

[O] [Texture documentation](https://threejs.org/docs/pages/Texture.html) specifies colour-space annotation for colour maps. [J] Treat base colour and emissive colour as colour, and roughness, normal, metallic and occlusion inputs as data. Preserve loader decisions for conforming glTF. Verify replacement textures separately. Inspect roughness in green and metalness in blue of a standard metallic-roughness texture, with occlusion using red when packed compatibly. Procedural graphs, arbitrary constraints, physics, navigation, compositor and final display transform need independent validation. Compare an unlit patch first, then neutral material, environment response, tone mapping and final screen. Coordinate with lighting on exposure and baked shadow ownership.

### Compression and loading

[O] [GLTFLoader](https://threejs.org/docs/pages/GLTFLoader.html) supplies hooks for Draco, meshopt and KTX2. [O] [KTX2Loader](https://threejs.org/docs/pages/KTX2Loader.html) detects renderer support. [O] [DRACOLoader](https://threejs.org/docs/pages/DRACOLoader.html) documents decoder configuration before decoding. [J] Select only the decoders required by the asset manifest. The following factory assumes same-revision files hosted under the indicated local URLs and an initialized WebGL renderer.

```js
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { KTX2Loader } from 'three/addons/loaders/KTX2Loader.js';
import { DRACOLoader } from 'three/addons/loaders/DRACOLoader.js';
import { MeshoptDecoder } from 'three/addons/libs/meshopt_decoder.module.js';

export function makeAssetLoader(renderer) {
  const basis = new KTX2Loader()
    .setTranscoderPath('/decoders/basis/').detectSupport(renderer);
  const draco = new DRACOLoader().setDecoderPath('/decoders/draco/');
  const loader = new GLTFLoader()
    .setKTX2Loader(basis)
    .setDRACOLoader(draco)
    .setMeshoptDecoder(MeshoptDecoder);
  return {
    load: url => loader.loadAsync(url),
    dispose() { basis.dispose(); draco.dispose(); }
  };
}
```

[J] Keep workers alive across loads and dispose after the final pending request. Handle rejected promises with a visible fallback and log the URL, extension, HTTP status where available and decoder stage. Test each decoder with a known asset offline from local hosting. Missing worker or WASM paths can look like a blank map.

[O] [EXT_meshopt_compression](https://github.com/KhronosGroup/glTF/blob/main/extensions/2.0/Vendor/EXT_meshopt_compression/README.md) works per buffer view, including animation and instance data. [KHR_draco_mesh_compression](https://github.com/KhronosGroup/glTF/blob/main/extensions/2.0/Khronos/KHR_draco_mesh_compression/README.md) warns of potential changes in vertex count and order. [KHR_texture_basisu](https://github.com/KhronosGroup/glTF/blob/main/extensions/2.0/Khronos/KHR_texture_basisu/README.md) covers ETC1S with BasisLZ and UASTC with optional Zstandard compression. [J] Never key persistent gameplay attachments by a raw vertex index across a compression change. Use authored sockets. Try ETC1S for broad colour and compare UASTC on gradient-sensitive normal maps. Verify actual target results before adopting either.

[J] Compare uncompressed, meshopt and Draco variants at equivalent visual tolerance. Record transferred bytes, decode time, peak live buffers, upload and first visible frame. Geometry compression can cut transfer while leaving a large decoded vertex buffer. Quantization can separate adjacent chunks if bounds differ. Compare seam vertices after decode. KTX2 is a container. Check actual GPU format after transcoding, including an uncompressed fallback. Compare compressed normals under grazing light and cutout coverage in every mip. Do not choose by download size alone.

## Memory accounting [J]

RGBA8 costs width × height × 4 bytes per layer at level zero. A full square power-of-two mip chain adds approximately one third because areas sum as 1 + 1/4 + 1/16 and so on. A 2048² map is 16 MiB base or 21.33 MiB with mips. Three such maps approach 64 MiB. A 4096² map with mips is about 85.33 MiB. Six equal cube faces multiply by six. A 4 bits/pixel resident format at 2048² is about 2.67 MiB with mips before minimum block rounding. Compute each level as ceil(width/blockWidth) × ceil(height/blockHeight) × bytesPerBlock for the real format.

At 1920 × 1080 one RGBA16F target uses about 15.82 MiB without mipmaps. A second ping-pong target doubles it. Add depth, multisample storage, resolve buffers, shadow maps and transient copies. CSS 960 × 540 at pixel ratio 2 produces that full buffer. Record decoded image memory and source buffers separately. A level that fits at rest can fail while two adjacent cells decode.

For a simple mesh sum each unique allocated typed-array buffer once. Example 100,000 vertices with float32 position, normal and UV take 3.2 MB decimal. Add 300,000 uint32 indices for 1.2 MB, plus tangents, skinning or second UV if present. A float32 instance matrix adds 64 bytes before colour and custom data. Build a resource registry with owner counts. Release geometry, material, textures and render targets when their final owner leaves. Detaching an object alone is insufficient as a lifecycle strategy. Repeat an out-and-back loop five times. Stable caches can plateau. Growth by one identical set per lap indicates retained resources.

## Submission and visibility

[O] [InstancedMesh](https://threejs.org/docs/pages/InstancedMesh.html) requires marking the matrix buffer after edits. [O] [BatchedMesh](https://threejs.org/docs/pages/BatchedMesh.html) supports unique geometry registration, instances and per-object frustum culling. [J] Use instancing for repeated identical geometry and material. Use batching for compatible different meshes sharing material state. Use a static merge for objects always seen together and never edited separately. Keep isolated mechanisms independent.

```js
import { InstancedMesh, BatchedMesh } from 'three';

// Local matrices relative to the cell. Nonempty inputs.
export function makeTrees(geometry, material, matrices) {
  const trees = new InstancedMesh(geometry, material, matrices.length);
  matrices.forEach((m, i) => trees.setMatrixAt(i, m));
  trees.instanceMatrix.needsUpdate = true;
  trees.computeBoundingBox();
  trees.computeBoundingSphere();
  return trees;
}

// Indexed geometries with identical attribute layouts.
// Each placement has { kind: integer geometry slot, matrix: Matrix4 }.
export function makeProps(geometries, material, placements) {
  const vertices = geometries.reduce((n, g) => n + g.attributes.position.count, 0);
  const indices = geometries.reduce((n, g) => n + g.index.count, 0);
  const batch = new BatchedMesh(placements.length, vertices, indices, material);
  const ids = geometries.map(g => batch.addGeometry(g));
  for (const { kind, matrix } of placements) {
    const id = batch.addInstance(ids[kind]);
    batch.setMatrixAt(id, matrix);
  }
  batch.computeBoundingSphere();
  return batch;
}
```

[J] Attach the result to the cell exactly once. Keep slots mapped to logical IDs. After motion recompute conservative bounds and inflate by maximum shader displacement. A forest disappearing when a trunk leaves frame suggests wrong bounds. Temporarily disable culling as a diagnostic. A single world-sized instance group keeps distant trees submitted when any part is visible. Test 16, 32 and 64 m cells with the same route. Smaller cells increase submission and bookkeeping. Larger ones retain invisible work. Measure on actual backend. Batch count does not promise a specific hardware draw count.

[O] [Three.js merge example](https://threejs.org/manual/pages/optimize-lots-of-objects.html) uses mergeGeometries. [J] Clone inputs, update world matrices and apply inverse(cellWorld) × objectWorld to each clone. Align indexed state and attribute names, types and item sizes. Correct mirrored winding or exclude those objects. Merge with groups disabled for one material, verify non-null output, compute bounds and remove source renderers. Material groups may reintroduce draws. Check for doubled surfaces and destroyed animation pivots.

### LOD, impostors and occlusion

[O] [LOD](https://threejs.org/docs/pages/LOD.html) defines hysteresis as a distance fraction. [J] Derive switching distance from acceptable projected error. With a 0.05 m maximum silhouette deviation and 1080 px at 60° vertical, about 47 m gives one pixel on a frontal surface. Verify actual outline, material response and shadow. Try 0.1 hysteresis and oscillate through the boundary. Crossfades can draw both levels. Lock a simpler caster if shadow popping persists. A tree impostor can use eight azimuths with matched pivot and crown coverage. Check a high camera. Add an elevation row or keep a coarse canopy if the top vanishes.

[O] [Frustum](https://threejs.org/docs/pages/Frustum.html) exposes box intersection. [J] Frustum inclusion says a box may be in view. For room occlusion build convex rooms with open polygon portals. Start with the camera room, clip each visible portal against current planes, form a tighter cone through surviving edges and recurse. Track visited room and covered view region. Revisiting through a second window matters. On boundaries include both rooms. Closed opaque leaves block portals. Glass, mirrors, indirect views, shadows and sound need separate visibility decisions. Compare object-ID buffers with all rooms rendered. A missing visible pixel is a conservative-culling failure unless explained by numerical edge ties.

For open terrain use ridges, bends and district proxies. Test occlusion only for expensive groups. Avoid synchronous GPU query reads. If delayed information is uncertain after a camera cut, render conservatively. Small objects behind thin fences rarely repay complex occlusion. Separate visibility from simulation. A hidden train still advances on schedule.

### Streaming, navigation and camera [J]

Prefetch distance needs maximum approach speed × measured p95 time from request to usable cell, plus turning or braking margin. At 20 m/s and 1.5 s latency start above 30 m. Test a teleport separately. Track requested, decoded, uploaded, collision-ready, active and retiring states. Tag requests by generation. Discard stale completions without reviving old cells. Keep a coarse fallback and safe collision until replacements are ready. Limit upload work per frame by measurement. Retain an outer unload ring to avoid repeated churn on boundaries. Rehearse slow network, offline cache miss and rapid reversal.

Use primitive or convex collision for moving props and simplified static surfaces for architecture. Preserve actual openings. Bake navigation using the largest relevant radius, step, slope and headroom per agent class. Erode walkable boundaries by radius once. Test doorway, low beam, stair and a closing gate with real controllers. Explicit links handle ladders, jumps and lifts. Validate both link endpoints after streaming.

Sweep a sphere or capsule from the desired camera anchor to the desired eye, including side offsets and near-plane extent. For near distance n the near-plane half diagonal is n × tan(verticalFov/2) × sqrt(1 + aspect²). A sphere centred at the eye enclosing those corners needs sqrt(n² + diagonal²). Shorten rapidly on obstruction and restore more slowly. Check thin walls and high angular speed with continuous sweeps. If the actor blocks the goal, try shoulder change, local cutaway or camera relocation. Preserve a visible wall edge and do not disclose a secret room through a universal transparency effect.

## Depth and expensive surfaces [J]

Push the near plane outward as far as the hands allow and pull the far plane to useful range. Try 0.1–500 m for a human outdoor test and compare 0.02 m near. Standard fixed-point perspective depth loses separation far away. Coplanar duplicates still fight at any ratio. Remove duplicates before changing depth mode. [O] [WebGLRenderer options](https://threejs.org/docs/pages/WebGLRenderer.html) document reversedDepthBuffer requiring EXT_clip_control. [J] Check actual capability and test custom depth reconstruction and post effects. Rebase large worlds around the camera with shared offsets for physics, particles, shadows, previous matrices and audio. At 100,000 m a float32 coordinate spacing is about 7.8 mm. Rebasing addresses coordinate jitter, a different fault from depth competition.

[O] [Material docs](https://threejs.org/docs/pages/Material.html) describe alpha test, stochastic alpha hash and MSAA-dependent alpha-to-coverage. [J] Start binary leaves at alphaTest 0.5 with opaque depth writing. Inspect each mip for disappearing mass. Preserve coverage or revise cutouts. Blended glass needs sorting and often disabled depth writes. Hashing trades order problems for noise. Test moving branches against sky. Trim card rectangles, reduce overlapping layers and shade fewer distant fibres before blaming vertex count.

Use a vertex root weight w and phase dot(worldRoot, direction) × spatialFrequency − time × speedParameter. Apply amplitude × w² × sin(phase) along wind. Share deformation and alpha cutoff with depth, directional shadow and point-light distance passes. Pad bounds. A stationary shadow under a swaying crown exposes mismatch. Compare shadow casters by distance tier. Keep nearby trunk and canopy, replace far leaves with a cheap proxy or baked mass. Coordinate with lighting on bias and contact.

For water compare opaque colour plus moving normals, depth-aware shoreline, then reduced-resolution planar reflection only for important flat views. A half-width half-height reflection has one quarter the target pixels but can still resubmit the world. Cull irrelevant layers, exclude the water itself and test glancing angles. Screen-space reflection lacks offscreen sources. Use an environment fallback and inspect disocclusion during a fast turn.

## Engine translations

[O] [Unity 6.0 LOD Group](https://docs.unity3d.com/6000.0/Documentation/Manual/class-LODGroup.html) uses relative screen height. [O] [Unreal Engine World Partition](https://dev.epicgames.com/documentation/en-us/unreal-engine/world-partition-in-unreal-engine) documents streamed cells and sources. [O] [Godot 4.5 visibility ranges](https://docs.godotengine.org/en/4.5/tutorials/3d/visibility_ranges.html) describe distance-based hierarchy and transitions. [J] Transfer the measured projected error, grouping and travel time. Convert them into local controls. Copying distance numbers between different metrics produces unstable results.

## Top 15 rules

[J] Use these as review decisions.

Rule | Reason | Exception | Check
---|---|---|---
Pin revision | Avoids decoder drift | Isolated conversion | Load fixtures
Profile hardware | Heat changes budget | Layout only | Sustained replay
Log tails | Stalls hide in means | Offline still | p99 clip
Vary resolution | Isolates pixel cost | CPU cap | Compare timings
Count all passes | Extra views cost | Single pass | Manual reset
Audit transforms | Avoids double conversion | Intentional scale | Arrow fixture
Calculate residency | File sizes mislead | Server storage | Sum formats
Test decode | Startup matters | Predecoded data | Cold run
Group locally | Retains culling | Tiny room | Sweep cells
Protect bounds | Wind extends mesh | Static | Disable culling
Switch by error | Preserves profile | Intentional pop | Orbit threshold
Cull conservatively | Prevents holes | Designed cut | ID comparison
Stream ahead | Protects collision | Locked room | Reverse fast
Sweep camera | Ray misses corners | Fixed view | Scrape jamb
Match casters | Grounds motion | Stylized shadow | Freeze gust

## Numbers table

Value | Unit | Condition | Evidence
---|---|---|---
16.67 / 33.33 | ms | 60 / 30 fps intervals | [J]
32.98 → 24.40 | ms CPU | Galaxy Note 10+ case | [O] [Unity](https://unity.com/resources/netmarble-grand-cross-mobile-performance-case-study)
22 | % GPU usage reduction | named mobile case | [O] [Android](https://developer.android.com/stories/games/new-state-mobile)
21.33 | MiB | 2048² RGBA8 mip chain | [J]
0.1 | fraction | LOD hysteresis trial | [J]
30 | m | 20 m/s × 1.5 s before margin | [J]

## Faults by appearance

[J] What you see | Possible causes | Test that separates them | Fix
---|---|---|---
Blank cell | Decode or visibility | Log readiness and force visible | Repair path or bounds
Leaf shimmer | Mip or shadow | Disable shadows | Preserve coverage or stabilize caster
Missing room | Portal or streaming | Load all then disable portal | Prefetch or widen cone
Sparkling road | Depth or duplicates | Hide one layer | Remove duplicate or separate
Stuttering turn | Upload or CPU traversal | Replay warm | Stage uploads or regroup
Foggy colour | Encoding or post | Render unlit | Correct tags or final transform
Heap climb | Cache or leak | Repeat five laps | Bound cache or release owners

## Unknown or disputed

[J] No local three.js package, device lab, runtime decoder checks or measured browser phone budgets. Published native results cannot supply absolute browser caps. Renderer statistics and proposed estimates require validation with the pinned build.

## Sources

[O] [Release](https://github.com/mrdoob/three.js/releases/tag/r188), [specification](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html), [renderer](https://threejs.org/docs/pages/WebGLRenderer.html), [instances](https://threejs.org/docs/pages/InstancedMesh.html), [batching](https://threejs.org/docs/pages/BatchedMesh.html), [LOD](https://threejs.org/docs/pages/LOD.html), [loader](https://threejs.org/docs/pages/GLTFLoader.html). Measurement and engine links appear with their conditions.
