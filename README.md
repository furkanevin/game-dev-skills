# Game Dev Skills

**Skills that teach AI coding agents how to make games that look and feel right.**

An AI agent can write a character controller in a minute. It can also give you sliding feet, a hand floating in the air, and a hit that lands without weight, then tell you all tests pass. These skills give the agent a working method, numbers to aim for, and a list of what to check before it says "done".

They are written for small teams and solo developers.

## Skills

| Skill | What it covers | Status |
|---|---|---|
| [**animation**](skills/animation/SKILL.md) | Walking, combat, objects, hands, face and acting, creatures, camera and hit feel, secondary motion, export from Blender to three.js, review | First version |

New skills are added after they have been needed in real work, not before. Lighting and environment is the likely next one.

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
cp -r game-dev-skills/skills/animation ~/.claude/skills/
```

For another agent, replace `~/.claude/skills/` with its skill folder.

## Use

Describe the problem in your own words. The skill loads when the request matches.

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
└── references/       one file per topic, opened only when needed
    └── research/     long reports with source links
```

The agent reads the short `SKILL.md` first and opens only the topic it needs, so a large skill does not fill its context.

## How far to trust it

- The workflow, export, contact and review parts grew out of fixing real animation problems in a browser game.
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

[MIT](LICENSE). Linked tools, clips and papers have their own licences.
