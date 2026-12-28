# Body: walking to combat, objects to animals

Frames at 30 fps, adult of about 1.75 m. **S** = sourced. Unmarked numbers are untested starting values.
Before building a motion, read its **full card** in [movement-cards.md](research/movement-cards.md): phases, contacts, weight, force order, head, hands, entry and exit, variants, errors, checks. Sources: [body-and-gameplay.md](research/body-and-gameplay.md).

## State modifiers
Apply these to an existing clip instead of making a new one.

| State | Time | Range | Posture |
|---|---|---|---|
| Tired | ×1.15–1.3 | ×0.85 | head forward, sunken chest, fast breathing |
| Hurt | ×1.2 | twist ×0.5 | bent toward the wound, hand on it |
| Drunk | ×1.1–1.4, irregular | overshoot ×1.2 | pelvis late, head last, catch steps |
| Heavy load | ×1.2–1.5 | ×0.7 | leans against the load |
| Happy, angry | ×0.8–0.85 | ×1.15 | chest up or forward |
| Old | ×1.2–1.3 | ×0.75 | leans forward, wide base |
| Child | ×0.7–0.8 | ×1.1 | upright, bouncy |
| Large body | ×1.15–1.3 | – | wide stance, long settle |

Drunk is not random jitter on the bones; that reads as a glitch. It is slow drift below 1 Hz with late steps.

## Walking and running

**Most common basic error:** when walking, the body is **highest** over the planted foot and lowest with both feet down (S). When running it is the reverse: lowest over the planted foot.

| Gait | Speed m/s | Steps/min | Cycle (2 steps) | Foot on ground | Trunk lean |
|---|---|---|---|---|---|
| Walk | 1.4 (S) | 110 | 33 frames | 60% (S) | 2–5° |
| Jog | 2.5 | 160 | 22 | 40% | 5–10° |
| Run | 4 | 170 | 21 | 33% | 8–15° |
| Sprint | 7 | 260 | 14 | 25% | 10–20° |
| Crouch | 0.8 | 90 | 40 | 65% | 25–40° |

- Walking turns into running near 2.0 m/s (S). Leave ±0.2 so it does not flicker between them.
- Foot: heel → sole → toe. In a walk the pelvis moves about 5 cm up and down and shifts toward the planted foot (S). Shoulders rotate against the pelvis. The head is the steadiest part.
- **First step:** look → weight shift → lean → foot. **Last step:** foot plants ahead, pelvis overshoots 3–6 cm and settles.
- **Turn:** eyes → head → chest → pelvis → feet. Turning on the spot beyond 45° takes steps; a planted foot does not spin. A 180° running turn is its own clip.
- **Backwards and sideways:** do not play the forward clip in reverse. Going backwards, the toe lands first.
- **Limp:** short stance on the bad foot, long on the good one, ratio under 0.8. The bad side never switches.
- **Stairs:** the knee lifts going up; the toe lands first going down. The body follows a smooth ramp and the feet land on the treads.
- **Ground:** short, flat, wide steps on ice; high knees in snow; the foot comes free late in mud; arms and trunk push in water.
- **Idle** is the animation seen most: weight 60/40, breathing, a weight shift every 4–10 s. Characters must not breathe in unison.

| Looks like | Cause | Check |
|---|---|---|
| Skating | playback speed does not match real speed | world speed of the planted foot |
| Floating | no pelvis bob, or inverted bob | when the pelvis is lowest |
| Robot walk | perfect left/right mirror, no shoulder rotation | difference after a half-cycle shift |
| Turning on ice | body turns, feet do not step | planted-foot rotation < 10° |

## Air and climbing
- Jump: squat (2–4 frames for a player character), push, rise, short hang, land. Choose the pose by **vertical speed**, not by time.
- Land by fall speed: small knee bend under 3 m/s; squat at 3–6; hand to the ground at 6–9; roll above that. Feet first, then pelvis, head last.
- In a long fall the arms seek balance and the feet seek the ground.
- A roll goes diagonally from shoulder to opposite hip. The head does not touch the ground.
- Vault and climb: the hand meets the edge within 3 cm; weight passes from hand to torso to foot. The body does not rise like a lift.
- Hanging: the body swings after the catch and the pelvis settles under the gripping hand.
- Ladder: opposite hand and foot move together; three contacts at all times.
- Trip: trunk pitches forward, 1–3 fast long steps, arms forward, then recovery or a fall.

## Combat and reactions
Frames: wind-up / active / recovery.

| Move | Frames | Where the force comes from |
|---|---|---|
| Jab | 3–5 / 2 / 6–9 | rear foot, shoulder |
| Cross, hook | 6–9 / 2–3 / 10–15 | rear foot pivots, hip leads |
| Kick | 8–14 / 3 / 12–20 | support foot turns out, shin last |
| Light weapon | 6–10 / 3–4 / 10–14 | hip → wrist |
| Heavy weapon | 15–25 / 3–5 / 20–30 | the body swings, extra step |
| Enemy attack the player must read | wind-up ≥ 12–18 | reads as a silhouette |

- A miss does not look like a hit: the arc continues and recovery is longer.
- In a block the arm gives and the foot braces; the attacker reacts too. In a dodge the head and chest leave the line first.
- **Reaction:** depends on the direction and place of the hit. The struck point moves first, its neighbour 1–2 frames later; head and arms overshoot. A hand goes to the sore spot 8–15 frames later.
- **Stagger:** each time the weight leaves the feet, a step goes under it. Each step is shorter than the last.
- **Fall order:** backwards: knees, hips, back, shoulders, head. Forwards: knees, hands, forearms, chest. Nobody falls like a plank.
- **Getting up:** 30–45 frames from the front, 40–60 from the back. The weight passes over a support.
- **Guns:** muzzle, shoulder and eye line up. Recoil arrives in 1–2 frames and returns in 5–10, and the chest moves too. The magazine changes hands on event frames.
- **Several opponents:** one or two attack at a time while the others circle.
- Paired motion, contact and breakage: [contact-and-breakage.md](contact-and-breakage.md).

## Objects and environment
Shared flow: stand → look → reach → grip → **then** move → release. Store `standPoint`, `gripPoint`, `attachFrame` and `releaseFrame` on the object.

- **Sit** 30–45 frames: trunk forward, pelvis back and down, contact, trunk returns. **Stand:** the pelvis does not leave the seat until the nose is over the toes. The usual error is going straight down and up.
- **Heavy lift:** wait 4–8 frames after gripping, push with the legs, keep the object near the belly, arms last.
- **Door:** pushing puts the shoulder behind it; pulling needs a **step back**. The hand arrives before the door moves and stays on the handle while it swings.
- **Drink:** the head comes to the glass, the elbow lifts, the glass does not enter the face. **Eat:** the head leans to the fork, 2–4 chews.
- **Hand over:** meet in the middle, both hold for 4–8 frames, the receiver's arm dips 2–3 cm.
- **Lean on a table:** palm flat, shoulder slightly raised.
- **Cards and money:** the torso does not freeze while the hands work. Lean in to bet, lean back to hide.

## Non-humans

| Creature | Rule | Common error |
|---|---|---|
| Quadruped | walk: left hind, left fore, right hind, right fore (S); trot: diagonal pairs; the spine opens and closes in a gallop | random legs, stiff spine, bending the hock like a knee |
| Bird | wing spread on the downstroke, folded on the upstroke (S); body rises on the downstroke; brakes to land | plank wings |
| Insect | six legs in groups of three, short bursts and freezes | all legs together |
| Snake | on land every part follows the **same path** as the head (S) | wriggling on the spot |
| Fish | the wave grows from head to tail (S), faster with speed | shaking the head |
| Giant | stretch time by the square root of the size; weight shifts before a foot lifts; dust and sound on landing | human timing |
| Robot | one axis at a time, in sequence, small overshoot and lock | breathing and soft arcs |
| Vehicle | body on springs: back on throttle, forward on brakes, outward in corners; the driver lags | body glued to the wheels |
| Rider | follows the mount 1–3 frames late | welded to the saddle |

For a monster, take the weight rule of the nearest real animal and add one odd trait.
