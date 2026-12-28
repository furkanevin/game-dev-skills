# Character research: production and pipeline, part 2

Researched 2026-12-28. Part 1 (workflow, anatomy, topology, face, hair/clothing, materials) is in `production-and-pipeline.md`.

**Labels:** `[official]` · `[artist]` artist/studio breakdown · `[3rd]` third-party · `[inference]` my judgement, untested. **All licence notes are research notes, not legal advice.**

---

## 7. Budgets

### Published figures
| Platform (as read 2026-12-28) | Figure | Source |
|---|---|---|
| VRChat **mobile** avatar, ranks Excellent / Good / Medium / Poor | Triangles 7,500 / 10,000 / 15,000 / 20,000; texture memory 10 / 18 / 25 / 40 MB; skinned meshes 1/1/2/2; material slots 1/1/2/4; bones 75/90/150/150 | [official] <https://creators.vrchat.com/avatars/avatar-performance-ranking-system/> |
| VRChat mobile advice | under 10,000 triangles per avatar; avoid textures over 1k; world about 250,000 triangles | [official] <https://creators.vrchat.com/platforms/android/quest-content-optimization/> |
| VRChat **PC** avatar, Excellent / Good–Poor | triangles 32,000 / 70,000; texture memory 40 MB up to 150 MB; material slots 4–32; bones 75–400 | [official] ranking page |
| Roblox | ≤ 20,000 triangles per mesh; ≤ 4 bone influences per vertex; no zero-thickness geometry; no influences on root | [official] <https://create.roblox.com/docs/art/modeling/specifications> |
| Quaternius Universal Base Characters | ≈13k triangles average | [official vendor page] <https://quaternius.com/packs/universalbasecharacters.html> |
| KayKit Adventurers | one 1024 gradient atlas, can go down to 128 | [official vendor page] <https://kaylousberg.itch.io/kaykit-adventurers> |

No official budget for "a three.js game on a phone browser" was found.

### Starting budgets (estimates, [inference], test on your weakest phone)
| | Phone browser | Desktop browser | PC build |
|---|---|---|---|
| Triangles, main character | 3–10k | 10–30k | 30–80k |
| Triangles, crowd/far | 0.8–3k | 3–8k | 8–20k |
| All characters on screen | ≤ 100k | ≤ 500k | 1–3M |
| Characters animating at once | 4–10 full; more via LOD/instancing | 10–30 | 50+ with LOD |
| Draw calls per character | 1 (2 with outline); max 3 | 2–5 | 3–10 |
| Scene draw calls | ≤ 100–150 | ≤ 300–500 | thousands |
| Texture per character | 512 (palette 128–256); 1024 for hero | 1024–2048 | 2048–4096 |
| Bones | 25–50 (≤ 75) | 50–90 | 80–200 |
| Influences per vertex | 4 | 4 | 4–8 |
| Face shapes per head | 0–15 | 15–52 | as needed |
| LODs | 2 (1 if ≤ 5k) | 2–3 | 3–4 |
| GLB per character (no clips) | 0.3–2 MB | 1–5 MB | n/a |

### Technical facts that shape budgets
- three.js skinning reads only `JOINTS_0`/`WEIGHTS_0`, i.e. 4 influences [official source] <https://github.com/mrdoob/three.js/blob/dev/examples/jsm/loaders/GLTFLoader.js>. Blender's exporter warns that values other than 4 or 8 may display wrongly [official] <https://docs.blender.org/manual/en/latest/addons/scene_gltf2.html>.
- Each material = one primitive = one draw call; shadows and outlines draw the character again. [inference; VRChat states extra materials cost draw calls, official]
- Skinned characters do not batch with each other by default in three.js. [inference]
- GPU memory, not file size, is what kills phones: a 2048² RGBA with mips ≈ 22 MB; 1024² ≈ 5.6 MB; 512² ≈ 1.4 MB (arithmetic). KTX2/Basis stays compressed on the GPU [official] <https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/WebGL_best_practices>.
- LOD: `THREE.LOD` switches by distance with hysteresis (the current docs also describe a crossfade option) [official] <https://threejs.org/docs/pages/LOD.html>. Keep the same skeleton; drop fingers, face shapes and outline first; simplify with Decimate and fix joints by hand. [inference]
- Measure with `renderer.info.render` (calls, triangles) on the device. [inference]

---

## 8. Character systems

Everything here is [inference] unless labelled.

### Shared skeleton and base mesh
- One skeleton: same bone names, hierarchy, rest pose and roll. A studio example: a character artist kept the team's base skeleton without moving any bone, so animation work was reused [artist] <https://80.lv/articles/building-stylized-characters-for-games-tips-and-tricks>.
- One base mesh per body class with fixed vertex order, so morphs, UVs and weights transfer.
- Ready base options: MPFB (CC0 assets), Quaternius base characters (CC0, rigged, hairstyles, humanoid rig).

### Modular parts
- Slots: head, hair, hat, face accessory, torso, arms/hands, legs, feet, back.
- All parts skinned to the same armature; cut lines at places hidden by clothing edges (collar, sleeve, waistband, boot top); duplicate seam vertices keep identical positions, normals and weights.
- Combine at load time into one SkinnedMesh with one atlas when draw calls matter (`BufferGeometryUtils.mergeGeometries` with a shared skeleton); keep separate if swapping during play.
- Hide body regions under garments.

### Cosmetics and colour variants
- Palette row per player colour: UV offset or tiny per-character texture; dedicate one palette zone to the "player colour" so it is readable [3rd] <https://savedpixel.com/blog/friendslop-art-style-blender-guide/>.
- Alternative: mask texture (R = primary, G = secondary, B = trim) tinted in the shader.
- Do not let cosmetics destroy identity: protect the head silhouette zone and player colour area; define a clearance volume hats and backpacks may not exceed.
- glTF has `KHR_materials_variants` (exporter and three.js plugin ecosystem support it) [official] Blender page; usually palette swapping is simpler in code.

### Body variation
- Morphs on the base (heavy, thin, tall) applied **before export** produce separate meshes on one skeleton; runtime bone scaling is cheaper but breaks contacts and can shear non-uniformly scaled children.
- Keep 2–3 body classes (small, standard, large). Each extra class multiplies clothing fitting and contact animation.
- Uniform scale ±5–10% per character is nearly free variety.

### Making a cast distinct cheaply (ordered by value)
1. Head silhouette: hair, hat, ears, horns.
2. Body proportion: one very round, one long, one square.
3. One unique large prop or garment.
4. Colour identity with value contrast (check in greyscale and colour-blind simulation).
5. Face: eye size/spacing, brow shape, mouth.
6. Idle posture and one signature fidget (animation skill).

---

## 9. Rig readiness

### Neutral pose
| Pose | Use when |
|---|---|
| A-pose (arms about 30–45° down) | Default for stylised humanoids whose arms mostly hang or gesture at chest height: less shoulder collapse at rest |
| T-pose | Required by some retargeting tools and libraries (Mixamo, VRM humanoid) or arms often raised |
| Model pose = seated/crouched variant | Characters that only ever sit |

Always: elbows and knees very slightly bent in the correct direction, fingers relaxed and slightly apart, palms consistent (down in T, inward/back in A), feet forward and shoulder width, eyes open, mouth closed (or slightly open with morphs built from it). [inference] The pose debate is collected on Polycount [artist] <https://wiki.polycount.com/wiki/ShoulderTopology>.

### Joint placement [inference]
- Place joints at the anatomical centre of rotation seen from two views, not at the surface: knee slightly to the back of centre line front-view aligned, elbow toward the back, hip joint high and inside the pelvis (not at the leg crease), shoulder inside the deltoid with a clavicle bone starting near the sternum, wrist where the palm begins, three finger joints following the knuckle arc, thumb base near the wrist.
- Orient roll consistently; test by bending each joint 90° on a single axis.
- Head bone at the skull base, not the head centre.

### Weights and twist
- ≤ 4 influences, normalised, no unweighted vertices, no root weights [official for Roblox] modeling specifications; the rest general.
- Rigid parts: weight 1.0 to one bone.
- Twist bones: one in the forearm and one in the upper arm (also thigh if legs rotate a lot). Without them wrists "candy-wrap". Export them as ordinary bones; drive them in the game or bake them into clips (Blender constraints do not export; bake).
- Copy weights to clothing from the body (Data Transfer) [official] <https://docs.blender.org/manual/en/latest/modeling/modifiers/modify/data_transfer.html>.

### Deformation test poses (render each, front + side, clay)
1. Arms straight up. 2. Arms forward, crossed. 3. Hand behind head. 4. Elbow 140°. 5. Forearm twisted ±90°. 6. Fist, spread hand, pinch. 7. Deep squat / sitting. 8. One leg raised 90° forward and sideways. 9. Toe bend. 10. Torso twist 45°, bend forward 60°, side bend. 11. Head turn 70°, look up, look down. 12. Jaw open, blink, each expression at 1.0, then combinations (smile + jaw open).
Add the poses the game really uses. A bend test rendered before a model is accepted caught AI-generated models that looked fine in T-pose but tore when bent [3rd project log] <https://sir-fiendish.itch.io/roar-and-rise/devlog/1779242/dev-log-making-roar-and-rise-with-ai-agents-glass-box>.

### Scale, orientation, naming
- 1 unit = 1 m; apply rotation and scale (all bones and meshes at scale 1); origin between the feet on the floor. Roblox requires frozen transforms [official] modeling specifications.
- Face +Z in three.js terms: model facing −Y in Blender and export with +Y up [official option] scene_gltf2 page. Verify on first export.
- Names: `char_<name>`, `mesh_<part>`, bones `hips, spine, chest, neck, head, shoulder_L …`, sockets `socket_hand_R`; be consistent with left/right suffixes and check what the loader does to dots. [inference]
- Export only deform bones.

---

## 10. Sources and tools (checked 2026-12-28)

### Ready-made and base characters
| Source | Licence (official page) | Good for | Weak |
|---|---|---|---|
| Quaternius Universal Base Characters <https://quaternius.com/packs/universalbasecharacters.html> | CC0; partly free, source version paid via supporter credits | Rigged humanoid base, ≈13k tris, hair variants, glTF | Generic look |
| KayKit (Kay Lousberg) <https://kaylousberg.itch.io/kaykit-adventurers> | CC0; free tier plus paid extras (page: from USD 3.97–7.95) | Low-poly rigged cast with one gradient atlas, mobile-friendly | Recognisable style |
| Kenney <https://kenney.nl/support> | CC0 on asset pages, no attribution | Prototypes | Very simple |

Check every pack's own page; "CC0" for one pack says nothing about another.

### Character creators
| Tool | Licence / price | Good | Bad / cleanup |
|---|---|---|---|
| **MPFB2 / MakeHuman** (free Blender extension) <https://static.makehumancommunity.org/mpfb/faq/can_i_sell_models.html> | Core assets CC0; may sell models. Add-on code GPL. Third-party assets have their own licences | Parametric humans, good base topology, rigs, scriptable by agents | Generic faces; stylising needs work; high density for phones |
| **VRoid Studio** (free) <https://vroid.com/en/studio/guidelines> | Exported models may be used and sold commercially unless an item carries special terms; preset content is pixiv-licensed, **not CC0**; textures/hair you made are yours | Anime characters fast, VRM with expressions and spring bones | One house style; many materials and high hair triangle counts; reduce and atlas for phones [inference] |
| **Character Creator 5** (Reallusion) <https://www.reallusion.com/plan-and-pricing/individual/perpetual?product=cc> | Paid. Price **not verified on the official page** (a secondary article reports USD 299 perpetual, more for bundles). Content licences are tiered; export/game use needs the right tier <https://www.reallusion.com/license/content.html> (policy dated 2026-11-01) | Realistic/semi-realistic humans, facial set, AccuRIG | Realistic bias; heavy for web; per-asset licence care |
| **MetaHuman** <https://www.metahuman.com/license> | Part of the Unreal Engine licence: free under USD 1M revenue; may be used with any engine or software | Photoreal humans | Far too heavy for phone browser; wrong style for stylised games; read the AI-related FAQ before using with AI tools |

### Image-to-3D / text-to-3D
Common defects (all services, [3rd project logs + inference]): lumpy surfaces, closed mouth, fused fingers/hair/accessories, asymmetry, dense triangle soup, poor UVs, lighting baked into albedo, smeared unseen back, no usable rig or face set, inconsistent scale. A project log: raw models "arrive as lumpy, closed-mouth statues with no rig; most of the work is the middle step" (Sir_Fiendish, URL above).

| Service | Price (official page, 2026-12-28) | Commercial terms (official) | Notes |
|---|---|---|---|
| **Tripo** <https://www.tripo3d.ai/pricing> | Free 200 credits/mo; Pro USD 20/mo billed yearly (240/yr), 3,000 credits; Max USD 90/mo billed yearly, 25,000 credits; Team per seat | **Conflict.** Pricing page: Free = "Public Models · Non-Commercial Use". Terms (last updated 2026-11-13, §5.2.1) <https://www.tripo3d.ai/terms>: free outputs are public and the user waives rights so **anyone** may use them, including commercially. §5.2.2: paid outputs are yours, commercial use allowed, stays paid after cancelling; Tripo says it does not train on paid users' data. Practical rule: ship only paid-plan outputs | Retopology, multi-view input, part segmentation, MCP access. H3.5 preview reported [3rd] |
| **Meshy** <https://www.meshy.ai/pricing>, licence table <https://docs.meshy.ai/en/webapp/pricing> | Free 100 credits/mo; paid tiers shown in local currency with a seasonal sale, so USD list price not recorded. Image-to-3D 20 credits on Meshy 6/7.x | Free = **CC BY 4.0** (commercial with attribution, you own output). Paid = private, full commercial. The full Terms page showed a "last updated 1 January 2027" date and was not fully read | "Add Low-Poly" and quad-topology preview advertised; 7.5 reported current [3rd] |
| **Hyper3D Rodin** <https://hyper3d.ai/pricing> | Free previews (direct credits USD 1.5); Creator USD 30/mo (24 yearly), ≈60 models; Business USD 120/mo (96 yearly) with API | Terms <https://hyper3d.ai/legal/terms>: for Rodin outputs "we will not limit your use", subject to the agreement; no warranty of copyrightability. (ChatAvatar has different, restrictive terms.) Creator plan page lists "unlimited export and any use" | Multi-image input, smart low-poly, baked normals; Gen-2.5 reported [3rd] |
| **Hunyuan3D 2.1** (open weights) <https://huggingface.co/tencent/Hunyuan3D-2.1/blob/main/LICENSE> | Free to run; needs ≈10 GB VRAM shape, 21 GB texture <https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1> | Community licence **excludes EU, UK, South Korea**, applies to use of outputs too; extra licence above a user-count threshold | Avoid for a worldwide game. Newer hosted versions (3.x) reported [3rd]; their terms not read |
| **TRELLIS.2** (open, Microsoft) <https://github.com/microsoft/TRELLIS.2> | Free; needs a large GPU (24 GB reported) | Model and code MIT; some dependencies (nvdiffrast, nvdiffrec) have their own licences — check before commercial use | Handles open surfaces (clothing); card warns of small holes |
| **SF3D / Stable Fast 3D** <https://huggingface.co/stabilityai/stable-fast-3d> | Free weights | Free under USD 1M yearly revenue; enterprise licence above <https://stability.ai/license> | Fast, props more than characters [inference] |

Cleanup needed for any generated character: decide hero or prop → remove floating parts, fix holes, symmetrise → **retopologise** (or regenerate low-poly and fix joints by hand) → separate eyes, teeth, hair, accessories → new UVs → bake colour/normal → de-light albedo → rig to **your** skeleton → bend test.

### Retopology
| Tool | Licence / price | Character use |
|---|---|---|
| Blender Voxel / Quad (Quadriflow) | Free [official] <https://docs.blender.org/manual/en/latest/modeling/meshes/retopology.html> | Voxel for sculpt prep only; Quad gives even quads but loses data layers and does not build joint loops |
| Instant Meshes | Free, BSD-style <https://raw.githubusercontent.com/wjakob/instant-meshes/master/LICENSE.txt> | Static props, starting mesh |
| Quad Remesher (Exoside) | Paid; official price page did not load → **not verified** (USD 59.99 reported by a vendor blog) <https://exoside.com/quadremesher/quadremesher-buy/> | Best-regarded automatic base [3rd]; still hand-fix joints and face |
| Retopology onto a known base (wrap/shrinkwrap a clean template) | Free in Blender | Best route for humanoids: template already has loops, UVs, weights [inference] |

### Auto-rigging
| Tool | Licence | Notes |
|---|---|---|
| Mixamo <https://helpx.adobe.com/creative-cloud/faq/mixamo-faq.html> | Free; characters and animations royalty-free in commercial games | Bipedal humanoids only; keeps only last character. Redistribution of raw files: see the animation skill's caution |
| AccuRIG (Reallusion) | Reported free for personal/commercial [3rd]; official page not opened | Windows; humanoids |
| Rigify (bundled with Blender) | Free | Control rig is complex; export only deform bones, needs a clean-up script [inference] |
| UniRig <https://github.com/VAST-AI-Research/UniRig> | MIT reported [3rd search]; checkpoint/dataset terms not verified | Non-humanoids too; local GPU |
| Tripo / Meshy built-in rigging | Under their plans above; separate rig terms **not found** | Quick tests; inspect weights |

---

## 11. What AI agents can and cannot do

### Evidence
| Evidence | Finding | Source |
|---|---|---|
| Solo web developer, Claude, seven parallel agents modelling one character in Blender Python, outline-and-colour overlay scoring, 6–12 iterations per part | Front outline got close; fingers wrong, shape and texture simplistic, plastic material; **unscored qualities never improved**; not usable. A paid image-to-3D service gave the best result | [3rd project log] <https://jambostudiodev.itch.io/project-horde/devlog/1810451/3d-game-devlog-my-first-week-with-ai> |
| Dinosaur game: image sheets → Tripo → Claude-scripted Blender (merge, retopo, bake, rig) | Works as a repeatable scripted chain; bend test and two independent reviewer agents with an 8/10 gate; one remake stalled at about 5.5/10 (smeared UVs, intersecting knees) | [3rd project log] Sir_Fiendish, URL above |
| Anime base body: MPFB2 body + agent-built head, headless Blender 5.1 | Worked when instructions said where/how much/by what rule, with cross-section graphs, numeric checks and clay renders; naive full quad grid on face failed, concentric rings adopted; some eye-corner and edge-stretch issues remained | [artist/3rd] <https://zenn.dev/yy7613/articles/c150ef962ccc1f?locale=en> |
| BlenderWorld benchmark, 13 frontier models (Oct 2026) | Models follow broad instructions but struggle with fine 3D spatial coherence and accurate structure; visual feedback is not enough to repair it (second point from search summary) | [paper] <https://arxiv.org/abs/2610.23986> |
| 3DCodeBench (procedural modelling by code) | Failures mostly API mismatches; successful renders still show floating/disconnected parts; multi-turn refinement helps | [paper] <https://arxiv.org/abs/2606.01057> |
| Blender MCP ("MCP for Blender") | Agent writes Blender Python; tools include multi-view renders, scene info, calls to Tripo/Hunyuan/Rodin/Meshy, rigging | [official README] <https://github.com/ahujasid/blender-mcp> |

Note: several vendor blogs claim agents have "no visual feedback"; current tools do provide renders, so the real limit is judging and fixing form, not seeing.

### Reliable / unreliable [inference from the above]
**Reliable:** parametric and primitive-based shapes (toys, beans, low poly, props); driving MPFB; scripted cleanup (transforms, merge, normals, naming, weight limits, export); batch bakes and LODs; palette UVs; numeric checks; rendering review sheets; repeating a proven recipe across a cast.
**With supervision:** head modelling with explicit numeric rules; retopo of generated meshes; rig and weights (needs pose tests); shader code in three.js; concept and turnaround image generation (views drift).
**Unreliable:** freehand organic sculpting, hands, appealing faces "by eye", judging their own output, clean deformation topology from nothing, matching a 2D image in depth.

### Working rules for an agent-driven pipeline [inference; first three echo the logs]
1. The person approves concept sheet, blockout and first textured result.
2. Every quality you care about needs a check or a reviewer; unscored things stay bad.
3. Builder never grades itself; separate reviewer with a fixed rubric; after two failed rounds change method, not numbers.
4. Scripts and config files, not click-by-click edits: rerunnable, diffable. Version .blend/.glb before bulk jobs.
5. Give measurements (heights, ratios, cross-sections), not adjectives.
6. Render multi-view clay + wireframe after every change.
7. Keep a licence ledger per asset.

### Recommended route per style [inference]
| Style | Route | Human effort goes to |
|---|---|---|
| Low poly / party toy | Agent code-builds or box-models parts on a shared skeleton; palette atlas; face atlas; flat or toon | Proportions and silhouettes of the cast |
| Anime | VRoid (fast) or MPFB body + authored head; edited normals; MToon; VRM expression names | Face, hair shapes |
| Animal / creature | Turnaround sheet → image-to-3D → scripted retopo/bake → custom rig; fur as texture + tufts | Joints, mouth, silhouette |
| Plush | Code/box-modelled rounded forms, seams, sheen or rim, button eyes; few bones | Material and seam placement |
| Low-poly horror / retro (PS1) | Box model, 128–256 textures, nearest filtering, no mipmaps where intended, vertex lighting/snap in shader; affine-warp look is a shader | Texture painting |
| Clay | Sculpt/voxel remesh masses (agent can blob primitives + remesh) → simplified retopo → fingerprint normal, high roughness, stepped poses | Hand-made irregularity |
| Semi-realistic | Creator tool or generator as base → manual retopo/bake → PBR; expect the most artist time; avoid on phone web if possible | Everything visible on the face |

---

## 12. Checks

### Automated (Blender Python or glTF script). Thresholds are **starting values, untested** [inference]
| # | Check | How | Fail when (start) |
|---|---|---|---|
| 1 | Triangle count | evaluated mesh / glTF indices | above the §7 row |
| 2 | Draw calls | primitives × passes; `renderer.info` | > 3 per phone character |
| 3 | Materials | count | > 2 (phone) |
| 4 | Texture size / GPU memory | image dims | > 1024 (phone); total > 10–20 MB |
| 5 | Non-power-of-two / missing mips | dims, sampler | NPOT on KTX2 pipeline |
| 6 | Unapplied transforms | object scale/rotation | scale ≠ 1 ± 0.001 |
| 7 | Height and origin | bounds | outside spec ±5%; min Y ≠ 0 ± 1 cm |
| 8 | Non-manifold / holes | bmesh edges | any unintended |
| 9 | Duplicate vertices | merge-by-distance dry run | any at 0.1 mm (ignore UV/normal splits) |
| 10 | Zero-area / sliver faces | area, aspect | area ≈ 0; aspect > 20:1 in deform areas |
| 11 | Flipped normals | signed volume / ray test | any |
| 12 | Loose/floating parts | connected components | unexpected island count; tiny islands |
| 13 | Interpenetration at rest | BVH overlap body vs clothes | visible overlaps |
| 14 | UV | missing, out of 0–1, overlaps (unless mirrored by design) | any unplanned |
| 15 | Texel density spread | 3D area / UV area | face lower than body; > 4× outliers |
| 16 | Bones | count, names against canonical list | missing/extra/renamed |
| 17 | Influences | per vertex | > 4; weight sum ≠ 1 ± 0.01; unweighted |
| 18 | Symmetry of rest skeleton | L/R mirrored positions | > 2 mm |
| 19 | Morph targets | names present, non-empty, count | missing name; delta all zero |
| 20 | Deformation volume | cross-section circumference at joint, posed vs rest | loses > 25% |
| 21 | Self-intersection in test poses | BVH overlap | new overlaps beyond rest |
| 22 | Albedo values | pixel histogram | large areas < 30 or > 240 sRGB (PBR); strong top-to-bottom gradient suggests baked light |
| 23 | Silhouette distinctness | IoU of black renders between cast members | IoU > 0.85 |
| 24 | Glow/metal mistakes | material factors | metalness > 0 on skin/cloth; emissive unintended |
| 25 | glTF validity | Khronos glTF validator | any error |
| 26 | File size | bytes | above §7 |
| 27 | Round trip | load exported GLB in engine, compare bounds, bones, morph names | mismatch |

Run each new check against a known-bad model first; if it does not fail, it is useless.

### Visual review protocol [inference]
1. **Turntable**: 8 angles, neutral grey background, orthographic-like long lens.
2. **Silhouette**: flat black, game camera, whole cast side by side.
3. **Grey clay**: one material, one key light: forms only.
4. **Wireframe** on joints and face.
5. **Albedo only** and **lit** views.
6. **Gameplay distance** with real background, UI and lights.
7. **Phone size**: screenshot at real pixel height, viewed on the phone, not zoomed; also greyscale.
8. **Expression sheet** (all face states) and **extreme-pose sheet** (§9).
9. **Side by side against the reference** at the same angle and height; overlay outlines.
10. Describe what is visible before judging; list faults largest to smallest; a reviewer without the brief names the character type and mood; the user gives the final score.

---

## 13. Symptom → cause → fix

[inference] throughout; rows touching tools follow the sources cited above.

| Symptom | Likely cause | Fix |
|---|---|---|
| Plastic-looking skin | Uniform colour and low uniform roughness | Vary hue (warm extremities), roughness 0.5–0.7 with variation, warm shadow tint |
| Skin looks grey/dead | Neutral or cool ambient, desaturated albedo | Warmer, more saturated shadows; check colour space (albedo sRGB) |
| Flat/black PBR in three.js | No environment map or lights | Add environment (PMREM) and key light, or use unlit/toon |
| Washed-out or too dark textures | Wrong colour space | sRGB for colour maps, none for data maps |
| Dead eyes | No highlight, iris floating in white, both eyes parallel | Highlight, lid overlaps iris, converge on a target, blink |
| Staring/shocked look | Full iris ring visible, no upper lid | Lower lid to cover top of iris |
| Eyes pop out of face | Sphere not recessed, no lid thickness | Deepen socket, add lid shells |
| All characters blink together | Shared texture offset | Clone texture per character, randomise timers |
| Mouth looks painted on a ball | Flat face plane, no muzzle curve, no corners | Curve the mouth region; corner vertices; lip rings |
| Teeth glow in the mouth | Bright unshaded teeth | Darken inside, AO, off-white |
| Jaw open tears face | No mouth bag / loops / morph | Add cavity and rings; separate jaw weights |
| Mitten hands (unintended) | Fused fingers from generation or too little geometry | Separate/rebuild hands from a template; or commit to a designed mitten with a thumb |
| Sausage fingers | Uniform cylinders | Taper, flatten tips, mark knuckles, curl progressively |
| Candy-wrapper wrist/shoulder | No twist bone, hard weights | Twist bones, smooth weights, extra rings |
| Collapsing shoulder when arm raises | Too few loops, no clavicle, T-pose weights | 3–4 loops, clavicle motion, A-pose, corrective morph |
| Crushed elbow/knee | One loop at joint | 2–3 loops, joint moved toward outer side, extra loop inside |
| Butt/hip vanishes when sitting | Hip joint placed wrong, horizontal leg loop | Raise joint into pelvis, loop along crease, rebalance weights |
| Clothing pokes through | Hidden body not removed, weights differ | Delete/mask covered faces, transfer weights, small offset |
| Paper-thin clothes | No thickness at edges | Inward lip or solidify |
| Melted AI detail | Generator fuses small forms, normal map carries mush | Rebuild that part as clean geometry; separate parts; simplify the design |
| Lumpy AI surface | Raw voxel/triangle output | Remesh, smooth, retopo, rebake |
| Baked-in lighting (shadow stays when light moves) | Albedo from image model/photo | De-light, repaint flat, or go unlit consistently |
| Smeared or invented back | Single-view input | Multi-view sheet; repaint; mirror from good side |
| Noisy texture, shimmering | Detail below pixel size, no mips | Fewer, bigger shapes; mipmaps; lower-frequency normals |
| Blurry face | Low texel density on face | Give face more UV space or separate texture |
| Seam lines on body | No bake margin, mismatched normals at splits | Add margin; average normals across parts |
| Wavy or diamond shading | Bad bake, non-planar quads, triangulation differs | Triangulate before bake, fix cage, match tangent space |
| Dark patches | Flipped normals or doubled faces | Recalculate, merge by distance |
| Pinched star shading | Pole on curved surface, slivers | Move pole to flat area, relax |
| Outline breaks at corners | Split normals on hull | Smoothed normal attribute for hull |
| Outline swallows face | Uniform width | Per-vertex width; zero inside mouth/eyes |
| Messy anime face shadow | Geometry normals | Transfer proxy normals or face shadow map |
| Hair sorting flicker | Blended alpha | alphaTest/mask, fewer layers, or opaque clumps |
| Scalp shows | No base layer | Scalp cap texture, dense base cards |
| Fur layers visible at edges | Shells only | Fins or tufts on the silhouette |
| Character floats or sinks | Origin not at feet, scale not applied | Fix origin, apply transforms |
| Giant/tiny in game | Units, armature scale 0.01 | Metres, apply scale before rig |
| Explodes on export | More than 4 influences, unapplied transforms, unweighted verts | Limit and normalise, apply, assign |
| Face shapes missing | Modifiers applied after shape keys, not exported | Apply first, enable shape keys, check `morphTargetDictionary` |
| Good in Blender, wrong in game | Procedural nodes, modifiers, constraints not exported | Bake; rebuild shader in engine; compare side by side |
| Mismatched style across cast | Different sources, texel density, shading, line weight | One style sheet: proportions, palette, edge softness, one shader |
| Generic, forgettable | Symmetry, average proportions, no signature shape | Push one proportion, one prop, one colour; asymmetry |
| Unreadable on phone | Similar values, thin parts, small head | Value contrast, thicker forms, larger head/hands, outline or rim |
| Toy looks like primitives glued | Visible intersections, no transitions, same roundness everywhere | Blend joins (remesh/bevel), vary radius, hide seams under design |
| Clay looks like plastic | Perfect surface, glossy, smooth motion | Irregularity, fingerprints, roughness, stepped poses |

---

## Not found / not verified

- Official performance budget for three.js phone-browser games.
- Official USD list price for Meshy tiers (localised sale page), Character Creator 5, Quad Remesher; AccuRIG official licence page; separate auto-rig licence terms of Tripo/Meshy.
- Terms for Hunyuan3D 3.x hosted service; full Meshy Terms of Use.
- No official or artist source for a felt/plush real-time shader or PS1 technique list was opened; those rows are inference.
- Hair/fur papers and the Guilty Gear GDC video were seen only through search summaries; the Guilty Gear PDF did not yield text.
- No controlled test of any threshold or recipe here; no hands-on generator comparison (nothing was signed up for, installed or downloaded).

## Thin sections
Anatomy (mostly convention and inference), eyes/mouth (little published artist material opened), cloth folds, plush/felt/clay shading, character systems (almost all inference), joint placement.
