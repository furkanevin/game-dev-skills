# Expression, feel, style and production: research for a small browser game

Researched 2026-12-28. Extends the `animation` skill (paired hits, Blender to three.js, motion sources) and does not repeat it. Locomotion, combat and gameplay animation systems belong to the companion report.
**Hands and fingers, the deepest section, is in [hands.md](hands.md).**

**Labels**
- **[page]** read on the linked page (text extractor, matching lines only; check wording before quoting).
- **[search]** search summary only; original not opened.
- **[prior]** established in `hits-export-sources.md`.
- **[mine]** my starting value or judgement, no source. Tune on real frames.
- **not found** = looked, no reliable number.

Frames at 30 fps. In tables whose heading says [mine], every unlabelled number is mine.
Each topic has: subtypes, values, **errors with cause and checks**, and **cheapest phone version**.

---

## Most useful rules

1. Eyes, then head, then body (eyes lead 25–40 ms; head joins above 20–25°) [prior].
2. A blink closes fast and opens slowly; lids fully meet ([Disney](https://la.disneyresearch.com/publication/modeling-and-animating-eye-blinks/) [page]).
3. Never leave the upper face still during speech or emotion ([Tinwell](https://vbn.aau.dk/ws/files/63140615/Facial_expression_of_emotion_and_perception.pdf) [search]).
4. Listeners avert about 1.1 s every 7 s, speakers about 2 s every 5 s ([Andrist](https://pages.cs.wisc.edu/~bilge/pubs/2013/IVA13-Andrist.pdf) [page]).
5. Mouth shape starts about 120 ms before its sound peak; M, B, P close the lips ([JALI](https://dgp.toronto.edu/~elf/JALISIG16.pdf) [page]).
6. Hands are never flat or mirrored; open before arrival, close before the object moves ([hands.md](hands.md)).
7. No two unpaired characters move on the same frame.
8. Comedy = readable setup, a beat of stillness, one fast event, a hold.
9. Answer input within 100 ms ([NN/g](https://www.nngroup.com/articles/response-times-3-important-limits/) [page]).
10. One shake system (trauma², noise, decay) with an off switch ([Bevy](https://docs.rs/bevy/0.17.3/src/2d_screen_shake/2d_screen_shake.rs.html), [XAG 117](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/117) [page]).
11. No web vibration on iPhone ([caniuse](https://caniuse.com/vibration) [page]).
12. Weak motion hides best in cards and objects, then puppets, then chunky low-poly. Realism exposes it.
13. Frame-rate independent smoothing everywhere: `x = lerp(x, goal, 1 - 2^(-dt/halfLife))` ([Spring-It-On](https://theorangeduck.com/page/spring-roll-call) [page]).
14. A numeric pass never proves expression; look at frames [prior].

---

## 1. Face and eyes

### 1.1 Rig subtypes [mine]

| Option | For | Cost and limit |
|---|---|---|
| Texture/decal swap (eyes, mouth) | party, card, low-poly | cheapest; no subtlety |
| Bones (jaw, lids, brows, eyes) | stylised crowds | retargets well; weak cheeks and lips |
| Morph targets | hero faces | best shapes; memory grows |
| Hybrid: bones for eyes and jaw + 12–20 morphs | **default** | |

- Use ARKit 52 names even for a subset ([Apple](https://developer.apple.com/documentation/arkit/arfaceanchor/blendshapelocation.md) [search]). Subset: `eyeBlinkL/R, eyeSquintL/R, eyeWideL/R, browDownL/R, browInnerUp, browOuterUpL/R, jawOpen, mouthSmileL/R, mouthFrownL/R, mouthFunnel, mouthPucker, mouthClose, cheekPuff, noseSneerL/R` (full names end in `Left/Right`).
- Diagonal gaze usually needs corrective shapes ([Epic](https://dev.epicgames.com/documentation/en-us/unreal-engine/face-ar-sample-in-unreal-engine) [search]).
- Morph memory in three.js r187: float RGBA texture, one layer per target ([source](https://raw.githubusercontent.com/mrdoob/three.js/r187/src/renderers/webgl/WebGLMorphtargets.js) [page]). 3,000 vertices × 52 × (position + normal) × 16 B ≈ 5 MB; 20 targets ≈ 1.9 MB.

### 1.2 Blinks

| Value | Number | Label |
|---|---|---|
| Rate at rest | about 12/min (11–19 in another study) | [search: [Kwon](https://pmc.ncbi.nlm.nih.gov/articles/PMC4043155), [PubMed](https://pubmed.ncbi.nlm.nih.gov/18565090/)] |
| Total duration | about 1/3 s | [search] |
| Closing vs opening | closing 40–47% faster | [search] |
| Shape | brief fast close, longer decelerating open; data-based blinks beat textbook ones | [page, Disney] |
| Frames | close 3, hold 1, open 5 | [mine] |
| Interval | random 2–7 s; 10% doubles | [mine] |
| Triggers | large gaze shift, emotion change, end of sentence | [mine] |
| Fewer / more | fewer when aiming, staring, afraid; more when nervous or lying | [mine] |
| Sleepy blink | 0.6–1.5 s, lids stop at 60% on the way up | [mine] |

### 1.3 Saccade and fixation

| Value | Number | Label |
|---|---|---|
| Saccade duration vs size | linear; one fit 37 ms + 2.7 ms/degree | [search: [PMC9367726](https://pmc.ncbi.nlm.nih.gov/articles/PMC9367726)]; so 1–3 frames |
| Fixation when viewing a scene | 200–300 ms typical | [search: [frontiers](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2019.02915/full)] |
| Game fixation | 0.3–2 s between visible jumps | [mine] |
| Micro darts on a face | 1–5°, eye → eye → mouth | [mine] |
| Eye-only range before head turns | 20–25° | [prior] |
| Hard clamp | yaw ±30°, pitch ±20° | [mine] |

- Talking and listening need separate eye models ([Lee & Badler, Eyes Alive](https://www.cis.upenn.edu/~badler/papers/EyesAlive.pdf), [corrections](https://www.cis.upenn.edu/~badler/papers/EyesAlive-correction.html) [search]); SmartBody uses mutual gaze 75% listening, 41% talking [search].
- TLOU2 adds hand-animated darts on a designer look-at target ([PlayStation](https://blog.playstation.com/2020/08/28/the-story-behind-the-last-of-us-part-iis-staggeringly-realistic-in-game-character-facial-animation/) [page]).
- **Both eyes on one point:** aim each eye bone at the same world target, so near targets converge. Never copy one eye's rotation to the other. Clamp the target no nearer than 25 cm or the character crosses eyes; push far targets to ≥ 2 m for a daydream look [mine].
- **Lid follows eye:** upper lid moves about 0.7–1.0 of eye pitch when looking down, about 0.5 up; lower lid about 0.2; widen slightly on upward looks [mine; measured ratio not found].

Gaze aversion ([Andrist 2013](https://pages.cs.wisc.edu/~bilge/pubs/2013/IVA13-Andrist.pdf) [page]):

| Function | Length (s) | When |
|---|---|---|
| Thinking | 3.54 ± 1.26 | starts 1.32 s before, ends 2.23 s after |
| Intimacy while speaking | 1.96 ± 0.32 | every 4.75 ± 1.39 s |
| Intimacy while listening | 1.14 ± 0.27 | every 7.21 ± 1.88 s |
| Opening own turn (73%) | 2.30 ± 1.10 | starts 1.03 s before speech |

### 1.4 Pupil and wetness
- Pupil diameter about 2–4 mm in bright light, 4–8 mm in dark ([StatPearls](https://ncbi.nlm.nih.gov/books/NBK381/) [search]). Arousal dilation amount and latency: not found. Start [mine]: ±15% over 0.5–1 s; large = affection, fear; small = hostility, blinding light. Only visible in close-ups.
- Wet look [mine]: one bright specular dot per eye that stays on the same side for both eyes, a slight darkening under the upper lid, and a thin lower-lid highlight. Missing catch light reads as dead; this is the cheapest life there is. Tears: a morph or a decal that builds over 1–3 s.

### 1.5 Brows, eyes, mouth: different clocks

| Part | Onset after the cause [mine] | Duration to peak |
|---|---|---|
| Eyes (look, widen) | 0–3 frames | 2–4 |
| Brows | 2–5 | 3–6 |
| Jaw | 3–6 | 3–8 |
| Lip corners | 4–12 | 6–20 |
| Head and shoulders | 4–10 | 8–20 |

Offsetting these is what separates a face from a pose switch.

### 1.6 Real and fake smile

| | Real | Fake |
|---|---|---|
| Eyes | cheeks raise, lower lids tighten (`cheekSquint`, `eyeSquint`) | mouth only |
| Onset | about 0.5–0.75 s | faster |
| Total | 0.5–4 s | often too long or abrupt |
| Offset | slow fade; affects perceived honesty | drops quickly |
| Symmetry | near symmetric | more lopsided |

Sources: [Frontiers review](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2018.00202/full), [PMC2668537](https://pmc.ncbi.nlm.nih.gov/articles/PMC2668537) [search]; the eye, offset-shape and symmetry rows are general knowledge [mine]. Linear timing reads fake [search].

### 1.7 Emotion recipes [mine]

| Emotion | Brows | Eyes | Mouth / jaw | Head and body | Timing |
|---|---|---|---|---|---|
| Joy | soft raise | squint | wide smile, open | bounce, chin up | 0.5 s in |
| Sadness | inner up | heavy lids, down | corners down | drop, rounded back | 1–1.5 s in |
| Anger | down and together | narrowed, fixed | lips pressed or bared, jaw forward | head lowered, forward | 0.3 s |
| Fear | up and together | wide, darting | corners back | pull away, shoulders up | 0.15 s |
| Surprise | both high | wide | jaw drops, no smile | head back | 0.1–0.2 s, lasts < 1 s |
| Disgust | one side down | squint | upper lip raised, nose wrinkle | turn away | 0.3 s |
| Contempt | one brow up | half lid | one corner tightens | chin up, side look | hold |
| Pain | hard down | squeezed shut | open grimace or clenched | curl toward the hurt | 2–3 frames, decays 1–2 s |
| Drunk | loose, lagging | half lids, eyes not quite converged | slack, late | roll, nod off | slow, overshoot |
| Sleepy | relaxed, occasional lift | slow long blinks | yawn: jaw open 3–5 s | head nods and jerks back | |
| Smug | one up | half lid, at victim | asymmetric smile | lean back | long hold |

TLOU2 used about 20 states per key character and six breathing levels [prior]. Small version: 6 states × intensity 0–1, plus 10–30% residue of the previous state for 1–3 s, left/right offset 1–2 frames and 5–15%.

### 1.8 Swallow, jaw, breathing
- Swallow: healthy young adults about once a minute awake ([PMC8481724](https://pmc.ncbi.nlm.nih.gov/articles/PMC8481724) [search]). Game: 20–30 frames, jaw closes, lips press, throat up then down; use as a nervous tell (a visible gulp before lying or after a threat) [mine].
- Jaw rotates, it does not slide down: hinge near the ear, 0–15° in speech, 25–30° shout or yawn; teeth and tongue follow their bones [mine].
- Breathing [mine; rate 12–18/min prior]:

| State | Breaths/min | Where it shows |
|---|---|---|
| Calm | 12–18 | chest and belly 0.5–1 cm |
| Nervous | 20–30 | upper chest, shoulders |
| Exertion | 30–50 | shoulders 2–3 cm, mouth open, nostrils |
| Fear held | pauses 2–5 s, then a gasp | |
| Drunk, asleep | 8–12, irregular | head nods with it |

Inhale:exhale about 2:3. Counter-rotate the head so gaze stays put. One guide gives 1–2 cm vertical as the ceiling ([mocaponline](https://mocaponline.com/blogs/mocap-news/idle-animation-game-dev-guide) [search]).

### 1.9 Lip sync

| Case | Tool |
|---|---|
| Recorded speech, offline | [Rhubarb](https://github.com/DanielSWolf/rhubarb-lip-sync), MIT ([licence](https://raw.githubusercontent.com/DanielSWolf/rhubarb-lip-sync/master/LICENSE.md) [page]), 9 shapes [search] |
| Live audio in browser | [HeadAudio](https://github.com/met4citizen/HeadAudio) MIT ([licence](https://raw.githubusercontent.com/met4citizen/HeadAudio/main/LICENSE) [page]), [wawa-lipsync](https://github.com/wass08/wawa-lipsync) MIT [page] |
| TTS with viseme timings | drive shapes directly ([TalkingHead](https://raw.githubusercontent.com/met4citizen/TalkingHead/main/README.md) [page]) |
| Gibberish voice | one open/close per syllable from the same scheduler ([animalese.js](https://github.com/Acedio/animalese.js) [search]) |
| Text only | jaw flap 6–8 Hz while typing, closed on punctuation [mine] |
| Loudness only | RMS, attack 30 ms, release 100 ms, jaw ≤ 0.6 [mine] |

JALI rules [page]: jaw and lips are separate controls; M/B/P close; F/V lip to teeth; sibilants narrow the jaw; rounded sounds start early and end late; tongue-only sounds leave lips alone; onset 120 ms before apex (150 ms lip protrusion), hold to 75% of the phoneme, 120 ms decay. HeadAudio defaults: minimum hold 120 ms, ramp 100 ms, max weights 0.65–0.75 ([README](https://raw.githubusercontent.com/met4citizen/HeadAudio/main/README.md) [page]). Turkish [mine]: phonetic spelling, so a letter-to-viseme table (a e ı i o ö u ü; m b p; f v; s z ş ç c j; rest) is a workable offline method.

Wordless kit [mine]: nod, shake, shrug, sigh, snort, eye roll, side-eye, gulp, wince, gasp, jaw drop, slow blink; each 0.3–1.5 s with one sound. Startle: blink 20–40 ms, head 60–120 ms [prior].

### 1.10 Beards, glasses, hats [mine]
- Beard: weight to jaw with a falloff; moustache follows upper lip; test at jaw 30° and full smile. Cheapest: short beard painted in the texture.
- Glasses: parent to head bone, never skinned; leave 8–15 mm lens-to-brow gap so raised brows and cheek-raise do not clip; lenses without opaque reflections over the eyes. Pushing glasses up is a good idle.
- Hats and hair: check brow raise and head tilt extremes.
- Script: ray test brow and cheek vertices against frame and brim at every expression at weight 1 and in pairs.

### 1.11 Errors

| Error | Cause | Script check | Eye check |
|---|---|---|---|
| Dead upper face | only mouth animated | brow/lid channel changes at least every 2 s of speech | cover the mouth: emotion readable? |
| Staring, frozen eyes | no gaze system | target changes ≥ every 3 s | "is it looking at anything?" |
| Wall-eyed or cross-eyed | copied rotation, near target | angle between eye rays; min distance | front close-up |
| White above iris when calm | lids not following | lid/eye pitch relation | looks shocked |
| Perfect symmetry | mirrored weights | L ≠ R within 15 frames | flip and compare |
| Metronome blink | fixed timer | interval variance > 0 | predictable after 30 s |
| Lips never close | viseme blend too soft | lip gap ≈ 0 on M/B/P | scrub those |
| Mouth late | audio-reactive lag | apex ≤ sound onset | 25% speed |
| Snapping expression | no blend | weight delta per frame < 0.35 except surprise/pain | pop |
| Volume collapse on blends | many morphs added | sum of mouth weights capped | melted mouth |
| Realism mismatch | real skin, toy motion | — | watch silent |

**Cheapest phone version [mine]:** eyes as two bones or UV-offset iris, lids as 2 morphs or decal swap, 3 mouth shapes (closed, open, round) + smile/frown, brows as 2 bones, catch light in texture, automatic blink and look-at. Under 30 px face width, drop morphs and act with head and shoulders.

---

## 2. Hands and fingers

See **[hands.md](hands.md)**: joint limits and coupling, relaxed and resting poses, grips by object, reach/grasp/release timing, contact and IK, first-person actions, gestures and cultural traps, sources with licences, phone tiers, errors and checks.

---

## 3. Acting and body language

Ask: what does this character want, who do they watch, what just changed. The pose must read as a black silhouette at phone size [mine].

### 3.1 Idles
- Layers, not one loop: base loop + additive breathing + gaze + rare fidgets. Uncharted/TLOU used full-body, additive and partial layers [prior].
- Vary over several loops; never the same fidget twice in a row ([AnimSchool](https://blog.animschool.edu/?p=709) [search]).
- In crowd tests, appearance clones could be hidden by colour, orientation and motion variety; cloned motion stayed noticeable regardless of model ([McDonnell 2008](https://history.siggraph.org/?p=112831) [search]). Seconds until a viewer notices a loop: **not found**.

| Value [mine] | Number |
|---|---|
| Base loop length | 6–12 s; under 4 s is noticed |
| Sum of layer periods | breathing, sway and gaze with unrelated periods |
| Fidget interval | random 8–20 s, at least 3–5 fidgets |
| Weight shift | every 5–12 s (standing), 0.6–1.2 s, hips 3–8 cm, pelvis drop 3–6°, shoulders counter |
| Seated re-position | every 15–40 s |
| Per-character | random phase, speed 0.9–1.1 |

### 3.2 Sitting [mine]

| Posture | Reads as |
|---|---|
| Upright, hands together on table | polite, tense |
| Lean back, one arm over chair | confident |
| Elbows on table, chin on hand | bored |
| Lean forward on forearms | engaged, aggressive |
| Slumped, head low | losing, tired, drunk |
| Arms crossed, turned away | offended, hiding |
| Edge of seat, knee bouncing 3–6 Hz | nervous |

Seat contact and feet stay locked; change of posture passes through a push on the table or armrests.

### 3.3 Personality by posture [mine]
Parameters that make one clip into several people: spine curve (−10…+15°), head carriage, shoulder height, stance width, elbow distance from body, speed 0.8–1.2, amplitude 0.7–1.3, rest hand pose, blink rate, gaze boldness. Example: bully = wide, slow, chin up, long stare; nervous = narrow, fast, small, frequent self-touch; showman = big, asymmetric, plays to camera. Speed, cycle time, sway and posture carry emotion in gait studies ([survey](https://arxiv.org/pdf/2507.18026), [Barliya](https://www.compsens.uni-tuebingen.de/compsens//files/publications/Barliya2012.pdf) [search]).

### 3.4 Reaction delay
- Conversation turn gaps average about 200 ms across ten languages, faster than speech can be planned, so people anticipate ([Stivers 2009 via PMC4464110](https://pmc.ncbi.nlm.nih.gov/articles/PMC4464110) [search]).
- Startle 20–120 ms [prior]. Choice to laugh, object, sigh: 0.3–0.8 s [mine]. Slow realisation joke: 1–2.5 s [mine]. A delayed answer reads as doubt or lying; use it.

### 3.5 Situations [mine]

| Situation | Body | Timing | Extra |
|---|---|---|---|
| Waiting turn (others) | watch current player, glance at own cards, drum fingers | gaze follows play with 0.2–0.6 s lag | impatience grows with seconds waited: sigh at 10 s, lean at 20 s |
| Own turn, thinking | gaze up or away, chin touch | 3–4 s aversions | hover over choice |
| Winning | open chest, arms up, stand or lean back | fast rise, hold 0.5–1 s | point at loser, settle smug |
| Losing | collapse, head down, hands to face | slower, one late exhale | table slam for anger type |
| Fear | weight back, shoulders up, hands guard | snap, then small tremor 6–10 Hz; fear gait fast, short ([survey](https://arxiv.org/pdf/2507.18026) [search]) | few blinks |
| Anger | forward, fists, squared | accelerating, hard stops | breath visible |
| Embarrassed | shrink, look down-aside, touch neck | slow | half smile |
| Suspicious | head turn partial, eyes lead more | long holds | |

**Drunk.** Measured: shorter stride, slower, more sway, some wider steps or turned feet ([study](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9637089/), [sway](https://www.pubmed.gov/32800088) [search]); one study at 0.11% saw no significant gait difference ([PeerJ](https://doaj.org/article/f02fd2ad5dcb4558806499a5f1b4b68d) [search]). The comic drunk is exaggeration: pelvis and chest noise 0.2–0.6 Hz 3–10°, head lags 4–8 frames, late over-correction, heavy blinks, misses the glass once then succeeds with great care.

### 3.6 Building tension [mine]
Slow down, then stop. Sequence: activity → one person notices → others freeze one by one (4–10 frames apart) → breathing held → only eyes move → camera creeps in (2–5% over 2–4 s) → 0.5–2 s silence → release. Remove idles during the peak but keep eyes and breath.

### 3.7 Comic timing
- Take: ease into anticipation, pop into accent (example 4 frames + 7 at 24 fps; double-take head turns about 3 frames apart) ([School of Motion](https://www.schoolofmotion.com/blog/how-to-animate-character-takes) [search]).
- Hold strong poses so they read ([principles in games](https://www.gamedeveloper.com/production/the-12-principles-of-animation-in-video-games) [prior]).

| Beat [mine] | Length |
|---|---|
| Setup, readable and calm | 1–2 s |
| Tiny warning | 4–8 frames |
| Pause | 0.3–0.8 s |
| Punch | 2–5 frames |
| Hold on result | 0.6–1.5 s |
| Aftershock (last coin drops, slow blink to camera) | 0.5–1 s |

Rule of three: two normal, third breaks. One moving thing during the punch.

### 3.8 Groups [mine]
- Roles: startled, laughs, unaffected, looks away, leans in, one late.
- Delay = distance/facing order (4–8 frames) + random 0–6; holdout 0.8–2 s.
- Same clip needs different speed, mirror or start frame; better two or three variants.
- Gaze to event, then to each other or the player.
- Laughter: stagger onsets 0.1–0.6 s, different shoulder shake rates 3–6 Hz.

### 3.9 Errors

| Error | Cause | Script check | Eye check |
|---|---|---|---|
| Everyone in unison | shared clock | starts of unpaired characters differ ≥ 3 frames | thumbnail: waves of clones |
| Visible loop | one short clip | loop length; repeated fidget | watch 1 minute |
| Mannequin idle | no layers | no window > 6 frames with all joints still [prior] | |
| Floating weight shift | feet not locked | foot drift ≤ 10 mm [prior] | |
| Reaction before cause | wrong event time | onset ≥ cause frame (except anticipators) | |
| Every reaction maximal | no scale | intensity histogram | nothing feels special |
| Joke buried | camera or others moving | motion energy outside focal character during punch | where did you look? |
| Pose unreadable | arms against body | silhouette area ratio vs rest | black fill |

**Cheapest phone version:** one seated base, additive breathing, procedural head/eye look-at, 4 fidgets, 6 emotion poses (not clips) blended with springs; only the focal 2 characters get full clips.

---

## 4. Craft: twelve principles as game rules

Game reading: [Cooper on Game Developer](https://www.gamedeveloper.com/production/the-12-principles-of-animation-in-video-games) [prior]. Numbers [mine].

| Principle | Game example | Number | Script check | Eye check |
|---|---|---|---|---|
| Squash & stretch | dice landing, hop | volume kept: y = s, x = z = 1/√s; realistic ±5%, cartoon ±30%, 1–3 frames | scale product ≈ 1 | not rubbery |
| Anticipation | wind-up before slam | player 0–4 frames; enemy/NPC tell 10–30 | input-to-contact | can you react? |
| Staging | only the accused moves | one idea per beat | prop/face not occluded from camera | silhouette |
| Straight ahead / pose to pose | pose the slam; simulate the chain | 4–8 golden poses per 1.5 s | key count | |
| Follow-through, overlap | hat, belly, fingers trail | child peaks 1–4 frames after parent | angular speed peak order | parts stop together = fail |
| Slow in / out | reach and settle | see curves below | speed plot | |
| Arcs | hand to mouth | deviation < 10% of path, except straight jabs | arc fit | trails |
| Secondary action | tapping while listening | amplitude < 30% of main | | mute it |
| Timing | coin vs sack | light 4–8, medium 8–16, heavy 16–30 | duration table | weight felt? |
| Exaggeration | mocap punch | push extremes 10–30% (realistic), 50–100% (cartoon) | compare to source | side by side |
| Solid posing | contrapposto, line of action | no twinning; L/R offset 2–6 frames | pose difference | draw one curve |
| Appeal | clear eyes, distinct shapes | | | thumbnail recognition |

### Curves [mine]

| Situation | Curve |
|---|---|
| Move between two holds | ease in-out, slightly longer out |
| Strike into contact | ease-in only (accelerate), hard stop |
| Recoil from hit | ease-out only (fast start) |
| Settle | spring with 5–10% overshoot |
| Gravity | parabola, ease-in down, ease-out up |
| UI and cards | back-out or spring |
| Machines, comic robots | linear |

### Pose order [mine]
1. Story (golden) poses. 2. Extremes (farthest points, contacts, passing). 3. Breakdowns (define the arc and which part leads). 4. Spacing with in-betweens/curves. 5. Offsets per chain. 6. Holds with drift 0.5–2°. In Blender: constant interpolation while blocking; auto-clamped or vector handles on feet so Bezier cannot overshoot through the floor.

### Responsiveness limits
- 0.1 s feels instantaneous ([NN/g](https://www.nngroup.com/articles/response-times-3-important-limits/) [page], UI in general).
- Start [mine, at 60 fps]: input → visible change ≤ 2–3 frames (50 ms); → effect of a quick action ≤ 100–150 ms; heavy attack wind-up 250–500 ms with instant feedback on frame 1; non-cancelable lock ≤ 400 ms; menu transitions 150–300 ms.
- THE FINALS hides input delay with camera and anticipation [prior]. When the design number and the pretty curve disagree, keep the number and retime.

| Error | Cause | Check |
|---|---|---|
| Floaty | ease in-out on everything, over-filtering | impacts have speed peak at contact |
| Weightless | no anticipation or settle | pelvis dips before and after |
| Sluggish | anticipation on player input | input-to-motion log |
| Robotic | all channels keyed on same frames | keyframe time histogram |
| Over-bouncy | overshoot everywhere | overshoot only on loose parts |
| Twinning | mirrored poses | L/R comparison |

**Cheapest phone version:** tweens with the curve table and springs on root, head and props cover anticipation, squash, overshoot and follow-through without extra clips.

---

## 5. Camera and cinematics

No developer source gave mobile values for FOV, distance, height or lag (**not found**); table is [mine]. three.js `fov` is **vertical**.

| Setting | Landscape | Portrait |
|---|---|---|
| Third-person follow vertical FOV | 45–55° | 55–70° |
| Table/dialogue close framing | 30–40° | 40–50° |
| First-person world vertical FOV | 55–65° | 65–75° |
| First-person arms FOV | 40–55° | 45–60° |
| Follow distance (1.8 m hero) | 3–5 m | 4–6 m |
| Camera height above ground | 1.6–2.5 m, pitch −10…−20° | higher, pitch −15…−30° |
| Position half-life | 0.08–0.2 s | |
| Rotation half-life | 0.05–0.1 s | |
| Dead zone | 5–10% of screen | |
| Max automatic turn speed | ≤ 60–90°/s | |

A desk screen fills about 30° of the viewer's vision vertically while games render far wider, so match-to-reality is not a goal; restricting FOV during motion reduced sickness in VR studies ([search: [simulator sickness](https://arxiv.org/pdf/2205.07041.pdf)]). Keep FOV changes under 10° and slower than 0.3 s.

### Follow and collision [mine]
Critically damped, no overshoot ([formula](https://theorangeduck.com/page/spring-roll-call) [page]). Sphere-cast from target to camera; pull in immediately, ease out with 0.3–0.5 s half-life; fade characters nearer than 0.5 m; prefer sliding over jumping. Player intent wins over auto-framing ([Nesky](https://gdcvault.com/play/1020460/50-Camera) [search]).

### First-person
- Arms attached to the camera, drawn with their own FOV ([Unreal](https://dev.epicgames.com/documentation/en-us/unreal-engine/first-person-rendering), [Bevy](https://bevy.org/examples-webgpu/camera/first-person-view-model/) [search]); in three.js, a second camera and pass after clearing depth [mine].
- Sway: view model lags rotation and springs back, yaw > pitch > roll ([guide](https://mocaponline.com/blogs/mocap-news/first-person-animation-guide) [search]); start 1–2°, half-life 0.08 s [mine].
- Head bob [mine]: 1–2 cm vertical at step rate, off by default.
- Keep the centre ("combat corridor") clear ([Destiny talk](https://gdcvault.com/play/1022297/The-Art-of-First-Person) [search]); see also [Overwatch](https://gdcvault.com/play/1024319/Animation-Bootcamp-The-First-Person).

### Portrait framing [mine]
Stack in depth, not width; face in the upper third; hands and table in the middle; lower 25% and top safe area belong to UI and thumbs; horizontal FOV is tiny (55° vertical at 9:19.5 is about 27° horizontal), so seat opponents in an arc or cut between them.

### Cutscene shots [mine, ordinary film practice]

| Shot | Length |
|---|---|
| Establishing | 2–4 s |
| Line of dialogue | line + 0.3–0.5 s |
| Reaction | 0.8–1.5 s |
| Impact | hold 0.5–1 s after, do not cut on the hit |
| Insert (card, hand) | 0.7–1.2 s |
| Total uninterruptible | ≤ 3–5 s, skippable |

Cut on action or a look; keep the action line (180°); change angle ≥ 30° or size clearly. Push-in 2–8% across a tense hold.

### Shake, handheld, transitions
- Bevy values: trauma decay 0.5/s, exponent 2, max roll 10°, max offset 20 px, noise speed 20 ([source](https://docs.rs/bevy/0.17.3/src/2d_screen_shake/2d_screen_shake.rs.html) [page]). 3D phone start [mine]: 1–1.5°, 2–4 cm. Apply to a render-only offset.
- Handheld [mine]: noise 0.3–1 Hz, 0.2–0.5°, rotation only.
- To gameplay: blend position, rotation, FOV and pose; set the gameplay camera direction first ([Unreal](https://dev.epicgames.com/documentation/unreal-engine/blend-gameplay-animation-to-cinematic-animation-in-unreal-engine) [search]); 0.4–1 s ease in-out, control back at about 70% [mine].

### Comfort
Toggles or sliders for shake, bob, blur, sway; adjustable FOV; no forced camera motion without an off switch ([XAG 117](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/117) [page]). Honour `prefers-reduced-motion`; no horizon roll; no camera glued to an animated head bone [mine]. Numeric sickness thresholds: **not found**.

| Error | Cause | Script check | Eye check |
|---|---|---|---|
| Jitter | follow updated before target, or per-frame lerp | update order; same result at 30 and 120 fps | slow pan |
| Clipping wall or head | no sphere cast, near plane | distance to geometry > near | orbit corners |
| Nausea | fast auto turns, FOV pumps, bob | log angular speed and FOV delta | 5 minutes on phone |
| Face cropped in portrait | landscape framing | project head bounds into safe area at 9:16 and 9:19.5 | |
| Jump at handover | cameras differ | pose and camera delta at switch | |
| Lost focal point | busy move | focal joint in central 80% | |

**Cheapest phone version:** fixed or rail cameras with authored positions per moment, eased with half-life, one shake, one push-in. No post effects.

---

## 6. Feel

### 6.1 Impact scale [mine unless noted]

| Level | Hit-stop | Trauma | Camera kick | Particles | Haptic (Android) |
|---|---|---|---|---|---|
| Tap | 0 | 0 | 0 | 0–4 | 10 ms |
| Light | 30–60 ms | 0.15 | 0.3° | 4–8 | 15 ms |
| Medium | 80–100 ms | 0.35 | 0.6° | 8–16 | 30 ms |
| Heavy | 130–170 ms | 0.6 | 1° | 16–30 | 40-30-60 |
| Finisher | 200–300 ms + slow-mo 0.3× for 0.5 s | 0.8 | 1.5° + push-in | | 40-30-80 |

- Attacker and victim freeze equally, stronger hits longer ([Sakurai column](https://sourcegaming.info/2015/11/11/thoughts-on-hitstop-sakurais-famitsu-column-vol-490-1/) [page]); Smash is roughly `floor(damage × 0.65 + 6)` frames at 60 fps before multipliers ([SmashWiki](https://www.ssbwiki.com/Hitlag) [page, partial]).
- Shake the victim; horizontal grounded, vertical airborne; keep the hitbox still ([Sakurai video](https://www.youtube.com/watch?v=tycbMSjDDLg) [search]).
- Shake decay: trauma falls linearly (0.5/s in Bevy), felt shake is its square. For short hits use 1.5–3/s [mine].
- Freeze by time-scaling the two mixers; particles and UI continue [mine].
- Recoil: kick 1–3 frames, return 6–15 with a spring [mine].

### 6.2 Sound layers
Impacts are built as transient (contact), body (weight), tail (space); short tails of a few hundred ms for repeated sounds ([guides](https://violetrecording.com/how-to-make-impact-sounds/), [splice](https://splice.com/blog/design-weapon-sound-video-games/) [search]).

| Layer [mine] | Length |
|---|---|
| Transient click/crack | 5–30 ms |
| Body thud, 60–200 Hz (phones barely play below 150 Hz, so add 200–600 Hz knock) | 80–200 ms |
| Material (glass, wood, cloth) | 100–600 ms |
| Sweetener (comic squeak, coin) | offset 50–150 ms |
| Voice reaction | 60–200 ms after contact |

- Sync: noticeable when sound leads by > 45 ms or lags > 125 ms [prior].
- Web: `outputLatency` estimates device delay (Safari iOS 18.4+) ([web.dev](https://web.dev/articles/audio-output-latency) [search]). Audio must be unlocked by a user gesture and iOS silent switch may mute web audio; preload and decode; schedule on the audio clock; pause on hidden tab [mine].
- Variation [mine]: 3–6 samples, no immediate repeat, pitch ±5%, gain ±2 dB; cap simultaneous voices about 8–16.

### 6.3 Haptics
- Android design targets for platform primitives: click 12 ms (< 30), tick 5 ms (< 20), low tick 12 ms (< 30) ([AOSP](https://source.android.com/docs/core/interaction/haptics/haptics-constants-primitives) [page]). `navigator.vibrate` only gives on/off durations; many motors need 10–20 ms to be felt [mine].
- No iOS Safari vibration through 27.2 ([caniuse](https://caniuse.com/vibration) [page]); the switch-toggle trick is reported broken on newer iOS [search, conflicting]. Gamepad `playEffect` is not Baseline ([MDN](https://developer.mozilla.org/en-US/docs/Web/API/GamepadHapticActuator/playEffect) [page]).
- Guard with `'vibrate' in navigator`; needs prior user interaction in Chrome [mine]; toggle in settings.

### 6.4 Input windows
Celeste forgives early presses and late jumps ([Thorson](https://maddymakesgames.com/articles/celeste_and_forgiveness/index.html) [page]; about 5 frames coyote [search]).

| Window at 60 fps [mine] | Frames |
|---|---|
| Buffer before an action is allowed | 6–10 |
| Coyote | 5–6 |
| Attack cancel opens | at or just after contact |
| Perfect-timing window | 4–8 (casual 10–15) |
| Online party "simultaneous" tolerance | 150–300 ms, server decides |

Keep windows as data beside the clip: `{"cancelFrom":14,"into":["dodge","attack2"]}`. Clear buffers on state change; one press = one action.

### 6.5 Where exaggeration breaks [mine]
Long freezes feel like lag (especially online); constant shake hides aim and causes sickness; flashes over 3 per second are a seizure risk (keep flashes single and dim); particles covering faces; identical sound stacking clips; every button "juicy" so nothing is; slow-mo that takes control away; comedy squash on a realistic character.

| Error | Cause | Script check | Eye check |
|---|---|---|---|
| Mushy hit | effects on different frames | log visual, sound, shake times within 1 frame | frame-step a phone recording |
| Freeze feels like a hitch | no shake or particles during it | something still moves | |
| Silent first hit | audio locked | unlock test | |
| Dropped input | no buffer | press log vs action log | |
| Double action | buffer not cleared | | |
| Motion sickness | stacked shakes | trauma clamped ≤ 1 | |

**Cheapest phone version:** hit-stop + squash + one sound with pitch variation + trauma shake. These four cost almost nothing.

---

## 7. Secondary motion and environment

Bake what the player cannot affect, simulate cheaply what reacts, fake in the shader what is small or many [mine].

### 7.1 Spring values [mine]
Smoothing: `1 - 2^(-dt/halfLife)` ([page](https://theorangeduck.com/page/spring-roll-call)). For oscillating parts use frequency f and damping ratio ζ; fixed 60 Hz step, clamp dt, reset on teleport.

| Part | f (Hz) | ζ | Lag |
|---|---|---|---|
| Short hair, ears | 3–5 | 0.3–0.5 | 1–3 frames |
| Long hair, tail | 1.5–3 | 0.25–0.4 | 3–6 per chain |
| Belly, chest, cheeks | 2.5–4 | 0.3–0.5 | 2 |
| Earring, pendant | 2–3 | 0.1–0.2 | swings freely, damp by body contact |
| Belt, pouch, holster | 3–6 | 0.6–0.8 | 1 |
| Coat tail | 1–2 | 0.5–0.7 | 3–5 |
| Hanging lamp/sign | pendulum: T = 2π√(L/g), 1 m ≈ 2.0 s | 0.02–0.08 | physics |

### 7.2 Cloth and hair options [mine]

| Method | Cost | Reacts | Use |
|---|---|---|---|
| Rigid / painted on | free | no | most clothing |
| 2–4 spring bone chains ([three-vrm spring bone](https://github.com/pixiv/three-vrm), MIT ([licence](https://raw.githubusercontent.com/pixiv/three-vrm/dev/LICENSE) [page])) | low | yes | hair, tails, straps |
| Baked into the clip | low, fixed | no | hero moments |
| Baked vertex animation | memory | no | flags, curtains in background |
| Vertex shader sine/noise | very low | wind only | flags, leaves |
| Verlet grid ([Jakobsen](https://www.cs.cmu.edu/afs/cs/academic/class/15462-s13/www/lec_slides/Jakobsen.pdf) [page]) | medium | yes | one feature cloth, 10×10, 2–4 iterations |

Rope and chain: 8–24 points, distance constraints, push-out collision, stretch ≤ 5%.

### 7.3 Liquids, paper, money
- Glass liquid: a level plane kept world-horizontal, tilted by an under-damped spring with the glass's acceleration; ζ 0.05–0.15; wave tilt ≤ 15–20°. Slosh frequency in a cylinder follows ω² = (1.84g/R)·tanh(1.84h/R): a 4 cm radius glass is about 3.4 Hz [mine, textbook formula from memory]. Foam and 2–3 droplets sell it; no fluid sim.
- Card: rigid plane with 1–2 bend bones; flick has spin; lands with a short slide (100–300 ms) and random 1–5° yaw.
- Banknote: 3–5 bone strip; flutters: side-to-side 1–2 Hz, fall 0.3–1 m/s, rotating; settles flat with small curl. Pool 30–60 instances.
- Coins: parabola, spin, one or two bounces (restitution 0.3–0.5), ring and settle with faster wobble.
- Stacks: move as a block with 1–2 frame shear per layer.

### 7.4 Breaking

| Material | Behaviour | Cheap method |
|---|---|---|
| Glass | instant; shards follow the blow; bright, high sound | pre-fractured swap on contact frame [prior]; 10–30 pieces |
| Wood | splinters along grain, few long pieces, hinge before detaching | 3–8 authored pieces, dull crack |
| Wall/plaster | chunks fall down, dust lingers | decal hole + 5–10 chunks + dust sprites |
| Ceramic | angular medium pieces, little bounce | 6–15 |
| Furniture | legs and boards separate, clatter | 4–8 rigid pieces, one bounce |

Pieces fade or sleep after 1.5–3 s; pool them; heavy parts fall first; no perfectly equal shards [mine].

### 7.5 Doors, wind, dust, light, ambient [mine]
- Door: angle + spring; hand arrives first; stop with small bounce (5–10% back); creak pitch follows speed.
- Wind: one global gust signal (slow noise 0.1–0.3 Hz plus flutter 2–4 Hz) drives foliage, flags, lamps together. Vertex bending scaled by height with per-vertex weights and instancing ([GPU Gems 3 ch.16](https://developer.nvidia.com/gpugems/GPUGems3/gpugems3_ch16.html) [search]).
- Dust: 20–60 motes in a light cone, 1–3 cm/s drift; footfall/slam puffs 0.4–1 s.
- Light: swinging lamp moves the light with the mesh (one dynamic light only); flicker is rare bursts, never strobe.
- Life: flies, birds, a background character who scratches every 20 s, clock hand, smoke card.

| Error | Cause | Script check | Eye check |
|---|---|---|---|
| Jelly forever | damping too low | amplitude < 10% within 1–2 s | stop abruptly |
| Stiff helmet hair | too high f/ζ | tip lag > 0 | head shake |
| Through body | no collider | capsule penetration | sit, bend, run |
| Explosion after tab switch | large dt | dt clamp test | |
| Differs by frame rate | per-frame factor | compare 30/120 fps | |
| Level tilts with glass | liquid parented | surface normal ≈ up at rest | |
| Same wind phase | shared time | offset by world position | |
| Shards vanish in view | short lifetime | | |

**Cheapest phone version:** springs on 2–6 bones per focal character, shader wind, pooled instanced debris, no cloth simulation.

---

## 8. Styles

Hours per style: **not found** (no source gave comparable figures). Effort is relative, card game = 1 [mine]. All rows [mine] except the notes below.

| Style | Animation fps | Poses per 1 s action | Effort | Solo | Phone load | Hides weak motion |
|---|---|---|---|---|---|---|
| Card, board, dice | 60 tweened | 2–3 targets | 1 | very high | very low | **best** |
| Bean/puppet party characters | 60 procedural | 2–4 | 1.5 | very high | low | very good |
| Sprite frames | 8–15 | 6–12 drawings | 3 (art) | medium | texture memory | good |
| 2D skeletal | 30–60 | 3–5 keys | 2 | high | low | good front/side |
| Stop-motion look | 10–15 | 8–12 | 3 | high | low-medium | good |
| Low-poly 3D, mitten hands | 30 | 3–6 keys | 3 | high | medium | very good; **recommended** |
| Stepped toon 3D | 8–15 poses, camera 60 | 8–12 authored | 6 | medium | medium | partial |
| Stylised 3D, full face and hands | 30–60 | mocap or many | 8 | medium-low | high | moderate |
| Realistic | 60 | mocap + cleanup | 15+ | low | high | none |

- **Cards/board:** lift, tilt toward motion, shadow grows with height; travel 0.25–0.5 s on an arc; overshoot 5–10%; deal stagger 40–80 ms; reactions on the avatar frame or table. Tilt-and-spring feel as in Balatro ([unofficial breakdown](https://blakecrosley.com/guides/design/balatro) [search]); Hearthstone aimed for physical-feeling cards ([talk](https://gdcvault.com/play/1020615/The-Art-of-Hearthstone-Playing) [search]).
- **Guilty Gear Xrd:** removes what reads as 3D, keys pose by pose without in-betweens, custom cel shading, 400–600 bones ([GDC](https://gdcvault.com/play/1022031/GuiltyGearXrd-s-Art-Style-The), [Famitsu](https://www.famitsu.com/news/201503/08073525.html) [search]). Expensive.
- **Spider-Verse:** twos for Miles, ones for Peter as character; camera on ones; hair and cloth on ones; twos is not half the work ([Gizmodo](https://gizmodo.com/how-spider-man-into-the-spider-verses-technical-wizard-1831179866) [search]).
- **Stepped in three.js** [mine]: `t = floor(t*12)/12` for the pose only; root motion, camera and contacts at full rate or feet slide.
- **2D runtimes:** [Spine](https://esotericsoftware.com/spine-purchase) Professional USD 379 shown (list 449); Enterprise above USD 500k revenue; shipping the runtime needs an editor licence ([terms](https://esotericsoftware.com/spine-runtimes-license), 2026-11-14) [page]. [Rive](https://rive.app/pricing): free with splash on export, USD 9/seat/month removes it [page]; runtimes MIT [search].

| Error | Style | Cause | Check |
|---|---|---|---|
| Looks like dropped frames | stepped | stepping camera or root too | only pose stepped |
| Paper-doll joints | 2D | hard cuts at joints | rotate to extremes |
| Sprite jitter | sprites | inconsistent pivot/scale | overlay frames |
| Style mix | any | smooth UI, choppy characters without intent | watch together |
| Boiling identity | AI-drawn frames | model drift | flip through |

**Cheapest phone version:** puppet or card style with springs; for 3D, one skeleton and shared clips.

---

## 9. Production

### 9.1 Skeleton and names [mine]
`root, hips, spine_01..03, neck, head, jaw, eye.L/R, lid_up.L/R (opt), brow.L/R (opt), shoulder.L/R, upperarm, upperarm_twist, forearm, forearm_twist, hand, thumb_01..03, index_01..03, middle_01..03, ring_01..03, pinky_01..03 (each .L/R), thigh, shin, foot, toe (.L/R)`; sockets `socket_hand.R/L, socket_head, socket_mouth, aim_gaze`. Mitten tier: `finger_01..02, thumb_01`. Keep `.L/.R` consistent; decide at the start because glTF and three.js name sanitising can alter dots (verify on export).

### 9.2 Controls (not exported)
IK target + pole per hand and foot, foot roll, FK/IK switch per arm, gaze target, head space switch (world/body), hand-pose and curl properties, spread, breathing property. Bake to deform bones before export [prior].

Twist: one forearm twist bone at 50% as minimum, two at 33/66% for close-ups; one upper-arm twist (see [hands.md](hands.md)).

Ready-made: Rigify (generated rigs are yours; scripts need GPL-compatible licence if distributed, developer's forum statement [search](https://blenderartists.org/t/rigify-can-i-sell-products-if-i-use-it-to-generate-my-rigs/654042)); its hierarchy needs cleanup for games ([Sanitize Rigify](https://twenty-bear-aces.itch.io/sanitize-rigify) [search]). A small own generator script is often easier for an agent to debug [mine].

### 9.3 Naming
`char_context_action_variant_dir`, e.g. `pig_sit_slam_b_L`; sidecar JSON: fps, frames, loop, events, contacts, cancel, source, licence.

### 9.4 Minimum clip lists per character [mine]

| Game type | Minimum |
|---|---|
| Card/table party | idle 2, breathe (add.), fidget 4, look 3, talk 3, think, play card, draw, take money, happy, smug, laugh 2, shock, angry, sad, win, lose, accuse/point, hit reaction 2, drunk idle (~28) |
| Social hub / walking party | idle 2, walk, run, turn 2, jump (start/air/land), sit, stand, wave, cheer, sad, shock, carry, pick up, throw (~18) |
| Brawler | idle, walk 4 dir, dash, jab, heavy, kick, block, hit 3, knockdown, get up, win, lose (~20) |
| Narrative / dialogue | idle 4 (per mood), talk gestures 8, nods 3, listen 2, emotion poses 8, sit/stand, give/take (~28) |
| Card/board without bodies | portrait: blink, idle, 6 emotions, talk (~9) |

Locomotion and combat depth is the companion report's.

### 9.5 Stage gates [mine]

| Gate | Deliverable | Pass when |
|---|---|---|
| 0 Brief | intent, duration, camera, contacts | one sentence states the joke |
| 1 Reference | video or notes with key frame numbers | key poses named |
| 2 Blocking (stepped) | golden poses, contact sheet from game camera | reads in silhouette; user sees it if risky |
| 3 Splining | arcs, spacing, contacts | feet and contact checks pass |
| 4 Polish | overlap, hands, face, gaze | error tables pass |
| 5 Engine | GLB, events | Blender vs game ≤ 5 mm, 2° [prior] |
| 6 Phone | recording | frame rate and read at real size |

Never polish a blocking that does not read.

### 9.6 Review
Contact sheet (8–12 frames, game camera + side), silhouette sheet, trails, MP4 at 100% and 25%. Describe each frame in words before judging; list defects, fix the largest first; a second agent reviews blind and names the emotion; the user judges the video [mine].

Added automated checks [mine]: loop seam ≤ 1° / 5 mm; fps and naming; frozen face/finger channels; simultaneity; hand/prop screen size; near-plane cuts; input-to-pose ≤ 100 ms; asset without licence record; clip-to-clip transition foot slide; triangles/bones/morphs over budget.

### 9.7 Budgets [mine; three.js figures noted]

| Item | Start |
|---|---|
| Frame rate | 60 target, 30 floor on a mid phone |
| Draw calls | ≤ 100 (second-hand guide figure [search](https://www.utsubo.com/blog/threejs-best-practices-100-tips)) |
| Triangles on screen | ≤ 100–150k; character 5–15k |
| Characters animating | ≤ 8 |
| Deform bones | 30–65 |
| Influences | 4 |
| Morphs per head | ≤ 20 |
| Textures | 1024² per character, KTX2 |
| Character GLB | ≤ 1–2 MB; clips per scene ≤ 1 MB; first load ≤ 5 MB |
| One clip | tens of KB at 65 bones, 1.5 s [prior] |
| Pixel ratio | ≤ 1.5–2 |
| Far character update | 15 Hz |

gltfpack resamples to 30 Hz by default [prior]; check morph tracks and events survive.

### 9.8 Different heights [mine]
Same bone names and rest pose; rotations copied relative to rest; hip translation scaled by leg or seat height; contacts re-solved per body in Blender and re-baked; keep proportion classes (small, medium, large), one contact variant each; props at sockets, table height handled by hips and spine before arms [method partly prior]. Additive posture layers give personality.

| Error | Cause | Check |
|---|---|---|
| Twisted limbs | bone roll differs | axis test pose per character |
| Sliding after retarget | leg length | foot speed |
| Hands miss props | arm length | contact distance per body |
| Missing tracks | unmoving bones skipped | track per deform bone [prior] |
| Size blow-up | 60 fps + all morphs | size report |

**Cheapest phone version:** one shared skeleton, shared clip file, per-character mesh and posture offsets.

---

## 10. Tools

"4 GB GPU" means an ordinary PC with such a card; nothing was installed or tested, so fit is judgement [mine]. Re-read licences on use. Hand-specific tools are in [hands.md](hands.md).

| Tool | Does | Limit | Price | Commercial | 4 GB GPU |
|---|---|---|---|---|---|
| [MediaPipe Face](https://developers.google.com/edge/mediapipe/solutions/vision/face_landmarker/python) | 52 blendshapes from video | noisy, no head of hair/tongue detail | free | Apache 2.0 ([card](https://storage.googleapis.com/mediapipe-assets/Model%20Card%20Blendshape%20V2.pdf)) [search]; repo [page] | yes, light |
| [Rhubarb](https://github.com/DanielSWolf/rhubarb-lip-sync) | offline lip sync | 9 shapes; English-oriented recogniser [mine] | free | MIT [page] | yes |
| [HeadAudio](https://github.com/met4citizen/HeadAudio), [wawa](https://github.com/wass08/wawa-lipsync) | live lip sync | approximate | free | MIT [page] | runs in browser |
| [TalkingHead](https://github.com/met4citizen/TalkingHead) | web talking avatar | needs Mixamo-style rig + visemes; default TTS is paid cloud [page] | code free | licence not read | yes |
| [Audio2Face-3D](https://huggingface.co/nvidia/Audio2Face-3D-v3.0) | audio to face animation | NIM terms differ [search] | free model | NVIDIA Open Model License [page] | no model on PC; rent |
| [UniRig](https://github.com/VAST-AI-Research/UniRig) | auto skeleton and weights | needs checking by hand | free | MIT code; [weights](https://huggingface.co/VAST-AI/UniRig) mit [page] | no; rent |
| [Faceit](https://superhivemarket.com/products/faceit) | builds 52 ARKit shape keys | paid add-on | not read | GPL add-on [page] | yes |
| [Auto-Rig Pro](https://superhivemarket.com/products/auto-rig-pro) | rig and export | paid | not read | GPL [page] | yes |
| [Cascadeur](https://cascadeur.com/plans) | AI-assisted keyframing, physics | free exports `.casc` only | Indie shown TRY 288/month billed yearly (Turkish pricing) [page] | Indie under USD 100k/yr; free is non-commercial [page] | likely yes |
| [Uthana](https://uthana.com/pricing) | text/video to motion | subscriptions reportedly closed [search] | per second | paid use commercial [page]; free non-commercial [search] | cloud |
| [Meshy](https://www.meshy.ai/) | model, rig, clips | quality varies | free tier | free = CC BY 4.0 credit [search; page refused] | cloud |
| [Tripo](https://www.tripo3d.ai/pricing) | model, rig, clips | | paid for rights | free = public, non-commercial [page] | cloud |
| [Quaternius UAL2](https://quaternius.com/packs/universalanimationlibrary2.html) | 130+ clips | stylised; only part free (not checked) | free part | CC0 [page] | yes |
| [Kenney](https://kenney.nl/support) | low-poly assets | few animations | free | CC0 [page] | yes |
| [three-vrm](https://github.com/pixiv/three-vrm) | spring bones, avatars | VRM-oriented | free | MIT [page] | yes |

Motion-capture and video-to-motion models are covered by the skill. **Traps:** MANO ([licence](https://mano.is.tue.mpg.de/license.html)) and [WiLoR](https://raw.githubusercontent.com/rolpotamias/WiLoR/main/license.txt) are non-commercial [page]; "free plan" often means non-commercial.

| Error | Check |
|---|---|
| Repo MIT but model or dependency is not | read model card and dependency list |
| Rights assumed from a price page | save the licence text and date with the asset |

---

## 11. Learning sources

| Source | Question it answers | Free? |
|---|---|---|
| [Game Anim blog](https://www.gameanim.com/) (Cooper) | what studios do; talk index | yes; his book is paid |
| [12 principles in video games](https://www.gamedeveloper.com/production/the-12-principles-of-animation-in-video-games) | how principles change under player control | yes |
| Williams, *Animator's Survival Kit* | walks, timing, spacing | paid |
| Thomas & Johnston, *The Illusion of Life* | where the principles come from | paid |
| [Rosen: indie procedural animation](https://gamedeveloper.com/design/video-an-indie-approach-to-procedural-animation) | few keys plus code, solo scale | yes |
| [Eiserloh: camera math](https://gdcvault.com/play/1023146/Math-for-Game-Programmers-Juicing) | shake and framing formulas | access not confirmed |
| [Holden: Spring-It-On](https://theorangeduck.com/page/spring-roll-call) | smoothing and springs that survive frame rate | yes |
| [Nesky: 50 camera mistakes](https://gdcvault.com/play/1020460/50-Camera) | follow-camera failures | access not confirmed |
| [Destiny](https://gdcvault.com/play/1022297/The-Art-of-First-Person), [Overwatch](https://gdcvault.com/play/1024319/Animation-Bootcamp-The-First-Person) first-person talks | what makes hands and arms read in first person | GDC says talks to 2015 are free [search]; later ones may be on YouTube |
| [Guilty Gear Xrd talk](https://gdcvault.com/play/1022031/GuiltyGearXrd-s-Art-Style-The) | how to make 3D look drawn | as above |
| [Sakurai on Creating Games](https://www.youtube.com/@sora_sakurai_en) | hit-stop, poses, effects in short videos | yes |
| [Juice it or lose it](https://www.youtube.com/watch?v=Fy0aCDmgnxg), [Art of screenshake](https://www.youtube.com/watch?v=AJdEqssNZ-U) | cheap feel layers | yes (first URL from memory) |
| [New Frame Plus](https://www.youtube.com/@NewFramePlus) | why specific game animation works | yes |
| [Sakugabooru](https://www.sakugabooru.com/) | frame-by-frame timing and smears | yes; copyrighted clips, study only |
| [Thorson: forgiveness](https://maddymakesgames.com/articles/celeste_and_forgiveness/index.html) | why controls feel kind | yes |
| [XAG 117](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/117) | what to make optional | yes |
| [Handcraft article](https://tympanus.net/codrops/?p=131559) | how hand contact is authored and audited | yes |
| [JALI paper](https://dgp.toronto.edu/~elf/JALISIG16.pdf) | lip-sync rules | yes |

Reference habit [mine]: per action keep source link, key frame numbers and observations; store numbers, not copied footage.

---

## Not verified

- ARC Raiders player animation/face methods: no developer source.
- GDC talks were not watched.
- "Eyes Alive" paper not opened (TLS error).
- [search] items: blink timing, saccade fit, fixation, swallow, pupil, smile, uncanny upper face, drunk and emotion gait, turn-taking, crowd clones, stepped-style production facts.
- **Not found:** loop-detection time, pupil arousal response, lid-follow ratio, mobile camera values, sickness thresholds, per-style production hours, comic and group timing from developers.
- Every threshold, budget, spring value, impact table, clip list and effort ratio marked [mine] is a starting proposal. The slosh and pendulum formulas are textbook physics quoted from memory.
- Licences not read: TalkingHead, Faceit/Auto-Rig Pro prices, Meshy page, Audio2Face container, MediaPipe model cards.
- Nothing tested in Blender, three.js or on a phone. Not legal advice.
