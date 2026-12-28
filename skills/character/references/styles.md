# Styles

What holds each style together, what breaks it, and how to choose. Full cards with sources, studio methods and proportions for 23 styles: [research/styles-and-appeal.md](research/styles-and-appeal.md). Search it by the card letter. Pixel, voxel, retro and 2D build steps: [2d-voxel-retro.md](2d-voxel-retro.md).

**S** = sourced in the report. The rest is judgement.

## Choosing

Answer in this order. Taste comes third, so that it chooses among styles that can work.

1. **Camera.** Character height on screen decides where quality goes.
   - Over 40%: the face decides. Realistic, painterly, anime, animal, clay, ink.
   - 15–40%: shape and colour blocks decide. Cartoon, plush, low poly, N64-like, material looks, puppet 2D.
   - Under 15%: silhouette and one accent decide. Pixel, voxel, minimal, pixelated 3D.
2. **What the team can finish, for the whole cast, with animation.** One great model and nine weak ones is a weak style choice.
3. **Tone and the user's taste.** Ask for loved *and* disliked examples and why. Disliked ones often say more.
4. **What motion exists.** Realistic bodies expose every motion fault. Stylised, stepped or physical motion forgives.
5. **World cost.** The environment must reach the same style. Price it now.

| Tone | Good places to start |
|---|---|
| Slapstick | plush and physics toys, cartoon, blank avatars |
| Dry or dark humour | realistic-ish people in coarse rendering, animals, gothic, retro |
| Dread | PS1/PS2 looks, gothic miniature, realism with restraint |
| Warm | clay, material looks, pixel, low poly |
| Epic | painterly, realism, anime |
| Cool, fast | anime, ink, painterly shooter |

**How forgiving, easiest first:** minimal, blocky voxel, blank avatar, low poly, pixelated 3D, PS1/N64, plush body, plastic toy, puppet 2D, cartoon, animals, pixel art, PS2, ink 3D, clay, painterly, hand-drawn frames, fur and yarn, anime faces, realism, high-end realism.
Easy to build is not easy to make charming.

## Detail level
Detail is right when the player notices the person, not the detail, and when every part of cast and world can reach it.
- Too little: areas look unfinished rather than calm. Fix with better big shapes, value steps and edge treatment before adding texture.
- Too much: the eye finds no resting place, small forms flicker, and weak parts stand out.
- A modest model with real materials, good light and performed motion can carry a whole game. If the budget is short, spend it on face, hands, light and motion.

## The styles

**Realistic, grounded.** Held together by believable anatomy and a life written on clothes and skin. Needs layered cloth with thickness, roughness variation, lid shadow and a wet line at the eye, contact shadow, performed motion. Breaks with perfect symmetry, even grunge, floating gear and flat light. Low forgiveness.

**High-end realism.** Principles only for small teams: eyes that work in every light **S**, small gaze movements during play **S**, one protected signature even when it costs **S**, and design for the side the player sees.

**Painterly and stylised realism.** Exaggerated planes and controlled value. Start from silhouette; dark feet to light chest; contrast near the face and weapon; shadows shift hue instead of going black **S** (Valve). Breaks with realistic texture on stylised form, timid exaggeration and noise everywhere.

**Anime and cel.** The artist, not the light, decides where shadow and line fall **S**. An anime face is a set of drawings: it is *redesigned* at each angle, so front, three-quarter and profile must each look right. Use a head sheet with 8–10 marked angles from front to back, and compare the model at each one. Needs edited normals, a character light, hue-shifted shadow, line width per vertex, and hair as a few large clumps. Breaks with a stock toon shader on raw normals, grey shadows and one-width outlines.

**Western cartoon.** Bold shape contrast that acting can squash and stretch. One tradition decides everything. Breaks when primitives are stacked without flow and every character has the same big-eyed face.

**Animals with human lives.** Species gives instant identity and a stereotype to use or fight. Decide the eye type (visible white is expressive, dark iris is cute or wild), muzzle length, ears as second brows, and what the hands must hold. Fur: one treatment for the whole cast. Breaks with a human wearing an animal mask, realistic fur on a cartoon face, or eyes lost in dark rooms.

**Plush and physics toys.** Weight, squash and helplessness are the character. Let the physics shape the body **S** (Gang Beasts). Plush needs seams, pile direction and fuzzy edges; vinyl needs clean gloss. Breaks with too much anatomy, hidden eyes and players who look the same in a pile.

**Low poly.** Every edge is a decision, and colour and light do the work of detail. Choose *faceted* (planes follow the form) or *smooth* (soft normals, marked edges) and keep to it. One palette for cast and world, gradients or occlusion on large areas. Breaks with random triangles, flat grey light and mixed asset packs.

**Realistic-ish people, coarsely rendered.** Near-real proportions with simple faces, plain clothes, few colours, low resolution or grain. Works for dry humour and unease because the image takes itself seriously. Needs a strong world and good light. Breaks when it looks merely unfinished: clean default materials, empty light, idle poses.

**PS1.** Hard pixels, vertex jitter, warping textures, painted faces. **N64.** Stable, rounded, blurry, vertex colour. **PS2 generation.** Real shapes with painted diffuse and no modern material effects. An old look alone reads as outdated. Successful revivals pair period form with today's composition, light, sound and motion.

**Clay and stop-motion.** The hand is visible: uneven forms, prints, real cloth, small studio lights, stepped motion. Sculpt the unevenness; do not only texture it. Breaks when fabric weave is full-size on a miniature.

**Material looks** (toy, felt, yarn, paper, wood, cardboard). One material logic for the character *and* the world, including edges, thickness, seams and how it moves. Breaks when the material is only a flat texture.

**2D in a 3D world.** Drawing controls appeal, 3D gives depth. Needs a contact shadow, matching light and a camera that cannot reach the breaking angle.

**Gothic miniature.** A small, vulnerable figure in an oversized hostile place. Light pools and one clear accent. Monsters break one proportion hard.

**Blank or screen-faced avatars.** The body carries comedy; eyes and mouth are a small, high-contrast signal, ideally driven by voice. The body itself still needs charm. Needs a readable back view and identity in the dark.

**Ink, comic and flat-line 3D.** Line quality is the style. Texture lines and outline must have one weight. Breaks with an outline filter over realistic textures.

**Pixel art, pixelated 3D, voxel, frame-by-frame, puppet 2D, flat and minimal, pre-rendered sprites:** see [2d-voxel-retro.md](2d-voxel-retro.md).

## Mixing styles
Safe when one style leads and the other has a job (2D faces on 3D bodies, pixel characters in 3D sets). Shared palette, edge softness and light tie them. If the mix has no reason, choose one.

## Style sheet to keep with the project
Head ratio · edge softness · smallest allowed detail · texture density · palette with values · shading model and shadow colour · outline rule · eye construction · hand construction · hair or fur construction · cloth fold rule · wear rule · three "never" items.
