# Hands

In close-up, the hand is half the character. Frames at 30 fps. **S** = sourced; unmarked numbers are starting values. Full tables and sources: [research/hands.md](research/hands.md).

## Seven rules
1. Build the **relaxed hand** first and always return to it. A straight hand is the worst default.
2. Curl grows from the index to the little finger. No two fingers share an angle.
3. The end joint bends about 2/3 as much as the middle joint (S), unless the fingertip presses on something.
4. The hand opens **before** it arrives, is widest before contact, closes, and **then** the object moves.
5. When an object changes hands, both hold it for a few frames.
6. Grips come from ready poses. IK only places the wrist over the last few centimetres.
7. Judge it through the game camera, at the target screen size, and from one side angle.

## Limits

| Joint | Flexion |
|---|---|
| Finger base / middle / end | about 80–87° / 104–107° / 66–70° (S) |
| Base joint, sideways spread | ±20°, near zero in a fist |
| Middle and end joints | hinges only; sideways or twisting rotation is a bug |
| Wrist | 70–90° forward and back, 15° toward the thumb, 30–45° toward the little finger (S). Stay under 60° to look comfortable |
| Turning the palm | comes from the **forearm**, not the wrist; 80–90° each way (S) |

- The thumb works in another plane. In a grip its nail turns to face the fingers. It does not curl like a fifth finger.
- The base of the ring and little fingers cups the palm. Without it the palm looks like a board.
- Spread forearm twist: hand 100%, helper bone near the wrist 60%, middle one 33%. With one helper bone, 50%. Otherwise the forearm pinches like a sweet wrapper.
- Bending one finger drags its neighbour: a lot between ring and little, a little for the index.

## Ready hand motion worth trying first
[Handcraft](https://github.com/kevintngo/handcraft) (MIT, plus a notice for three.js; [viewer](https://kevintngo.github.io/handcraft/)): 64 hand motions at 60 fps, each with either hand leading, as GLB, Blender 5.2 and Unreal 5.9 files. Groups: presence, signals, dexterity, touch, grips, manipulation, climbing, exchange. **Read on 28 December 2026, not tried here.** Why it is useful:
- It can export a **finger layer only**, so your own arm motion stays.
- Contact is included: catch, close and load frames, slight fingertip flattening, props on their own bones.
- `catalog.json` lists contact windows and events to line up sound and props.

Cautions: refit fingers to your hand size and prop thickness; four-fingered and animal hands need remapping; the Blender files need 5.2, so use the GLB in older versions; fingertip pressure is stored in the scale of the last finger bones, so a bone-axis change must carry it over. Look for the right clip there before making a grip, card, cup, rope or pen motion from zero.

**Which clip** (names from its `catalog.json`; frames at 60 fps): `Cup` = palm around a ball, holds at 74–131; `Handle` = closed grip on a bar, 63–85, for a mug handle or tool; `Rail` = wrap a thick rail; `Loop` = hook a ring; `Case` = lift by a handle; `Line`, `Feed` = rope; `Pinch`, `Card`, `Token`, `Stylus`, `Dial`, `Toss`, `Catch`. There is no drinking-glass clip: start a glass from `Cup` or `Handle` and refit.

**How to use one** (steps follow from its files, not yet run here):
1. In the viewer choose the clip and hand, then **Export clip → Finger layer**. Import the GLB in Blender.
2. Go to a frame inside the hold window. Write a map: their finger bones → yours, three per finger.
3. For each bone copy the rotation **relative to its rest pose**, not the raw rotation; correct for different bone axes. Bend must stay in the hinge plane.
4. Put the cup in the palm, open all fingers about 10°, then close joint by joint, base first, until each pad touches. Refit the thumb last: opposite the middle finger on a glass, on top of the handle on a mug.
5. Measure pads against the cup: distance from skin point to the nearest cup surface, minus when inside. Aim for −1 to +3 mm. The 15 mm tolerance elsewhere in this skill is for reaching the object, not for the finished grip.
6. Save it as a one-frame pose, stored relative to the cup, and look from the game camera, the palm and the back.

## Resting poses
- **Relaxed:** base/middle: index 20/30, middle 28/40, ring 35/48, little 40/55. End joints are 2/3 of the middle joint.
- **On a table:** heel of the hand and 2–4 fingertips touch, one finger slightly raised. When leaning, the wrist extends 10–25° and the shoulder lifts a little.
- **On a knee:** the palm wraps the curve.
- **Interlaced hands:** author as one two-hand pose, not with IK.
- Small idle movement: every 4–10 s, 1–2 fingers, 2–8°. Never the same wave on all fingers.
- The two hands are not mirror images.

## Grips

| Type | For | Watch |
|---|---|---|
| Wrap | bottle body, bat, rail | little finger tightest, palm gap ≤ 5 mm |
| Inverted neck | swinging a bottle like a club | the axis crosses the palm diagonally; the back of the hand does not face the target |
| C grip | glass | 3–5 fingers, thumb opposite the middle finger |
| Hook | bag, bucket, ledge | straight wrist, long arm |
| Tip pinch | coin, single card | on a flat table, slide it to the edge first |
| Pad pinch | banknote, card | the object bends a little |
| Side pinch | key, firmly held card | thumb presses the side of the index |
| Fan | hand of cards | all cards pivot from one lower corner |
| Pistol | gun | index finger straight along the frame until firing |
| Phone | – | four fingers behind, thumb on the screen |
| Door handle | – | the hand arrives before the door moves |
| Someone's arm | grab and pull | thumb underneath; cloth gives, both bodies move together |
| Collar | – | cloth is inside the fist and follows it |
| Flat hit | slap, table slam | on contact the palm is flat and the fingers splay |

Store the pose **relative to the object**. A pose made for one size leaves gaps at another, so make 2–3 sizes.

## Reach and take (15 frames)

| Frame | Event |
|---|---|
| −3–0 | eyes to the object |
| 0–3 | wrist leaves, fingers lag |
| 4–9 | hand opens; wrist turns to the grip direction early |
| 9–10 | widest: object width + 2–4 cm |
| 11–15 | slows down; thumb or index lands first, the others one frame apart |
| 16–18 | squeezes, wrist takes the weight, object **still in place** |
| 18+ | lifts; with a heavy object the wrist and elbow sag 1–3 cm |

- Snatch: 5–7 frames. Fragile object: 25–40.
- **Release:** the object settles first, fingers open in sequence over 3–6 frames, and the hand leaves the way it came.
- **Hand to hand:** 2–4 frames of double grip; 4–10 between two people.
- **Throw:** the hand opens in 1–2 frames at peak speed, index finger last.
- When the object's parent bone changes, its world position moves no more than 2 mm and 2°.

## Contact
- Fingertip to surface: −1 to +3 mm. Never deeper than 4 mm or farther than 5 mm.
- The object responds: a card bends 5–15°, a note creases, a glass tilts, a held arm lags 1–2 frames.
- Do not solve finger IK every frame on a phone. For known props use ready poses; for unknown shapes close each finger until it touches, once, and store the result.

## Close-up actions

| Action | Flow | Common error |
|---|---|---|
| Dealing a card | peel it off the deck, flick the wrist, release at peak speed | card teleports, deck never thins |
| Pulling banknotes | thumb slides one note, pinches, pulls; the note flexes; rhythm varies and one sticks | board-stiff notes, a straight arm pulling from the wrist |
| Pushing chips, coins | edge of the hand sweeps, pieces trail | pieces move before contact |
| Dice | 2–3 shakes, hand opens | dice leave from the back of the hand |
| Pouring | wrist leads, 60–100° tilt, other hand steadies the glass | the stream does not leave the lip |

## Gestures
- Preparation 8–12 frames, stroke 3–6, hold 6–20, return 12–18. The stroke lands before or with the stressed syllable, not after (S).
- For a worldwide audience: thumbs-up, the OK ring, horns, a V with the back of the hand outward, and an open palm toward the face are insults in some places. Whole-hand pointing, shrugs, claps and facial reactions are safer. Never put required information in a gesture alone.

## Phone tiers

| Tier | Bones per hand | Poses | Where |
|---|---|---|---|
| Mitten | 3 | 4 | distant or cute characters |
| Cartoon | 9 | 8–10 | low-poly games |
| Full | 16 | 16–30 | first person, close-up |

- Each pose is a one-frame clip with finger channels only. If the body clip also has finger channels, the two fight.
- Transitions: 0.1–0.2 s; grip 0.06–0.1; relax 0.25–0.4. Start fingers 15–30 ms apart.
- Use full hands only on the player's own character and the one in focus.

## Error table

| Looks like | Cause | Script check |
|---|---|---|
| Mannequin hand | straight default pose | mean flexion < 15° |
| Comb fingers | one value copied to all | neighbour difference < 3° |
| Finger bends the wrong way | bone axis, or retargeting without limits | joint limits |
| Broken wrist | arm cannot reach, wrist makes up the gap | wrist > 60° |
| Palm reversed | only position was transferred | angle between palm and surface |
| Floating grip or penetration | pose made for another size | signed distance to the surface |
| Object jumps | position does not match when the parent changes | position difference on that frame |
| Object leaves before the hand | wrong event frame | speed > 0 before the grip closes |
| Trembling hand | contact point chosen again every frame, or video noise | number of velocity sign changes |
| Dead hand | no finger motion in the clip | channel constant for 10 s |
| Idle hand in the air | it was given nothing to do | distance to its support |

## Easy to miss
- Fingertips sink below a surface and the camera angle hides it. Measure the distance.
- The hand sits on the **actual** surface it touches. One fixed height for every head or object leaves it hovering.
- For every reaching hand, measure shoulder to target first. If it is too far, the body moves closer.
- In a strong pull the elbow and shoulder do the work; the wrist bends only slightly (about 20°).
- When several hands reach for one place, give them a priority and let the idle hand yield. Scan hand–hand, hand–face and hand–prop separately.
- After any decoration that changes a surface (curled paper, cloth), check contact again.

## Licence trap
MANO, HaMeR, WiLoR and InterHand2.6M cannot be used in a commercial game. Handcraft clips are listed as MIT, and the NVIDIA EgoHand card says ready for commercial use. Reread them before use.
