# Eyes and mouth

Players look at the eyes first and longest. A living eye is five things agreeing: **shape, depth, light, lids and behaviour**. A better iris texture fixes only one of them. Most "dead eyes" are a lid or behaviour problem.

Timing and acting belong to the animation skill. This file covers what must be *built* so the eye and mouth can live.

## 1. Decide the eye before drawing it

Answer in one line each. Every answer comes from the character and the game, not from another game's eyes.

- **Who looks, and how?** The resting lid height, the slant and the difference between left and right already state the attitude.
- **How large is the eye on screen in the usual shot?** Measure it. It decides the construction:

| Eye height on screen | What carries it | Build |
|---|---|---|
| under ~8 px | light against dark, lid line, direction of the face | flat shapes; no iris detail |
| 8–30 px | pupil position, lid angle, one light point | painted or simple ball, lids that move |
| 30–120 px | plus iris colour ring, lid shadow, blink | ball, separate lids, simple depth |
| over 120 px | plus iris depth, fibres, wet edge | full layered eye |

- **What may move?** Pupil only, lids, brows, whole eye? A crude character with eyes that aim, blink and widen beats a detailed one with a fixed stare.
- **Which construction does the style use?** Do not put a photographic iris in a flat-shaded face.

| Style | Construction | What gives life |
|---|---|---|
| Realistic, painterly, stylised 3D | ball + iris under a clear layer | depth, lid contact, small gaze jumps |
| Clay and stop motion | ball or disc, thick lids as separate pieces, visible tool marks | lids and brows replaced in **steps**, not blended |
| Hand-drawn look in 3D | iris with a rough drawn edge | edge and shading redrawn a few times a second; hold the drawing between changes |
| Anime | curves in the shader or texture on a nearly flat face | large layered iris, lights sliding against the iris, face reshaped in profile |
| Toy, robot, plush | glossy bead or white disc with a free pupil | pupil size and aim, lids or brows as simple shutters |
| Pixel, low poly, retro | 1–4 pixels or a swapped drawing | clear direction, few strong states, a blink frame |
| Animals | species pupil and very little white | whole-head aim, ears, lids, third eyelid if it has one |

## 2. Shape: the lids make the eye

Build the ball first, then every fold as its own layer wrapped around it.

1. **Ball**, inside the head. Draw its centre; the eye, both lids and the iris all turn about this point.
2. **Socket**: a shallow groove around the lids. Without it the lid melts into the brow and the eye looks like a hole cut in a mask.
3. **Upper lid**: a shell about 10–20% thicker than the ball, with a **rounded edge that has visible thickness**. It overlaps the lower lid at the outer corner.
4. **Lower lid**: thinner, closer to the ball, with a lighter or redder inner rim.
5. **Bags, folds, brow**: separate rolls outside the socket. They state age and mood.
6. **Opening**: compare its *outline* with the reference, not only width and height. A lens, a half circle and a slit with the same size are three different people.

- The lid touches the ball. A dark gap at the corner reads as a doll.
- The iris is normally cut by the upper lid. How much is cut is the attitude.
- Turn each eye outward to follow the face, but keep the pupils aimed at one point.
- Check in **profile**: the upper lid stands in front of the ball, and the ball in front of the lower lid's inner rim.

## 3. Depth and light: why a real eye is not a painted ball

Light passes a clear bulge (cornea), crosses fluid, and lands on an iris that lies **behind** it. Engines copy this with two layers: a glossy surface, and the coloured layer seen through it **S**.

From largest to smallest effect:

1. **Shadow from the upper lid** on the ball: strongest at the lid, fading over about a quarter of the opening. Without it the eye glows. It must also dim the reflection.
2. **One clear light point** from the scene's main light. It sits on the *surface*, so it stays with the light when the eye turns. A light point painted on the iris gives a stare. Add a faint painted one only where the scene has no reflection.
3. **Iris depth.** The iris shifts against the surface as the view changes. Bend the view ray at the surface (1 / 1.336) and read the iris where the ray meets it. Zero depth at the rim, most at the centre.
4. **Collected light.** The clear layer throws light to the side of the iris **opposite** the lamp. This makes amber, green and blue eyes glow from inside. Do not use emission for it.
5. **Iris structure**: a dark soft outer ring, radial fibres, a lighter ring around the pupil, uneven colour. Two or three hues, never one.
6. **Pupil**: soft edge, darkest in the centre, not pure black at its rim. Keep its size a parameter.
7. **Wet edge**: a thin bright line where ball and lower lid meet.
8. **White of the eye**, if any: greyer and warmer than expected, darker at the corners.

**Portable build:** put the iris in a square texture, projected from the front. Every engine then shows a correct flat eye. Add depth, collected light and pupil size in a small shader on top. Keep the eye outside the baked character texture, on its own small material.

```glsl
// n, view, light: unit vectors in the EYE's own frame, +z = gaze. PUPIL: ellipse at rest, in ball radii. size: 1 = rest
vec3 bent = refract(-view, n, 1.0 / 1.336);
float deep = max(0.0, n.z - rimZ) * depth;                 // 0 at the rim, most at the centre
vec2 p = n.xy + bent.xy / max(0.25, -bent.z) * deep;       // where the ray meets the iris
float k = length(p / PUPIL), rim = k * rimR / max(length(p), 1e-3);
float t = k < size ? k / size : 1.0 + (k - size) * (rim - 1.0) / max(rim - size, 0.05);
p *= t / max(k, 1e-3);                                     // pupil grows; the outer rim stays put
vec3 c = texture(iris, 0.5 + 0.5 * p).rgb;
float glow = pow(dot(normalize(p + 1e-4), -normalize(light.xy + 1e-4)) * 0.5 + 0.5, 2.2) * smoothstep(0.25, 0.85, length(p));
c *= 1.0 + smoothstep(1.0, 1.12, t) * glow * max(light.z, 0.0);
// then multiply colour AND reflection by the lid shadow, measured in the HEAD's frame from the lid's present angle
```

Two frames matter: iris and pupil live in the eye's frame, lid shadow and wet edge in the head's. Mixing them makes the shadow turn with the pupil.

**Anime eyes in a shader** (MIT-licensed worked example: `andrewtdiz/anime-pilot`): white, iris bands, lid shade, lights, lashes, lower line and brow as curves in face millimetres. Lids that are curves can blink and stay sharp. The iris drifts slightly with the view and the lights run the other way. In profile the iris narrows and the near cheek is pressed back.

## 4. Colour and species

- Pick the iris colour against skin and clothes. It may be the strongest accent on the character, but only one thing can be.
- Look at real photos of the species before inventing. Frogs and toads alone have seven main pupil shapes, with the horizontal slit the most common **S**.
- Large pupil: soft, dark, afraid or interested. Small pupil: hard, exposed, hunting. Change it slowly and by a visible amount, about 15–30%.
- Eyes far apart or on the sides: the head must turn more, and one eye may be the acting eye.

## 5. Build it so it can move

- Bones: one per ball, one upper and one lower lid per eye, **all with their origin at the ball's centre**. Brows separate.
- Lid weight: 1 at the edge, fading over the crease, fading at the corners. A lid turning about the ball's centre slides over it instead of cutting it.
- Closed means closed: test at 50% and 100%, from below and in profile. No ball colour may show.
- The eye turns to its limits (about 25° sideways, 15° up and down for most designs) without the iris edge or ball back showing.
- The upper lid follows the gaze by about 60%; the lower a little. Looking down lowers it fully; looking up lifts it less.
- Order each frame: body clip → head and neck look → eyes at the target → lids from gaze + mood offset + blink (blink wins) → pupil. Eyes come after the head, or they miss the target.
- Leave the model neutral; attitude is a lid offset, so it survives a blink.

Life at runtime needs little code: hold a target, jump, hold, sometimes look away, blink, head follows late. Values: the animation skill, `face-and-acting.md`.

## 6. Mouth

- **The resting line is the expression.** Curve, corner height and asymmetry come before lips.
- Lips are two **rolls** meeting in a shadow, not a drawn line. The line is dark because it is deep. Compare the *height* of each roll with the reference.
- Mark the change from lip to skin by form first, colour second.
- If it must ever open, model a **real slit with a cavity behind it**, slightly open at rest, and let the jaw bone close it. Paint cannot open.
- Inside: a dark warm cavity that widens behind the lips, a tongue as its own piece on the jaw, teeth only if the character shows them.
- Jaw weights change sharply at the slit and fade toward the corners and throat. Start the sideways fade near the middle of the mouth, not just before the corners: a late fade opens like a drawer, an early one opens as a lens. The hinge is far back.
- Soft bodies give extra life: throat, cheeks and jowls get one bone each for breath, swallowing and follow-through.
- Folds under the chin **hang**: they curve down between their two ends. Folds that copy the mouth's curve look like stripes.

## 7. Test sheet

One picture, same light, in the engine:

rest · look left · right · up · down · half blink · closed · small and large pupil · mouth closed · open · from the side · from below · at real game size

Ask someone who has not seen it: *Where is it looking? What does it feel? Is it alive?*

| Symptom | Usual cause |
|---|---|
| Doll, stare | no lid shadow, whole iris visible, nothing ever moves |
| Glowing, pasted on | white too white, no shadow, reflection not dimmed under the lid |
| Glass marble | too much gloss and depth for the style |
| Blind | pupil too soft or small, no light point, eyes not aimed at anything |
| Cross-eyed or drifting | one rotation copied to both eyes, or outward turn not compensated |
| Angry by accident | upper lid straight and low toward the nose |
| Eye pops through the lid | lid does not turn about the ball's centre, or the shell is too thin |
| Light point slides with the pupil | painted on the iris |
| Good in close-up, gone in play | contrast between lid, iris and pupil too low at real size |

## What one build taught
Tried on one stylised animal head with heavy lids, judged blind from images three times. These are single results, not rules.
- Largest gains, in order: lid lower and thicker, pupil smaller and partly covered by the lid, iris darker and less yellow, softer reflection. Added iris detail mattered less than these four.
- Close the mouth **in the form**, not by rotating the jaw at rest. A resting rotation leaves the corners slightly open as soon as the jaw weights fade toward them.
- Still weak afterwards: the closed lid at the inner corner, where the weight fades and the edge steps; a flat tongue in a dark mouth; folds that stay the same in every pose.
- Judge the face at full image size. Problems at nostrils, lid edges and lips were invisible in a small contact sheet.
