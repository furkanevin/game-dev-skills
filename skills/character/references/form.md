# Form: body, face, hands, hair, clothes, topology

Longer notes and sources: [production 1](research/production-and-pipeline.md), sections 2–5.

## Big masses
- Skull, ribcage and pelvis are three solid masses with their own tilt. Decide their size, spacing and tilt first; limbs follow.
- **Side view:** head sits forward of the ribcage, the spine curves, the pelvis tilts, thigh and shin are offset. A straight vertical side view is the most common sign of an amateur or scripted model.
- **Front view:** limbs taper and swell unevenly. Outer calf and forearm bulge higher than inner. Tubes look like balloons.
- **Sections are not circles.** Wrist is flat, ribcage is an egg, shin has a flat front.
- Shoulder is a mass that wraps the joint, with a collarbone behind it. The neck enters the skull high at the back.
- Mark bone points a little sharper and flesh softer. All soft reads as plush, all sharp as robot.
- Even in simple styles, joints need a reason to bend there.

| Heads tall | Reads as |
|---|---|
| 1–1.5 | mascot, blob |
| 2–3 | chibi, toy |
| 3–5 | cartoon adult, party character |
| 5–6.5 | stylised hero |
| 7–8 | realistic adult, many anime characters |

These are readings, not rules. Choose a ratio by what the player must see: larger heads show faces, larger hands show actions.

## Rhythm
- Big, medium and small forms in clearly different amounts. Start near 70 / 25 / 5 of the visible area.
- Put straight against curved, tight against loose, busy against calm.
- Group details where the eye should go. Leave the rest quiet *on purpose*, with a clean gradient or a good edge.
- Break symmetry where life would: weight, hair parting, brow, how a coat hangs.

## Face
- Skull ball plus jaw wedge. Eyes are balls **inside** sockets; lids wrap them and have thickness.
- The mouth sits on a curved muzzle. Seen from above it is strongly curved. A flat mouth on a flat face looks painted on.
- Eye line is near half the head height in adults **S**. Lower eyes and a larger forehead read younger.
- Work from the game camera first, then profile, then three-quarter.
- **Eyes and mouth have their own file:** [eyes-and-mouth.md](eyes-and-mouth.md). Read it for every character with a visible face. In short: lids decide the mood, both eyes aim at one point, and the lips are forms, not a line.
- Brows must be able to move over the eye area without touching the hair.
- Model or draw the resting expression, plus a neutral version for face shapes.

**Face system by need**

| Need | Use |
|---|---|
| Tiny on screen, masks | painted face |
| Phones, comedy, low poly | swapped eye and mouth drawings, or sliding face pieces |
| Expressive simple faces | separate brows, lids, eyes and jaw on bones |
| Close-ups, anime, realism | face shapes, with bones for eyes and jaw |

Use standard expression names (happy, angry, sad, relaxed, surprised, blink, aa, ih, ou, ee, oh) so tools and code agree.

## Hands and feet
- Palm is a curved pad. Knuckles form an arc. The thumb starts near the wrist and faces across the palm.
- Rest pose: fingers curl more toward the little finger. A flat rake of fingers looks dead.
- Choose the hand by its job: mitten with thumb, three fingers, or five. If it holds cards, guns or cups in view, model it around that object.
- Thicker, shorter fingers survive small screens. Slightly large hands help acting.
- Heels sit behind the ankle. Soles have thickness, toes lift a little. Small feet are a common fault.

## Animals
- Find the true joints. The "backward knee" is the ankle.
- Upright animals need a decision: human legs, animal legs, or a robe that hides the question.
- Muzzle, cheeks and throat must leave room for the mouth to open and for a collar.

## Hair and fur
- Hair is silhouette first: 5–12 big clumps with different sizes, then a few breaks. No strands until the mass works.
- Solid clumps are the default for stylised work and phones. Hair cards suit close, realistic characters; use cut-out alpha to avoid sorting faults.
- Fur on phones: painted strokes plus tufts at cheeks, chest, elbows and tail. Shells cost one full draw each.
- Give hair a root direction and thickness at the edge. Check the scalp line from above.

## Clothes
- Start with fit: tight, loose, inherited, uniform. Fit tells the story.
- **Thickness** at every visible edge: collar, cuff, hem, pocket, brim.
- Folds start at tension: armpit, elbow, waist, crotch, knee, straining button. Two to four large folds, then stop. Even wrinkles mean nobody is inside.
- Heavy cloth has few broad folds and a slow hem; thin cloth has many small ones.
- A collar, cuff or hem edge is a **roll with thickness**, not the cut end of a sheet. The two halves of a collar overlap; one lies on top.
- Straps hold something, buttons close something, pockets sag when used.
- Remove body faces that clothes always cover.
- Coats and skirts: plan sitting, stairs and running before modelling.

### Clothes in motion
Cloth that only follows the bones looks like painted rubber. Cloth has **three separate reactions**; decide which ones this garment needs.

| Reaction | What the player sees | Cheap, portable way |
|---|---|---|
| **Tension and compression** from the pose | folds gather inside a bent elbow, a waist creases, lines pull from a raised arm to the button | corrective shapes (morph targets) driven by joint angle, or two wrinkle normal maps blended the same way |
| **Pull** through the garment | raised arms lift the hem, a bent arm draws the cuff back | the same shapes: move the cloth along the pull, fading with distance |
| **Lag** of free parts | hem, tails, sleeves and straps arrive late and settle | 4–8 spring bones around the hem, pushed by the legs |

1. **Cut the garment where a tailor would.** Sleeve and body are separate pieces, overlapping under a shoulder seam. A sleeve fused to the body turns into a stretched web when the arm lifts. That stretch is a fault, not cloth behaviour.
2. For each joint ask: which side shortens, which side lengthens, what is attached at the other end? Folds run **across** the squeeze and **along** the pull.
3. Fold spacing and height follow the fabric: thick wool 2–4 broad folds at an elbow, thin shirt 5–8 small ones. Fade them out before the next seam.
4. Drivers are plain numbers from 0 to 1: elbow angle, arm height, torso bend, torso twist left and right, breath. Any engine can compute them. Six to ten shapes cover a coat.
5. Store only the points that move (sparse morph data), with normals. Without changed normals the folds do not catch light.
6. Buttons, badges and pockets copy the movement of the cloth under them as one rigid piece.
7. Leave enough points where folds appear: at least four across one fold. Otherwise use wrinkle normal maps.
8. Hem springs: 1–3 panel bones per side for a stiff coat, up to 8 around a wide one. Legs push the hem out; it falls back by itself. Reset on teleport.
9. Judge it **moving**: walk, turn, sit, reach. Compare the same pose with shapes off and on. If nobody sees the difference at game size, delete the shape.

**Starting values from one heavy coat** (character about 1 m tall; change them by eye):

| Driver, 0 to 1 | Reaches 1 at |
|---|---|
| elbow | 92° bend |
| arm raised | upper arm from hanging to nearly straight up |
| torso bend / twist left, right | 34° / 30° |
| breath | slow sine, one cycle in about 4 s |

```js
const clamp01 = v => Math.min(1, Math.max(0, v));
mesh.morphTargetInfluences[mesh.morphTargetDictionary.elbow_L] = clamp01(elbowDegrees / 92);

// hem bone tip in world space; target = where the tip would rest, moved out by the thigh angle * 0.62 (max 0.6 rad)
const h = Math.min(dt, 0.033) / 2;
for (let i = 0; i < 2; i++) {
  vel.addScaledVector(target.clone().sub(tip), 95 * h).multiplyScalar(Math.exp(-7.5 * h));
  tip.addScaledVector(vel, h);
}   // then turn the bone so that it points at tip. 95 = about 1.5 Hz; 7.5 = damping ratio 0.4, use 10-13 for a heavier, calmer hem
```

Several drivers may be 1 at once: test elbow with arm raised, and bend with twist. If they add up to a lump, weaken the smaller one while the larger is on. This was the weakest part of the tested character (a blind reviewer gave cloth in motion 4.5 of 10), so treat it as a start, not a solution.

Full cloth simulation is for one showpiece. Baked simulation is good for a fixed clip and cannot react.

## Topology for things that bend
| Area | Need |
|---|---|
| Eyes, mouth | rings around the opening, matching upper and lower points, a mouth bag if it opens |
| Shoulder | 3–4 rings, more toward the armpit, collarbone bone |
| Elbow, knee | 2–3 rings, more on the outer side |
| Hip | loop along the leg crease, not a flat cut |
| Fingers | 2–3 rings per knuckle |
| Wrist, neck, waist | 3 or more rings to spread twist |

- Quads help while editing; the game draws triangles. Triangulate before baking and export so both agree.
- Automatic remesh does not make loops that bend well **S** (Blender manual). Use it for sculpts, props and rigid parts.
- Dense and even messy topology can bend acceptably. Long thin triangles do not.
- Rigid parts, beans and distant characters do not need perfect loops. Faces and shoulders do.
- Test poses: [game-ready.md](game-ready.md).
