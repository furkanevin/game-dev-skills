# Game Dev Skills

**Skills that teach AI coding agents how to make games that look and feel right.**

An AI agent can write a character controller in a minute. It can also give you sliding feet, a hand floating in the air, and a hit that lands without weight, then tell you all tests pass. These skills give the agent a working method, numbers to aim for, and a list of what to check before it says "done".

They are written for small teams and solo developers.

## What it produces

### Character: from a concept picture to a model in the engine

![Left: the concept painting of an old toad ticket inspector in a navy coat. Right: the finished real-time model in three.js, whole body and face](docs/media/character-concept-vs-game.jpg)

*Left: the approved concept, made with an image generator. Right: the real-time model in three.js, not a paint-over. Built entirely by script: 44 000 triangles, 2k textures, 54 bones, a 4.5 MB file.*

![The toad inspector standing, showing his ticket punch, bending and twisting, and walking, while he blinks and the coat folds](docs/media/character-in-motion.gif)

*Test poses in the engine. Blinking, gaze, coat folds and the swinging hem are calculated live. These are poses for checking the model, not finished animation. [Video](docs/media/character-in-motion.mp4)*

What still falls short: the shoulder and sleeve joint, thick cloth in motion and tool detail. The person who asked for it gave it about 7.5 out of 10.

### Animation: the same clip in Blender and in the game

![Three synced views of a man smashing a bottle on a card table: plain in Blender, in the game from the side, and as the player sees it](docs/media/animation-blender-vs-game.gif)

*Same clip, same camera, same frame. If the game version differs from Blender, something in the export or the game code is damaging the clip. The skill has the agent check exactly this. [Video](docs/media/animation-blender-vs-game.mp4)*

<sub>The bottle scene uses ready-made characters, so it shows the motion, not our modelling. Man: [Einar](https://studio.blender.org/characters/einar/) by Blender Studio, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), changed for the game. Other people and arms: [Microsoft Rocketbox](https://github.com/microsoft/Microsoft-Rocketbox), MIT.</sub>

## Skills

| Skill | What it covers | Status |
|---|---|---|
| [**character**](skills/character/SKILL.md) | How a character looks: idea and unity, personality, cast, 23 styles, form, living eyes and mouth, clothes that fold and lag, materials, AI and scripted making, rig readiness, review | First version |
| [**animation**](skills/animation/SKILL.md) | Walking, combat, objects, hands, face and acting, creatures, camera and hit feel, secondary motion, export from Blender to three.js, review | First version |
| [**environment**](skills/environment/SKILL.md) | How a place looks and feels: idea, layout, scale, modelling trees, ground, rock, water, props and buildings, light, wind and movement, what causes a feeling (fear, liminal, home, island and more), styles, speed, review | First version, least tested |
| [**vfx**](skills/vfx/SKILL.md) | How effects look, move and inform: fire, smoke, steam, rain, snow, wind, water, hits, breakage, magic, warnings, table and card games; calm, realistic, scary, funny and competitive games; styles, light, comfort, speed, review | First version, least tested |

New skills are added after they have been needed in real work, not before.

## How the character skill works

It starts from one claim: a character is good when body, face, clothes, material, motion and world give the same answer to "who is this?". An odd hat is not an idea.

1. **Read the game**, then fill in a short unity sheet. Costume items come last and each needs a *because*.
2. **Learn from references by function**, with a counter-example, instead of copying the visible feature.
3. **Choose style and route** by camera, tone and what the team can finish.
4. **Grey first.** No colour until posture and silhouette carry the attitude.
5. **Finish in the engine**, bend it, and look at it in the real scene.
6. **Measure, do not guess.** A script lays the render over the drawing and says how far each edge and landmark is off.
7. **Inspect without a fault list.** A script checks every pair of parts in every pose, compares the game model with its source, and compares it with the concept by region. Each finding is fixed or explained.
8. **Make the face and clothes able to live.** Eyes with depth, lids and a gaze; cloth that folds from joint angles instead of stretching like rubber.
9. **Review by someone who did not build it.** The lowest score decides.

## How the environment skill works

It starts from two claims: a place is good when walls, wear, light, weather and people are consequences of the same few facts, and a feeling is the answer the place gives to a question the player asks without noticing.

1. **Find the idea** and the question: what can reach me? may I rest here? why is nobody here?
2. **Grey boxes with the main light and the wind.** Size, route and movement are judged before any detail.
3. **Model from how things grow, are made and break.** Trees from twig order, props from use, cliffs from their layers.
4. **One finished corner in the engine,** then build outward.
5. **Light in order,** with one picture per step.
6. **Turn doubts into maps.** Scripts show movement between frames, where the eye lands, light steps and colour veils, and the difference from the concept.
7. **Inspect without a fault list.** Scripts look for floating, sunk, oversized and repeated objects.
8. **Test the feeling,** by taking its supposed cause away.

## How the vfx skill works

It starts from the claim that an effect is evidence: it shows that something happened, where, how strongly and to what. The same event looks different in a fighting game, a farm at rest and a horror corridor, and a realistic fire is neither better nor worse than one from an animated film: the game decides.

1. **What must it tell,** to whom, and what must stay visible? Often the honest answer is "less" or "nothing".
2. **Look at moving references first.** The agent studies frames in order, not a mood picture, and writes down what surprised it.
3. **Movement first, texture last.** White shape on black: is it still fire, or grass in the wind?
4. **Cause, contact, consequence.** Direction, material, what the body does, what remains.
5. **Choose the means by what must still change later:** particles, picture sheets, shaders, small volumes, meshes.
6. **Measure over time.** A script draws a strip, a time slice, danger maps and how much of the shape is renewed, so an effect can be compared with film of the real thing.
7. **Comfort and speed** from the beginning: flashes, reduced motion, sound, weak devices.
8. **Judge it in play,** by someone who did not build it.

## How the animation skill works

1. **Read the scene.** Measure real distances, and work out where the prop comes from and goes to.
2. **Find a performed source.** Video first, then ready clips. Hand posing is only for small fixes.
3. **Finish it in Blender.** Feet first, eyes last.
4. **Export the full skeleton.** The game plays the clip as it is.
5. **Measure.** Foot slide, contact, palm direction, clipping.
6. **Look at the frames.** Player's camera and side view, one frame at a time.
7. **Show it or send it back.** If the same fault survives two rounds, change the source, not the curves.

Some of the rules inside:

- **Perform first, edit second.** Motion built by blending joint angles by hand looks fake.
- **Export every bone.** If game code recomputes the hands and legs, a good clip turns bad.
- **The object moves after the grip closes,** not when the hand arrives.
- **A walking body is highest over the planted foot; a running body is lowest there.**
- **Passing checks is not approval.** The agent has to open the frames and say what it sees.

## Install

### Claude Code

```text
/plugin marketplace add furkanevin/game-dev-skills
/plugin install game-dev-skills@game-dev-skills
```

### Any agent that reads `SKILL.md` files

Clone the repository, then copy the skill folder to where your agent looks for skills:

```bash
git clone https://github.com/furkanevin/game-dev-skills.git
cp -r game-dev-skills/skills/* ~/.claude/skills/
```

For another agent, replace `~/.claude/skills/` with its skill folder.

## Use

Describe the problem in your own words. The skill loads when the request matches.

```text
Design the four players of my night-bus card game. They should feel like one cast.
```

```text
This model looks AI-made and does not fit the game. Find out why.
```

```text
The character's feet slide when he walks. Fix it.
```

```text
This looks good in Blender but bad in the game. Find out why.
```

```text
I'm starting a card game with 3D characters. Which animations do I need?
```

In Claude Code you can also call it directly: `/game-dev-skills:animation` if you installed the plugin, or `/animation` if you copied the folder.

## How a skill is organised

```text
skills/animation/
├── SKILL.md          the workflow and the frame-by-frame questions
├── references/       one file per topic, opened only when needed
│   └── research/     long reports with source links
└── scripts/          small checking tools (all but the animation skill)
```

The agent reads the short `SKILL.md` first and opens only the topic it needs, so a large skill does not fill its context.

## How far to trust it

- The character skill was tried once from idea to three.js, on one stylised creature in a coat, built entirely by script. That run added the bend-test faults, the surface-direction check and the distance-field route. A person then found visible faults that the first review had missed, which led to the general inspection method and its script. The script was also tried on a plain figure broken in five different ways. Other styles come from research and have not been tested.
- Another AI agent, which had never seen the skills, was asked to solve seven tasks from the text alone and to list every guess it had to make. The gaps it found were filled.
- The animation workflow, export, contact and review parts grew out of fixing real animation problems in a browser game.
- The environment skill was used to build two trial scenes, a ticket hall and a headland. A person who walked through them liked the ideas, the wet floor and the steam, and found the 3D models very poor, the hall not warm because its door stood open, and the trees dead in the wind. The parts on modelling, wind and feelings were written after that from research and **have not been tried in a scene yet**. The checking tools were tried on those scenes; outdoors they need a short description of the place, otherwise they ask about things that are right.
- The vfx skill was tried in several rounds on small three.js scenes. A player rated the first at 3.5 to 4 out of 10: the fire moved like grass, the flame wall like a wave in a tube, the smoke was made of little balls. The cause was missing moving references and movement built from sines; both are now rules. After that fire, smoke, steam and a sword hit were rebuilt and the fire was measured against film of a real one. Later rounds went better with the same player: a card reveal got 8, a growing-tree spell 7, a tea steam made with a small fluid simulation was called very good, and of two camp fires, one realistic and one like an animated film, both were liked, each for its own kind of game. These are single verdicts of one person. Warnings, water, weather, breakage and pixel effects come from research and **have not been tried yet**. Nothing was measured on a phone.
- The walking, combat, face, creature and production parts come from research and **have not been tested in a game yet**.
- Numbers marked **S** have a source. The others are starting values. Try them on a clip you know is good before you rely on them.
- The research reports state whether each claim was read on the page, seen only in a search summary, or is a judgement.
- Tool licences and prices were checked in December 2026. Read the official page again before you ship anything.

The principles apply to any engine. Code notes target three.js, and tool steps target Blender.

## Contributing

Corrections are welcome, especially from animators. The most useful contributions are:

- a number you tested, with the clip or situation you tested it on
- a mistake the checks miss, and how to catch it
- a source that contradicts something written here

Please keep project names and personal details out of the skills.

## Licence

[MIT](LICENSE). The bottle scene pictures contain third-party characters under their own licences, named above. Linked tools, clips and papers have their own licences.
