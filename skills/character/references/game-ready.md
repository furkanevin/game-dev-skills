# Ready for the game: budget, systems, rig, export

Published figures and sources: [production 2](research/production-and-pipeline-2.md), sections 7–9. Motion and clip lists belong to the animation skill.

## Budget
Set it from the weakest target device and the full number of characters on screen. Starting values, untested:

| | Phone browser | Desktop browser | PC build |
|---|---|---|---|
| Main character triangles | 3–10k | 10–30k | 30–80k |
| Draw calls per character | 1–3 | 2–5 | 3–10 |
| Texture | 512, hero 1024 | 1–2k | 2–4k |
| Bones | 25–50 | 50–90 | 80–200 |
| Influences per point | 4 | 4 | 4–8 |
| Face shapes | 0–15 | 15–52 | as needed |

- One published reference: VRChat ranks mobile avatars from 7,500 triangles (excellent) to 20,000 (poor) **S**.
- Texture memory hurts phones more than file size. A 2048 map with mips is about 22 MB uncompressed. KTX2 stays compressed on the GPU **S**.
- Outlines and shadows draw the character again.
- Spend triangles on silhouette, face and hands. Flat areas need few.
- Do not lower quality to meet a number nobody measured. Measure on the device, then cut what is not seen.
- Detail levels: remove fingers, face shapes and outline first; keep the same skeleton.

## Shared skeleton and outfits
- One skeleton per body class: same names, order, rest pose. Two or three classes at most.
- One base mesh per class with fixed point order, so face shapes, UVs and weights can be reused.
- Slots: head, hair, hat, face, torso, arms, legs, feet, back. Cut where clothing hides the seam; seam points share position, normal and weight.
- Split the hidden body into regions and switch them off under clothing.
- Player colour gets one reserved palette zone, visible from behind and above.
- Reserve space for hats and backpacks. Decide what hair does under a hat.
- Sockets: `socket_head`, `socket_hand_R`, `socket_back`, `socket_mouth`.

## Rig readiness
**Rest pose:** arms 30–45° down for most stylised people; T-pose if the retargeting tool requires it. Knees and elbows slightly bent the correct way, fingers relaxed and apart, eyes open. A coat or large belly may need arms further out.

**Joints:** at the real centre of rotation from two views. Hip high inside the pelvis, not at the crease. Shoulder inside its mass with a collarbone near the breastbone. Head joint at the skull base.

**Face and cloth controls:** eye, upper lid and lower lid bones share the ball's centre; jaw hinge far back; one bone each for throat, cheeks or jowls if they are soft. Hem bones and joint-driven cloth shapes: [form.md](form.md), "Clothes in motion". Write the list of drivers (name, joint, angle for 1.0) beside the model, or the next person will export a coat that never folds.

**Weights:** no more than 4 per point for three.js, sum of 1, none empty. Rigid parts fully on one bone. Twist bones in the forearm, and in the upper arm if it rotates much. Copy weights from body to clothing.

**Export:** metres, scale 1, origin on the floor between the feet, facing the direction the project uses. Only deforming bones. Names without spaces or dots. Apply modifiers before adding face shapes.

## Bend test
Render front and side in grey:

1. arms up · 2. arms crossed · 3. hand to face · 4. elbow fully bent · 5. forearm turned both ways · 6. fist, open hand, pinch · 7. sitting · 8. deep squat · 9. leg forward and sideways · 10. torso twist and bend · 11. head left, right, up, down · 12. jaw open, blink, every expression and two combined · 13. the poses this game really uses, with its props

Common faults that a rest pose hides (all three appeared on the first tested character):
- **Inside of cuffs and hems** keeps the torso's weights and stretches into long shards when the arm lifts. Check inner surfaces separately.
- **Buttons, badges and buckles** flatten when their points have different weights. Give each one a single set of weights, taken at its centre.
- **Held or hanging items** need their own bone, so they can hang down when the hand turns, and must show their readable side to the camera.

Run these poses through the [inspector](inspection.md); it checks all parts at once. If a pose fails, decide whether the shape, the weights or the allowed range of motion is wrong. A character without a neck turns with the chest, not only the head.

Look for lost volume, collapsing shoulders, cloth through skin, stretched faces, collar through chin, hat through hair.

## Import check
Load the exported file in the engine beside a Blender render: same camera, similar light. Dotted or striped dark patches on cloth and skin are usually shadow bias, not texture: test with shadows off before repainting. Compare height, facing, bone and face-shape names, colours, roughness, hard edges, transparency and texture filtering. Then place it in the real scene with the rest of the cast.

Other engines: Unity uses its humanoid mapping and import scale; Unreal expects centimetres and its own forward axis; Godot reads glTF directly. Test one small character through the whole path before building the cast.
