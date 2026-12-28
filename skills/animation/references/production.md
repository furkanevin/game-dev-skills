# Production: style, skeleton, clip list, gates, budget

Unmarked numbers are untested starting values. Sources and tool table: [expression-feel-production.md](research/expression-feel-production.md), sections 8–11.

## Style first
From the style that hides weak motion best to the one that hides it worst:

| Style | Effort (cards = 1) | Phone load | For one person |
|---|---|---|---|
| Cards, boards, dice | 1 | very low | very good |
| Puppet or bean characters | 1.5 | low | very good |
| 2D skeletal | 2 | low | good |
| Low-poly 3D, mitten hands | 3 | medium | good; recommended for 3D |
| Drawn frames, stop-motion look | 3 | varies | medium |
| Stepped toon 3D | 6 | medium | medium; does not save effort |
| Stylised 3D with full face and hands | 8 | high | hard |
| Realistic | 15+ | high | very hard; exposes every fault |

Choose a new game's style with this table and state its cost up front. The last two rows are possible for a small team only with few motions and fixed positions.
In stepped animation only the **pose** is stepped. Root, camera and contacts run at full rate, or the feet slide.

## Skeleton
- Same bone names and rest pose for every character: root, pelvis, 3 spine, neck, head, jaw, eyes, shoulder, upper arm, forearm (+ twist helpers), hand, fingers, leg, foot, toe.
- Separate sockets: right hand, left hand, head, mouth.
- Do not export control bones. On the first export, check whether three.js changes `.L/.R` names.
- Different heights: copy rotations as they are, scale pelvis motion by leg or seat height, and bake contacts again for each body class.

## Minimum clips per character

| Game | Clips |
|---|---|
| Table, party (~28) | 2 idles, breathing, 4 fidgets, 3 looks, 3 talks, think, play, draw, take money, 6–8 emotions, win, lose, accuse, 2 reactions |
| Walking party (~18) | 2 idles, walk, run, 2 turns, jump in three parts, sit, stand, wave, cheer, carry, pick up, throw |
| Brawler (~20) | idle, 4 directions, dash, 3–4 attacks, block, 3 reactions, fall, get up, win, lose |
| Narrative (~28) | 4 idles by mood, 8 gestures, 3 head motions, 2 listens, 8 emotions, sit, give, take |

Name: `character_state_action_variant_direction`. Beside it, a data file with fps, frame count, loop, events, contacts, cancels, **source and licence**.

## Stage gates

| Gate | Output | Pass when |
|---|---|---|
| 0 Brief | intent, duration, camera, contacts | one sentence explains it |
| 1 Source | video and key frame numbers | the poses have names |
| 2 Blocking | held key poses, sheet from the game camera | reads as a silhouette |
| 3 Flow | arcs, spacing, contact | foot and contact checks pass |
| 4 Polish | offsets, hands, face, gaze | error tables are clean |
| 5 Game | export, events | difference from Blender is within limits |
| 6 Phone | real device | frame rate and readability |

On risky work the user sees the blocking at **gate 2**, so a wrong direction is caught before polishing. Label it clearly as a draft.

## Budget (mid-range phone)
Target 60 fps, floor 30 · ≤ 100 draw calls · ≤ 100–150k triangles · character 5–15k triangles, 30–65 bones, 4 influences per vertex · ≤ 20 face shapes per head · character file ≤ 1–2 MB, clips per scene ≤ 1 MB · pixel ratio ≤ 1.5–2.

## Review
Contact sheet (8–12 frames, game + side), silhouette sheet, motion trails, video at full and quarter speed. Describe each frame in words before judging it. List faults from largest to smallest. A second reviewer who does not know the scene should be able to name the emotion.

## Tool traps
- The code may be MIT while the **model** and its dependencies have other licences.
- Free plans of generation services often give no commercial rights.
- Keep the licence text and its date with the file.
- Light options: Rhubarb for lip sync (MIT), three-vrm for spring bones (MIT), Quaternius for simple clips (CC0). Motion sources: [sources.md](sources.md).
