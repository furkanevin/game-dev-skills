# Hands and fingers

Companion of [expression-feel-production.md](expression-feel-production.md). Researched 2026-12-28.

**Labels:** **[page]** read on the linked page (text extractor, matching lines only) · **[search]** search summary, original not opened · **[mine]** my starting value or judgement, no source · **not found** means I looked and have no reliable number.
Angles are flexion from a straight hand. Frames at 30 fps.

## Top rules
1. Build **one relaxed pose** first and return to it; a straight hand is the worst default.
2. Curl grows from index to little finger; no two fingers equal.
3. DIP ≈ 2/3 of PIP unless the tip is pressing on something.
4. Open **before** arriving, widest before contact, close onto the object, **then** move it.
5. The object follows the hand only after the grip closes, and the other hand lets go only after the new one has it.
6. Poses come from a library; IK only for the last centimetres.
7. Judge hands through the game camera, at phone size, and from one side angle.

## 1. Anatomy and limits

### Range of motion

| Joint | Active flexion, healthy adults ([review table](https://pmc.ncbi.nlm.nih.gov/articles/PMC4372184/table/tbl3)) [page] | Rig clamp [mine] |
|---|---|---|
| Index MCP / PIP / DIP | 80 / 104 / 68 | −20…90 / 0…105 / −5…75 |
| Middle | 85 / 107 / 70 | −20…90 / 0…108 / −5…75 |
| Ring | 87 / 107 / 66 | −20…90 / 0…108 / −5…75 |
| Little | 86 / 104 / 69 | −25…90 / 0…105 / −5…75 |
| Thumb CMC / MCP / IP | 49 / about 61 / 81 [thumb MCP and IP: search] | CMC flex −10…45, abduction 0…60; MCP 0…60; IP −15…80 |

- Clinical teaching values: MCP hyperextension up to 45, flexion 90; PIP 0–100; DIP 0–80; thumb CMC flexion 45, abduction 60; wrist flexion 80–90, extension 70–90, radial 15, ulnar 30–45 ([Queen's](https://elentra.healthsci.queensu.ca/community/carpaltunnelsyndrome:clinical_presentation/physical/motor) [page]).
- MCP also spreads sideways (about ±20° [mine]); spread shrinks to near zero when MCP is fully flexed [mine].
- PIP and DIP are hinges: any sideways or twist rotation there is a bug [mine].

### Coupling
- DIP = 2/3 PIP (Lin et al. constraint, quoted by [Neff & Seidel](https://www.cs.ucdavis.edu/~neff/papers/amdo_06_NeffSeidel.pdf) [page]).
- Fingers are dependent: the little finger does not bend without the ring finger; Lin, Wu and Huang reduce the hand from 21 to 15 parameters [search].
- Enslaving for posing [mine]: moving one finger drags neighbours by ring↔little 40–60%, middle↔ring 30–40%, index↔middle 15–20%. Index and thumb are the most independent. Measured enslaving ratios: **not found**.
- Extrinsic tendons cross the wrist: a flexed wrist opens the fingers, an extended wrist curls them. Add wrist → finger curl of about 0.3° per degree [mine].

### Thumb
It works in a different plane: the CMC joint gives flexion, abduction and axial rotation (opposition). Errors to avoid: thumb curling parallel to the fingers like a fifth finger; thumb nail facing the same way as the finger nails in a grip (it should roll to face them) [mine].

### Palm cupping
The 4th and 5th metacarpals move: 5th flexes about 10–20° with 10–15° rotation toward the thumb; 4th about 10° ([anatomy sources](https://kenhub.com/en/library/anatomy/carpometacarpal-cmc-joints), [radiopaedia](https://radiopaedia.org/articles/83565) [search]). In a rig: one extra bone for the ring+little metacarpal side. Without it, palms look like boards around balls, cups and card fans [mine].

### Wrist and forearm twist
- Pronation/supination comes from the forearm, not the wrist joint; about 80–90° each way, everyday use about 50° each way ([goniometry](https://www.physio-pedia.com/Goniometry:_Forearm_Supination) [search]).
- Twist distribution [mine]: hand 100%, forearm twist bone near wrist 60–66%, second twist bone mid-forearm 33%, elbow end 0%. One twist bone: 50%. Upper arm: one twist bone at the shoulder taking −50% of the humeral roll.
- Candy wrapper cause: all twist on one joint with linear blend skinning. Check [mine]: cross-section area of the forearm at mid-length stays ≥ 85% of rest.
- Retargeting: copy swing and twist separately; do not copy Euler angles [mine].

## 2. Natural poses

### Relaxed hand
Set-point angles used in a published hand model for its test subject ([Neff & Seidel appendix](https://www.cs.ucdavis.edu/~neff/papers/amdo_06_NeffSeidel.pdf) [page; the meaning of the table's second column not checked]):

| Finger | MCP | PIP / IP | DIP |
|---|---|---|---|
| Thumb | 36 (CMC flex 28, CMC abduction 42) | 24 | – |
| Index | 40 | 50 | 35 |
| Middle | 42 | 50 | 38 |
| Ring | 42 | 50 | 38 |
| Little | 29 | 42 | 40 |

The same paper reports resting flexion varying 21–60° between subjects [page]. So make the character's rest hand a **choice**. A visible cascade [mine]: index MCP/PIP 20/30, middle 28/40, ring 35/48, little 40/55, DIP at 2/3. The splint "position of function" (MCP 45–75, PIP about 10) is a medical position, not a relaxed hand ([chapter](https://www.taylorfrancis.com/books/9780429089152/chapters/10.1201/9781498713283-85) [search]).

### Resting on things [mine]

| Rest | Contact points | Shape | Weight cue |
|---|---|---|---|
| Table, palm down | heel of hand + 2–4 fingertips or whole ulnar edge | fingers slightly curled, one raised | wrist extends 10–25° if leaning, fingertips flatten |
| Table, on edge | little finger side | loose fist | |
| Knee | palm and fingers wrap the curve | MCP 20–35, spread small | thumb inside the thigh |
| On a glass or bottle on the table | 3–5 pads around, palm may not touch | wrap follows radius | index tapping as idle |
| Interlaced | fingers alternate | author as a two-hand pose; never IK | |
| Chin or cheek support | knuckles or heel | | head weight: face and hand move as one |

Idle micro-motion: small finger settle every 4–10 s, 2–8°, one or two fingers; never a sine wave on all fingers.

## 3. Grip types

33 human grasp types, about 17 by hand shape; groups are power, precision, intermediate ([Feix et al.](https://www.eng.yale.edu/grablab/pubs/Feix_THMS2016.pdf) [search]). A game needs about ten families. All shapes below are **[mine]**.

| Family | Use | Fingers | Thumb | Contact check |
|---|---|---|---|---|
| Power wrap | bottle body, bat, rail | wrap to radius; little finger most closed | opposed, over index | palm gap ≤ 5 mm |
| Neck grip (inverted) | bottle swung as a club | tight fist around neck | wraps over | bottle axis crosses palm diagonally, not square |
| Glass / cup | tumbler | C shape, 3–5 pads | pad opposite middle finger | liquid level stays flat |
| Mug handle | mug | 1–3 through loop, rest curled under | on top of handle | no loop clipping |
| Hook | bag, bucket, ledge | PIP 80–100, MCP 0–20 | idle | wrist straight, arm long |
| Tip pinch | coin, pin, one card from table | index + thumb tips | opposed | slide object to the table edge first |
| Pad pinch | banknote, card | pads flat | pad opposite index pad | object bends a little |
| Lateral (key) pinch | holding a card or note firmly, key | index curled | pad on side of index | |
| Tripod | die, chess piece, pen | thumb, index, middle | | ring and little tucked |
| Card fan | hand of cards | index–little behind, spread cards | across the front, lower corner | cards rotate about one pivot |
| Pistol | gun | 3 fingers wrap grip, index straight along frame until firing | wraps opposite | trigger finger only on shot; wrist in line with forearm |
| Phone, one hand | | 4 fingers behind or on edge | free over screen | thumb reach limited |
| Door knob / lever | | knob: 5-finger claw then forearm twist · lever: hook or wrap, push down | | hand arrives before door moves |
| Grabbing an arm | another person | wrap around forearm, thumb under | | victim's flesh or sleeve gives; both move as one |
| Grabbing a collar | | fist with cloth inside, knuckles to chest | pinches cloth | collar geometry or bone must follow the fist |
| Flat contact | slap, table slam, push | fingers trail then follow | | impact frame: palm flat, fingers splay |

Store each pose **relative to the object** (a socket on the prop), and per size class; a pose tuned for one size looks wrong at another ([SteamVR Skeleton Poser](https://valvesoftware.github.io/steamvr_unity_plugin/tutorials/Skeleton-Poser.html) [search]).

## 4. Timing

### Reach, grasp, move, release
- The hand's widest opening is a bit larger than the object and comes later for larger objects ([Mon-Williams & Tresilian line of work](https://palab.sitehost.iu.edu/Resources/Publications/2000-2009/Bingham_Hughes_Mon-Williams2008.pdf) [search]). A widely repeated figure puts it at 60–70% of reach time; **not confirmed**.
- Recipe for a casual reach of 15 frames [mine]:

| Frame | Event |
|---|---|
| −3…0 | eyes to object |
| 0–3 | wrist leaves; fingers stay relaxed, lag the wrist |
| 4–9 | hand opens; thumb and index aim; wrist rotates to the grip orientation early |
| 9–10 | widest: object width + 20–40 mm |
| 11–14 | decelerate; close |
| 13–15 | contacts land: thumb or index first, then middle, ring, little, 1 frame apart |
| 16–18 | squeeze: 2–4° more curl, wrist takes weight; object still stationary |
| 18+ | object leaves; wrist and elbow sag 1–3 cm then recover, more for heavy |

Fingers tightening before the lift and the wrist yielding under weight are also used by [Handcraft](https://tympanus.net/codrops/?p=131559) [page].
- Fast snatch: 5–7 frames, no visible pre-shape, overshoot and settle. Careful pick-up of something fragile: 25–40 frames, wider opening, slower last third.
- **Release:** object settles on its support first → fingers open 3–6 frames, little finger last to leave or first, not all together → wrist retracts along the approach direction before turning, so fingers do not sweep through the object.
- **Pass between hands:** receiver shapes and arrives; 2–4 frames of double grip; giver relaxes and withdraws. The first hand waits and lets go only after the other has taken weight ([Handcraft](https://tympanus.net/codrops/?p=131559) [page]). Between two characters the double grip is 4–10 frames and both wrists react.
- **Throw:** fingers release over 1–2 frames at peak hand speed, index last; follow-through with open hand.
- Parent switching: change the prop's parent only on a frame where world transform matches (≤ 2 mm, ≤ 2°).

## 5. Contact, deformation, IK versus poses

| Need | Cheapest good method [mine] |
|---|---|
| Fixed props, known in advance | authored grip pose + prop socket. No IK |
| Prop position varies a few cm | authored pose + two-bone arm IK for the wrist only |
| Many sizes | 2–3 size poses, interpolate by radius |
| Arbitrary shapes | curl each finger until a capsule/sphere proxy is hit (precompute, not per frame); Meta's procedural grab iterates curl between open limits and more iterations cost more ([doc](https://developers.meta.com/horizon/documentation/unity/unity-isdk-touch-hand-grab-interaction/) [search]) |
| First-person close-up hero action | hand-authored clip, prop animated in the same clip |

- Fingertip to surface: target −1…+3 mm; reject < −4 mm (inside) or > +5 mm (floating).
- Skin reaction: flatten the pad by scaling the last bone 0.85–0.95 along the contact normal on contact frames ([Handcraft uses scale keys](https://tympanus.net/codrops/?p=131559) [page]); or one corrective morph. Note: scale tracks must survive export.
- Object reaction: cards bow 5–15°, notes crease along a bone, cups tilt, cloth bunches, a grabbed arm lags 1–2 frames behind the grabber.
- Full finger IK every frame on a phone: avoid; solve at load or bake.

## 6. First-person and close-up hands

- Extra quality needed: nails, knuckle creases in texture, 3 joints per finger, forearm twist bones, sleeve covering the wrist seam. Separate FOV and render pass (see main report topic 5).
- Poses may be anatomically wrong as long as they read in camera [mine].
- Keep hands in the lower third, out of the centre; show the object, not the back of the hand.

Action breakdowns **[mine]** (frames at 30 fps):

| Action | Beats | Common failure |
|---|---|---|
| Dealing a card | left holds deck; right thumb+index pinch top card (3) → slide off (3) → wrist flick (2) → release at peak speed → follow-through (6). Deck thins | card teleports; deck never moves |
| Fanning cards | thumb pushes, cards rotate about a lower-corner pivot 8–15° apart (8–12) | cards intersect |
| Peek at cards | cup hand, thumb lifts corner, head dips | angle shows nothing |
| Drawing banknotes | left holds wad; right thumb slides one note (4) → pinch (2) → pull, note flexes (5) → lay down, settle (6). Vary rhythm, one note sticks | rigid plank notes |
| Pushing chips or coins | flat fingers or edge of hand sweep, pieces trail | pieces move before touch |
| Rolling dice | cup, shake 2–3 times (12), open toward table, fingers splay (3) | dice leave from the palm back |
| Loading a revolver | open cylinder (thumb on latch), tip out, insert round by pinch (8 each), snap shut with wrist | no weight on the gun; support hand floats |
| Magazine reload | release button → mag drops → new mag from below, index along front edge → seat with palm heel (impact 2-frame shake) → slide | mag enters at an angle and clips |
| Pouring | grip, raise, tilt 60–100°, wrist leads, glass hand steadies | stream not from the lip |

Show a gun handling only as far as the game needs; these are animation beats, not instructions.

## 7. Gestures

### Types and timing
- Kinds: beat (rhythm), deictic (pointing), iconic (shape of a thing), emblem (culture-specific sign). Phases: preparation → stroke → hold → retraction.
- The stroke ends at or before the stressed syllable, not after; delayed strokes hurt recall, early ones did not ([Frontiers 2024](https://frontiersin.org/articles/10.3389/fpsyg.2024.1345906/full) [page]). Gesture onset averaged about 450 ms before speech in one study ([search](https://frontiersin.org/articles/10.3389/fpsyg.2024.1345906/full)).
- Gestures per minute: **not found**. Start [mine]: one every 4–8 s for a talkative character, 15–30 s for a reserved one.
- Start values [mine]: preparation 8–12 frames, stroke 3–6, hold 6–20, retraction 12–18. Retract may be skipped when the next gesture follows.
- Party-game set [mine]: point at player, "you?" self-point, shrug palms up, table tap, slam, facepalm, slow clap, chin stroke, finger drum, money rub, wave off, cross arms, count on fingers, "I'm watching you", hands up surrender.

### Worldwide audience
Meanings differ; thumbs-up is offensive in some places, the OK ring is read differently (including in Turkey), a V with the back of the hand outward and the horns sign insult in some cultures ([Wikivoyage list](https://en.wikivoyage.org/wiki/Gestures), [travel guide](https://www.globalrescue.com/common/blog/detail/offensive-international-travel-hand-gestures/) [search]; [study on opposite meanings](https://link.springer.com/content/pdf/10.1023/A:1024716331692.pdf) [search]). Rules [mine]: avoid middle finger, fig, moutza (open palm toward a face), horns, V back-out, chin flick; prefer whole-hand pointing, shrugs, claps and facial reaction; make emote sets swappable per region; never let an emblem carry required information.

## 8. Sources of hand motion and licences

Re-read on the day of use. Nothing was installed. None of the GPU models belongs on a 4 GB PC.

| Source | What, limit | Commercial | Price / where |
|---|---|---|---|
| [Handcraft](https://tympanus.net/codrops/discover/handcraft/) | authored hand clips with props, GLB, custom bone map | **MIT** [page] | free, runs anywhere |
| [MoCap Online Bar](https://mocaponline.com/products/bar) | body clips with fingers, bar and table | yes in product, no redistribution [prior] | USD 44.95 list |
| [Rokoko free packs](https://www.rokoko.com/mocap/free-mocap-assets) | 13 fight clips with fingers | page allows games [prior] | free |
| [NVIDIA EgoHand](https://huggingface.co/nvidia/EgoHand-v1) | hand reconstruction used with GEM-X; training data is egocentric | card: ready for commercial use, OpenMDW-1.1 [page] | rented GPU |
| [SAM 3D Body](https://github.com/facebookresearch/sam-3d-body) + [MHR rig](https://github.com/facebookresearch/MHR) | body and hands from single images, jitters in time | SAM License; MHR Apache 2.0 [page] | rented GPU |
| [MediaPipe Hand Landmarker](https://ai.google.dev/edge/mediapipe/solutions/vision/hand_landmarker) | 21 points per hand, video or webcam | Apache 2.0 repo [page]; model card not read | free; likely runs on an ordinary CPU [mine] |
| Webcam → pose library [mine] | use MediaPipe only to **choose timing and coarse curl**, then snap to library poses | as above | cheapest route |
| Smartphone or glove mocap (Rokoko gloves etc.) | best fidelity | hardware terms | costly; not priced |
| [TACO](https://arxiv.org/pdf/2406.06843) | two-hand object manipulation data | listed CC BY 4.0 [search; link may be a related paper] | verify before use |

**Do not use for a commercial game**
- [MANO](https://mano.is.tue.mpg.de/license.html): non-commercial research only [page]. [HaMeR](https://raw.githubusercontent.com/geopavlakos/hamer/main/README.md) requires downloading MANO [page].
- [WiLoR](https://raw.githubusercontent.com/rolpotamias/WiLoR/main/license.txt): CC BY-NC-ND [page].
- [InterHand2.6M](https://raw.githubusercontent.com/facebookresearch/InterHand2.6M/main/LICENSE): CC BY-NC 4.0 [page].
- SMPL-X, GRAB: non-commercial without a separate licence ([SMPL-X](https://smpl-x.is.tue.mpg.de/modellicense.html) [search]).

Video-derived hands are noisy. Cleanup [mine]: clamp to limits, apply coupling, low-pass 6–10 Hz (less on snaps), replace contact spans with library poses, keep only the timing.

## 9. Phone and three.js: cheapest good version

| Tier | Bones per hand | Poses | For |
|---|---|---|---|
| Mitten | 3 (hand, finger mass ×1, thumb) | 4: open, fist, point, grip | distant or stylised characters |
| Cartoon | 1 + thumb 2 + 3 fingers × 2 = 9 | 8–10 | **recommended** for low-poly party games |
| Five fingers, 2 joints | 11 | 12–16 | medium close |
| Full | 16 (1 + 5 × 3), plus optional 5th metacarpal | 16–30 | first-person and close-up |

All [mine]. For comparison, the WebXR hand standard uses 25 joints ([MDN](https://developer.mozilla.org/en-US/docs/Web/API/XRHand) [search]).

- Cost: two full hands add about 30 bones per character; with 8 characters that is 240 extra bone matrices per frame. Use full hands only on the local player and focused character; LOD to a baked mitten beyond that [mine].
- **Runtime blending** [mine]: store each pose as a one-frame clip with only finger tracks (quaternions). Give body clips no finger tracks, so hand clips do not fight them. Cross-fade 0.1–0.2 s (grip 0.06–0.1, relax 0.25–0.4); stagger fingers by offsetting fade start 15–30 ms per finger if done in own code with `slerp`. In three.js the mixer blends a remainder with the original state when total weight is below 1 [prior], so keep a base hand pose at full weight.
- Pose data: 15 quaternions ≈ 240 bytes per pose; 30 poses are trivial.
- Weights: max 4 influences; keep finger geometry separated so neighbours do not stick.

## 10. Errors: cause, script check, eye check

| Error | Cause | Script check [mine] | Eye check |
|---|---|---|---|
| Mannequin hand | rest pose exported straight | idle mean finger flexion < 15° fails | flat paddle in silhouette |
| Clone fingers | one value copied to all | adjacent PIP difference < 3° | comb-like |
| Fingers bend backwards or sideways | wrong bone roll or unclamped retarget | per-joint axis limits | pause at extremes |
| Broken wrist | arm IK reaching with the wrist | wrist swing > 60° or beyond arm limits | bent-back hand at contact |
| Candy wrapper | twist on one bone | mid-forearm area ratio | pinched forearm when turning palm |
| Thumb as fifth finger | no opposition axis | angle between thumb and finger flex planes < 30° in a grip | thumb nail parallel to others |
| Floating grip | pose made for another size | signed distance per pad | daylight between hand and object from side view |
| Penetration | no contact pass after retarget | signed distance < −4 mm | fingertips missing |
| Object jumps on pick-up | parent switch without matching transform | world delta at switch frame | pop at quarter speed |
| Object moves before grip | wrong event frame | object velocity > 0 before contacts closed | telekinesis |
| Fingers snap on one frame | pose swap without fade | angular speed > 1500°/s outside throws and slaps | flicker |
| Jittery fingers | video capture noise | sign changes in velocity per second | buzzing at rest |
| Dead hands | no finger keys in body clip | finger channels constant for > 10 s on screen | |
| Both hands mirrored | copy-paste pose | left vs mirrored-right difference < 5° | symmetrical "statue" |
| Hand unreadable on phone | dark against dark, too small | hand box < 3% screen height at key frame | squint at thumbnail |
| Six fingers or fused fingers | generated mesh or texture | bone and island count | count them |

**Script outline** [mine]: in Blender step every frame; for each finger joint read local rotation → check limits and coupling; for each contact marker compute fingertip bone-tip to prop mesh distance with `closest_point_on_mesh`; output worst frame per check and render a close-up of that frame. In the game, repeat the contact distance at the event frames to catch export loss.

**Eye routine** [mine]: for each grip render 3 close views (game camera, palm side, back side); for each clip a contact sheet of hand crops; watch once watching only the thumb.

## Not found / not verified
- Measured enslaving ratios, peak-aperture percentage, gesture rate per minute, a measured per-finger relaxed cascade from a normative study.
- The Lin, Wu, Huang paper itself (server refused); the coupling rule is quoted second-hand.
- Grip shapes, action beat sheets, phone tiers and all thresholds are my starting values. Nothing tested in Blender or on a phone.
- Pricing of glove or suit mocap with fingers; MediaPipe hand model card.
