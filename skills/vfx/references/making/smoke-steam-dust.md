# Smoke, steam, breath, dust, wisps

All are clouds of tiny things in air. They differ in **why they go where they go** and in **how they meet light**.

| | Made of | Moves | Light | Ends by |
|---|---|---|---|---|
| Smoke | Soot, ash | Rises while hot, then with the air | Swallows light, dark inside, warm underside over fire | Thinning, long |
| Steam | Fine water drops | Fast up at first, small | Bright, shines through, best against dark | **Disappears** by drying, no grey haze |
| Breath | Water drops | Forward push, stops, drifts | Pale, only in cold and side light | About a second |
| Dust | Solid grains | Thrown, then falls or floats | Colour of its ground | Settles, leaves a trace |
| Fog wisp | Water drops | Lies, creeps along low ground | Takes the light of the place | Drifts, no start point |

Real steam is invisible just above the hot water; white begins a little higher **(S)**. That clear gap separates tea from a chimney.

## What makes smoke smoke
A rising column rubs against still air, and its edge **rolls**: a fold comes up in the middle, turns outwards, sinks at the side, swallows clear air. So:
- **Rolling lobes, not balls.** Mark one lobe over the frames: it should turn over its neighbour.
- **Feed, head, fraying.** Narrow and dense at the source, large turning head, torn edge.
- **Grows and slows** with distance; big folds slower than small ones.
- **History of the wind.** When wind changes, a *bend* travels away from the chimney; the old part keeps its place. A plume that swivels as a whole is a stick.
- **Different ages everywhere.** Never one height at which all of it is gone.

## Build it
1. Source shape and depth: it comes from *inside* the pipe.
2. Flat silhouette with holes and unequal lobes, at final size.
3. Puffs: 4–8 different drawings with **lobed** edges, turned, mirrored; few large, more small. Overlap at the root, gaps at the edge. Birth along the *way* of a moving source, not per frame.
4. In world space from birth. Upward speed fades; sideways approaches the wind (formula in [wind-and-small-life.md](wind-and-small-life.md)).
5. **Dissolve from the edge** with a threshold on a noise picture instead of only fading: holes grow, thin necks break first.
6. **Light:** sun side brighter, core darker, underside warm over fire, top takes sky colour, darker at night with everything else. Means: painted light with normal map (weak for smoke), or 4–6 baked light directions (good) [craft.md](../craft.md).
7. Soft meeting with walls and ground; hidden behind solid things.
8. End: feed stops *at the bottom* first.

**Cartoon:** 3–6 held drawings, whole lobes roll; between two drawings only size and place move; the last one dissolves with a mask. Rafles, formerly at Riot, showed exactly these three stages side by side **(S)**. Curved and spiral paths look alive, straight parallel ones dead (Jason Tom Lee's comparison) **(S)**.

### One body, not a pile of puffs
The eye must see **one** body with a common edge.
- **Outlines only outside;** single puffs have mostly lost edges, are large, close and thin, so that density comes from the sum.
- **One light for the body:** light and dark by the place in the plume, not again inside every puff.
- **Three sizes:** bend of the column, rolling folds, fine fraying at the edge only.
- **Growth beats speed,** or gaps open downwind.
- *Drawn styles:* join the shapes first, then one outline around the sum.
- Still countable? Change the means: small volume, simulated sheet, joined mesh ([craft.md](../craft.md)). Numbers from our trials: [research/trials.md](../research/trials.md).

### When a small simulation is worth it
For **one** calm thing seen close (cup, incense, candle smoke, breath on a pane) a flat simulation on the graphics card can give what painted paths do not: curls that arise, meet and forget each other, and honest answers to breath or a hand **(T)**. What matters more than the solver:
- **Feed unevenly:** several fine sources that wander and swell out of step, not one round spot.
- **Two layers** at different speed and depth, or it looks like a picture on glass.
- **Draw it as light on mist:** soft veil inside, bright thread only on folds and on the side facing the lamp. Outlines on both sides look like empty tubes.
- **Dry by subtraction,** more with height, so that wisps end; fading by a factor alone leaves grey haze.
- It is flat: turn it gently to the camera, and do not let the camera go round or above it. Limit the steps after a late frame, offer a coarser grid, and have a second way ready for devices without the needed number format.
Many sources, distant smoke or fast bursts: cheaper means do it better.

**Count test:** freeze a frame. Can you count the puffs? Then it is not smoke yet.

## By kind
**Chimney.** One flue wide at the lip, bends later, fades unevenly against the sky. Houses with different occupants, different times. Quiet: the thinner band drifts away long after the last wood.
**Thick smoke.** Dense root, dark core, slow large rolls, small detail only at the light edge. Many black transparent cards add up to one black disc: use fewer, bigger, better drawn ones. Smoke that blocks sight by rule: same thickness for everyone on every quality level.
**Tea, soup, pot.** Start inside the back half of the liquid, behind the rim. Fine threads that curl, split and dry out within a cup's height, a new figure every second; the feed never stops, only its strength and place wander (real pauses belong to a breath or a valve); lit from behind against something dark. Smooth painted bands look like ribbon; let the figure arise from moving air. Two ways worked **(T)**: thin folded sheets carried by small eddies, and, liked more, a small flat fluid simulation (below). Lid on: escapes at one gap, sideways first, then up; lid off: one broad cloud, then ordinary. Fewer with cooling. A hiss belongs to pressure.
**Train, engine, machine.** In bursts with the pistons; dense and fast at the mouth, soon torn by the ride; then lies as a band over the track. Leak: thin fast jet, sound of the same length.
**Breath.** Bound to talking and effort: starts at the mouth, 20–40 cm forward in half a second, widens, stops, drifts about a second. The old cloud stays when the head turns. None in the warm room. Scarf: at the edges. First person: below the line of sight.
**Footstep dust.** From the loaded toe backwards and flat along the ground, 0.2 s out, 0.5 s hanging. Colour of *this* ground; wet ground gives clods, clean metal only sound. Every step the same cloud: choose only heavy steps, starts and stops.
**Dust in light.** Motes everywhere, visible only *in* the beam. Close the shutter: light gone, motes still there. Different depths, slow, tiny; a passing person pushes the nearest.
**Fog wisps.** Long, low, flat, 2–6 m, soft upper edge, no bottom line, slow (0.1–0.4 m/s), from hollows and water. A walker parts it, it closes behind. Taper near the camera.

## Wrong → why → repair
| Seen | Why | Repair |
|---|---|---|
| String of balls | Same round picture, regular births | Lobed drawings, overlap, unequal sizes, continuous feed |
| Glowing cotton | Additive, no shade | Covering blend, light and dark side |
| Black coin in the middle | Many centres on top of each other | Fewer, irregular lobes |
| Paper cut at the wall | Hard intersection | Fade by depth distance; solid contact detail stays |
| Follows the hand | Everything is a child of the source | Only the birth point follows |
| Pops off | Last frame still dense | Dissolve; or shorter life for dense parts |
| All ends at one height | Same life for all | Spread of lives, wind |
| Turning cards | Rotation visible | Little rotation, movement inside the picture |
| Kettle looks like a locomotive | Too dense, too high, too steady | Clear gap, one cup high, pauses |
| Stripes when I turn | Cards show their edge | Large ones face the camera; near ones fade |

**Test:** move the source, turn the wind, walk through, look from above and against the light, put it before white and before black, switch the source off.
