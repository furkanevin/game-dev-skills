# Checks

Longer tables: [production 2](research/production-and-pipeline-2.md) sections 12–13, [production 3](research/production-and-pipeline-3.md) sections 20–21.

The tables below hold **known** faults. For everything else, use the open method in [inspection.md](inspection.md) first; it covers all parts, pairs, poses and conversions without a list.

Checks find faults. They do not show that a character is good. Try each new check on a model you know is broken; if it passes there, it is useless. Never loosen a limit to pass.

## Render sheet
Same cameras every round, saved with the round number:
1. front, side, back, three-quarter in grey
2. black silhouette, alone and with the cast
3. face close-up, front, three-quarter and profile
4. hands and feet
5. colour only, then lit
6. bend test
7. **in the game**: real camera, light, background, UI, device size, moving
8. beside the approved concept at the same angle and size

## Review
Describe what is visible before judging. Name faults from largest to smallest, with place and cause.

| Ask | Fails when |
|---|---|
| Who is this, before colour? | "A man", "an animal" and nothing more |
| Would it fit another game unchanged? | Yes |
| What is each item for? | "It looks cool" |
| Is there a life in the posture? | Standing like a mannequin |
| What is the face doing at rest? | Nothing, or accidental shock |
| Where does the eye go first? | Belt, pattern or noise |
| Does the side view work? | Flat face, straight spine, no back of skull |
| Do big, medium and small differ? | Everything the same size, or detail everywhere |
| Do parts grow into each other? | Primitives stuck together |
| Do clothes sit on a body? | Painted on, paper thin, evenly wrinkled |
| Do materials differ in grey light? | All one plastic |
| Are the hands convincing? | Mitts by accident, fork fingers, too small |
| Same hand as the world and cast? | Different softness, density or palette |
| Does it survive the player's size? | Face or identity is lost |
| Is it better in motion or in the key pose? | Worse |
| Does it look generated? | Pointless detail, melted parts, perfect symmetry, smeared back |

**Keep the reviewer blind.** Remove UI text, file names and labels that give away the role. Also ask what each held item is: a small tool that is clear to its maker often reads as something else (a ticket punch was read as a bunch of keys). If so, enlarge it, simplify its outline, turn it to the camera or show it in use.

Then ask the harder question: **what would make someone choose this character?** If the answer is one item, return to the idea.

### Score
Score idea and unity, form, face, material and fit with the game separately from 0 to 10. The lowest decides whether it goes back. A high average cannot hide a dead face.

## Automatic checks
| Check | Fails when (start) |
|---|---|
| Triangles, materials, texture sizes, bones | above the project's budget |
| Scale, floor, facing | not 1; feet more than 1 cm off; wrong direction |
| Loose parts | pieces not on the expected list |
| Open edges, doubled points, flipped or zero faces | any not intended |
| UVs | missing, unplanned overlap, face less dense than body |
| Weights | more than 4, sum not 1, empty points |
| Face shapes | missing name, no movement |
| Volume at bent joints | loses more than 25% |
| New intersections in test poses | visible from the game camera |
| Colour map | large areas near black or white; one-sided painted light |
| Silhouette similarity across the cast | overlap above 0.85, unless one body is shared on purpose |
| Round trip | bounds, bones, shapes or materials change after import |

**Run the form checks before painting, not at the end.** Inside-out surfaces can look normal in Blender and then light wrongly in the game, and any wear painted from curvature lands in the hollows. The signed volume of every closed part must be positive.

## Symptom → cause → fix
| Symptom | Likely cause | Fix |
|---|---|---|
| Generic | no idea, average proportions, items without reasons | unity sheet; push what the life would push |
| Good alone, wrong in the game | designed on grey, different density or light | style rules; build beside neighbours |
| Charming concept, dull model | posture and asymmetry lost in the neutral pose | sculpt the resting attitude; judge in a character pose |
| Funny item is not funny | nothing around it takes it seriously, or no contrast | change the context, not the item |
| Busy | equal detail everywhere | remove by the *because* test; make calm areas |
| Looks unfinished, not simple | weak big forms, bare materials, flat light | better profile, edges, gradients, contact shadow |
| Primitives glued together | no blended transitions, same roundness | one surface, varied radii, tapered sections |
| Dead eyes | usually lids or behaviour, not the iris | [eyes-and-mouth.md](eyes-and-mouth.md), section 7 |
| Clothes look like rubber or painted on | cloth only follows bones | joint-driven folds, pull, late hem: [form.md](form.md) |
| Web of cloth under a raised arm | sleeve and body are one surface | separate them under a shoulder seam |
| Shocked look | white all round the iris | lower the upper lid |
| Mask-like face | flat front, no muzzle or sockets | rebuild from profile |
| Plastic skin or cloth | one roughness, no environment light | vary by area; add environment |
| Everything looks like clay by accident | same material and softness everywhere | separate by roughness, edge and fold type |
| Mitten or fork hands | fused generation, or straight tubes | rebuild from a hand base with a relaxed curl |
| Paper clothes | no edge thickness | inner lip, hem |
| Melted detail | generator output kept | rebuild as clean separate parts |
| Shadows do not move with the light | light painted into colour | repaint flat |
| Shoulder collapses | few rings, no collarbone | rings, collarbone, corrective shape |
| Wrist twists like a wrapper | no twist bone | add one, spread weights |
| Cloth pokes through | body still there, different weights | remove hidden faces, copy weights |
| Some parts dark or cold, neighbours of the same colour bright | those surfaces are inside out | test signed volume, fix direction, then repaint curvature-based wear |
| Eyelid or mouth line breaks after reducing | face reduced as hard as the coat, or baked from too far away | more triangles on the face, shorter bake distance |
| Dark or light flecks after baking | missed texels, a normal from another layer, steep small holes, shadow bias | [making.md](making.md), "Bake and clean" |
| Two layers keep crossing after several fixes | the hidden layer has no reason to be there | end it earlier or leave it out: [inspection.md](inspection.md) |
| Dirty shadow on anime face | raw normals | proxy normals, own light |
| Right from the front only | built from one view | head sheet at several angles |
| Flicker at distance | detail smaller than a pixel | fewer, larger shapes; mips |
| Unreadable on a phone | similar values, thin parts | value contrast, thicker forms |
| Good in Blender, wrong in game | nodes and modifiers do not export | bake, rebuild shader, compare |
| Cast looks like different games | mixed sources | one style sheet, one shader, shared density |
| Old-fashioned, not retro | limits copied without composition or light | keep the form, improve staging, light and motion |
