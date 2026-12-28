# Inspection: finding faults nobody named

A list of known faults only finds known faults. This method asks general questions of **every part, every pair of parts, every pose, every side and every conversion**, so a problem nobody has met before still shows up.

It exists because a builder who "looked at the renders" passed a character with a dozen visible faults. The reasons are general:

- **Expectation.** You see what you meant to build.
- **Coverage.** Nobody opened the back, the top or the bent pose.
- **Silent noticing.** Something odd was visible, and nobody wrote it down.
- **Loose words.** "Matches the concept" was said without a comparison.

## Five questions

Everything on a character can be tested with these. Do not turn them into a list of body parts.

1. **Relation.** For every two parts that touch, cross or nearly touch: what is the physical relation? Resting on, worn over, growing from, fixed into, held by, hanging from, or separate. Does the picture show exactly that, in every pose?
2. **Continuity.** Does every surface, edge, colour and pattern continue, or stop for a reason you can name?
3. **Cause.** What made this mark, fold, gap, shadow or bump? If no cause exists in the character's world, it is an error.
4. **Agreement.** Does it agree with the reference, with the other side, with its neighbours and with the other views?
5. **Survival.** Is it still true after the next step: posing, reducing, baking, exporting, engine light, player distance?

## 1. Write the relations before modelling

A short table, one row per pair that meets: `part A | part B | relation | may move against each other? | clearance`.

- Build from the inside out. Each outer layer is made from the **finished** inner layer plus a clearance, bumps included. A layer drawn from its own numbers will cross the one below.
- Anything added later (decoration, damage, accessories, bigger shapes) reopens the rows it touches.
- Parts that must move freely are separate pieces with a seam. Fused pieces stretch when they move.

## 2. Run the inspector

[inspect_character.py](../scripts/inspect_character.py) needs Blender, plus Python with Pillow and numpy. It knows nothing about hats, collars or hands. It splits any model into parts and reports:

| Finding | Meaning |
|---|---|
| crossing | two parts pass through each other where a viewer can see it |
| self-crossing | one part passes through itself |
| gap | a part touches nothing |
| stretch | surface pulled far beyond its rest length |
| back of surface visible | inside out, or an open shell seen from behind |
| never seen | hidden geometry that may be removed |
| conversion | colour or shape changed between the source and the game model |
| reference | outline overlap, colour difference and detail compared with the approved sheet, by region |

```text
python inspect_character.py hero.glb --out check --blender <path to Blender> \
  --poses poses.json --source hero_high.blend --ref ref.json --expected expected.json
```

- Give it the poses the game really uses, plus extremes: also closed eyes, gaze limits, open mouth and the cloth shapes (`"shape:NAME": 0.8`). Without poses, `--sweep 25` turns each bone in turn.
- Give it the detailed source, so baking and reducing are checked too.
- **Every row is a question.** Look at its picture, then either fix it or add it to `expected.json` with a reason in words. "It is small" is not a reason. One long line usually marks a joint. Several short separate lines usually mean poking through.
- Reasons belong to one pair, in the poses they were judged in. Never silence a whole part.
- **Choose the fix by when the crossing appears:**

| Crossing appears | Likely cause | Fix |
|---|---|---|
| already at rest | placement or layer order | rebuild the outer layer from the inner one plus clearance |
| only when one joint turns | weights | copy the inner layer's weights to the outer one |
| only when a soft part swells or opens (throat, jaw, belly) | no room for the movement | clearance for the largest state, or a shape that moves the outer layer too |
| only at an extreme the game never uses | pose range | limit the joint and write it down |
| in most poses, along a hidden layer's edge | that layer has no reason to reach there | **end the layer earlier or leave it out** |

  The last row is easy to forget. A shirt front kept cutting through a moving throat; moving it back and forth only moved the fault. Ending that layer lower removed it.

- **A soft part has to disappear into clothing somewhere.** Do not show the line where it enters. Let an edge follow that line and stand **in front** of it: a collar rolled outward, a cuff, a fur trim, a scarf. Skin that simply ends inside other skin or cloth looks like two objects pushed together, even without a crossing.
  - Height is a balance. Too low shows the line; too high hides the movement that gives life. Start by covering only the lowest 10–15% of the moving part, then check it at its smallest **and** its largest.
  - Leave room for the largest state, and let the edge follow the movement a little (about a third) instead of standing still.
- Clearance to start from: 0.5–1% of character height between cloth and skin, more over a part that moves.
- The tool has limits: it keeps the worst pose per pair, shows at most four spots per finding (more `--tiles` does not change that), ignores very small crossings, and checks surface direction and unseen parts only at rest. Look at close-ups of necks, cuffs and waist yourself in three or more poses.
- Fix the cause: placement, layer order, clearance, weights or pose range. Moving one point to hide one spot brings the fault back elsewhere.
- The tool reports spots without a picture. Raise `--tiles` until that number is 0, or list what was not looked at.

For 2D, voxel and pixel work, use the same five questions with layer order, joints between pieces, every frame and every direction.

## 3. Look at everything once

Open every sheet, including the ones you expect to be fine. For each tile write one line: **what is visible that I cannot explain?** "Nothing" is a valid answer only after looking at that tile.

- Describe shapes, not intentions: "a brown patch above the eye", not "eyelid shading".
- **Noticed means logged.** Each odd thing gets a line: place, guess at the cause, fixed / accepted because. Nothing leaves the log silently.
- Light every side. A dark back hides faults that the player will find by turning the camera.
- Turn the camera in the engine as a player would: behind, above, close.

## 4. Compare with the reference by region

Never judge "does it match?" as one question. Use the same view, size and neutral light, side by side, then go region by region:

`region | outline | size and position | volume in profile | colour | contrast | material | small detail | verdict`

- Verdict: same, better for a stated reason, or fix. "Close" is not a verdict.
- **Compare every view of the sheet.** A face can match from the front and be wrong in depth; the profile shows it.
- Compare base colours in neutral light first. Tuning them under the scene light hides a colour error inside a light error. Afterwards adjust the scene light.
- Numbers point to places; eyes decide. An outline overlap of 0.94 still allows a wrong face.
- **Hold back two views and one light** that are never used while fixing. Look at them only at the end. A loop that compares the same pictures again and again learns those pictures: the front gets better while three-quarter gets worse.
- Put old version, new version and reference on **one sheet** at the same angles. Separate pictures hide a step backwards.
- When a difference has no clear cause, change what you look at: outline only, depth or gap between layers as a colour map, surface direction as colours, each part alone, the whole without hair or hat.
- State the remaining differences when presenting. Do not say "matches" without the comparison picture.

## 5. After every fix, inspect again

A fix changes its neighbours. Run the whole inspection again, not only the repaired spot, and compare the list with the previous one. Finish when a full round finds nothing new.

## 6. Test the check itself

- Before trusting a check, run it on a version you know is broken, and on an unrelated model with a different kind of fault. If it stays silent, repair the check first.
- A perfect zero is suspicious. Confirm that the check can see at all.
- When a person finds something the inspection missed, do not add that object to a list. Ask which of the five questions should have caught it, and why it did not: missing pose, view, conversion, threshold, or a finding that nobody opened. Repair that.

## Tried on
- One clothed creature with about 27 parts and five poses. The first run found the two faults a person had reported, without being told about them, and many more: hands inside the coat, a lapel standing off the chest, a wrong profile, colours off the sheet and bake marks.
- A plain test figure broken in five ways (loose part, inside-out part, sunken part, hidden part, wrong weights): all five were reported.
- Not tried on hair cards, fur, transparent layers or crowds of small parts. Expect more rows and slower runs there.
- It does not judge appeal, personality or style. Use [checks.md](checks.md) and a separate reviewer.
