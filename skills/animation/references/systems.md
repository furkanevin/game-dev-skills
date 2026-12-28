# Systems that connect motion in play

**S** = sourced; unmarked numbers are starting values. Details: [body-and-gameplay.md](research/body-and-gameplay.md), sections 6–7.

## Main principle
**Gameplay code** owns the position and animation follows it. An invisible capsule carries the character; clip speed and foot locking adapt to the capsule. Attacks, climbing and getting up may take root motion from the clip.

## What you need, and when

| System | Needed | Simplest version |
|---|---|---|
| State machine | always | state, minimum time, fade time, can it be interrupted |
| Transition | always | 0.1–0.25 s; 0.05 s into a reaction |
| Blend by speed | walking speed varies | weights of the two nearest clips, total 1 |
| Shared phase | **required** when two gaits blend | one `phase` 0–1, 0 = left heel |
| Frame by distance | stopping, landing, approaching an object | pick the frame from the metres left |
| Decaying difference (inertialization) | motion that is often interrupted | switch at once, decay the old difference with a 0.05–0.12 s half-life |
| Additive layer | aim, breathing, flinch, lean | difference from a reference frame |
| Upper-body mask | acting while walking | split the clip by bone name; give 30% to the spine |
| Foot IK | stairs, slopes, close camera | one ray per foot, lower the pelvis, two-bone solve |
| Look-at | almost always | spread over chest, neck, head and eyes, with limits and a spring |
| Springs | hair, tails, bags | [camera-feel-secondary.md](camera-feel-secondary.md) |
| Step planner | many-legged creatures | step in 3–6 frames when the foot is too far, never while its neighbour is in the air |
| Ragdoll | death, comedy | 10–15 bodies; to get up, freeze the pose and blend into the clip over 0.3–0.5 s |
| Active ragdoll | wobbling **is** the game | hard to tune, expensive online |
| Motion matching | **not needed** at this scale | wants a large mocap library |

## Frame order
restore clip pose → input → movement → state → mixer → decaying difference → additive layers → foot and hand IK → look-at → springs → render.

## three.js traps
- `syncWith` copies only seconds and speed (confirmed in the r187 source). It does not align walk and run clips of different lengths. Write `action.time = phase * clip.duration` and set those clips' speed to 0.
- Clip speed = real speed / the clip's own speed. Outside 0.8–1.2, switch to another clip.
- `makeClipAdditive` changes the clip in place; pass a copy.
- IK stacking on the mixer: [export.md](export.md).
- Do not use a cross-fade and a decaying difference together; that smooths twice.

## Multiplayer
- Do not send bones. Send position, velocity, direction, aim, state and events: `{action, variant, startTime, seed, target}`.
- Draw remote characters about 100 ms in the past (S: Source engine). A lost packet stalls a WebSocket stream, so allow 100–150 ms.
- Your own character starts its wind-up at once and the server confirms the result. The wind-up hides the delay.
- Tie shared moments to **server time**. The server knows the result before the screen does; do not show the notice before the picture.
- For ragdolls, sync only the pelvis and final position. In paired motion the server chooses both positions.

## Many characters on a phone
Up to 8 near characters at full quality; mid distance at 30 Hz without IK; far at 10–15 Hz. Accumulate `dt` for throttled characters. Start everyone at a different phase.

## Build order for a new game
1. Capsule movement. 2. Idle, walk, run, shared phase. 3. Jump and land. 4. One-shot actions with event frames. 5. Additive layers. 6. Foot IK if the camera shows feet. 7. Falling and getting up. 8. Polish.

## Test harness
Fixed step and scripted input: start, stop, turn 180°, jump from three heights, get hit from four sides. Log state, phase, pelvis, feet, largest joint change and IK correction each frame. Fail on: planted foot slides > 2 cm, a joint changes > 25° per frame outside a hit, a foot sinks > 1 cm, IK > 15 cm, a state outlives its limit. Then look at a sheet of every third frame.

## What to take from studios

| Take | Leave |
|---|---|
| Naughty Dog: paired animations, additive layers | motion matching |
| Guerrilla: early-exit events, input history, warping vaults to the edge | large clip library |
| Rockstar's horses: continuous speed within a gait, lifelike delay | proprietary behaviour simulation |
| Overgrowth: few poses + simple code; the best fit for a small team and AI agents (the talk itself was not watched) | – |
| Gibbon: Beyond the Trees: centre of mass first, then skeleton | – |
| Embark's lesson: reference motion and a human eye are essential | training a learned model |
