# Character models: appeal and art styles

Research for the `character` skill. Gathered 2026-12-28.

**Evidence labels**

| Label | Meaning |
|---|---|
| **[S]** | Studio-confirmed: official document, studio blog, or a developer quoted in an interview or talk |
| **[A]** | Artist breakdown (an individual artist explaining their own method, not necessarily for the named game) |
| **[3P]** | Third-party: press, wiki, tutorial or analysis |
| **[I]** | My inference or suggested starting value. Untested. |
| *not found* | No evidence located; do not invent it |

A URL applies to the sentence or bullet it sits beside. Unlabelled text in the cards' "proportions", "checklist" and "goes wrong" fields is [I].

---

## Map of all styles

Three questions place any style: **what is it built from** (2D drawing, pixels, voxels, 3D mesh, physical material), **how is it lit and lined** (realistic, painted, cel/ink, flat, hardware-limited), and **how far is it from real proportions**.

```
3D MESH ─┬─ realism ........ b high-end → a grounded → c stylised/painterly
         ├─ drawn look ..... d anime/cel · r ink/comic/cel-painted
         ├─ exaggeration ... e cartoon · f anthro animals · g plush/physics
         ├─ reduction ...... h low poly · q screen/blank avatars · p gothic miniature
         └─ retro hardware . i1 PS1 · i2 N64 · i3 PS2/DC/GC (+handheld)
MATERIAL ... j clay/stop-motion · k toy/felt/paper/wood
CUBES ...... n voxel
PIXELS ..... m hand pixel sprites · o 3D-as-pixels and HD-2D
2D ......... s frame-by-frame · t cutout/skeletal · u flat/minimal · l 2D-in-3D
2D from 3D . v pre-rendered sprites (cousin of o)
```

Neighbours often confused: **i1 vs o** (PS1 imitates hardware faults; o is a clean pixel grid). **m vs o vs HD-2D** (hand-placed pixels; 3D turned into pixels; hand pixels inside a 3D set). **d vs r** (anime conventions vs comic/brush drawing). **s vs t** (redrawn vs puppet). **l** is about placing 2D in 3D and overlaps m and t.

---

## Part 1. Cross-style principles

### 1.1 Silhouette
- Valve starts TF2 characters from the silhouette: it must identify at first read, design problems are solved with silhouette only, interior shapes come second, then model sheet, model, texture. [S] https://cdn.steamstatic.com/apps/valve/2008/GDC2008_StylizationWithAPurpose_TF2.pdf
- TF2 separates classes by silhouette, body proportions, weapons, and shoes, hats and clothing folds; team by colour. [S] same deck.
- Dota 2: identifiable at first glance, and the outline must also show which way the character faces. Complex shapes are balanced by simple rest areas. The pose is part of the design. [S] https://help.steampowered.com/en/faqs/view/0688-7692-4D5A-1935
- Gaps matter: space between arm and body or between the legs keeps the outline from becoming a blob; a little asymmetry helps. [3P] https://unity.com/blog/design-recognizable-video-game-characters
- Kirby's perfect circle made facing direction hard to read from behind in 3D; the developers call it their first design problem. [S] https://www.nintendo.com/sg/interview/arzg/index.html
- **Test [I]:** render flat black on white from front, 3/4, side and **back** (the gameplay view in third person), at gameplay pixel height. Fail if two cast members can be confused or facing cannot be told.

### 1.2 Shape language
- Choose one dominant shape that fits the personality, then mix large, medium and small shapes. [3P] https://unity.com/blog/design-recognizable-video-game-characters
- Usual reading: round = friendly, soft, comic; square = solid, stubborn, protective; triangle/spike = fast, sharp, dangerous. A convention, not a law. [I]
- Inside the face too: small shape changes shift the whole read. [A, Riot artist on a personal piece] https://80.lv/articles/character-design-shape-language-and-readability
- Echo the outline in interior details: TF2 picks cloth folds that repeat silhouette shapes. [S] TF2 deck.
- Blender Studio's *Sprite Fright*: every detail must preserve the shape language; detail that did not was rolled back. But "simple" is not a literal sphere: the head is a complex shape that only *looks* simple (flatter eye plane, shallower back of skull, bean shape in side view). [S, film studio] https://studio.blender.org/blog/sprite-fright-the-illusion-of-simplicity

### 1.3 Proportion (head-to-body)
| Heads tall | Reads as | Evidence |
|---|---|---|
| 1–1.5 | mascot, bean, blob (the head *is* the body) | [I] |
| 2–3 | chibi; head is 1/3 to 1/2 of height; young, soft, funny | [3P] https://www.adobe.com/uk/products/firefly/discover/chibi.html |
| 3–5 | cartoon adult, toy, party character; big hands/feet carry acting | [I] |
| 5–6.5 | stylized hero, comic-book, painterly | [I] |
| 7–8 | realistic adult; also typical of mainstream anime characters | [3P] Adobe page above (anime 7–8) |
| 8–9 | heroic, fashion, fighting-game elegance | [I] |

- A larger head with big eyes reads young/cute/comic; smaller head and longer body older and serious; big hands or feet suggest strength or clumsiness; long thin limbs speed or awkwardness. Keep proportions identical everywhere the character appears. [3P] Unity blog above.
- Raising the eyes relative to nose and mouth ages a face; bigger eyes make it younger. [A] 80.lv shape-language article above.

### 1.4 Detail distribution: big / medium / small
- "Areas of rest": busy texture, strong contrast and saturation are balanced by quiet zones; detail should cover a small share of the character and sit where it matters; detail too small for the game view is noise. [S] Dota guide.
- A Riot character artist keeps the lower torso busy and calves and arms quiet. [A] https://80.lv/articles/character-design-shape-language-and-readability
- **Starting split [I]:** about 70 % of visible area large plain forms, 20–30 % medium, under 10 % small. Never spread buckles, stitches and pores evenly.

### 1.5 Value and colour grouping
- Dota: value matters arguably more than colour; dark at the feet to light at the head; each separate piece gets its own value; more value contrast in the upper torso; no pure black or white; check in greyscale before colouring. [S] Dota guide.
- TF2: highest contrast at chest level where the weapon is held; gradient dark feet to light chest; shadows shift to cool, not black; saturation rises at the light/shadow boundary. [S] TF2 deck.
- Dota colour: one primary plus secondary and tertiary by a harmony scheme; saturation low below, higher above; highest saturation only in very small areas; avoid colours that dominate the map. [S] Dota guide.
- One dominant, one or two support colours, one small accent. [3P] Unity blog.
- **Starting split [I]:** 60 / 30 / 10.

### 1.6 Focal point
- Usually face and hands, or the thing that defines the mechanic (weapon, tool). Give it the highest value contrast, the saturated accent and the densest detail; give nothing else all three. [I, built on the two Valve sources]
- Eyes are worth painting separately: one artist paints the iris as its own texture and inserts it into the eye geometry. [A] https://80.lv/articles/creating-enchanting-stylized-female-knight-using-zbrush-blender

### 1.7 Material contrast
- Three or four clearly different responses (matte cloth, glossy eye, rough leather, metal) read better than twenty similar ones. [I]
- Valorant deliberately keeps material response simple (diffuse, specular, ambient) and builds skin with a mask for reddening in darker areas; without it characters look more "game-like". [S] https://www.riotgames.com/en/news/valorant-shaders-and-gameplay-clarity
- Toy-like *Sprite Fright* keeps textures and specular minimal so sculpted shape dominates; eyes get a single animated highlight. [S] Blender Studio page above.

### 1.8 Asymmetry
- One large asymmetry (scarf, bag, shoulder piece, eyepatch) identifies the character and shows facing; small ones (brow height, mouth corner, collar) make the face alive. Unity blog [3P] supports the large kind; the small kind is [I].
- Do not mirror the face texture if the face is the focal point. [I]

### 1.9 Readability at gameplay distance and on phones
- Judge in context: Valve places the hero on different parts of the map, day and night, at each stage. [S] Dota guide.
- Valorant adds a team-coloured rim (stronger on upper, up-facing edges) and depth-based adjustments so characters separate from the environment; texture-level style stops reading as distance grows. [S] Riot shader blog.
- Overwatch concept artists push big shapes toward the top of characters so they read from far away; skins must not radically change the silhouette. [S] https://overwatch.blizzard.com/en-gb/news/23537427/
- Arc System Works uses contour lines partly to separate a character from a similar-coloured background. [S] https://www.docswell.com/s/ASW_Academy/5LVY67-GG-Toonline-Eng
- **Phone test [I]:** screenshot at the real in-game camera on a 6-inch screen; view at arm's length; desaturate; blur slightly. You should still name who, facing where, holding what, in what mood (mood may come from posture alone). If the character is under ~100 px tall, faces must be readable through eyes and brows only, so enlarge them or use a portrait UI.

### 1.10 Cohesion between character and world
- Overwatch used one hero (Torbjörn) as a test case dropped into environment art to check whether new locations belonged to the same world. [S] https://www.pcgamer.com/how-torbjrn-became-the-art-inspiration-for-all-of-overwatch
- Tango used one toon renderer for both characters and world. [S] https://80.lv/articles/the-making-of-hi-fi-rush-s-3d-toon-rendering-style
- A CD Projekt art lead says Geralt's older stylized face stopped matching the rest of the cast once characters became realistic. [S] https://www.gamepressure.com/newsroom/true-geralt-hes-supposed-to-be-ugly-and-inhuman-the-witcher-devs/z27fa4
- **Rule [I]:** character and world share the same edge softness (bevel radius), texture frequency, shading model and palette logic. Separate them by value, saturation or rim, not by a different style.

### 1.11 Uncanny valley
- Mori's hypothesis: affinity rises with human likeness, then drops sharply for near-but-not-quite likeness, and movement deepens both peak and valley. It is a hypothesis from 1970, not a measured law. [S, original essay in authorised translation] https://spectrum.ieee.org/the-uncanny-valley
- Practical triggers [I]: realism mismatch between parts (real skin on doll eyes), dead or wall-eyed gaze, no wetness or shadow around the eye, mouth moving without cheeks and eyes, perfect symmetry, waxy skin.
- Escape in either direction: stylize consistently, or invest in eyes, lids and facial motion. For a small team, stylize. [I]
- Horror can use the valley on purpose: one controlled wrongness on an otherwise consistent character. [I]

---

## Part 2. Personality in a static model

### 2.1 What carries it
| Channel | Decisions | Notes |
|---|---|---|
| Head and face shape | round / long / square / wedge; chin, jaw, forehead share | first read after silhouette [I] |
| Eyes | size, spacing, height, lid shape (top lid cuts the iris?), pupil size, tilt | half-lids = bored, sly, tired; full ring of white = startled, manic; tiny pupils = feral [I]. Gang Beasts' eyes were added to show facing [S] https://mcvuk.com/?p=215072 |
| Brows | thickness, angle, height, one raised | strongest cheap expression tool; in anime/chibi eyes and brows carry expression while nose and mouth almost vanish [3P] Adobe chibi page |
| Mouth | width, corner direction, teeth, overbite | a slight off-centre corner gives attitude [I] |
| Default expression | the **rest pose of the face** is the character's personality, not neutral | [I] |
| Neutral posture | spine curve, head forward/back, shoulder height, weight side, feet turnout | Dota: pose should reinforce strength, demeanour, speed [S] Dota guide |
| Hands | size, finger thickness, curl at rest | Valorant enlarges hands so weapons read [S] https://inverse.com/gaming/valorant-art-style-interview-moby-francke |
| Costume | job, wealth, climate, care level, what they hide | Harold Halibut's sewn miniature costumes are described as a further storytelling layer [S] https://www.cartoonbrew.com/tech/behind-the-scenes-of-harold-halibut-a-handcrafted-stop-motion-inspired-video-game-241868.html |
| Props | one signature object, ideally with an action verb | Sackboy's zip started with a function [S] https://www.mediamolecule.com/blog/article/from_yellowhead_to_sackboy |
| Wear and flaws | where this body and job would actually wear: knees, cuffs, one repaired strap, chipped tooth, old scar | wear follows contact and gravity, never uniform noise [I] |

### 2.2 How studios start
- ZZZ: personality is considered before appearance and background guides the visual direction. [S] https://www.siliconera.com/interview-preparing-zenless-zone-zero-2-0-and-its-characters/ Creation is cross-department; animators sometimes propose the movement first. [S] https://automaton-media.com/en/news/zenless-zone-zeros-flashy-character-designs-are-a-result-of-the-dev-team-not-wanting-to-settle-on-just-one-character-creation-method-it-would-only-limit-our-ability-to-create-intere/
- Brawl Stars: start from who they are; set an expectation, then twist it (a "ghost" that is a pile of clothes with hoodie and shades); humour is the first spark. [S] https://www.pocketgamer.biz/5-creative-pillars-for-designing-brawlers-in-supercells-brawl-stars/
- Little Nightmares II monsters: exaggerate features or start from how the enemy must function; that becomes the dominant design element (a doctor who walks on the ceiling, a teacher with a long neck). [S] https://www.unrealengine.com/developer-interviews/how-little-nightmares-ii-plumbs-the-depths-of-adolescent-angst
- Dishonored: exaggerate from a real base. Arkane wanted slightly exaggerated characters in the manner of adventure-book illustration and rejected photorealism. [S] https://www.vice.com/en/article/behind-the-scenes-of-idishonoredi-an-interview-with-the-creators-of-the-epic-dystopian-game

### 2.3 Method: one line → model [I]
1. **Sentence:** "A ___ who wants ___ but ___." Example: *a retired boxer who wants to be taken seriously as a baker but breaks everything he holds.*
2. **Three adjectives + one contradiction.** big, careful, proud + clumsy. The contradiction is what makes the design memorable.
3. **One exaggeration** that states the main adjective (hands twice as large).
4. **One dominant shape** (square torso) and **one counter-shape** for the contradiction (tiny round apron bow).
5. **Posture:** where is the weight, chin and shoulders? (chest out, elbows held in so he does not knock things over).
6. **Face at rest:** brows, lids, mouth (concentrating frown, tongue corner).
7. **Costume in three layers:** base (what they always wear), role (what the job or wish adds), trace (what happened to them: flour, old tape on a knuckle).
8. **One prop** with a verb (a too-small whisk).
9. **Palette:** dominant from role, accent from the wish.
10. **Test:** silhouette only, then grey, then ask someone for three adjectives. Two of three must match. If not, make the exaggeration bigger before adding detail.

### 2.4 Cast contrast [I, grounded in the TF2 and Dota readability sources]
Make a table with one row per character and these columns; no two rows may match in more than two:
height class · width class · dominant shape · head shape · posture line · dominant hue · value key (dark/mid/light) · one big asymmetry · signature prop · material accent.
Then line the whole cast up in black silhouette at one scale. Also check the lineup under colour-blind simulation: separation must survive without hue.
Customisable party games where everyone shares one body (beans, blobs) separate players by colour, hat and face instead; then the base must stay plain (see card g).

---

## Part 3. Style cards

Forgiveness = how much a small team can get wrong and still look good: **high / medium / low**.

### a) Grounded realism
- **Subtypes:** historical/western, low fantasy, contemporary crime or survival, military.
- **References:** The Witcher 3 (Geralt), Red Dead Redemption 2 (Arthur Morgan), Kingdom Come: Deliverance, Mafia.
- **Why it works:** believable anatomy with a few chosen, memorable features; history written on clothes and skin. [I]
- **How it was made:** CD Projekt's Geralt face is a blend of the first game's Geralt and a real man's face; the stylized original no longer matched a realistic cast; for Witcher 3 they kept the recognised face even though an art lead disliked the straight nose profile. [S] https://www.gamepressure.com/newsroom/true-geralt-hes-supposed-to-be-ugly-and-inhuman-the-witcher-devs/z27fa4 Rockstar's pipeline for Arthur's costume and wear: *not found*. A press comparison shows an earlier, less conventionally attractive Arthur concept. [3P, leak-based, weak] https://tech4gamers.com/arthur-morgan-originally-designed-to-be-less-attractive
- **Proportions:** 7–7.5 heads; mass carried by clothing, not by inflated muscles.
- **Face and eyes:** real asymmetry, pores at low strength, wet line on lower lid, lid shadow on the eye, brow and beard shape carry identity.
- **Hair/fur:** layered hair cards with a clear clump silhouette; beard breaks the jaw line.
- **Hands:** true size; knuckle creases, nails, dirt where used.
- **Clothing:** 3–4 real layers with thickness at edges, straps that attach to something, weight and sag.
- **Texture and shading:** PBR; roughness variation matters more than colour noise; wear follows use.
- **Lighting:** good environment light, soft key, contact shadow; skin scattering. Flat ambient light kills it.
- **Goes wrong:** mannequin face (perfect symmetry, no wetness); uniform grunge; floating gear; a realistic head on a game-standard body; scan-like noise with no design.
- **Forgiveness:** **low.** Every mismatch shows.
- **Checklist:** [ ] identifiable in silhouette by 2+ items [ ] eyes have lid shadow and highlight [ ] three materials distinct in grey light [ ] every wear mark has a cause [ ] holds up under flat light and hard side light [ ] matches environment fidelity.

### b) High-end realism (principles only)
- **Subtypes:** cinematic scan-based, sci-fi photoreal, stylized-human-in-photoreal-world.
- **References:** The Last of Us Part II, Pragmata, God of War Ragnarök.
- **Why it works:** life in eyes and micro-motion; one carefully protected signature (Diana's hair). [I]
- **How:** Naughty Dog overhauled eyes because earlier ones only worked under some lights and angles: new photo reference, screen-space shadows from lashes and lids, separate retro-reflective eyes for animals and infected. [S via press] https://www.gamesradar.com/the-last-of-us-2-is-so-detailed-naughty-dog-had-to-overhaul-their-rendering-to-get-characters-eyes-perfect An animator built an emotion system from sculpted basic expressions plus small eye darts so faces react during play. [S] https://blog.playstation.com/2020/08/28/the-story-behind-the-last-of-us-part-iis-staggeringly-realistic-in-game-character-facial-animation/ Capcom nearly cut Diana's long hair to a bob for cost, kept it because it expresses her and is seen from behind; strand hair at under 20,000 strands. [S via press] https://automaton-media.com/en/news/pragmata-developers-considered-giving-diana-a-bob-cut-to-reduce-rendering-costs-but-scrapped-the-idea-in-favor-of-a-more-character-appropriate-hairstyle/ Capcom says restrictions limited how openly android-like Diana's expression could be, so it is carried by small gestures. [S] https://automaton-media.com/en/news/pragmata-devs-struggled-with-conveying-dianas-android-like-vibes-in-a-global-cultural-context-screwing-her-head-off-like-arale-chan-wouldve-been-difficult-to-achieve-says-d/ Capcom's asset tools: ZBrush, Maya, Houdini, Substance, with scan cleanup. [S] https://80.lv/articles/pragmata-interview-how-capcom-delivered-a-stunning-new-sci-fi-ip-with-re-engine
- **Proportions:** real. **Face/eyes:** layered eye (cornea, iris depth, caruncle, tear line). **Hair:** strands or dense cards. **Hands:** full detail with posed rest curl. **Clothing:** simulated, seam-accurate. **Shading:** scattering skin, anisotropic hair. **Lighting:** needs the engine's best.
- **Goes wrong:** uncanny valley; static face on a detailed head is worse than a simple face.
- **Forgiveness:** **very low**; not a target for small teams. Borrow: eye shadowing, eye darts, one signature feature, "design for the view the player actually sees".
- **Checklist:** [ ] eyes alive at 3 light angles [ ] gaze converges on a target [ ] the gameplay-view side (often the back) is designed [ ] no part is a visibly lower fidelity.

### c) Stylized realism / painterly
- **Subtypes:** sculpted-painterly (Dishonored), hand-painted-over-3D (Arcane), clean illustrative shooter (TF2, Valorant, Overwatch), stylized PBR (rich materials on exaggerated forms).
- **References:** Dishonored 1/2, Team Fortress 2, Valorant, Overwatch, Psychonauts 2 (cartoon edge).
- **Why it works:** exaggerated, planed forms plus controlled value; reads at distance and ages well.
- **How:**
  - Arkane: anatomy expert consulted, slightly exaggerated characters, no chase of photorealism [S] https://www.vice.com/en/article/behind-the-scenes-of-idishonoredi-an-interview-with-the-creators-of-the-epic-dystopian-game ; a painter known for hand-painted faces did initial character designs [3P] https://gamesbeat.com/how-dishonoreds-artists-created-an-oppressive-world-from-scratch/
  - Valve: Leyendecker-style warm-to-cool shading, red-tinted terminator, rim highlights instead of outlines, half-Lambert. [S] TF2 deck.
  - Riot: clean lines, tidy gradients, angularity fixed as the graphic language; bigger hands for weapon reading; runs on very weak hardware [S] https://inverse.com/gaming/valorant-art-style-interview-moby-francke ; editable gradient ramp for diffuse, team-colour rim, characters use a small set of textures and vertex-colour masks [S] https://www.riotgames.com/en/news/valorant-shaders-and-gameplay-clarity
  - Overwatch: push-further exaggeration came from a senior art director [3P] https://www.pcgamer.com/how-torbjrn-became-the-art-inspiration-for-all-of-overwatch
  - Arcane (TV series, reference look): hand-painted textures with light and shadow painted by artists, 2D effects over 3D. [3P] https://www.redsharknews.com/why-netflixs-arcane-looks-so-good-how-fortiche-ramped-up-the-animation-pipeline
  - Psychonauts 2: hand-painted textures from concept and material reference [S] https://doublefine.com/news/bringing-the-psychonauts-to-life
- **Proportions:** 5–7 heads; chest, hands, feet enlarged by type.
- **Face and eyes:** strong planes, simplified skin, exaggerated nose/jaw/brow; eyes slightly larger than real with painted highlight and lid line.
- **Hair/fur:** big sculpted locks with painted streak highlights; no individual strands.
- **Hands:** 110–130 % of realistic; flat planes, thick fingers.
- **Clothing:** thick, few folds placed to echo the silhouette; chunky buckles.
- **Texture and shading:** hand-painted albedo with gradients and baked AO, soft ramp, rim. A common artist route: bake AO, normals and position maps, drive colour gradients from them, then paint. [A] https://80.lv/articles/stylized-character-production-tips-and-tricks
- **Lighting:** one warm key, cool fill, rim; survives simple lighting because much is in the texture.
- **Goes wrong:** realistic texture on stylized form; noise in every area; painted light that contradicts real light; "generic hero-shooter" sameness; exaggeration too timid.
- **Forgiveness:** **medium.** Good forms forgive simple materials; hand-painting skill is the bottleneck.
- **Checklist:** [ ] planes visible in grey [ ] greyscale gradient leads to the face/chest [ ] folds repeat the big shape [ ] no pure black/white [ ] separates from map by value or rim [ ] highlight in both eyes.

### d) Anime / cel
- **Subtypes:** 2D-faithful (fighting games), soft-cel open world, urban stylized, comic-rock toon, chibi.
- **References:** Guilty Gear Xrd/Strive, Genshin Impact, Zenless Zone Zero, Hi-Fi Rush.
- **Why it works:** the artist, not the light, decides where shadows and lines fall.
- **How:**
  - Arc System Works (Xrd): goal of removing every "3D-like" tell; about 40,000 polygons per character; no reliance on normal maps; designers control cel shading; characters get their own light so faces stay readable; shadow colours authored in texture; lines baked into geometry edges; limited keyframe animation. [S via press, Japanese] https://game.watch.impress.co.jp/docs/news/691725.html
  - Outlines: inverted hull, width per vertex (vertex-colour alpha, 0.5 = normal, 0 = none, 1 = max), separate tuning for hair. [S] https://www.docswell.com/s/ASW_Academy/5LVY67-GG-Toonline-Eng
  - Genshin: "PBR-based stylized rendering" keeping light and shadow response [S] https://www.docswell.com/s/UnityJapan/KWRPQ5-210617-unity-dojo20211mihoyozhenzhongyi ; the face-shadow threshold texture is documented by community recreations, not by the studio [3P] https://erichu33.github.io/ASPDocs/en/articles/face-shadow-map-creation-and-baking-workflow.html (tool documentation for the general technique, not for Genshin)
  - Hi-Fi Rush: custom deferred toon renderer for characters and environment, toon face shadows, 60 fps. [S] https://80.lv/articles/the-making-of-hi-fi-rush-s-3d-toon-rendering-style
  - ZZZ: cross-department character creation; animators sometimes propose the movement first. [S] https://automaton-media.com/en/news/zenless-zone-zeros-flashy-character-designs-are-a-result-of-the-dev-team-not-wanting-to-settle-on-just-one-character-creation-method-it-would-only-limit-our-ability-to-create-intere/
  - Normal editing: mixing torso normals toward a cylinder calms the shadow line. [A] https://80.lv/articles/making-3d-cel-shading-move-more-naturally-stay-consistent
- **Proportions:** 6.5–8 heads, long legs, narrow waist; chibi 2–3.
- **Face and eyes:** large eyes with painted iris gradient and fixed highlights; brows often drawn over hair; tiny nose with little or no shadow; mouth small and placed per view. Face normals smoothed or replaced so no muddy shadow appears.
- **Hair/fur:** solid tapered clumps, big to small, with a painted highlight band; hair is silhouette.
- **Hands:** slim, simplified, clear negative space between fingers.
- **Clothing:** hard-edged shadow shapes placed by hand; asymmetry and accessories are typical.
- **Texture and shading:** 2-tone (sometimes 3) ramp, shadow colour painted (hue-shifted, not black), per-vertex or mask control of shadow threshold, rim, outline.
- **Lighting:** character-specific light direction; scene light only tints.
- **Goes wrong:** ordinary toon shader on unedited normals (dirty face); constant-width black outline that breaks at corners and thickens at distance; skin shadow grey; the model looks right only from front; moving lights make shadows swim.
- **Forgiveness:** **low to medium.** A simple 2-tone is easy; faces that look right from all angles are hard.
- **Checklist:** [ ] rotate light 360°: face never shows a broken shadow [ ] 3/4 view matches the drawing [ ] outline width stable near and far [ ] shadow colour hue-shifted [ ] highlight stays in the eyes [ ] hair reads as 5–12 clumps.

### e) Western cartoon
- **Subtypes:** feature-animation cartoon, rubber hose (1930s), flat graphic TV style, grotesque/wonky, toy-cartoon.
- **References:** Cuphead (2D, rubber hose), Psychonauts 2, Team Fortress 2 (its cartoon edge), *Sprite Fright* (film reference).
- **Why it works:** bold shape contrast and squash-and-stretch-friendly forms; comedy is built into proportion.
- **How:** Studio MDHR inked by hand; as long as rubber-hose limbs and pie eyes were present anything fit, and pushing further helped. [S] https://www.gamedeveloper.com/business/road-to-the-igf-studio-mdhr-s-i-cuphead-i- Blender Studio: big simple shapes, thick hair strands, minimal textures, fake wrinkles instead of volume compression, mouths slid and turned toward camera. [S] https://studio.blender.org/blog/sprite-fright-the-illusion-of-simplicity Double Fine applies deliberate "wonkiness", avoiding straight lines and squares (said of the world design). [S] https://doublefine.com/news/making-psychonauts-2
- **Proportions:** 2.5–5 heads; extreme contrasts (huge torso, tiny legs).
- **Face and eyes:** white sclera with readable pupils, brows detached if needed, mouth shapes as graphic cut-outs, teeth that change shape.
- **Hair/fur:** one or a few solid shapes.
- **Hands:** often 3 fingers plus thumb; large, gloved.
- **Clothing:** shapes that extend the body's design; no realistic fold noise.
- **Texture and shading:** flat colour, gentle gradients, soft or 2-tone light.
- **Lighting:** forgiving; needs separation from the background.
- **Goes wrong:** timid exaggeration; smooth primitives stacked with no flow (looks like a placeholder); realistic detail on toy forms; every character the same big-eyed face.
- **Forgiveness:** **medium-high** to look acceptable, hard to look distinctive.
- **Checklist:** [ ] one extreme proportion per character [ ] readable as a doodle [ ] straight-against-curve in limbs [ ] expression readable from brows alone [ ] cast differs in shape, not just colour.

### f) Anthropomorphic animals
- **Subtypes:** funny-animal (human body, animal head), semi-anthro (animal posture that uses hands), quadruped realistic (Stray), storybook flat.
- **References:** Liar's Bar, Night in the Woods, Stray (non-anthro counterpoint), Zenless Zone Zero's animal characters.
- **Why it works:** species gives instant silhouette and stereotype to play with or against. Night in the Woods' cast became animals partly because its artist drew them better than real people [S] https://www.gamedeveloper.com/business/road-to-the-igf-infinite-fall-s-i-night-in-the-woods-i- , a practical lesson: pick the figure your team can draw well
- **How:** Liar's Bar is a first full game by an Ankara studio founded by two artists; press calls the cast a grim take on Zootopia-like animals. [3P] https://gameworldobserver.com/2024/10/21/liars-bar-100k-ccu-steam-curve-animation-turkey-success Developer breakdown of its character art: *not found*. BlueTwelve used office cats and video reference. [S] https://80.lv/articles/stray-developers-talked-about-the-real-cats-that-inspired-them
- **Proportions:** 3–6 heads; species head enlarged; neck thickness chooses the archetype.
- **Face and eyes:** choose eye logic (human sclera = expressive; dark animal iris = cuter or wilder); muzzle shorter than real for cute, longer for sly or old; brows added even if the animal has none; mouth line must be visible from the game camera; ears act as second brows.
- **Hair/fur:** clumped silhouette at cheeks, elbows, tail; flat painted fur or shell fur, chosen for the whole cast.
- **Hands:** human-like hands with species pads/claws; if they hold cards or guns, size them for that.
- **Clothing:** strongest route to personality; must accommodate ears, muzzle, tail.
- **Texture and shading:** 2–4 fur colour zones (muzzle, belly, back, accents) placed to frame the face.
- **Lighting:** moody interiors need a face key or eye glint.
- **Goes wrong:** human head with animal mask feel; realistic fur on cartoon face; species indistinct (all dogs); dead eyes in dark rooms; muzzle clipping when talking.
- **Forgiveness:** **medium**: less uncanny than humans, but mouths and necks are tricky.
- **Checklist:** [ ] species readable in silhouette [ ] emotion readable from ears + lids + mouth [ ] hands can hold the game's objects [ ] tail has a place in clothing [ ] eyes catch light at the table/camera.

### g) Soft plush animals and physics toys
- **Subtypes:** fluffy plush (Party Animals), smooth vinyl bean (Fall Guys), jelly brawler (Gang Beasts), blank dough human (Human Fall Flat).
- **References:** Party Animals, Fall Guys, Gang Beasts, Human Fall Flat, PEAK.
- **Why it works:** small soft body that fails funnily; almost no anatomy to get wrong; players project onto it.
- **How:**
  - Gang Beasts: the design came out of physics experiments: short legs because an invisible ball sits between them, no feet because feet snagged, flat colours were placeholder art people liked, solid white eyes to show facing, no neck. [S] https://mcvuk.com/?p=215072
  - Fall Guys: shape inspired by a chunky yeti vinyl toy a UI artist had designed; costumes and patterns help players find themselves in crowds; artists advise simplifying and zooming out because small details get lost. [S] https://blog.playstation.com/?p=224711
  - Human Fall Flat: inspired by the clip-art white man, deliberately abstract so it does not stand between player and game. [S] https://www.fanatical.com/en/blog/human-fall-flat-stumbling-upon-a-physics-based-gem
  - Party Animals: 45 base characters, many with ironic names (a gorilla called Barbie). [3P] https://en.wikipedia.org/wiki/Party_Animals_(video_game) Developer account of its fur and design: *not verified* (the dev-log page was unreachable).
- **Proportions:** 1.5–3 heads; torso and head often one mass; stubby limbs; oversized hands for grabbing.
- **Face and eyes:** two eyes, minimal mouth; eyes big enough to show direction; expression from eye shape swaps, mouth decal, and body.
- **Hair/fur:** shell fur or fur cards for plush; keep face fur very short.
- **Hands:** mitten, maybe one thumb.
- **Clothing:** hats, full-body costumes; must follow the wobble; face openings placed on big costumes.
- **Texture and shading:** saturated flat colour, soft gradient AO, fuzzy rim for plush, low-gloss plastic for vinyl.
- **Lighting:** bright soft key, clear contact shadow (grounding is most of the charm).
- **Goes wrong:** too much anatomy; glossy plastic when plush was intended; costumes hiding eyes or colour ID; fur shimmering at distance; all players identical in a fight.
- **Forgiveness:** **high** for the model; the physics and wobble are the real cost.
- **Checklist:** [ ] facing readable from any angle [ ] player ID in under a second in a pile-up [ ] looks funny lying on its face [ ] eyes visible with every costume [ ] no detail smaller than the eye.

### h) Low poly that still looks beautiful
- **Subtypes:** faceted flat-shaded; smooth-shaded chunky; gradient-atlas; flat colour untextured; pixel-textured 3D (A Short Hike).
- **References:** Untitled Goose Game, A Short Hike, Totally Accurate Battle Simulator, Grow Home.
- **Why it works:** every edge is a design decision; consistency across world and cast; colour and light do the work of detail.
- **How:** House House came to the goose from a stock photo and wanted a very expressive third-person body used like a puppet for an audience [S] https://www.gamedeveloper.com/game-platforms/road-to-the-igf-house-house-s-i-untitled-goose-game-i- ; its flat untextured low-poly look is visible on screen, but a developer statement about it was *not found* on the page opened. A Short Hike's developer wanted a readable 3D world from as few pixels as possible; that choice set flat cohesive shading, no anti-aliasing and a soft outline so objects stay readable. [S] https://blog.playstation.com/2021/08/05/crafting-a-tiny-open-world-a-look-behind-the-scenes-at-the-creation-of-a-short-hike/ Gradient/palette atlases imitate light, shadow and colour transitions with tiny textures. [A] https://80.lv/articles/elevating-gradient-texturing-to-a-standard-workflow-in-blender
- **Proportions:** 2.5–5 heads; simple tapered limbs.
- **Face and eyes:** eyes as geometry, decals or painted dots; brows as separate shapes; skip the nose or make it one wedge.
- **Hair/fur:** solid sculpted mass with 3–6 big facets.
- **Hands:** mitten + thumb, or 3 fingers.
- **Clothing:** colour blocks; belt/collar as one loop each.
- **Texture and shading:** *Faceted:* flat normals, visible planes, needs planned triangle flow so facets describe form. *Smooth:* soft normals plus marked sharp edges, bevels on silhouette. Gradient per part (darker low, lighter high) adds richness.
- **Lighting:** carries the style: directional key, coloured ambient, AO, contact shadow, gentle fog.
- **Goes wrong:** random triangulated noise; uniform grey-lit flat colour (looks like untextured asset); mixed asset packs with different bevel and palette; high-poly sphere eyes on a faceted head.
- **Forgiveness:** **high**, the best option for a small team, if one palette and one edge rule are enforced.
- **Checklist:** [ ] facets follow anatomy/form [ ] one palette file for cast and world [ ] same facet size across assets [ ] readable with no texture [ ] has a gradient or AO, not only flat fills.

### i1) PS1 era
- **Subtypes:** faithful PS1; "PS1.5" (clean low-res); pre-rendered-background homage; **lo-fi horror** (the best-known modern use); photo-face.
- **In plain words:** Edges jiggle, textures swim, pixels stay hard-edged.
- **References:** Final Fantasy VII, Crash Bandicoot, Spyro; Crow Country, Mouthwashing, Signalis.
- **Why it works:** low fidelity leaves gaps the imagination fills; abstraction is appealing.
- **How:** Hardware causes: polygons were placed from 2D screen coordinates and snapped to whole pixels (vertex jitter); textures were mapped without perspective correction (affine warping); no depth buffer; nearest-neighbour sampling and no mipmaps (shimmer). [3P] https://hackaday.com/2026/02/06/why-playstation-graphics-wobble-flicker-and-twitch/ Colour per vertex (Gouraud) let FF7, Crash and Spyro make smooth characters without textures. [3P] https://pikuma.com/blog/how-to-make-ps1-graphics Texture cache was 2 KB and VRAM 1 MB, hence tiny textures. [3P] https://en.wikipedia.org/wiki/PlayStation_technical_specifications Crow Country's creator started from primitive shapes and argues abstraction makes characters more appealing. [S] https://www.gamesradar.com/games/survival-horror/indie-devs-discuss-why-low-poly-works-so-well-for-horror-i-actually-think-those-limitations-encourage-weird-unique-compromises Emulation steps [3P guide] https://www.3daistudio.com/blog/ps1-graphics-how-to-make-ps1-style-3d-models
- **Originals that still look good:** untextured vertex-coloured casts (FF7 field models, Spyro) age best because nothing blurs or warps inside a flat colour. [I]
- **Modern revivals:** Crow Country, Mouthwashing, Signalis.
- **Proportions:** chunky 3–5 heads, or near-real with crude geometry (more eerie).
- **Face and eyes:** painted into the texture; eye-swap frames; unblinking painted eyes help horror.
- **Hair/fur:** textured shell and a few alpha cards.
- **Hands:** mitten or fused fingers.
- **Clothing:** painted: folds, stains, buttons.
- **Texture and shading:** 64–256 px, nearest sampling, vertex colour, dithering, no normal maps.
- **Lighting:** darkness, one hard or vertex light, fog.
- **Goes wrong:** modern AO/bloom over crude mesh; filtered textures; mixed texel density; wobble strong enough to nauseate; face unreadable at the chosen resolution.
- **Forgiveness:** **high** for modelling, medium for texture painting.
- **Checklist:** [ ] one texel density [ ] face readable at internal resolution [ ] silhouette readable in fog [ ] wobble adjustable or mild [ ] no modern effects leaking.

### i2) N64 era
- **Subtypes:** flat/vertex-coloured mascot; soft-filtered textured platformer; N64-style demake.
- **In plain words:** Smooth, soft and a bit blurry instead of jittery; bright mascot shapes.
- **References:** Super Mario 64, Banjo-Kazooie, Ocarina of Time; Cavern of Dreams, Pseudoregalia.
- **Why it works:** big rounded forms and saturated colour read well; the blur gives a toy-like softness. [I]
- **How:** Hardware causes: perspective-correct mapping and a depth buffer (stable, unlike PS1); only 4 KB of texture memory; a three-point "bilinear" filter that smears small textures. [3P] https://www.copetti.org/writings/consoles/nintendo-64/ The same analysis notes some characters used flat sprite quads to save polygons. Cavern of Dreams' developer set out to recapture N64 adventure-platformers (Banjo, Mario 64, Ocarina). [S] https://mcvuk.com/games/when-we-made-cavern-of-dreams/ Polygon counts per original character: *not found*.
- **Originals that still look good:** Mario and Banjo: a few big parts, saturated flat colours, face features large for 320×240. [I]
- **Modern revivals:** Cavern of Dreams; Pseudoregalia (visual judgement [I]; developer statement *not found*).
- **Proportions:** 2–3.5 heads, big hands and feet.
- **Face and eyes:** large painted eyes, often swapped for blinking; simple mouth.
- **Hair/fur:** solid shapes.
- **Hands:** mitten or 3–4 thick fingers.
- **Clothing:** colour blocks.
- **Texture and shading:** 32–64 px, bilinear-blurred, heavy vertex colour. [I]
- **Lighting:** simple directional plus baked vertex colour; fog.
- **Goes wrong:** crisp modern textures (loses the softness); PS1 jitter added out of habit; thin detail that smears.
- **Forgiveness:** **high**.
- **Checklist:** [ ] soft filtering, not nearest [ ] no vertex jitter [ ] features readable at 320×240 [ ] rounded big masses.

### i3) PS2 / Dreamcast / GameCube era (and handheld 3D as a subtype)
- **Subtypes:** PS2 painted-texture realism (survival horror); Dreamcast/GameCube cel-shaded colour (see also card r); **handheld 3D (DS/PSP)**.
- **In plain words:** Enough polygons for real shapes, but no modern material effects: what you see is mostly the painted texture.
- **References:** Silent Hill 2, Jet Set Radio, The Wind Waker; Bomb Rush Cyberfunk, Hollowbody.
- **Why it works:** clean mid-poly silhouettes and hand-painted textures; nothing hides weak painting and nothing overwrites good painting. [I]
- **How:** PS2 had a fixed pipeline with Gouraud or flat lighting. [3P] https://www.copetti.org/writings/consoles/playstation-2/ Dreamcast added mip-mapping, environment mapping and better filtering. [3P] https://www.copetti.org/writings/consoles/dreamcast/ Hollowbody's solo developer limits himself to diffuse textures and low-poly assets because PS2 had no normal-map or PBR workflow out of the box; he reports it also kept scope manageable and used photo textures. [S] https://80.lv/articles/how-hollowbody-blends-silent-hill-inspirations-with-cyberpunk-horror Jet Set Radio is credited as the first cel-shaded game, a reaction to the many sci-fi and fantasy Sega games. [3P] https://en.wikipedia.org/wiki/Jet_Set_Radio **Handheld:** DS 3D was capped at about 2048 triangles per frame on a 256×192 screen, with perspective correction, Gouraud shading and nearest-neighbour textures (a crisp pixel look). [3P] https://www.copetti.org/writings/consoles/nintendo-ds/ Developer breakdowns of DS/PSP character art: *not found*, so no separate card.
- **Originals that still look good:** Toon Link, Jet Set Radio's Beat (strong shapes + flat colour survive upscaling). [I]
- **Modern revivals:** Bomb Rush Cyberfunk (Jet Set Radio successor in look [I]), Hollowbody.
- **Proportions:** any; realism at 7–7.5 heads or stylised 3–6.
- **Face and eyes:** painted face, few bones or swaps.
- **Hair/fur:** chunks plus alpha cards.
- **Hands:** separate thumb and fused or simple fingers. Handheld: mitten.
- **Clothing:** folds painted into diffuse.
- **Texture and shading:** diffuse only, 128–512 px [I].
- **Lighting:** baked or vertex light, fog, a few dynamic lights.
- **Goes wrong:** adding PBR shine; muddy brown photo textures with no value plan; assuming "PS2 look" means PS1 wobble.
- **Forgiveness:** **medium**: needs real texture painting.
- **Checklist:** [ ] diffuse only [ ] face painted at readable density [ ] silhouette carries identity [ ] no PS1 artefacts.

**The three eras in one line each:** PS1 jitters and warps with hard pixels; N64 is stable and blurry; PS2/DC/GC is cleaner with painted detail and, sometimes, cel outlines.

### j) Clay / stop-motion
- **Subtypes:** scanned physical puppets, sculpted-digital clay, pre-rendered clay sprites, plasticine toy.
- **References:** Harold Halibut, Armikrog, The Neverhood.
- **Why it works:** the hand is visible: asymmetry, fingerprints and real cloth give warmth nothing else does.
- **How:** Slow Bros sculpted clay puppets with sewn costumes, photo-scanned them, then did all facial variation and keyframing digitally after finding true stop-motion impractical for gameplay; non-sculptors learned by doing. [S] https://www.cartoonbrew.com/tech/behind-the-scenes-of-harold-halibut-a-handcrafted-stop-motion-inspired-video-game-241868.html Digital imitation: fingerprint normal maps, dents, vertex noise. [3P, a procedural Blender clay shader with cracks and fingerprints] https://80.lv/articles/clay-d-oh-a-clay-shader-for-blender
- **Proportions:** 3–5 heads; thick ankles and wrists (armature logic).
- **Face and eyes:** bead or glass eyes, heavy lids, mouth as replacement shapes.
- **Hair/fur:** rolled strands or one pressed mass; wool.
- **Hands:** chunky with visible joins.
- **Clothing:** real-weave cloth with oversize stitches (miniature scale).
- **Texture and shading:** matte with slight oil sheen, soft scattering, fingerprints at miniature scale.
- **Lighting:** small soft studio lights, shallow depth of field sell the miniature.
- **Goes wrong:** smooth CG with a fingerprint texture pasted on; perfect symmetry; full-size fabric weave that breaks scale; interpolation too smooth (step the animation).
- **Forgiveness:** **medium.** Scanning needs craft and cleanup; digital clay is forgiving if lumps are sculpted, not only textured.
- **Checklist:** [ ] no mathematically perfect primitive [ ] prints/tool marks visible in close-up only [ ] cloth weave reads as miniature [ ] matte under soft light [ ] world built in the same material.

### k) Material-led looks (toy, vinyl, felt, yarn, paper, wood, diorama)
- **Subtypes:** plastic diorama figurine; designer vinyl; yarn/wool; felt and stitched fabric; paper flat or folded; cardboard; carved and jointed wood; ceramic; brick/block.
- **References:** Link's Awakening (2019), Yoshi's Woolly World / Crafted World, Paper Mario, LittleBigPlanet (Sackboy), Kirby's Epic Yarn.
- **Why it works:** a familiar real object tells the player how it behaves and forgives stiff motion.
- **How:**
  - Link's Awakening: diorama look chosen with tilt-shift to echo a small-but-vast Game Boy world. [S, quoted in] https://en.wikipedia.org/wiki/Link%27s_Awakening_(2019_video_game)
  - Good-Feel knitted real items to set the look and textures; costly in time. [S via press] https://www.gamesradar.com/obviously-yoshis-woolly-worlds-development-involved-actual-knitting
  - Epic Yarn Kirby began as one strand: simple round shape, then legs and eyes. [S] https://iwataasks.nintendo.com/interviews/wii/kirbysepicyarn/0/1/
  - Paper Mario: 3D polygons drawn to feel like a picture book with paper-thin characters. [S] https://iwataasks.nintendo.com/interviews/3ds/papermario/0/1/
  - Sackboy: handmade materials (buttons, patches, hessian) survived every redesign; proportions came from programmer placeholder art; cloth wrinkles carry expression. [S] https://www.mediamolecule.com/blog/article/from_yellowhead_to_sackboy
- **Proportions:** 2–3.5 heads.
- **Face and eyes:** the material dictates: buttons, beads, stitched mouth, printed decal, cut paper.
- **Hair/fur:** yarn loops, felt flaps, moulded plastic.
- **Hands:** stub, mitten, peg.
- **Clothing:** separate pieces that could physically exist (stitched, glued, snapped on).
- **Texture and shading:** the material is the style: edge thickness, seams, mould lines, grain direction, fuzz rim.
- **Lighting:** soft box lighting, strong contact shadows, shallow depth of field.
- **Goes wrong:** material applied as a flat texture with no edge behaviour (yarn with no fuzz silhouette, paper with no thickness); wrong physical scale; mixed materials with no logic; motion that contradicts the material.
- **Forgiveness:** **high** for plastic/wood/paper, **low-medium** for yarn and fur.
- **Checklist:** [ ] identify the material from a screenshot at game size [ ] edges and seams behave like it [ ] world shares the material logic [ ] face made of plausible parts.

### l) 2D-in-3D, billboard, puppet
- **Subtypes:** billboard sprites; HD-2D pixel characters in 3D sets; cut-out skeletal puppets; paper-doll; 8-direction pre-rendered sprites.
- **References:** Octopath Traveler, Cult of the Lamb, Don't Starve.
- **Why it works:** drawing controls appeal completely; 3D world adds depth and light.
- **How:** Massive Monster moved from flat side-scrollers, placed sprites and faux-3D structures in Unity and tuned angles for camera [S] https://unity.com/blog/games/recipe-behind-smash-hit-cult-of-the-lamb ; Klei drew mostly in Flash and chose a Burton/Gorey/Addams look for expressive, appealing creepiness [S] https://www.gamedeveloper.com/design/road-to-the-igf-klei-entertainment-s-i-don-t-starve-i- ; Octopath's producer wanted classic pixels not to look dated and relied on the engine's strength in 3D to make them look new [S] https://www.unrealengine.com/spotlights/octopath-traveler-s-hd-2d-art-style-and-story-make-for-a-jrpg-dream-come-true
- **Proportions:** 1.5–3 heads; big head for the tilted camera.
- **Face and eyes:** large simple eyes; separate views for front/back/side.
- **Hair/fur:** drawn silhouette.
- **Hands:** tiny or absent.
- **Clothing:** flat shapes, strong outline.
- **Texture and shading:** unlit or gently lit sprite; rim or outline to separate; fake contact shadow is mandatory.
- **Lighting:** the world carries it.
- **Goes wrong:** floating sprites; paper-thin reveal when the camera orbits; pixel density mismatch; lighting on sprites that ignores the scene.
- **Forgiveness:** **high** if someone can draw; view directions multiply work.
- **Checklist:** [ ] shadow under feet [ ] camera cannot reach a breaking angle [ ] consistent pixel/line density [ ] facing readable.

### m) 2D pixel art sprites
- **Subtypes:** **by height:** tiny (8–16 px: symbol-like, 1–3 colours per part), small (16–32 px, Stardew/Celeste class), medium (32–64 px, room for faces), large (64–128+ px, near illustration). **By palette:** hardware-like 8-bit, 16-bit, free modern palette. **By view:** side, top-down ¾, isometric. Size bands are [I].
- **In plain words:** Every dot is placed or approved by hand on a small grid and shown enlarged.
- **References:** Celeste, Stardew Valley, Owlboy, Blasphemous, Shovel Knight, Into the Breach.
- **Why it works:** missing information makes the player fill gaps; too much resolution turns it into ordinary illustration. [A] https://www.slynyrd.com/blog/2023/11/26/pixelblog-47-tiny-pixels
- **How:** Work in **clusters** (connected patches of one colour), starting big and refining; this is how Pedro Medeiros teaches it. [A] https://medium.com/pixel-grimoire/how-to-start-making-pixel-art-2-bcd705cb04d7 At tiny sizes one pixel of movement can turn a head or change posture, and much expression comes from animation. [A, slynyrd link above] Shovel Knight built on the NES palette, adding four colours it lacked. [3P] https://en.wikipedia.org/wiki/Shovel_Knight Stardew Valley's pixel art is by its sole developer. [3P] https://en.wikipedia.org/wiki/Stardew_Valley Team process for Celeste and Blasphemous sprites: *not found*.
- **Proportions:** 2–3 heads at small sizes (head carries identity); 5–7 heads only from about 64 px up. [I]
- **Face and eyes:** under 16 px: two dots or none; 16–32 px: eyes as 1–2 px, mouth usually omitted; give personality in **separate large portraits** for dialogue (Celeste shows these on screen).
- **Hair/fur:** one strong coloured mass; often the identity mark.
- **Hands:** 1–4 px blobs; make the held item big.
- **Clothing:** 2–3 value blocks; one accent.
- **Texture and shading:** 3–4 value ramp per material with hue shift; **outlines:** full dark outline (safest), coloured/selective outline, or none when value contrast is guaranteed. [I]
- **Lighting:** painted in; one consistent light direction.
- **Goes wrong:** noise (single stray pixels); "pillow shading" from edges inward; mixed pixel sizes (scaled or rotated sprites); non-integer scaling; character the same value as the background.
- **Forgiveness:** **medium**: tiny sprites are forgiving, animation and 4–8 directions multiply work.
- **Checklist:** [ ] readable as a one-colour silhouette [ ] one pixel size everywhere [ ] integer scaling [ ] no orphan pixels [ ] separates from the background in greyscale.

### n) Voxel characters
- **Subtypes:** **blocky box characters** (a few large cuboids with pixel textures, Minecraft class; technically box models in a voxel world); **low-resolution voxel sculpt** (about 8–24 voxels tall: Crossy Road class); **medium** (Trove class, about 24–48); **fine voxel** (64+, sculpted look); **destructible voxel worlds** (Teardown, where the world is the voxel star). Resolution bands are [I].
- **In plain words:** Built from little cubes, like digital toy bricks.
- **References:** Minecraft, Crossy Road, Trove, Teardown.
- **Why it works:** one rule unifies everything; the cube grid forces simple, readable shapes. [I]
- **How:** Crossy Road's art was made in the voxel editor Qubicle. [3P] https://www.pocketgamer.biz/making-of-crossy-road/ A voxel creature artist (Fugl) animates by building a separate model per frame (4–6 frames), says this hides the hard cube edges, keeps one or two colours on large areas for consistency, and uses MagicaVoxel. [A] https://www.gamedeveloper.com/art/art-design-deep-dive-the-gorgeous-voxel-creatures-of-i-fugl-i- Teardown's levels are destructible voxels. [3P] https://en.wikipedia.org/wiki/Teardown_(video_game) Minecraft's world is made of voxel blocks. [3P] https://en.wikipedia.org/wiki/Minecraft
- **Proportions:** 2–3 heads; head as wide as or wider than body.
- **Face and eyes:** eyes as 1–2 dark voxels or painted pixels; mouth optional.
- **Hair/fur:** stepped layers that change the outline.
- **Hands:** cube ends; no fingers at low resolution.
- **Clothing:** colour bands and belt rows.
- **Texture and shading:** flat colour per voxel or pixel texture; ambient occlusion in corners.
- **Lighting:** soft directional + AO is most of the quality.
- **Goes wrong:** mixed voxel sizes; speckled per-voxel colour noise; voxelised high-detail meshes that read as mush; rotating single voxels off the grid.
- **Forgiveness:** **very high** for boxy, medium for fine voxel sculpts.
- **Checklist:** [ ] one voxel size [ ] face readable at game distance [ ] cast differs in outline, not only colour [ ] large areas one colour.

### o) 3D shown pixelated: low-res rendering, 3D-to-sprite, and HD-2D
- **Subtypes:** **real-time low-resolution 3D** (A Short Hike); **3D rendered into 2D sprite frames** (Dead Cells); **HD-2D** (hand-drawn 2D pixel characters inside 3D sets: Octopath). HD-2D is *not* 3D characters shown pixelated; only the world is 3D.
- **In plain words:** Either a 3D model is drawn with very few pixels, or 3D is used to manufacture sprites. Unlike PS1 style, there is no hardware jitter or warping: it is a chosen, clean pixel grid.
- **References:** A Short Hike, Dead Cells, Octopath Traveler.
- **Why it works:** pixel charm with 3D reuse, rotation and lighting.
- **How:** A Short Hike: the developer wanted a readable 3D world from as few pixels as possible, which led to flat shading, no anti-aliasing and a soft outline; players can change pixel size. [S] https://blog.playstation.com/2021/08/05/crafting-a-tiny-open-world-a-look-behind-the-scenes-at-the-creation-of-a-short-hike/ Dead Cells: a very basic 3D model from a 2D model sheet, rendered tiny without anti-aliasing (character about 50 px), exported per frame with a normal map for a simple toon shader; keyframed pose-to-pose; armour and old parts are reused. [S] https://www.gamedeveloper.com/production/art-design-deep-dive-using-a-3d-pipeline-for-2d-animation-in-i-dead-cells-i- Octopath II: pixel characters can look like flat paper against 3D, so camera and art were tuned around that. [S] https://www.unrealengine.com/developer-interviews/octopath-traveler-ii-builds-a-bigger-bolder-world-in-its-stunning-hd-2d-style
- **Proportions:** 2–4 heads; thicken limbs and props so they survive the pixel grid.
- **Face and eyes:** flat colour decals of 1–3 px; portraits for emotion.
- **Hair/fur:** solid mass, no strands.
- **Hands:** blocks; oversize weapons.
- **Clothing:** big colour blocks.
- **Texture and shading:** flat or 2-step toon; textures matter little below about 64 px tall.
- **Lighting:** strong two-tone; outline for separation.
- **Goes wrong:** thin parts flickering as they cross pixels; pixel crawl when the camera moves; textures finer than the pixel grid; UI and world at different pixel sizes.
- **Forgiveness:** **high** (often the easiest route to animated "pixel art" with AI-assisted 3D [I]).
- **Checklist:** [ ] silhouette stable while rotating [ ] no sub-pixel parts [ ] one pixel size [ ] outline or contrast against background.

### p) Handcrafted gothic miniature (storybook horror)
- **References:** Little Nightmares 1/2, Inside, Limbo.
- **Why it works / how:** tiny vulnerable hero against exaggerated adults. Six's yellow raincoat gives a strong silhouette that stands out from muted, unpleasant surroundings and signals she does not belong; the game has no dialogue, so designs are deliberately over the top. [S] https://geekculture.co/preview-little-nightmares-hands-on-interview/
- **Proportions:** child 3–4 heads; monsters break one proportion violently (arms, neck, belly).
- **Face and eyes:** hero's face hidden or minimal; monsters' faces wrong in one way. **Hair:** shadow mass. **Hands:** monsters' hands large and active. **Clothing:** one saturated garment for hero, grimy layers for others. **Shading:** muted, textured, matte. **Lighting:** the style depends on it: pools of light, silhouettes, depth fog.
- **Goes wrong:** everything dark and equal; hero lost in background; gore instead of proportion. **Forgiveness:** **medium** (lighting skill).
- **Checklist:** [ ] hero found instantly in greyscale [ ] monster identified by silhouette [ ] one accent colour [ ] still reads with face hidden.

### q) Expression-by-screen and blank avatars (co-op comedy)
- **References:** R.E.P.O., Content Warning (players type a text face), PEAK.
- **Why it works:** body carries comedy; face is a tiny high-contrast channel players control. Content Warning lets players compose the face from typed characters (common knowledge of the game; the source pages refused automated fetch, so verify). Studio design reasoning for R.E.P.O./PEAK faces: *not found*.
- **Proportions:** 2–3.5 heads; floppy neck or jaw for voice activity. **Face:** emissive screen, decal, or two big eyes; mouth opens with voice. **Hair:** none; hats. **Hands:** mitten or claw. **Clothing:** single-colour body = player ID. **Shading:** flat, slightly glossy; emissive face readable in dark. **Lighting:** must read in darkness.
- **Goes wrong:** players indistinguishable in dark; face invisible from behind (add a back marker); body so plain it has no charm.
- **Forgiveness:** **very high.**
- **Checklist:** [ ] ID colour visible in the darkest level [ ] talking is visible [ ] back view distinct [ ] funny as a ragdoll.

### r) Ink, comic-book and cel-painted 3D
- **Subtypes:** comic ink over painted textures (Borderlands); sumi-e brush (Ōkami); clear-line, Moebius-like (Sable); bright toon (The Wind Waker); graffiti cel (Jet Set Radio). Anime cel stays in card d.
- **In plain words:** 3D made to look drawn: outlines and flat or painted colour.
- **References:** Borderlands, Ōkami, Sable, The Wind Waker, Jet Set Radio.
- **Why it works:** outlines separate characters from any background; the look ages slowly. [I]
- **How:** Borderlands changed late from a gritty realistic look that clashed with its tone and resembled competitors; 2D sketch style was translated to 3D. [S via press] https://gameinformer.com/2025/08/28/the-behind-the-scenes-story-of-the-art-style-swap-that-saved-borderlands-1 Ōkami moved to cel shading partly because realistic rendering strained the PS2, which then led to the brush mechanic. [3P] https://en.wikipedia.org/wiki/%C5%8Ckami Sable's team fitted art and game together from the start: *detail not verified on an opened page*. Wind Waker's team chose cel shading early after a realistic-leaning prototype felt ordinary. [S] https://www.nintendo.com/en-gb/Iwata-Asks/Iwata-Asks-The-Legend-of-Zelda-The-Wind-Waker-HD/The-Legend-of-Zelda-The-Wind-Waker-HD/1-How-Toon-Link-Was-Born/1-How-Toon-Link-Was-Born-807128.html
- **Proportions:** free, usually exaggerated 3–7 heads.
- **Face and eyes:** clear drawn features; line brows.
- **Hair/fur:** shaped clumps with drawn strand lines.
- **Hands:** outlined, slightly large.
- **Clothing:** painted folds and hatching.
- **Texture and shading:** hand-painted lines in texture plus inverted-hull or edge-detect outline.
- **Lighting:** few hard bands.
- **Goes wrong:** outline filter on a realistic texture; line width that shimmers or vanishes with distance; lines in texture at a different weight from outlines.
- **Forgiveness:** **medium** (flat-colour variant high).
- **Checklist:** [ ] line weight consistent at all distances [ ] 2–3 light bands [ ] painted lines follow form.

### s) Hand-drawn 2D, frame by frame (includes rubber hose and watercolour)
- **Subtypes:** rubber hose 1930s (Cuphead); clean ink insects (Hollow Knight); watercolour (Gris); painted HD.
- **In plain words:** Each pose is a new drawing.
- **References:** Cuphead, Hollow Knight, Gris.
- **Why it works:** total control of shape and motion.
- **How:** Cuphead's assets were made with traditional animation and deliberate imperfections after 1930s cartoons. [3P] https://en.wikipedia.org/wiki/Cuphead Hollow Knight's hand-drawn sketches were scanned into the engine and the team chose to keep art simple to control scope. [3P, citing developers] https://en.wikipedia.org/wiki/Hollow_Knight Gris comes from Conrad Roset's watercolour work. [3P] https://mcvuk.com/development-news/50-shades-of-gris-how-nomada-studio-created-a-game-that-evolves-visually-not-only-mechanically/
- **Proportions:** 1.5–4 heads.
- **Face and eyes:** large simple eyes; blank masks read well (Hollow Knight).
- **Hair/fur:** one flowing shape.
- **Hands:** gloves or none.
- **Clothing:** one cloak or dress shape that shows motion.
- **Texture and shading:** flat fill or wash; line style is the signature.
- **Lighting:** painted; rim or value separation.
- **Goes wrong:** too much detail to redraw; inconsistent volume between frames; character lost in a painted background.
- **Forgiveness:** **low** (rubber hose, watercolour) to **medium** (simple shapes).
- **Checklist:** [ ] can be redrawn in under a few minutes [ ] silhouette per pose [ ] stands out from background.

### t) Cutout / skeletal 2D
- **Subtypes:** flat puppet with jointed parts; mesh-deformed; paper doll.
- **In plain words:** One drawing cut into pieces and moved like a puppet.
- **References:** Darkest Dungeon (see also Cult of the Lamb in card l, technique not verified).
- **Why it works:** one rich drawing gets reused for every animation; gear swaps are cheap.
- **How:** Darkest Dungeon art is drawn in Photoshop and animated in Spine. [S] https://www.gamedeveloper.com/audio/road-to-the-igf-red-hook-studios-i-darkest-dungeon-i-
- **Proportions:** any; side view favoured.
- **Face and eyes:** swap parts.
- **Hair/fur:** separate layers with sway.
- **Hands:** a few swappable hand drawings.
- **Clothing:** layered flaps.
- **Texture and shading:** painted or flat with heavy line.
- **Lighting:** flat plus effects.
- **Goes wrong:** visible seams at joints; rubbery stretching; everything moving evenly like a paper toy.
- **Forgiveness:** **medium-high**.
- **Checklist:** [ ] joints hidden at extreme poses [ ] snappy key poses [ ] swaps for hands and mouth.

### u) Flat vector, minimal and abstract characters
- **Subtypes:** geometric shapes (Thomas Was Alone); icon-like sprites (Baba Is You); flat vector mobile; abstract dots and lines.
- **In plain words:** A shape and a colour are the whole character.
- **References:** Thomas Was Alone, Baba Is You, Mini Metro (no characters; a flat-design reference).
- **Why it works:** instant readability on phones; the player projects personality.
- **How:** Thomas Was Alone's characters are simple coloured rectangles, each given a name and personality through narration and abilities. [3P] https://en.wikipedia.org/wiki/Thomas_Was_Alone
- **Proportions:** free.
- **Face and eyes:** none or two dots.
- **Hair/fur:** none.
- **Hands:** none.
- **Clothing:** colour = identity.
- **Texture and shading:** flat; optional soft gradient.
- **Lighting:** none or a simple drop shadow.
- **Goes wrong:** shapes too similar; colour as the only difference (colour-blind players); no motion or voice to carry personality.
- **Forgiveness:** **very high** to draw, hard to make charming.
- **Checklist:** [ ] told apart in greyscale [ ] personality shows in motion [ ] readable at 24 px.

### v) Pre-rendered 3D sprites
- **Subtypes:** 1990s glossy (Donkey Kong Country); isometric ARPG (Diablo II); modern toon-rendered sheets (close to card o).
- **In plain words:** Make it in heavy 3D once, photograph each pose, play the photos in a 2D game.
- **References:** Donkey Kong Country, Diablo II.
- **Why it works:** detail far beyond what the runtime could draw.
- **How:** Rare rendered 3D models on Silicon Graphics workstations and compressed them into SNES sprites. [3P] https://en.wikipedia.org/wiki/Donkey_Kong_Country
- **Proportions:** any; exaggerate so it survives downscaling.
- **Face and eyes:** bold features.
- **Hair/fur:** masses.
- **Hands:** slightly large.
- **Clothing:** strong material contrast.
- **Texture and shading:** rendered, then often hand-touched.
- **Lighting:** baked into the frames; one direction for all.
- **Goes wrong:** plastic sameness; light not matching the scene; jagged edges and halos; huge frame counts.
- **Forgiveness:** **medium** (high if frames are scripted from Blender [I]).
- **Checklist:** [ ] one camera and light rig for all sprites [ ] clean alpha edges [ ] readable at final pixel height.

### Smaller looks, kept as subtypes
- **Chibi / super-deformed** (under cards d, m, o): head one third to one half of height, few details. [3P] https://en.wikipedia.org/wiki/Chibi_(style) Risk: every character looks the same; differ by hair and prop.
- **Claymation scans as collage** (under j): Hylics uses claymation graphics for a surreal world. [3P] https://en.wikipedia.org/wiki/Hylics
- **Rubber hose** (under s). **Watercolour** (under s; in 3D under r). **Handheld 3D** (under i3).
- **Photo collage / FMV / paint-over**: not researched; flagged thin.

---

## Part 4. Style selection guide [I]

| Genre | Good first choices | Why | Watch out |
|---|---|---|---|
| Action / brawler | c, d, r, o, v | strong silhouettes and attack poses | detail noise in motion |
| RPG | d, m, o (HD-2D), c, a, chibi | portraits plus small field figures | two scales must look like one person |
| Platformer | m, s, e, h, i2, u | side or follow camera, instant read | background competing with the hero |
| Shooter | c, r, a, i3 | friend/foe at distance | dark-on-dark, cosmetic clutter |
| Strategy / tactics | m, v, h, n, u | tiny units: shape + team colour | faces wasted at distance |
| Simulation / management | h, m, n, k, u | hundreds of agents, cheap variants | too many unique parts |
| Puzzle | u, k, m, j | clarity first | decoration that hides state |
| Narrative / adventure | j, k, c, f, s, r, m with portraits | faces and costume tell the story | stiff faces in close-up (b) |
| Horror | i1, i3, p, a, m | gaps, light, silhouette | everything equally dark |
| Party / co-op | g, h, q, n, f | readable, funny in motion | players indistinguishable |
| Mobile (any genre) | u, h, k, m, n, o | small screen, cheap rendering | thin parts, low contrast |
| Sandbox / survival | n, h, l | player building, many variants | mixed scales |
| Racing / sports | h, g, d, i3 | helmet/kit colour as identity | face effort nobody sees |
| Fighting | d, c, r, s, v | close camera, pose clarity | weak profile silhouette |
| Visual novel / card battler | d, c, s, t | illustration carries it | inconsistent portraits |

**By camera distance (character height on screen):** over about 40 % → face quality decides (a, b, c, d, f, j, r); 15–40 % → shape and colour blocks (e, g, h, i, k, s, t); under 15 % → silhouette and one accent (m, n, o, q, u, v).

**By team skill:** none in art → u, n, h, o; one generalist → g, h, i1, i2, k, o; a 2D illustrator → t, s, l; a pixel artist → m, o; a 3D painter → c, i3, r; a strong character artist plus technical artist → a, b, d, c.

**By tone:** slapstick → g, e, q; dry or dark humour → f, l, p; creepy-funny → q, i1; dread → i1, i3, p, a; warm → j, k, m, s; epic → a, c, d, v.

**Forgiveness, roughly easiest first:** u (to build), n boxy, q, h, o, i1, i2, g body, k plastic, t, l, e, f, m, i3, r, v, j, p, s, c, fur/yarn, d, a, b.

---

## Evidence gaps
- Developer breakdowns of DS/PSP character art, per-character polygon counts for N64 originals, Celeste and Blasphemous sprite process, Sable art method, Pseudoregalia art direction: not found.
- Thin cards: i2 and i3 originals (judgement), t (one verified example), u, v (Diablo II sprite method not verified on an opened page), photo/FMV collage (not researched). Most hardware facts come from third-party technical analyses, not console makers.
- Rockstar's character pipeline for Arthur Morgan: not found.
- Liar's Bar developer breakdown of characters: not found.
- R.E.P.O. and PEAK face/character design reasoning: not found.
- Genshin face shading from miHoYo itself: not found (community only).
- Guilty Gear GDC 2015 handout PDF: host refused connection; used Japanese press report and ASW's own line-control slides instead.
- Head-count and percentage numbers in the cards: mostly [I]; no studio publishes them in the sources opened.
- Content Warning's text-face system: not confirmed on an opened page.
- TF2 developer commentary and the full Overwatch GDC talk were not watched; only slides and written pages were used.
