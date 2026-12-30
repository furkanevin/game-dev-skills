# Speed

What costs is rarely the number of particles. It is **how many times each pixel is painted** (overdraw), then stutter at first use, then many materials.

## Order of work
1. **Measure in the real place** on the weakest target, and note device, size, warm-up, how the picture was awaited (one per frame or many queued at once: results differ), and three runs: whole frame at worst moment, and slow frames, not the average. Two games with 60 on average can have worst times of 19 or 67 ms **(S)**.
2. **What is it?** Half the canvas size → faster: pixels. Half the number → faster: calculation or upload. Neither → draw calls, scripts, something else. Only the first time → preparation.
3. Repair the largest one, measure again.

## Pixels
- **Drawings that change every frame** cost twice, drawing and upload: time both, stop uploading when only strength changes, and let growth run on the graphics card (each piece knows its start and duration, one clock).
- **Trim cards.** Empty corners are painted too. Cut-out shape with 6–8 corners.
- **Fewer and larger layers with better drawing.** Close to the camera a single puff can cover the picture ten times: fade and remove near ones.
- **Half resolution for soft things.** A quarter of the pixels, put together with depth. An old measurement: 46.9 → 14 million painted pixels, 25 → 46 pictures per second **(S)**. Keep sparks and edges at full size.
- Solid or cut-out where possible (debris, leaves, cartoon smoke).
- Phones paint in tiles: additional passes, reading the picture back (distortion, bloom) and transparency are especially dear there.
- Bloom small, distortion rare, no refraction for each drop.

## Stutter on first use
A shader is built, a texture is uploaded, memory is taken: exactly at the first blow. The maker of a public three.js spell collection got this complaint and solved it by preparing all spells on the loading screen **(S)**. Load everything → build with the *real* lights and settings (`compileAsync`) → draw once invisibly small → fill the pool. Test: reload, first hit, record.

## Calculation
Fixed pools; no objects per frame; one buffer, upload only the used range; sleep out of sight (but events continue); far: every second frame; surroundings by simple shapes instead of real collisions; only 1–3 pieces truly collide.

## Memory
RGBA picture: width × height × 4 × 1.33. 1024² ≈ 5.6 MB, 2048² ≈ 22 MB on the graphics card, no matter how small the file. Compressed formats (KTX2) for colour; check masks for blocks. Share noise pictures. On leaving the scene free geometry, material, texture.

## Quality levels
Each effect has a list: **never leaves** (danger edge, contact, state, owner) → main shape → residue → light on neighbours → secondary bits → shimmer. Lower levels take from the end. Density by *weight*: 60 % of the bits but slightly larger. Levels change the picture, **never the rule**: smoke that hides must hide equally for all.
No general particle limit is given here on purpose: no trustworthy figure exists for "phones". Measure.

## Test
Worst real moment plus twice as many; camera inside the cloud; first use; ten minutes warm on the phone; return after a scene change and compare memory; tab hidden for a minute and back.
