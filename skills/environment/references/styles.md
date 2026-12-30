# Styles: place and light together

A style is a set of **promises that never change** while the camera, light and objects do. Full cards with maker sources and build notes: [places by style](research/environment-by-style.md), [light by style](research/light-by-style.md).

## Choose
Ask in this order: camera and screen size → what must be read → mood → what the team can make **consistently** → device. A simple style held everywhere beats a rich one held in half the scene. The characters' style decides for the place, or both change together.

## Write the contract
One page, before the first asset. Two people working from it should make things that fit.

- Shape: exaggeration, lean, edge softness, thinnest part allowed
- Marks: smallest mark in screen pixels, where they sit, painted or photographic
- Light and shade: number of steps, colour of shade, hardness, contrast range
- Outline: which edges, thickness, where it ends
- Materials: what may shine
- Distance: what disappears first, what the far looks like
- Movement: smooth or stepped, how much lives in the background
- Resolution: pixel grid, texture filter, effects
- One allowed and one forbidden example for each

Test it on a **strip**: corner, opening, character, object to use, far landmark, a bright and a shaded side. Still, pan, turn, near, far, on the device. Every new asset source goes through the same strip.

*Contrast* below: how many stops lie between the lit and shaded side of the same matt material in the final picture.

## 3D
| Style | Place | Light | Contrast | Breaks when |
|---|---|---|---|---|
| **Realistic** | True sizes, thickness, joints, wear by cause | One explained main light, coloured return, varied softness | 1.5–4 | Everything equally detailed, clean or dirty; toy edges |
| **Painterly** | Big value shapes, strokes follow the surface, few hard edges | Broad warm and cool families, soft groups of shade | 1–2.5 | Strokes swim with the camera; canvas noise over all |
| **Cartoon** | One curve family, thick ends, big and small exaggerated | Wide soft gradient, coloured shade, small contact | 0.8–2 | All corners equally round; grime and film effects |
| **Anime, cel** | Clear construction lines, painted sky, calm surfaces | Two steps, designed shade shape, one shadow only | 0.7–1.8 | Shade flickers on noisy normals; real shadow doubles the drawn one |
| **Drawn colour, unlit** | Light is painted into the colour | None, or a tint per room | 1–2.5 | Object turns and its light turns with it; a second light on top |
| **Low poly** | Cuts at real changes of direction, large flat areas | One light, plane families, soft sky | 1–2 | Random triangles; each its own colour |
| **Clay, handmade** | Rounded slabs, joins, tool marks, visible base | Large lamp, matt, warm return | 1–2 | Even noise everywhere; shiny like wet plastic |
| **Miniature** | Material thicker than scale, board edge, card sky | Lamp large compared with the model | 1–2.2 | Blur is the only proof of size |
| **Minimal, impossible** | Proportion, gaps and shadow carry it; one rule holds | Clear direction, clean gradients | 1–3 | Looks like a prototype because edges and alignments are careless |

### Low poly without looking cheap
Low poly means few **shapes**, not little **care**. It looks like an asset pack or a beginner's scene when each object is one primitive in one colour.
- Cut where the form turns: roof edge, stone corner, bend in a branch. Even triangles over everything look like crumpled paper or gems.
- Bevel or double the edges that catch the light in close views; leave far things plain.
- Give each large surface two or three close tones by cause: wet base, sun side, worn edge. Vertex colour or a quiet painted texture is enough. Keep texture weaker than the facets.
- Facet size follows the camera. Large facets close to the camera look unfinished; small ones far away look noisy.
- Vary families: three trees are one drawing copied three times unless height, lean and gaps differ.
- People obey the same rule: a coat has a collar, folds at belt and elbow, a hem that swings. A box with a hat is a placeholder.
- Test close views (door, window, table) as hard as the wide one. That is where it falls apart.

## Retro
Do not stack every old limit. Choose the two or three that shape the feeling, and keep text and controls clear. Build shapes for the low resolution instead of filtering a modern scene.

| Style | Place | Light | Try | Breaks when |
|---|---|---|---|---|
| **PS1-like** | Chunky, few cuts, small dirty textures, dark recesses, short view | Light in vertices, hard painted shade, blob under feet | 320 × 240, nearest filter, few colours, light vertex snap | Everything shakes; doors unreadable; smooth modern glow on top |
| **N64-like** | Rounded hills, soft small textures, vertex colour, gradient sky | Soft gradients, coloured fog, dark blob | Linear filter, 32–64 px motifs | PS1 shake added by habit; mud without a landing edge |
| **PS2-like** | Longer streets, trim bands, baked shade, repeated signs, drawn far city | Baked rooms, one local light on people, few hot highlights | About 640 × 448, more geometry, less filter | A pixel filter over modern detail |

The names describe a look, not exact hardware.

## Blocks and pixels
| Style | Place | Light | Breaks when |
|---|---|---|---|
| **Voxel** | One cell size, sizes in whole cells, cliffs in steps, neighbours decide the surface | Light flows cell to cell, corner shade, stepped shadows | Mixed cell sizes; bright seams between chunks |
| **Pixel art** | One grid for all, tiles with edge rules, large overlays that hide the grid | Shade steps from the palette, compact shadows | Mixed pixel sizes, half-pixel movement, smooth glow |
| **Pixelated 3D** | Shapes readable at low resolution, camera moves on the pixel grid | Few steps, no thin highlights | Edges crawl in every pan |
| **Few colours, dither** | Colour families with shared darks | Pattern tied to screen or surface, chosen on purpose | Pattern crawls over moving people |

## Flat
| Style | Place | Light | Breaks when |
|---|---|---|---|
| **Painted 2D, layers** | Sky, far, middle, play, front, each with its own speed | One sun across all layers, far ones paler | Feet slide against the ground; empty edges at the end of the camera path |
| **2D with normals** | Painted shapes plus a simple height | Lamp has a height, shapes throw shade | Highlight runs the wrong way on mirrored sprites |
| **Isometric** | Low fronts, clear feet, tops can be lifted | One direction for all tiles | Wrong sorting under bridges and behind counters |
| **Pre-rendered rooms** | One locked camera, depth and shadow from the same file | Everything baked, people lit to match | One pixel of offset; people without contact |
| **2D and 3D together** | The carrier explains the flat thing: paper, screen, wall | Shared palette, shadow softness and edges | One of the two obeys none of the other's rules |

## Theme changes the answers, not the style
- **Horror:** familiar place, one thing wrong; clear way out, unclear rest. Not black everywhere.
- **Cosy:** protected spot, unfinished small task, things with a place. Not everything round and orange.
- **Science fiction:** each system has a shape, a connection and an access. Not light strips on every edge.
- **Fantasy:** magic costs something and changes daily life. Not crystals everywhere.
- **Sport:** equal for both sides, calm behind ball and players, spectacle outside.
- **Party:** four people found at once, shape before colour, room for effects.
- **Table and cards:** hands, faces, cards; the room tells the owner's story from the edge of the view.
- **One room:** change by use and time. **Open world:** a few strong outlines and different districts.

## Mixed sources, one style
Characters, places, effects and UI often come from different hands. Before anything is final, put all in one picture and compare: edge softness, detail per area, darkest and brightest, saturation, shadow colour, outline, resolution. Change the minority, unless its difference has a job and stays tied to it (a radio screen with its own grid, a card symbol, a warning). Never cover the difference with grading.
