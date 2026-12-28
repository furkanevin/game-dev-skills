# Body and gameplay animation, part 2: movement cards

Companion to `body-and-gameplay.md` (rules, sources, systems overview). Written 2026-12-28.

## How to read

- **Every number in a card is my own starting value [A]** unless tagged **[C]** (read on the page) or **[S]** (search summary only). "Not found" means I looked and have no reliable figure.
- Frames at **30 fps**. Adult ~1.75 m. Multiply lengths by leg-length ratio, times by √ratio for much bigger or smaller bodies.
- Card fields: **T** phases and frames · **C** contacts · **W** weight · **P** power order · **H** head/eyes · **A** hands/arms · **IO** entry/exit · **V** variants · **E** three common errors → cause · **K** checks (script / eye) · **M** cheapest good version.

## 0. Universal modifiers and checks

Apply these on top of any card instead of authoring new clips.

| State | Time | Range of motion | Posture | Extra |
|---|---|---|---|---|
| Tired | ×1.15–1.3 | ×0.85 | head down, chest sunk 5–10° | heavier breathing 25–35/min, hands to knees at rest |
| Hurt (torso) | ×1.2 | twist ×0.5 | bent toward wound | hand holds it, breath catches |
| Drunk | ×1.1–1.4, irregular | overshoot ×1.2 | pelvis late, head last | corrective steps, slow blink |
| Heavy load | ×1.2–1.5 | ×0.7 | lean against the load | longer anticipation, settle after |
| Happy / angry | ×0.8–0.85 | ×1.15 | chest up / forward | anger and joy ≈20 % faster walk, sadness ≈10 % slower with shorter steps [S] ([MDPI](https://www.mdpi.com/1424-8220/25/19/6222)) |
| Old | ×1.2–1.3 | ×0.75 | forward trunk | wider base, longer double support |
| Child / small | ×0.7–0.8 | ×1.1 | upright, big head motion | more bounce, faster cadence |
| Big / heavy body | ×1.15–1.3 | arms held out | wider stance | more pelvis drop, longer settle |

Universal script checks: joint angle change ≤ 25°/frame except strikes and hits; no knee/elbow hyperextension beyond 5°; feet ≥ −1 cm below ground; planted contact slide ≤ 2 cm in game; root velocity has no step > 1 m/s between frames. Universal eye check: side view + game camera, normal speed three times, then 0.25×.

---

## 1. Locomotion

**Walk anatomy** (applies to the next cards)
- Foot: heel → whole foot → ball → toe. Foot points up ~15–25° at heel strike, down ~15° at toe-off; toe-out 5–7°; step width 8–10 cm (no reliable figure found for either).
- Knee: ~5° at strike, ~15–20° in loading, near straight mid-stance, ~60° peak in swing ([S], normal-value tables).
- Pelvis: rises ~5 cm twice a stride, shifts ~3 cm each side toward the stance foot (6 cm total [C]), drops toward the swing side ~5°, rotates with the leading leg ±4–5°. Shoulders rotate **opposite** the pelvis.
- Walk turns into run near **2.0 m/s** (Froude v²/(g·leg) ≈ 0.5) [C] ([Wikipedia](https://en.wikipedia.org/wiki/Transition_from_walking_to_running), [Froude](https://en.wikipedia.org/wiki/Froude_number)). Use ±0.2 m/s hysteresis.
- Speed → step: up to walk speed, raise step length and cadence together; a sturdy rule is `stepLength ≈ 0.4–0.45·height·sqrt(speed/1.4)`, `cadence = 60·speed/stepLength`.

### Walk
- **T** 33f per stride: contact 0, down 4, passing 8, up 12, mirrored from 16. No flight.
- **C** heel 0, flat 3–4, heel off ~10, toe off ~20 (double support 0–3 and 16–19).
- **W** over the stance foot at passing; transfers during double support.
- **P** stance ankle and hip push → pelvis → spine counter-rotation → shoulder → arm trails 2–3f.
- **H** eyes ahead and 2–5 m down the path; head is the steadiest part (damp pelvis bob by ~50 %). **A** relaxed, ~20° forward, ~10° back, fingers slightly curled.
- **IO** start/stop cards below. **V** section 0.
- **E** skating → play rate ≠ speed; bouncy/floaty → bob inverted or too big; stiff doll → no pelvis-shoulder opposition.
- **K** toe world speed while planted; pelvis low at double support / film front view: hip sway and drop visible?
- **M** one mocap/library loop + play-rate matching + lean from acceleration.

### Jog
- **T** 22f; contact 0, mid-stance 4 (lowest), toe off 8, flight 8–11 (~0.1 s), mirrored.
- **C** midfoot or heel, never both feet. **W** drops 6–9 cm into the stance leg, springs out.
- **P** ankle–knee–hip extend together; arms drive from shoulder. **H** level, eyes forward. **A** elbows ~90°, swing from hip to lower chest, slightly across.
- **IO** from walk by phase-matched blend over 0.25 s. **V** tired: shorter flight, arms low, head bobbing.
- **E** looks like fast walk → no flight frames; pelvis highest at mid-stance → walk bob reused; arms mirrored robotically → no offset.
- **K** at least 2f per step with no foot contact; pelvis minimum inside stance / side view.
- **M** one loop, shared phase with walk.

### Run and sprint
- **T** run 21f, sprint 13–15f. Flight longer than in jog; stance 6–7f (run), 3–4f (sprint).
- **C** run: midfoot; sprint: forefoot, heel usually never touches [C] ([gait](https://en.wikipedia.org/wiki/Gait_(human))).
- **W** ahead of the foot while accelerating (lean up to 30–45° in the first steps), near upright-forward at top speed. **P** hip extension leads; swing knee drives forward; arms counter.
- **H** eyes far ahead, chin level. **A** elbows 80–100°, hands hip to face.
- **IO** accelerate over 0.8–1.5 s; decelerate needs 2–4 braking steps with the trunk leaning back. **V** carrying: no arm swing, shorter stride. Fleeing: glance back with head+chest, feet keep course.
- **E** running upright like jogging → no acceleration lean; feet reach far ahead (braking look) → stride from longer cycle instead of more flight; stops instantly → no braking steps.
- **K** foot lands ≤ 20 cm ahead of pelvis at speed; lean correlates with acceleration.
- **M** run loop + additive lean = `atan(accel/9.8)·0.7`.

### Idle and weight shift (added: the most seen animation)
- **T** breathing 2.5–4 s loop; weight shift every 4–10 s over 20–30f; glance every 2–6 s.
- **C** both feet stay; heel may lift on the unloaded side. **W** 60/40 or 70/30, not 50/50. **P** pelvis first, spine compensates, head stays.
- **H** eyes move before head. **A** hang with small sway, or occupy them (pocket, hip, prop).
- **E** frozen statue → no breath; loop pops or is recognisable → short single loop; all characters in unison → same phase.
- **K** no 6f span with all joints < 0.2°/frame; random phase offset per character.
- **M** breathing additive + 2–3 random fidget clips.

### Start (first step)
- **T** walk 8–12f, run 6–10f to first push. Sequence: look → weight shifts onto the soon-to-be **swing** side briefly → onto stance leg → lean → foot lifts.
- **C** one foot stays locked until the other has landed. **W** pelvis leads past the foot. **P** ankle release/lean → hip → leg.
- **E** feet slide at launch; body moves before any lift; same foot regardless of stance.
- **K** pelvis moves in travel direction no earlier than weight shift; locked foot fixed. **M** speed spring + walk loop started at phase whose swing foot is the trailing one; lock stance foot for 6f. Horizon adds tiny "steps/shuffles" for taps [C].

### Stop (last step)
- **T** 10–18f: final plant ahead, pelvis overshoots 3–6 cm, trailing foot closes, settle 6–10f.
- **W** braking goes back over the front foot. **A** arms swing through and damp. **H** already looking at what you stopped for.
- **E** instant freeze; slide to a halt; feet end crossed. **K** both feet locked at end, foot separation 10–35 cm. **M** distance-matched stop clip, or cross-fade to idle with foot locks and a pelvis spring.

### Turns while moving (45 / 90 / 180)
- Order: **eyes → head → chest → pelvis → feet**; head leads the trunk by ~0.2–0.6 s [S] ([study](https://link.springer.com/article/10.1007/s00221-008-1525-3)).
- **45°**: no special clip; lean into the turn `atan(v·yawRate/9.8)`, curve over 2 steps.
- **90°**: 1–2 steps (12–18f), plant the outside foot and push off it (or pivot on the inside ball).
- **180°**: walk 20–30f (pivot on balls in 2 steps); run 18–24f: brake, plant ahead with foot turned, pelvis drops, push back out. Arms swing wide to help rotate.
- **E** capsule rotates while clip runs straight (ice skating) → no turn clip or lean; head locked to body; planted foot spins.
- **K** planted-foot yaw change < 10°; head yaw ahead of pelvis yaw. **M** lean + head look-ahead; one 180 clip each side.

### Turn in place
- **T** under 45°: head and chest only. 45–100°: 2 steps, 16–22f. More: 3 steps.
- **W** shift to the pivot foot first. **E** soles spin; whole body rotates as one block; feet end in the wrong stance. **K** foot yaw fixed while planted. **M** when `|aim−body|>60°`, play a turn step and ease the root over its duration.

### Strafe and backwards
- **T** same as walk; speeds side 1.5, back 1.25 m/s [C] ([Holden](https://theorangeduck.com/page/code-vs-data-driven-displacement)).
- **C** backwards lands **toe first**; side step: feet do not cross at low speed. **W** slightly back / toward lead foot. **H** stays on target. **A** smaller swing.
- **E** forward clip reversed (heel-first backwards); hips twisted 90°; foot interpenetration in side blend. **K** ankle distance never < 8 cm. **M** 4 loops + hip-toward-velocity up to 45°.

### Sneak / tiptoe (added)
- **T** 40–60f, pause mid-swing. **C** ball first, heel lowered gently. **W** stays on the rear leg until the front is placed. **P** slow, hip-controlled. **H** scans, leads. **A** out for balance, fingers spread.
- **E** just slow walk; bob too big; arms idle. **K** pelvis bob ≤ 2 cm. **M** crouch loop at 0.6 rate + head look.

### Crouch walk
- **T** 40f, duty 0.65. **C** flat foot. **W** between feet, pelvis −30 cm. **P** knees/hips, little pelvis bob. **H** up and forward (neck extends). **A** ready or touching ground.
- **IO** 8–12f down, 6–10f up; capsule height changes with it, check headroom before standing.
- **E** bent back only → knees not used; feet slide from reusing walk speed; head through low geometry. **M** one loop + enter/exit cross-fade.

### Crawl (hands and knees) and prone crawl
- **T** 45f, diagonal pairs (hand with opposite knee) slightly offset; adults on hands and feet show both diagonal and lateral styles [S] ([MacLellan](https://art.torvergata.it/retrieve/e291c0d4-b327-cddb-e053-3a05fe0aa144/MacLellan_Features%20of%20hand_2011.pdf)).
- **C** palms flat, knees drag-lift; prone: forearms and inner knee. **W** ≥3 supports most of the time. **H** low, looking ahead. **IO** down via one knee, 20–30f.
- **E** hands slide; same-side pairs (waddle); wrists bent wrong. **K** plant locks on all four. **M** loop + 4-point IK.

### Limp
- **T** stance on bad leg shortened [C]; e.g. 12f bad vs 20f good. **C** bad foot touches flat or on the toe. **W** trunk and pelvis dip onto the good leg; quick hop off the bad one. **H** drops on the bad step. **A** hand to the hurt place or out for balance. **V** ankle: toe walk; knee: stiff leg swung in an arc; hip: trunk sways over it.
- **E** symmetric timing; random twitch; limp side changes. **K** left/right stance ratio < 0.8. **M** time-warp the walk asymmetrically + additive spine dip per bad step.

### Drunk
- **T** irregular: vary step 25–50f. **C** flat, late placement, sometimes crossing. **W** drifts until a catch step. **P** pelvis late after feet; chest late after pelvis. **H** lolls, over-corrects. **A** wide, delayed.
- Ataxia descriptions: wide base, lurching, uncertain starts/stops, unequal steps [C] ([Wikipedia](https://en.wikipedia.org/wiki/Ataxia)).
- **E** shaking noise (looks glitchy); path random but steps perfectly regular; never needs support. **K** noise below 1 Hz. **M** walk + low-frequency capsule wander + pelvis/chest springs (underdamped).

### Carrying heavy
- **T** 36–44f; longer double support. **C** flat, firm. **W** lean opposite to load; load below chest is easier. **P** legs do the work, arms locked. **H** peeks around a tall load. **A** straight under heavy things, bent under light.
- **IO** pick-up/put-down cards. Military study: added load raised step length and cadence and forward lean (backpack) [S]; other studies disagree.
- **E** walks at normal pace; arms float independent of object; no lean. **K** object transform fixed to chest, hands on grips. **M** speed ×0.75 + additive lean + hand IK.

### Stairs up / down
- **T** one tread per step, 16–20f each. **C** up: whole foot or ball, push through the front leg; down: **toe first**, rear knee lowers you. **W** up: forward over the front foot; down: back. **H** eyes 2–3 treads ahead. **A** rail hand optional; arms slightly out going down.
- **E** feet float/sink between treads; body moves as a ramp with no knee lift; same timing up and down. **K** sole-to-tread gap ≤ 1 cm on plant frames. **M** ramp collider + foot IK to tread centres + pelvis spring.

### Slope
- Uphill: trunk forward ~⅓ of slope, shorter steps, toe-off stronger. Downhill: knees more bent, heel braking, arms out, small quick steps over ~20°. **E** feet not rotated to surface; lean the wrong way; speed unchanged. **K** foot normal within 5°. **M** additive lean from slope + foot IK.

### Narrow gap (squeeze through)
- **T** approach slows 0.3 s before; turn shoulders, side-step through. **C** side steps; a hand may touch the wall. **W** kept inside the gap line. **H** looks down the gap, then exit. **A** raised or leading hand.
- A shoulder-turn threshold ratio (aperture / shoulder width ≈ 1.3) comes from the perception literature I know, **not verified here**.
- **E** walks through walls; turns instantly; arms clip. **K** shoulder/arm ray distance ≥ 0. **M** additive spine yaw up to 80° by gap width.

### Bumping into someone
- **T** contact 0; both absorb 4–8f (torso turns around the contact point), a catch step if relative speed > 1 m/s, recover + glance 15–30f.
- **W** lighter body moves more (scale by mass ratio). **P** contact point → spine → head late. **H** looks at the other after 6–10f. **A** hand rises to guard.
- **E** capsules just slide past; only one reacts; same reaction from every side. **K** both get impulses, opposite directions. **M** additive flinch from the contact direction + capsule push.

### Terrain
| Ground | Change | Tell | Error to avoid |
|---|---|---|---|
| Ice | shorter stride, slower, flatter foot, wider base [S] ([slip studies](https://pmc.ncbi.nlm.nih.gov/articles/PMC4917907)) | arms out, occasional slip-and-catch | normal walk with lower friction |
| Snow | higher knee lift (by depth), slower, forward lean | foot exits upward | feet dragging through surface |
| Mud | stick on lift: toe-off delayed 3–4f, jerk free | pelvis dips, arms compensate | no resistance |
| Water knee-deep | speed ×0.5, big knee lift or wading push | smooth slow arcs | snappy motion |
| Water waist-deep | arms raised, trunk drives | upper body rotates to push | legs visible cycle unchanged |

Snow, mud and water figures: **not found**; all are proposals.

### Two people side by side
- Match speed by the slower; 60–80 cm shoulder gap; heads and chests turn to each other when talking (15–30°), eyes return to path; phases drift and sometimes lock. Step synchronisation figures: **not found**.
- **E** perfect lockstep; shoulders intersect; both stare ahead while talking. **M** shared speed spring, random phase, look-at with a timer.

### Body variation (same clips)
Height: stride ∝ leg, cadence ∝ 1/√leg. Weight: wider base, more sway, longer settle. Age: shorter steps, forward head. Mood: chest and head pitch carry most of it. Quantified age/height effects: **not found**.

---

## 2. Air and traversal

### Jump (standing / running)
- **T** squat 3–6f (game: 2–4), push 4–6f, rise ~10–13f, apex hang 2–3f, fall ~8–10f, land 6–15f.
- **C** heel lifts first, toe leaves last; both feet (standing) or one (running takeoff: penultimate step long and low). **W** drops then drives through hips. **P** arms swing up → trunk extends → hip → knee → ankle.
- **H** looks at the landing spot before takeoff. **A** back in squat, up in push, out at apex.
- **IO** from any ground state; buffer input 0.1 s. **V** tired: lower, arms late; loaded: barely leaves ground.
- **E** rises with straight legs → no push; legs hang stiff; apex identical for every height. **K** ankle stays on ground until capsule leaves; pose driven by vertical velocity. **M** three poses (rise, apex, fall) blended by `vy`.

### Falling and balance seeking
- After 0.4 s of unplanned fall: arms circle (0.5–1 s period), legs cycle weakly, trunk fights pitch, head toward ground. Long fall: spread out.
- **E** frozen jump pose; thrashing at high frequency; no ground anticipation. **M** looping fall clip + additive arm circles, amplitude by angular error.

### Landing by height
| Fall speed | Type | Pelvis drop | Frames | Hands |
|---|---|---|---|---|
| <3 m/s | toe-ball-heel, tiny bend | 5–10 cm | 4–6 | none |
| 3–6 | squat | 15–30 cm | 8–14 | out for balance |
| 6–9 | deep, one or two hands | 40–55 cm | 18–30 | touch ground |
| >9 | roll or crash | floor | 25+ | break fall |
Measured drop landings: peak knee flexion ~90° about 0.23 s (≈7f) after contact [S] ([table](https://pmc.ncbi.nlm.nih.gov/articles/PMC9453686)).
- **C** toes → heels → (hands). **W** continues down, then rebounds slightly. **P** ankle → knee → hip → spine → head nods 2f late.
- **E** hard stop on contact; rigid knees; same landing for all heights. **K** knee flexion grows with impact speed; feet do not pop. **M** additive crouch spring driven by `vy` at contact.

### Roll
- **T** 20–26f: dip, hand reaches, shoulder contact, diagonal across back to opposite hip, feet, rise into run.
- **C** hand → forearm → shoulder → back diagonal → hip → foot. **W** moves forward continuously. **H** tucked, chin in, turns away from the leading shoulder. **A** form an arc.
- **E** rolls straight over the head/spine; stops dead at exit; pelvis path not round. **K** head never touches ground; root speed smooth. **M** one authored clip with fixed distance curve.

### Slide
- **T** enter 6–8f, hold, exit 10–15f. **C** hip side + lead heel + one hand. **W** back on the rear hip. **H** forward. **A** one down, one up.
- **E** floating above ground; full speed forever; capsule not lowered. **M** enter/loop/exit + friction curve.

### Vault
- **T** 18–28f: approach last step, hand plant 0, hips over 4–10, legs pass, land 12–16, run out.
- **C** one or two hands on top; feet clear the edge by ≥5 cm. **W** over the hands briefly. **P** takeoff leg → hands push → hips → legs. **H** at the landing side.
- **E** hand floats or sinks; legs pass through obstacle; speed lost or spiked. **K** hand-to-top ≤ 3 cm while planted. **M** one clip + warp root to edge (Horizon recipe in part 1 [C]).

### Mantle / climb up
- **T** 35–55f: jump or reach, both hands on edge, pull until chest above, one knee or foot up, push to stand.
- **C** hands → chest/forearm → knee → foot. **W** under hands, then over them, then over the foot. **P** legs kick → arms pull → shoulders over → hip → leg press.
- **E** rises like an elevator; no chest-over-edge moment; hands leave before weight transfers. **M** 1 clip warped to edge height, cancel only before pull.

### Hanging, one-arm hang, shimmy
- **T** grab: hands arrive 0, body swings past 6–10f, damps over 1–2 s. Shimmy: move lead hand, then feet, then trail hand, 20–30f per move.
- **C** fingers over edge; feet touch wall if any. **W** fully under the gripping hand(s): body centre drifts below it; shoulder rises to the ear. **H** looks at next grip. **A** one-arm: free arm hangs or reaches, body twists 10–30°.
- **E** body does not swing on catch; centre not under the grip in one-arm hang; hands slide during shimmy. **K** pelvis settles under hand centre; grip points locked. **M** pendulum spring on the pelvis + hand IK.

### Ladder
- **T** 10–15f per rung, opposite hand and foot together (ladder gait figures: **not found**). **C** ball of foot on rung, hands wrap rung or rails; three contacts at any time. **W** close to ladder. **H** up when going up, down over shoulder going down. **IO** mount from bottom 20–30f; top dismount needs its own clip.
- **E** limbs through rungs; body bobbing freely; same clip reversed for down without looking down. **M** root moves per rung, four IK targets.

### Swim
- **T** tread: 30–45f sculling + kick. Crawl: 36–48f per cycle, alternate arms, 4–6 flutter kicks, breath by rolling head with the trunk. Breaststroke: 45–60f: pull, breathe, kick, **glide**. Dive: tuck then stretch.
- **C** none; surface line at chin/shoulders. **W** buoyant: bob ±5 cm. **P** hips roll → shoulder → arm. **H** low, leads turns.
- **E** walking timing in water; arms paddle above surface incorrectly; instant stop. **M** two loops + velocity-aligned body pitch + slow damping.

### Trip and last-moment recovery (added)
- Two strategies: **elevating** (step over the obstacle, early swing) and **lowering** (put the tripped foot down and step with the other, later swing) [S] ([trip study](https://pmc.ncbi.nlm.nih.gov/articles/PMC7039667)).
- **T** hit 0, trunk pitches 3–8f, 1–3 fast long catch steps (8–10f each), arms flail forward, recover 20–30f or fall. **H** down to the ground, then up.
- **E** stumble clip with no pitching trunk; same foot each time; no arms. **M** additive trunk pitch spring + speed burst + one stumble clip.

### Slip, teeter on ledge, rope swing (added)
- Slip: lead foot shoots forward, pelvis drops behind, arms up and back, 12–20f to catch or sit hard.
- Teeter: weight past the edge, arms windmill 0.6 s period, hips go opposite the lean, 1–2 s then recover or fall.
- Swing: pendulum with release on the upswing; legs pump opposite the motion. Procedural example: Gibbon [C] (part 1).

---

## 3. Combat and reactions

Frame counts are wind-up / active / recovery.

### Jab
- **T** 3–5 / 2 / 6–9. **C** lead fist, feet stay. **W** slight shift to lead. **P** rear push small → shoulder → elbow → fist. **H** chin down behind shoulder, eyes on target. **A** other hand guards.
- **IO** from guard to guard. **V** tired: slow retract, guard drops.
- **E** arm only with no shoulder; fist returns slower than it went but guard never restores; elbow flares first. **K** fist speed peak at contact; retract ≥ extend time. **M** upper-body clip.

### Cross / hook / uppercut
- **T** 6–9 / 2–3 / 10–15. **C** rear foot pivots on ball (heel out). **W** rear → lead (~70 %). **P** foot → hip → trunk → shoulder → elbow → fist, each peaking 1–2f later; measured hip-shoulder-elbow-fist order [C] ([Piorkowski](https://clok.uclan.ac.uk/3757/1/piorkowski-et-al-2011-punch-kinematics.pdf)). **H** stays on target, over lead knee. **A** hook: elbow ~90°, level.
- **E** feet glued; all joints peak on one frame; recovery too short (no risk). **K** ordered speed peaks. **M** one clip with hip rotation 30–60°.

### Kick (front / roundhouse)
- **T** 8–14 / 3 / 12–20. **C** support foot turns out 45–120°; strike with ball/shin. **W** entirely on support leg, trunk leans away. **P** hip → thigh → shin whips last. **H** on target. **A** swing opposite to counterbalance.
- **E** leg lifts like a lever from a still trunk; support foot does not pivot; lands without rechambering. **K** support foot locked except yaw; centre over it. **M** full-body clip + root curve.

### Light weapon (knife, sword, club)
- **T** 6–10 / 3–4 / 10–14. **C** edge/sweet spot; step on the swing. **W** back foot → front. **P** hips → chest → upper arm → forearm → wrist. **H** eyes on target before wind-up. **A** off hand counter-swings.
- **E** wrist leads the motion; blade flat instead of edge; arc stops at target. **K** tip path smooth, sweep collision. **M** 2–3 chained slashes with cancel windows.

### Heavy weapon (two-hand, hammer)
- **T** 15–25 / 3–5 / 20–30. **W** swings the body: counter-lean while raising, extra catch step. **P** legs and hips start, arms follow late, weapon last. **A** hands apart for control, slide together in swing. **IO** idle holds it low or on the shoulder.
- **E** moves like a light weapon; no counterbalance; stops on a dime. **K** pelvis moves opposite the weapon mass. **M** longer anticipation and recovery + pelvis curve.

### Thrust / stab / spear, bow (added)
- Thrust: 5–8 / 2–3 / 10–15, rear leg extends, straight line, recoil on the same line.
- Bow: nock 10–15f, draw 12–20f with back muscles (elbow ends behind ear), aim hold with slight tremble, release: string hand jumps back, bow arm dips.

### Missed attack
- Active frames pass with no hit: continue the arc 20–30 % further, add 4–10f recovery, extra balance step for heavy. **E** miss looks identical to hit; instant reset; over-acted fall every time. **K** branch chosen by hit result. **M** same clip, hit → freeze + recoil; miss → play through.

### Block and parry
- **T** raise 3–5f, hold, blocked impact 2f push + 6–10f recover. Parry: 6–10f window inside the raise; deflect attacker 12–20f off balance.
- **C** weapon or forearm on the attack line. **W** sinks, rear foot braces. **H** behind the guard, eyes open. **E** guard appears instantly and never absorbs; hit passes through block; no attacker reaction. **K** contact point within 5 cm of the two weapons. **M** upper-body pose + additive push.

### Dodge / duck / sidestep
- **T** 2–3f commit, 8–12f travel, 6–10f recovery. **C** push from the far foot. **W** falls into the direction first. **P** head and chest leave first, hips, legs. **H** keeps eyes on attacker. **A** tuck or balance.
- **E** capsule teleports; head stays on the line; same clip all directions. **M** 4 short root-motion clips.

### Hit reactions by direction and force
| Force | Front | Back | Side |
|---|---|---|---|
| Light (additive, 8–12f) | head/chest back, chin up | chest forward, arms back | spine bends away, head toward the hit then follows |
| Medium (stagger, 18–30f) | 1–2 steps back | stumble forward | cross-step sideways |
| Heavy (knockdown) | falls on back | on face | spins then falls |
- **P** struck point moves first, neighbours 1–2f later, head and arms overshoot. **H** eyes shut 3–6f. **A** go to the hurt area after 8–15f.
- **V** reaction by region: head snaps; gut folds; leg buckles.
- **E** same clip for every hit; delay after contact; returns to idle instantly. **K** onset ≤ 1f after contact; displacement direction matches impulse (dot > 0.5). **M** additive spring flinch + 4 staggers.

### Stagger
- Steps follow the centre of mass: whenever it leaves the support polygon, take a step under it (8–12f each), each shorter than the last. **E** steps unrelated to push; feet slide; no arm balance.

### Knockdown, fall order
- Backward: knees give → buttocks → back → shoulders → head (held up slightly) → arms slap. Forward: knees → hands → forearms → chest, head turned. 15–25f to ground, bounce 3–5 cm, settle 10f.
- **E** falls like a plank; head hits first and stays; no bounce/settle. **K** contact order. **M** ragdoll with initial pose and velocity; keyed clip if it must be readable.

### Get-up
- **Face down (prone):** 30–45f: hands under shoulders → push → one knee → foot → stand. **Face up (supine):** 40–60f: roll to side or sit up on elbow → hand behind → tuck feet → stand.
- **W** must pass over a support before rising. **H** looks toward threat early. **V** hurt: slower, uses knee with a hand; drunk: fails once.
- **E** floats upright; hands not touching; snaps from ragdoll. **M** 2 clips + snapshot blend (part 1).

### Death
- 1–3 motions then stillness: reaction (4–10f) → collapse (ragdoll or clip) → one last small movement. Party game: exaggerate the reaction, then ragdoll. **E** canned long death; keeps breathing; body jitters forever. **M** ragdoll, sleep after settle.

### Raise weapon / aim
- **T** draw 12–20f, raise-to-aim 6–10f (sights lead the eyes: eyes go first). **C** stock to shoulder / two-hand grip, cheek. **W** forward, knees soft. **A** support hand IK. **V** tired: barrel sways 1–2°, dips.
- **E** gun floats free of shoulder; aim only rotates arms; muzzle not along camera ray. **K** muzzle ray hits crosshair point. **M** aim offsets + support-hand IK.

### Recoil
- kick 1–2f, return 5–10f; pistol: muzzle flips up 10–25°, rifle: shoulder pushed back 2–4 cm, shotgun: whole trunk rocks, small step. **E** symmetrical in/out; accumulates without return; body unaffected. **M** 3 springs (gun, wrist, chest).

### Reload
- **T** pistol 1.2–2.0 s, rifle 1.8–2.8 s (game sources vary widely [S]). Beats: tilt and look → release mag (falls) → off hand to belt → insert with a tap → rack/slide → back to aim.
- **W** slight lean, feet free. **P** off hand leads; gun hand presents the magwell. **H** glances down, up again early.
- **E** magazine appears from nowhere; hand misses well; refill not at the insert event. **K** magazine parent changes on event frames without position jump. **M** upper-body clip with 3 events.

### Throw
- **T** 10–15 / 1 (release) / 12–20. **C** front foot plants before arm whips. **W** rear → front. **P** step → hip → trunk → arm → wrist → fingers open. **H** on target throughout.
- **E** same-side foot forward; released late/early (flies down/up); no follow-through. **K** release at max hand speed. **M** clip + projectile spawned at the event.

### Grab and hold (added)
- Approach 6–10f, grip on contact, both bodies now one system: whoever is heavier/bracing leads, the other follows 1–2f. Struggle = opposite oscillations 0.4–0.6 s. **E** hands float; victim independent; no release motion.

### Fighting several opponents
- Head and eyes switch to the next threat before the body (4–8f); turn with a step, not on planted feet; attacks chain into recoveries that end facing the next one; others circle at 2–3 m with idle-ready and feints; limit simultaneous attackers to 1–2 (gameplay rule).
- **E** all attack at once; snapping rotation; idle statues waiting. **M** attack tokens + look-at + strafe loop.

### Paired moves with height difference
- Author for equal height; adjust by: victim bends or rises first (spine/knees), attacker's knees and hips next, hands IK last, limit 15 cm / 20° (see `../contact-and-breakage.md`). Ratio > ±10 % needs its own clip. **E** hand grabs air; arm over-stretched; feet lifted. **K** limb length change ≤ 2 %.

---

## 4. Objects and environment (body side)

### Approach and stance
- Stop 1–2 steps early in the plan: last steps shorten; stand so the object is 30–50 cm ahead, slightly on the working-hand side; feet staggered for heavy work. **E** reaches with locked elbow from too far; slides into position; faces wrong way. **K** shoulder-to-target ≤ 0.95 arm length. **M** warp capsule to a stored `approach` transform over 0.2–0.3 s.

### Look → reach → grasp → lift
- **T** eyes 0, head 2–5f, hand starts 5–8f, arrives 16–24f, fingers close 3–5f, lift starts 2–4f after. In a drinking study the reach took ~1.2 s with peak hand speed ~34 % into it [S]; games compress it.
- **C** hand; other hand may brace. **W** pelvis shifts toward the object for far reaches. **P** trunk → shoulder → elbow → wrist aligns before arrival.
- **E** straight-line hand; object jumps to hand; lifts on the touch frame. **M** reach clip or 2-bone IK with an eased, arced path.

### Heavy lift and set down
- **T** 40–70f. Grip, **pause 4–8f**, legs drive, object close to belly, trunk rises with hips. Lowering: hips back, knees bend, last 5 cm slow, fingers clear. **P** legs → hips → back → arms. **H** neutral, eyes forward on the drive. **A** two hands under or on handles.
- **V** too heavy: fails, shakes, regrips. **E** instant lift; back-only bend; object lags. **K** object and hands move together, no drift. **M** one clip per size class + slower rate.

### One hand vs two hands
- One hand for < ~3 kg or with a handle; counter-lean and other arm out for heavy one-hand (bucket). Two hands: symmetric grip, elbows in, both shoulders move.

### Hand over, pass, put down, throw aside
- Pass: both extend to a midpoint ~50 cm from each, meet eyes then object, overlap 4–8f, giver's arm relaxes after receiver's fingers close; receiver's arm dips 2–3 cm taking weight.
- Put down: look first, slow last third, release, hand leaves upward.
- **E** transfer on one frame; no dip; hands intersect. **M** event-driven re-parent + IK to midpoint.

### Sit down and stand up
- **Sit T** 30–45f: turn back to seat / feel it with calf → trunk forward 30–45° → pelvis back and down → touch → trunk returns, settle. **Stand:** feet under knees → trunk forward until nose over toes → pelvis leaves → legs extend → upright.
- **C** feet always; seat from frame ~20; hands on thighs/armrest/table if tired or old. **W** passes from seat to feet at lift-off. **H** glances at seat, then ahead.
- Phases measured as flexion momentum, transfer, extension, stabilise [S].
- **E** vertical elevator; trunk upright throughout; feet slide or too far forward. **K** centre of mass over feet before pelvis leaves seat. **M** 2 clips, chair positions fixed.

### Lean on a table or wall
- 15–25f in; hands or forearms flat, shoulders rise slightly (they carry weight), one foot crossed or back. **E** hands hover; elbows through surface; no weight in shoulders. **M** pose + hand IK + breathing.

### Doors
| Action | Frames | Body |
|---|---|---|
| Push | 24–36 | handle, turn, shoulder behind, step through leading with the near foot |
| Pull | 30–45 | stand to the handle side, pull, **step back**, go around the edge, second hand catches |
| Slide | 24–36 | weight sideways, both feet braced |
| Barge | 12–18 | shoulder or foot, door swings faster than the body |
- **E** walks through door; hand leaves handle while door still pulled; no backward step on pull. **K** hand within 2 cm of handle while attached. **M** scripted door angle + handle IK.

### Drink
- **T** reach → lift → bring to mouth (head tips slightly to meet) → tilt cup and head 2–3 swallows (10f each) → lower → release. Real task ≈ 6.8 s [S]; game 2–3 s.
- **E** cup enters face; head stays vertical while cup empties; elbow glued to side. **M** clip + cup socket, mouth target IK.

### Eat
- Hand or fork from plate to mouth 15–20f, head dips forward to meet, bite, hand returns low, chew 2–4 cycles (~0.6 s each). Two-handed food: elbows on table. **E** food into cheek; no chew; bite without removal. 

### Cards and money (body side)
- Cards held in off hand near chest, elbow supported; draw: reach to deck 10–15f, pull, bring to fan; play: lift, short arc, **snap or slap** by mood; lean in to bet, lean back to hide or gloat; eyes to opponents, not only cards.
- Money/chips: pinch or sweep; counting is 3–5f per unit; pushing a pile uses both forearms and trunk. Finger detail: companion file.
- **E** torso frozen while hands work; cards pass through each other/table; everyone moves identically. **M** seated base + additive lean/look + 4 arm clips.

### Button, lever, machine, phone
- Button: look, extend finger, 2f press with 1 cm travel, retract. Lever: grip, body weight behind the pull, resist then give. Phone: raise 10–15f, head down 20–35°, thumbs move, shoulders rounded, look up periodically.

### Gestures the game will likely need (added)
Point (arm + eyes, hold 15f), wave, shrug, clap, cheer (jump + both arms), facepalm, slam table (lift 8f, hit 3f, rebound 4f), laugh (chest bounce 4–6 Hz). Acting detail: companion file.

---

## 5. Non-humans

### Quadruped walk → trot → canter → gallop
- Orders and phase offsets: table in part 1. Transitions by Froude number with shoulder height as leg: animals switch from walk/amble to a symmetric running gait near **Fr ≈ 1.0** [C]; canter/gallop higher (my start: Fr 2.5). `speed = sqrt(Fr·9.81·leg)`: a 0.5 m dog trots above ~2.2 m/s, gallops above ~3.5.
- **T** (dog-size) walk 30–36f, trot 16–20f, canter 14–18f, gallop 10–14f; horse ×1.4.
- **C** paws plant locked; dogs/cats toe-walkers. **W** walk: always ≥2 (usually 3) down; gallop: a suspension phase. **P** hind legs push, spine transmits, fore legs catch.
- **H** walk: head nods; trot: stable; gallop: head pumps opposite the spine to stay level.
- **Change gait** over one cycle at a phase where footfalls nearly agree; hysteresis ±10 %.
- **E** legs in random phase; rigid spine in gallop; hock bending like a knee. **K** feet-down count per gait; planted slide. **M** procedural offsets + IK.

### Spine and tail
- Spine: bends toward the turn, flexes/extends in gallop and bound. Tail: chain of damped springs, lag increases toward tip; counterbalances turns (swings outward); mood: up = alert, low = afraid, wag 2–4 Hz = excited. **E** rigid stick; noise; clipping through legs. **M** 4–6 bone spring chain.

### Sit, lie, jump (quadruped)
- Sit: hind quarters drop first, fore legs stay, 20–30f. Lie: front or back first, then side. Jump: crouch, hind push, spine extends, fore feet land first, hind land ahead of them.

### Bird
- **T** downstroke (wings spread, more lift), upstroke (wings folded in) [C] ([bird flight](https://en.wikipedia.org/wiki/Bird_flight)); downstroke ~55–60 % of cycle. Small birds alternate bursts and folded "bounding" [C]. Hummingbird ~43 beats/s [C].
- Take-off: crouch, leg jump, big fast beats, legs tuck. Glide: still wings with tiny corrections, bank to turn. Land: body pitches up, wings brake wide, legs forward, few flaps, touch, fold.
- **W** body rises on downstroke. **H** stays stable against body motion. **E** wings rigid plates (no wrist fold); no body counter-motion; lands without braking. **M** 2-segment wings on sines with phase lag, body offset opposite.

### Insects and spiders
- Six legs: **alternating tripod** (duty 0.5) for fast; slower "wave" gaits with duty ≈5/8 to 3/4 [S] ([hexapod](https://pmc.ncbi.nlm.nih.gov/articles/PMC11636921/)); cockroaches keep tripod except very slow [S] ([Ting et al.](https://scholarblogs.emory.edu/neuromechanicslab/files/2024/06/Ting-Blickhan-Full-1994.pdf)). Spider: two alternating groups of four (not verified).
- Body barely bobs; motion in quick bursts with freezes; antennae probe. Flying insect wings: blur quad. **E** all legs together; feet slide; smooth mammal easing. **M** step planner.

### Snake
- Modes: lateral undulation, sidewinding (loose sand), concertina (tunnels), rectilinear (big snakes, stalking), slide-pushing [C] ([Wikipedia](https://en.wikipedia.org/wiki/Undulatory_locomotion)). On land every body point follows nearly the **same path**; in water amplitude grows toward the tail [C].
- **M** head drives a path; segments sample it at fixed arc lengths (perfect land slither for free). Wavelength figures: **not found**; start 0.5–0.8 body lengths.
- **E** body wiggles in place (skating); segments stretch; head swings as much as the tail.

### Fish
- Wave head → tail, amplitude rising. Frequency rises with speed; idle: pectoral sculling and tail twitches; dart: C-bend then strong strokes; turns curve the whole body first. **E** head shakes; hinge at one joint; constant frequency. **M** vertex shader sine with amplitude ∝ distance from head.

### Giant creature
- Cycle × √(scale); at most one foot lifts at a time when slow; long anticipation (0.6–1.5 s); footfall = shake, dust, sound; secondary parts settle for seconds. Body shifts weight **before** each foot lifts.
- **E** scaled-up human timing; no ground impact; instant turns. **K** centre of mass over remaining feet. **M** slow clips + camera shake + spring extras.

### Robot
- Joints rotate on one axis, trapezoid velocity (accelerate, constant, brake), tiny overshoot-and-lock, moves sequential rather than overlapping, head snaps to target then servo-corrects. Broken: stutter, one limb late, hiss.
- **E** organic breathing and arcs; perfectly smooth; all joints at once. **M** eased rigid-part animation + servo sounds.

### Vehicle with driver
- Suspension per wheel: spring `f = k·x − c·v` at 1.5–2.5 Hz, damping ratio 0.3–0.6 (comic cars lower). Body pitches back on throttle, dives on brake, rolls outward in corners. Driver: torso lags acceleration (additive), leans into turns, hands IK to wheel, head toward corner exit, braced before impact, whiplash after.
- **E** body glued to wheels; wheels spin wrong rate; driver rigid. **K** wheel angle = distance/radius. **M** 4 raycasts + 1 body spring + driver look-at.

### Riding
- Walk: hips follow back motion; trot: rider rises and sits each cycle ("posting"); gallop: stands in stirrups, crouched, hands follow neck. Mount: foot in stirrup, swing over, settle (40–60f). Rockstar blends rider motion from the horse's [S].
- **E** rider welded to saddle; feet through flank; same pose every gait. **M** rider pelvis spring following saddle socket + 2–3 pose states.

---

## 6. Systems: when, values, three.js, phone cost, conflicts, network

| System | Needed when | Not needed when | Typical values | Phone cost | Conflicts | Seen under lag |
|---|---|---|---|---|---|---|
| State machine | always | — | minTime 0.1–0.2 s | ~0 | thrash without hysteresis | replayed/skipped actions; key by `startTick` |
| Cross-fade | few, similar clips | quick-changing input | 0.1–0.25 s; 0.05 into hits | extra clip during fade | phase mismatch → foot mush | double fades |
| Blend space | variable speed/direction | fixed actions | ≤4–6 clips active | each active clip costs | needs phase sync | jitter in input → smooth params (halflife 0.1) |
| Phase sync | any gait blend | idle/one-shots | leader = heaviest | ~0 | one-shots must be excluded | drift harmless |
| Root motion | attacks, vaults | network locomotion | — | ~0 | fights capsule collision and server position | rubber-banding mid-clip |
| Distance matching | stops, landings | floaty/arcade feel is fine | curve per clip | ~0 | with inertialization restart pop | predicted target changes → ease |
| Stride/orientation warp | few clips | tiny on-screen characters | play 0.8–1.2; hips ≤45° | low | over-warp bends knees oddly | follows velocity noise |
| Inertialization / dead blend | many interrupts | under ~5 states | halflife 0.05–0.12 s | one pose pass | with mixer fades = double smoothing: use one | hides corrections well |
| Additive | aim, breathe, flinch | full-body actions | weight 0–1; reference = first frame | low | stacks past joint limits; clamp | aim lags: interpolate yaw/pitch |
| Upper-body mask | act while moving | — | split at spine1 | low | torso looks detached → give 30 % to spine | — |
| Foot IK | stairs, slopes, close camera | flat floor, far camera | ray 0.5 m up/down; pelvis halflife 0.1 | 2 rays per character | with root warping, ragdoll: disable | interpolation slide: lock only when slow |
| Look-at | characters that attend | first person own body | head ±70°, chest ±25°, halflife 0.15 | ~0 | overrides authored acting: weight per clip | cheap to replicate target id |
| Springs (tails, hair) | loose parts | rigid styles | 2–4 Hz, damping 0.3–0.7 | per bone ~0 | teleport explodes: reset on warp | snap corrections whip: reset if jump > 1 m |
| Procedural gait | many legs, creatures | humans with good clips | step threshold 0.3 leg | rays per leg | clip + procedural fighting same bone | step planners diverge (cosmetic) |
| Ragdoll | deaths, comedy | readable key moments | 60 Hz, 4–8 solver iterations | 10–15 bodies each; limit 4–6 at once | animation overwrite, self-collision | never sync bones; sync pelvis |
| Active ragdoll | physics comedy is the game | precise combat | motor stiffness per joint, weak arms | high | hard to tune, jitter | needs host-authoritative pelvis |
| Motion matching | big mocap library | this scale | — | memory + search | — | hard to replicate |
| LOD / throttling | > 8 characters | few | 30/15 Hz, stagger | saves | throttled IK pops | — |

three.js set-up sketch per character per frame:
```ts
restoreClipPose(ikBones);          // undo last frame's IK
phase = (phase + dt / blendedDuration) % 1;
for (const g of gaits) { g.action.time = phase * g.clip.duration; g.action.setEffectiveWeight(g.w); }
mixer.update(dt);                  // one-shots and idles advance by dt; gaits have timeScale 0
saveClipPose(ikBones);
applyInertialization(); applyAdditiveAndAim(); root.updateMatrixWorld(true);
solveFeetAndHands(); lookAt(); springs(dt);
```

---

## 7. Studio techniques: take it or not (for a small browser or phone game)

| Source | Technique | Take it? | Why |
|---|---|---|---|
| Naughty Dog | authored attacker/target pairs with timeline tags | **Yes** | data, cheap, exactly controls quality |
| Naughty Dog | layered additives (aim, breathe, flinch) | **Yes** | native in three.js |
| Naughty Dog | motion matching | No | needs a large capture set |
| Naughty Dog | physics layered on animation | Partly | springs on loose parts only |
| Guerrilla | early-exit events, input history, steps/shuffles | **Yes** | responsiveness for free |
| Guerrilla | vault scoring + warping in windows | **Yes**, simplified | 3 heights instead of a library |
| Guerrilla | "animation decides when, code decides where" feet | **Yes** if camera shows feet | 2 rays + 2-bone IK |
| Ubisoft | motion matching | No | data and CPU |
| Rockstar | continuous speed range per gait | **Yes** | play-rate ranges |
| Rockstar | Euphoria-style behaviour simulation | No | proprietary; use ragdoll + authored reactions |
| Santa Monica / God of War | hit-stop into hit pose, big enemy reactions | **Yes** | `timeScale = 0`, a few frames |
| FromSoftware (fan analysis) | long readable tells, short active window | **Yes** | pure frame data |
| Valve | 9-way blend, delta layers, weight lists | **Yes** (4–5 way) | maps to weights, additive, masks |
| Wolfire / Overgrowth | few key poses + procedural curves | **Yes, strong fit** | ideal for an agent; details in talk not verified |
| Gibbon team | centre-of-mass model first, then rig layers | **Yes** for odd movement (swing, fly) | lower layer stays correct |
| Rain World | physics chunks + drawn limbs | For creature/blob styles | robust, cheap |
| Gang Beasts | active ragdoll with IK + PID | Only if wobble is the joke | tuning cost, network difficulty |
| Embark | learned physics locomotion | No | training cost; lesson: keep an animator's reference and a human eye |
| Nintendo | layered physics system (ToTK); simple climbing | Idea only | simplicity is allowed |

---

## Still not found
Step width and toe-out reference values; snow, mud, water gait numbers; side-by-side synchronisation; narrow-aperture ratio; ladder gait; spider gait; snake wavelength; quantified age/height effects; sword timing; countermovement phase durations; draw/holster frame data.

None of these cards has been built or tested.
