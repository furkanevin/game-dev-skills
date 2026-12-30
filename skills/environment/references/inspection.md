# Inspection: finding faults nobody named

A list of known faults finds only known faults. This method asks general questions of **every object, every pair, every camera, every state and every conversion**, so something nobody has met before still shows up.

Why makers miss what players see at once: they see what they meant to build; nobody opened the back, the corner or the other seat; something odd was visible and nobody wrote it down; "looks like the concept" was said without a comparison.

## Six questions
1. **Relation.** What is the physical relation of these two things: rests on, fixed to, hangs from, leans on, grows from, embedded, passes through, moves against, apart? Does the picture show exactly that?
2. **Continuity.** Does every surface, edge, pattern, stain, cable and beam continue, or end for a reason I can name?
3. **Cause.** What made this mark, light, shadow, gap, object? No cause in this world means error.
4. **Agreement.** Does it agree with its neighbours in scale, softness, density, light direction, shade colour, age? With the concept? With the other side?
5. **Use.** Could the people of this place do their day here, and can the player do the task here?
6. **Survival.** Is it still true after export, baking, lower quality, another state, other seat, small screen, movement?

## 1. List relations before building
`object A | object B | relation | may move? | clearance`. One row for every pair that meets, also with floor, wall and people. The list later feeds the script: an undeclared contact becomes a question.

## 2. Collect pictures that can surprise you
Not the beautiful ones. Save camera positions once and use the same in every round.

- the player's real views: start, each decision, each seat, the far point, the way back
- worst places: corners, against the wall, crouched, highest and lowest look, widest and narrowest screen
- behind and under important objects, ceiling, door edges
- every state: day, night, open, closed, after the event, low quality
- movement: slow pan, fast turn, walk past columns, doorway in both directions
- the same views **without light and texture** (grey), **only light** (white material), **only base colour**, and as **object colours**. Each hides one group of faults and shows another.

## 3. Run the tools
| Tool | Question |
|---|---|
| [inspect_scene.py](../scripts/inspect_scene.py) | In the exported file: floating, sunken, crossing, doubled, wrong size, mirrored, open, unreachable, hidden from view |
| [light_lab.js](../scripts/light_lab.js) with [capture.mjs](../scripts/capture.mjs) | In the running game: each lamp alone and missing, grey, clay, masks, settings |
| [check_frames.py](../scripts/check_frames.py) | In the pictures: lost dark and white, subject against its surroundings, rivals, before and after, flicker |
| [scene_probe.js](../scripts/scene_probe.js) | In the running game: cost per view, flicker of coplanar faces, popping, crowded and empty areas |

How to call them: [checks.md](checks.md) "Tools". Every row they print is a **question**. Look at its picture, then fix it or write the reason beside it. "Small" is not a reason. They cannot judge beauty, meaning or fun, and silence is not proof.

## 4. Look at every picture once
For each, one line: **what is visible that I cannot explain?** Describe shapes, not intentions: "pale triangle on the wall", not "lamp light". What is noticed is written down, with place, guess and outcome. Nothing leaves the list silently.

Go through the picture in the same order each time: edges of the image → floor contacts → where walls meet → openings → light sources and what they reach → shadows and who throws them → people → things seen twice → the emptiest and the busiest area → text.

## 5. Find the cause by halves
One symptom has several causes. Do not change numbers until a test separates them.

- Turn things off in groups of half until the fault disappears, then halve that group. Try the complement too: some faults need two partners.
- Stages, in order: geometry → UV and texture → material → each light → baked map → occlusion → fog → effects → tone curve → screen.
- Freeze time, exposure, movement. Does the fault stay with the object, with the light or with the screen? It names the family: **object** → mesh or texture; **light** → shadow or bake; **screen** → effect or resolution.
- After two wrong guesses, stop guessing and measure: position, normal, depth, distance between surfaces, pixel value.

## 6. Compare with the concept
Same camera, side by side, region by region: main shape, size, edge direction, gap, value, colour, light direction, density, material. Verdict per region: same, better for a stated reason, or fix. "Close" is not a verdict. Then check the views the concept never showed.

Keep **two views and one state** that you never use while working. Look at them only at the end. A loop that sees the same pictures learns those pictures.

## 7. After every fix
- Confirm the new version is really the one on screen.
- Repeat the whole round, not only the repaired spot. A moved lamp changes every face; a wider door changes the wall rhythm.
- Old, new and concept on one sheet. If it got worse somewhere, say so.
- Same complaint after two rounds: change the **idea, layout or method**, not the number.

## 8. Test the test
Break a copy on purpose (lift a chair, turn off a lamp, mirror a sign) and see whether the check notices. A check that says "nothing found" on a broken scene is worse than none. A result of zero everywhere is a reason for doubt.

## 9. A stranger looks
The builder does not grade the place. Give a person or a fresh agent the pictures at game size, without explanation, title or file names:
- Where are you, and who uses this place?
- What would you do first? What can you use? What is dangerous?
- What did you see first, second, third?
- What time is it, where does the light come from?
- What looks wrong, cheap or out of place?

Write the answers down before discussing. A wrong answer to the second question is a design fault, however beautiful the picture.

## Known weak spots of the tools
Outdoors, describe the place first: roofs `overhangs`, foundations `embedded`, the walk area, and which subjects belong to which camera ([checks.md](checks.md)). On our headland this cut the first list from 61 to 26 rows. What stays are mostly plants, stones and stepping stones that touch each other: check them once and note the reason. Steep slopes still need `embedded`. The tools do not ask whether everything lies under one hue; use the light and colour map in [maps.md](maps.md). A clean report proves contact, size and visibility, not beauty.
