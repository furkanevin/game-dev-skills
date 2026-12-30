---
name: vfx
description: Design, build, fix and review the visual EFFECTS of a game - fire, smoke, steam, dust, explosions, rain, snow, splashes, lightning, leaves, hits, slashes, bullets, breakage, magic, warnings, trails, pickups, rewards, card and board effects, screen shake, hit stop - for calm, realistic, competitive, scary, funny and pixel games, in any style. Covers what an effect must tell, timing, drawing, particles, flipbooks, shaders, light on smoke, comfort options and speed on phones and browsers. Use for "make a fire / smoke / rain / explosion / magic effect", "the hit has no impact", "effects look cheap / pasted on", "too much clutter", "smoke looks like balls", "make it cosy", "effect is slow"; Turkish requests too - "efekt yap", "VFX", "ateş yap", "duman", "yağmur", "patlama", "parçacık", "vuruş efekti", "büyü efekti", "efekt ucuz duruyor", "çok karışık", "göz yoruyor". Not for modelling places and their lighting (environment skill), body motion (animation skill), or UI layout.
---

# Visual effects

Goal: the player understands what happened, feels the right amount of it, and is never robbed of the next decision or of peace.

Principles hold in any engine. Worked examples use three.js and Blender.

**Core idea: an effect is evidence.** Something happened, and matter, light and surroundings show it. Every good effect answers four things: what **caused** it, what **material** moved, who or what **received** it, and what **stays** afterwards. A cheap effect is a bright picture with none of these.

**Second idea: the same event is a different effect in a different game.** A fire that blocks a path, a fire one sits beside for ten minutes and a fire in a horror corridor share physics and nothing else. Decide the kind of game before you draw: [kind-of-game.md](references/kind-of-game.md).

**Third idea: the look has a lane.** Realistic, stylised 3D (like an animated film), drawn 2D, pixel: each can be excellent, none is the better one. The game chooses the lane; inside it the effect must be excellent. Lanes and what changes between them: [styles.md](references/styles.md).

## Five mistakes to avoid first
1. **More, brighter, bigger.** In an experiment with 3 018 players, no effects *and* extreme effects both did worse than two middle versions **(S)**. A weak hit usually lacks resistance, direction or silence before it, not particles.
2. **Combat rules in a calm game.** "Win attention, then vanish" is right for a dangerous spell and wrong for a stove, rain on a window or tea. There the effect must be worth ignoring for an hour.
3. **Copying a visible feature.** Rings, sparks and purple smoke are results of somebody's reasons. Take the mechanism, not the look: [cases.md](references/cases.md).
4. **Correct but not loved.** Without faults, and nobody wants to look twice. That happens in every lane, realistic and drawn. Name the one thing people will remember and make it visible in three seconds: [delight.md](references/delight.md).
5. **Judging a still picture.** An effect is a course in time. A beautiful peak frame can be late, cover a face or strobe. Judge the strip, the curves and the running game: [checks.md](references/checks.md).

## Which file
Open only what the task needs. `kind-of-game.md`, `timing.md` and `checks.md` matter in almost every task.

| Task | File |
|---|---|
| What kind of effect does *this* game need; the same event in six games; genres | [kind-of-game.md](references/kind-of-game.md) |
| Calm, realistic, tense, sad and dreamlike effects | [moods.md](references/moods.md) |
| What must be seen first; danger zones; whose effect; twenty effects at once; cameras | [readability.md](references/readability.md) |
| **Before building:** finding, reading and passing on moving references; asking for taste | [looking.md](references/looking.md) |
| **From correct to loved:** the one memorable thing, rhythm, stage, trying directions, honest scores | [delight.md](references/delight.md) |
| Phases, real figures, hit stop, shake, drawing rates, physics speeds | [timing.md](references/timing.md) |
| Fire: candle, stove, camp fire, torch, burning house, embers | [making/fire.md](references/making/fire.md) |
| Smoke, steam, breath, dust, fog wisps | [making/smoke-steam-dust.md](references/making/smoke-steam-dust.md) |
| Explosion, breakage, debris | [making/explosion-and-breakage.md](references/making/explosion-and-breakage.md) |
| Rain, wet surfaces, windows, drips, snow, lightning | [making/rain-snow-storm.md](references/making/rain-snow-storm.md) |
| Splash, ripples, wake, foam, waterfall, pouring | [making/water.md](references/making/water.md) |
| One wind for all particles; leaves, petals, pollen, sand, insects | [making/wind-and-small-life.md](references/making/wind-and-small-life.md) |
| Hits, slashes, bullets, trails, footsteps, blood and its replacements | [making/impact-and-trails.md](references/making/impact-and-trails.md) |
| Magic, shields, poison, healing, portals, warnings | [making/magic-and-warnings.md](references/making/magic-and-warnings.md) |
| Buttons, pickups, rewards, cards, boards, comedy | [making/rewards-and-boards.md](references/making/rewards-and-boards.md) |
| Which lane; the same effect as realistic, stylised 3D, painting, cartoon, low poly, voxel, PS1, pixel, paper, clay | [styles.md](references/styles.md) |
| Particles, flipbooks, meshes, shaders, textures, blending, light on smoke | [craft.md](references/craft.md) |
| Speed, overdraw, phones, browser, first-use stutter | [performance.md](references/performance.md) |
| What players love and hate; shake, flashes, colour vision, options | [players-and-comfort.md](references/players-and-comfort.md) |
| What the effect does for the *place*: storm, fog, torch, fire, card table | [in-the-place.md](references/in-the-place.md) |
| How shipped games solved it, by problem | [cases.md](references/cases.md) |
| Review, tools, seen → cause → test → fix, score | [checks.md](references/checks.md) |

**S** = has a source in `references/research/`; **P** = reported by individual players there; **T** = measured with these tools. Everything else, also every number without a mark, is a starting value: try it, and note beside it what proved right.

**Widen the scope yourself.** When the user asks for "a fire", also settle: how it starts, changes, is put out and what stays; the light on its surroundings; its answer to wind, door and people; near, far and seen from behind; several at once; its sound; reduced motion and flashes; the weak phone. Mention what you settled. Ask only about taste and direction.

## Workflow
Do not start a step before the previous one passes. If a step needs something you do not have (clips, a second person, a device), write down what is missing and what replaces it, mark the result as unconfirmed, and go on.

### 1. Read the game
Running game, not file names: camera, size on screen, art rules, existing effects, wind, light, renderer version, colour pipeline, target device, project notes. Where is the player's eye at the moment of the effect, and what must they do next?
**Repairing?** Record the bad version first with the same seed and camera, write two possible causes, and test which one is true. Then list what stays.

### 2. Write the event sheet
One line each; no drawing yet.
- **Job:** information, weight, life, mood or reward. One leads. What does the player do or feel because of it? What is lost if they miss it?
- **Cause and material:** what moves, from which exact place, driven by what.
- **Receiver:** which surface, person, light or number answers.
- **Attention:** background, local, shared or first.
- **Life:** seconds or hours; how often; how many at the same time.
- **Phases:** before, contact, peak, decay, what stays. What may be missing?
- **End:** cancel, interruption, source switched off, player gone and back.
- **Loved for:** the one thing people will remember, in one sentence, from what the person said they like *and* dislike.
- **Truth:** who may see it, and the real gameplay area and moment it reports.

- **Lane:** realistic, stylised 3D, drawn, pixel … taken from the game's existing pictures. No game yet? Ask which kind it is for. No answer possible? Choose one, say so, and name the kind of game it suits.

If the sheet fits another game unchanged, go back to [kind-of-game.md](references/kind-of-game.md).

### 3. Look at the real thing, then at drawings of it
Collect **moving** references, real ones and from two or three games: how to choose, read and hand them on is in [looking.md](references/looking.md). Reference decides movement; style decides marks.
**Gate:** no building before there are links or clips, a sheet of 6–8 outlines, a short list of measured times and one sentence "from memory I would have done this wrong". If you cannot see video, say so and ask for frames; do not replace them by imagination. When a person decides about taste, let them choose from many clips first.

### 4. Rough timing without beauty
Flat shapes, two greys, final speed, in the real camera with the real animation and sound. Place contact at zero and everything else around it: [timing.md](references/timing.md). Pass: a stranger says what happened, from where, how heavy, and whether it is over. Most effects are won or lost here.

### 5. Shape and values
For anything that shall enchant: three rough versions with different ideas first, then finish one ([delight.md](references/delight.md)).
**Movement first, texture last.** Show the bare white shape moving on black and ask what it is. If the answer is grass, a flag or a wave, stop there: avoid sines for anything that is *made of passing material* (fire, smoke, water, magic); they swing and come back, material leaves.
Build it **large first**: one effect, filling half the picture, in good light, on a test page with grey, bright and dark ground. Only when it holds there does it go into the scene. In a dark, wide scene a weak effect hides, also from you.
Silhouette in black, then three greys, then colour. Leading form first, support quieter, rest empty. Try it on the lightest and the darkest place where it will be seen.

### 6. Choose the cheapest means that keeps what must vary
Particles, drawn frames, mesh with a moving mask, ribbon, decal, volume: [craft.md](references/craft.md). Textures are made for this effect. Default soft circles are the surest sign of a cheap one.

### 7. Join it to the world
In this order: contact at the source → light and shade from the scene on the material → its own light on neighbours → wind, walls, ground → sound → residue. Hide the effect and look only at its surroundings: they should still tell that something was there.

### 8. Remove
Switch off each layer. What nobody misses goes out. Then test repetition: the hundredth time, ten at once, five minutes of standing beside it.

### 9. Inspect in the game
Strip, curves, maps, worst backgrounds, all cameras, ending, reduced settings, slow device: [checks.md](references/checks.md). Every finding is fixed or has a written reason.

### 10. Show it or send it back
The builder does not grade. Use a reviewer who sees the running effect without your explanation; the **lowest** score decides. Alone? Open strips and full-size frames in mixed order, write the faults first and the score last, call it "own, unconfirmed" and take off two points: in our trial the builder gave itself 7 to 9 where a second look gave 4 to 5 **(T)**. Two rounds without success on the same complaint: change the idea, the timing or the means, not the numbers. Show before and after, what remains, and what was not tested. The user gives the final score.

## What makes an effect work
In order of effect:
1. **The right job for this game,** and the right share of attention
2. **Timing:** contact at the right moment, fast start, slower end, silence around it
3. **A clear leading shape** with a direction
4. **A cause and a source** that stay believable while things move
5. **An answer from the surroundings:** light, dent, wetness, dust, somebody reacting
6. **Separation from the background** at real size
7. **Material:** heavy falls, hot rises, thin turns, wet sticks
8. **What stays,** and a true ending
9. **Variation that has a reason,** not noise
10. Fine detail, then glow

## Limits
- AI agents are reliable at sheets, timing tables, scripts, masks, measuring and options. They are weak at judging motion they only see as stills, at organic drawing by code, and at restraint. Plan a reviewer there, and look at strips instead of single frames.
- Say honestly what was seen moving and what only as frames.
- No sound tool? Write the sound list with times anyway; half of weight is heard.
- Flashing light can cause seizures. Prefer one lasting change to a flash, and screen every effect: [players-and-comfort.md](references/players-and-comfort.md).
- Ask before large downloads, accounts or payments. Read licences of effect packs and textures on the official page.
- Learn from admired games; do not rebuild their signature effects.
- Reasons, sources and complete reports: [references/research/README.md](references/research/README.md).
