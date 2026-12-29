# Choose a lighting language

Research and tool reference date 2026-12-28. [O] is an opened official or firsthand explanation. [P] is an opened secondary article. [J] means an original prescription, including every unmarked part of each card. A maker credit establishes only the stated observation. Implementations here are independent suggestions. No claim of reproducing a proprietary shader or historical hardware.

## Write a contract [J]

Choose the smallest set of rules that would let two different artists paint the same scene. Write what is allowed to change with the surface normal, light direction, camera, distance and time. Write what must stay invariant. A shadow shape drawn into a cheek might rotate with a sprite while the cast shadow remains anchored to the ground. A bouncing ball in the same scene must respect the same ground. Agree with environment and character work on edge radius, frequency of detail, horizon, palette, proxy size, animation cadence and billboard convention.

For every card C is a proposed range in stops between representative light and shade on the same matte material. Measure after display transform by decoding sRGB and taking log2 of the ratio of relative luminances. Exclude ink, emissives and sky. A stop here means double displayed linear luminance. It may differ substantially from source intensity ratios. Compare a sphere, bevelled box, character proxy with eyes, paper sign, thin rail, ground and distant repeated houses. Save an orbit, a light sweep and a diagonal pan at game resolution. Re-run with minimum quality. Keep a hidden duplicate with uniform diffuse for separating paint from light.

Blender suggestions are build procedures for scripting through mesh attributes, material nodes, image buffers and cameras. three.js suggestions target the r188 baseline discussed in light-technology. [O] [Basic](https://threejs.org/docs/pages/MeshBasicMaterial.html) documents MeshBasicMaterial. [Toon](https://threejs.org/docs/pages/MeshToonMaterial.html) requires nearest filtering in both directions for its gradient. [J] Basic is useful for drawn colour. Remove environment contributions and verify tone mapping separately. A glTF mesh can carry attributes and textures. Arbitrary Blender node graphs, compositor decisions, camera effects, draw layers and engine lighting logic need a runtime recipe or baked result. Save the rules beside the asset. Rebuild and compare swatches in the running player.

## Surface languages [J]

### 1. Realistic

[O] [Remedy](https://www.remedygames.com/article/alan-wake-2-on-playstation-5-pro---behind-the-scenes) describes adding ray-traced opaque and transparent reflections to Alan Wake 2's PS5 Pro quality mode. [J] The transferable job is coherent material evidence as a camera moves. C 1.5–4. Keep neutral daylight with locally tinted indirect shade. Preserve variable penumbra and restrained highlight compression. Avoid universal blue shadows or dirt-like AO. In Blender build measured-size forms, a neutral roughness ladder and plausible openings. In three.js start with MeshStandardMaterial, one dominant caster, prefiltered environment and baked room return. A positioned reflection card can suggest an offscreen window on a fixed shot. It fails when a moving mirror should expose the interior. Test a doorway in chrome and rough metal. Drop planar views before losing correct local sky colour on phone.

### 2. Painterly

[O] [Valve](https://cdn.fastly.steamstatic.com/apps/valve/2007/NPAR07_IllustrativeRenderingInTeamFortress2.pdf) describes simplifying shapes and organizing internal detail around silhouettes in Team Fortress 2. [J] Apply to landscapes by assigning broad temperature families. C 1–2.5. Use warm faces against cooler lavender shade, grouped cast silhouettes and sparse hard accents. Reserve visible strokes for changes of plane. Avoid uniform canvas noise over everything. In Blender derive stable brush orientation from UV islands or dominant object axes. Sample a soft lighting bake into broad colour masses and add sparse directional strokes inside masks. In three.js mix two painted responses using a low-frequency normal term. Let strokes travel with objects. A screen overlay swims when panning. Compare a locked surface patch across frames. On phone collapse dry brush, bounce and variation into one atlas.

### 3. Cartoon

[O] [Valve](https://cdn.fastly.steamstatic.com/apps/valve/2007/NPAR07_IllustrativeRenderingInTeamFortress2.pdf) explains diffuse response remapping and deliberate edge highlights for character recognition. [J] C 0.8–2. Use a wrapped diffuse gradient, compact violet contact shapes and warm highlights on selected rounded edges. A clean silhouette beats outlining every seam. In Blender bevel only features large enough to catch a stable band and average normals within a rounded mass. In three.js start with a short ramp or evaluate clamp((N·L + 0.35)/1.35,0,1) on normalized vectors. Select colour pairs per material. Moderate edge antialiasing helps. Film grain, deep crevice shading and photographic flare interrupt flat areas. Fake ground weight with a stretched ellipse. Walk up steps to find a floating decal and project onto the actual supporting face. Budget silhouettes before extra lights.

### 4. Anime and cel

[O] [Xrd](https://media.gdcvault.com/gdc2015/presentations/Motomura_Junya_GuiltyGearXrd.pdf#page=6) explains how vertex properties control shading and small normal differences can create conspicuous patches in Guilty Gear Xrd. [J] C 0.7–1.8. Prepare a warm base, rose or violet shadow and selected highlight shape. In Blender create a smooth proxy of the cheek by script. Copy nearest proxy normals onto the detailed mesh or store a custom direction field. Store a bias in another attribute. Inspect the exported normals. In three.js use a two-band gradient for a prototype. For art control compute s = dot(normalized N, normalized L) + bias, transition near 0.15 with a narrow derivative-aware width. Use a separate cast visibility mask so cast shade selects the shadow colour once. Two multiplying shadows create an unintended third band.

For faces derive a local light azimuth from head axes. Blend or switch authored left and right masks around a front-facing dead zone. Derive the masks procedurally from an ellipse and nose wedge if no drawing exists. Inspect jaw rotation, mirrored UVs and small eye highlights every few degrees. A face-specific mask may fail for extreme up-light. Switch back to a simpler designed expression. Use clean output and stable antialiasing. Bloom eats ink. Keep one hero outline pass or a silhouette sprite on low tier.

### 5. Unlit and hand-painted

[O] [Swords](https://joostdevblog.blogspot.com/2014/11/using-2d-daylight-assets-to-create.html?m=1&showComment=1415454421408) describes recolouring daylight art in Swords & Soldiers II where light is already drawn into the assets. [J] C 1–2.5. Establish a fixed upper-left source, muted red-violet painted occlusion and warm lit planes. In Blender generate a low-resolution diffuse render per prop, simplify into broad masks and store as colour. Keep a separate contact mask for movable objects. In three.js show the colour with an unlit material and optionally apply a palette remap by room. Turn every engine light off. Paint should survive unchanged. Do not pass painted cast shadows across movable hinges. Replace with removable ground layers. Keep grading deliberate and avoid a second AO pass. Cost shifts from lights to texture residency. Test all legal prop rotations against the shared source.

### 6. Low poly

[O] In the maker interview inside [Retro](https://blog.playstation.com/2026/12/28/how-modern-indie-games-are-channeling-the-original-playstation-era/), A Short Hike's creator describes flat colour and strong distance fog to manage low-resolution aliasing. [J] C 1–2. Use stable face normals, coloured plane families and a single crisp cool shadow. In Blender choose large triangles around silhouette changes, flatten normals by intended plane and assign face colours by slope, district and height. In three.js enable flat shading or supply split normals and use a broad sky return. Avoid sparkly normal maps, dense SSAO and arbitrary per-triangle noise. Fake distant complexity with coloured ridges. Orbit for diagonal flips on almost planar quads. Triangulate consistently or make them coplanar. Fewer triangles cannot rescue hundreds of material changes. Batch by shared palette.

### 7. Vertex-lit geometry

[O] [Xrd](https://media.gdcvault.com/gdc2015/presentations/Motomura_Junya_GuiltyGearXrd.pdf#page=6) is a maker example of vertex data as shading control. Its use as an irradiance bake here is [J]. C 1–3. Paint cool shelter and warm exposed corners by sampling an offline visibility or irradiance field at vertices. In Blender allocate colour by corner where surfaces need discontinuity and match shared samples across smooth seams. Subdivide where light gradients change quickly. In three.js multiply linear vertex RGB by a texture once. Inspect COLOR_0 and the importer’s chosen material. Keep range within 0–1 for portable normalized colour or store a documented global multiplier. Hard cast edges need geometry cuts or separate masks. Avoid sharpening long triangles with post. Shift to coarser LOD and compare shade boundaries. Extra vertices can cost more than a small lightmap.

## Retro families [J]

### 8. PS1-inspired

[O] [Retro](https://blog.playstation.com/2026/12/28/how-modern-indie-games-are-channeling-the-original-playstation-era/) includes the Night at the Gates of Hell maker's account of reducing photographic textures for uneasy realism. [J] C 2–4. Use small, rough colour patches, dark aubergine vertex shade and hard painted cast shapes with a ground blob. Start at a 320 × 240 virtual frame if 4:3 suits the camera. In Blender build simple occluding shapes and resample original textures at a consistent world scale. In three.js render into a low-resolution target, enlarge by nearest sampling and present accessible UI separately. Choose either mild position snapping or colour quantization first. Strong vertex motion makes a precision jump unreliable. Keep collision and camera continuous. Test thin rails during a slow yaw. Replace noisy distant texture with a prefiltered variant. Avoid full-resolution photographic bloom.

### 9. N64-inspired

[O] In [Nintendo's retrospective](https://www.nintendo.com/us/whatsnew/ask-the-developer-vol-24-the-legend-of-zelda-ocarina-of-time-part-2/), developers discuss how Nintendo 64 limitations led to exaggerated identifying features in Ocarina of Time. The later team tested lighting and texture together on a representative tree. [J] Transfer the test. Choose one memorable landmark and place a small moving character against it. Keep exaggerated features legible at the intended virtual resolution. Re-evaluate them if resolution rises. A striking low-resolution brow can become an unintended grimace under detailed shading.

[O] [Retro](https://blog.playstation.com/2026/12/28/how-modern-indie-games-are-channeling-the-original-playstation-era/) provides a related low-resolution readability comparison in A Short Hike. Original N64 hardware attribution for the following settings is not verified. [J] C 0.8–2. Emphasize soft filtered colour gradients, rounded simple silhouettes, lavender distance fog and compact dark-blue oval grounding. In Blender smooth normals across intentional curves and paint vertex sky gradients onto hills. In three.js use linear texture sampling, mipmaps and a short fog transition behind the playable range. Avoid adding PS1-style jitter by habit. Large distant primitives may expose fog interpolation. Compare vertex and fragment versions along a road. A phone can precolour fixed vistas. If bilinear blur destroys eyes, give the facial atlas more area or a separate sampler.

### 10. PS2-inspired

[O] [Retro](https://blog.playstation.com/2026/12/28/how-modern-indie-games-are-channeling-the-original-playstation-era/) quotes the Queen's Domain makers on combining PS2 environmental shapes with an earlier crunchy surface treatment. [J] C 1.5–3.5. Allow richer silhouettes, gradients on baked walls, a dark teal contact shadow and selective hot highlights. In Blender generate a broad baked room map and reserve duplication for visible decorative edges. In three.js add one local character key and a cheap environment highlight. A faint downsampled glow can connect bright windows. Avoid crushing everything through a low-bit filter. Use a soft painted pool for signage. Catch mismatched eras by disabling post and checking silhouettes first. If it becomes featureless, invest in roofline and material breaks. Drop feedback trails on phone.

### 11. Limited palette and dither

[O] [Retro](https://blog.playstation.com/2026/12/28/how-modern-indie-games-are-channeling-the-original-playstation-era/) documents the low-resolution noise problem. The following palette algorithm is [J]. C 1–3. Set named ramps with shared shadow endpoints, for example slate to ochre to cream. In Blender render flat test patches and export palette IDs separately from colour. In three.js quantize after the intended look, before presentation, declaring which space the palette inhabits. For each ramp segment A to B compute t = clamp(dot(pixel−A,B−A)/dot(B−A,B−A),0,1). Skip duplicate endpoints. Choose B where t exceeds (rank+0.5)/16 in a 4 × 4 ordered matrix, otherwise A. Build ranks recursively from rows [0,2] and [3,1] by replacing each quadrant with four times the smaller matrix plus that quadrant's rank.

Anchor to the virtual pixel grid for a screen-print effect or texel coordinates for a painted material. The former crawls over moving actors. The latter aliases in distance. Reduce pattern contrast near silhouettes. Avoid resampling the finished pattern with temporal reconstruction. Compare a diagonal pan with a solid ramp and analyse repetitive high-contrast patterns before review. Precompute small nearest-colour lookup tables to avoid searching a whole palette per fragment.

### 12. Voxel

[O] [Blocks](https://www.minecraft.net/en-us/vibrant-visuals-update) shows reflections, shadow and atmospheric additions in Minecraft's Vibrant Visuals. [J] Preserve editable block ownership even with sophisticated light. C 1–2.5. Use discrete sky and local channels, cool corner shade and crisp stepped cast silhouettes. In Blender prototype repeated unit blocks with shared face colours. In three.js mesh exposed faces by chunk. Seed open sky columns and luminous cells. Propagate to transparent neighbours with a decreasing integer level, retaining the largest contribution per channel. On removal invalidate dependent cells and reseed from surviving neighbours, including borders. A full dirty-region recompute is simpler for small maps. Merge faces only if light interpolation remains equivalent. Check a wall placed across a lit tunnel and then removed. A bright line at chunk boundaries suggests missing neighbour data. Keep fog broad and avoid smoothing away block edges. Budget updates per frame with consistent commits.

## Flat and physical media [J]

### 13. Pixel art

[O] [Sea](https://blog.playstation.com/2022/07/07/a-closer-look-at-the-turn-based-combat-in-sea-of-stars/) reports a custom dynamic lighting pipeline in Sea of Stars. [J] Dynamic behaviour can still respect pixel clusters. C 0.8–2. Use authored cool shadow steps and a compact binary cast shape. In Blender render orthographic proxies at sprite resolution with fixed framing, then collapse colours to ramps and inspect connected clusters. In three.js snap the render camera to virtual pixels while simulation moves continuously. Align shadow and colour grids. Evaluate a light field at virtual resolution. Move a palette index along each object's ramp. Nearest upscale by an integer and letterbox or define a safe cropped area. Disable smoothing and high-resolution glow unless separately designed. Check a one-pixel diagonal move for disappearing feet. A tiny sprite rarely supports a normal per wrinkle. Use a lit alternate sprite instead.

### 14. Illustrated 2D and parallax

[O] [Swords](https://joostdevblog.blogspot.com/2014/11/using-2d-daylight-assets-to-create.html?m=1&showComment=1415454421408) discusses using recolouring and changing apparent depth through smoke brightness. [J] C 1–2 for action and below one for distant layers. Paint cast shapes with one consistent sun. Use a cooler, narrower background family. In Blender generate orthographic layers with transparent edges and IDs. Extend hidden art under occluders by the maximum expected parallax displacement. In three.js draw ordered planes with deliberate alpha handling, tint layers independently and use additive sprites sparingly. No global depth blur on interaction edges. Move to camera extremes to expose empty seams or halos. Test on white and black. Pad RGB under alpha and match premultiplication. A flattened backdrop saves bandwidth when camera movement is negligible.

### 15. Normal-lit 2D

[O] [Godot2D](https://docs.godotengine.org/en/stable/tutorials/2d/2d_lights_and_shadows.html) documents 2D lighting and occluders. [Sea](https://blog.playstation.com/2022/07/07/a-closer-look-at-the-turn-based-combat-in-sea-of-stars/) motivates dynamic response without verifying this particular algorithm. [J] C 1–2.5. Use soft turquoise shade and narrow painted foot contacts. Generate a smoothed height field from distance inside a sprite silhouette in Blender Python, override holes, then derive N = normalize(−dx,−dy,1) from centred differences. Store 0.5N+0.5 as data. In three.js sample colour with sRGB decoding and normals without it. Decode, renormalize and dot with a light vector in sprite coordinates including positive height. Mirror the matching normal component on flips. Rotate directions with the sprite. Use polygon occluders for cast shadows. A normal field alone cannot hide a lamp behind a wall. Sweep a torch round a test dome. If highlights travel backwards, check green convention and transform before repainting. Keep post quiet. Limit overlap by light bounds.

### 16. Clay

[O] [Clay](https://blog.playstation.com/?p=396255) explains scanning actual clay for The Midnight Walk and making fingerprints visible. [J] A code-built approximation should express deformation history. C 1–2. Use rough diffuse bodies, broad muted highlights and soft coloured creases. In Blender union simple volumes, soften joints and stamp shallow nested arcs near pressure points in object space. Keep marks scaled to the imagined maker's fingers. In three.js use roughness around 0.65–0.9 initially, a large environment patch and warm floor bounce. Fake soft edges with localized tint where thickness permits. Avoid wet clearcoat and per-frame random texture. Move a light across the model. If every crevice shines equally, localize the polish mask. Bake tiny indentations to normals on low tier.

### 17. Miniature and tilt-shift

[O] [Mini](https://blog.playstation.com/?p=355737) describes a miniature tilt-shift world map for Little Devil Inside. [J] C 1–2.2. Use a large relative lamp, soft blue-grey grounding, warm wood return and controlled highlight width. In Blender set a high oblique camera and model the actual base thickness. Focus on the playable plane. In three.js use linearized depth and signed distance from a chosen focus plane to control a capped blur radius. A horizontal screen strip is a cheap imitation for a locked camera. It blurs towers incorrectly as the camera moves. Split near and far layers and dilate foreground coverage to avoid bleeding. Start at zero blur on actionable pixels and up to 4 pixels at 720p elsewhere. Turn blur off and verify scale still reads. Phone can use a preblurred far plate.

## Genre overlays [J]

Apply these after selecting a surface language. The relevant maker precedent is linked for the transferable job only. These are not additional claims about a game's implementation. Blender creates proxy and masks. three.js combines them with the chosen card.

Mode and precedent | Form, shade, colour and C | Build, fake, post and proof
---|---|---
Horror [Clay](https://blog.playstation.com/?p=396255) | Silhouette over rough diffuse, hard slit, slate shade, 3–5 | Cut doorway in Blender, gate spill in engine. Fake occlusion with gradient. Lift toe. Check escape in crush simulation.
Cosy [Retro](https://blog.playstation.com/2026/12/28/how-modern-indie-games-are-channeling-the-original-playstation-era/) | Wrapped diffuse, soft berry contact, honey key, 0.8–1.8 | Round touch edges, use shared ramp and painted warm windows. Skip heavy grain. Check faces against wood.
Sci-fi [Remedy](https://www.remedygames.com/article/alan-wake-2-on-playstation-5-pro---behind-the-scenes) | Rough metal, strip shadow, cool hull with amber service, 1.5–3 | Bake seam masks, animate emissive and local spill together. Constrain bloom. Cut power and inspect chrome.
Fantasy [Xrd](https://media.gdcvault.com/gdc2015/presentations/Motomura_Junya_GuiltyGearXrd.pdf#page=6) | Painted diffuse, hard rune-shaped shade, violet and gold, 1–3 | Generate channel IDs, animate a mask in engine. Fake light on adjacent stone. Test inactive state without halo.
Sports [Valve](https://cdn.fastly.steamstatic.com/apps/valve/2007/NPAR07_IllustrativeRenderingInTeamFortress2.pdf) | Neutral diffuse, merged soft grounding, contrasting kits, 0.7–1.5 | Model banks, bake field and track blobs. Avoid ball smear. Compare both sides.
Party [Sea](https://blog.playstation.com/2022/07/07/a-closer-look-at-the-turn-based-combat-in-sea-of-stars/) | Flat ramps, compact ink shade, distinct hue families, 0.7–1.5 | Export lane IDs and mask effects by actor. Fake glow with sprites. Test four overlapping players without hue.
Card table [Mini](https://blog.playstation.com/?p=355737) | Matte card, soft hand shadow, muted felt, 1–2 | Bevel stacks and draw contact ovals. No focus blur on indices. Verify all seats.
One room [Swords](https://joostdevblog.blogspot.com/2014/11/using-2d-daylight-assets-to-create.html?m=1&showComment=1415454421408) | Baked gradients, cool corners and local warm task, 1–3 | Split removable walls and their shadow masks. Toggle with camera. Check cutaway for stranded shadows.
Open area [Blocks](https://www.minecraft.net/en-us/vibrant-visuals-update) | Directional or vertex light, sky shade, compressed far chroma, 1–3 near | Author distance groups, blend to fogged proxies. Check a moving skyline through LOD changes.

[O] The [Rocket League arena update](https://www.rocketleague.com/news/rocket-league-patch-notes-v2-58) describes changing cage geometry to improve ball visibility. An [earlier update](https://www.rocketleague.com/news/patch-notes-v2-47) removed a snowy venue from rotation for visibility issues. [J] Run a ball trajectory against sky, cage, spectators and snow. If failures cluster only around the cage, test wider openings or lower edge contrast before increasing ball glow. Extra glow can erase spin cues at close range. If the fix loses the sense of enclosure, retain strong supports outside the main flight envelope and quiet the mesh behind it.

[O] The [Inscryption creator interview](https://www.gamedeveloper.com/design/how-game-jam-sacrifices-became-inscryption) describes prioritizing icons over portions of card portraits and removing most card text at low resolution. [J] In a dim card room first test a flat, reflection-free card at actual size. If players still confuse the cost and attack values, revise the layout. Brighter felt cannot repair a crowded symbol. Preserve decoration in the larger inspection view. If bluffing relies on portraits, make them visible during the tell.

[O] [Fall Guys patch notes](https://www.fallguys.com/news/dec-22-patch-notes) record both recolouring a rotating obstacle for visibility and fixing an unintended broad shadow in another round. [J] Distinguish these failures. Track the hazard in its worst angular position with shadows off and then with a flat albedo substitute. An unreadable prop in both lighting states needs stronger surface or silhouette contrast. A whole lane disappearing only with shadows enabled warrants checking casters and shadow coverage before repainting every prop.

## Outline decision [J]

Choose silhouette-only geometry for isolated figures. Expand a backface shell along smoothed directions and draw behind the actor with depth testing. For constant screen width, offset clip xy by a normalized screen direction times desired pixels times 2 divided componentwise by viewport size times clip w. Reject near-zero vectors. Split normals can tear the shell. Store a welded expansion direction separately. This costs another draw per outlined part. Screen depth and normal differences can cover many actors in one pass but require buffers. Restrict to IDs, use relative depth differences and suppress internal texture changes. Check hair cards, coplanar clothes, distant fingers, dynamic resolution and occlusion. Remove interior lines before thickening every outline. Strong outlines in a camouflage game may give away the entire mechanic.

## Top 15 rules

[J]

Rule and reason | Exception | Check
---|---|---
Declare invariants for consistency | Deliberate dream break | Rotate camera and source independently
Set contrast after output for portability | HDR needs separate measure | Decode matte samples
Protect largest masses for distance | Inspection close-up | Thumbnail
Anchor strokes to prevent sliding | Screen-print treatment | Pan
Design normals for cel stability | Painted masks | Light sweep
Select shade once to avoid mud | Designed third band | Cast shadow across cheek
Match grid to preserve clusters | Smooth UI | Diagonal travel
Separate baked contacts for motion | Static prop | Lift it
Test LOD lighting for continuity | Intentional cut | Slow approach
Separate era choices for clarity | Explicit hybrid | Disable effects singly
Relight voxel borders for edits | Immutable vista | Close tunnel
Mirror sprite normals for direction | Symmetric unlit sprite | Flip test dome
Ground miniatures for scale | Floating island | Disable blur
Limit outlines for readability | Technical diagram | Smallest actor
Keep genre cues independent of hue | Decorative wash | Greyscale replay

## Numbers table

Value | Unit | Condition | Evidence
---|---|---|---
0.15 | dot threshold | prototype cel ramp | [J]
320 × 240 | virtual pixels | optional 4:3 treatment | [J]
4 × 4 | samples | ordered dither tile | [J]
0.65–0.9 | roughness | standard clay trial | [J]
4 | px at 720p | far miniature blur cap | [J]
2 | nearest filters | toon gradient min and mag | [O] [Toon](https://threejs.org/docs/pages/MeshToonMaterial.html)

## Faults by appearance

[J]

What you see | Possible causes | Test that separates them | Fix
---|---|---|---
Crawling cheek | Noisy normals or threshold | Freeze light and substitute proxy | Smooth field or widen transition
Double shade | Painted cast or AO | Disable each | Select one shade mask
Shrinking eyes | Filter or atlas bleed | Magnify nearest | Increase area or pad
Outline holes | Split normals or near clip | Orbit away from camera | Weld directions or adjust clip
Glowing chunk seam | Stale boundary or face merge | Full remesh without merge | Reseed or split
Plastic clay | Roughness or tiny key | Inspect reflected shape | Broaden source or increase roughness
Cardboard tilt effect | Screen blur or poor contacts | Remove blur | Use plane focus and contact
Pulsing sprite | Fractional camera or unstable palette | Integer replay | Align grids or stabilize remap

## Unknown or disputed

[J] Exact console filtering, bit depths, native resolutions and timing are not verified. N64-inspired guidance is aesthetic. The interview compilation is secondary framing with direct maker testimony. No dedicated maker breakdown was verified for every genre overlay or for the proposed normal-map and dither implementations. These are original methods. No exported comparison scene was run.

## Sources

- Basic <https://threejs.org/docs/pages/MeshBasicMaterial.html>
- Toon <https://threejs.org/docs/pages/MeshToonMaterial.html>
- Remedy <https://www.remedygames.com/article/alan-wake-2-on-playstation-5-pro---behind-the-scenes>
- Valve <https://cdn.fastly.steamstatic.com/apps/valve/2007/NPAR07_IllustrativeRenderingInTeamFortress2.pdf>
- Xrd <https://media.gdcvault.com/gdc2015/presentations/Motomura_Junya_GuiltyGearXrd.pdf#page=6>
- Swords <https://joostdevblog.blogspot.com/2014/11/using-2d-daylight-assets-to-create.html?m=1&showComment=1415454421408>
- Retro <https://blog.playstation.com/2026/12/28/how-modern-indie-games-are-channeling-the-original-playstation-era/>
- Blocks <https://www.minecraft.net/en-us/vibrant-visuals-update>
- Sea <https://blog.playstation.com/2022/07/07/a-closer-look-at-the-turn-based-combat-in-sea-of-stars/>
- Godot2D <https://docs.godotengine.org/en/stable/tutorials/2d/2d_lights_and_shadows.html>
- Clay <https://blog.playstation.com/?p=396255>
- Mini <https://blog.playstation.com/?p=355737>
- Nintendo retrospective <https://www.nintendo.com/us/whatsnew/ask-the-developer-vol-24-the-legend-of-zelda-ocarina-of-time-part-2/>
- Arena update <https://www.rocketleague.com/news/rocket-league-patch-notes-v2-58>
- Snow venue <https://www.rocketleague.com/news/patch-notes-v2-47>
- Card interview <https://www.gamedeveloper.com/design/how-game-jam-sacrifices-became-inscryption>
- Party update <https://www.fallguys.com/news/dec-22-patch-notes>
