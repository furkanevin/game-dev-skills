# Pixel, voxel, retro and 2D characters

Tools, prices, hardware facts and extra checks: [production 3](research/production-and-pipeline-3.md). Style cards: [styles and appeal](research/styles-and-appeal.md), cards i1–i3 and l–v.

## Which is which

| Name | What it is |
|---|---|
| Pixel art | 2D, every pixel placed or approved by hand |
| Voxel | 3D made of equal cubes |
| Blocky | box models with pixel textures |
| Pixelated 3D | normal 3D shown with few pixels, or baked to sprites |
| HD-2D | pixel characters inside a 3D set |
| PS1 / N64 / PS2 look | 3D that follows an old console's limits; each is different |

Choose before the concept, because it changes what a good design is.

| Situation | Usually better |
|---|---|
| Few characters, fixed views | hand pixel art |
| Many moves or directions | 3D baked to sprites |
| Free camera, many outfits | live pixelated 3D, voxel, low poly |
| Many outfits in 2D | puppet 2D |
| Extreme acting | frame-by-frame |

## Pixel art
- Fix native resolution, character height in pixels, canvas, foot pivot and palette first.
- One-colour silhouette → value clusters → colour → outline rule → clean-up.
- At small sizes there is room for one or two identity signs. Emotion goes to posture and to large portraits.
- 3–5 values per material, hue shifts along the ramp, one light direction.
- One pixel size everywhere; whole-number scaling; nearest filtering; no mipmaps.
- Remove stray pixels, uneven curves, and shading that follows the outline instead of the light.
- Mirroring swaps hands and scars. Redraw or accept it knowingly.
- **Generated "pixel art" is not on a real grid** and has thousands of colours **S**. Recover the grid, reduce to the palette, make alpha hard, then redraw eyes, hands and outline. Separate generations do not stay the same character; use them for concepts and portraits.

## 3D baked to sprites
Simple, chunky model → orthographic camera at sprite size → no smoothing → stepped shading → few strong poses → palette and outline pass. Dead Cells works this way at about 50 pixels tall, with normal maps for light **S**. Thicken anything thinner than two pixels. Turn the character, not the light. Count frames × directions × outfits before rendering.

## Live pixelated 3D
Render to a small target and enlarge by whole numbers. Move the camera in whole art pixels and shift the enlarged image by the remainder. An orthographic camera is far easier. Step the animation and limit turning angles to calm the flicker. Draw outlines in the small image.

## Voxel
- One cube size for the whole game. Height bands: 16–24 cubes iconic, 32–48 readable face, 64 or more is sculpting.
- Separate rigid parts with one cube of overlap at joints. Smooth weights turn cubes to rubber.
- Merge faces for file size, but keep loops where something bends.
- Large areas in one colour. Differences between characters are in the outline, not only the paint.
- Corner shadow and soft light carry most of the beauty.

## Retro 3D
Keep model and effects apart: the model must read well with all effects off.

| | PS1 | N64 | PS2, Dreamcast, GameCube |
|---|---|---|---|
| Triangles in modern homage | 300–900 | 300–900 | 1,000–8,000 |
| Texture | 128–256 atlas, hard pixels | 32–64 tiles, soft filter, much vertex colour | 128–512 painted diffuse |
| Motion of the image | jitter and warping | stable | stable |
| Form | segments, mitten hands, painted face | rounded big parts | continuous body, grouped or separate fingers |
| Common error | modern glow over crude mesh | adding PS1 jitter | adding shiny modern materials |

- The era is a limit, not an idea. A revival succeeds through composition, light, sound, writing and motion that are better than the era's average.
- Let the player reduce jitter.
- Paint faces with few strong shapes. Check them at the internal resolution.

## Frame-by-frame 2D
Design for redrawing: few lines, clear shapes, no pattern to trace a hundred times. Model sheet first. Overlay it to stop the head growing and shrinking.

## Puppet 2D
Split at joints, paint the hidden overlap behind each one, prepare alternative hands, mouths and three-quarter heads. Rotate every joint to its limit over magenta; any magenta inside the body is a hole. Strong key poses hide the puppet; even, constant movement reveals it.

## Flat and minimal
Shape, colour and behaviour are all there is, so each needs intent. Different proportions before different colours. Without good motion, sound or writing it is only a shape. Group moving parts with the pivot at the joint. Overlap touching shapes to avoid hairline gaps.

## Pre-rendered sprites
Fix one camera and light for everything. Match alpha handling to avoid dark fringes. Render a normal map if the game lights the sprites.
