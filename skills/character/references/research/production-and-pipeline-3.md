# Character production, part 3: pixel, voxel, retro console and 2D families

Extends parts 1 and 2 to every visual family and any game genre. All pages checked 2026-12-28.

Labels: **[official]** vendor or project documentation; **[artist]** first-person production account; **[3rd]** third-party analysis, community figure or fan measurement; **[search]** seen only in a search-result summary, page not opened; **[inference]** my own reasoning, to be tested in engine.

## 14. Choosing a family first

The family is decided before concept approval, because it changes what "a good model" means. **[inference]**

| Family | Source of truth | Cost of a new direction / outfit | Best when | Worst when |
|---|---|---|---|---|
| Hand-placed pixel art | pixel files | redraw every frame | few characters, fixed views | many outfits, 8 directions |
| 3D baked to sprites | 3D rig + render script | re-render | many animations or directions | tiny sprites where each pixel matters |
| Live 3D shown pixelated | 3D rig + render settings | material/mesh swap | free camera or many cosmetics | perspective camera moving freely (shimmer) |
| Voxel | voxel file | edit voxels, re-rig | blocky worlds, fast variants | subtle faces, smooth organic motion |
| Retro console 3D | low-poly mesh + tiny textures | repaint/swap | strong identity on a small budget | team cannot paint textures |
| Frame-by-frame 2D | drawings | redraw | expressive, exaggerated acting | heavy customisation |
| Cutout / skeletal 2D | layered art + bones/meshes | swap attachments | many outfits, web/mobile | large turns and foreshortening |
| Flat vector | vector shapes | recolour, swap | UI-like style, any screen size | painterly detail |
| Pre-rendered 3D sprites | 3D scene | re-render | lit detail on weak hardware | dynamic lighting, texture memory limits |

Genre changes the priorities, not the pipeline **[inference]**:

- Side view (platformer, fighter): profile silhouette, readable weapon arc, asymmetry survives mirroring.
- Top-down / isometric (RPG, strategy, shooter): head, shoulders and back read first; feet and chin are nearly invisible; team colour on top surfaces.
- First person: hands, forearms and weapons get the budget; other players read by silhouette at range.
- Third person: the back is the face the player sees.
- Crowd / strategy / survivors-like: silhouette and value at 16–48 px; no face detail; shared skeleton or baked sprites.
- Fighting / close-up action: joints, hands and expression swaps.
- Narrative / visual novel: face and hands; few views, many expressions.
- Horror: what is hidden matters; test under the game's darkest lighting.
- Party / casual multiplayer: instant identity by shape and colour at phone size.

## 15. Pixel art sprites

### 15.1 Build order **[inference]** unless labelled
1. Fix the **native resolution** of the game view (for example 320×180) and the character height in native pixels. Everything follows from this.
2. Fix **canvas size** and **pivot** (usually bottom centre of the feet) for all frames of a character. Leave headroom for jumps and weapon swings, or use per-animation canvases with one shared pivot.
3. Fix the **palette**: indexed, shared across the cast; 3–5 values per material ramp; shift hue along the ramp; reserve one or two accents for interactables.
4. Block the **silhouette** in one flat colour; test at 1× on a phone.
5. Add value clusters, then colour, then outline policy (none, full, or selective: darker on the shadow side).
6. Clean up: remove **orphan pixels** (single pixels touching no same-colour neighbour) unless deliberate (eye glint), fix **jaggies** (uneven step lengths on curves), avoid **pillow shading** (shading toward the centre regardless of light) and **banding** (ramps running parallel to each other).
7. Direction set: decide 1 (side, mirrored), 4 or 8. Mirroring halves work but flips handedness, scars, text and light direction; redraw or swap those.
8. Export sheet + JSON metadata; load with nearest filtering.

Sizes commonly used are 16, 24, 32 and 64 px squares **[search]**. Dead Cells characters are about 50 px tall in game **[artist]** https://www.gamedeveloper.com/production/art-design-deep-dive-using-a-3d-pipeline-for-2d-animation-in-i-dead-cells-i- . No authoritative "correct" size was found.

### 15.2 Tools (checked 2026-12-28)
| Tool | Price | Licence note | Source |
|---|---|---|---|
| Aseprite | US$19.99 minimum | paid; art you make may be sold; EULA forbids redistributing the program; compiling from source for your own use is allowed; each developer in a company needs a licence | price https://dacap.itch.io/aseprite ; terms https://aseprite.org/faq/ **[official]** |
| Pixelorama | free / pay what you want | MIT | https://orama-interactive.itch.io/pixelorama **[official]** |
| Krita | free | GPL v3; free to use for commercial work | https://krita.org/en/about/license/ **[official]** |

Aseprite has a command line that exports sprite sheets and JSON without opening the UI (`--batch`, `--sheet`, `--sheet-type`, `--data`, `--palette`, `--scale`, `--color-mode indexed`), which makes export fully automatable by an agent **[official]** https://aseprite.org/docs/cli/ .

### 15.3 AI-generated "pixel art"
Image models produce pictures that look like pixel art but are not: cells drift off any grid, cell size is non-integer (for example 6.38 px), edges are anti-aliased, a 32×32 sprite arrives as 1024×1024 with thousands of colours and no clean alpha **[official tool README]** https://github.com/Retro-Diffusion/pixel-art-fixer ; same limits described by https://github.com/Hugo-Dz/spritefusion-pixel-snapper . Both offer free tools that recover or snap a grid; the Fixer README argues single-period "snappers" often pick the wrong scale, which is that project's claim about competitors and was not tested here.

Cleanup order **[inference]**: recover grid → downscale to native size → quantise to the project palette → binary alpha → remove orphans → redraw eyes, hands and outline by hand → check frame-to-frame consistency. A grid snapper fixes pixels, not design: it does not make two generated frames show the same character. Use generation for concepts and single portraits; do not expect a consistent animation set from independent generations.

Agent-friendly route that avoids image models: write sprites as character arrays or through Aseprite Lua/CLI, or render them from a 3D rig (15.4). **[inference]**

### 15.4 3D baked to sprites (also "pre-rendered 3D sprites")
Dead Cells: a basic 2D model sheet → very simple 3D model and skeleton → a small in-house tool renders it tiny with no anti-aliasing → export each frame as PNG plus a normal map → toon shader in engine; key poses first, extra frames added before or after keys, not in between **[artist]** (Thomas Vasseur, link in 15.1).

Blender recipe **[inference]**: orthographic camera; render resolution = native sprite canvas; Render › Film transparent; filter size near 0 or anti-aliasing off; view transform "Standard" so palette colours survive; flat or stepped shading (Shader to RGB + Color Ramp in EEVEE); rotate the character, not the lights, for each direction; script loops actions × directions × frames; post-process: palette quantise, 1 px outline, alpha threshold; pack sheet with metadata.

Failures: thin parts vanish (model them chunkier than looks right in the viewport); single pixels flicker between frames (lower frame count, stepped keys, hand-fix hero frames); lighting differs per direction (lights parented wrongly); sheets explode memory (frames × directions × outfits: count before rendering).

### 15.5 Engine notes
- three.js: `texture.magFilter = texture.minFilter = NearestFilter; texture.generateMipmaps = false`; renderer size = native resolution and CSS upscale with `image-rendering: pixelated`, using an integer factor; `antialias: false`. Texture filter defaults are linear with mipmaps **[official]** https://threejs.org/docs/pages/Texture.html ; the rest **[inference]**.
- Unity: Pixel Perfect Camera; one Pixels Per Unit for all sprites; Filter Mode Point; Compression None; pivot in pixels; snap step 1/PPU **[official]** https://docs.unity3d.com/Packages/com.unity.2d.pixel-perfect@5.0/manual/index.html
- Godot: fixed base resolution with viewport stretch and integer scaling; nearest texture filter; docs warn that changing monitor resolution removes control of filtering and stretching **[official]** https://docs.godotengine.org/en/stable/tutorials/rendering/multiple_resolutions.html (setting names beyond that are **[inference]**).
- Unreal: the Paper 2D page could not be read. Expect to disable temporal anti-aliasing/upscaling and set textures to nearest, no mips **[inference]**.

## 16. Voxel characters

### 16.1 Build route **[inference]** unless labelled
1. Fix **voxel size in world units** for the whole game; mixing sizes is the most visible amateur tell.
2. Fix character height in voxels. Practical bands: about 16–24 (very iconic, face = a few voxels), 32–48 (readable face and outfit), 64+ (approaches sculpting; hand work grows fast). No published standard found.
3. Block parts as **separate objects**: head, torso, hips, upper/lower arms, hands, upper/lower legs, feet. Put joints where parts can rotate without exposing gaps: overlap one voxel inside the neighbour.
4. Limited palette; paint in form shading only if the renderer lighting is flat.
5. Mesh, merge and reduce; set origins at joints; export glTF.
6. Test a walk and a full arm raise before detailing.

### 16.2 Tools (checked 2026-12-28)
| Tool | Price | Licence | Source |
|---|---|---|---|
| MagicaVoxel 0.99.7.2 | free | "Free to use for any project"; credit appreciated; redistributing the software in other packages not allowed | https://ephtracy.github.io/index.html?page=mv_main **[official]** |
| Blockbench | free | GPL; free for any project; exports glTF with bones and animations | https://blockbench.net/ , https://blockbench.net/wiki/blockbench/formats/ **[official]** |
| MagicaVoxel importer for Blender | free extension | greedy meshing; joins models on a voxel basis before meshing; colours as vertex colours, per-colour materials, a 256×1 palette texture or UV-unwrapped textures | https://extensions.blender.org/add-ons/blender-magicavoxel/ **[official]** |

The importer page notes that MagicaVoxel object origins sit between voxels, so parts with odd dimensions end up offset **[official]**: re-set origins at joints after import.

### 16.3 Meshing
- Naive export creates faces per voxel; **greedy meshing** merges coplanar faces and is needed for sensible UV texturing **[official]** (importer page).
- Greedy merging creates T-junctions, which can show sparkle seams at distance, and removes the vertices a smooth skin would need. **[inference]** Use greedy meshes for rigid parts and world props; keep per-voxel-row loops where something must bend.
- Colour: a single small palette texture (or vertex colours) keeps one material per character. Nearest filtering and no mips on a palette strip, or colours bleed. **[inference]**

### 16.4 Rigid parts or skin
| | Rigid parts | Skinned |
|---|---|---|
| Look | crisp blocks, toy-like, true to the style | bends like rubber, voxels shear |
| Cost | no weights; agent-safe | weight painting; 4 influences in three.js |
| Fails at | gaps and interpenetration at joints | stretched cubes, broken grid |
Default to rigid parts (one bone per part, weight 1.0). Export as one skinned mesh with rigid weights to keep a single draw call, or as a node hierarchy when parts are few. **[inference]**

### 16.5 Budgets and checks
No published voxel-character triangle budget was found. Estimate after greedy meshing: a few hundred to a few thousand triangles **[inference]**; measure your own.
Checks: single voxel scale across assets; dimensions in whole voxels; origins at joints; no hidden internal faces; ≤1 material; palette ≤ agreed colour count; no scale on bones; walk and arm-raise renders show no see-through gaps.

## 17. 3D shown pixelated

### 17.1 Model rules **[inference]**
- Model for the target pixel height, not the viewport: minimum feature thickness ≈ 1.5–2 final pixels; exaggerate head, hands and weapon.
- Flat colour zones and hard value steps beat texture detail, which turns into noise.
- Keep material boundaries on geometry edges so they do not swim.

### 17.2 Renderer
- Render to a low-resolution target and upscale by an **integer** factor with nearest sampling.
- three.js ships `RenderPixelatedPass` (pixel size, depth-edge and normal-edge strength) **[official]** https://threejs.org/docs/pages/RenderPixelatedPass.html
- **Shimmer/crawl** happens because each art pixel samples a different world point as the camera moves. The known fix: move the camera in whole art-pixel steps, then offset the upscaled image by the sub-pixel remainder; keep the grid stable during small zooms **[3rd]** (Godot add-on, tested by its author on 4.7) https://github.com/cjdum/godot-3d-pixel-art . Full stability is straightforward only with an orthographic camera **[3rd, search]** https://arxiv.org/pdf/2603.14587 .
- Characters still shimmer when they move or rotate, even with a snapped camera: snap their render position to the pixel grid, quantise turn angles, and step animation (for example 8–12 poses per second). **[inference]**
- Outline: depth/normal edge pass in screen pixels of the low-res target; inverted hull gives uneven 0/1/2 px lines at this size. **[inference]**
- Palette: either author materials from the palette or apply a lookup/nearest-colour post pass, with optional ordered dithering applied **after** downscale.
- Unity: render texture + Point filtering, or the Pixel Perfect camera for 2D; disable temporal anti-aliasing. Unreal: low screen percentage with temporal AA off, or a render target plus post material. Godot: SubViewport or viewport scaling with nearest filtering. All **[inference]**.

### 17.3 Checks
Upscale factor is an integer on each target device; a 1 px camera pan produces only translation (diff two frames after compensating shift; changed pixels should be near zero for static geometry, threshold set by you); smallest feature ≥1 px at gameplay distance; unique colours in the final frame ≤ palette size when palette-locked.

## 18. Retro console looks

### 18.1 Which effect belongs where
| Effect | Model / asset | Renderer |
|---|---|---|
| Triangle count, segmented parts, faceted forms | ✔ | |
| Tiny palettised textures, painted light | ✔ | |
| Vertex colour and baked ambient shading | ✔ (data) | ✔ (must use it) |
| Vertex snapping (wobble) | | ✔ vertex shader |
| Affine texture warping | | ✔ shader (mesh subdivision limits it) |
| 15-bit colour + ordered dither | | ✔ post or fragment |
| Low internal resolution | | ✔ |
| Filtering (nearest vs smooth), mips, fog | texture settings | ✔ |

A model built for a retro look must still look right with all renderer effects off; effects are a switchable layer. Gameplay-critical parts (faces, hands) may need wobble reduced. **[inference]**

### 18.2 Period reference counts
Model-viewer captions from console analyses **[3rd]** (https://www.copetti.org/writings/consoles/ — playstation, nintendo-64, dreamcast, playstation-2, gamecube pages):

| Era | Character | Triangles |
|---|---|---|
| PS1 | Spyro (1998) | 413 |
| PS1 | Crash Bandicoot (1996) | 732 |
| N64 | Super Smash Bros. Mario (1999) | 320 |
| N64 | Kirby 64 (2000) | 516 |
| N64 | Zelda: Ocarina of Time example (1998) | 704 |
| DC | Sonic Adventure (1999) | 1,001 |
| PS2 | Crash: Wrath of Cortex (2001) | 2,226 |
| PS2 | Kingdom Hearts (2002) | 2,744 |
| PS2 | Dragon Quest VIII (2004) | 2,700 |
| GC | Sonic DX (2003) | 1,993 |
| GC | Smash Bros. Melee Mario | 4,718 |

Also: Super Mario 64 Mario 838 triangles **[3rd]** https://www.suppermariobroth.com/post/176812263550/comparison-between-the-complexities-of-marios .

Community-compiled counts **[3rd]**, "polygons" may mean quads or triangles, versions unverified https://polycount.com/discussion/126662/triangle-counts-for-assets-from-various-videogames : Lara TR1 230, TR3 300; GTA San Andreas characters 2,000 with one 256×256 8-bit texture, NPCs 1,200 with 256×128; Jak & Daxter 4,000, Jak II 10,000; MGS3 Snake 4,000; Silent Hill 3 Heather 5,731; VF4 (PS2) 7,000; Resident Evil 4 (GC) Leon 10,000; Wind Waker Link 2,800; Super Mario Sunshine Mario 1,500; Metroid Prime Samus 9,800.

Working targets for a modern homage **[inference]**: PS1 300–900; N64 300–900; PS2 2,000–6,000; DC 1,000–5,000; GameCube 2,000–8,000 triangles. Exceed them freely if silhouette and shading still read as the era.

### 18.3 PS1
- **Hardware facts.** Textures live in 256×256 pages at 4, 8 or 16 bits per texel, usually with a colour lookup table; 1 MB VRAM; flat or Gouraud shading; affine texture mapping; integer vertex coordinates; no depth buffer (sorted ordering tables); no mipmapping **[3rd]** https://www.copetti.org/writings/consoles/playstation/ , https://pikuma.com/blog/how-to-make-ps1-graphics . 15-bit framebuffer (5 bits per channel) with a 4×4 ordered dither **[3rd]** https://martink-rsa.github.io/bitmapped/presets/ps1 ; register-level reference https://psx-spx.consoledev.net/graphicsprocessingunitgpu/ .
- **Model.** Segmented or minimally jointed forms, 4–8 sided limb cross-sections, hands as mitts, face painted on a near-flat head front. Shared vertices minimal at joints.
- **Rig.** Rigid parts give the authentic joint seams; single-influence skinning gives continuity without smooth bending. **[inference]**
- **Textures.** One 128×128 or 256×256 atlas per character, 16–256 colours, hand painted with light and seams baked in; face often the densest area. Unwrap with straight, axis-aligned islands to limit warping and pixel stair-steps. **[inference]**
- **Vertex colour.** Gouraud-era lighting reads well as painted vertex colour multiplied over texture. **[inference]**

### 18.4 N64
- **Hardware facts.** 4 KB texture memory, halved when mipmapping; bilinear filtering, mipmaps, perspective correction and a Z-buffer; most games at 320×240 with video filtering that softens the image **[3rd]** https://www.copetti.org/writings/consoles/nintendo-64/ . Per texture load: about 44×44 at 16-bit, 64×64 at 4-bit paletted, 32×32 at 32-bit **[3rd]** https://n64squid.com/homebrew/n64-sdk/textures/image-formats/ .
- **Model.** Simple rounded forms, strong silhouette, segmented limbs; broad **vertex colour** areas with only a few tiny textures (eyes, mouth, emblem). **[inference]**
- **Look.** Smooth, blurry, clean: the opposite of PS1. No wobble, no warping. Original hardware's special three-sample filter differs from ordinary bilinear **[inference]**.
- **Textures.** 32×32 or 32×64 tiles, mirrored halves (eyes, faces).

### 18.5 PS2, Dreamcast, GameCube
- **Facts.** PS2: perspective correction, bilinear/trilinear with mipmaps, palettised textures via lookup tables **[3rd]** (copetti PS2 page). Dreamcast: vector-quantised texture compression, 8 MB video RAM, 480p output, several filtering modes **[3rd]**. GameCube: about 1 MB embedded texture memory, S3TC compression, mipmaps and anisotropic filtering **[3rd]**.
- **Model.** Smooth single-mesh body with real deformation, separate hands with mitten or grouped fingers for NPCs and full fingers for heroes; hair and cloth as layered strips; faces by texture swaps or a few bones/shapes. **[inference]**
- **Textures.** One to a few 128–512 px maps; diffuse only, lighting painted in; alpha cards for lashes and hair tips. The GTA SA figures above show how small a whole NPC could be.
- **Lighting.** Vertex lighting plus painted shadows; cel shading appeared in some titles (copetti mentions Dragon Quest) **[3rd]**; specular and normal maps break the look.

### 18.6 Reproducing the look today
**Blender** **[inference]**: image texture interpolation "Closest" (PS1) or "Linear" (N64 and later); vertex colours in a colour attribute multiplied into Base Color; use an unlit or diffuse-only material; preview at low render resolution; bake AO/light into vertex colour or the texture. Export glTF: vertex colours travel as `COLOR_0` and three.js's GLTFLoader turns vertex colouring on when present **[official source]** https://github.com/mrdoob/three.js/blob/dev/examples/jsm/loaders/GLTFLoader.js . Check after export that the sampler is nearest.

**three.js** (WebGL2) **[inference]**:
- Low resolution: render target (for example 320×240) with `NearestFilter`, drawn to a full-screen quad at integer scale.
- Snap: in the vertex shader (via `onBeforeCompile` or a custom material), after projection: `p.xy = floor(p.xy / p.w * grid) / grid * p.w`, with `grid` ≈ half the internal resolution.
- Affine: GLSL ES 3.00 has no `noperspective`, so pass `vUvW = uv * gl_Position.w` and `vW = gl_Position.w`, then sample `vUvW / vW`. Subdivide large faces or warping becomes extreme near the camera.
- Colour depth: final pass `floor(c * 31 + bayer4x4) / 31` in display (sRGB) space, at internal resolution, before upscale.
- Era fog with `scene.fog`; unlit/Lambert materials.
- N64 variant: low resolution, linear filtering, no snapping, soft upscale, fog.

**Godot**: a working reference for snapping, affine warping, colour depth, dithering, fog and billboards is the MenacingMecha PSX demo **[3rd]** https://github.com/MenacingMecha/godot-psx-style-demo .
**Unity**: needs custom shaders (snapping in vertex stage, `noperspective` or the w trick) plus a low-resolution render texture and a dither pass; disable anti-aliasing and temporal effects. **[inference]**
**Unreal**: World Position Offset for snapping, a material trick for affine UVs, post-process material for dithering; temporal AA works against every part of the look, turn it off. **[inference]**

## 19. Non-pixel 2D families

### 19.1 Hand-drawn frame-by-frame
- **Design for redrawing:** few lines, clear shape blocks, no detail that must be traced 100 times; turnaround and colour model sheet before animating; fixed line weight relative to character height. **[inference]**
- **Order:** key poses → breakdowns → in-betweens → clean → colour → sheet; consistent canvas and pivot.
- **Tools:** Krita (GPL v3) has animation tools https://krita.org/en/ ; OpenToonz is free for commercial and non-commercial projects and open source https://opentoonz.github.io/e/ **[official]**.
- **Failures:** volume drift (head grows and shrinks) → overlay the model sheet; boiling lines → tie-down pass; colour gaps → fill on a layer below lines and check on a magenta background; memory blow-up → trim frames, animate on twos, pack atlases.

### 19.2 Cutout and skeletal
**Draw for separation.** Split into head, hair front/back, face features (brows, upper lid, iris, lower lid, mouth parts), torso, hips, upper arm, forearm, hand variants, thigh, shin, foot, accessories. Paint the hidden overlap behind every joint (round cap under the neighbour). Live2D calls this material separation: cut parts such as lashes, eyeballs and outlines into layers, paint what gets revealed, keep a working PSD with masks and a flattened import PSD; more separation gives better motion **[official]** https://docs.live2d.com/en/cubism-editor-manual/divide-the-material/ (recommended editors there: Photoshop, Clip Studio Paint).

Godot's cutout tutorial: separate pieces, Skeleton bones or Polygon2D deformation, and hand-drawn frames mixed in for hands, feet and faces where rotation is not enough **[official]** https://docs.godotengine.org/en/stable/tutorials/animation/cutout_animation.html . Unity: PSD Importer turns a layered `.psb` into sprites and a rigged prefab, for the 2D Animation package **[official]** https://docs.unity3d.com/Packages/com.unity.2d.psdimporter@9.0/manual/index.html .

| Tool | Price / terms (2026-12-28) | Source |
|---|---|---|
| Spine Professional | US$379 (listed against $449), per named user; only for businesses under US$500,000 annual revenue/funding; licence includes runtime use; the free trial cannot save or export | https://esotericsoftware.com/spine-purchase **[official]** |
| Spine Enterprise | $2,499 base + $379/user per year, required at $500,000+ | same |
| Spine Essential | cheaper tier without mesh attachments https://esotericsoftware.com/spine-meshes **[official]**; price (about $69) **[search, not confirmed]** | |
| Live2D Cubism | FREE editor: commercial use only for general users and small enterprises (annual sales under ¥10 million), with feature limits; PRO paid (42-day trial) | https://www.live2d.com/en/cubism/comparison/ **[official]** |
| Live2D SDK | free to develop; a publication licence is required at release for businesses; individuals and small-scale businesses exempt, except "Expandable Application" | https://www.live2d.com/en/sdk/license/ **[official]** |
| DragonBones runtimes | MIT; README suggests LoongBones for authoring (its terms not checked) | https://github.com/DragonBones/DragonBonesJS **[official]** |
| Rive | free tier exports show a Rive splash screen; paid from $9/seat/month; has a CLI aimed at coding agents | https://rive.app/pricing **[official]** |

Prices were read on the day and may include temporary discounts.

**Failures:** holes at joints (missing overlap paint); paper-doll stiffness (no mesh deformation or follow-through); turns look flat (add swap attachments for 3/4 views or redraw key frames); mesh folds (too few vertices or bad weights); wrong draw order mid-animation; atlas too big for mobile (trim, reuse mirrored parts).

### 19.3 Flat vector
- Build from a small set of shapes; separate each moving part into its own group with its pivot at the joint; uniform corner radius and stroke rules.
- Tools: Inkscape, free and open source **[official]** https://inkscape.org/about/ ; Rive for interactive runtime vectors.
- Engines mostly rasterise SVG or need a library; decide early whether vectors ship as vectors or are exported to atlases at 2× the largest on-screen size. **[inference]**
- Failures: hairlines vanish on phones; hairline seams between touching shapes (overlap them); thousands of path points from AI or auto-trace (simplify; prefer agent-written SVG with named groups, which agents handle well) **[inference]**; looks generic (vary shape proportions, not just colour).

### 19.4 Pre-rendered 3D sprites
Same pipeline as 15.4 at higher resolution with anti-aliasing allowed. Extra points **[inference]**: premultiplied/straight alpha must match the engine or edges get dark/light fringes; dilate colour under transparent pixels; render a normal map too if sprites must react to lights (Dead Cells does **[artist]**); estimate memory = width × height × 4 bytes × frames × directions × variants before committing.

## 20. Automated checks for these families

Thresholds are proposed starting values **[inference]**.

| # | Family | Check | Pass |
|---|---|---|---|
| P1 | pixel | unique opaque colours per character | ≤ agreed palette; 0 colours outside it |
| P2 | pixel | alpha values | only 0 and 255 |
| P3 | pixel | image equals its own nearest downscale/upscale at the claimed cell size | identical |
| P4 | pixel | isolated single pixels per frame | 0, except whitelisted |
| P5 | pixel/2D | canvas size and pivot across frames | identical |
| P6 | pixel | foot contact row in ground frames | same row ±0 px |
| P7 | pixel/2D | silhouette bounding-box height across idle frames | ±1 px / ±2% |
| P8 | sheets | frame count × directions matches metadata; no empty or clipped cell (touching cell border) | 100% |
| V1 | voxel | voxel size and part dimensions | one size; integers |
| V2 | voxel | materials; joint origins present | 1 material; all parts |
| V3 | voxel | gap test: render extreme poses against magenta, count enclosed magenta pixels | 0 |
| R1 | retro | triangles within era target | yes |
| R2 | retro | texture dimensions and colour count | power of two, ≤ era cap |
| R3 | retro | exported sampler filter matches era | nearest (PS1) / linear (N64+) |
| R4 | retro | screenshot with effects off and on | both readable |
| R5 | 3D-pixel | static scene after 1 px camera pan | differs only by translation |
| K1 | cutout | rotate every joint to its limits on magenta | no enclosed background |
| K2 | cutout | every part has pivot; names match rig list | 100% |
| K3 | cutout | atlas size; draw calls per character | ≤ target device limit |
| K4 | licences | tool tier allows this company's revenue | recorded |

Visual review (all 2D): contact sheet at 1× and 4×, flat-black silhouette sheet, onion-skin overlay of frames, on the real background, on a phone. A separate reviewer agent compares against the model sheet, as in part 2.

What agents do well here **[inference]**: export scripts, sheet packing, palette enforcement, all checks above, baking pipelines, shaders. What they do badly: placing individual pixels that carry expression, keeping a drawn character consistent across frames, painting joint overlaps from a flat image.

## 21. Symptom → cause → fix (additions)

| Symptom | Likely cause | Fix |
|---|---|---|
| Sprite looks blurry | linear filtering or mipmaps | nearest, no mips, compression off |
| Pixels uneven sizes on screen | non-integer scale | integer upscale, letterbox the rest |
| Sprite jitters when walking | sub-pixel positions or unsnapped camera | snap render positions to the pixel grid |
| "Mixels": two pixel sizes in one scene | assets at different resolution or scaled sprites | one native resolution; never scale sprites non-integer |
| Feet slide up and down between frames | pivot differs per frame | fixed canvas and pivot; check P5/P6 |
| Character mush at game size | too much detail, weak value contrast | fewer clusters, stronger values, bigger head/hands |
| AI sprite has soft edges, thousands of colours | fake pixel grid | recover grid, quantise, binarise alpha, hand-fix |
| Generated frames show different people | independent generations | animate from one approved frame or bake from 3D |
| Mirrored sprite switches weapon hand | naive mirroring | draw both sides or swap overlay |
| Baked sprite flickers | thin geometry, too many in-betweens | thicken, step keys, fewer frames |
| Dark fringe around sprites | straight vs premultiplied alpha mismatch | match settings; bleed colour into transparent area |
| Voxel joints open when bending | parts butt without overlap | overlap one voxel inside neighbour; limit angle |
| Voxel colours bleed | filtered palette texture | nearest, no mips, or vertex colours |
| Sparkling seams on voxel mesh | T-junctions from greedy meshing | split at junctions or keep grid for visible seams |
| Voxel limbs turn to rubber | smooth skin weights | rigid weight 1.0 per part |
| 3D-pixel scene crawls | camera moves by fractions of an art pixel | snap camera, shift upscaled image by remainder |
| Outline width varies 0–2 px | hull outline at low res | screen-space depth/normal edge pass |
| PS1 floor or torso warps wildly | large triangles with affine UVs | subdivide, or reduce affine strength |
| Faces unreadable from wobble | snap grid too coarse | finer grid for characters or close-ups |
| "Retro" looks like just low-poly | modern lighting, high-res textures, full colour | painted light, tiny textures, vertex colour, era resolution |
| N64 style looks like PS1 | nearest filtering and wobble used | linear filtering, mips, no snapping, vertex colour |
| PS2 style looks like plastic | PBR specular and normal maps | diffuse-only, painted highlights |
| Dither shimmers or looks coarse | applied after upscale or in wrong space | dither at internal resolution |
| Hole appears at shoulder of 2D rig | no paint under the joint | add overlap art |
| 2D rig looks like paper doll | rigid rotation only | meshes, follow-through, swap frames |
| Layer pops in front wrongly | draw order not keyed | key draw order per animation |
| Lines boil in hand-drawn loop | inconsistent clean-up | tie-down pass over a shared guide |
| Cannot ship: tool tier invalid | revenue above the free/pro limit | check licence table before adopting |

## Not found / not verified
- No published size standard for pixel sprites or voxel characters; no voxel triangle budgets.
- Spine Essential price not confirmed on the page read; LoongBones terms not checked.
- Unreal Paper 2D docs could not be read; all Unreal notes are inference. Unity and Godot retro notes are inference except the cited pages and the Godot demo.
- Console counts are community or analysis figures, not developer documents; no official per-character budgets for any era were found.
- PS1/N64 rigging methods are described from general knowledge, not a cited developer source.
- Shader snippets in 18.6 were not run.

## Thin sections
Flat vector (19.3), hand-drawn pipeline (19.1), PS2/DC/GC rigging and texture method, engine differences for Unreal.

## 22. Carrying the 3D pipeline to other engines

Parts 1–2 use Blender and three.js as worked examples. The principles (silhouette first, deforming loops, weights normalised and limited, one scale, few materials, test in engine) carry over. What differs:

| Topic | three.js | Unity | Unreal | Godot |
|---|---|---|---|---|
| Import | GLTFLoader | glTF through the Unity glTFast package (import and runtime) https://docs.unity3d.com/Packages/com.unity.cloud.gltfast@6.0/manual/index.html **[official]**; FBX is the common native route **[inference]** | glTF via the Interchange dialog, or FBX https://dev.epicgames.com/documentation/en-us/unreal-engine/importing-gltf-files-into-unreal-engine **[official]** | glTF recommended; also .blend (through Blender), FBX, DAE, OBJ https://docs.godotengine.org/en/stable/tutorials/assets_pipeline/importing_3d_scenes/available_formats.html **[official]** |
| Skin influences | 4 | 1, 2, 4 or more, set by project quality and importer settings https://docs.unity.com/en-us/engine/6000.7/script-reference/unityengine/qualitysettings/skinweights **[official]** | check project/LOD settings | check importer |
| Units / axes **[inference]** | Y-up, metres by convention | Y-up, left-handed, 1 unit ≈ 1 m | Z-up, 1 unit = 1 cm | Y-up, 1 unit ≈ 1 m |
| Humanoid retargeting **[inference]** | do it yourself or in Blender | Humanoid avatar; keep its required bone set | IK Retargeter | skeleton profile retargeting |
| Toon / custom shading **[inference]** | material or shader code | Shader Graph / HLSL | post-process or custom shading; harder than elsewhere | shading language |

Rule **[inference]**: before building the cast, send one finished test character through the real target engine and check scale, facing direction, bone count, influences, shape/blend-shape names, materials and animation playback.

## Engine gaps
The unit, retargeting and shading rows are from general knowledge; no page was opened for them.
