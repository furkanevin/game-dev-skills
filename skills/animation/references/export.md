# Lossless export from Blender to three.js

## Why it breaks
Only a few bones are exported; the remaining hands, arms, fingers and legs are computed by game code; the root is shifted or the speed changed. A motion that looks good in Blender then shows a reversed palm, sliding feet and an idle hand in the game.

## Baking
- All bones, 60 fps, constraints applied. In a fast strike, 30 fps cuts off the peak.
- Bake the prop's path too, or store its fixed transform relative to the hand.
- Keep quaternion signs continuous between neighbouring frames.
- Size is no reason to drop bones: 65 bones × 90 frames is about 47 KB.
- With glTF: `export_force_sampling` on, `export_frame_step` 1, and `export_optimize_animation_size` off while testing.
- `gltfpack` resamples animation to 30 Hz and stores rotations in 12 bits by default: use `-af 60 -ar 16`.

## Retargeting to another body
Transfer rotations relative to the rest pose. Scale root motion by leg length, or seat height when seated. Then place the hands and feet again **in Blender** and bake again. Transfer wrist rotation as well; moving only its position reverses the palm.

## Limits of IK in the game

| Allowed | Not allowed |
|---|---|
| Locking a planted foot to the ground | Solving the arm again for the whole clip |
| Moving the hand ≤ 3–5 cm at a contact, easing in and out over 3–5 frames | Building the elbow direction from a fixed point |
| Taking the elbow direction from **the clip's own** elbow | Overwriting the wrist rotation |
| Limiting reach to 98% of arm length | Leaving idle IK running under a hero clip |

If a contact needs more than about 15 cm or 20° of correction, bake a new clip. (These limits are starting values.)

## Frame order
1. Return the bones changed by IK to the clip pose.
2. Advance attacker and victim from **one clock**.
3. Add breathing and body-level gaze (chest, neck; the eyes themselves come last, after IK, as in [systems.md](systems.md)); fade them to zero on bones owned by the hero clip.
4. Update world matrices.
5. Correct contacts: foot, pelvis, hand. Place the hand again **after** the second body has moved, or it lags one frame.
6. Attach the prop, fire events, render.

## If you use AnimationMixer
- The mixer writes a bone only when its value changes (confirmed in r187 `PropertyMixer.js`). While a clip holds still, IK can stack on its own result and tremble. That is why step 1 is required.
- When total weight is below 1, the rest blends with the original pose. Keep a base action at full weight underneath.
- `timeScale = 0` gives hit-stop; `setTime` gives frame-by-frame tests.

## Export test
At every frame, compare the positions of head, hands, elbows, pelvis and feet, and the bone angles, with Blender.
1. Game IK **off**: any difference means the export is broken.
2. Game IK **on**: the extra difference is the damage the game does to the clip.
