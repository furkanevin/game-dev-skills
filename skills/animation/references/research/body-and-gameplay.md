# Body and gameplay animation: what an AI coding agent needs to build it

Researched 2026-12-28. Extends the `animation` skill (paired hits, Blender-to-three.js export, motion sources are **not** repeated here). Face, hands, acting, camera, cloth and tools are covered by a companion file.

**Detailed movement cards** (every movement, systems costs, take-or-skip per studio): [movement-cards.md](movement-cards.md)

**Labels**
- **[C]** read on the linked page (text extracted by script or browser; check wording before quoting).
- **[S]** seen only in a search summary; the original was not opened.
- **[A]** my assumption, arithmetic or starting value. No source states it. Tune on real frames.

Frames are at **30 fps** unless noted. Lengths assume a ~1.75 m adult; scale linearly with leg length for other bodies [A].

---

## Most useful rules

1. **Gameplay owns position, animation follows.** Move a capsule with code, then make the clip match it (play rate, stride, foot lock). Keep the visual within a clamp of the capsule: 15 cm / 30° [A]; the clamp technique is from [Holden](https://theorangeduck.com/page/code-vs-data-driven-displacement) [C].
2. **One shared phase for all gait clips.** Store `phase` 0..1 (0 = left heel strike) and set `action.time = phase * clip.duration` for every gait action. Never cross-fade walk and run on independent clocks.
3. **Play rate = actual speed / clip's own speed.** Keep it inside 0.8–1.2 [A]; outside that, blend to another clip.
4. **Never lerp with a fixed factor per frame.** Use `1 - exp(-ln2 * dt / halflife)` ([Spring-It-On](https://theorangeduck.com/page/spring-roll-call) [C]).
5. **Transitions: start the new clip at once and decay the difference** (inertialization), 0.1–0.3 s. Long cross-fades cause mush and foot slide.
6. **Stops and landings are driven by distance, not time** (distance matching): pick the clip frame from "metres left".
7. **Every state needs an exit window**, or controls feel dead ([Guerrilla](https://www.slideshare.net/guerrillagames/player-traversal-mechanics-in-the-vast-world-of-horizon-zero-dawn) [C]).
8. **Attacks are data:** anticipation / active / recovery frame numbers, hit volume on only during active frames, cancel windows.
9. **Additive layers for aim, recoil, breathing, flinch, lean.** Full clips only for actions that need the whole body.
10. **IK is last, small and weighted.** Order each frame: restore clip pose, mixer, additive/procedural, IK, springs.
11. **Network sends state, not bones.** Position, velocity, yaw, pitch, state id, start tick. Remote characters render ~100 ms in the past.
12. **Test with numbers for "not broken" and with frames for "looks right".** Neither replaces the other.

---

## 1. Locomotion

### Shared facts
| Fact | Value | Source |
|---|---|---|
| Walk stance / swing | ~60 % / 40 % of the cycle; two double-support periods | [Wikipedia: gait cycle](https://en.wikipedia.org/wiki/Bipedal_gait_cycle) [C] |
| Run | has a flight phase; duty factor (foot on ground / stride) < 0.5 | [PMC7805771](https://pmc.ncbi.nlm.nih.gov/articles/PMC7805771) [C, via Europe PMC] |
| Walk centre of mass, vertical | ~5 cm peak to peak, **two** cycles per stride; lowest in double support, highest at midstance | [OUHSC gait notes](https://ouhsc.edu/bserdac/dthompso/web/gait/knmatics/gait.htm) [C] |
| Walk centre of mass, sideways | ~6 cm total, one cycle per stride, toward the stance leg | same [C] |
| Pelvis in walk | rotates forward with the landing leg; drops toward the swing side | same [C] |
| Speed | step length × cadence (e.g. 1.5 m × 3 Hz = 4.5 m/s) | [Hanley, distance running](https://eprints.leedsbeckett.ac.uk/id/eprint/7491/6/TheBiomechanicsOfDistanceRunningAM-HANLEY.pdf) [C] |
| Walking speed | ~1.4 m/s average; brisk ~1.8 | [Wikipedia: Walking](https://en.wikipedia.org/wiki/Walking) [C] |
| Jog speed | 1.8–2.7 m/s (6.4–9.7 km/h) | [Wikipedia: Jogging](https://en.wikipedia.org/wiki/Jogging) [C] |
| Game mocap set, forward / side / back | walk 1.75 / 1.5 / 1.25 m/s; run ~4 / 3 / 2 m/s | [Holden](https://theorangeduck.com/page/code-vs-data-driven-displacement) [C] |
| Walk cadence | 100–115 steps/min | [S] |

### Gait table (starting values [A] unless a row above supports them)
| Gait | Speed m/s | Steps/min | Step m | Cycle frames (2 steps) | Duty per foot | Pelvis bob cm | Trunk lean | Arms |
|---|---|---|---|---|---|---|---|---|
| Walk | 1.4 | 110 | 0.75 | 33 | 0.60 | 4–5, high at passing | 2–5° | loose swing opposite the legs, elbow almost straight, lags the leg slightly |
| Jog | 2.5 | 160 | 0.95 | 22 | 0.40 | 6–9, low at mid-stance | 5–10° | elbows ~90°, compact |
| Run | 4.0 | 170 | 1.4 | 21 | 0.33 | 6–8 | 8–15° | elbows 70–100°, hands hip to chest |
| Sprint | 7.0 | 260 | 1.6 | 14 | 0.25 | 4–6 | 10–20° (more while accelerating) | large drive, hand to face height |
| Crouch walk | 0.8 | 90 | 0.55 | 40 | 0.65 | 2–3, pelvis 25–35 cm below standing | 25–40° | held, small swing |
| Crawl (hands+knees) | 0.5 | 80 | 0.35 | 45 | ≥0.7 | small | ~horizontal | diagonal pairs, offset |

The biggest structural difference: **walking is an inverted pendulum (body highest over the planted foot); running is a bounce (body lowest over the planted foot)**. Getting this backwards is the most common "why does it look wrong" [A, consistent with the walk/run sources above].

### Variations
- **Walk phases to key:** contact (heel strikes, legs widest), down (weight accepted, lowest), passing (swing leg under hip), up (push off) — then mirrored. Pose names from animation teaching [S].
- **Limp (antalgic):** stance on the painful leg is shorter than normal ([Wikipedia](https://en.wikipedia.org/wiki/Antalgic_gait) [C]). Start: duty 0.45 bad / 0.70 good, trunk dips toward the good side as it lands, quick hop onto the good leg, hand to the hurt area [A].
- **Drunk / dizzy:** wide base, staggering, side-to-side lurching, uncertain starts and stops, unequal steps (cerebellar ataxia description, a close proxy, [Wikipedia](https://en.wikipedia.org/wiki/Ataxia) [C]). Alcohol studies: shorter strides, slower, more foot rotation or step width ([S], [PMC9637089](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9637089/)). Build: noise on the capsule path (0.3–0.8 Hz), pelvis lags the path, step placed late to "catch" the lean, head last [A]. Random jitter per bone looks like a glitch, not drunkenness.
- **Carrying:** heavy load raises forward lean to bring the centre of mass back; findings on step length are mixed ([S], [military load carriage](https://pubmed.ncbi.nlm.nih.gov/20496244/)). For a game: speed ×0.7–0.85, lean opposite to the load (back for a box in front, forward for a backpack), arms stop swinging, hands IK to the object [A].
- **Strafe / backwards:** backwards and sideways are slower (table above [C]). Use real back and side clips; a forward clip rotated or played in reverse reads wrong. Simplest version: 4 directional clips blended by local velocity, hips turned up to ~45° toward travel with the spine counter-rotated (orientation warping, [Epic pose warping](https://dev.epicgames.com/documentation/en-us/unreal-engine/pose-warping-in-unreal-engine) [C]).
- **Start:** lean first, then the first step; 6–10 frames to reach speed for a walk, 10–20 for a run [A].
- **Stop:** last foot plants ahead, pelvis overshoots 3–6 cm and settles; 8–15 frames [A].
- **Turns:** head, then chest, then hips, then feet. In place, step the feet for turns over ~45–60°; do not spin on planted soles. A 180° while running is a plant-and-push clip, not a rotation [A].
- **Short moves:** Horizon added "shuffles" (tiny directional moves) and "steps" (small forward moves that switch the lead foot) so a tap of the stick did not play a long start and stop ([slides](https://www.slideshare.net/guerrillagames/player-traversal-mechanics-in-the-vast-world-of-horizon-zero-dawn) [C]).
- **Slopes:** lean into the hill about a third of the slope angle, shorten steps uphill, bend knees more downhill; rotate feet to the normal; lower pelvis so the lower foot reaches [A]. Horizon smooths slope from several probes and ignores high-frequency bumps [C]. Epic has a slope warping node [C].
- **Stairs:** one step per tread, cadence follows the stair, knee lifts higher going up, toe first going down. Move the capsule up a smooth ramp and place feet on treads with IK [A]. Stair cadence ~106–109 steps/min in one small older-adult study [S].

### Looks wrong → cause → check
| Symptom | Cause | Script check | Eye check |
|---|---|---|---|
| Skating | play rate ≠ speed | planted-toe world speed ≤ 5 cm/s in game; ≤ 2.5 in clip [A] | watch feet against floor tiles |
| Floating / moonwalk | no vertical bob, or walk/run bob inverted | pelvis height minimum falls in double support (walk) / mid-stance (run) | side view, pelvis trail |
| Robot march | both arms and legs on the same frame, perfectly mirrored | left/right curves not identical after half-cycle shift | front view |
| Same-side arm and leg | phase error | hand forward when opposite foot forward | side view |
| Foot swap on blend | clips not phase-aligned | each clip's left contact at phase 0 | scrub a 50 % walk/run blend |
| Snap on start/stop | hard switch | per-bone angle change < ~25°/frame [A] | 0.25× speed |
| Ice turning | yaw changes while feet locked, no steps | yaw rate while standing needs a turn clip | top view |

---

## 2. Air and traversal

### Jump, fall, land
- Physics: choose height `h` and time to apex `t`: `g = 2h/t²`, `v0 = 2h/t` ([GDQuest](https://www.gdquest.com/library/kinematic_jump_formulas) [S]; standard kinematics). Games often use stronger gravity going down than up (same [S]). Start: h 1.0–1.2 m, rise 0.35–0.45 s, fall 0.25–0.35 s [A].
- A real standing jump dips first (countermovement) ([Linthorne](https://bura.brunel.ac.uk/bitstream/2438/1392/3/Standing%2bVertical%2bJump%2b%28Linthorne%29.pdf) [S]). In games the input must answer immediately: 2–4 frames of squat at most, or none with the squat shown on the way up [A].
- States: takeoff → rise → apex (tuck, slow) → fall (legs reach down, arms out) → land. Blend rise/fall by vertical velocity, not by time.
- Land by fall speed (starting bands [A]): < 3 m/s tiny knee bend 4–6 frames; 3–7 m/s bend 8–12 frames, pelvis drops 15–25 cm; > 7 m/s deep crouch or roll. Feet touch first, pelvis reaches lowest 3–6 frames later, arms and head overshoot after.
- **Distance-match the landing:** pick the frame from height above ground; Epic documents exactly this for a landing clip ([distance matching](https://dev.epicgames.com/documentation/en-us/unreal-engine/distance-matching-in-unreal-engine) [C]).
- Forgiveness that is not animation but saves it: coyote time ~0.1 s, input buffer ~0.1 s [A].

### Roll, slide, vault, climb
- **Roll:** shoulder-to-opposite-hip diagonal, not a somersault on the spine; 18–24 frames, 2–3 m travel, exit straight into run [A]. Root motion or a fixed distance curve.
- **Slide:** enter only above run speed, pelvis near floor, one leg leading, friction decays speed; capsule height halves; hand touches ground. 0.5–0.9 s [A].
- **Vault / mantle:** Horizon's recipe [C] ([slides](https://www.slideshare.net/guerrillagames/player-traversal-mechanics-in-the-vast-world-of-horizon-zero-dawn)): check allowed → probes (async, one frame late) → raycasts for obstacle height and depth → score candidate clips by how close their contact point is to the real one → **warp** the root to hit the point. Warp only in marked time windows (best while feet are off the ground), support an arrival time before the clip ends, and change playback speed so added distance does not look like a speed burst. Motion warping in Gears 4 is the same idea (see `hits-export-sources.md`).
- Web minimum: 3 clips by obstacle height (step-up ≤ 0.5 m, vault 0.5–1.2 m, climb 1.2–2.2 m) [A], each with a `handContact` time and point; lerp root offset so the hand meets the edge at that time.
- **Ledge / wall climbing:** hang state with hands locked to points, root follows the average of hand points, shimmy as alternating hand moves; move one limb at a time (three points of contact) [A]. Breath of the Wild's climbing is reported as deliberately simple, with no special transition clips ([S], third-party video transcript).
- **Ladder:** snap to the ladder axis, root moves in rung steps, hands and feet are IK targets on rungs, opposite hand and foot move together; one rung per 10–15 frames [A].
- **Swim:** treading (upright, sculling), surface stroke, dive. Stroke rate and distance per stroke trade off; breaststroke is propel-then-glide ([S], [PubMed](https://pubmed.ncbi.nlm.nih.gov/522640)). Start: crawl cycle 1.2–1.6 s, breaststroke 1.5–2 s with a visible glide, body pitched toward velocity, slow water damping on all transitions [A].

Checks: hand-to-ledge error ≤ 3 cm on contact frames; no limb through geometry (raycast bones); root velocity has no step at warp start/end; capsule and mesh end at the same place (≤ 5 cm) [A].

---

## 3. Combat and reactions

### Attack timing
- Three phases: anticipation, attack, recovery; in Dark Souls 3 the hitbox is active only ~2–4 frames and the author splits poses further into five ([Game Developer breakdown](https://www.gamedeveloper.com/game-platforms/anatomy-of-an-enemy-attack-in-dark-souls-3) [C]; a fan analysis, not FromSoftware).
- God of War cancels: an attack can be cancelled before the first hit frame or after the last one ([S], [Combat Canceled](https://www.gamedeveloper.com/game-platforms/combat-canceled-i-god-of-war-i-action-game-design)). Hit-stop pops the victim into the hit pose and holds both briefly ([PlayStation Blog](https://blog.playstation.com/2022/10/04/game-developers-explain-what-makes-god-of-war-2018s-combat-tick/) [C]).
- TLOU2 lengthened tells and authors attacker/victim pairs with timeline tags.

| Move | Anticipation | Active | Recovery | Notes (all [A]) |
|---|---|---|---|---|
| Jab | 3–5 | 2 | 6–9 | straight line, rear hand guards |
| Cross / hook | 6–9 | 2–3 | 10–15 | rear foot pivots, hip first |
| Kick | 8–14 | 3 | 12–20 | support foot turns out, arms counterbalance |
| Light slash | 6–10 | 3–4 | 10–14 | blade leads by the edge, arc continues |
| Heavy swing | 15–25 | 3–5 | 20–30 | weight shift, one extra step |
| Enemy attack the player must read | ≥ 12–18 (0.4–0.6 s) | | punishable | pose readable as a silhouette |

Real speeds for reference: single boxing punch contact speed averaged 9.3 m/s, hooks faster than jab and cross, peak velocity order hip → shoulder → elbow → fist ([Piorkowski 2011](https://clok.uclan.ac.uk/3757/1/piorkowski-et-al-2011-punch-kinematics.pdf) [C]). Roundhouse execution measured from 0.26 s (sport karate) to about 1.0–1.5 s (other protocols; definitions differ) ([S], [PMC5571909](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5571909/)). Game punches are usually faster in anticipation than real ones and longer in recovery [A].

**Hit detection:** sweep the weapon between previous and current frame (capsule or several ray segments); point tests miss fast blades. The hitbox is data on the clip, not a guess from distance [A].

### Block, parry, dodge
- Block: upper-body layer over locomotion, 3–5 frames to raise; blocked hit = short additive recoil plus 3–6 cm push back.
- Parry: a window inside the raise (6–10 frames); attacker gets a distinct bounce clip.
- Dodge: 2–3 frames to commit, 1.0–2.5 m, invulnerable window as data, recovery 6–10 frames. Head and chest leave the line first. (All [A].)

### Guns
- **Aim:** additive poses up / centre / down (and left/right) blended by camera pitch/yaw, applied over locomotion; an "aim offset" is exactly an additive blend space ([Epic docs](https://dev.epicgames.com/documentation/unreal-engine/aim-offset-in-unreal-engine) [S]). Spread yaw/pitch across spine1–3 and neck.
- **Parenting:** gun on the right hand (or a gun bone), **left hand by two-bone IK to a grip socket**, IK weight keyed to 0 during reload and hand-off (forum reports of left-hand drift when aim is layered over reload [S]).
- **Recoil:** procedural spring on gun + wrist + shoulder, a pull back to neutral plus damping ([CryEngine procedural weapons](https://cryengine.com/docs/static/engines/cryengine-3/categories/1114113/pages/1605638) [S]). Start: kick 2–4 cm back, 3–8° up, peak within 1–2 frames, halflife 60–100 ms; shoulder follows 1 frame later [A].
- **Order:** aim first, then sway and recoil on top ([Kinemation docs](https://kinemation.gitbook.io/character-animation-system-docs/fps-addon/quickstart/procedural-animation-setup) [S]).
- **Reload:** authored clip, upper body only; the magazine is re-parented on event frames (out of gun → in hand → in gun). Gameplay ammo refills on the event, not at clip end [A].

### Throws
Weight back, lead-foot step, hip → trunk → arm order, release event on the frame of highest hand speed, projectile spawned from the hand's world position, arm follows through across the body [A].

### Hit reactions
- Choose by hit direction and body region; Naughty Dog kept a large library keyed on punch angle and location ([S], Game Informer). "Enemy Hit Reactions in The Last of Us" exists as a SIGGRAPH 2014 Dailies item by Michal Mach, with no abstract ([archive](https://history.siggraph.org/?p=144999) [C]).
- Cheapest good version [A]: additive flinch: rotate the hit bone and its parents (weights 1.0, 0.6, 0.3) along the impulse with an under-damped spring (halflife ~80 ms, ~3 Hz), head lags 1–2 frames. Add 4 full-body staggers (front, back, left, right) for heavy hits.
- Reaction on the contact frame or the next; too strong is forgiven more than too weak (rules R3–R4 in `hits-export-sources.md`).

### Knockdown, ragdoll, get-up, death
- Sequence: hit pose (1–3 frames of authored or procedural reaction) → ragdoll with inherited velocity plus impulse on the hit bone → rest → get-up.
- Get-up: when nearly still, decide face up or face down (chest normal), move the capsule under the pelvis, yaw to the spine direction, snapshot bone transforms, blend from snapshot to frame 0 of the matching get-up over 0.3–0.5 s, then play. Pose snapshot and two get-up clips are the common method ([Epic pose snapshot](https://dev.epicgames.com/documentation/unreal-engine/animation-pose-snapshot-in-unreal-engine) [S], Unity forum reports [S]).
- Typical failures from the same threads [S]: flash of T-pose (nothing playing underneath when ragdoll ends), spinning (physics still on during the blend), capsule left where the character stood.
- **Rapier/three.js:** ~10–15 bodies (pelvis, chest, head, 2×upper/lower arm, 2×thigh/shin) with joint limits, disable self-collision between neighbours, copy body transforms to bones each frame, convert world → parent-local [A]. Death in a party game can be a pure ragdoll; sleep it after 2–3 s.

Checks: hit only registers in active frames (log); max bone angular speed in ragdoll (> 30 rad/s means joint explosion [A]); no knee or elbow bending backwards; after get-up, capsule-to-pelvis ≤ 10 cm.

---

## 4. Interaction

**Pattern for all of them** [A]: (1) walk or warp to an approach spot and facing stored on the object, (2) play the clip, (3) on an event frame attach/detach the object, (4) IK only near contact, (5) always allow cancel before the attach frame. Store on each prop: `approach`, `handGrip` transform, `attachFrame`, `releaseFrame`. Unreal's contextual animation (roles, shared scene, warping) is the same idea (`hits-export-sources.md`).

| Action | Numbers | What sells it | Common failure |
|---|---|---|---|
| Sit down | 30–45 frames [A] | trunk leans forward, pelvis goes **back** and down, hand checks seat, settle | vertical drop like a lift |
| Stand up | 30–60 frames [A]; measured tasks 1–6 s, four phases: flexion momentum, transfer, extension, stabilise ([S], [PMC5948784](https://pmc.ncbi.nlm.nih.gov/articles/PMC5948784)) | nose over toes before pelvis leaves seat; hands push | pelvis rises while trunk stays upright |
| Reach / grab | reach ~1.2 s in a drinking study, peak hand speed ~34 % into the reach ([S], [drinking task](https://link.springer.com/article/10.1186/1743-0003-3-18)); in game 10–18 frames [A] | eyes first, fingers open then close, asymmetric speed curve (fast early, slow arrive) | linear IK move; hand closes on air |
| Pick up from floor | 30–45 frames [A] | knees and hips bend, object lifts after fingers close, weight delays the lift | only the back bends |
| Drink | real: reach 1.2, to mouth 1.15, drink 1.7, back 1.8, return 1.0 s (same [S]); game 1.5–2.5 s total [A] | head tips to meet cup, elbow rises, cup angle grows | cup through face; liquid level/pose mismatch |
| Door | handle reach, turn, push; 24–40 frames [A] | hand stays on handle while door swings (IK), body steps through the arc | door opens before the touch |
| Push / pull | loop, 0.5–1 m/s [A] | whole body lean 20–35°, arms nearly straight, feet drive behind | upright walk with hands stuck on box |
| Carry | see locomotion | object parented to chest, hands IK to it | object follows one hand and clips |
| Hand over | both reach to one mid point; 4–8 frames of both holding [A] | giver releases after receiver closes | object teleports |
| Phone / machine | upper-body layer + thumb/finger loop | head pitched to screen, occasional glance up | frozen pose |

Checks: object-to-hand offset constant after attach (≤ 5 mm drift), no visible jump on attach frame (object position change ≤ 2 cm), hand within 2 cm of grip at the attach frame [A].

---

## 5. Non-humans

### Quadrupeds
- Horse walk: four beats, LH → LF → RH → RF, 2 or 3 feet down, average ~7 km/h, head nods; natural gaits in speed order walk, trot, canter, gallop ([Wikipedia: horse gait](https://en.wikipedia.org/wiki/Horse_gait) [C]).
- Trot: diagonal pairs; pace: same-side pairs; bound: front pair and hind pair together; gallop 4 separate contacts with a suspension phase, spine flexes and extends to lengthen stride ([PMC7805771](https://pmc.ncbi.nlm.nih.gov/articles/PMC7805771) [C]).

Phase offsets as fraction of the cycle (LH, LF, RH, RF) [A, built from the footfall orders above]:

| Gait | LH | LF | RH | RF | Duty | Spine |
|---|---|---|---|---|---|---|
| Walk | 0.0 | 0.25 | 0.5 | 0.75 | 0.65 | still, head nods |
| Trot | 0.0 | 0.5 | 0.5 | 0.0 | 0.45 | still, body bounces twice |
| Pace | 0.0 | 0.0 | 0.5 | 0.5 | 0.45 | side roll |
| Canter | 0.3 | 0.6 | 0.0 | 0.3 | 0.4 | rocks |
| Gallop (transverse) | 0.0 | 0.5 | 0.15 | 0.65 | 0.25 | bends and extends |
| Bound | 0.0 | 0.5 | 0.0 | 0.5 | 0.35 | large bend |

A procedural quadruped = these offsets + a foot path (flat on ground while planted, arc while lifted) + two-bone IK + body height/pitch from the average of the feet. Note the hind "knee" bends the other way (it is the hock). Checks: at walk always ≥ 2 feet down; planted feet do not move.

### Rockstar horses (what made them alive)
Speed is continuous inside each gait (min / ideal / max), lateral moves and leaning into turns matter, deliberate input lag makes it feel like an animal, rider motion is blended from the horse's ([PC Gamer](https://www.pcgamer.com/the-mind-boggling-work-that-went-into-red-dead-2s-incredibly-lifelike-horses), [Game Developer](https://gamedeveloper.com/design/rockstar-s-quest-for-the-ultimate-video-game-horse) [C]; rider detail [S]).

### Insects, spiders, many legs
Alternating tripod for six legs (front-left, middle-right, hind-left, then the others); at slow speed a wave from back to front; spiders alternate two groups of four [A, general biology; not verified on a page]. Procedural rule that works: a foot stays put until its rest position is > threshold away, then steps in 3–6 frames, never while a neighbour is stepping.

### Birds
Larger birds flap slower; beat frequency falls with mass (exponent about −0.27 to −0.3 across species) ([S], [Tethys](https://tethys.pnnl.gov/publications/scaling-wingbeat-frequency-body-mass-bats-limits-maximum-bat-size)). Downstroke: wing spread; upstroke: often folded. Start [A]: small bird 8–15 Hz (at 60 fps even 10 Hz is 6 frames; above that use a blur mesh), pigeon 4–8 Hz, big raptor 2–3 Hz with long glides. Body goes up on the downstroke; bank into turns; walking birds hold the head still then jump it forward.

### Fish
Body wave travels head → tail and grows; styles differ by how much of the body waves: eel (whole body), sub-carangiform, carangiform (near tail), thunniform (tail fin) ([Wikipedia](https://en.wikipedia.org/wiki/Fish_locomotion) [C]). Build as bone chain `angle_i = A_i * sin(w*t - k*i)`, frequency rising with speed, turning adds a constant curve. Can be a vertex shader for schools [A].

### Monsters
Pick the nearest real animal and keep its weight rule; add one odd trait. Bigger = slower cycle: scale time roughly by √(size ratio) [A, dynamic similarity; not sourced here]. Embark's robots: physics + learned locomotion still needed an animator's reference gait to feel right (`hits-export-sources.md`).

### Robots
Stiff easing with short settle, joints rotate on single axes, small overshoot-and-lock (halflife 30–50 ms), no breathing; one asymmetry (a lagging servo) gives character [A].

### Vehicles and riding (overview)
Vehicle: body on a spring (pitch on brake/throttle, roll in corners), wheels spin by distance / radius and follow suspension rays, driver is an additive lean plus hand IK to the wheel. Riding: rider root on a saddle socket, rider phase copied from mount phase with 1–3 frames lag, legs IK to stirrups, mount/dismount are paired clips [A].

---

## 6. Systems that connect motion

| System | Worth it in a small game when | Simplest version that works | three.js mapping |
|---|---|---|---|
| State machine | always | `state`, `enter()`, `update()`, transition table with `minTime`, `fade`, `canInterrupt` | plain TS; one `AnimationMixer` per character |
| 1D/2D blend space | speed or direction varies | weights by interpolating neighbouring clips | `setEffectiveWeight`, keep total = 1 |
| Phase sync (sync groups) | any gait blend | one phase variable; advance by blended cycle duration | set `action.time = phase*duration`, `timeScale = 0` or drive by `mixer.update(0)` |
| Root motion | attacks, vaults, get-ups, emotes | read root/pelvis XZ delta per frame, apply to capsule, zero it on the mesh | strip root position track into a curve at load |
| In-place + code movement | locomotion, network games | capsule speed from spring; clip rate matched | default |
| Distance matching | stops, landings, approach to object | precompute `distanceRemaining[frame]`, binary search | set `action.time` yourself |
| Stride warping | speeds between clips | scale foot offsets along travel direction, IK | after mixer, two-bone IK |
| Orientation warping | few direction clips | yaw hips toward velocity, counter-yaw spine | after mixer |
| Inertialization | many transitions, quick input | store pose offset + velocity at switch, decay with a spring | custom pass after mixer |
| Additive layers | aim, breathing, flinch, lean, recoil | one reference frame subtracted | `AnimationUtils.makeClipAdditive`, `AdditiveAnimationBlendMode` |
| Masks (upper body) | shoot while running | split the clip's tracks by bone name into two clips | filter `clip.tracks` |
| Foot IK | uneven ground, stairs, close camera | ray per foot, pelvis down by the lowest, two-bone IK, rotate to normal | own two-bone solver (analytic); `CCDIKSolver` for chains |
| Look-at | almost always, cheap | yaw/pitch split over chest, neck, head, eyes; limits and spring | after mixer |
| Springs / jiggle | hair, tails, antennae, bags | damped spring per bone on a virtual tip | custom; keep dt-independent |
| Procedural gait | creatures with many legs | step planner + IK | custom |
| Active ragdoll | the comedy *is* physics | joint motors (PD) chasing animation pose, weak on arms | Rapier joints with motors |
| Motion matching | large mocap set with many transitions | **not worth it** here | — |

### Facts behind the table
- **Sync groups:** the highest-weight clip leads and the others stretch to it; clips must start on the same foot ([Epic](https://dev.epicgames.com/documentation/en-us/unreal-engine/animation-sync-groups-in-unreal-engine) [C]).
- **three.js r187** [C] ([AnimationAction.js](https://raw.githubusercontent.com/mrdoob/three.js/r187/src/animation/AnimationAction.js)): `syncWith` only copies `time` and `timeScale` in seconds, so it is **not** phase sync for clips of different length. `crossFadeFrom(a, d, true)` does warp both time scales by the duration ratio. `CCDIKSolver` is in [addons](https://raw.githubusercontent.com/mrdoob/three.js/r187/examples/jsm/animation/CCDIKSolver.js), takes a SkinnedMesh and per-link rotation limits. Mixer pitfalls with IK are in (`../export.md`).
- **Exact damper** ([Holden](https://theorangeduck.com/page/spring-roll-call) [C]): `x = lerp(x, goal, 1 - exp(-ln2*dt/(halflife+1e-5)))`. Critically damped springs and inertialization are in the same article.
- **Inertialization** needs source and destination velocity at the switch; **dead blending** instead extrapolates the old pose (decaying its velocity) and cross-fades to the new one, needing only the current pose and velocity ([dead blending](https://theorangeduck.com/page/dead-blending) [C]). Dead blending is the easier one to add on top of `AnimationMixer` [A].

```ts
// per joint quaternion, after mixer.update; offset = rotation vector, vel in rad/s
const y = 2 * Math.LN2 / halflife;           // critically damped
const j1 = vel + off * y, e = Math.exp(-y * dt);
off = e * (off + j1 * dt);
vel = e * (vel - j1 * y * dt);
// final = fromRotationVector(off) * animated
```
(Form of the decay spring as in Holden's code [C]; verify constants against the article before relying on them.)

- **Foot locking** ([Holden](https://theorangeduck.com/page/code-vs-data-driven-displacement) [C]): on contact, inertialize the toe toward the frozen world point; release when contact ends **or** the animation drifts beyond an unlock radius; solve with IK. Same article: keep a smoothed adjustment from character to capsule, limit it to a ratio of current speed (so a standing character does not slide), then hard clamp distance and angle. Starting values [A]: unlock radius 20 cm, blend halflife 0.1 s.
- **Contacts for locking** can be auto-labelled: toe speed < 15 cm/s and height < 5 cm above ground [A].
- **Frame order** [A]: input → movement → state → mixer → inertialize → additive (aim, lean, breathe, flinch) → warping → foot/hand IK → look-at → springs → render.

### Multiplayer
- Source engine: client interpolates entities 100 ms in the past by default so one lost snapshot is survivable; on longer loss it extrapolates linearly for at most 0.25 s; default update rate 20/s; server lag compensation accounts for the delay ([Valve wiki](https://developer.valvesoftware.com/wiki/Source_Multiplayer_Networking) [C]).
- Snapshot interpolation: hold a buffer; Hermite (position + velocity) lets 10 packets/s look smooth; extrapolation fails for colliding physics ([Gaffer](https://gafferongames.com/post/snapshot_interpolation/) [C]).
- Send: position, velocity, yaw, aim pitch, locomotion state, and **events** `{action, variant, startTick, seed, target}`. Never bones. Remote side starts an action clip at `time = now - startTick` (skip at most ~150 ms of anticipation, else blend in faster) [A].
- Own character: play anticipation immediately on input, let the server confirm the outcome. Hiding latency inside anticipation, camera and animation is described for THE FINALS (`hits-export-sources.md`).
- Ragdolls: simulate locally, sync only the pelvis (≈10 Hz) and the final rest spot; gameplay must not depend on limb positions. Paired moves: the server picks both anchor transforms; clients warp to them [A].
- WebSocket is TCP, so a lost packet stalls the stream; use a slightly larger buffer (100–150 ms) [A].

### Crowds and level of detail (phone)
- In three.js, the CPU cost of many skinned characters is largely mixer and matrix updates ([forum profiling](https://discourse.threejs.org/t/optimization-of-large-amounts-100-1000-of-skinned-meshes-cpu-bottlenecks/58196) [S]); stock instancing does not cover `SkinnedMesh`; vertex animation textures are the usual route for large crowds [S].
- Tiers [A]: near (< 8 m, ≤ 8 characters) full + IK + springs; mid: mixer at 30 Hz, no IK; far: 10–15 Hz staggered, fewer bones; > ~30 identical: vertex animation texture. Off screen: advance time only. Accumulate `dt` so throttled mixers keep correct speed. Randomise phase so crowds do not march together.

---

## 7. What studios published

| Who | What to take | Source |
|---|---|---|
| Guerrilla, Horizon Zero Dawn (GDC 2017) | 2 gameplay programmers, 3 animators; 30 Hz updates; animation events with time/duration/id drive early exits; 3 frames (0.1 s) of input history to detect stop vs 180; turn speed is a curve of linear speed; "animation decides when, code decides where" for feet (ray from knee height, two-bone IK, pelvis adjust, foot-rest events); vault scoring and warping (section 2). Metrics: 1.5 m jump, 50° max slope, 6 m/s | [slides](https://www.slideshare.net/guerrillagames/player-traversal-mechanics-in-the-vast-world-of-horizon-zero-dawn) [C] |
| Ubisoft, For Honor (GDC 2016) | Motion matching searches all data each frame for the best next pose; heavy in data and CPU; needed repeated capture sessions | [GDC Vault listing](https://www.gdcvault.com/play/1022985/Motion-Matching-and-The-Road), Japanese press [S] |
| Naughty Dog | Uncharted 4 layered physics on gameplay animation while keeping art control (Michal Mach, GDC 2017, video not watched); TLOU2 moved to motion matching | [80.lv](https://80.lv/articles/gdc-physics-animation-in-uncharted) [C], [GDC Vault](https://gdcvault.com/play/1024087/Physics-Animation-in-Uncharted-4) [S] |
| Rockstar, RDR2 horses (GDC 2021) | continuous speed range per gait, terrain awareness, personality layer (section 5) | [C] links above |
| Wolfire, Overgrowth / Receiver (GDC 2014, David Rosen) | very few key poses + simple procedural code; talk is free on video | [Game Anim summary](https://www.gameanim.com/2018/03/04/indie-approach-procedural-animation/) [C]; technique details **not verified** |
| Gibbon: Beyond the Trees (small team, procedural) | model the centre of mass first, map it to a 5-point rig, then 14 points, then the skeleton; lower layers constrain higher ones. Picking the next handhold: arm perpendicular to velocity; trajectories found by random search plus scoring | [deep dive](https://www.gamedeveloper.com/programming/deep-dive-physics-based-animation-in-i-gibbon-beyond-the-trees-i-) [C] |
| Gang Beasts | many prototypes mixing the Overgrowth talk's ideas with IK and PID controllers on a fully physical ragdoll | developer's itch.io comment [S] |
| Rain World | characters are physics "chunks" (slugcat: two spheres at fixed distance) with procedural limbs drawn over | [Unity article](https://unity.com/blog/exploring-procedural-design-rain-world) [S]; GDC 2016 talk not watched |
| Valve Source | 9-way movement blend on `move_x`/`move_y`; additive "delta" sequences; per-bone weight lists | [Blend sequence](https://developer.valvesoftware.com/wiki/Blend_sequence), [$animation](https://developer.valvesoftware.com/wiki/$animation) [S] |
| Epic (docs) | distance matching, stride/orientation/slope warping, sync groups | [C] links above |

**Common thread** [A]: the good small-budget work separates a simple, predictable movement model from a dressing layer (poses, springs, IK) that never overrules it.

### A build order for a new small game [A]
1. Capsule movement with springs; debug draw. 2. Idle/walk/run blend with shared phase. 3. Jump/fall/land. 4. One-shot actions with event data (attach, hit, cancel). 5. Additive layers: lean, aim, breathe, flinch. 6. Foot IK only if the camera shows feet on uneven ground. 7. Ragdoll + get-up. 8. Polish: inertialization, warping, springs.

### A test harness an agent can write once [A]
Fixed timestep, scripted input (start, stop, 180, jump from 3 heights, hit from 4 sides), log per frame: state, phase, pelvis and toe world positions, max joint angle change, IK correction size. Fail on: planted-toe slide > 2 cm, joint pop > 25°/frame outside hit frames, foot below ground > 1 cm, IK correction > 15 cm, state stuck > its max time. Then render a contact sheet (side and game camera) every 3rd frame and look at it.

---

## Not verified
- No gait table from a primary biomechanics paper was opened; NCBI pages showed a bot check, which I did not try to get past. Gait table numbers for jog, run, sprint, crouch and crawl are starting values.
- Pelvic rotation/drop angles in degrees; trunk lean angles.
- Insect and spider gaits; bird wingbeat values by species; monster time scaling.
- All combat, interaction and landing frame numbers marked [A]; no FromSoftware or Nintendo official animation source was found.
- Content of video-only talks: Rosen (GDC 2014), Mach (GDC 2017, 2021), Clavet (GDC 2016), Rain World (GDC 2016), Santa Monica (GDC 2019), Spider-Man 2 traversal (GDC 2024). Nintendo Tears of the Kingdom: only physics coverage found, nothing on character animation.
- Human Fall Flat: no technical write-up found.
- Sword-cut timing, ladder gait, grip aperture during reach.
- No good web/three.js postmortem on full character animation was found.
- None of this was run or tested in any project.
