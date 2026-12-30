# Hits, slashes, bullets, steps, trails

A hit is felt when something **resists**. The effect shows where, from which direction, on what material, and with what result. It cannot replace a pose that glides through the enemy: first look at the animation skill, "contact".

## The six swings
Swing the same weapon at: air, shield, soft body, stone, something invulnerable, and into an interruption. All six must differ. The clip gives possible contact times and paths; the **result** gives place, material, strength. If dust and chime sit in the clip, misses celebrate too.

| Who | Before | Contact | After |
|---|---|---|---|
| Animation | Direction, commitment | Meets, stops or bounces | Follow-through |
| Effect | Free line of the blade | Mark at the point, material flies | Opens view, trace |
| Sound | Air | Short hard start = hardness | Body, bits, room |
| Camera | Still | Small push along the force (optional) | Returns exactly |
| Target | – | Gives way **in the same frame** | Stagger, dent |
| Interface | – | Number changes when true | Stays readable |

## Direction
Two arrows at the contact: where the force came from; where the surface faces. Head-on: fan back around the surface normal. Glancing: narrow streak *along* the surface. A round star fits every hit and therefore tells nothing. Mirror the attack: the effect must mirror too.
- **Blunt:** short flat mark across the force, broad low pieces, dust pressed out at the sides.
- **Cut:** long narrow opening along the blade path, a few fast strokes beyond it.
- **Stab:** small ring around the entry, short marks back towards the attacker.
- **Blocked:** bright on the guard, nothing on the body; hard, high sound; opponent slides back.
- **Invulnerable:** hollow sound, slides off the outside.
- **Miss:** only air.

**Three sizes that separate in flight.** What makes a dry hit without any fire feel physical **(T)**. All start at the contact, away from the blow, but air treats them differently:
| | Speed | Slowed by air | Life | Job |
|---|---|---|---|---|
| Fine streaks, chaff, sparks | 5–9 m/s | medium | 0.25–0.5 s | direction, reads first |
| Middle pieces: straw, chips | 2–6 m/s | little; fall, bounce, stay | 6–10 s | material, weight |
| Dust cloud | 2–4.5 m/s, stops almost at once | strongly | 1–1.7 s | size, afterglow *behind* the target |

Different lengths and shapes within each size, or it rains matches. Then the trace on the target: a notch with a pale edge, torn straw. **Hit, block, miss** must differ in *where matter flies and what the bodies do*, not in colour: hit → behind the target, target leans, trace; block → back towards the attacker, blade springs back, target upright, scrape on the shield; miss → blade runs through to the ground, thin trail of air, nothing else moves. Our test: three grey pictures 160 pixels wide could be told apart. Sword in both hands: fix the hands to the grip and solve the arms from there, never the reverse, or the blade floats beside the fist.

**Strength** grows by: longer held pose, bigger reaction, deeper sound, wider debris, more left behind. Only then more light. Keep the brightest step for the decisive hit.

**Where:** never on the face for longer than an instant. The next decision is in the face and shoulders of the opponent. Effects go behind or beside, on the far side of the push.

## Slash arcs and trails
A slash arc is **the memory of the blade**, not a crescent sticker.
1. Take base and tip of the blade from the *displayed* skeleton, with extra samples in fast frames so that the arc stays round.
2. Begins after commitment, strongest where the blade is fastest, ends on interruption.
3. Front edge sharp and bright, inside thin, tail eaten away from the old end (threshold, not only transparency).
4. Memory: quick 50–90 ms, grand 120–180 ms. Measured in time, so that it does not grow at low frame rate.
5. Check: edge-on view, blade standing still, turning around, teleport (cut the strip).
Quiet games: a brush, an oar, a ribbon follow the same rules, softer. In Chicory the brush sound follows the speed of the hand **(S)**.

**Projectile.** Head clear and followable, history much softer. If the tail does not hurt, it must not look as if it did. Turn the head first, then the trail bends. Portal, rewind, death: end the strip.

## Gun
- **Ray, muzzle, picture** are three things. The rules decide the hit; the picture starts at the visible muzzle and never goes through a wall that stopped it.
- Muzzle: uneven star in the barrel's direction, 1–2 frames, turned each time; a short light on hands and near walls (Quake: 0.1 s **(S)**); smoke more with heat. Hold the trigger: can you still see the target?
- Tracers: some shots, thin, short, fast.
- Impact by material: *stone* pale chip and dust; *wood* splinters along the grain; *metal* short sparks along the scrape; *earth* clump upwards; *water* thin column; *glass* hole and lines; *cloth* hardly anything, sound.
- Hole stays, fades away unseen. Shots at thin air leave nothing.
- Expected and confirmed: [readability.md](../readability.md) "Truth of a hit".

## Steps and landing
From the actual contact, after foot correction. First heel, then push of the toe: material flies **backwards from the toe**. Speed, weight and ground decide; on clean floor sound alone. Wet soles leave three or four fading prints. Every step the same puff turns a walk into a machine: only starts, stops, turns, sprints.
Landing: contact, body gives way, low ring of dust flat along the floor *delayed by the give*, 0.1–0.25 s, wider for heavier. Not over the edge of a cliff.
Skid: lines under the foot, dust from the front edge, stops with it.

## Blood, and what can replace it
Blood reports: hit, place, strength. The same report without blood: cloth fibres, feathers, sparks, splinters, paint, leaves, lost pixels, light from a crack. Then a dent or a tear stays on the figure. If blood: dark, few heavy drops along the force, falling, sticking; no red fog, nothing on the lens. Setting: off *and still readable*.

## Camera, stop, vibration
[timing.md](../timing.md). First make the hit good without all three.

## Wrong → why → repair
| Seen | Why | Repair |
|---|---|---|
| Weak in spite of light | No resistance in the pose | Stop at contact, target answers at once |
| Late | Effect waits for loading or the clip's end | Prepare; bind to the event |
| Floating | Fixed height or distance | Real contact point |
| Same everywhere | One star for everything | Material and direction |
| Hides everything | Centred, large, long | Beside, half as long, core out after 2–3 frames |
| Feels like stutter | Everything stopped, also the particles | Hold only the poses |
| Arc has corners | Too few samples | Samples between frames |
| Slash cuts the hilt | Wrong points | Base and tip of the blade |
| Crescent hangs in the air | Lives on after the swing | Tail erodes in ≤ 0.1 s |
