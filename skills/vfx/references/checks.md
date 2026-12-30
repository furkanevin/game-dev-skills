# Checks: see it, measure it, test it

An effect is judged in motion, at real size, in the real place, more than once. A single picture proves nothing.

## Order
1. **Watch** it at normal speed in the game, ten times, without notes. Then once muted, once only listening.
2. **Strip**: 8–12 frames with times. Contact, fastest growth, peak, half gone, last trace.
3. **Curves and maps** (tools below).
4. **Changing light:** measure lit and shadowed spots separately, as finally shown on screen, and note the averaging time; the mean of the whole picture hides both.
5. **Turn off** each layer; then only the surroundings; then everything.
6. **Bad places**: brightest and darkest ground, patterned ground, against the sun, from above, from behind, very near, very far, on a slope.
7. **Bad moments**: interrupted, twice in 0.1 s, ten at once, object gone, camera cut, pause, slow motion, 20 frames per second, first use, ten minutes of standing there.
8. **Comfort and weak device.**
9. **Stranger.**

## Maps and what they show
**Strip.** Tells whether the phases differ. *Wrong:* neighbours look like enlarged copies; the largest picture is also the brightest and the longest; nothing remains.

**Curves over time.** Share of the picture that changes, brightness, share of the *target* that is covered. *Read:* steep start, slow end, not all peaks at the same moment. Calm effects: low and uneven, without counted rhythm. *Wrong:* a round hill (balloon), a plateau that ends suddenly, a comb (strobe).

**When map.** Colour = moment of strongest change. *Read:* a path from the source to the outside. *Wrong:* one colour everywhere (all at once); patches without order.

**How long map.** *Wrong:* longest exactly over face, target, card text or way out.

**Danger map.** Real area against drawn area, for each moment. Magenta missed, cyan too much, white right. Count both; a slim corridor hides in a good average. Also compare times: seen, understood, active, over, visible until.

**Layer sheet.** Each layer alone and missing. What changes nothing goes out. A sound or second sign for people who miss the first is *not* superfluous.

**Movement alone.** The effect as a white shape on black, moving, without colour, light and place. Ask what it is. Do this *before* any texture: a wrong movement cannot be painted over, and it is what players feel first even when they praise the texture.

**Time slice.** One line of pixels from every frame, stacked under each other: a picture with place across and time downwards. In an engine or browser: step the effect 200 times by 1/30 s and copy the line to a second canvas each time. `scripts/effect_check.py` writes `slice.png` for every capture (left: place across, time down; right: height, time across), a table of how much of the shape is still the same after 33 to 400 ms, and asks when a shape only swings or slides. Tried on known movements **(T)**: swinging blades, a sliding pattern and a sine wall are asked about; streaming fire is not, and a pulsing disc is not either, so *breathing in place* you must see yourself. Parallel slanted stripes: a travelling wave. A zigzag: swinging. Even repetition: a cycle one will learn. Streaks in the direction of the material, unequal and ending: flow.

**Value test.** Grey, 160 pixels wide, squinted. Which form is left? That one tells the story, whether you wanted it or not.

**Overdraw map.** How often is each pixel painted: see [performance.md](performance.md).

**Wind strip.** [making/wind-and-small-life.md](making/wind-and-small-life.md).

**Loop.** Three cycles. Follow *one* feature across the seam. Same difference at the seam as between neighbours, also in speed and direction. Then ask when you began to recognise the cycle.

**Two causes.** Write two explanations before repairing, and a test that tells them apart. "Outside yet hit": the edge is wrong, or it is drawn one moment late? A repair counts only when the old recording shows the fault and the new one, same seed, does not.

## The two tools
`scripts/effect_capture.mjs` records an effect frame by frame with fixed time steps in a hidden Chrome (Node, no packages; it finds an installed Chrome or Edge). `scripts/effect_check.py` turns the frames into the maps above (Python, Pillow, NumPy). They **ask questions with a number and a time**; they do not judge beauty.

The test page exposes:
```js
window.fxLab = {
  duration: 2.5, warmup: 0.5, loop: 2.0,      // loop only if it repeats
  views: ['play'], layers: ['core', 'smoke'], targets: ['face'], danger: true,
  reset(seed) {}, step(dt) {}, render() {},    // own time and own random numbers
  setView(name) {}, setEffect(on) {}, setLayer(name, on) {},  // hide while DRAWING, simulation goes on
  targetMask(name) {}, drawDanger(t) {},       // white on black, from the RULE, not from the picture
};
```
```bash
node scripts/effect_capture.mjs page.html 800x450 out/fire --fps 60      # run in the folder that holds page and assets
python scripts/effect_check.py out/fire/play [--before out/old/play]
python scripts/effect_check.py --frames folder_of_pngs --fps 60 [--without background] [--loop 2.0]
```
The last form works for every engine and for screen recordings with a camera at rest.

| File | Look for |
|---|---|
| `report.md` | Questions, largest first. Start here, then *look* |
| `strip.png` | Phases, grey and small versions |
| `curves.png` | Size, brightness, covered target, growth |
| `when.png`, `how_long.png`, `path.png` | Order, what stays, travel. Lower and upper smoke moving together = glued on |
| `layers.png` | Each layer alone, and what is missing without it |
| `danger.png` | Magenta missed, cyan too much, amber still shown after the end |
| `before_diff.png` | Old against new, same seed |

**What it found (T).** Twelve planted faults of its builder and, planted by somebody else, a circle moved aside (22 % missed), one drawn too large (64 % extra) and a light at 4.5 changes per second; at 2 per second it rightly stayed quiet. A dropout of a single frame was missed at first; after a repair it is reported with time and frame.

**Limits.** Only what the camera sees: rain *behind* a porch counts as rain under it, a high column as area outside a flat circle. It cannot know that a flame *should* move with the torch, so read such a question as a question. No sound, no frame rate, no moving camera without the background pass. The flash screen looks at small regions of ordinary screens and counts rather too much than too little; silence is **no safety certificate**. An ugly effect can pass without any question.

## Seen → cause → test → repair
Repairs for a material are in its own file. Here: faults of every kind.

| Seen | Likely cause | Test | Repair |
|---|---|---|---|
| Cheap, "bought" | Default round particles, everything glows | Black silhouette | Own drawing, one leading shape, cover instead of add |
| Pasted on | No light from the scene, no contact, no answer | Hide the core, look at surroundings | Light, hidden root, residue, wind |
| Does not belong to the game | Finer, softer or smoother than the figures | Side by side, grey | [styles.md](styles.md) contract |
| Weak | No resistance, no silence, wrong direction | Effect off: does the pose stop? | Pose, target answer, sound, then light |
| Late | Waits for loading, clip, network | Time from event to first frame | Prepare, bind to event, quick preliminary sign |
| Like a balloon | Even growth | Curve | 70–80 % of the size in the first quarter |
| Ends abruptly | One life, only fade | Last 10 frames | Tear, unequal lives, something stays |
| Hangs around | Decay too long, tail too dense | How long map | Core out first, open the view |
| Mush | All peaks together, equal contrast | Grey, small | Lead, stagger, leave gaps |
| Restless though calm | Many clocks without cause | What called me? | One cause, one resting area |
| Boring though calm | One loop, no history | Five minutes | Changes in minutes, incidents with a cause |
| Swings or sloshes; feels like grass, flag, water in a tube | Movement made from sines, material comes back | White shape on black; time slice | Material travels through and leaves; irregular births: [fire](making/fire.md) |
| Repeats | Same picture, same phase | Ten side by side | Starts, mirrors, variants; not random colours |
| All in step | Same seed or global clock | Two sources | Own phase; common *wind* stays common |
| Covers the face, text, way | Centred, large | Target curve | Aside, behind, hole in the middle, shorter |
| Danger unclear | Decoration larger than the rule | Danger map | One true edge, decoration inside |
| Whose is it? | Only colour | Grey, hide the caster | Shape for owner, border for side |
| Looks like success, was none | Bound to the clip | Miss, full bag, block | Start from the result |
| Invisible on sand | Bright on bright | Five grounds | Two-tone edge, dark backing, other value |
| Burns out | Added on bright, bloom | Bloom off, at noon | Cover, lower values |
| Dark or light fringe | Alpha multiplied wrongly | Red on chessboard | One convention, fill colour outwards |
| Hard cut at walls | Card meets surface | Turn camera | Depth fade, solid contact stays |
| Paper cards visible | Turning, near, from above | Orbit | Face camera, fade near, mesh |
| Order jumps | Sorting by centres | Slow orbit | Split, order, fewer layers |
| Vanishes at the edge | Wrong bounds | Turn slowly away | Bounds |
| Line across the level | Trail or reused particle keeps old place | Teleport | Clear values, cut strip |
| Follows the hand | Parented | Turn source | World space from birth |
| Runs in pause | Own clock | Pause | Game's time |
| Different at 30 and 144 | Per frame instead of per second | Fixed 30, 60, 144 | Seconds, metres |
| Jumps after tab change | Huge time step | Hide 60 s | Limit step |
| First time stutters | Shader, picture, memory | Reload, record | Prepare in loading |
| Slow in crowds | Overdraw | Half canvas | Trim, half resolution, join events |
| Strobe | Light follows small parts | Flash screen | One smooth value |
| Shake without end | Offsets add up | Resting crosshair | Return to a fixed base |
| Important sign missing at "low" | Quality removes the wrong thing | Lowest of everything | "Never leaves" list |

## Questions for a stranger
Do not say what it is. After one viewing:
1. What happened, and to whom? 2. Where did it come from? 3. What is it made of? 4. How heavy, how hot, how wet? 5. Where would you stand now? Is it over? 6. Did you have to do something? 7. What was in the way? 8. What do you remember of it?
For calm places: 9. Would you stay here? What called you without reason? 10. How strong is the wind?
Record wrong answers with the frame at which they arose. Repair *that* frame.

## Score
Each 0–10; the **lowest** decides. Rows that do not apply (no rules, no danger: "True and fair") are left out with a word why. Below 8: every *observed fault* goes back to the step in which it arose. Working alone, take off the uncertainty at the end; it is no reason for endless rounds. Before scoring write three faults; whoever finds none has not looked. Judge at full size: small strips forgive everything.

| | 10 means | 5 means |
|---|---|---|
| Right for this game | Clearly made for this kind of game and its lane | Could be from a pack |
| Timing | Clear phases, contact exact, open end | Grows and fades |
| Shape and value | One leader, readable small, on every ground | Bright patch |
| Cause and material | One believes heat, weight, wetness | Generic dots |
| Bound to the world | Surroundings alone would tell it | Stands before the picture |
| Style | Same hand as the figures | Clearly different edge or detail |
| True and fair (if it matters) | Area, moment, owner, result right | Roughly |
| Repetition | Still good the hundredth time | Annoying or countable |
| Comfort and speed | Options kept, screen passed, measured on the weak device | Not checked |

**Honesty:** say what was watched moving, what only as frames, on which device, by whom. No second pair of eyes: "own, unconfirmed".
