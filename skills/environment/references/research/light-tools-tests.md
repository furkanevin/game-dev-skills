# Lighting tools and desktop tests

2026-12-28. Local measurements on Windows. The three tools are under the MIT licence. No packages were installed. The original research uses [J] for proposed thresholds. The timings, error values and question counts here come from actual runs. Conclusions apply to these fixtures.

**14 of 14 deliberately injected cases raised a relevant review question.** This measures sensitivity to these examples after tuning. It does not measure accuracy on new games. Two controls at two sizes generated zero questions in the final run. A scene can still look poor with no questions.

Case sheet · Full review · Numeric results · Tone comparison · Room comparison · Renderer and map checks

## Integrate

Use [light_lab.js](../../scripts/light_lab.js) with a paused WebGLRenderer game. The capture driver serves this module at /light_lab.js. Provide an import map or bundle that resolves three to the same version used by the game. Expose the options only after assets and shader warmup are ready.

~~~js
window.lightLabOptions = {
  renderer, scene,
  cameras: {entry: entryCamera, seat: seatedCamera},
  subjects: {cards: cardGroup, rival: opponent},
  groups: {key: [pendant], windows: [windowLeft, windowRight]},
  closed: true,
  render(camera) {
    scenePass.camera = camera
    composer.render(0)
  }
}
~~~

Use simple ASCII names with letters, digits, underscores and hyphens. Objects and lights must belong to the scene. Include all relevant lights. A group alone disables other direct lights and scene.environment. Emissive surfaces, baked contributions, the visible background and material-local environment maps can remain. The minus view removes that group from the original. A changed pixel does not prove the light is useful.

The callback must synchronously draw the chosen camera to the renderer canvas without changing the game state. Keep device pixel ratio at one for viewport-sized captures. Reset temporal effects before each sample or bypass them. Restore the host's active camera reference in your own callback if it matters outside capture. The module cannot roll back arbitrary callback mutations. For a custom harness import capture and return its filename dictionary from window.runLab(). The example scene uses this hook for batches. The deformation test exercises the direct options interface.

From a trusted local web root run Node 22 with the path to [capture.mjs](../../scripts/capture.mjs). The server exposes that directory on loopback port 8874 during capture. Keep credentials and private files out of that root. Set CHROME to override the Windows executable. Use separate output directories for unrelated runs. Matching names are replaced. The driver starts a temporary profile under the working directory and uses Chrome's local debugging port. It requests browser shutdown in finally. Split large captures into batches within the 100-second watchdog. PNG data is held in memory. Sizes are CSS viewport sizes, so verify the game also resizes its canvas.

~~~powershell
node ../tools/capture.mjs index.html 480x270,800x450 out
py -3 ../tools/check_frames.py out/480x270
py -3 ../tools/check_frames.py out/480x270/table --before earlier.png --reference aligned.png
py -3 ../tools/check_frames.py --frames out/480x270/sequence --fps 12
~~~

[check_frames.py](../../scripts/check_frames.py) uses Pillow and NumPy. All three tools provide --help. With multiple views supply a baseline directory containing VIEW/final.png per view. Both comparison options require registered images of equal size. Current subject masks define the regions for both images. This is inappropriate for a reference with different geometry or framing. Signed differences use red for brighter and blue for darker, at fourfold luminance gain. The regression used the same clean control for both comparison interfaces to test plumbing. No external aesthetic reference was evaluated.

## Read the evidence

Each view contains final, restored, grey, half, double, clay, subject masks, group images and meta.json. Render counters cover the game's full callback with automatic counter reset disabled. Memory figures are renderer counts. The horizontal directional shadow estimate assumes metres and divides span by map width. Perspective estimates use the plane at the distance to the scene origin. For spots and point faces replace that distance with the real receiver depth when judging contact detail. Sloping receivers and differently scaled worlds change density. A shadow configuration warning is a lead.

Image measurements assume opaque SDR sRGB. The output histogram has 256 greyscale bins. Zone boundaries use decoded display luminance at 0.18 times 2 raised to −5, −2, 0 and +2. In order, the colours are near-black, blue, green, yellow and red. This cannot recover clipped raw HDR energy. The checker records single-channel saturation separately from all-channel white at 254 and black at 2. The contour test compares inside and outside samples along eight candidate directions. Red marks local ratios below 1.5. A question appears above one third weak. A separate ring supplies median background luminance. The 160-pixel thumbnail ranks four-connected extreme blobs by total deviation from median brightness. A red rectangle marks a winning component missing the subject. Large sky regions can dominate this heuristic. It cannot predict a player's gaze.

The sunlight preview adds a linear veil and reduces contrast. The crush preview maps codes below 12 to zero. Neither models a particular display. The band probe counts repeated shallow steps along rows and checks palette size. Restricting the question to low code counts reduced false positives on smooth rendered gradients. It misses fine bands inside otherwise rich images. Table diagnostic sheet and light groups show how to inspect a question.

**Do not autoplay the synthetic sequence.** Offline screening uses ordered PNGs at a supplied constant rate. Orange shows the fraction making a qualifying transition. White marks mean absolute luminance change. The script tracks opposite excursions through local extrema, counts transitions in a rolling window, and asks about eight or more transitions. Repeated red changes and large motion are separate conservative triggers. It cannot evaluate missing frames, real viewing angles, formal red chromaticity thresholds, patterns, HDR or the entire combined area rule. No safety certification is implied. See [flash guidance](light-craft.md).

## Injected faults

The contact sheet includes both controls. Each row below records a relevant question, its ambiguity and whether the matching clean version triggered it at 480 × 270. The flash test has no clean animated control.

Fault | Which tool found it | Missed or ambiguous | Clean false alarm
---|---|---|---
Card colour texture left untagged | JS map-role audit | Intentional linear byte colours can look identical | No
Two OutputPass stages | Python dark-region lift against control | Leak and bloom also triggered this question. Cannot identify the exact pass | No
Shadow acne | JS positive bias warning, stripes visible in picture | Used front-face depth and coarse Basic shadows. No general stripe classifier | No
Floating shadow | JS excessive negative bias | Distance of detachment is unmeasured | No
Cropped shadow volume | JS subject box outside light camera | Partial clipping and distant off-camera casters can escape | No
Environment in sealed room | JS no-environment delta, 51.03 mean RGB codes | Requires closed declaration. Cannot prove which wall leaks | No
Inactive edge light | JS minus-edge delta zero | Zero intensity and hidden receiver are indistinguishable | No
Flat fill | Python fill influence 133.95 against key 0.41 | Fill and key names required. Acne also skewed this ratio | No
Cards match felt | Python weak contour 80.5% against 0.7% | Detects contrast loss without knowing ranks | No
Clipped cloth | Python 67.8% of visible felt near white | Deliberate white panels also qualify | No
Crushed corner and room | Python 74.8% of frame near black | This was broad underexposure. Small unlabelled corners may escape | No
Excess bloom | Python broad veil against baseline and 100% weak card contour | Flat fill can create the same veil | No
Quantized yard | Python restricted code count | Intentional limited palettes also qualify | No
Alternating table exposure | Python 11 transitions at peak, 12 fps | Red and motion flags are deliberately conservative | Unmeasured

Early builds flagged ordinary gradients as bands and the original dark mailbox as weak. The first acne setup mostly darkened the ground. The final injected case uses 512² Basic comparison, front-face depth, zero normal offset and positive 0.00025 bias. Acne image shows the characteristic pattern. The suite detects these examples through metadata, pictures or both. It cannot distinguish maliciously wrong metadata from intentional style.

## Restoration and failure tests

verify.py compared 19 final and restored PNG pairs byte for byte. All matched. The module also checks original mesh material references, light visibility, background, fog, scene environment and exposure. A forced exception during clay rendering checked cleanup in state.html. Both shifted cameras showed identical nonzero silhouettes in clay and ID views on a rotated bone, active morph and alpha-cut texture.

Clay uses shared rough grey behaviour with material variants to preserve cutouts and sidedness. Raw ID views bypass post. Transparent blending, sprites, lines, custom vertex animation, outlines, refractive objects, camera distortion and temporal reconstruction may require game-specific masks. Skinning and morphs use the existing mesh objects. Tests establish restoration of the observed properties and pixels. Renderer statistics, internal caches, frame counters, shadow allocations, automatic world matrix updates and external history cannot be restored exactly by this tool. Use a disposable development instance for stateful renderers.

## Renderer and Cycles proof

extract.py assembled both Markdown entry points from their shared body and matching headers and endings. WebGL enabled preserveDrawingBuffer for capture. The modules exposed renderer for inspection. Chrome rendered a visible cube and shadow through WebGL and WebGPUBackend, revision 188. WebGPU had the example bloom enabled. Its raised background is visible in the sheet. These were execution checks, not numerical backend parity. The main diagnostic module was tested on WebGL only.

bake.py built a six-metre open room with two walls and two blocks. The Blender 4.5 background run used three threads, Cycles, a 512² atlas, six pixels of extension and 64 samples. It executed the report script with those settings and a reusable test directory. The direct plus indirect static EXR went onto uv1 through channel 1, LinearSRGBColorSpace, V reversed, gain π. AO used NoColorSpace and the same coordinates in an isolated view. It was excluded from the comparison to avoid double occlusion. The camera was orthographic, six metres square, looking down from eight metres with a 384² image. Blender used Standard. The runtime used sRGB output without a film curve.

**The original save instruction changed the numbers.** With Linear Rec.709 selected for the generated EXR image, the static red 75th percentile rose from 0.255014 to 0.542018 on reload. More samples and an explicit black world did not cure it. Non-Color preserved the original numerical values in all four checked products at the sampled percentiles. The runtime still treats lighting as linear colour. This is a correction to this specific save path. Never blindly apply an extra gamma decode.

measure.py decoded both PNGs to display-linear luminance and compared identical pixel coordinates. Even columns with reference above 0.02 fitted one least-squares gain. Odd columns evaluated absolute relative residual with denominator floored at 0.02. These are spatially adjacent samples and one view. The all-pixel absolute column uses the original π gain.

Variant | Mean absolute Y | Fitted gain | Held-out median relative | Held-out p95
---|---:|---:|---:|---:
Original save | 0.07927 | 2.457 | 19.71% | 120.81%
Correct save, wrong row order | 0.19971 | 2.970 | 100% | 100%
Correct save and row order | 0.00306 | 3.138 | 1.23% | 4.70%

Comparison sheet shows the largest remaining error near contact edges and noisy shadow interiors. The lower middle decoded diagnostic in proof.png deliberately decodes an already corrected map a second time. The corrected path is roomtrue. The comparison includes display quantization and does not prove raw radiance identity. The AO plate was checked visually. No KTX transcode was run.

## Measured GPU time

Benchmark ran twice on the revised yard at 800 × 450, one CSS pixel per render pixel, headless Chrome with default ANGLE. The debug renderer reported NVIDIA GeForce GTX 1650 D3D11. WebGL 2 elapsed queries wrapped four draws per batch, divided to milliseconds per frame. Each case warmed five draws then recorded nine batches per run. A one-pixel readback after each batch forced completion outside the timed commands. Each case returned nine queries and GL error zero. Run one and run two include the separate wall clock data. Fixed order, short runs, other desktop use and GPU clock changes limit precision.

Case | Median ms run 1 | Median ms run 2 | Run 2 p10–p90 ms
---|---:|---:|---:
1 unshadowed point | 0.203 | 0.224 | 0.173–0.326
4 points | 0.298 | 0.298 | 0.296–0.313
8 points | 0.487 | 0.477 | 0.475–0.654
Spot 512² | 0.634 | 0.671 | 0.567–0.781
Spot 1024² | 0.690 | 0.675 | 0.529–1.087
Spot 2048² | 0.701 | 0.711 | 0.652–1.208
Point 1024² per face | 1.044 | 1.006 | 0.814–1.198
Composer base | 0.282 | 0.246 | 0.218–0.299
Composer plus bloom | 0.449 | 0.433 | 0.398–0.485
Composer plus depth AO | 0.613 | 0.630 | 0.569–0.763

The direct cases used an antialiased WebGL canvas. Shadowed cases replaced the unshadowed lights with one updating PCF caster. Spot and point coverage differ. Shadow map size differences overlap the noise. Point exceeded spot at 1024 by about 0.33–0.35 ms. The composer cases used one unshadowed point, a half-float intermediate and OutputPass. UnrealBloomPass added about 0.17–0.19 ms. A custom full-resolution twelve-tap depth comparison including an extra geometry pass added 0.33–0.38 ms. This inexpensive AO approximation can halo silhouettes. It is not a measurement of GTAO or a removed WebGL addon. These costs exclude the diagnostic capture, game simulation, input, display and thermal soak.

## Visual review

The early table had disembodied hands, a dark face and soft rank marks. Moving the window return, changing the camera, adding arms, sampling the card texture anisotropically and using a multisampled target improved the final table. The lamp now clears the head. The window remains a strong competing patch. The rank letters are still small at 480 pixels. A real card game should offer enlarged indices or an inspection view.

The early yard looked washed out. Reducing fog density from 0.037 to 0.016 per metre, changing the camera and giving the mailbox a brighter face and label improved the final yard. The repeated paving and angular grass still look mechanical. The mailbox contour is 27.5% weak at 480 pixels. No automated flag establishes that a player will choose the path.

The six-operator comparison keeps exposure fixed. Neutral gives vivid felt and clear pale cards. AgX reveals floor shading but softens the colour separation. Reinhard makes the cards look greyer. Cineon loses much of the room. Equalizing exposure by a neutral witness would answer a different question.

## Reproduce from lab

Run one command at a time. The Blender command writes a disposable fixture and refreshes bake_trial. Preserve original evidence before overwriting. The original broken-save image remains in out/encoding-error.png. No test needs a package install.

~~~powershell
Set-Location lab
py -3 extract.py
& 'C:/Program Files/Blender Foundation/Blender 4.5/blender.exe' -b -t 3 --factory-startup --python-exit-code 1 -P bake.py
node ../tools/capture.mjs proof.html 480x270
node ../tools/capture.mjs state.html 320x180
node ../tools/capture.mjs index.html 480x270,800x450
node ../tools/capture.mjs 'index.html?bad' 480x270
node ../tools/capture.mjs 'index.html?bench' 800x450
Copy-Item out/800x450/bench.json out/bench1.json
node ../tools/capture.mjs 'index.html?bench' 800x450
py -3 measure.py
py -3 ../tools/check_frames.py out/480x270 --before out/control --reference out/control
py -3 ../tools/check_frames.py out/800x450
py -3 ../tools/check_frames.py --frames out/480x270/sequence --fps 12
py -3 verify.py
~~~

The sandbox denied process inspection. Scoped PowerShell checks outside it found no lab Chrome or Blender process before resuming or after the runs. Blender ran outside the sandbox for local background rendering. The Node driver needed local server and headless browser access and ran with that permission. No ordinary user browser session was targeted. The early driver reused the first viewport on hash navigation. The corrected driver forces a document reload and verification checks the actual PNG dimensions. Temporary headless profiles were removed. No phone, human review session, calibrated monitor or formal flash analyzer was used.
