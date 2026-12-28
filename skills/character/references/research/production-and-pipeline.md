# Character research: production and pipeline

Researched 2026-12-28. For a public `character` skill (game character models; solo/small team; any game genre; three.js in browser and phone; Blender; AI agents). Art style, appeal and personality are covered by a sibling note. Motion is out of scope.

**Files:** part 1 (this file, §1–6), `production-and-pipeline-2.md` (§7–13), `production-and-pipeline-3.md` (§14–22: genre notes, pixel art, voxel, pixelated 3D, PS1/N64/PS2/DC/GameCube, 2D families, extra checks and symptom rows, other engines). three.js and Blender are worked examples; the principles are meant to carry to other engines (§22).

**Source labels:** `[official]` vendor/tool documentation or official page · `[artist]` artist or studio breakdown · `[3rd]` third-party article or blog · `[inference]` my own judgement, not tested. Numbers without a source are untested starting values and say so.

Part 2 (systems, rig readiness, tools and licences, AI agents, checks, symptom table) is in `production-and-pipeline-2.md`.

---

## 1. Workflow with gates

The order below follows Blender Studio's split (approved concept and deformation tests first, then production model with topology, UVs, shape keys, cleanup) [official] <https://studio.blender.org/tools/artist-guide/asset-creation/modeling>, extended with silhouette and in-game gates [inference]. Do not start a stage before the previous gate passes.

| # | Stage | Output | Gate (pass when) |
|---|---|---|---|
| 0 | Brief | One page: role in the game, smallest on-screen height in px, camera angles actually used, what must be read from far (team, mood, item), skeleton it shares, budget row from §7 (part 2), style family | One sentence says who this is and what a player recognises in 1 second |
| 1 | References | Board: 3–5 style anchors, anatomy/animal photos, material close-ups, one "not this" image | Every visual decision can point at a reference. Use one core image as the centre and build around it [artist] <https://80.lv/articles/tips-tricks-for-character-artists> |
| 2 | Concept and turnaround | Front, side, back (3/4 optional) in a neutral pose, same height lines, orthographic; face and hand close-ups; palette with hex values; material callouts | Heights of head, shoulder, pelvis, knee match across views; hidden areas are designed, not left blank |
| 3 | Blockout | Primitives or voxel clay at real game scale, separate blobs for head, torso, pelvis, limbs, hands, feet, big costume masses | Proportions match the turnaround in overlay; the game camera already recognises it |
| 4 | Silhouette test | Flat black renders at game distance: front, side, 3/4, back, plus next to the rest of the cast | A person (or a model that was not told the name) can say which is which; no limb disappears into the torso |
| 5 | Sculpt or box model | Either high-poly sculpt (realistic, clay, creature) or direct low/mid-poly box model (low poly, toy, party) | Grey clay reads well under one key light; no symmetry or merge debris |
| 6 | Retopology / cleanup | Deforming mesh with joint and face loops (§3) | Deformation poses (§9, part 2) pass with a quick automatic skin, before texturing |
| 7 | UV | Seams hidden, texel density set, mirrored islands decided | Checker texture shows no visible stretch on face, hands, chest |
| 8 | Bake | Normal (tangent, +Y), AO, ID/colour | No cage spikes, seams or wavy shading at game distance |
| 9 | Texture | Base colour + optional roughness/normal/emissive, or palette/vertex colour | Reads with lights off (albedo only) and lights on; no painted directional shadow unless the style is unlit |
| 10 | Shading | Engine material, toon ramp/outline/matcap etc. | Looks right **in the engine**, not in Blender |
| 11 | Rig readiness | Named, scaled, applied transforms; skeleton, weights, sockets, face set | Checks in §12 (part 2) pass |
| 12 | In-game check | On the target phone, with the whole cast and UI | Frame time, readability and the review protocol in §12 (part 2) pass |

Practical rules:
- **Cheapest fix wins.** A proportion error fixed at stage 3 costs minutes; after retopology and texturing it costs the whole chain. [inference]
- **Deformation test before texture.** Retopology changes invalidate UVs, bakes and weights. [inference]
- **Route by style.** Low poly and party toys can skip sculpt, retopo and bake (stages 5–8 collapse into box modelling + palette UV). Clay and creatures usually need sculpt → retopo → bake. [inference]
- Fit armour and clothing in the pose the character will hold, not only in T-pose, when the concept shows strongly bent limbs; reuse the base skeleton without moving its bones [artist] <https://80.lv/articles/building-stylized-characters-for-games-tips-and-tricks>.
- Projecting the concept onto the model catches proportion errors early [artist] same URL.
- Blender Studio hands over helper shape keys (eyes closed, mouth open) so texturing and rigging can use them [official] <https://studio.blender.org/tools/artist-guide/asset-creation/modeling>.

### Concept and turnaround sheet, in detail [inference]
- Orthographic, no perspective, neutral light, flat colours, one scale bar. Perspective or a posed "beauty" image is for mood, not for modelling.
- Include what image models and concepts usually omit: back of head, underside of hat brim, inside of mouth, soles, how straps attach, where one garment goes under another.
- Check views against each other: draw horizontal guides; if the chin is at a different height in front and side, decide the truth before modelling.
- If the sheet is AI-generated, treat every view as a suggestion: views often disagree (strap changes shoulder, different buttons). Fix in the image or write the decision on the sheet.

---

## 2. Anatomy and form for non-artists

### Work big to small
Silhouette → main volumes (head, ribcage, pelvis as three solid masses with tilt) → limb tapers → landmarks → features → surface detail. If the big masses are wrong, detail cannot save it. [inference]

### Landmarks to place in any humanoid [inference unless labelled]
Crown, chin, neck pit (between collarbones), shoulder tip, nipple line / chest apex, rib bottom, navel, hip bone crest, crotch, knee cap, ankle bones (inner higher than outer), elbow point, wrist bone, knuckle arc, heel, ball of foot.

### Proportions
| Measure | Starting value | Source |
|---|---|---|
| Adult realistic height | ≈7.5–8 heads | common drawing convention [3rd] |
| Stylised game humanoid | 4–6 heads; party "bean/toy" 2–3 heads | [inference] |
| Eye line | about half way between crown and chin | [3rd] <https://www.thedrawingsource.com/proportions-of-the-face.html> |
| Head width at eyes | head about 5 eye widths, one eye between the eyes (realistic) | [3rd] same page |
| Hand length | ≈ chin to hairline | drawing convention, not verified against a source |
| Foot length | ≈ forearm length, about 1 head; undersized feet are a common error | [3rd]/convention |
| Elbow / wrist / fingertip | elbow about waist, wrist about crotch, fingertips mid-thigh | convention [inference] |
| Knee | about half way from hip joint to floor | [inference] |

Stylisation changes ratios but keeps the structure: a Blizzard character artist stresses studying anatomy to make better design decisions on stylised characters [artist] <https://80.lv/articles/004adk-talking-about-stylized-character-art/>. "It's stylised" does not excuse broken anatomy [inference].

### Forms non-artists miss [inference]
- **Side view:** the spine is an S; the head sits forward of the ribcage; the pelvis tilts; legs are not straight poles (thigh angles back, shin curves).
- **Front view:** knees are inside the hip joints; forearms angle out from the elbow with palms forward.
- **Limbs taper with offset bulges:** outer bulge higher than inner on calf and forearm. Uniform cylinders read as balloons.
- **Cross-sections are not circles:** wrist is flat-oval (and rotated 90° to the hand's plane relative to the elbow), ribcage is egg-shaped, shin has a flat front edge.
- **Shoulders** are a mass (deltoid) wrapping the joint, not a ball stuck on the side; the armpit has front and back folds (chest and back muscles).
- **Hard and soft:** mark bone points (elbow, knee, knuckle, cheekbone) slightly sharper, flesh softer. All-soft = plush; all-sharp = robot.
- Knuckles on the back of the hand read as tendons and bone ends; do not model tubes all the way to the wrist [artist] <https://80.lv/articles/anatomy-in-character-design>.

### Face (stylised or realistic)
- Head = skull ball + jaw wedge. Eye sockets are recesses; eyes are spheres **inside** them, lids wrap the sphere with thickness.
- Ears sit behind the midline, roughly between brow and nose base. [convention]
- The mouth sits on a curved "muzzle" (teeth cylinder), so seen from above it is strongly curved. A flat mouth is the most common amateur error. [inference]
- Nose has a bridge, tip and wings; nostril wing has its own angle [artist] <https://80.lv/articles/anatomy-in-character-design>.
- Give the neck thickness and let it enter the skull high at the back.

### Hands
- Palm is a curved, roughly square pad; finger bases follow an arc; middle finger longest; little finger base lowest.
- Thumb starts near the wrist, rotated about 90° to the other fingers, with its own muscle pad; the web between thumb and index stretches a lot [artist] <https://creativebloq.com/3d-world/how-sculpt-detailed-3d-hand-21410804>.
- Relaxed hand: fingers curl progressively more toward the little finger. Model a relaxed half-curl, not a flat rake. [inference]
- Stylised options: mitten + thumb (cheapest), 3 fingers + thumb (cartoon), full 5 (needed if hands hold or gesture in close-up). Thicker and shorter fingers survive low resolution; thin ones shimmer and clip. [inference]

### Feet
- Heel behind the ankle line, not under it; wedge shape; inner arch; big toe side straighter; sole flat with a slight roll at toe. Shoes: sole has thickness, toe lifts a little. [inference]

### Errors that make amateur models look wrong [inference]
1. Eyes too high and too flat on the face; eyeballs bulging because sockets are not recessed.
2. No neck, or a cylinder plugged into the chin.
3. Arms from the sides of a box; no clavicle or shoulder mass.
4. Uniform tube limbs; no wrist/ankle narrowing.
5. Hands far too small (realistic) or mittens with no thumb plane.
6. Feet under the centre of the leg, too short.
7. Straight vertical side view (no S-curve, no forward head).
8. Flat mouth and flat face plane.
9. Perfect symmetry in hair, costume and face; detail spread evenly everywhere instead of clustered with calm areas.
10. Every edge equally bevelled or equally soft.

Animals: find the real joints first. A "backward knee" is the ankle; the true knee is high near the body. Keep ribcage and pelvis masses; paws have a thumb-like dewclaw and toe pads. [inference]

---

## 3. Topology for deformation

Automatic remeshers generally do not produce deformation-ready topology; Blender's manual says loops must follow the form and be made manually, and that voxel remesh must not be used for meshes that deform [official] <https://docs.blender.org/manual/en/latest/modeling/meshes/retopology.html>.

| Area | What to build | Source |
|---|---|---|
| Eyes | Concentric rings following the lid opening, enough segments for a smooth blink (8–16 around for low/mid poly) | concentric rings and muscle-following loops: [official, Autodesk] <https://download.autodesk.com/global/docs/softimage2014/en_us/files/face_modeling_ModelingtheHead.htm>; counts [inference] |
| Mouth | Concentric rings around the lips, a loop along the nose-to-mouth fold, matching vertices upper/lower, mouth bag behind | loops follow the face muscles (same Autodesk page); ring layout and rest [inference] |
| Shoulders | 3–4 loops around the joint, one along the front/back deltoid boundary, extra resolution toward the armpit; 5–6 for extreme poses | [3rd] <https://truetech.dev/games-development/services/3d-modeling/creating-proper-topology-for-graphics-deformations.html> |
| Elbow | 2–3 loops (3rd source gives 2–4), more on the outside, fanned so the inner side does not crush | [3rd] <https://rigmatik.com/blog/polycount-and-topology>, truetech above |
| Knee | Same as elbow; extra geometry behind the knee for squats (one source says 4–6 loops) | [3rd] truetech |
| Hips / crotch | Loop along the leg crease (groin line) and under the buttock, not a horizontal cylinder cut | [inference] |
| Fingers | 2–3 loops per knuckle; supporting loops on both sides of the joint, never only one on the joint line | [3rd] <https://www.tripo3d.ai/blog/explore/smart-mesh-topology-for-hands-fingers-low-poly> (vendor blog) |
| Wrist / ankle / neck / waist | At least 3 rings to spread twist | [inference] |

Comparative layouts for shoulders, limbs, faces: Polycount wiki image collections <https://wiki.polycount.com/wiki/ShoulderTopology>, <https://wiki.polycount.com/wiki/FaceTopology>, <https://wiki.polycount.com/wiki/Limb_Topology> [artist]. The shoulder page also shows that the clavicle, not only the upper arm, lifts the arm.

### Triangles and poles [inference unless labelled]
- The GPU draws triangles only; glTF export converts quads and n-gons automatically [official] <https://docs.blender.org/manual/en/latest/addons/scene_gltf2.html>. Quads are an authoring aid, not a runtime requirement.
- Safe triangle places: under arm, inside of thigh, under chin, top of head under hair, flat back areas, hidden under clothing.
- Avoid: across a bend axis, lid and lip rings, silhouette edges that curve.
- Keep poles (5+ edges) off joints and off the eye/mouth rings; place on flat, non-bending surface [3rd] rigmatik.
- Where diagonal direction matters (knee, elbow, cheek, stylised flat faces), **triangulate in Blender before export** so the engine cannot choose differently from your preview, and so the bake and the game agree.

### When messy topology is acceptable [inference]
- Rigid parts parented to one bone (helmet, armour plate, horns, eyeball, teeth, most accessories).
- Static busts, menu statues, props.
- Beans and toys that only squash, scale or bend gently with a few bones.
- Flat-colour or unlit styles with no normal map, viewed small.
- Not acceptable: faces with blend shapes, shoulders/hips of a humanoid that raises arms or sits, anything that will need LOD or UV editing later.
- Messy but **dense and even** deforms tolerably; messy and uneven (long slivers) does not.

### Normals and shading artefacts
- Flat-shaded edges and UV seams split vertices in glTF, raising vertex count [official] scene_gltf2 page above.
- Set smooth/sharp deliberately (sharp edges or angle-based). Fully smooth low-poly boxes look like inflated pillows; bevel + weighted normals keeps flats flat. [inference]
- Pinched star shading = pole on a curved area or long thin triangles. Dark patch = flipped face normals or duplicate vertices (Merge by Distance, Recalculate Outside). Blender Studio's delivery list: merge doubles, consistent face orientation [official] Blender Studio modeling page.
- Custom normals can be copied from a smooth proxy (sphere, capsule) with the Data Transfer modifier [official] <https://docs.blender.org/manual/en/latest/modeling/modifiers/modify/data_transfer.html> — the standard trick for clean anime faces and soft foliage-like hair masses.
- After mirroring, check the centre seam for a hard line; enable clipping/merge.

### UV and bake essentials
- Tangent-space normal maps keep working on deforming characters; bake "Selected to Active" with cage or extrusion; keep a margin around islands so mipmaps do not bleed seams [official] <https://docs.blender.org/manual/en/latest/render/cycles/baking.html>.
- glTF expects tangent-space, +Y up (Blender's default swizzle), image set to Non-Color, through a Normal Map node [official] scene_gltf2 page.
- UV seams: inner arm, inner leg, back of head under hair, garment seams. Larger texel density on face; hidden areas reduced or removed [official] Blender Studio modeling page.
- Mirroring halves of body UVs saves texture but mirrors every mole and highlight; keep the face unmirrored if you paint asymmetry. [inference]
- UDIM is not part of glTF; the exporter splits tiles into separate images [official] scene_gltf2.
- Bake troubleshooting [inference]: spikes at hard edges → split UVs at hard edges and use a cage; fingers baking onto each other → explode or bake parts separately; wavy shading → low poly too far from high poly; diamond patterns → triangulate before baking.

---

## 4. Eyes, mouths, teeth, brows, face set-ups

### Choose the face system first
| System | How it works | Good for | Weak at | Export |
|---|---|---|---|---|
| Painted face, static | Part of the base texture | Far camera, masks, dolls | No life | Trivial |
| **Texture atlas swap** | Eyes/mouth cells in an atlas; code shifts UV offset | Party, comedy, low poly, phones | In-betweens, volume in profile | Texture exports; swapping logic is engine code |
| Flat decal meshes | Separate planes/shells floating on the head for eyes, mouth, brows | Toy/bean styles, big cartoon eyes, sliding features | Z-fighting, profile view, must follow head skin | Meshes export; texture offsets driven in code |
| Geometry parts + bones | Eyeballs, jaw, lids, brows on bones | Low-mid poly with expressive eyes; cheap on GPU | Soft lip shapes | Skins and bones export |
| Blend shapes (morph targets) | Vertex offsets per expression | Anime, stylised/realistic faces in close-up | Vertex memory, authoring time, LODs | glTF morph targets; names in `extras.targetNames`, read by three.js |
| Mixed (usual best) | Bones for eyeballs/jaw, few morphs or atlas for mouth/brows | Most small-team games | Two systems to sync | Both |

- The atlas approach (small grid: neutral, happy, scared, angry, knocked-out; closed/half/open mouth driven by voice volume; a blink cell) can live inside the palette texture so the character stays one material [3rd] <https://savedpixel.com/blog/friendslop-art-style-blender-guide/>.
- VRM 1.0 shows a clean standard layer: named expressions (`happy, angry, sad, relaxed, surprised, aa ih ou ee oh, blink, blinkLeft, blinkRight, lookUp/Down/Left/Right, neutral`) that can bind morph targets, material colour or **texture transform**, with override rules so emotion, blink and lip sync do not fight; gaze can be bone- or expression-driven [official] <https://github.com/vrm-c/vrm-specification/blob/master/specification/VRMC_vrm-1.0/expressions.md>, <https://github.com/vrm-c/vrm-specification/blob/master/specification/VRMC_vrm-1.0/lookAt.md>. Use these names even without VRM [inference]. Note its lookAt assumes both eyes turn the same way (no cross-eyes).
- In three.js, per-character face swaps need the face texture cloned (`texture.clone()` shares the image, keeps its own `offset`) or an instance attribute; otherwise every character blinks together [inference]. glTF texture transforms are `KHR_texture_transform`, exported from a Mapping node [official] Blender scene_gltf2 page. Animating material values from Blender is only possible through the experimental Animation Pointer export [official] same page, so drive swaps in code.

### Eyes
- **Geometry:** sphere (or flattened dome) in a socket with lids that wrap it with thickness. For gaze, one bone per eye or a UV offset of the iris. [inference]
- **Flat cartoon:** slightly curved disc for sclera + iris/pupil decal that slides; lid as a separate shape that scales down. [inference]
- **Dead-eye fixes** (all [inference]): a fixed or view-based highlight; iris touching or slightly covered by upper lid; dark gradient at top of sclera (lid shadow); sclera not pure white; pupils converging on a real target; blink and saccades (see the animation skill).
- **Shine:** painted dot (cheapest), a tiny emissive quad, or a matcap on the eye only. In three.js use `MeshBasicMaterial` for the eye so shadows never black it out. [inference]

### Mouth, teeth, tongue
- A mouth that opens needs a **mouth bag** (inward cavity), an upper teeth row fixed to the head, a lower row and tongue fixed to the jaw. Stylised teeth: one solid U-shaped strip each, no individual teeth unless close-up. [inference]; low-poly teeth examples in the Polycount FaceTopology gallery [artist].
- Make the inside dark warm, unlit or very low light so it does not glow. [inference]
- Mouth corners carry emotion; give them their own vertices. [inference]
- Mouth options for toys: decal mouth shapes, a jaw-hinge "puppet" split (very readable and cheap).

### Brows
- Separate meshes or decals that can move **in front of** hair and eyes are the cheapest strong acting tool in stylised characters. Two bones per brow or morphs `browInnerUp`, `browDown`. [inference]

### Blend shape discipline [inference]
- Author on final topology; apply all modifiers **before** adding shape keys (Blender cannot apply most modifiers on a mesh with shape keys).
- Keep face as a separate primitive so morphs cost only face vertices.
- Enable "Shape Key Normals" only if shading needs it; it grows the file [official option] scene_gltf2 page.
- Export check: names present in `mesh.morphTargetDictionary`.

---

## 5. Hair, fur, clothing, accessories

### Hair
| Method | Look | Cost | Use |
|---|---|---|---|
| Solid shape (one sculpted mass) | Toy, clay, low poly | Lowest, no alpha | Default for party/comedy and phones |
| Clumps/locks (tapered closed meshes) | Stylised, anime, claymation | Low-medium, opaque | Best stylised quality per cost |
| Cards with alpha | Realistic, soft | Overdraw and sorting | Desktop/PC, close-ups |
| Strands | Film-like | Too heavy for browser/phone | Avoid |

- Stylised hair reads through large sweeping masses and silhouette; design 5–12 big clumps with varied size before any strand detail [inference; consistent with 3rd search findings].
- Cards workflow: block out → make a few clump textures (dense, medium, flyaway) → bake atlas with alpha, root-tip gradient, depth → place inside-out: scalp texture and wide dense cards first, thinner over them, flyaways last [3rd] <https://artheroes.mrnunez.com/blogs/news/hair-cards-for-games-complete-workflow>.
- In three.js prefer `alphaTest` (or alpha-to-coverage with MSAA) over blended transparency to avoid sorting errors; glTF "mask" mode in Blender needs a Math node rounding alpha [official] scene_gltf2 page; rest [inference].
- Anime hair shading: transfer smooth normals from a proxy shell (Data Transfer) so clumps shade as one mass; paint the "angel ring" highlight or do it in shader. [inference]
- Motion: chains of bones with springs (three-vrm has spring bones, MIT; see animation skill).

### Fur
| Method | How | Notes |
|---|---|---|
| Texture only | Painted strokes, normal map, tufts in the silhouette mesh | Best default for animals on phones |
| Silhouette tufts + cards | A few modelled or alpha tufts on cheeks, chest, tail, elbows | Cheap, strong |
| Shells | Draw the mesh many times, pushed along normals with a noise alpha | Each shell is a full skinned draw; edges show layering when viewed side-on, so add fins [official/paper] Lengyel et al. <https://people.csail.mit.edu/ericchan/bib/pdf/p227-lengyel.pdf>, NVIDIA <https://developer.download.nvidia.com/SDK/10.5/direct3d/Source/Fur/doc/FurShellsAndFins.pdf> (search summary only, PDFs not read in full) |

three.js: no official fur material found; a community shells+fins demo exists <https://piellardj.github.io/fur-threejs/readme> [3rd, not opened]. For instanced shells on a skinned character write a small shader patch and cap shells at 8–16 on phones [inference, untested]. Shells do not travel through glTF; export only the base mesh, a length/density mask (vertex colour or texture) and build the effect in the engine.

### Plush and felt
Soft rounded forms, visible seams (raised or painted stitch lines following how fabric would be cut), slight puckering at seams, button or embroidered eyes, fuzz via sheen and a fine normal map, and a few stray fibres only in close-up. [inference]

### Clothing
- **Give it thickness at edges**: an inward lip on cuffs, collars, hems (Solidify modifier, then delete inner faces that are never seen). Zero-thickness edges read as paper. Blender Studio uses Solidify and Mirror in blocking [official] modeling page; the rest [inference].
- **Folds** come from tension points: armpit, inner elbow, waist, crotch, back of knee, where a belt cinches. Model 2–4 big folds; paint/bake the small ones. Never scatter evenly. [inference]
- **Layer order** and clearances: design which layer is outer; keep a small gap; copy skin weights from the body to the garment (Data Transfer of vertex groups) so they move together [official modifier] data_transfer page; method [inference].
- **Hidden-body removal:** delete body faces fully covered by clothing (saves triangles, stops poke-through). For modular outfits, keep the body split into regions (head, torso, upper arm, hand, legs, feet) and hide regions per outfit, or use a per-vertex mask. [inference]
- Long coats and skirts: split front/back panels and give them 1–3 spring bones; test sitting. [inference]

### Accessories and sockets
- Rigid accessories: separate object, origin at the attach point, parented to a named empty/bone socket (`socket_hand_r`, `socket_head`, `socket_back`, `socket_mouth`). Custom properties export as glTF `extras` and arrive in three.js `userData` [official] scene_gltf2 page + GLTFLoader source.
- Model the grip around the hand pose that will hold it; decide the socket transform once per skeleton.
- Hats need a hair policy: hide hair region, swap to "hat hair", or design hats to sit on top. [inference]

---

## 6. Texturing and materials

### What survives glTF (Blender → three.js)
glTF core: base colour, metallic, roughness, occlusion, tangent-space normal (+Y), emissive; plus unlit. Extensions written by Blender's exporter include clearcoat, transmission, sheen, specular, anisotropy, IOR, volume, emissive strength, variants, texture transform [official] <https://docs.blender.org/manual/en/latest/addons/scene_gltf2.html>. three.js GLTFLoader source handles those plus iridescence, diffuse roughness, unlit, meshopt, Draco, KTX2 [official] <https://github.com/mrdoob/three.js/blob/dev/examples/jsm/loaders/GLTFLoader.js>.

**Does not survive:** procedural node textures (bake them), colour ramps, toon BSDF, subsurface setup, outlines, modifiers not applied, drivers, curves/hair objects (convert to mesh) [official for non-mesh data and supported set; the list of examples is inference].

| Look | Blender | three.js | Survives glTF | Rebuild in engine |
|---|---|---|---|---|
| **PBR** | Principled + baked maps | `MeshStandardMaterial` (auto from glTF) | Yes | Lights and environment map (without one, PBR looks flat or plastic) |
| **Hand-painted / unlit** | Texture paint; export unlit node set-up | `MeshBasicMaterial` via `KHR_materials_unlit` | Yes | Nothing |
| **Palette / gradient atlas** | UVs collapsed onto swatches or vertical gradients | Same material for all; nearest or linear filtering | Yes | Recolour by UV offset or swapped palette |
| **Vertex colour** | Colour attribute used as Base Color multiplier | `vertexColors` set by loader | Yes (COLOR_0; export modes Material/Active/Name) | Masks in extra channels need custom shader |
| **Toon ramp** | Shader-to-RGB preview (EEVEE) only | `MeshToonMaterial` + small `gradientMap` with `NearestFilter` | Textures only | Replace material after load |
| **Outline** | Solidify with flipped normals preview | Inverted-hull second skinned mesh, `OutlineEffect`, or a post/outline pass | No (unless you export the hull, doubling verts) | Yes |
| **Edited anime normals** | Data Transfer from proxy / custom normals | Read from mesh normals | Normals export | Toon shader must use mesh normals; check morph normals |
| **Face shadow map** | Paint threshold texture | Custom shader comparing light yaw to texture | Texture only if stored in a used slot; load separately | Yes |
| **Matcap** | Viewport matcap for preview | `MeshMatcapMaterial` + matcap image | No | Yes; lighting is fixed to the camera |
| **Rim light** | Fresnel preview | `onBeforeCompile` or node material Fresnel term, or a back light | No | Yes |
| **Subsurface approximation** | Cycles SSS (not exportable) | Warm shadow tint, wrap lighting, painted thickness, emissive-ish ears | No | Yes, or bake warmth into albedo |
| **Clay** | Voxel sculpt, smudged forms, fingerprint normal + roughness noise | Standard material, high roughness, tiling detail normal | Baked maps yes; procedural no | Stepped animation, subtle normal "boil" |
| **Felt/plush** | Principled sheen + fine normal | `MeshPhysicalMaterial` sheen | Yes (`KHR_materials_sheen`) | Phone: fake with rim term instead (Physical costs more) |
| **Gloss toy plastic/vinyl** | Low roughness, clearcoat | Physical clearcoat | Yes | Environment map; matcap as cheap option |

Three.js outline choices [official docs] <https://threejs.org/docs/pages/OutlineEffect.html>, <https://threejs.org/docs/pages/ToonOutlinePassNode.html> (WebGPU/node renderer). `gradientMap` needs `NearestFilter` [official] <https://threejs.org/docs/pages/MeshToonMaterial.html>.

For VRM-style toon (lit colour + shade colour, shade threshold and softness, matcap/rim, world- or screen-space outline width), `@pixiv/three-vrm-materials-mtoon` loads MToon in three.js, including a WebGPU node version [official] <https://github.com/pixiv/three-vrm/tree/dev/packages/three-vrm-materials-mtoon>, <https://vrm.dev/en/univrm/shaders/shader_mtoon/>.

### Anime toon facts
- Cel shading is binary lit/unlit, so tiny normal errors become large blotches; Arc System Works controls normals by hand, especially faces; outlines use the inverted hull [artist/studio] GDC 2015 <https://gdcvault.com/play/1022031/GuiltyGearXrd-s-Art-Style-The> (search summary; video not watched).
- Arc System Works' own lecture compares post-process outlines (constant screen load, can draw intersections, hard to tune per part) with inverted hull (duplicate, flipped, inflated mesh; fine per-vertex control) and states they use the hull in their fighting games [artist/studio] <https://docswell.com/s/ASW_Academy/5LVY67-GG-Toonline-Eng>.
- Store outline width per vertex in a vertex colour channel: thin at face features and finger tips, zero inside mouth. [inference, widely practised]
- Hard-edged low-poly splits normals and the hull breaks open at corners; push along a separate smoothed normal attribute. [inference]

### Texturing method, any style [inference]
1. Block flat local colours first; limit palette (3 main + 1 accent per character).
2. Value check in greyscale: face and hands must separate from the body.
3. Add ambient occlusion softly; a gentle vertical gradient (darker feet, lighter head) grounds the figure.
4. Variation in roughness before variation in colour (PBR).
5. Detail density follows importance: face > hands > chest emblem > the rest. Calm areas are part of the design.
6. For lit materials, do not paint directional light or cast shadows into albedo; for unlit, you may, from one agreed direction across the whole cast.
7. Check at final pixel size; delete detail that becomes noise.
8. Skin is not one colour: warmer at cheeks, nose, ears, knuckles, knees; cooler around jaw/eye sockets. Roughness around 0.5–0.7 with oilier nose/forehead avoids plastic (starting value).
