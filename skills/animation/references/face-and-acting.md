# Face, eyes and acting

Frames at 30 fps. **S** = sourced; unmarked numbers are starting values. Sources and full tables: [expression-feel-production.md](research/expression-feel-production.md), sections 1, 3 and 4.

## Three questions first
What does this character want? Who are they watching? What just changed? If the pose does not answer, the face will not save it.

## Eyes
- Order: eyes → head → body. The eyes turn alone up to 20–25°; beyond that the head joins (S).
- Eyes jump, they do not glide: 1–3 frames to a new point, then rest for 0.3–2 s.
- Both eyes aim at the **same point**. Do not copy one eye's rotation to the other. Keep the target farther than 25 cm.
- The upper lid follows the eye and drops when looking down. If it does not, a calm character looks shocked.
- **Blink:** closes fast, opens slowly, lids fully meet. About 3 frames closing, 1 held, 5 opening; every 2–7 s, irregular. Large gaze shifts and emotion changes trigger blinks. Afraid or aiming people blink less, nervous ones more.
- Listeners look away for about 1 s every 7 s; speakers for about 2 s every 5 s (S).
- Without a point of light in the eye the gaze looks dead. It is the cheapest sign of life.
- **Jump length:** bigger jumps last longer, almost in a straight line (S). Start with 21 ms + 2.2 ms per degree (common textbook values, not checked here). Never ease a glance over 200 ms.
- **Fixation is not still.** Add a tremor of about 0.1–0.2° and a small new jump of 1–3° every 0.5–2 s around the same target.
- **Head follows late:** the head takes 20–30% of a small glance with a soft spring of 0.3–0.5 s, while the eyes turn back to stay on the target.
- **Blink curve:** closing is roughly 40–47% faster than opening (S); opening starts fast and ends slowly. Heavy or old characters blink slower. Lids rotate about the centre of the eyeball; they do not slide.
- **Pupil:** one slow value, 0.8–1.25 of rest. Smaller for suspicion, anger and bright light; larger for fear, interest and darkness. It moves over 0.3–1 s, never in one frame.
- **Mood is an offset** on both lids, kept through blinks and gaze. Lower lids rising sells suspicion and real smiles more than the brows do.
- **Drawn or clay faces:** hold each eye and lid pose for 2–6 frames and *swap* it. Redraw the edge of the iris a few times a second and keep the background steady. In one measured clay-style trailer the faces changed about six times a second while the picture ran at 60. If everything boils all the time, the eye cannot find the expression.
- Animals: use their own signs of life. A frog's throat pumps, a horse's ears turn, a lizard blinks from below.
- What the model must provide: the character skill, `eyes-and-mouth.md`.

## Emotion
Parts do not move together. Start frames: eyes 0–3, brows 2–5, jaw 3–6, lips 4–12, head and shoulders 4–10.

| Emotion | Brows and eyes | Mouth | Body | Time |
|---|---|---|---|---|
| Joy | soft, eyes narrowed | wide smile | bouncy, chin up | 0.5 s |
| Sadness | inner ends up, heavy lids | corners down | collapses | 1–1.5 s |
| Anger | down and together, fixed stare | pressed | forward, head low | 0.3 s |
| Fear | up and together, darting eyes | pulled back | withdraws, shoulders up | 0.15 s |
| Surprise | both up | jaw drops | head back | 0.1–0.2 s, lasts under 1 s |
| Disgust | one down, narrowed | upper lip raised | turns away | 0.3 s |
| Pain | squeezed shut | open or clenched | curls toward the hurt | 2–3 frames, fades over 1–2 s |
| Drunk | loose, half lids | slack | head drops, recovers late | slow |
| Smug | one brow, looks at the victim | one-sided | leans back | long hold |

- A **real smile** narrows the eyes, arrives slowly and leaves slowly. A fake one stays in the mouth and ends quickly.
- Left and right differ by 1–2 frames and 5–15%. Keep a trace of the previous emotion for 1–3 s.
- Breathing: calm 12–18 per minute in the chest; nervous 20–30 in the shoulders; held in fear, then released.
- In a game without speech, swallowing, sighing, eye rolls and flinches replace dialogue.
- With speech, the lips prepare about 120 ms before the sound, and M, B, P close them fully (S). The upper face does not freeze while talking.
- Test beards, glasses and hats for clipping at the most extreme expressions.

## Body language

| Situation | Body |
|---|---|
| Waiting for a turn | watches the active player, plays with something, grows impatient |
| Thinking | looks away 3–4 s, touches the chin |
| Winning | open chest, rises fast, holds 0.5–1 s, looks at the loser |
| Losing | collapses, head down, one late breath; the angry type hits the table |
| Afraid | weight back, shoulders up, few blinks |
| Suspicious | head turns little, eyes a lot; long hold |
| Embarrassed | shrinks, looks down and aside, touches the neck |

- One clip, different people: spine curve, head and shoulder height, stance width, speed 0.8–1.2, range 0.7–1.3.
- An **idle** is layered: base loop (6–12 s) + breathing + gaze + a fidget every 8–20 s. Never the same fidget twice in a row.
- A seated character's pelvis and feet stay locked. Posture changes push off the table or armrest.
- A late answer reads as doubt or a lie. Use that on purpose.

## Tension and jokes
- **Tension:** motion slows, one person notices, the others freeze 4–10 frames apart, only eyes move, 0.5–2 s of silence, then release.
- **Joke:** readable setup 1–2 s → small warning 4–8 frames → pause 0.3–0.8 s → one fast event 2–5 frames → hold the result 0.6–1.5 s → aftershock (the last coin drops). Only one thing moves during the punch.
- If every reaction is at maximum, none is special.

## Groups
- Give out roles: one startles, one laughs, one does not care, one is not looking, one is late.
- Delay 4–8 frames by distance plus a random 0–6. Outside paired motion, no two people start on the same frame.
- They look at the event first, then at each other or the player.

## Craft
- Storytelling poses first, then extremes, then breakdowns, curves last. Do not polish a blocking that does not read.
- It should read as a black silhouette at the target screen size.
- A strike accelerates into contact and stops hard; a reaction starts fast and slows. Easing everything in and out feels floaty.
- Exaggeration: push extremes 10–30% for realism, 50–100% for cartoon.
- Player input shows a visible response within 2–3 frames (at 60 fps) and never later than 100 ms. Long wind-ups belong to enemies, not to the player.

## Cheap phone version
Two bones for the eyes, plus lids and brows, three mouth shapes, a light point in the texture, automatic blinks and gaze. One seated base, 4 fidgets, 6 emotion poses. Full clips only for the two characters in focus. If the face is under 30 pixels wide, act with the head and shoulders.

## Errors
Frozen upper face · crossed or diverging eyes · perfect symmetry · regular blinks · expression change in one frame · everyone reacting together · eyes on nothing · reaction before its cause · arms glued to the body so the pose does not read.
