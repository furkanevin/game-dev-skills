# Bake static lighting without losing the signal

Checked 2026-12-28. [O] marks opened official sources. [J] covers all original implementation choices, calculations and tests in marked sections. These have no separate URL. Target Blender 4.5.0 Cycles and three.js r188 WebGL standard materials. Examples are for a disposable build copy. Operator definitions were inspected in source. The 4.5 background Cycles fixture and r188 WebGL round trip ran locally. See [measurements](light-tools-tests.md).

## Choose what each texel means [J]

Write this before unwrapping. A lightmap can mean several incompatible things. Carry the definition in the build manifest. Keep the original float files until final acceptance.

Product | Bake intention | Runtime contract | Reject when
---|---|---|---
Indirect diffuse | DIFFUSE with INDIRECT and no COLOR | Multiply by receiver response once, add dynamic direct | Major changes to bouncing surfaces
Static diffuse lighting | DIFFUSE with DIRECT and INDIRECT, no COLOR | Same response, no duplicate static direct diffuse | Moving blockers must remove key
AO | AO visibility, white open | Scalar indirect occlusion, glTF red | Same cavities already dark in full bake
Finished matte colour | COMBINED with selected contributions | Unlit colour displayed through chosen output once | Changing material, view-dependent reflections or highlights
Mask | Selected light or shadow layer only | Explicit custom multiplication of that contribution | Indiscriminate darkening of entire scene

[O] [Props](https://raw.githubusercontent.com/blender/blender/v4.5.0/source/blender/makesrna/intern/rna_scene.cc) lists Blender pass filters. [Bake](https://raw.githubusercontent.com/blender/blender/v4.5.0/source/blender/editors/object/object_bake_api.cc) defines the bake operator, target image checks and UV override. [Maps](https://raw.githubusercontent.com/mrdoob/three.js/r188/src/renderers/shaders/ShaderChunk/lights_fragment_maps.glsl.js) and [Physical](https://raw.githubusercontent.com/mrdoob/three.js/r188/src/renderers/shaders/ShaderChunk/lights_physical_pars_fragment.glsl.js) show the WebGL irradiance path. [J] Treat a colourless diffuse bake as a lighting factor until calibrated. It need not be the same numeric quantity as engine irradiance. In a Lambert model outgoing radiance is albedo times irradiance divided by pi. If the saved map is irradiance divided by pi, a shader expecting irradiance needs approximately pi times the map. A standard material also includes energy sharing. Measure before applying pi. Never multiply a finished combined image by the same base colour again.

Avoid static bakes for fully destructible walls, frequently moved furniture casting key shadows, tiny procedural runs generated at startup or a fast continuous sun whose shadow is a mechanic. Consider baked stationary sky accessibility, vertex gradients, live sun and local contact instead. A small static room seen from many angles is a strong candidate. A fixed 2D camera may need just a background plate, a depth mask and shadow receivers.

## Prepare the build copy [J]

1. Preserve the editable file. Record Blender build, unit convention, axis conversion, time, world, light transforms, collection visibility, bounce settings, exposure, colour configuration, materials, hashes and random seed. Establish one metre per unit in the build. Put a known one-metre box beside a doorway. Confirm imported bounding dimensions. Fix negative scales, face winding and open wall backs. Inspect thickness near corners and behind baseboards.
2. Freeze modifiers and triangulation for baked meshes. A diagonal change can move interpolated UVs and normals on a nonplanar quad. Do not change topology after packing. Apply scale on the copy before sizing charts. Preserve custom normals and texture coordinates. Compare an exported normal-clay render with the original.
3. Split static and movable collections. Leave bounce contributors visible even when only one receiver is selected. Exclude the player, removable doors, pickups and temporary blockers from render for the stationary bake. Keep a separate collision and blocker list. Invisible proxy roofs can stop an artificial leak, but an unjustified blocker above a real skylight destroys the design. Snapshot the visibility list for diagnosis.
4. Keep actual surrounding materials for coloured return. Do not whiten the entire building for a production indirect pass. A red wall should bounce red. For a calibration copy use matte diffuse with no metallic, transmission, emission or clearcoat. A metallic receiver can produce a blank diffuse bake. Exclude it or provide a separate receiver proxy while preserving real surroundings.
5. Separate world, direct, indirect, emissive and AO test outputs on a small crop. Lock sampling for reproducibility. Start with 16–32 samples for mapping, 128 for inspection and compare 256 or 512 on noisy interiors. These are trials. Increasing samples fourfold roughly halves independent Monte Carlo noise under finite variance. Rare bright paths can violate the expectation in small samples. Check convergence by comparing independent seeds and looking for stable bias.

## Atlas economics and UV2 [J]

Reserve TEXCOORD_0 for base textures including tiled or mirrored artwork. Reserve TEXCOORD_1 for unique stationary irradiance. Blender layer names are local. The order and actually exported semantics determine the binding. A repeated chair may reuse its base art but cannot share location-dependent floor spill. Give each instance unique atlas transforms through a custom shader, separate static geometry, or use probes for identical shared meshes. Overlapping mirrored halves create symmetric stains.

For surface area A in m² and density d texels per metre, estimate useful texels as A × d². At occupancy f, the ideal square side is d × sqrt(A/f). For 100 m² at 64 texels/m and 0.65 occupancy, about 794 texels per side, suggesting a 1024 trial. Count actual occupied texels after packing including gaps. Start around 16–32 texels/m for far structure, 64 for a room and 128 for close hero patterns. A 2 cm bar occupies only 1.28 texels at 64. Either broaden it, move its shadow to a live solution or reserve a denser chart.

Measure each triangle using transformed world vertices. Compute half the length of the cross product for world area. Compute half the absolute 2D determinant of UV edges times atlas width and height for texel area. Density is sqrt(texel area / world area). Flag zero area, extreme aspect and departures beyond 25% of the assigned class. Area can hide stretching. Also measure texel lengths along each edge divided by world length. Use the shortest supported direction for thin details. Generate a density heatmap and inspect steps, corners and player-facing surfaces.

Unwrap by hard bends, seams in sheltered joints and actual discontinuities. Preserve continuous planes across walls. Automated angular projection makes a fast first candidate. It can fragment curved assets into strips. For architecture cluster adjacent near-coplanar faces by normal and shared edges, project in a local orthonormal plane, scale by required density and pack rectangles with preserved aspect. Split only when distortion or wasted area exceeds the budget. A single chart across a flat hero wall prevents filter seams.

Dilation fills unused space with edge colour. Packing leaves room for it. They are different. To keep about two padding pixels per side at mip level 3, start with 16 base pixels per side and at least 32 clear pixels between chart interiors, plus safety for filtering. Leave exterior margin too. At a 1024 atlas this is expensive. Choose fewer charts, limit damaging low mips, repack locally or generate mips per chart with renewed borders. Adjacent-colour bleed can still occur under anisotropic footprints. Test at grazing angles. One whole-atlas mip chain eventually merges everything.

Validate before a costly bake. Rasterize UV triangles into a chart-ID image at target size using a consistent top-left edge convention. Count competing interiors, including triangles from the same chart. Check tiny triangles separately by analytic intersection or supersampling. Shared edges are legal. Reject coordinates outside [0,1] and zero-area mapped faces. Expand each chart mask by the required radius. Overlapping expansions reveal unsafe gaps. Visualize offenders on geometry. For several receivers sharing an atlas, run this globally, never per object alone.

## Python build fixture [J]

[O] [UV](https://raw.githubusercontent.com/blender/blender/v4.5.0/source/blender/editors/uvedit/uvedit_unwrap_ops.cc) defines smart projection and island margin. [Export](https://raw.githubusercontent.com/blender/blender/v4.5.0/scripts/addons_core/io_scene_gltf2/__init__.py) defines glTF export options. [Bake](https://raw.githubusercontent.com/blender/blender/v4.5.0/source/blender/editors/object/object_bake_api.cc) exposes uv_layer, pass_filter and margin controls. [J] The following is one complete starter for one already joined static receiver named Static with one existing base UV, local editable node materials, no modifiers and applied scale. Other visible surfaces contribute but are not exported here. Run in Object mode from a saved copy in a fresh output directory. Choose the product list deliberately. A real batch should stop after UV creation for the numeric checks above. The projection parameter is a request. Inspect actual gaps. Set a new output path for each run.

~~~python
import bpy, json, math
from pathlib import Path

assert bpy.app.version[:2] == (4, 5)
assert bpy.data.filepath and bpy.context.mode == 'OBJECT'
out = Path(bpy.path.abspath("//bake_trial"))
out.mkdir(exist_ok=False)
scene = bpy.context.scene
scene.render.engine = 'CYCLES'
scene.cycles.samples = 128
scene.cycles.seed = 7
scene.cycles.use_adaptive_sampling = False
scene.render.bake.use_selected_to_active = False
scene.render.bake.target = 'IMAGE_TEXTURES'
obj = bpy.data.objects['Static']
assert obj.type == 'MESH' and len(obj.modifiers) == 0
assert not obj.hide_render and obj.data.users == 1
assert all(abs(v - 1) < 1e-5 for v in obj.scale)
bpy.ops.object.select_all(action='DESELECT')
obj.select_set(True)
bpy.context.view_layer.objects.active = obj
uv = obj.data.uv_layers
assert len(uv) == 1
base = uv[0].name
lm = uv.new(name='LightAtlas').name
uv.active_index = 1
uv[base].active_render = True
N, pad = 1024, 16
bpy.ops.object.mode_set(mode='EDIT')
bpy.ops.mesh.select_all(action='SELECT')
projection = bpy.ops.uv.smart_project(
    angle_limit=math.radians(66), margin_method='FRACTION',
    island_margin=(pad + 2) / N)
assert 'FINISHED' in projection
bpy.ops.object.mode_set(mode='OBJECT')
uv = obj.data.uv_layers
uv.active_index = 0
uv[base].active_render = True
mats = set(slot.material for slot in obj.material_slots)
assert mats and all(m and m.use_nodes for m in mats)
targets = []
for mat in mats:
    nodes = mat.node_tree.nodes
    node = nodes.new('ShaderNodeTexImage')
    node.label = 'Build target only'
    targets.append((nodes, node))

jobs = [
    ('bounce', 'DIFFUSE', {'INDIRECT'}),
    ('static', 'DIFFUSE', {'DIRECT', 'INDIRECT'}),
    ('ao', 'AO', None),
    ('matte', 'COMBINED', {'DIRECT', 'INDIRECT', 'DIFFUSE', 'EMIT'})
]
records = []
for name, kind, passes in jobs:
    img = bpy.data.images.new(name, N, N, alpha=False, float_buffer=True)
    # Preserve numerical samples through Image.save() on Blender 4.5.
    img.file_format = 'OPEN_EXR'
    img.colorspace_settings.name = 'Non-Color'
    for nodes, node in targets:
        for other in nodes:
            other.select = False
        node.image = img
        node.select = True
        nodes.active = node
    args = dict(type=kind, uv_layer=lm, margin=pad,
                margin_type='EXTEND', use_clear=True,
                use_selected_to_active=False, target='IMAGE_TEXTURES')
    if passes is not None:
        args['pass_filter'] = passes
    result = bpy.ops.object.bake(**args)
    assert 'FINISHED' in result
    path = out / (name + '.exr')
    img.filepath_raw = str(path)
    img.file_format = 'OPEN_EXR'
    img.save()
    assert path.stat().st_size > 0
    records.append(dict(file=path.name, kind=kind,
                        filters=sorted(passes or [])))
for nodes, node in targets:
    nodes.remove(node)
result = bpy.ops.export_scene.gltf(
    filepath=str(out / 'room.glb'), export_format='GLB',
    use_selection=True, export_texcoords=True, export_normals=True)
assert 'FINISHED' in result
(out / 'lighting.json').write_text(json.dumps(dict(
    object=obj.name, texCoord=1, size=N, pad=pad, maps=records,
    blender=bpy.app.version_string), indent=2), encoding='utf8')
~~~

[J] Do not run Python with assertions disabled for this fixture. For production use explicit error handling and never put operator calls inside assertions. Verify the named colour space in the installed OCIO configuration. Use a known linear Rec.709 role or convert explicitly. Saving image data differs from saving a view-transformed render. Inspect values above one after reopening. Record actual channel depth and compression. A nonempty file can be uniformly black. Check finite values, variance and lit witness pixels before accepting each result.

The active node is an unconnected target for each used material. Connecting it into the material being baked risks feedback. Pin base textures to their base UV explicitly if any procedural shader relies on active UV context. Check for altered base paint after unwrapping. For separate objects sharing an atlas, pack them together and select all compatible receivers for one bake with shared target. If baking sequentially, clear only once, guard shared material state, and inspect previous charts after each job. One clear per object silently erases earlier work.

A plain AO bake may have the wrong effective range for a prop. For a controllable local mask use a separate material copy with an Ambient Occlusion node at a chosen world distance feeding emission, then bake EMIT and verify open white and recess dark. Compare 0.1 m and 0.5 m on a one-metre prop. Record whether other objects count. Keep AO separate from diffuse for review. For the COMBINED matte variant check a coloured witness against a rendered matte reference. Gloss and transmission are intentionally omitted. A full combined including view-specific terms can trap highlights in place.

## Denoise, seams and variants [J]

First measure raw noise on constant patches and visibility edges. Double distance from a tiny hot source by moving a test receiver or temporarily enlarge the emitter to diagnose isolated fireflies. Treat clamping as a change in energy. Compare means before accepting it. Do not assume render denoising affected a bake. For independent processing use chart-aware filtering. Store position, chart ID and normal guides. Average only samples on the same surface with similar normal and position. Start at radius 1–2 base texels and compare edge profiles across a shadow. Never use black unused atlas space as a neighbour. Re-dilate borders and build mips after filtering. Validate mean energy and retained detail at multiple scales.

For a persistent seam sample pairs just inside both charts at matching world positions. Inspect float EXR, engine mip zero and distant render. A difference already present in EXR suggests geometry splits, different normals, sample noise, material differences or real occlusion. One appearing only at distance suggests mip bleed or compression. Compare a smooth wall with welded normals and a continuous single chart. Do not average across an actual hard corner or erase a real contact shadow.

For day and night keep UVs, geometry and colour basis identical. Bake stationary indirect at each endpoint. Decode to linear before interpolating and add one live sun or moon. Two baked direct maps crossfading can show two shadows. Switch near darkness, bake only indirect, or use a discrete transition. Synchronize environment reflections, probes, window states, fog and sound. Avoid a double memory peak by streaming the next zone before transition and releasing old variants after references are gone.

## Measured save correction [J]

In the local Blender 4.5 build, assigning Linear Rec.709 to the generated lighting image and using Image.save() changed the 75th percentile of red from 0.255014 to 0.542018 after EXR reload. An explicit black world and more samples did not fix this. Non-Color on the generated numerical buffer preserved 0.255014 across saving. The script now uses that route. This keeps the existing linear numbers intact. It does not change the intended primaries or the runtime role. Assign LinearSRGBColorSpace to this lighting texture in three.js and NoColorSpace to AO. Do not add an extra sRGB decode to a correct file.

The trial used 512 square, 6 pixels of padding, 64 samples and static.exr with both direct and indirect terms. For the orthographic room, channel 1, reverseRows true and gain Math.PI gave 0.00306 mean absolute display-linear luminance error against the Cycles image. Recheck with an asymmetric chart and your own view settings. Do not assume equality for every material or loader.

## Bind the exported product [J]

[O] [Spec](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html) describes core glTF. [Loader](https://raw.githubusercontent.com/mrdoob/three.js/r188/examples/jsm/loaders/GLTFLoader.js) maps TEXCOORD_1 to uv1. [Texture](https://threejs.org/docs/pages/Texture.html) documents channel choice. [EXR](https://threejs.org/docs/pages/EXRLoader.html) loads EXR. Its r188 [EXRSource](https://raw.githubusercontent.com/mrdoob/three.js/r188/examples/jsm/loaders/EXRLoader.js) contains reversed row addressing and returns flipY false. [J] Do not generalize the usual external PNG setting to all loaders. Draw an asymmetric test atlas with labelled corners and a diagonal arrow. Check the imported mesh with a raw UV view, then the exact decoded data. For reversed EXR rows on ordinary glTF UVs invert V once by texture transform. Remove that transform if the chart is already correct. Avoid changing the primary UV set.

Inspect the GLB JSON chunk before loading. Read little-endian magic, version and length, then first chunk length and JSON type, parse padded UTF-8 and enumerate meshes and primitives. Require TEXCOORD_1 on every intended primitive, matching POSITION count. Confirm unique receiver IDs after export splits. A valid GLB can omit unused data. If necessary enable the verified texcoord export option, explicitly reference the UV from an exported texture or reconstruct a separate validated attribute. Never assume vertex order survives an exporter.

~~~js
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { EXRLoader } from 'three/addons/loaders/EXRLoader.js';

export async function loadRoom(gain, reverseRows) {
  const [asset, map] = await Promise.all([
    new GLTFLoader().loadAsync('room.glb'),
    new EXRLoader().loadAsync('bounce.exr')
  ]);
  map.colorSpace = THREE.LinearSRGBColorSpace;
  map.channel = 1;
  if (reverseRows) {
    map.repeat.y = -1;
    map.offset.y = 1;
  }
  map.needsUpdate = true;
  asset.scene.traverse(o => {
    if (!o.isMesh) return;
    if (!o.geometry.getAttribute('uv1')) throw Error('missing uv1');
    function bind(src) {
      if (!src.isMeshStandardMaterial) throw Error('unexpected material');
      const m = src.clone();
      m.lightMap = map;
      m.lightMapIntensity = gain;
      m.needsUpdate = true;
      return m;
    }
    o.material = Array.isArray(o.material) ? o.material.map(bind) : bind(o.material);
  });
  return asset.scene;
}
~~~

[J] This fixture exports only baked surfaces. For general scenes bind by manifest, cache clones by original and atlas and dispose resources when unloading. Check sampler and mip settings explicitly for the chosen format. Here bounce.exr needs live direct light. The alternative static.exr includes direct. Remove duplicate diffuse contributions. A globally lit environment can also add diffuse again. Compare with environment disabled. A custom shader may be necessary to keep specular while separating diffuse.

For AO assign the linear scalar image to aoMap, select its actual channel, leave texture colour space as NoColorSpace and sample red. For interchange pack occlusion in red, roughness in green and metalness in blue only with compatible coordinates and resolution. glTF occlusionTexture must still be declared separately with the right texCoord. Keep incompatible maps separate. For finished colour use an unlit material with a colour texture, white factor, no duplicate vertex tint and the agreed final transform. Compare engine AO changes against [Changes](https://github.com/mrdoob/three.js/wiki/Migration-Guide) [O] for r188.

## Compression and loading [J]

Preserve a linear float master. Measure p50, p95, p99.9 and maximum over valid chart texels per component. Keep HDR if clipping bright bounce changes action surfaces. Half-float RGBA at 2048² is 32 MiB base and about 42.67 MiB including a full square mip chain. RGBA8 is 16 and about 21.33 MiB. At 8 bits per pixel GPU block storage a large square chain is about 5.33 MiB. Tiny mip block rounding, alignment, staging, decompression and duplicate variants add overhead. Disk bytes are not residency.

[O] [KTX](https://github.com/KhronosGroup/3D-Formats-Guidelines/blob/main/KTXArtistGuide.md) discusses ETC1S versus UASTC. [KTX2](https://threejs.org/docs/pages/KTX2Loader.html) documents renderer support detection and transcoding. [J] KTX2 is a container. Test ETC1S on low-detail masks or broad gradients where delivery size dominates. It can expose blocks or cross-channel contamination. Try UASTC for precise edges and packed data. Compare dark ramps after the actual transcode on each device. Do not assume an LDR Basis workflow preserves raw HDR. Confirm a separate HDR path end to end or use an explicit encoding. Generate mips in decoded linear space before encoding. Configure the transcoder path and call detectSupport(renderer) before loading. For embedded compressed glTF textures register the configured loader with GLTFLoader. Handle standalone maps separately. Record actual selected formats and decode stalls.

For positive RGBM define range R, for example 8 times linear white. Compute M = ceil(255 × clamp(max(rgb)/R,0,1))/255. For zero store all zero. Otherwise store clamp(rgb/(R M),0,1) in RGB and M in alpha. Decode sampled RGB times sampled alpha times R in a shader before lighting. This is data. Disable sRGB transfer and alpha premultiplication. Values above R clip and negatives cannot survive. Ordinary lightMap does not decode RGBM. Interpolating encoded components then multiplying differs from interpolating decoded light. Compare an intense narrow stripe at every mip. Severe halos call for float storage or individual tap decoding. Do not let an alpha optimizer strip the multiplier.

Stream by traversable region and transition overlap. Log request, download completion, decode, transcode, upload, shader warmup, visible readiness and eviction. Keep a low-resolution fallback with the same gain. Test slow entry, immediate backtracking and rapid reset. Dispose only when the last consumer is gone. Measure peak residency during a variant crossfade. A single huge atlas binds efficiently but can keep an entire unused wing resident.

## Moving actors and proof [J]

[O] [Changes](https://github.com/mrdoob/three.js/wiki/Migration-Guide) replaces old LightProbe use with bounded grids. [J] Sample stationary irradiance at traversable locations around doors and stairs. Fit low-order directional coefficients offline or bake from a controlled scene into the appropriate grid. Do not sample a black unlit proxy or rebake the same direct light twice. Test matte character proxies at feet, torso and head against stationary props. Split probe domains at walls. Use colour-matched local environment reflections on moving metal. Add live key shadow or a height-aware contact catcher. A catcher should attenuate only the blocked term. A transparent dark oval on a floor already in deep shade makes a false hole. Remove it off ledges. Compare actor crossing a baked shadow against the original geometric blocker. Supply a dynamic-only caster proxy or sample a visibility mask where necessary.

Prove each link independently.

1. Sample known float texels after reopening the master. Include 0, 0.18, 1 and 4 plus asymmetric colours. Save expected values and coordinates. Render the engine sample with an unlit debug shader into a float target without tone conversion, nearest at texel centres. Compare channels and orientation. Start with tolerance max(0.001,0.002 × absolute reference) for a half-float round trip. Report maximum and locations. Do not excuse wrong values by grading.
2. Render a geometry pass showing UV and primitive ID. Reproject known barycentric points from both pipelines. Compare chart ID and texture coordinates to within half a texel in the interior. Exclude raster edges from this test but inspect them separately at distance. An upside-down map and swapped UV set fail differently.
3. Set a neutral matte reference with only the intended indirect term. Measure output linear samples p at gain one and desired reference q. Estimate gain sum(pq)/sum(p²) across valid unclipped witnesses, excluding zeros and metals. Fit on half the witnesses. Validate on the remainder. Report median and p95 relative errors with denominator max(q,0.02) per positive channel. Start by investigating p95 above 5%. Spatially variable residuals reject a single-gain fix. Different BRDFs preclude universal equality.
4. Restore materials, direct, reflections, AO, grade and compression separately. Compare fixed views and a moving sequence at minimum quality. For the final look convert both linear captures with one shared view transform. Blender AgX and a similarly named runtime curve do not guarantee equal output. Save the uncompressed reference, error maps and final phone capture. Break the test by swapping channel, removing padding and doubling direct light. Each must fail at its corresponding stage.

## Free and open tooling

Official facts checked 2026-12-28. [O] [License](https://github.com/blender/blender) describes Blender as free and open source. [Tools](https://github.com/khronosgroup/ktx-software) and [Terms](https://github.com/KhronosGroup/KTX-Software/blob/main/LICENSE.md) describe KTX-Software and the general Apache 2.0 terms for unique files with component exceptions. [Validator](https://github.com/KhronosGroup/glTF-Validator) and [Denoise](https://github.com/RenderKit/oidn) identify Apache-2.0 licensing for glTF Validator and Open Image Denoise. [J] Use Blender for geometry, UVs and transport. Use KTX tools for packaging, the validator for structural checks and a denoiser only after guide and seam tests. A structural validator cannot establish lighting meaning. A denoiser has no intrinsic knowledge of UV adjacency. Review bundled component licences before redistribution. No hosted pricing or proprietary bake tool comparison was verified.

## Top 15 rules

[J]

Rule and reason | Exception | Check
---|---|---
Define texel meaning to avoid double shading | Finished plate | Solo product
Freeze topology for stable interpolation | Regenerated bake | Compare triangles
Exclude moving blockers to prevent ghosts | Fixed pose | Remove object
Preserve material return for colour | Calibration copy | Red wall test
Use unique charts for stationary spill | Shared identical signal | Overlap raster
Measure density for visible detail | Uniform plate | Heatmap
Reserve mip padding for distance | No minification | Grazing walk
Target every material for completeness | Single material | Check coverage
Clear once for shared atlas | Independent products | Recheck first chart
Denoise by surface to preserve boundaries | Noise already negligible | Compare edge profile
Keep float master for diagnosis | Pure binary mask | Reopen HDR patch
Verify orientation per loader | Symmetry hides errors | Arrow atlas
Fit gain on neutral samples for units | Exact raw copy | Held-out residuals
Separate actor contact for motion | Floating objects | Walk ledges
Measure peak loading for survival | Fully resident tiny level | Rapid backtracking

## Numbers table

Value | Unit | Condition | Evidence
---|---|---|---
4.5.0 | Blender version | operator source | [O] [Bake](https://raw.githubusercontent.com/blender/blender/v4.5.0/source/blender/editors/object/object_bake_api.cc)
64 | texels/m | room trial | [J]
16 | pixels per side | two at mip 3 | [J]
128 | samples | inspection trial | [J]
42.67 | MiB | 2048² RGBA16F chain estimate | [J]
8 | linear white multiples | RGBM example | [J]
5 | percent | p95 calibration investigation | [J]

## Faults by appearance

[J]

What you see | Possible causes | Test that separates them | Fix
---|---|---|---
Black section | Missing target or metallic | Matte copy and inspect image | Bind active node or exclude metal
Repeated windows | Shared UV or repeated instance | Label charts | Unique placement data
Orange seam at distance | Mip bleed or compression | Raw mip sweep | Grow borders or switch codec
Upside-down ceiling glow | Row convention or wrong UV | Arrow image | Invert V once or fix channel
Bright baseboard | Open geometry or probe leak | Compare static master to actor | Seal source or split grid
Dirty white floor | AO twice or colour squared | Solo AO and base | Remove duplicate term
Swimming actor colour | Probe boundary or stale blend | Fixed lighting replay | Adjust placement or reset history
Halo around hot patch | RGBM filtering or bloom | Pre-post float comparison | Decode taps or reduce bloom

## Unknown or disputed

[J] Other OCIO configurations, general atlas packing quality, EXR orientation for other encodings, GPU transcode targets and denoising performance remain unverified. The chosen sample counts and gains are trials. No fixed pi correction applies across every material.

## Sources

- Bake <https://raw.githubusercontent.com/blender/blender/v4.5.0/source/blender/editors/object/object_bake_api.cc>
- UV <https://raw.githubusercontent.com/blender/blender/v4.5.0/source/blender/editors/uvedit/uvedit_unwrap_ops.cc>
- Export <https://raw.githubusercontent.com/blender/blender/v4.5.0/scripts/addons_core/io_scene_gltf2/__init__.py>
- License <https://github.com/blender/blender>
- KTX <https://github.com/KhronosGroup/3D-Formats-Guidelines/blob/main/KTXArtistGuide.md>
- KTX2 <https://threejs.org/docs/pages/KTX2Loader.html>
- EXR <https://threejs.org/docs/pages/EXRLoader.html>
- Props <https://raw.githubusercontent.com/blender/blender/v4.5.0/source/blender/makesrna/intern/rna_scene.cc>
- EXRSource <https://raw.githubusercontent.com/mrdoob/three.js/r188/examples/jsm/loaders/EXRLoader.js>
- Maps <https://raw.githubusercontent.com/mrdoob/three.js/r188/src/renderers/shaders/ShaderChunk/lights_fragment_maps.glsl.js>
- Physical <https://raw.githubusercontent.com/mrdoob/three.js/r188/src/renderers/shaders/ShaderChunk/lights_physical_pars_fragment.glsl.js>
- Spec <https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html>
- Loader <https://raw.githubusercontent.com/mrdoob/three.js/r188/examples/jsm/loaders/GLTFLoader.js>
- Texture <https://threejs.org/docs/pages/Texture.html>
- Changes <https://github.com/mrdoob/three.js/wiki/Migration-Guide>
- Tools <https://github.com/khronosgroup/ktx-software>
- Terms <https://github.com/KhronosGroup/KTX-Software/blob/main/LICENSE.md>
- Validator <https://github.com/KhronosGroup/glTF-Validator>
- Denoise <https://github.com/RenderKit/oidn>
