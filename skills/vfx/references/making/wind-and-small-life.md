# One wind, and small things that move in it

## Same wind, same strength
In our own test all plants shared one wind value, and a viewer still saw trees in a storm beside grass in a breeze. The *cause* was shared, the *answers* had been tuned one by one. The team of Ghost of Tsushima tuned trees, grass, cloth, ropes and particles **together**, and gave smoke and sparks the same wind **(S)**.

Method:
1. Choose the strength in words (environment skill: light, gentle, fresh, strong).
2. Put flag, grass, twig, trunk, smoke, leaf, rain side by side, at the same distance, side view, no camera movement.
3. Cover all but one; ask: how strong is the wind? All must name the same row. Repair the odd one, not the wind.
4. Send **one** gust through. It arrives later at the farther post.
5. Then the sheltered copy behind a wall.

| Sign | Light | Gentle | Fresh | Strong |
|---|---|---|---|---|
| Smoke above the hot part | leans | lies at about 45° | torn close to the source | flat, hardly visible |
| Fallen leaves | lie | single ones turn over | run along the ground, jump | fly |
| Dust, sand | none | none | wisps at edges | veils |
| Rain (7 m/s) | straight | slightly slanted | clearly slanted | in waves |
| Snow (0.6 m/s) | already slanted | mostly sideways | horizontal | horizontal, whirls behind walls |
| Insects | normal | near shelter | few | none |

## Free things and tied things
**Free:** velocity moves towards the air: `v += (air − v) × (1 − exp(−dt / T))`, falling speed on top. **Tied** (grass, flag, branch): the air bends it, it swings back. Free things never swing back. Ask the wind during the whole life, not only at birth. The formula works at every frame rate.

| Thing | T (s), start | Falls (m/s) | Character |
|---|---|---|---|
| Dust, pollen | 0.1 | 0.05 | Visible only in light |
| Smoke | 0.25 | rises 1–1.5 when hot | Bends, keeps its past |
| Snow | 0.3 | 0.6 **(S)** | Swings, groups |
| Dry leaf | 0.35 | 0.7–1 | Glides, tips over, slides on the ground |
| Petal | 0.3 | 0.5 | Broad face, edge, face |
| Feather | 0.5 | 0.35 | Left–right glides with little stops |
| Rain | 0.6 | 7 **(S)** | Straight lines |

**Local wind:** door gap, passing person, wing, explosion, fan: a short push with a place, a radius and an end. In Ghost a sword swing's wind can blow out candles **(S)**. It also needs shelter: behind walls the same air is quiet.

**Ground:** do not press everything to the terrain. In Ghost, wind particles look ahead and rise before hills, but float out over descending slopes **(S)**.

## Leaves, petals
Come from somewhere (this tree, this bush), fly, land, *stay*, may be lifted again, gather at kerbs, float on water. A tree cannot lose leaves for ever. Falling: a glide to one side, tipping, turn, glide to the other; never a sine curve that is equal for all. While edge-on almost invisible: that is their twinkle. Few, seen well, beat many. A foot turns two over.

## Pollen, seeds, motes
A cause releases them (shake, gust, step), light shows them. A cloud that spreads and thins, not evenly filled air. If it looks like ash: no falling lines, brighter, only near flowers.

## Sand and dust in the wind
Two layers: grains skip low and fast in streaks over the ground; a softer veil follows later and higher. Breaks at wet ground, gathers behind stones. Colour of the ground it came from.

## Insects, birds, fish: movement with intention
They have **places**: flower, lamp, water. Pattern: go, hover, sit, leave. Butterflies uneven, up and down, never a circle; bees direct, with waiting in the air; flies sharp corners; moths spiral around the lamp and touch it. They flee from people and hide in strong wind. If it behaves like pollen, let it land.
**Fireflies:** slow glow up and slower down while flying a small curve; long dark pauses; only near plants, at dusk. Real species keep their own rhythms, some even together **(S)**. Soft, few, no sparkling field.
**Swarms:** common goal, turn that travels through the group, gaps, stragglers.

## Heat shimmer, light shafts
Shimmer only above the hot place and at low angles over the road; weak, soft border, slow upwards. Light shafts belong to an opening and to dust; they end where the opening ends.

## Test
Freeze the wind: do free things fall straight, tied ones stand in their own shape? Turn it by 90°: a bend travels through the smoke. Look at 10 s of tracks drawn as lines: equal waves reveal the formula. Count: could this tree really have lost so many?
