# Two-person contact and breakage

## Paired motion
In The Last of Us Part II, Naughty Dog builds each melee attack with separate animations for attacker and target, start conditions, and hit-frame tags on the timeline ([source](https://gamedeveloper.com/design/how-naughty-dog-defined-melee-attacks-and-behaviors-in-i-the-last-of-us-part-ii-i-)). The same idea at small scale:

- Write contacts as data: name, start and end frame, which point meets which point, allowed error.
- Turn to a side target from the pelvis and re-plant the feet; do not only twist the waist.
- Mirroring left to right moves the prop to the other hand. Do it only on purpose.
- Close height differences with the pelvis and torso first, the hand last.
- If a strike goes upward, fix shoulder and head height first: lower the victim, straighten the attacker.
- Tables, counters and walls are obstacles. If the torso enters one, move the pelvis; do not only bend the waist.
- A held arm belongs to two people. After fixing one, check that the other's arm does not enter their own body.
- Reaction order: head, neck, chest, pelvis, arms. The head is farthest 2–4 frames after contact and returns more slowly.
- When the victim's pose changes, measure the head position again and bake the clip again.

## Example: hitting a head with a prop
For anything swung in one hand, such as a bottle, bat or pan. The timing is a suggested start (30 fps, contact on frame 27):

| Frame | Attacker | Victim |
|---|---|---|
| 0–3 | eyes, then head, to the target | unaware |
| 3–12 | weight shifts, free hand **grabs** the collar or shoulder | shoulder gives on the frame of the grab |
| 12–21 | chest turns back, elbow bent, prop above the head | off balance, looks up |
| 21–23 | short living hold at the top | realises |
| 23–27 | pelvis, chest, arm, wrist | ducks too late |
| 27–30 | 2–3 frames of hit-stop | head moves on the same frame |
| 30+ | arm continues past the head; if the prop broke, the rest stays in the hand | dazed, comes back |

- Reference poses. Wind-up: elbow out at shoulder height, hand beside the ear. Top: elbow forward, prop behind. Strike: arm extended.
- The palm faces partly the target and partly the middle of the body. The back of the hand does not face the target.
- Hold the prop by its thin end; the heavy part lands on the target.
- If 1.5 seconds is too tight, end the attack there and let the reaction run to 2.5–3 seconds.
- Keep the place where the legs end out of frame after the hit.

## Breakage
Numbers in this section are starting values.
- Cracks cross glass in less than one frame, so do not animate them. Swap to the broken version on the exact contact frame.
- Pre-fracture glass as a **shell with thickness**. Solid chunks look like rock; flat triangles look like paper.
- Use very uneven sizes: one jagged piece left in the hand, 3–5 large curved pieces, 8–14 medium, 20–40 small chips.
- On the swap frame, the pieces match the outline of the whole object exactly.
- Speed: 0.4–0.7 of the object's speed at that point, plus 1–2.5 m/s outward, plus some randomness and spin. Most pieces continue along the swing; they do not explode as a sphere.
- One bounce, then rest. No physics engine needed.
- Large pieces do not cover the face or the camera.
- On phones: one shared material, 2–4 draw calls, no refraction pass, bright edges. Compile lights and materials at startup, or the game freezes at the moment of breakage.
- Characters freeze on the hit while pieces move at 10–20% speed. The camera kicks 1–2 cm and settles in 150–250 ms.
