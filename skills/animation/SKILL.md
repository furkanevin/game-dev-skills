---
name: animation
description: Create, fix and integrate any kind of game character motion - walking, running, jumping, climbing, combat, guns, falling, sitting, handling objects, hands and fingers, face and gaze, acting and comic timing, animals and creatures, camera and hit feel, cloth, hair, liquids, breakage - plus motion sources, Blender cleanup, lossless export to three.js and review. Use for "make an animation", "fix this animation", "the motion looks fake", "feet slide", "hands look unnatural", "arm bends backwards", "it clips through", "the hit has no impact", "good in Blender but bad in the game", "mocap", "characters for a new game"; Turkish requests too - "animasyon yap", "animasyonu düzelt", "hareket yapay", "ayak kayıyor", "el doğal değil", "vuruş hissi yok". Not for UI transitions, CSS animation, video or motion graphics, or static modelling and texturing.
---

# Animation

Goal: motion that makes people believe the character is alive. A small team gets close with a few motions finished by hand, not by competing with a large studio's data and staff.

The principles hold in any engine. Code notes are for three.js and tool steps are for Blender; use the equivalent elsewhere.

**Core idea:** good motion is *performed* first and edited second. Motion built by blending joint angles by hand looks fake. A good clip also breaks when the game recomputes it.

## Which file

Open only what the task needs. Hands, gaze and checks matter in almost every task.

| Task | File |
|---|---|
| Walking, jumping, combat, objects, animals, vehicles | [body.md](references/body.md) |
| Hands, fingers, grips, gestures | [hands.md](references/hands.md) |
| Face, eyes, emotion, posture, jokes, groups | [face-and-acting.md](references/face-and-acting.md) |
| Camera, hit-stop, sound, haptics, cloth, liquid, paper | [camera-feel-secondary.md](references/camera-feel-secondary.md) |
| Transitions, blending, IK, physics, multiplayer | [systems.md](references/systems.md) |
| New game: style, skeleton, clip list, budget | [production.md](references/production.md) |
| Two-person contact, prop hits, breakage | [contact-and-breakage.md](references/contact-and-breakage.md) |
| Blender to the game | [export.md](references/export.md) |
| Pass/fail thresholds | [checks.md](references/checks.md) |
| Where to get motion, licences | [sources.md](references/sources.md) |

Most numbers are starting values and have not been tested. On first use, try them on a clip you know is good, then mark the ones that work as "tested" in that file.

**Widen the scope yourself.** Even when the user names one move, plan its entry and exit, the idle hand, the gaze, the feet, where the prop comes from and goes to, and how the other characters react.

## Workflow

Do not start a step before the previous one passes.

### 1. Read the scene
- Read the project's motion rules and its list of past mistakes. If there is none, start one at the first mistake. Project-specific lessons go there, not into this skill.
- Write one sentence: who does what to whom, with what, why, and what should make the audience laugh or tense up?
- Measure the real distances in the game: shoulder to target, shoulder and head heights, nearby obstacles, arm length. If the arm cannot reach, move the body. Do not bend the wrist or stretch the arm to cover the gap.
- Where does the prop come from, and where does it go afterwards?

### 2. Choose the source motion
Order of preference and licences: [sources.md](references/sources.md).
1. Video of this exact action (filmed or generated) → video-to-motion model → cleanup in Blender.
2. Text-to-motion or a library clip, with the same cleanup.
3. Hand posing only, for small fixes and fingers.

Take the **whole body** from the video. Taking only arm angles and inventing the rest loses the weight. Before any cleanup, watch the raw motion on the character; if it feels dead, change the take or the source.

### 3. Finish it in Blender
- Characters, furniture and props stand in the scene at the sizes and positions used in the game.
- Author two-person motion as a **pair**: shared origin, shared clock, named contact frames.
- Bake a finished pair for each target direction (left, right, opposite). The opposite side often needs its own motion.
- Fix in this order: feet → pelvis → chest → arm → hand → fingers → head and eyes. Do not fix the next one until the previous one is solid.
- Details and breakage: [contact-and-breakage.md](references/contact-and-breakage.md).

### 4. Move it to the game without loss
Bake the full skeleton and play it as it is. Game code makes only small corrections at contacts. Rules: [export.md](references/export.md).

To pass, put Blender and the game side by side at the same frames and measure the bone difference.

### 5. Measure
Thresholds: [checks.md](references/checks.md). Run the project's motion check if it has one. If not, write a small check for the three mistakes that recur most.
- Try a new check on the old broken version first. If it does **not** fail there, the check is useless.
- Never loosen a threshold to pass. Measure every position, direction, body size and character count.

### 6. Look at it
Numbers catch faults; they do not show beauty. Open the frames and write down what you see.
1. Normal speed three times, then quarter speed, then frame by frame for 10 frames before and after the key moment.
2. Source video, Blender and game side by side at the same frames.
3. The player's camera at the target device's size **and** a side view, for each target direction.
4. Turn off sound and effects. If the motion only works when debris flies, it is weak.

Ask at every frame:

| Look at | Broken when |
|---|---|
| Where do the feet stand? | Sliding, floating, sunk into the ground |
| What carries the weight? | Body hangs forward without support or floats up |
| Where does the palm face? | Back of the hand faces the target, wrist is broken |
| What is the idle hand doing? | Hanging in the air; it should rest, hold or balance |
| Is anything inside anything? | Torso in furniture, arm in own body, prop in own head |
| Can the prop be read on a small screen? | Hidden behind the hand or arm in the wind-up, so it reads as a bare fist |
| Where does the prop go after the action? | Drifts to the face and reads as another action, such as drinking |
| Where are the eyes and head? | Not on the target |
| When does the other person react? | Late, weak, or before the hit |

### 7. Show it or send it back
- If any row is broken, do not show it as finished.
- If two rounds do not fix the same complaint, stop adjusting curves and change the **source or approach**.
- Say clearly what was not measured. "Checks pass" covers only what the checks measure.
- The user gives the final score. An AI judge's list of faults is useful; its score is not.
- For each new kind of mistake, add a row to the project's list and a measure to its check.

## What makes motion feel real

In order of effect:
1. A performed source.
2. Contact that really touches: feet, seat, resting hand, grip, hit.
3. Force that starts at the hips: pelvis → chest → upper arm → forearm → hand → prop. They do not all peak on one frame.
4. Wind-up in the opposite direction, slow build, few frames for the strike, then a short hold.
5. A reaction on the same frame that is strong enough. Too much is forgiven more easily than too little.
6. Hit-stop, camera and sound on the exact frame.
7. Eyes leading the head, breathing, and offset timing between the two arms. Nobody freezes completely in a hold.

Style sets the exaggeration: poses and reactions grow in a comic game and shrink in a realistic one. Contact and weight must hold in both.

## Limits
- Ask the user before downloading a large model or renting a paid GPU.
- Do not upload someone's personal footage anywhere, or commit it, without their approval.
- Reread the licence on its official page on the day you use it. Do not commit raw mocap files.
- For reasons, sources or a full movement card, open the reports in `references/research/`. They are long. The one for hits, export and motion sources is [hits-export-sources.md](references/research/hits-export-sources.md).
