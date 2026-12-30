# Our own trials: numbers and repairs

Few scenes, one player, one graphics card. **Examples, not rules.** Use them when you have the same problem; do not carry the numbers into another game, style or camera without trying. The general lesson of each stands in the topic files.

# Fire

## Movement: three rounds
In our first trial textures and colours were passable and the fires still felt wrong to a player at once: "grass", "a wave locked in a tube" **(T)**. Both came from the *formula of movement*, not from the drawing.

**The grass mistake.** Blades with a fixed length, foot held, bent by `sin(time) × height²`. That is exactly how one animates grass, so the eye reads grass. A blade *keeps its material*; it swings and comes back. A flame does **not** come back: what is in the tip now was at the foot a moment ago and will be gone in the next.
**The tube mistake.** The upper edge is the sum of one or two sine waves running along the wall, inside a frame of constant height. The eye follows the crests sideways, sees liquid sloshing in a glass, and has learnt the cycle after about a second and a half. The even rail, the hard ends and an equal height finish the tube.

**What must carry the movement**
1. **Direction.** At least four fifths of the visible movement goes *up along the flame*. Sideways only as a result: a rising bulge pushes the edge out on one side, then the other side takes over. Wind leans the whole path; it does not swing it.
2. **Life of a single tongue.** Bulge at the foot → stretches (fast) → neck gets thin → tip tears off, shrinks, is gone → the stump *sinks* → pause. Each tongue has its own length of life and pause, drawn anew every time. Height grows by feeding and falls by tearing, never by a smooth up and down.
3. **Speed inside.** Slower at the foot, faster above, details stretch on the way up. An even scroll looks like wallpaper on a conveyor belt.
4. **Irregular in time.** No visible sine and no fixed cycle in height, width or lean. Take noise that changes with time *itself* (a third dimension, or two pictures with unequal speed), and let the tongues begin at random moments. Quiet stretches, then a sudden lick.
5. **Width.** Foot broad and joined; tongues grow *out of one body*. Separate pointed leaves with gaps down to the wood are plants.

**A wall or barrier of fire:** one deep, joined body (depth at least a third of its height), 3–5 leaders at uneven distance, which die and arise elsewhere *in place* instead of travelling along; valleys almost to the ground; the top edge open, with torn tips above the nominal height. The rule's border lies on the *ground*; never build a visible trough around the flames. Calmer than you think: a barrier stands there for seconds and must not pull the eye away from the fight.

**What worked in the second trial (T):** a joined body of four tongues as a small volume ([craft.md](../craft.md)), eaten away from the top by noise that climbs. Over a third of a second one saw the tongue lengthen, a neck appear, the tip bend and leave. The same scene with crossed cards stayed a row of cut paper, however well they were painted. What still was weak: soft, blurred outlines like behind frosted glass (narrow the threshold; sharp *inside* the notches, soft only at the top), flat cut-off heads (each tongue needs its own end, and the box must be higher than the highest tip), wood visible through the flame's foot, and red light so strong that bark, stone and soil had one colour (warm light needs a cooler rest beside it).

**How fast does a fire replace itself? (T)** Overlap of the bright flame shape with itself a moment later, measured on a filmed fireplace (25 frames per second, overexposed, so a direction and not a law) and on our second trial:

| After | 40–70 ms | 100 ms | 200 ms | 400 ms |
|---|---|---|---|---|
| Real, lower body | 0.63–0.77 | 0.62 | 0.59 | 0.56 |
| Ours, lower body | 0.91–0.95 | 0.88 | 0.82 | 0.74 |
| Real, upper part | 0.45–0.66 | 0.43 | 0.38 | 0.38 |
| Ours, upper part | 0.47–0.63 | 0.38 | 0.25 | 0.14 |

Two lessons no eye had put into words before. The **body** of a real fire changes strongly within two frames and then no further: the *place* stays filled, the *content* is always new. And the upper part never empties: while one tongue dies, another is there. A generated fire tends to the opposite: frozen body, tips that appear and vanish. So: fine strands streaming *inside* the body (ten to twenty, not four blobs), dark gaps that rise, several unequal roots. Calm comes from a steady total amount with a small quick ripple, not from slow flames and not from a dead constant value.

**Third trial: what unfroze the body (T).** Same small volume, new contents. Measured by a second person: lower body 0.75 · 0.71 · 0.68 · 0.67 · 0.67, close to the filmed fire, and nobody has to explain any more what it is. In order of gain:
1. **A second noise made of upright strands** (sharp ridges, stretched three to six times upwards) *inside* the large tongues. Large tongues give the figure, strands the life; one without the other is a blob or a sawtooth.
2. **Dark gaps that reach through.** In a volume a round hole is filled by the bright stuff behind it. Stretch the holes *along the depth* and make them upright slits, then they are seen, and seen climbing.
3. **Faster with height:** the noise coordinate is compressed upwards, so a detail stretches while it climbs.
4. **Nine unequal roots:** three leaders that take turns, two licks round the front log, four small ones in gaps of the wood. Each with its own irregular life.
5. Crisp edge below and in the notches, soft only in the last quarter.

**Then the tips: grey glass (T).** With the movement right, the thin parts still looked like milky, greenish film with closed loops. Causes and repairs, in order of effect:
- *The colour was divided by its transparency, tone mapped and laid over the scene like paint.* Weak light became a pale covering skin. A flame **gives** light and hardly covers: add the light directly, and let it cover little (about 0.3 at the tips, 0.8 only in the dense heart). See "glow or cover" in [craft.md](../craft.md).
- *It faded by transparency.* Let it fade by **temperature**: yellow → orange → dark red → nothing. No cream, grey or green on the way.
- *Rings and hooks:* sideways swirl and dark holes reached into the tips. Damp both in the upper third, stretch the noise upwards there. Points and torn scraps remain.
- *Fine contour lines in thin places:* the ray took too few steps there. Fit the box tightly round the fire (fewer wasted steps, also faster), shift the starting point per pixel **and per picture**, then a small blur.
- *Upper part flashed:* halve the speed of the tongues' life and take the finest strands out of the top. Upper overlap went from 0.42 · 0.31 · 0.19 (33, 66, 200 ms) to 0.55 · 0.45 · 0.41, film: 0.66 · 0.45 · 0.38. The lower body became a little calmer by this (0.84 instead of 0.75 after 33 ms), so measure both halves after each repair.
- *Colour:* white only in few places low down. Compare the average of the flame pixels with film; ours went from cream to orange and is now somewhat **more** saturated than film, which suits a painted game better than a realistic one.

**Tests for movement**
- *Cover the colour:* white shape on black, only moving. Ask "what is it?" If the answer is grass, flag, water or worm, no texture will help.
- *Time slice:* take one horizontal line of pixels at half the height from every frame and stack them. Slanted parallel stripes = a wave travelling sideways (wrong). Fire gives short, irregular patches. Then one vertical line: the streaks must climb, and none may turn back down.
- *Follow one notch* with the finger: does it reach the tip and leave?
- *Count to ten* watching one place. If you can say what comes next, there is a cycle.

## Light on the surroundings
Dark surroundings of a filmed fireplace which the player loved: quick ripple 6.6 % (standard deviation), about 8 % from one fifth of a second to the next, slow drift 0.76 to 1.12 in ten seconds.
- Lamp with ±8 % in waves of 4 to 7 s: "not alive". The tempo was missing rather than the amount (our reading).
- Swells and rests, 0.16 to 2.5 on screen: "goes completely out and completely on, very fast, very slow, the shadows change all the time". The player had meant "about five per cent, on a fire that always burns".

## Two camp fires, two lanes
After the steady light was in place, the same player saw two 3D fires. **Realistic:** dark forest, a small volume with thin tearing tongues, deep red to orange, a person on a log; ripple on the ground 5.2 %. **Stylised:** lake shore under a crescent, broad flame in three colour bands, simple forms, blue readable night, a sleeping fox whose cheek receives the light; ripple 4.7–5.7 %. Verdict: "I like both"; one fits a drawn-looking game, the other a game that wants to be realistic, "it depends on the use". No scores were given. An earlier daylight fire of the realistic kind had got 5 ("you copied real life"); light, night and place were changed together, so we do not know which of them made the difference. What it does show: the realistic lane was never the fault.

# Smoke and steam

## Chimney smoke
In our first trial an agent followed all points above and still got a string of cauliflowers **(T)**: each puff had its own visible outline, own light side and own dark core, so one could count them. What the eye must see is **one** body with a common edge.
- **Outlines only outside.** A single puff picture has a *lost* edge around most of its border and a clear edge on one or two lobes at most. Seen alone it looks weak; that is right.
- **Large and close.** Distance between births at most a quarter of the puff's size, so that at least four or five overlap everywhere in the feed. Each covers little (0.08–0.25); density comes from the sum. If you see through to separate discs, there are too few, too small or too solid.
- **One light for the body.** Light and dark are decided by the place *in the plume* (sun side, underside near the fire, core), not again inside every puff. Detail inside the puff stays weak: a tenth to a fifth of the contrast of the whole.
- **Detail of three sizes:** the bend of the column, rolling folds a third of its width, fine fraying only at the edge.
- **Growth beats speed.** Puffs grow three- to sixfold over life; otherwise gaps open downwind and the string appears.
- *Drawn styles:* join the shapes first (one mask or one mesh for the whole plume, threshold on the summed density), then draw one outline around the sum.
**Second trial (T):** puffs with shared light made a pale hose; a small volume along a line of wind-carried points gave folds, a dark belly and a bend that wanders downwind in a gust. Recipe and price: [craft.md](../craft.md). Mind the colour: dense, slate-blue smoke says factory or damp wood; a home's chimney is thinner and lets the sky through.

## Tea
Two smooth painted bands looked like ribbons. Then 22 thin folded sheets, carried by rising warm air and six small drifting eddies, bright where seen edge-on, torn by a noise threshold with age, 1.7 ms: the reviewer saw torn cellophane and gave 5, the player liked it, "better than the one before". Third way: a flat simulation (192 × 288 cells for movement, 384 × 576 for mist, 20 pressure steps, two layers, about 1.5 ms on a GTX 1650): the same player called it "very good", the best answer to any of our steams; seen again later beside the others, it was clearly the first choice. So a reviewer's dislike is a question to the person, not a reason to throw something away.

# Card and spell

A second builder, first time with this skill, drew both as composed, illustrated stages from one idea each. **Card:** a printed lighthouse lights up after the turn; its beam leaves the card and visits the ice in one glass, the lamp, the other glass. **Spell:** leaves from the floor become a seed, the seed a luminous tree, the spent gold returns as fruit. The same player who had given 5 to a film-like fire gave **8** and **7**. What we think made the difference (not proven): idea before technique, three directions first, clear drawn shapes, light that visits things in turn, a picture composed for one camera. Weakest parts: the caster moves as one cut-out piece, no sound.

**Comparing:** shown a drawn fire beside a 3D one, the player could not choose: "different lanes". Put only versions of the same kind next to each other when you want a verdict on the effect.
