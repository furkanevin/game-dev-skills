# Rendering light in three.js and translating the result

Checked 2026-12-28. [O] means official page or engine source opened. [J] is original synthesis, code and proposed tests without an external URL. All instructions and example numbers within a [J] section inherit that mark unless linked otherwise. Scope is SDR sRGB, metres, a conventional depth buffer and opaque standard materials unless specified. Check the package lock and log THREE.REVISION, actual backend, target formats, pixel dimensions and quality flags with each capture.

## Version gate

[O] [Release](https://github.com/mrdoob/three.js/releases) marks r188 latest in the opened release list. [Changes](https://github.com/mrdoob/three.js/wiki/Migration-Guide) already contains a 188 to 189 section. That section alone does not establish a release. Pin core and addons together at [0.188.0](https://raw.githubusercontent.com/mrdoob/three.js/r188/package.json) for these examples. [O] The following migration facts come from [Changes](https://github.com/mrdoob/three.js/wiki/Migration-Guide).

- Ambient and hemisphere fill now contributes specular response to standard and physical materials. Environment irradiance handling changed. Recheck rough surfaces, grazing light and metals.
- Multi-bounce AO weakens darkening on bright or metallic surfaces. Keep aoMapIntensity within 0–1. Old screenshots can differ without an asset change.
- LightProbe no longer contributes. Use environment lighting or bounded grids. An old helper or generator is no proof of lighting.
- Old WebGL SSAOPass, GTAOPass, SAOPass, SSRPass, TAARenderPass, GammaCorrectionShader and several supporting shaders were removed. The WebGPU SSR integration uses builtinIndirectSpecularContext(). Old snippets can fail at import. The old progressive lightmap addon also changed.
- Use PCFShadowMap instead of PCFSoftShadowMap. Prior WebGPU bias workarounds may be too strong.

[J] Upgrade the neutral fixture first. Capture the same roughness ladder, AO staircase and probe boundary with no grade. Compare diffuse and specular separately before retuning. A universal brightness multiplier hides changes that reverse with viewing angle.

## Minimal independent entry points [J]

Both entries ran in headless Chrome against the local r188 package. WebGL used preserveDrawingBuffer for capture. WebGPU reported WebGPUBackend. See [runtime evidence](light-tools-tests.md). Use an ES module bundler resolving the package and its addons. Choose one header, append the shared body, then the matching ending in the same module. Use a plain document with a body. Canvas size is intentionally fixed for comparable frames. For a real resize update renderer, projection, post targets and pixel-based effects together.

[O] [WebGLRenderer](https://threejs.org/docs/pages/WebGLRenderer.html) documents the classic path. [OutputPass](https://threejs.org/docs/pages/OutputPass.html) handles the end transform. [GPU](https://threejs.org/manual/pages/webgpurenderer.html) and [WebGPURenderer](https://threejs.org/docs/pages/WebGPURenderer.html) describe the separate build, asynchronous startup and WebGL 2 fallback. [RenderPipeline](https://threejs.org/docs/pages/RenderPipeline.html) and [BloomNode](https://threejs.org/docs/pages/BloomNode.html) show the TSL graph. [J] Test the fallback independently. A WebGPU renderer using WebGL is still using the node pipeline.

[O] The [r188 composer source](https://raw.githubusercontent.com/mrdoob/three.js/r188/examples/jsm/postprocessing/EffectComposer.js) creates a half-float target when none is provided. [J] Confirm the browser can render to the target and inspect framebuffer errors before blaming a black result on lights. Use a direct draw as the first isolation test. A lower-range fallback needs its own highlight test.

WebGL header

~~~js
import * as THREE from 'three';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
const renderer = new THREE.WebGLRenderer();
~~~

WebGPU header

~~~js
import * as THREE from 'three/webgpu';
import { pass } from 'three/tsl';
import { bloom } from 'three/addons/tsl/display/BloomNode.js';
const renderer = new THREE.WebGPURenderer();
await renderer.init();
~~~

Shared scene

~~~js
renderer.setSize(800, 450);
renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.toneMapping = THREE.NeutralToneMapping;
renderer.toneMappingExposure = 1;
renderer.shadowMap.enabled = true;
renderer.shadowMap.type = THREE.PCFShadowMap;
document.body.appendChild(renderer.domElement);
const scene = new THREE.Scene();
scene.background = new THREE.Color(0x273442);
const camera = new THREE.PerspectiveCamera(45, 800 / 450, 0.1, 40);
camera.position.set(3, 2.4, 5);
camera.lookAt(0, 0.6, 0);
const key = new THREE.DirectionalLight(0xffedd6, 3);
key.position.set(3, 5, 2);
key.castShadow = true;
key.shadow.mapSize.set(1024, 1024);
Object.assign(key.shadow.camera, {
  left: -4, right: 4, bottom: -4, top: 4, near: 0.2, far: 14
});
key.shadow.camera.updateProjectionMatrix();
scene.add(key, key.target, new THREE.HemisphereLight(0xdceaff, 0x796959, 0.55));
const mat = new THREE.MeshStandardMaterial({color: 0x999999, roughness: 0.7});
const box = new THREE.Mesh(new THREE.BoxGeometry(1, 1, 1), mat);
box.position.y = 0.5;
box.castShadow = box.receiveShadow = true;
const ground = new THREE.Mesh(new THREE.PlaneGeometry(5, 5), mat);
ground.rotation.x = -Math.PI / 2;
ground.receiveShadow = true;
scene.add(box, ground);
~~~

WebGL ending

~~~js
const composer = new EffectComposer(renderer);
composer.addPass(new RenderPass(scene, camera));
composer.addPass(new OutputPass());
renderer.setAnimationLoop(() => composer.render());
~~~

WebGPU ending

~~~js
const pipeline = new THREE.RenderPipeline(renderer);
const color = pass(scene, camera).getTextureNode('output');
pipeline.outputNode = color.add(bloom(color).mul(0.08));
renderer.setAnimationLoop(() => pipeline.render());
~~~

[J] For parity set pipeline.outputNode = color before first render. Expect a grounded box on a grey plane with shadow extending away from positive X and Z. Remove fill to isolate direction. Disable the shadow to prove the dark shape responds. For raw WebGL without effects, render scene and camera directly instead of composer. Do not render both. In the GPU path TSL builds expressions, so node .add and .mul assemble a shader. Ordinary JavaScript arithmetic on nodes will not build that graph. Rebuild custom GLSL work as nodes when changing backends. Start with built-in materials to keep the baseline comparable.

## Colour through the pipeline

[O] [Colour](https://threejs.org/manual/pages/color-management.html) defines Linear-sRGB working values, sRGB image colour, data textures with NoColorSpace and output conversion. [J] Make the file role explicit at creation. An ordinary painted PNG base or emissive texture usually needs SRGBColorSpace. Linear EXR colour in matching primaries needs LinearSRGBColorSpace. Convert wide-gamut EXR primaries offline first. Roughness, normal, metalness, AO, masks and packed multipliers are data. A file suffix alone cannot distinguish them. Keep alpha as coverage or data. Do not decode it as colour.

[J] In a controlled unlit test a code 128 patch decodes to about 0.216 linear and encodes back to 128 with no tone curve. A mistaken linear input of 0.502 outputs near 188. Double decoding darkens. Float vertex colours and shader arithmetic should already be linear. Compare against a CSS swatch outside the canvas, then read the render target before output. Account for browser compositing and colour profiles. A screenshot alone cannot locate the conversion. Keep one explicit transform at the final scene output. Custom shader code needs the appropriate output stages if drawing direct. Linear intermediate targets must not get display encoding merely because a later pass is missing.

[O] The WebGL operators are listed by [WebGLRenderer](https://threejs.org/docs/pages/WebGLRenderer.html). The following operator descriptions use r188 [Tone](https://raw.githubusercontent.com/mrdoob/three.js/r188/src/renderers/shaders/ShaderChunk/tonemapping_pars_fragment.glsl.js). Perceptual consequences and choices are [J].

Operator [O] | Expected trade and rejection test [J]
---|---
NoToneMapping bypasses the tone curve | Good for authored flat swatches. Values above display range clip. Do not rely on exposure control here. Inspect a bright ramp.
Linear scales and clamps | Useful diagnostic of energy. Saturated signs lose channel detail quickly. Reject if skin highlights flatten.
Reinhard applies componentwise compression | Easy shoulder but unequal channel compression can wash saturated surfaces. Compare neon and lips at equal grey.
Cineon uses a fitted curve with a low-end offset | Test near-black clothing for lost folds. A film-like label does not imply calibrated film output.
ACESFilmic uses input and output matrices and a fitted response with exposure divided by 0.6 | Often gives punch and hue changes in hot reds or blues. Recalibrate cheeks and emissives. This fit is not a full ACES pipeline.
AgX uses transformed primaries, log encoding and contrast approximation | Try for bright mixed sources. Expect softer highlight colour separation in some swatches. Check competing team colours and complexion gradients.
Neutral offsets low values and compresses high peaks with highlight desaturation | Useful product starting point. Compare white packaging, dark fabrics and oversaturated LEDs. It still changes colour.

[J] Make grey, three representative skin reflectances from the actual assets, team swatches, near-white paper and pure primaries. Sweep radiance multipliers 0.125 to 16 by powers of two. Match grey between operators before comparing hue, clipping and local contrast. Use the same ambient and roughness. Keep UI and text in a separate display-referred composition after scene transformations. A material flag cannot undo a fullscreen curve already applied to its pixels. Compare exact brand swatches against independent HTML. For exposure changes multiply radiance by 2^stops before a single operator. If bloom runs upstream, changing operator exposure alone does not change which pixels triggered bloom.

## Light and environment accounting

[O] [PointLight](https://threejs.org/docs/pages/PointLight.html) and [SpotLight](https://threejs.org/docs/pages/SpotLight.html) specify candela. [RectAreaLight](https://threejs.org/docs/pages/RectAreaLight.html) uses cd/m², has no native shadow support and requires LTC initialization. [DirectionalLight](https://threejs.org/docs/pages/DirectionalLight.html) gives a strength and a direction through position and target. [J] Treat directional strength as illuminance-like in the linear diffuse model. Do not infer calibrated display nits from it. For a point at normal incidence with inverse-square decay and no range cutoff, 100 cd at 2 m gives 25 lux physically. Use a matte card and test 1, 2 and 4 m. Finite range, angle, colour and post alter the observable result. A spot angle defines a cone around the aim direction. Move its target in the scene graph. Mask its housing and verify the cone on an angled wall. A point shadow can require six face views. Prefer a spot if most energy is enclosed.

[O] [RectAreaLight](https://threejs.org/docs/pages/RectAreaLight.html) distinguishes WebGL RectAreaLightUniformsLib.init() from WebGPU THREE.RectAreaLightNode.setLTC(RectAreaLightTexturesLib.init()). [J] Use the matching addons from the same package. Aim the panel at a witness and inspect a roughness ladder. Add visible emissive housing separately. For an occluded panel, bake its effects or approximate a restricted caster. If a wall stays bright behind a partition, raising shadow resolution on another light cannot fix this emitter.

[O] [Scene](https://threejs.org/docs/pages/Scene.html) separates background and environment. [PMREMGenerator](https://threejs.org/docs/pages/PMREMGenerator.html) describes WebGL prefiltering for roughness. [J] Assign an equirectangular HDR texture its reflection mapping and correct linear space, then set scene.environment. Set a visible background separately if needed. For explicit WebGL preprocessing use a PMREMGenerator with the renderer and fromEquirectangular(texture). Keep the returned target alive while its texture is bound. Dispose replaced targets, generators and unused input after consumers finish. Precompute or warm at loading time. Do not prefilter a prefiltered atlas again. Check chrome for horizon direction and rough grey for broad return. A blurred background alone does not light a model. A bright sky through a sealed roof usually means global environment leakage. Localize the lighting or lower global contribution indoors. Avoid duplicating a strong sun in both panorama and direct key.

[O] [LightProbeGrid](https://threejs.org/docs/pages/LightProbeGrid.html) and [LightProbeGridWebGL](https://threejs.org/docs/pages/LightProbeGridWebGL.html) document different grid integrations. [Changes](https://github.com/mrdoob/three.js/wiki/Migration-Guide) specifies that a 1 × 1 × 1 grid only works inside bounds. [J] A diffuse probe stores low-frequency directional return. Place more samples across changes in illumination, avoid solid walls and split closed rooms to prevent interpolation through thin dividers. Test a moving matte sphere at floor, chest and ceiling. Record grid coverage and bake cost. Increasing all three dimensions twofold multiplies locations by eight. Verify static lightmapped receivers do not also receive the same indirect return. Use a separate material path or precomputed coefficients for actors if global grid application doubles it.

[J] A reflection probe instead records surrounding radiance for specular response. Capture a cube near the important viewing region, hide self, prefilter by roughness and blend at doors. Box projection can intersect the reflected ray with a room box and sample in the direction from probe centre to hit. It fails on irregular geometry. Test a sliding polished ball near walls. Bake fixed probes. Scheduling one face at a time reduces spikes but gives temporal seams on moving subjects. For a true planar mirror render a reflected camera with plane clipping and recursion disabled. Cost is another scene view plus target. Start at half width and height. SSR marches reflected directions against visible depth with thickness tolerance. Fade to a probe at edges, behind occluders and on misses. Offscreen objects vanish by construction. Compare an edge pan with a probe-only image. [O] See [Changes](https://github.com/mrdoob/three.js/wiki/Migration-Guide) before using historical SSR examples.

## Shadow engineering [J]

[O] [LightShadow](https://threejs.org/docs/pages/LightShadow.html) defines normalized bias, normal offset and map controls. [CSM](https://threejs.org/docs/pages/CSM.html) is the WebGL addon and [CSMShadowNode](https://threejs.org/docs/pages/CSMShadowNode.html) the GPU counterpart. [SunLight](https://threejs.org/docs/pages/SunLight.html) describes cascades for large scenes and a position-derived direction without a target. [J] Begin small spaces with a directional or spot. Enable map rendering, enable casting on light and objects and receiving on visible surfaces. Check shadow materials on cutouts and vertex-deformed meshes. A displaced tree needs the same deformation in the depth pass. A leaf rectangle means alpha clipping is missing there.

1. Draw the light camera volume. Intersect the gameplay camera range with critical receivers. Transform their corners and plausible shadow casters into light coordinates. Include upstream off-camera buildings whose projected bounds overlap. Fit left, right, top and bottom to the union relevant to receivers. Fit positive near and far depths to include casters. Add motion and filter margin, initially 5%. Update projection after edits. Look for abrupt shadow ends in a lateral walk.
2. Divide world width by horizontal resolution. Eight metres over 1024 samples gives 7.8 mm per texel before receiver slope. A 20 mm rail occupies about 2.6 samples at best. Width 80 m loses it. Reduce coverage, simplify caster silhouette or move to cascades before blindly doubling dimensions. Doubling both axes quadruples area. For a spotlight, width at distance d is approximately 2d tan(half-angle).
3. Test unfiltered comparison for mapping errors. PCF averages visibility comparisons and costs taps. A wide radius blurs small contacts and increases leaking. VSM uses moments and filtering with additional storage and blur, potentially bleeding across depth layers. Verify backend and light support before relying on it. Start with PCF. Use a basic crisp edge for graphic work. A filtered map alone does not reproduce distance-varying area shadows.
4. Begin bias and normalBias at zero. If flat faces have self-shadow stripes, tighten depth range, then try bias magnitudes 0.00001, 0.00005, 0.0001 in the direction reducing acne. For conventional WebGL try negative first. Verify sign under the actual renderer and reversed depth. Try normal offsets of 0.25 then 0.5 world shadow texel on the test receiver. Stop at the smallest passing value. Excess detaches feet or leaks through thin trim. Check sun grazing both directions. Do not hide missing wall backs with bias.
5. For moving coverage keep a stable light basis and extent. Round the light-space centre to the nearest texel increment separately per axis. Snap against a fixed world origin. Quantize extent changes or enclose the camera slice in a fixed-radius sphere. Snapping a changing width still shimmers. Compare an extremely slow dolly on a static fence. Store the transform and frame difference.
6. For a long route test three overlapping camera-depth slices ending near 10, 35 and 100 m. Each adds caster submissions and storage. Blend at transitions, stabilize each fit and fade the final shadow into atmospheric distance only beyond the gameplay range. Colour-code slice index. Run through every seam backwards. Reduce distance or cascade count on low tier.
7. If dynamic coverage is unaffordable, freeze static maps and refresh on caster, light or coverage changes. A contact decal should raycast to the actual support, align to its normal, fade and widen with height and clip to ledges. A screen contact ray can recover tiny occluders but fails offscreen. A baked shadow cannot move with a door. Keep stationary and dynamic responsibilities separate.

## Irradiance, contact and loading

[O] [Spec](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html) defines glTF 2.0 texture coordinates and red-channel occlusion. [Loader](https://raw.githubusercontent.com/mrdoob/three.js/r188/examples/jsm/loaders/GLTFLoader.js) maps TEXCOORD_1 to uv1. [Texture](https://threejs.org/docs/pages/Texture.html) maps channel 0 to uv and 1 to uv1. [MeshStandardMaterial](https://threejs.org/docs/pages/MeshStandardMaterial.html) defines map roles. [Maps](https://raw.githubusercontent.com/mrdoob/three.js/r188/src/renderers/shaders/ShaderChunk/lights_fragment_maps.glsl.js) adds map RGB times intensity to irradiance. [Physical](https://raw.githubusercontent.com/mrdoob/three.js/r188/src/renderers/shaders/ShaderChunk/lights_physical_pars_fragment.glsl.js) applies the indirect diffuse response including energy compensation. [J] There is no general core lightmap binding. Use a manifest. A glTF occlusion texture uses its own texCoord selection, default 0. Do not move it to the second set automatically. A separately loaded map for glTF should match orientation, commonly flipY false. Inspect asymmetric labelled corners. Set channel, colour space and material update before use. See baking-pipeline for a complete split.

[J] Material AO represents occlusion of indirect light. Baked AO follows UVs and cannot follow a moving chair. Vertex cavities are coarse. SSAO compares nearby depth samples. GTAO-style methods estimate horizon visibility. Screen solutions miss offscreen blockers and can make halos, dirty outlines and temporal trails. Test one metre props with a 0.1–0.3 m intended radius, calibrated against reconstructed view positions. Slider units vary. Compare full and half resolution, use depth and normal-aware filtering and reject invalid history. Darkening the whole final image also stains direct light and UI. Use one primary contact method. Turn each off in turn on a white wall behind a moving hand. Reduce radius or remove overlapping methods before increasing sample count.

## Atmosphere, finish and ordering [J]

[O] In the WebGL [FogMath](https://raw.githubusercontent.com/mrdoob/three.js/r188/src/renderers/shaders/ShaderChunk/fog_fragment.glsl.js) chunk Fog uses smoothstep between limits and FogExp2 uses 1−exp(−density² depth²). [J] For half mix at 50 m use density sqrt(ln 2)/50 ≈ 0.01665 per metre. This differs from the simple exponential recipe model. Test with neutral posts and the actual shader stage. A post-tonemap mix has a different visual midpoint. Set the horizon or background deliberately. Height fog needs a world-height term integrated along the ray. Compare looking uphill and downhill. Clamp shallow-angle denominators. Cheap depth fog cannot show a shaft interrupted by a column.

[O] [Volume](https://dev.epicgames.com/documentation/en-us/unreal-engine/volumetric-fog-in-unreal-engine) describes frustum volume resolution, temporal accumulation and ghosting. [J] For hero shafts march a bounded lit volume, starting with 16–32 steps at half dimensions. Accumulate transmittance front to back, sample visibility and stop at opaque depth. Compare doubled steps and inspect fast camera cuts. Use a clipped translucent cone or crossed cards only for constrained angles. Fade intersections against depth. Keep them dim from the side. Dust should occupy lit air in sparse depth layers with slow world motion. Switch it off to identify snow-like noise and count blended pixels. For a static splash on plaster use projected UVs with depth, angle and receiver tests. A free-floating additive quad can shine through a moving body.

[J] Emissive makes a surface bright. It does not automatically light neighbours in the baseline forward setup. Add a matching baked pool or masked direct term. For bloom compare a bright-core mask with ordinary white paper. Start the threshold just above paper in the actual linear buffer. Downsample and blur, then add before tone mapping. Reduce radius if separate letters merge. Low tier can use an authored halo. Check unlit scene with the halo disabled for missing source geometry.

[J] Define a dependency graph before implementing a pass chain.

1. Establish depth, velocity, material data and shadow visibility as required. Apply indirect occlusion to its lighting term. Resolve opaque reflections and lighting in linear HDR. Integrate participating media to correct depths.
2. Render transparent layers with matching fog and opaque depth. Sort back to front for standard alpha blending with depth test and usually no depth writes. Object sorting cannot separate intersecting triangles. Split geometry, use alpha test for cutouts or a measured order-independent method. Test crossing glass, foliage and effects from both directions. Transmission may require a separate scene capture.
3. Resolve temporal history with motion vectors and disocclusion rejection where available. Reset at teleports. Treat moving translucent effects separately if they lack motion. Place depth blur and motion blur only where valid depth and velocity exist. Apply scene-referred exposure and bloom with a documented threshold convention. Apply scene LUTs in their trained domain.
4. Tone map once. Apply display LUTs in their specified domain and perform the final transfer once. A LUT authored for log input needs matching encoding and range. Test a neutral ramp and a coloured cube with an identity LUT before creative use. Keep vignette weak enough that corner prompts remain legible. Use grain for texture only. Dither near final quantization with a small zero-mean perturbation around one code step peak to peak. Freeze and move a sky to check banding and crawling. Earlier clipping cannot be fixed by late noise.
5. [O] [OutputPass](https://threejs.org/docs/pages/OutputPass.html) notes sRGB-dependent FXAA follows the output pass. [J] MSAA helps polygon edges in a multisampled target, not shader shimmer. A canvas flag cannot multisample every intermediate. FXAA may soften text. Temporal AA can ghost disocclusions. Test a thin moving line, a glossy floor and a scrolling label. Composite UI after scene effects. Avoid passing the display through another gamma shader.

[J] In forward shading the count that matters includes all evaluated lights, even if an artistic radius is small. Test 0, 1, 4 and 8 overlapping lights without shadows, then add one caster at a time. Measure separately from shader compilation when light counts change. Clustered or tiled implementations can reduce evaluated lists with culling overhead. Count shadow views, affected pixels, transparent layers and post reads. No fixed light limit predicts budget. See light-performance-and-verification.

## Translation checkpoints

Engine and opened fact | Implementation check [J]
---|---
[O] Unity URP 15.0.4 [URP](https://docs.unity3d.com/kr/Packages/com.unity.render-pipelines.universal%4015.0/manual/rendering/forward-plus-rendering-path.html) distinguishes Forward+ per-camera limits from ordinary Forward per-object limits | Walk a large mesh through overlapping lights. Inspect active renderer and quality asset, additional light mode, shadow distance and camera post enablement.
[O] Unity HDRP 17 [HDRP](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.0/manual/Physical-Light-Units.html) documents physical light units | Match area, photometric unit and volume exposure together. Compare grey cards before copying values. Check volume priority and camera overrides.
[O] Unreal [Lumen](https://dev.epicgames.com/documentation/en-us/unreal-engine/lumen-global-illumination-and-reflections-in-unreal-engine) hides baked contributions when Lumen GI is active and notes noise from tiny hot emitters | For baked scenes choose compatible static lighting settings, build lightmaps and test moving actors separately. Lock metering. For Lumen inspect offscreen reflections and replace noisy tiny emitters with broader sources.
[O] Godot 4 [Godot](https://docs.godotengine.org/en/stable/classes/class_lightmapgi.html) describes LightmapGI and dynamic indirect samples | Verify UV2, bake participation, probes near moving actors and environment energy. Compare the actual mobile and desktop rendering methods before promising effect parity.

[O] The [Unity 6.0 custom light loop](https://docs.unity3d.com/cn/6000.0/Manual/urp/use-built-in-shader-methods-additional-lights-fplus.html) requires a Forward+ variant and an InputData structure for its loop macro. [J] Test a custom lit floor beside an ordinary lit primitive. If only the floor loses local light after a renderer switch, inspect shader variants and per-pixel inputs first.

[O] The [Godot renderer comparison](https://docs.godotengine.org/en/stable/tutorials/rendering/renderers.html) lists eight omni lights per mesh and eight spots per mesh for Mobile, with a per-view limit of 256 in each listed category. Its table reserves volumetric fog and directional PCSS for Forward+. It shows no projector textures on Compatibility. [J] Put a ninth light over a continuous road mesh and watch for a swap while moving. Split receivers at natural boundaries only if the additional draws fit. Prefer painted pools for fixed lights. Test a projected hazard sign with a mesh decal fallback. Limits in a feature table do not promise acceptable speed.

[J] These are version-scoped checks. Never assume a newly created project, a sample and an upgraded project share defaults.

## Top 15 rules

[J]

Rule and reason | Exception | Check
---|---|---
Pin addons for compatibility | Controlled upgrade | Log revision
Record backend for reproducibility | Offline fixture | Force fallback
Tag colour for linear math | Packed data | Mid-grey round trip
Transform once for predictable output | Explicit display-domain effects | Identity pass
Match grey before choosing a curve | Deliberate exposure test | Swatch sweep
Separate sky and IBL for control | Shared panorama | Hide background
Fit bounds for density | Fixed tiny diorama | Visualize frustum
Minimize bias for contact | Designed floating graphic | Grazing rail
Snap stable extents for motion | Fixed sun volume | Slow pan
Split probe rooms for occlusion | Open hall | Moving sphere
Track UV channels for correct sampling | Single shared set | Labelled atlas
Avoid duplicate AO for clean corners | Calibrated composite | Solo terms
Provide reflection fallback for misses | Screen-only effect | Edge pan
Budget alpha by area for fill | Binary cutout | Overdraw view
Keep UI outside grade for legibility | In-world monitor | Swatch comparison

## Numbers table

Value | Unit | Condition | Evidence
---|---|---|---
188 | revision | latest marked at check | [O] [Release](https://github.com/mrdoob/three.js/releases)
0–1 | intensity | AO map | [O] [Changes](https://github.com/mrdoob/three.js/wiki/Migration-Guide)
1 | texture channel | uv1 | [O] [Texture](https://threejs.org/docs/pages/Texture.html)
7.8 | mm per texel | 8 m / 1024 | [J]
0.01665 | inverse m | Exp2 half mix 50 m | [J] from [O] [FogMath](https://raw.githubusercontent.com/mrdoob/three.js/r188/src/renderers/shaders/ShaderChunk/fog_fragment.glsl.js)
0.6 | divisor | ACES fit exposure | [O] [Tone](https://raw.githubusercontent.com/mrdoob/three.js/r188/src/renderers/shaders/ShaderChunk/tonemapping_pars_fragment.glsl.js)
16–32 | samples per ray | initial bounded volume trial | [J]

## Faults by appearance

[J]

What you see | Possible causes | Test that separates them | Fix
---|---|---|---
Washed texture | Missing decode or double output | Inspect linear target | Correct annotation or remove conversion
Hot grazing metal | Fill reflection or sky | Disable hemisphere | Rebalance fill
No probe effect | Deprecated class or outside bounds | Move sphere to centre | Use bounded grid or resize
Square shadow cut | Frustum or stale cache | Show camera and refresh | Refit or invalidate
Floating shoes | Bias or blob height | Zero bias | Reduce offset or project blob
Black mirror margin | SSR miss or clip | Turn camera | Blend probe or adjust plane
White halo through wall | Card or depth filter | Disable transparent pass | Clip card or bilateral filter
Soft text | Bloom or AA | Bypass each | Composite UI later

## Unknown or disputed

[J] Both example modules compiled and drew a visible box and ground. The GPU example includes bloom and looks brighter. Numerical parity between TSL and GLSL, reversed-depth signs on all devices, optional shadow modes, HDR presentation, latest Unity package defaults and hardware costs outside the tested fixture remain unverified. The migration guide is ahead of the release list. Recheck both when updating.

## Sources

- Release <https://github.com/mrdoob/three.js/releases>
- Changes <https://github.com/mrdoob/three.js/wiki/Migration-Guide>
- Colour <https://threejs.org/manual/pages/color-management.html>
- GPU <https://threejs.org/manual/pages/webgpurenderer.html>
- Tone <https://raw.githubusercontent.com/mrdoob/three.js/r188/src/renderers/shaders/ShaderChunk/tonemapping_pars_fragment.glsl.js>
- Maps <https://raw.githubusercontent.com/mrdoob/three.js/r188/src/renderers/shaders/ShaderChunk/lights_fragment_maps.glsl.js>
- Spec <https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html>
- Loader <https://raw.githubusercontent.com/mrdoob/three.js/r188/examples/jsm/loaders/GLTFLoader.js>
- Physical <https://raw.githubusercontent.com/mrdoob/three.js/r188/src/renderers/shaders/ShaderChunk/lights_physical_pars_fragment.glsl.js>
- FogMath <https://raw.githubusercontent.com/mrdoob/three.js/r188/src/renderers/shaders/ShaderChunk/fog_fragment.glsl.js>
- URP <https://docs.unity3d.com/kr/Packages/com.unity.render-pipelines.universal%4015.0/manual/rendering/forward-plus-rendering-path.html>
- HDRP <https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.0/manual/Physical-Light-Units.html>
- Lumen <https://dev.epicgames.com/documentation/en-us/unreal-engine/lumen-global-illumination-and-reflections-in-unreal-engine>
- Godot <https://docs.godotengine.org/en/stable/classes/class_lightmapgi.html>
- Volume <https://dev.epicgames.com/documentation/en-us/unreal-engine/volumetric-fog-in-unreal-engine>
- WebGLRenderer <https://threejs.org/docs/pages/WebGLRenderer.html>
- WebGPURenderer <https://threejs.org/docs/pages/WebGPURenderer.html>
- OutputPass <https://threejs.org/docs/pages/OutputPass.html>
- RenderPipeline <https://threejs.org/docs/pages/RenderPipeline.html>
- BloomNode <https://threejs.org/docs/pages/BloomNode.html>
- PointLight <https://threejs.org/docs/pages/PointLight.html>
- SpotLight <https://threejs.org/docs/pages/SpotLight.html>
- RectAreaLight <https://threejs.org/docs/pages/RectAreaLight.html>
- DirectionalLight <https://threejs.org/docs/pages/DirectionalLight.html>
- Scene <https://threejs.org/docs/pages/Scene.html>
- PMREMGenerator <https://threejs.org/docs/pages/PMREMGenerator.html>
- LightProbeGrid <https://threejs.org/docs/pages/LightProbeGrid.html>
- LightProbeGridWebGL <https://threejs.org/docs/pages/LightProbeGridWebGL.html>
- LightShadow <https://threejs.org/docs/pages/LightShadow.html>
- CSM <https://threejs.org/docs/pages/CSM.html>
- CSMShadowNode <https://threejs.org/docs/pages/CSMShadowNode.html>
- SunLight <https://threejs.org/docs/pages/SunLight.html>
- Texture <https://threejs.org/docs/pages/Texture.html>
- MeshStandardMaterial <https://threejs.org/docs/pages/MeshStandardMaterial.html>
- Package <https://raw.githubusercontent.com/mrdoob/three.js/r188/package.json>
- Composer <https://raw.githubusercontent.com/mrdoob/three.js/r188/examples/jsm/postprocessing/EffectComposer.js>
- Godot renderer matrix <https://docs.godotengine.org/en/stable/tutorials/rendering/renderers.html>
- Unity 6 light loop <https://docs.unity3d.com/cn/6000.0/Manual/urp/use-built-in-shader-methods-additional-lights-fplus.html>
