# Choosing and building a real-time effect

**OWN CONCLUSION** covers all unmarked procedures, technical recommendations and worked examples. **START VALUE** covers proposed quantities and assumed inputs to calculations. **SOURCED** paragraphs give the supporting implementation or document. Living documentation without a publication date was checked 2026-12-29. No package installed, device benchmark run or Blender version tested.

## Which representation carries the information?

Ask what must vary after release. A painted explosion may only need a different scale and colour each time. A plume through which a creature swims needs to respond along its path. A barrier must fit an exact arc whatever the camera does. Build the cheapest representation that preserves that variation, then add a second only for a named missing property.

|What changes|First build|Data that matters|What will break first|
|---|---|---|---|
|Many independent specks|Points or instanced quads|Birth, lifetime, seed, position, velocity, size and tint|Transparent area, sorting or upload|
|A distinctive silhouette over time|Hand-drawn or rendered atlas|Frame rectangles, holds, pivot, alpha convention|Visible loop, angle or atlas bleeding|
|A precise moving edge|Ring, wedge or beam mesh|Actual shape, path length, normals, clock|Parallax, intersection or deformation|
|An object's history|Ribbon of recent samples|Pairs or centreline, width, timestamps, breaks|Teleport bridge, twist or frame-rate-dependent length|
|A mark on a receiver|Decal or surface texture stamp|Receiver ID, local projection, tangent, age|Projection over corners, animated deformation|
|Density seen from inside|Local volume or layered slices|Bounds, density, lighting, flow, sampling step|Filling the screen, banding or obvious planes|
|A whole-scene optical change|Masked post effect|Source image, mask, depth, exclusion list|Interface contamination and full-resolution cost|

### Particle system in working order

Keep a small set of emitter parameters distinct from particle records. The emitter stores transform history, birth rate or distance spacing, remaining burst schedule, wind access, culling bounds and resource handles. A particle stores only what changes independently. Initialise all state on reuse. A stale previous position produces a line from the last owner's death to a new spawn. A stale random stream can make all newly pooled copies repeat the same gesture.

1. Process authoritative events once. For continuous birth accumulate rate times elapsed seconds, emit the integer part and keep the remainder. For footprints or smoke along a moving sword, accumulate actual distance instead. Distribute births along the swept segment with their respective ages. Reset that accumulator on a teleport.
2. Choose points from the real source. Sample triangles by area if an even surface density matters. For a uniform disk use radius times the square root of a uniform sample, since area grows with squared radius. For a flame intentionally bias gaps rather than uniformly covering logs. Keep the seed stable for review.
3. Convert position and velocity into the chosen space once. Inherit some emitter motion where material detaches. Update forces, drag, velocity and position using elapsed time. For fast collisions sweep old to new against simple local shapes and subdivide long intervals where necessary. Prevent a long inactive tab from releasing minutes of missed decoration.
4. Evaluate size, colour, opacity and deformation from normalised age. Keep speed and opacity curves independent. A fast chip can become dark but continue falling. Cull dead records, compact the live range or maintain a free list. Spawn child effects from a separate queue with a cap on descendants.
5. Gather visible instances by material, blend state and required order. Update conservative bounds for moving vertices. Upload live ranges once where possible. Draw with the main camera and check shadows or reflections using the same displacement. Record live, born, discarded and submitted counts separately.

**SOURCED [Compute](https://github.com/mrdoob/three.js/blob/dev/examples/webgpu_compute_particles.html).** The three.js development example creates 200,000 records with separate three-component arrays for position, velocity and colour. It dispatches initialisation, applies a hit through another computation and updates positions for sprites. **OWN CONCLUSION.** Run a smaller CPU version with instanced cards sharing geometry first. Move persistent state to GPU computation if updates or transfers dominate. That example gives no phone throughput. Keep authoritative collision independent of visual readback.

**SOURCED [R](https://blog.playstation.com/2021/09/16/from-resogun-to-returnal-the-evolving-vfx-magic-that-brought-atropos-to-life/) [NI](https://dev.epicgames.com/documentation/unreal-engine/scalability-and-best-practices-for-niagara?lang=en-US).** Housemarque describes a GPU authoring system with artist compute snippets, fluid data and voxelised meshes. Epic describes reusing inactive Niagara components of the same asset to avoid repeated allocation. These address different costs. Neither gives a portable particle count.

## Draw or bake motion before shading it

### Hand-drawn sequence

**SOURCED [Draw](https://cgworld.jp/feature/201805-yoshida.html) [Cup](https://www.gamedeveloper.com/art/animating-i-cuphead-i-the-verve-of-the-1930s-with-the-tech-of-now) [Bake](https://www.gamedeveloper.com/production/art-design-deep-dive-using-a-3d-pipeline-for-2d-animation-in-i-dead-cells-i-).** Yoshida demonstrates four flame drawings. Cuphead advances gameplay at 60 frames per second while drawings run at 24. Motion Twin retimes key poses before rendering pixel art. **OWN CONCLUSION.** Mark the pivot and trace one notch through rise, pinch and separation. Put the hold count under each picture. On ones, twos or threes a drawing lasts one, two or three animation ticks. Move the pivot on the gameplay clock.

**SOURCED [Sheet](https://developer.mozilla.org/en-US/docs/Games/Tutorials/2D_breakout_game_Phaser/Animations_and_tweens) [Rate](https://dev.epicgames.com/documentation/en-us/unreal-engine/paper-2d-flipbooks-in-unreal-engine) [Hashimoto](https://gigazine.net/news/20111019_anime_effect_cedec2011/).** MDN schedules three pictures across nine entries at 24 per second. Epic allows variable holds. Hashimoto sometimes swaps flame drawings or retraces a reversed drawing to interrupt repetition. **OWN CONCLUSION.** Preserve the dominant rise and change a smaller tongue. Select by cumulative hold time. A repeated first cell adds a hold. Review the wrap at speed.

### Scripted texture workshop

Make a small library of fields instead of a directory of near-identical coloured sprites. Start with a 256 square linear data image. Evaluate each texel at its centre in coordinates from −1 to 1. Save the distance from centre minus a radius as a signed field, mapped into the available range with the zero boundary at 0.5. Preserve the scale used for decoding. A narrow interval around zero yields a ring. The negative inside yields a disk. Vary radius by angle with a few integer harmonics to make an uneven pulse that closes cleanly at the seam.

Build a stroke as distance to a bent centreline minus a width decreasing along its length. Store along-stroke progress separately so a shader can uncover it from the root. For a puff union several unequal circle fields by taking the minimum. Cut two bites using the maximum of that field and negated cutter distance. Smooth only selected joins. Inspect in black at thumbnail size before adding noise. A single circle with fine noise still reads as a circle.

For a tileable erosion texture wrap random lattice indices at the tile period and interpolate smoothly between values. Add a second finer octave at lower strength. Inspect a three-by-three tiling and a sweep through thresholds. Equal steps in threshold can remove wildly different areas. If a dissolve disappears all at once, remap the field by its cumulative histogram or key the threshold by measured remaining area. Pack unrelated masks into channels only when they can share filtering, resolution and wrap. Store a signed two-component flow as 0.5 + 0.5 times direction, with neutral grey decoding to zero. Save colour art separately from these data channels.

### Blender or another offline simulator

For a geometric bake make a dark unlit background transparent, lock an orthographic camera, plant a scale marker at the intended pivot and model a handful of intersecting lobes. Animate their translations and expansion from one origin. Set a strong directional key and softer fill. Render a coverage pass and a light response pass separately. Check silhouette in the largest frame to avoid clipping. Remove the scale marker before export. A flat colour version can use the coverage only.

For turbulent matter place the gas source and obstacles before simulation. Preview low-resolution density. Change duration and flow until large folds read and the plume clears the box boundaries. Cache before adding fine detail. Render fixed framing with consistent exposure. **SOURCED [Smoke](https://realtimevfx.com/t/smoke-lighting-and-texture-re-usability-in-skull-bones/5339).** Mederic packs four light directions into one image and keeps a separate heat key. **OWN CONCLUSION.** Blend the directions as light changes. Remap the heat key to emitted colour separately.

Choose frames at the target apparent size. Lay them out with the same pivot, tight common bounds and extruded gutters. For a 4 × 4 atlas with 256 pixel cells the side is 1024 before additional padding. If gutters are inside each cell, sample only the interior. Generate mips per cell or limit sampling before neighbouring cells merge at coarse levels. For smooth smoke blend adjacent frames in associated colour and alpha. For a fast split this can show two ghosts. Add an intermediate drawing or use motion vectors with a disocclusion fallback. For a stylised snap use a hold.

**SOURCED [VUL](https://developer.nvidia.com/gpugems/gpugems/part-i-natural-effects/chapter-6-fire-vulcan-demo) [Z](https://80.lv/articles/creating-a-vfx-explosion-in-ue4) [S](https://80.lv/articles/creating-stylized-combat-vfx-in-the-zelda-style).** Nguyen describes storing animated flame imagery with interframe blending and varying playback starts. Znoj discusses shaping smoke trails and controlling highlights from mesh normals. Seidel describes reusing a flow-and-dissolve shader for painted muzzle imagery and using curved polygon strips for projectiles. Each preserves a different kind of control.

## Mesh and shader pass

Give a cone, strip, curved shell or ring a coordinate along travel and another across it. Keep world length separate from normalised progress. A longer laser should gain repeats while keeping its head an appropriate size. Assign vertex weights for anchored ends and flexible middles. Preview UVs with arrows. If they reverse across a seam, a scrolling bolt can visibly run backward.

- **Flow.** Decode a vector field, offset sample coordinates opposite desired advection and sample the pattern. To avoid infinite stretching restart two phases half a cycle apart, fading each out near its reset and normalising their weights. Test a single painted dot for direction. A rotating arrow field and a translating texture are different motions.
- **Erosion and dissolve.** Subtract an animated threshold from a field. Use a smooth transition around zero sized for the projected pixel footprint. A second offset threshold gives a narrow edge band. Multiply by the original shape and an age envelope so invisible texels do not glow. Drive by height as well as noise for burning from one end. Reverse progress to assemble.
- **Distortion.** Copy an earlier scene colour, offset its lookup with a masked vector scaled in display pixels and mix back at the effect boundary. Reject offsets crossing foreground depth or clamp at the screen edge. Render interface later. A whole square wobbling means the displacement mask stays nonzero outside the shape.
- **Fresnel-style rim.** For a stylised edge use (1 − clamp(N·V,0,1)) raised to an exponent with normal and view vector normalised in one space. Try powers 2 and 5. Higher powers narrow the rim. Decide how to orient back faces. This is an art mask. A plane facing the eye will give almost no contour unless supplied curved normals.
- **Soft intersections.** Compare opaque scene distance with particle distance in matching linear view units. Fade as their positive gap approaches zero over a chosen softness distance. Try 0.15 m on a metre-wide puff. Check reversed depth, near plane, orthographic projection and missing transparent receivers. Keep a hard contact detail so the smoke does not hover.

**SOURCED [I](https://danielilett.com/2020-03-11-tut3-11-fire-frames/) [DEC](https://threejs.org/docs/pages/DecalGeometry.html).** Ilett offsets noise with a flow texture and uses separate ramps for a burning screen edge. The three.js decal addon projects onto a target mesh using pose and size and warns of distortion around corners.

Build a trail from timestamped points with cumulative length. Project a cross section using the tangent and view direction, retaining the last good side vector if the view aligns with the path. Flip inconsistent sides to prevent twisting. Clamp wide mitres at corners. For a blade use the actual base and tip instead. Cut the strip on teleport and free expired history even when emission stops.

For decals place a shallow projection box on the surface normal. Reject rear faces and unrelated receivers. Limit depth so a thin door does not mark the other side. On animated surfaces prefer a material-space stamp or attachment to deforming triangles. For a volume intersect each view ray with local bounds, march to opaque depth and composite near to far using remaining transmission. For nonnegative extinction k and step length d use segment opacity 1 − exp(−k d). Halving the step should preserve approximate density. Terminate when remaining transmission is negligible. If the cost is unacceptable replace distant volumes with slices and test a sideways crossing.

## Composite without changing the drawing

**SOURCED [AL](https://ciechanow.ski/alpha-compositing/) [COL](https://threejs.org/manual/pages/color-management.html).** Ciechanowski shows how arbitrary colour in transparent pixels contaminates blur and interpolation and derives associated source-over. The three.js colour guide separates colour inputs from data, uses Linear-sRGB for work and requires appropriate output conversion, including for custom shaders.

Decode painted colour to linear light, leave masks as data and keep alpha linear. Straight storage holds colour C and alpha a. Associated storage holds aC and a. For associated source S over associated destination D compute RGB = S.rgb + (1 − S.a) D.rgb and alpha = S.a + (1 − S.a) D.a. Use source factor ONE and destination ONE_MINUS_SRC_ALPHA for associated RGB. For a straight shader output use SRC_ALPHA on source RGB instead, with source factor ONE for the alpha equation. Check texture import, shader output, target blending and final canvas composition individually. Applying alpha twice makes a dirty fringe. Omitting it creates a bright rectangle.

A half-covered red texel over opaque blue should give equal linear red and blue. Over transparent black it should leave associated red 0.5 and alpha 0.5. Filter red beside transparent green. Correct association before filtering suppresses the hidden green. Multiplication in the fragment shader after a bad filtered lookup cannot recover the missing edge. If forced to use straight textures, dilate nearby visible colours into empty gutters and test scaled mips. When fading associated imagery scale RGB and alpha together.

Draw opaque surfaces with depth first. Use depth testing and generally disable depth writes for blended smoke. Sort back to front for source-over, including instances inside a batch when they overlap visibly. Object centres cannot resolve mutually intersecting panes. Split geometry, use cutouts for crisp solids or choose an approximate order-independent approach with explicit comparison against reference. Additive emission can accumulate in any order among independent additive sources but cannot darken the scene. Decide whether smoke should obscure it. Drawing all fire last can shine through an opaque-looking cloud.

**SOURCED [Fog](https://blog.playstation.com/2026/06/17/the-vfx-tech-behind-saros-from-ngp-to-graphite/).** Housemarque reduced reliance on previous frames for ambient fog and built a separate detailed pass for Saros. **OWN CONCLUSION.** Pan across a bright silhouette. If fog drags behind, compare with previous-frame reuse disabled. Test a rotating light separately to catch shading tied to the camera. Tone-map after linear compositing. Limit bloom spread and retain the core. Check bright floors and night with the interface visible.

## Browser choices and real budgets

**SOURCED [GPU](https://threejs.org/manual/pages/webgpurenderer) [SH](https://threejs.org/docs/pages/ShaderMaterial.html) [WEB](https://threejs.org/docs/pages/WebGLRenderer) [INST](https://threejs.org/docs/pages/InstancedMesh) [PT](https://threejs.org/docs/pages/PointsMaterial.html) [BL](https://threejs.org/docs/pages/UnrealBloomPass.html).** The three.js WebGPURenderer guide describes WebGPU with WebGL 2 fallback, node materials and TSL, and warns against assuming classic ShaderMaterial or EffectComposer compatibility there. ShaderMaterial documents WebGLRenderer use. InstancedMesh shares geometry and materials across transforms. Point size may hit hardware limits. WebGLRenderer exposes draw statistics. UnrealBloomPass documents a luminance threshold and requires tone mapping enabled.

**SOURCED [MIT](https://raw.githubusercontent.com/mrdoob/three.js/dev/LICENSE) [Q](https://github.com/Alchemist0823/three.quarks) [QM](https://raw.githubusercontent.com/Alchemist0823/three.quarks/master/LICENSE).** The checked three.js dev licence and three.quarks master licence are MIT with notice obligations. The latter repository demonstrates BatchedRenderer. The licence findings concern those files. No editor, example art or separate dependency was cleared by association.

**SOURCED [web](https://threejs.org/docs/pages/WebGLRenderer.html) [Sonar](https://web.dev/case-studies/subsonic).** WebGLRenderer.compileAsync uses KHR_parallel_shader_compile where available. SONAR's loader discovered further requests during loading. **OWN CONCLUSION.** Wait for dependencies, configure the actual lights and materials and compile before first cast. Then test first use again to catch texture upload and allocation. Verify both native and fallback paths with the real materials. Keep a CPU option for compute effects. Pin versions before shipping.

**SOURCED [AND](https://developer.android.com/games/optimize/framerate) [MD](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/WebGL_best_practices).** Android's teaching scenarios show the same 60 FPS average with slow-tail figures of 19.2 versus 66.6 ms. MDN cautions that WebGL cannot report a portable maximum video memory, recommends conservative tracking, allows smaller backing buffers and suggests budgeting depth or stencil storage rounded to four bytes. Synchronous pixel readback can stall.

**SOURCED [OFF](https://developer.nvidia.com/gpugems/gpugems3/part-iv-image-effects/chapter-23-high-speed-screen-particles).** Cantlay's table 23-1 uses a GeForce 8800 GTX at 1600 × 1200, one call and 560 triangles. Full resolution reports 46.9 million particle pixels at 25 FPS. A 2 × 2 reduction with maximum depth reports 11.7 million particle pixels plus 2.3 million processing pixels at 46 FPS. The chapter also treats edge artefacts. These are historical measurements by the author.

**SOURCED [Tex](https://threejs.org/manual/pages/textures.html) [Hobbit](https://web.dev/case-studies/hobbit).** The three.js manual estimates texture bytes as width × height × 4 × 1.33 with mipmaps. The Hobbit web experience used smaller mobile textures and a half-size canvas enlarged by CSS, risking thin lines. **Derived.** A 2048-square RGBA8 texture is 16 MiB before smaller copies, about 21.3 MiB with them. Halving both dimensions quarters pixel count. Download bytes cannot tell you resident size.

**SOURCED [Tile](https://developer.apple.com/videos/play/wwdc2020/10602/?time=1008) [Mali](https://developer.arm.com/-/media/Files/pdf/graphics-and-multimedia/Guides/DUI0555C_mali_optimization_guide.pdf#page=91).** Apple describes loading and storing local tile memory per pass and processing underlying pixels for transparency. Arm's historical 2.5 fragments per pixel warning concerns mostly opaque scenes. **Change.** Remove the arbitrary effect time allowance. Compare essential and full effects against the same baseline. At 60 Hz the whole frame gets 16.67 ms. Track CPU, GPU and displayed intervals separately through cold start and warmed, sustained phone play.

Compare tight transparent bounds with a separate half-width, half-height haze pass. Upsample using scene depth to limit bleeding. Include the new pass and final composite in the timing. Keep sharp edges full size. If fewer births help at unchanged coverage, inspect update and upload. Pool compatible instances, cap growth and release abandoned buffers. Test restoration after context loss. Preserve warnings, contact, state and owner before secondary motion and detailed volumes. See [review](review-and-measure.md).

## A relightable smoke sheet

**SOURCED [Simon Trümpler, 2023-04-25, Battlefront II Layered Explosion, atlas and lighting analysis](https://simonschreibt.de/gat/battlefront-ii-layered-explosion/).** Trümpler reports two RGB flipbooks carrying six lighting responses and a matching emissive component. His explanation of duplicated geometry is conjecture. **SOURCED [supplied X notes](../practitioner-posts.md), Asher Zhu, July 2020.** The account describes storing four directional responses, approximating front and back to conserve memory and colouring temperature through a ramp.

**OWN CONCLUSION.** Render the same density from one camera with equal white light from each signed local axis in separate passes. Save directional intensities as linear data and keep common extinction and emission masks. Transform the runtime light into that bake basis. For each axis choose the response by sign and weight by squared direction component. For a unit direction those weights sum to one. Multiply their sum of weighted responses by incident colour, add mapped emission and composite with the chosen coverage convention. This is a proposed interpolation. Check the transition while rotating a light diagonally. A billboard that always faces the camera needs the light transformed with that rotation. A change in camera should never swap left and right by accident. Compare against a single shaded sheet before accepting the extra memory.

## Source key

- **R** · Housemarque, Risto Jankkila and Sharman Jagadeesan, 2021-09-16, Returnal, nodes, fluids and voxeliser
- **NI** · Epic Games, UE 5.9 Niagara scalability, pooling paragraph
- **VUL** · Hubert Nguyen, NVIDIA, GPU Gems ch 6, Vulcan, animation, blending and performance, undated web edition
- **Z** · Gasper Znoj, 80 Level, 2021-04-07, personal UE4 study, mesh, shader and challenges
- **S** · Soenke Seidel, 80 Level, 2021-01-21, personal Unity study, projectiles through smoke
- **I** · Daniel Ilett, 2020-03-11, Fire Frames, fragment shader and ramps
- **DEC** · three.js authors, DecalGeometry, constructor and corner warning
- **AL** · Bartosz Ciechanowski, 2019-07-24, Alpha Compositing, premultiplication, filtering and source-over
- **COL** · three.js authors, Color Management, input, working and output spaces
- **GPU** · three.js authors, WebGPURenderer manual, introduction and migration limitations
- **SH** · three.js authors, ShaderMaterial, opening limitation
- **WEB** · three.js authors, WebGLRenderer, output and info counters
- **INST** · three.js authors, InstancedMesh, opening
- **PT** · three.js authors, PointsMaterial, size
- **BL** · three.js authors, UnrealBloomPass, setup and threshold
- **MIT** · three.js authors, dev branch licence, copyright 2010–2026, notice clause
- **Q** · Forrest Sun and contributors, three.quarks repository, README usage and licence
- **QM** · Forrest Sun, three.quarks master licence, copyright 2019, notice clause
- **AND** · Android Developers, Frame Rate, stability scenarios 1 and 3
- **MD** · MDN contributors, 2026-10-31, WebGL best practices, memory, readback and back buffer
- **OFF** · Iain Cantlay, NVIDIA, GPU Gems 3 ch 23, off-screen rendering, edges and table 23-1, undated web edition
