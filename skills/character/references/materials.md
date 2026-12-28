# Colour, materials, shading

Details and sources: [production 1](research/production-and-pipeline.md), section 6.

## Order
1. Flat local colours from the project's palette.
2. Greyscale: do face and hands separate from the body? Does the body separate from the real background?
3. Large gradients and soft occlusion.
4. Material differences: how each surface answers light.
5. Wear with causes.
6. Final shading in the engine, in the game's light.

If step 2 fails, later steps will not repair it.

## Value and colour
- Few groups: one dominant, one or two supporting, one accent. 60 / 30 / 10 is a starting split.
- Strongest contrast where the player should look. Usually the face, sometimes the hands or the tool.
- Darker feet and lighter upper body ground a figure **S** (Valve). Break this only on purpose.
- Shadows change hue; they do not only go darker. Avoid pure black and white.
- An accent colour works by scarcity. Two accents cancel each other.
- Test for colour-blind players. Never separate characters by hue alone.
- Take the palette from the world: what dyes, metals and dirt exist there?

## Skin
- Warmer at cheeks, nose, ears, knuckles and knees; cooler around eye sockets and jaw.
- Roughness near 0.5–0.7 with an oilier forehead and nose. One even value looks like plastic.
- Thin parts such as ears can glow a little in warm light.
- Stylised skin needs the same logic with fewer steps.

## Cloth, leather, metal, others
| Material | What makes it read |
|---|---|
| Wool | very matte, soft edge light, broad folds |
| Cotton | matte, more small folds, lighter at worn seams |
| Leather | uneven roughness, creases where it bends, darker where hands touch |
| Metal | needs surroundings to reflect; worn bright at edges that rub |
| Plush | pile direction, seams, fuzzy outline |
| Vinyl, toy | clean gloss, mould lines, rounded edges |
| Clay | matte, shallow prints, uneven surface at small scale |
| Wet | darker colour *and* smoother surface; water gathers low |

Three or four clearly different surfaces beat twenty similar ones. Texture detail must be larger than a screen pixel at play distance.

## Texture methods
| Method | Good for | Watch |
|---|---|---|
| Small palette or gradient atlas | low poly, large casts, phones | needs good form and light |
| Vertex colour | low poly, retro, masks | detail depends on vertices |
| Hand-painted | painterly, retro, animals | painting skill |
| Baked from sculpt | realistic, clay, creatures | cage, seams, matching triangulation |
| Procedural then baked | wear, cloth, skin variation | evenness; add causes by hand |

Do not paint directional light into textures that the game will light. In unlit styles you may, with one light direction for all.

## Shading in Blender and three.js
| Look | Travels in glTF | Rebuild in the game |
|---|---|---|
| Standard materials, normal maps | yes | light and environment map |
| Unlit | yes | nothing |
| Vertex colour | yes | nothing |
| Sheen, clearcoat | yes, costs more | cheaper rim or matcap on phones |
| Procedural nodes, colour ramps | **no**, bake them | – |
| Toon steps | no | `MeshToonMaterial` with a small nearest-filtered ramp, or custom |
| Outline | no | flipped hull or post pass |
| Rim, soft skin, matcap, fur | no | shader |

- Colour maps are sRGB; roughness, normal and masks are linear data.
- Standard materials without an environment map look flat or like plastic. Check that first.
- Anime: replace face normals with those of a smooth proxy, light the character separately, keep outline width in a vertex colour channel.
- Outline on hard edges needs separate smooth normals or it splits.
- Grain, low resolution and limited colour can unify a cast, but they cannot hide weak form. Judge the model with effects off too.

## Light is part of the character
Agree on a character light: key direction, fill colour, rim, contact shadow and eye highlight. Test in the brightest and darkest scene. A dark game needs a way to see the face.
