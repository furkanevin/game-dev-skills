# Camera, feel and secondary motion

**S** = sourced; unmarked numbers are starting values. Full tables: [expression-feel-production.md](research/expression-feel-production.md), sections 5–7.

## Camera
In three.js `fov` is the **vertical** angle. A portrait phone has a very narrow horizontal view (55° vertical ≈ 27° horizontal).

| Setting | Landscape | Portrait phone |
|---|---|---|
| Third-person follow | 45–55° | 55–70° |
| Table, conversation | 30–40° | 40–50° |
| First-person world / arms | 55–65° / 40–55° | 65–75° / 45–60° |
| Follow distance | 3–5 m | 4–6 m |

- In portrait, stack things in **depth**: face in the upper third, hands in the middle, the lowest 25% for the interface and thumbs.
- Follow without overshoot (position half-life 0.08–0.2 s). Pull in at once when a wall blocks, ease out slowly.
- Draw first-person arms with their own field of view in a separate pass. Keep the centre of the screen clear.
- Do not cut on the hit; hold 0.5–1 s after the result. Reaction shot 0.8–1.5 s. An unskippable scene stays under 3–5 s.
- For tension, push in 2–5% over 2–4 s.
- Do not attach the camera to an animated head bone or roll the horizon. Shake and head bob can be turned off, and `prefers-reduced-motion` is respected (S: Xbox Accessibility Guideline 117).

## Hit feel

| Strength | Hit-stop | Camera kick | Particles | Vibration |
|---|---|---|---|---|
| Light | 30–60 ms | 0.3° | 4–8 | 15 ms |
| Medium | 80–100 ms | 0.6° | 8–16 | 30 ms |
| Heavy | 130–170 ms | 1° | 16–30 | 40-30-60 |
| Finisher | 200–300 ms, then brief slow motion | 1.5° | – | 40-30-80 |

- Attacker and victim both freeze; the victim shakes. Debris keeps moving during the freeze, or it looks like a stutter.
- Picture, sound and shake start on the **same frame**.
- Use one shake system: a value from 0 to 1, effect by its square, with decay. Stacked shakes never exceed 1.
- **Sound:** impact (5–30 ms) + body (80–200 ms) + material (100–600 ms) + a voice 60–200 ms later. Phones barely play below 150 Hz. Use 3–6 variations, never the same twice in a row, pitch ±5%.
- Browser audio unlocks on the first touch; preload and decode it. **iPhones have no web vibration** (S), so do not rely on haptics.
- **Input forgiveness (60 fps):** early press 6–10 frames, ledge 5–6. Keep cancel windows as data beside the clip.
- It breaks when overdone: constant shake, debris over faces, long freezes, more than 3 flashes per second (seizure risk).

## Secondary motion
Bake what the player cannot affect, use cheap springs for what reacts, and use the shader for what is small and numerous.

| Part | Frequency | Damping ratio | Lag |
|---|---|---|---|
| Short hair, ears | 3–5 Hz | 0.3–0.5 | 1–3 frames |
| Long hair, tail | 1.5–3 | 0.25–0.4 | 3–6 |
| Belly, cheeks | 2.5–4 | 0.3–0.5 | 2 |
| Earring, necklace | 2–3 | 0.1–0.2 | free |
| Belt, pouch | 3–6 | 0.6–0.8 | 1 |
| Coat hem | 1–2 | 0.5–0.7 | 3–5 |

- Solve springs at a fixed 60 Hz step, clamp `dt` and reset on teleport. Otherwise they explode after returning to the tab.
- **Cloth folds from the pose** (elbow, armpit, waist) are not springs: joint-angle-driven shapes, see the character skill, `form.md`, "Clothes in motion". Springs move only the free ends.
- **Cloth and hair:** painted or rigid first, then 2–4 spring bones, 4–8 around a wide hem. Full cloth simulation only for one showpiece.
- **Liquid:** the surface stays level with the world and springs with the glass's acceleration (15–20° at most).
- **Banknote:** strip with 3–5 bones, sways and falls at 0.3–1 m/s. **Card:** 1–2 bend bones, slides 100–300 ms on landing. **Coin:** 1–2 bounces, then a quickening wobble.
- **Lamp:** swing period 2π√(L/g), about 2 s for 1 metre. It carries its light with it.
- **Wind:** one shared gust moves leaves, flags and lamps together, offset by position.
- **Breakage:** glass breaks at once into curved shells; wood into a few long pieces along the grain; walls into large chunks and lingering dust; ceramic into angular pieces with little bounce. Pieces come from a pool and stop or fade in 1.5–3 s.
- **Background life:** 20–60 dust motes in a light beam, someone who scratches now and then, smoke.

## Independent of frame rate
Do not use a fixed factor per frame:
`x += (target - x) * (1 - Math.pow(2, -dt / halfLife))` (S)
Test that 30 and 120 fps give the same result.
