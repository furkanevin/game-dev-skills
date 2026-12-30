# Fire

Read first: what is this fire *for*? [kind-of-game.md](../kind-of-game.md) In which lane does the game look: realistic, stylised, drawn? [styles.md](../styles.md) Movement below holds for all; shape, colour and darkness change. Here is how it works and how to build it.

## What happens
Fuel gives off gas (a wick feeds melted wax, wood breathes out gas between the logs). The gas burns where it meets air; tiny glowing soot particles give the yellow. Hot gas rises, pulls air in from the sides, narrows, tears off at the top. So a flame is **not a thing but a place** through which new material keeps passing: the foot stays, the body flows, the tips leave.

That gives the five signs of true fire:
1. **A fixed, partly hidden foot** on real fuel, with dark gaps.
2. **Notches that travel upwards** from the edge and finally cut off a tip. This is the movement one sees, not wobbling.
3. **Few large tongues, uneven;** they take turns.
4. **Bright inside, but not white everywhere;** the edge thinner and redder, nearly clear or bluish at the root of clean flames.
5. **Neighbours that answer:** light on the near side of the logs, moving air, soot, sparks when something *breaks*.

**Size decides speed.** Little flames flick, great ones roll. "Breathing" of a big open fire: about 1.5 / √width per second **(S)**: 1 m → 1.5, 4 m → 0.75. A single candle in still air hardly moves **(S)**; making every candle tremble is the most common mistake.

## Build it
1. **Source.** Mark the real area on wick, gap or ring. Put something in front of it (log, grate, pot). Fasten only this foot to a moving torch.
2. **Silhouette in one flat colour.** Broad foot, 2–3 tongues of different height, 1–2 dark bites. Compare small and black: does it look like fire, or a crown or a tulip?
3. **Movement.** Choose:
   - *Drawn:* 4–8 drawings. Drawing 1 bulge at the foot, 2 it lifts, 3 neck narrows, 4 tip is free while the next bulge starts. Alternate the side that breaks.
   - *Shader on a simple surface:* noise scrolls upwards, a second slow noise shifts it; **threshold** rises with height so that holes grow towards the tip; rounded side mask. The character comes from the choice of noise: change that before rebuilding the shape. Klemen Lozar built a cartoon flame like this from one noise picture **(S)**.
   - *Rendered sheets:* from simulation, several starting points, lit data separate from heat (see [craft.md](../craft.md)).
   - **Fill the bed.** The burning body covers about 60–80 % of the width of the ember bed at its foot, and is 1–1.5 times as high as wide for a lively camp fire, lower for embers.
   - **Depth.** At least three bodies at different depth between the logs, one in front of a log and one behind, joined at the foot. From the side they must not collapse into a line.
4. **Layers,** each switchable: body, small hot core, dim outer edge, free tips, sparks, heat shimmer (weak, soft border), smoke, light on neighbours, sound.
5. **Light on the room.** Decide first whether the fire is a *state* or an *event*. **State** (people live beside it): a steady level with a small, quick, irregular ripple, the lamp nearly in place so that shadows tremble but do not wander, flame speed independent of the light. A few per cent, seen on the surroundings, is a good start; both a dead constant lamp and one that swells and sinks were rejected by a player ([trials](../research/trials.md)). **Event** (lit, fed, put out, horror, magic): larger changes, each with a cause. Measure on the *screen*: tone mapping and redder colour enlarge changes. **Not** every tip on the light: that looks like a broken cable and can harm; offer a steady version. Shadows: at most one lamp casts them.
6. **History.** Break, fall, new gap, ash. State is saved: whoever comes back finds the older fire, not all missed cracks at once.
7. **End.** Feeding stops: no new flames; free tips finish; glow in the seams; thin smoke; warm metal ticks; light goes first from far walls.

## Movement makes the fire
**A flame does not come back.** What is in the tip now was at the foot a moment ago and will be gone in the next. Anything that keeps its material and swings (blades bent by a sine, a wave running along the top) is read as grass, flag or water, whatever its texture.

1. **Direction.** Most of the visible movement goes *up along the flame*; sideways only as a result of rising bulges. Wind leans the path, it does not swing it.
2. **Life of a tongue.** Bulge at the foot → stretches → neck → tip tears off → stump sinks → pause. Every tongue with its own duration. Leaders are born and die in place instead of travelling along.
3. **The place stays filled, the content is always new.** Both halves count: a body that stands still with lively tips looks frozen, tips that all vanish at once look like flashing.
4. **Three sizes together.** Large tongues give the figure, strands or folds inside give life, dark gaps that climb give depth. How much of each is a question of style: a painted flame may have one size only.
5. **Faster and longer with height,** crisp in the notches, soft at the end of the tip.
6. **No countable cycle** in height, width, lean or light.
7. **It gives light and hardly covers.** Thin parts fade through colour (yellow, orange, dark red), not into grey film: [craft.md](../craft.md) "glow or cover".

A **wall or barrier** is one deep joined body with uneven leaders and valleys; its rule border lies on the ground, never a visible trough.

**Tests:** white shape on black, "what is it?" · follow one notch: does it reach the tip and leave? · count to ten at one place: can you say what comes next? · time slice and overlap table beside film of a *comparable* fire ([checks.md](../checks.md)). The table finds a frozen or flashing part; it is no target to be hit. Our own trials with numbers and repairs: [research/trials.md](../research/trials.md).

## By kind
**Candle.** 2–3 cm, almond shape, dark wick visible, slightly transparent root, dull oval on the wax. Still air: base still, tip moves a millimetre or so. Door opens: leans far once, comes back once. Blown out: light gone at once, wick glows a second, a thin grey thread folds and drifts. Small on screen: keep a stable bright point, never let it flicker between 0 and 1 pixel.

**Gas ring.** Even little blue cones on fixed holes, all together with the knob, bent outwards by the pot. A continuous blue ring has lost its holes. **Electric plate:** no flame; slow glow and slow cooling. **Wood stove:** brightness through gaps in dark metal; opening the door throws a shape of light on the floor; closing it leaves a red line.

**Camp fire.** Bed of embers with 2–3 openings, one leading tongue, a log in front. Tongues 0.25–0.7 s, change of leader 1–3 s, a shift of a log every minute or rarer. As company: brightest edge below the faces; as a cooking place: glow, few flames; just lit: smoke first, flame at the kindling. All tongues side by side at one height: a gas pipe.

**Torch, lantern.** Foot on the head, body stays behind in the air: fast swing leaves separate tongues, stopping lets the root stand up first. If it swings stiffly like hair, too much is fastened; if balls trail behind, too little. A lantern shelters its flame: less lean than the grass beside it; shadows of the bars wander.

**Burning house.** Work by rooms: where is fuel, where is air, where can it get out? Black smoke under the ceiling, creeps to the opening, rolls out at the top edge; fire behind it, not painted on the wall. Large folds 1.5–3 s. Several windows, different times. Soot above the opening. Path of escape low and readable.

**Fire as a weapon or barrier.** The base must match the damage area; tongues lean *inside* it. A stream (flamethrower) is **one** connected body that lags when turned, with sparks on it, not a string of balls; an analysis of Company of Heroes found exactly this **(S)**.

**Embers and sparks.** Born from an event (crack, hit), 3–9 at once, fast, soon slowed, short line, dark after 0.2–0.6 s; one heavier piece longer and it lands. Ash: no glow, drifts, turns, almost vanishes edge-on. A constant rain of orange dots is a sign of a ready-made pack.

## Wrong → why → repair
| Seen | Why | Repair |
|---|---|---|
| Glowing sign | Pocket fades in place | Move the notch upwards, foot is fed again |
| Growing or waving grass | Fixed blades bent by a sine | Rising material, tearing tips, joined foot |
| Wave in a tube, sloshing | Top edge is a running sine at constant height, framed | Leaders are born and die in place, open uneven top, no trough |
| Little ghosts | Whole outline travels | Hold the foot, only tips leave |
| Dancing sawtooth | Everything small and quick | 2–3 large tongues first; then fine strands *inside* them, not on their outline |
| Fire-coloured smoke | Core, body and edge equal | Few hottest spots, gaps, darker edge |
| Sticker | No hidden root, no light on neighbours | Object in front, near surfaces warm |
| Room flickers like a loose cable | Light follows tips | Steady level with small, quick, uneven ripple; no hard jumps. Long swelling waves only for a fire that is being fed or is dying |
| Monotone, "just burns in the middle" | Light and tongues have no small quick life | Small quick ripple on a steady light, tongues taking turns |
| Goes out and on again, shadows wander | A state played like an event | Steady level, small ripple, lamp in place |
| Model house | Candle speed at house size | Slow large folds, fine detail inside |
| Shines through smoke | Fire drawn last, additive | Smoke covers, takes a warm underside |
| Flat from the side | One card | Two or three crossed or turning cards of different content, or a shaped mesh; check from above |
| Floats | Foot above the fuel | Lower it into the gap |

**Test:** in the play camera, does the fire hold its own as the warmest and clearest shape, and does its light really reach the people beside it? · foot covered, does it still rise? Bloom off, is it still fire? Light off, does it still sit in the wood? Torch turned round quickly? Ten side by side, do they move in step? Put out in the middle of a flame?
