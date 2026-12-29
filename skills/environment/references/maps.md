# Maps: see and measure instead of guessing

When a place feels wrong and you cannot say why, stop looking at the picture as a picture. Turn it into a map that shows **one** thing. Each map answers one question, has a typical wrong look, and leads to a specific repair. [picture_maps.py](../scripts/picture_maps.py) draws the first four (Python with Pillow and numpy; a second or two each).

```
python picture_maps.py motion  t0.png t1.png t2.png --out motion.png
python picture_maps.py look    view.png             --out look.png
python picture_maps.py tone    view.png             --out tone.png
python picture_maps.py compare concept.png view.png --out diff.png
```
Same camera, same size, menus hidden, no screenshot scaling. Save the maps with the round, so that rounds can be compared.

## 1. Movement map: is the place alive?
**Shows** the difference between pictures taken 1 second apart. Blue is still, red moves much.
**Read** Roots, trunks and walls stay dark. Tips, cloth, smoke and water light up. Colour rises from root to tip.
**Wrong**
- All blue outdoors: nothing answers the wind.
- A whole tree evenly red: it slides instead of bending; root weight is not zero.
- Everything equally strong: no difference between heavy and light. Compare grass with branch.
- Walls or floor red: camera moves, shadows flicker, or light changes by accident.
- Red exactly where the player must read or aim: too busy; move it aside.
- With three or more pictures the same red in every pair of plants: they move in step.
**Limits** Surfaces of one colour hide movement inside their outline; only their edge lights up. Slow things need a longer gap.

## 2. Look map: what wins the eye?
**Shows** contrast of light and colour at several sizes, four likely stops, the squinted picture and the thumbnail.
**Read** Write down first, second and third *before* opening it. Stop 1 or 2 should be your goal or lead to it. The squinted picture must still show the main shape.
**Wrong**
- A stop on a crate, a lamp, a picture edge: take away contrast there before adding any to the goal.
- Four equal stops: no leader.
- The goal vanishes in the squint: shape too small or background too similar.
**Limits** It knows nothing of faces, people, writing, meaning or movement, and those win in reality. The line where bright sky meets dark land is usually marked too strongly: ignore stops there. In our test it did not mark the person in the middle of the picture.

## 3. Light and colour map: dim, flat, or under a veil?
**Shows** five light steps, warm against cool, and only those colours that leave the main hue.
**Read**
- *Steps:* two or three large connected shapes, and a clear shape for the goal. Many small islands are noise. One step nearly everywhere is flat.
- *Warm and cool:* is warmth **collected** where the heart of the place is, or spread over everything? Warmth needs something cool beside it to be felt.
- *Leaving the hue:* what stays coloured is what can be told apart by colour.
**Numbers** `black` share, `one_hue_strength` (0 mixed, 1 all one hue), `share_leaving_main_hue`.
**A real case (T):** a cosy hall at dusk. First version: 59% black, outside opinion "dim". After the repair: 26% black, better, but `one_hue_strength` rose from 0.64 to 0.89 and only 7% left the main hue: outside opinion "yellow-brown film over everything". An outdoor place with good colour had 0.24.
**Start values for a question, not for a verdict:** black above 40% in a place where one must find the way; hue strength above 0.8 without the style asking for it. Night, horror, monochrome and sepia styles may go beyond on purpose; then write down the reason.
**Repair** Dim: return light near the lamps, lighter surfaces, not exposure. Veil: take warmth out of fill and ceiling, keep it in the lamps, let window or sky answer cool, separate surface colours.

## 4. Difference map: concept against result, before against after
**Shows** edges (red only in the target, cyan only in the result, white in both), light difference and colour difference.
**Read in this order**, because each explains the next:
1. *Edges:* do horizon, floor line and big corners lie on each other? If not, it is the camera (height, angle of view, distance). Fix this first; every later comparison is false until then.
2. *Big shapes:* a doubled outline of one object means its size or place. Measure the shift against the picture height.
3. *Light:* large orange or blue fields mean the direction or strength of light. The border of the field shows which lamp or window.
4. *Colour:* only now. Red patches with quiet light difference are surface colour.
**Use also** after every repair with the last round. Changes **outside** the repaired area are side effects: look at each.
**Limits** A painted concept bends perspective and hides backs. Differences that serve play may stay; list them.

## Maps made with the engine
Render these with replaced materials from the real camera.

| Map | How | Question | Wrong look |
|---|---|---|---|
| **Outline** | Every object flat black on white, then each important one alone | Is it recognisable without light and colour? | Trees like plates, shrubs like gems, person melted into furniture |
| **Family** | One flat colour per source mesh | Where does repetition show? | Same colour side by side at the same turn and height |
| **Detail** | Triangle lines, or a checker of fixed size in metres on all surfaces | Is detail where the camera is? | Dense far things, stretched or jumping squares between neighbours |
| **Scale** | A person silhouette and one-metre marks at doors, seats, steps | Does size agree? | Step to the knee, handle at the shoulder |
| **Depth** | Near white, far black, in five bands | Near, middle, far? | Everything in one band |
| **Contact** | Distance from each object to the next surface as colour | Floating or sunk? | A bright line under a foot, a lost lower edge |
| **Light owner** | Each light alone; colour each point by its strongest light | Who lights what? | Several owners mixed in one spot, areas without any owner, a lamp that owns nothing |
| **Seen from where** | Walk the route, mark for each step which goals are visible | Can the player know the way? | Long stretch without any goal |
| **Quiet and busy** | Blur the edge strength over a tenth of the picture | Is there rest? | No dark (quiet) field, or the goal inside the busiest one |
| **Sound** | Loudness and source at each step of the route | Does sound agree with space? | Same level everywhere, storm unchanged behind a shut door |

[light_lab.js](../scripts/light_lab.js) already delivers grey, clay, single lights and object masks; [inspect_scene.py](../scripts/inspect_scene.py) finds contact, size and repetition in the exported file: [checks.md](checks.md).

## Feeling test
A map cannot say whether a place is warm or frightening. Test it like this:
1. **Short look:** show a stranger the picture for two seconds. Ask: where are you, what just happened, would you stay? Write down the words.
2. **One thing removed:** the same view without the element you believe carries the feeling (heat source, closed door, silence, the wrong detail). If the answers do not change, it was decoration.
3. **Picture without sound, sound without picture.** Which of the two carries it?
4. **Minute ten:** come back into the same room. What is left when the surprise is gone?

## Order of use
Something feels wrong → say it in one plain word (dead, dim, cheap, confusing, cold) → one map:
dead → movement · dim or muddy → light and colour · confusing → look, outline, seen-from-where · cheap → outline, family, detail, contact · not like the concept → difference · right but boring → feeling test.
Repair the one cause it shows, make the same map again, then look at the normal picture. **The normal picture decides.**
