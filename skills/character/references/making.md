# Making it: routes, sheets, AI tools, bases

Prices, licences and evidence, read 28 December 2026: [production 2](research/production-and-pipeline-2.md), sections 10–11. Read the official page again before relying on any of them.

## Choose the route by the hardest part

| Style or need | First route | Human attention goes to |
|---|---|---|
| Low poly, toy, bean, blocky | build with script or box modelling on a shared skeleton | proportion, face, cast contrast |
| Smooth cartoon, clay, plain animals | sculpt masses, or signed-distance or metaball blends → remesh → clean mesh | profile, lids, mouth, hands |
| Detailed creature or animal | approved sheet → image-to-3D → rebuild and clean → own rig | joints, mouth, back side |
| Anime | anime character tool or human base plus authored head | face at every angle, hair |
| Realistic-ish people | parametric human base (for example MPFB, CC0 core assets) → reshape → own clothes | face, fit, fabric |
| High realism | dedicated character creator, scan or an artist | everything near the face |
| Many plain characters | ready CC0 base with own heads, outfits and materials | escaping the stock look |

Ready bases save anatomy, loops and weights. They also bring a familiar look, so change proportion, face, posture and clothing, not only colour.

If the team has no route that reaches the wanted quality, say so early and offer: another style, a paid tool, or an artist for the hard part.

## Concept images
1. Write the prompt from the unity sheet: world, person, life in the body, attitude, *then* clothes, *then* style, *then* view. Say what must be absent.
2. Make 3 or more directions that differ in idea. Judge at thumbnail size and in black.
3. Pick one, then correct it by editing that image, not by starting over.
4. Ask for front, side and back at one scale, arms slightly out, flat light, plain background. Then close-ups of face, hands and feet.
5. List every disagreement between views and decide.
6. Mark what the picture hides: under the hat, inside the mouth, soles, how straps fasten.

Watch for the usual look of generated characters: too many belts and badges, details with no purpose, symmetrical beauty, glossy surfaces, dramatic light, a detail that changes sides. Remove, simplify, give reasons.

### How many views?
Asking an image tool to redraw the approved picture from many angles helps, with limits. More pictures are not automatically more truth: every generated view is a new guess.

1. **Approve one picture first.** Edit *that* picture into views. Never let each view be designed separately.
2. **Body: front, side, back**, no perspective, one scale. These are for measuring. Add three-quarter as a check.
3. **Head: 8 views** in one image: 0, 30, 60, 90, 135 and 180 degrees, plus from above and below. One image keeps style and scale closer than eight separate ones.
4. **Close-ups** beat extra angles: eye, mouth, hand, main material, held object.
5. **Give every view a job.** Width and height come from the front, depth from the side, the layer order (what stands in front of what) from three-quarter. Views without a job only add conflict.
6. **Look for contradictions** before modelling: details that move or change count, angles that are not what was asked, a changed expression, parts that change sides. Settle each in writing. The approved picture wins.
7. Keep two views out of the building loop and compare with them only at the end: with this set, the 30- and 135-degree heads. Read the layer order from the three-quarter body view once, before modelling. With only a front and a side, hold back a new camera angle of your own model and show it to a fresh reviewer beside the concept.

**Request to start from** (any image tool that edits an attached picture; attach the approved one):

```text
Same character as the attached picture, unchanged: same face, proportions, clothes, colours, wear and held object.
Draw a model sheet: front, side facing right, and back, standing on one ground line at the same height.
Orthographic, no perspective. Neutral pose, arms slightly away from the body, relaxed hands, same expression.
Flat even light, plain light grey background, no text, no extra details, nothing cropped.
```

For the head replace the second line with: "One sheet, 2 rows of 4 heads, same size: turned 0, 30, 60, 90, 135 and 180 degrees, then front seen from above and from below."

**Reject and ask again** when the total height or the eye, belt or hem line differs by more than about 2% between views, a part appears or disappears, the expression changed, or a view is clearly not the angle asked for. Two failed tries: keep the sheet, write down which view is wrong and do not measure from it.

In one test, the 8-view head sheet revealed what three body views had hidden: the upper lid stands in front of the brow and the throat hangs over the collar. It also placed the skin warts differently in every view, and the "30 degree" view was turned less than asked.

For anime and other drawn faces use 8–10 marked angles; the drawing really changes with the angle.

## Image-to-3D and text-to-3D
Good for volume, first forms, props and distant characters. Expect lumpy surface, fused fingers and accessories, closed mouth, dense uneven mesh, poor UVs, light painted into colour, invented back and no useful rig.

1. Give clean multi-view images in a neutral pose, without held objects or long loose cloth. Generate separate parts when they must move separately.
2. Decide: hero, or prop and distant use only?
3. Remove floating bits, close holes, correct asymmetry you did not design.
4. Rebuild the bending mesh, or wrap a clean base onto the shape.
5. Replace eyes, teeth, hands and hair with clean pieces.
6. New UVs, bake, remove painted light.
7. Your skeleton, your names. Bend test before accepting.

Licence differences matter: free tiers may be public, need credit or forbid commercial use, and some open models exclude regions. Record plan, date and terms.

## Building by script with an AI agent
Works when the shape can be described by numbers and checked from pictures.

- **Give measurements, not adjectives.** From the approved sheet read heights, widths and depths as fractions of total height. Write them in one config.
- Describe forms by **sections**: width, depth and centre at several heights, for front *and* side. Stacked spheres and cylinders look like stacked spheres and cylinders.
- Join masses into one surface before detailing. Blend radius differs by place: soft belly, tight wrist.
- Cut or place creases, lids, lips and hems as real forms with thickness.
- After each change render the same views in grey, beside the reference at the same scale. Overlay outlines.
- Write down the three largest differences, fix the largest, render again. Do not touch colour until grey works.
- Keep everything rerunnable from the script. Save a copy before big steps.
- **Solid field route (tested on one stylised creature in a coat):** describe head, coat, hands and shoes as distance fields in numpy, blend them with a different radius per joint, turn each into a mesh with OpenVDB (included in Blender 4.5), and lay flat cloth parts such as lapels onto that surface. Rebuilding took seconds, so many looks-and-fixes were possible. Read the section tables straight from the model sheet in pixels.
- **Limit of that route:** after ten rounds a blind reviewer gave idea 8.5, face 8.5, form 8 and materials 7, and rated fidelity to the painted concept 7.2 of 10. Proportion, posture, face and layering came close. Hands, thick folded cloth, worn leather and tool detail stayed behind. If the concept lives on those, plan sculpting, a ready-made hand base or image-to-3D for these parts from the start.
- Folds, lids, lips and creases work well as small ridges and grooves in the same field: a fold is a direction, a width, a height and a fade. Start each at the cause, such as a straining button.
- Measure depth from the side view as carefully as width from the front. A front-only match gives a flat face.
- Reducing leaves needle-thin triangles near small holes and creases; they pick up wrong colours when baked. Merge very short edges before unwrapping, and shape small holes as dents. Keep the merge distance **below the edge length of the finest area**: one distance for the whole body quietly destroyed the lids and nostrils.
- Protecting one region while reducing takes its triangles from the others. After protecting the lips and lids, the skin warts turned into spikes. Compare several settings side by side in grey before baking.
- Bake leftovers (missed texels, normals from another layer, dark flecks): see "Bake and clean" below.
- When one layer is pushed off another, spread and smooth the push across the whole surface, or it turns lumpy.
- Check for side effects after every fix. Changing one limit closed the eyes completely while the numbers stayed fine; only the picture showed it.
- Keep a dense coloured version for looking and baking, and a separate reduced version for the game.
- Overlap scores improve only what they measure. In one documented project the front outline became close while hands, materials and charm did not improve **S**. Check profile, face and hands separately.
- **Measure and overlay instead of judging by impression:** full steps under "Measure and overlay" below.
- **Confirm the change arrived.** Compare file times or a marker number before judging a picture. A failed, partial or still running build shows the old model, and the eye invents an improvement. Delete the old output before building, so a late build gives an error instead of an old picture.
- Set a limit: two rounds without visible progress on the same fault means a different method.

## Measure and overlay
Use it when the model is "close but not the same". An impression says "the head looks off"; a measurement says "the collar is 4% too wide on the right".

1. **Same picture twice.** Render the model in flat light, orthographic, same angle and pose as the drawing, on a plain or transparent background. Crop one view of the sheet.
2. **Mark landmarks** that the outline does not show: eye centres, mouth corners, chin, collar tip, button line, knuckles, hem. 8–15 points, in pixels, in both pictures. An agent can read them from an enlarged crop with a grid; mark each twice and drop points that move.
3. **Run** [compare_to_sheet.py](../scripts/compare_to_sheet.py) (Python with Pillow and numpy):

```text
python compare_to_sheet.py sheet.png render_front.png --ref-box 0,100,640,830 --points points.json --out check/front
```

   It scales both to the same height and prints the left and right edge error at each height and the offset of each landmark, as fractions of total height. The picture shows drawing, render, both outlines and a difference map.
4. **Turn an error into a number.** Per height row: width change = (left − right) × model height; centre change = −(left + right) / 2 × model height. The signs already point toward the drawing.
5. **Fix the largest error only**, rebuild, confirm the change arrived, measure again. Front gives width and height, side gives depth.
6. **Stop** at about 1% of height for face landmarks and 2% for the body (run with `--tolerance 0.02` for the body), or when what remains is a choice you can explain. Then look: low error with a wrong face means the landmarks missed the thing that matters.

Pose differences count as errors: arms held differently, an object in the hand. Compare those regions separately. The tool was tested on two shapes with a known difference and on one finished character, where it showed that a model with 0.93 overlap still had a collar and cap peak 4% too wide.

A whole anime character has been built this way without a modelling program: [anime-pilot](https://github.com/andrewtdiz/anime-pilot), MIT for the code, with its own method pages. Read, not tried here.

## Bake and clean
Values that worked on one character about 1 m tall, 2048 px, about 43 000 triangles. Scale the distances with the character.

| Step | Value |
|---|---|
| Merge short edges before unwrapping | 0.7 mm on the head, 2.2 mm elsewhere; always below the finest edge you want to keep |
| Triangulate | before unwrapping and baking |
| Space between UV islands | 0.003 of the texture |
| Selected to Active, cage extrusion / max ray distance | 4.5 / 9 mm on head and eyes, 6 / 14 mm on clothes |
| Bake each part from its own source part | stops a sleeve from picking up the coat |
| Colour bake | margin 0 on a magenta image, then clean |

1. **Small holes must be shallow dents.** A nostril with steep walls makes the bake ray hit the opposite wall, which gives a light patch inside and dark specks on the rim. Make it wide and shallow and let dark paint do the depth. No later paint fix solved this; it only spilled onto the skin.
2. Run [clean_bake.py](../scripts/clean_bake.py): it fills texels the bake missed and replaces normals that lean too far (blue below 0.65 of full scale, which is 0.3 as a vector). Those are almost always from another layer; if your design has truly steep detail, lower `--min-z`. Mask texels come from the colour image, so bake both maps with the same cage.
3. **A fleck is left?** Do not guess. Cast a ray at that pixel in the engine and read what it hits:

```js
const ray = new THREE.Raycaster();
ray.setFromCamera(new THREE.Vector2(x / w * 2 - 1, 1 - y / h * 2), camera);
for (const h of ray.intersectObject(model, true).slice(0, 3))
  console.log(h.object.name, h.distance, h.uv);   // texel = uv * size; glTF textures start at the top
```

| What you find | Cause | Fix |
|---|---|---|
| Two hits almost at the same distance | another surface pokes through | clearance or layer order |
| The first hit is not the part you see around it | gap in the form | close or overlap the form |
| Colour clean, small off-colour dots in the normal map where a rolled edge or fold dips into the layer below | the ray read the direction of the other surface | on that part scale the normal's x and y to about a quarter, or keep the layers apart; shortening the ray did not help |
| Right part, wrong texel in the colour map | missed by the bake, or hit another layer | cage distance, separate source, clean |
| Colour fine, normal map odd there | normal from a fold or another layer | clean the normal map |
| All maps fine, gone with shadows off | shadow bias | bias in the engine |
| Light speck that moves with the camera | low roughness texel or a needle triangle | roughness map, merge short edges |

## Who does what
| Agent alone | Agent with review | Person, artist or strong tool |
|---|---|---|
| simple forms, palettes, clean-up, naming, export, checks, variants, render sheets | body sculpting, clothes, weights, shaders, concept prompts | final face, hands in close-up, anime appeal, choosing the idea |

Reviewer rules: fresh eyes, images only, compares with the approved concept *and* a finished game of that style, names faults from largest to smallest. Its list is useful; treat its score with care.
