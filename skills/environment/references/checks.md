# Checks

Known faults and fixed questions. For everything unknown use [inspection.md](inspection.md) first. Longer lists: [place](research/environment-verification-and-faults.md), [light](research/light-performance-and-verification.md).

## Review
Describe what is visible, then judge. Largest fault first, with place and cause.

| Ask | Fails when |
|---|---|
| Could this place be in another game unchanged? | Yes |
| Who was here an hour ago? | No answer in the picture |
| What is the eye's first stop? | Not the thing the player needs |
| Does the 160 px thumbnail still work? | Even grey, or a lamp wins |
| Without colour and texture, is it still a place? | Boxes |
| Can you point to every light's source? | One comes from nowhere |
| Does every object stand, hang or grow? | Something floats, sinks or crosses |
| Are sizes right beside a person? | Doll's house or giant's |
| Is the object that carries the story recognisable from where it matters? | Only its maker knows what it is |
| Is the wanted feeling there in the first second? | You must explain it |
| Do trees, grass, cloth, smoke and water answer the same wind? | Anything outdoors stands still |
| Are the conditions of the feeling true (cosy = closed, dry, storm outside)? | An open door in a warm shelter without a reason |
| Does one material change colour or pattern without a reason? | Yes |
| Do people belong to the light? | Brighter, flatter, no contact |
| Do materials differ without colour? | All one plastic |
| Is there calm? | Detail everywhere, or nowhere |
| Does wear have causes? | Same dirt on everything |
| Does the way back work? Other seat? Other state? | Only the beautiful view does |
| Do effects hide something? | Worse picture when they are off |
| Does it work small, in sunlight, on the weak phone? | Reading is lost |
| Does it look generated? | Pointless detail, false text, impossible joints, same object everywhere |

### Score
**Agents score themselves too high.** In a test the builder gave 8 as its lowest score after five rounds and clean tool reports; an outside look gave 5 to 6.5 for the same pictures (dim room, story object not recognisable, doll-like person). Clean tools say that known faults are absent. They never say that it is good.

0–10 separately: **idea and unity · layout and scale · light · materials and contact · life and story · readability in play · speed.** The lowest decides. State who scored; the builder's own number does not count.

## Tools
Python 3 with Pillow and numpy, Blender 4.5, Node 22, Chrome. All work on copies and restore what they change.

### Light: capture the running game
1. In a development build, expose the scene once everything is loaded and pause the game's own loop:
```js
window.lightLabOptions = {
  renderer, scene,
  cameras: { entry: entryCamera, seat: seatCamera },     // simple ASCII names
  subjects: { cards: cardGroup, rival: opponent },        // what must be seen
  cameraSubjects: { entry: ['cards', 'rival'], seat: ['cards'] }, // optional: which subjects belong to each camera
  groups: { key: [pendant], fill: [hemi], window: [windowLight] },
  sky: [skyDome, cloudGroup],                             // optional outdoors: meshes treated as sky background
  closed: true,                                           // a room without sky
  render(camera) { scenePass.camera = camera; composer.render(0) }  // the game's real drawing
}
```
2. From the folder that contains the page **and everything it loads** (with `../node_modules` in the import map that is one level up; then pass `game/index.html`). Only trusted files, it is served on `127.0.0.1` on a free port by default:
```text
node <skill>/scripts/capture.mjs index.html 480x270,800x450 out
node <skill>/scripts/capture.mjs --port 8874 index.html 800x450 out
python <skill>/scripts/check_frames.py out/800x450
python <skill>/scripts/check_frames.py out/800x450 --before old/800x450 --reference concept.png
python <skill>/scripts/check_frames.py --frames sequence_folder --fps 12
```
3. Open `report.md`, then `review.png` and `groups.png` of **every** camera.

Notes that save an hour:
- The page needs an import map (or bundle) for `three`; the module uses the page's own copy. `capture.mjs` picks a free port by default (`--port N` overrides it) and adds `labViewport=WxH` to the address; ignore it. Asking for a page or asset outside the served folder fails with a clear message telling you which folder to run from.
- Declare `cameraSubjects` when cameras show different parts of the place. Without it, `check_frames.py` does not ask `"Is X hidden?"` in views where the subject projects outside the frame, while still catching subjects occluded or turned invisible inside the frame.
- Outdoors (`closed: false`), `light_lab.js` writes `sky.png` from `scene.background`, any declared `sky` meshes, and detected sky domes/clouds. Sky is ignored as a competing bright mass and is only mentioned when more than a third of a declared subject's sky border falls below 1.5 contrast.
- `"Did state or history change during capture?"` prints the measured mean RGB difference (0–255) and tolerance (default `0.05/255`, configurable with `--repeat-tol`) so 1-LSB raster jitter is ignored while real unpaused animation or unrestored state is caught.
- Outdoors by day (`closed: false` with bright sky or bright lit clay), `check_frames.py` uses `clay.png` (18% grey) alongside `final.png` to ask `"Is the shaded half of the picture nearly black by day?"` without confusing dark paint for missing fill.
- Lights kept for another state: set `visible = false`, not intensity 0, or each asks "does this light change anything?".
- With `closed: true` any environment light that changes the picture is questioned, also a weak one meant for metal reflections. Then the answer is "intended", with the reason.

You get per camera: final, grey, clay, half and double exposure, `sky.png` (outdoors or when `sky` is declared), a mask per subject, each light group alone and missing, and `meta.json` with lights, shadow millimetres per pixel, colour spaces, draw calls, subject framing, and repeat-capture diff. Name the groups `key` and `fill`: the flatness question needs these names. The page's canvas must follow the window size. WebGLRenderer only; `CHROME` sets another browser path.

**What it cannot see (T).** Verified on 6+ planted faults across indoor and outdoor pages (environment leak through wall, blown wall under `NeutralToneMapping`, black shade by day, occluded and invisible subjects, competing bright rival, wrong colour spaces, sky-blending subject, and state drift during capture) while dropping false questions on the good scenes from 67 to 30 across 17 views. It intentionally does **not** ask whether all surfaces share one hue under the light, because warm tungsten interiors legitimately concentrate >90% of chromatic pixels in one hue wedge and cannot be separated from an unintentional wash without an authored palette. It also cannot tell acne from other stripes without the bias value, a deliberate palette from banding, or a leak from a second conversion. No question never means good. Never play a flickering sequence to people before it was checked, and this check is not a medical certificate.

### Place: inspect the exported file
```text
blender -b --factory-startup --disable-autoexec -t 3 --python-exit-code 1 -P <skill>/scripts/inspect_scene.py -- room.glb --config room.json --out review
```
`room.json` is your relation list. Everything is optional; the more it knows, the fewer questions. Coordinates are Blender's: metres, **Z up**, also for a glTF file.
```json
{
  "ranges": {"Mug*": [[0.07,0.13],[0.07,0.13],[0.08,0.13]]},
  "relations": [
    ["Mug*", "rests on", "Counter"],
    ["Lamp", "hangs from", "Cord"],
    ["Print", "fixed to", "Wall"],
    ["Roof", "overhangs", "Walls"],
    ["Foundation", "embedded", "Terrain"],
    ["Lining", "embedded", "Wall", 0.03]
  ],
  "embed_tolerance": 0.005,
  "eyes": [[0,-2,1.55]], "targets": ["Menu"], "min_visible": 0.5,
  "walk": {"floors": ["Floor"], "walls": ["Wall*","Counter"], "start": [0,-2], "doors": [["Entry","JambLeft","JambRight",0]]},
  "ignore": []
}
```
Also possible: `"assemblies": {"Stool*": ["StoolSeat*","StoolLeg*"]}`, `"moving": ["Door*"]`, `"feet"`, `"text"`, `"texels"`. `python inspect_scene.py --help` explains them without Blender.

1. **Name or parent the parts of each object** before export. Parts with one parent, one named collection or one assembly rule count as one object, so its inner joints are not reported. Touching parts without real names are grouped, with a reminder.
2. Declare relations, moving parts, sizes, eyes, targets and the walk area. An undeclared contact is a question: declare it if it is right.
   - Use `"overhangs"` for roofs, gables, galleries, or hulls that sit on a support while extending horizontally beyond its footprint (still catches floating or detached roofs).
   - Use `"embedded"` for foundations, walls, and posts sunk into a sloped terrain; an optional 4th number sets a per-relation tolerance in metres (or set `"embed_tolerance"` globally).
   - Objects declared `"rests on"` a sloped terrain allow modest rigid seating across the local slope while still flagging all-feet floats, all-feet sinks, and flat-floor errors above `--gap`.
   - Corner stones or trim in the same assembly or declared `"embedded"` / `"fixed to"` a target within 15 cm of its surface do not count as `"sight blocked"`.
   - Auto tour cameras (`corner*`) lift above declared/detected ground and escape upward-facing hill surfaces, framing `walk.bounds` when provided.
3. Read `report.md` from the top: **Look first** (floating, crossing, broken relation, doubled, wrong size, mirrored, inside out, blocked route or view), **Probably intended, confirm**, then **Counts only**. One row stands for a whole pattern and shows its worst case. `report.json` keeps every single finding.
4. Fix, export again, run again.

`ignore` removes objects from **every** test and picture. Do not use it to make a list short.

**Tested (T):** All 21 planted faults across `broken` and `pathbroken` stay in the first two sections (identical counts on `cafe2`, `cafe2-all`, `grove2`, and `terrace`). On an outdoor sloped headland (`headland.glb`), Look-first rows dropped from 61 to 26 with `headland.json`, removing false overhanging-roof, flush-quoin sight-block, slope-seating, and under-hill tour-camera faults while catching real floating/clipping geometry and 4/4 planted outdoor faults.

**It cannot see:** movement, transparency, shader deformation, spelling, two unnamed objects that touch, deep crossings **inside** one object, beauty. Obstacles for walking are boxes, so rotated walls look thicker.

### Place: measure the running game
```js
import { probeScene } from './scene_probe.js'          // development only, WebGLRenderer
const report = probeScene({ renderer, scene, camera, poses: [{ position: [0,1.6,4], target: [0,1,0] }] })
console.table(report.poses)
```
Per camera: draw calls, triangles, texture estimate, repeated objects worth instancing, objects drawn but nearly invisible, layers of transparency, flickering faces, popping between two poses, empty and crowded parts of the picture. It draws a copy, without effects, characters with bones or your own vertex shaders, and does not measure time.

## Automatic checks
| Check | Look into it when (start) |
|---|---|
| Units and size against the list | More than 15% off, or outside the given range |
| Feet above or under the surface | More than 5 mm for furniture |
| Crossing of unrelated objects | More than 5 mm |
| Same mesh in the same place | Any |
| Negative scale, mirrored text | Any |
| Texture density between neighbours | Factor 2 |
| Colour textures not sRGB, data textures sRGB | Any |
| Pure white or black in the task area | More than 1% |
| Goal against the ring around it | Contrast below 1.5 on more than a third of its outline |
| Light that changes no picture | Any |
| Shadow pixel size | Larger than half the smallest important shadow |
| Flashes | More than three in a second |
| Doors, turns, stairs with the real body | Any failure |
| Slow frames | Worst 1% above twice the frame time |
| Shaded half by day (outdoors, non-sky) | Clay shaded median below 0.012 and final below 0.008, or over 30% of shaded half near-black (<=12/255) |
| Subject against sky border | Contrast below 1.5 on more than a third of its sky-facing outline |
| Capture repeatability | Mean RGB diff above 0.05/255 between initial and restored shots, or unrestored scene references |

These numbers start a question. Never widen one just to make a warning go away.

## Seen → cause → test → fix: light
| Seen | Likely causes | Test | Fix |
|---|---|---|---|
| Flat, dull | Too much fill, light from the front, sky light indoors | Main light alone | Cut fill, move the light, darken surfaces |
| Everything grey or milky | Fog, raised blacks, double conversion | Turn off fog, then grading; 128 patch | Remove the guilty one |
| Too dark on phones | Middle too low, trust in one's own screen | Phone in a bright room, value histogram | Raise the middle, not the blacks |
| White cloth, cards or snow burn out | Exposure, base colour too bright, bloom | Half exposure | Base colour below about 0.8, then exposure |
| Colours differ from the texture | Colour space, tone curve, coloured light | Unlit patch | Mark textures, one conversion |
| Object floats | No contact shade, bias too high, really floating | Shadow off, view from the side | Position first, then bias, then contact |
| Stripes on surfaces | Shadow accuracy | Shadow off | Fit the camera, small bias |
| Shadow ends in a line | Shadow camera too small | Show its box | Fit or cascade |
| Edges of shadows crawl | Shadow camera moves smoothly | Slow pan | Whole-pixel steps |
| Light through walls | Open or thin wall, lamp without shadow, probe | One lamp at a time | Close wall, limit range, split probes |
| Closed room is lit | Environment light everywhere | Environment to 0 | Per room strength |
| Dark lines at wall joints in a bake | UV gap, padding, overlap | Look at the atlas, then distance | More gap, one island |
| Person looks pasted in | Other light, no contact, no fog on it | Grey ball beside the person | Same light set, probe, contact |
| Black eyes | Lamp straight above | Bounce card test | Brighter table, lower or wider lamp |
| Two suns | Two strong shadow directions | One at a time | One leader |
| Lamp glows, room does not | Emission without light | Turn it off: nothing changes | Add its pool |
| Light goes out, room does not | Baked with it | Switch | Separate layers |
| Night looks like blue day | Too bright, too colourful | Without sky | Fewer light areas, less colour |
| Beautiful still, restless in motion | Thin highlights, noise, bloom, flicker | Slow pan | Larger shapes, more roughness |
| Colour bands in the sky | Few steps, compression | Another device | Small noise at the end, better format |

## Seen → cause → test → fix: place
| Seen | Likely causes | Test | Fix |
|---|---|---|---|
| Doll's house | Eye height, thick edges, big props | Person beside it | Camera first, then sizes |
| Asset collection | Different edges, density, age | Grey light side by side | One rule, change the minority |
| Empty | No use, no groups, walls without depth | Follow one person's day | Three traces, openings, one movement |
| Crowded | Equal contrast everywhere | Blur | Join, darken, remove |
| Pattern repeats | Unique stain in the tile, same turn | Ten metres in one view | Take it out, add single events |
| Shimmer at distance | Detail smaller than a pixel | Stand still, then move | Larger shapes, reductions, fewer leaves |
| Surfaces flicker | Two in one place, depth range | Hide one | Delete, or separate |
| Holes to the sky | Missing or turned faces | Both sides visible | Close, turn |
| Dirt over things lying on top | Decal hits all | Decal alone | Limit receivers |
| Cloth, snow or grass goes through things | Made separately | Section view | Build from the finished inner surface |
| Player walks the wrong way | Accidental bright spot or line | Cover it | Weaken the rival |
| Door ignored, wall tried | No common language of use | Ask a stranger | Same handle, frame and light for all usable ones |
| Stuck on nothing | Rough collision | Show collision | Simple shapes, no small steps |
| Camera in the wall | Only the body was tested | Walk along walls | Sphere around the camera, room |
| Dead although pretty | Nothing answers | Wait 30 s | One slow movement, one reaction, sound |
| Good here, wrong in the game | Other renderer, units, colour, old file | Exported file, same camera | [building.md](building.md) "Prove that the change arrived" |
