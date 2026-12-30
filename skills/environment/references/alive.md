# Feeling and movement

Two things decide whether a place is a set or a place: its **conditions** produce the feeling, and it **answers** the weather, the time and the player. Both are cheap. Neither needs better models.

## A feeling has conditions
A stove does not make a room warm. Warmth is what remains when the cold is kept out. Write the feeling, then what must be physically true, then what would break it.

| Feeling | Must be true | Breaks it |
|---|---|---|
| Sheltered, cosy | **Closed**: door shut, windows tight, storm seen and heard only through glass; one near heat source; dry spot inside, wet only by the entrance | Open door, rain sound as loud as outside, wet floor by the stove, equal light everywhere |
| Cold | Way in for the cold: gap, broken pane, breath, things that move in the draught, people keeping distance from walls | A still room with blue light |
| Someone was just here | Something not finished: steam, a swinging door, wet prints, a lamp still lit | Everything at rest and tidy |
| Abandoned | Nothing answers people; plants, dust, water and animals took over | Lit lamps, clean paths |
| Threat | Less knowledge: a hidden corner, a sound without a source, a way out that is far | Everything dark, everything loud |
| Festive | People's work: hung, carried, spilled, worn; many small sounds | Decorations without traces of use |
| Peace | Slow, regular change; far sound; nothing demands an answer | Frozen scenery, silence |

**An open door is a statement.** It lets out heat, lets in weather, noise and light, and says somebody left or is expected. If the story needs it open, everything near it must react: draught, wet boards, flame, cold light, louder storm. Otherwise close it. When it opens later, that change is an event: use it.

How each feeling arises, what it is mistaken for and how to test it: [feelings.md](feelings.md).

## One wind for everything
Decide direction, strength and gust length **once** and let every system read the same values. Same cause does not mean same answer: shelter, corners and height change it locally, and things carried by the wind rise *before* a slope instead of flying through it. A stormy place with still trees is the first thing a visitor notices.

| Part | Answer |
|---|---|
| Grass, reeds | First and fastest; gusts visibly cross the field |
| Leaves, twigs | Small and quick, each with its own delay |
| Branches, crown | Slower, lean with the gust, return past the middle |
| Trunk | Almost nothing; only in strong wind |
| Cloth, rope, sign, hanging lamp | Swing from the fixing point; heavy ones slower; the light of a swinging lamp and its shadow move too |
| Smoke, steam, rain, snow, dust | Same direction; steam indoors is **not** touched by outside wind when the door is shut |
| Water | Ripples with the wind, waves from further away, breaking at the shore |
| Clouds | Slow, same direction |
| Hair, coat, scarf | Same gust as the grass beside them |
| Sound | Rises with the gust, a little before the big trees answer |
| Behind walls | Calm. Shelter is what makes wind believable |

### Same wind is not yet the same strength
All parts can read one wind value and still look as if they stood in different weather: trees in a storm, grass and flag in a breeze. This happens when the amount of movement was chosen separately for each kind. The wind is shared, the **answer** is not matched. (Seen by a viewer in our own wind test, where the code did share one wind.)

Choose the strength in words first, then set every kind to that row (after the Beaufort scale, shortened):

| Wind | Grass | Leaves, twigs | Branches, trunk | Flag, cloth | Smoke |
|---|---|---|---|---|---|
| Light | Tips tremble | Rustle | Still | Hangs, lifts now and then | Leans |
| Gentle | Waves cross the field | Move all the time | Still | A light flag stands out | Lies over |
| Fresh | Bends deep | Pale undersides show | Branches move, small trees sway | Pulled tight, beats | Torn off close to the source |
| Strong | Pressed down | Stream in one direction | Large branches, then whole trees | Flutters hard, pulls at its rope | Hardly visible, flat |

**Test:** cover everything except one kind and ask how strong the wind is; repeat for each kind. All answers must name the same row. **Repair** the kind that stands out, not the wind. Light things may never look calmer than heavy ones in the same gust, unless they stand in shelter that can be seen.

### One gust, step by step
Three different times make a gust believable: when the air **arrives**, how fast a thing **gives way**, how long it **swings on** afterwards. Same time for all: one machine. Random times: no direction.
1. **Rest.** Permanent lean of a coast tree and sag of a rope stay; they are growth and weight, not wind.
2. **Arrival.** The front travels, some 3–6 m per second. Two flags 8 m apart answer about two seconds apart.
3. **First answer.** Grass tips within about 0.1 s, then leaves twist on their stalks and show the paler side.
4. **Load.** Twigs follow 0.1–0.25 s later, heavy branches 0.25–0.65 s. Every part is carried by the part it grows from; leaves never leave the twig.
5. **Release.** Leaves calm down at once; the branch swings back past its rest and settles in one to two seconds. Smoke does **not** come back.
6. **Quiet.** One to four seconds, unequal.

Starting values, not measurements. Per species, cloth, rope, sign, smoke and water: [wind-and-life.md](making/wind-and-life.md).

**Cheap way:** move points in the vertex shader. Shift = wind × height above the root squared × (slow gust that travels with position + small quick flutter with a different start per plant). Weight 0 at root and fixing point, 1 at the tip, kept in vertex colour or height. Works for instances and costs almost nothing. The shadow pass needs the same shift. Nearly all plants need one material, not a skeleton. On weak phones move only what is near.

**Quick faults:** all in step → different start by position. Whole tree slides → root weight not zero. Jelly → too large or too slow for the size. Shadows stand still → shadow pass forgotten. Smoke and trees disagree → two winds.

## Three layers of life
1. **Always:** wind, water, flame, steam, light. Slow, quiet, never at the point the player must read.
2. **Sometimes:** a gust, a bird, a creak, a passing beam, a drop. Unequal pauses.
3. **Because of the player:** birds leave, grass parts, boards creak, flame bends when the door opens, the person inside looks up. One good reaction near the path is worth more than ten loops far away.

Per view: at least **one** thing from layer 1, and per place one from layer 3. More is not better: three moving things that compete are worse than one.

## Order of work
Add movement in the **grey box**, with simple shapes. A cone that leans in the gust already tells whether the place lives. Models can wait; the wind cannot be judged from still pictures.

## Test
- Stand still for 30 seconds in every main view. What moved? If the answer is "nothing", it is not finished.
- Take three pictures, one second apart, and draw the movement map: [maps.md](maps.md). All blue outdoors is a fault.
- Name the feeling and read the table from the right: is anything there that breaks it?
- Switch the sound off, then the picture off. Each must still say what the weather is.
- Respect the "less movement" setting: slow, small, no swinging light.
