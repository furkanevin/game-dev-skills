# Motion sources

Checked 2026-12-28. Licences and prices change; open the official page before use. "Confirmed" means the official page or model card was read on that date. This is not legal advice.

## Motion from video

| Tool | Status | Experience |
|---|---|---|
| [GEM-X](https://huggingface.co/nvidia/GEM-X) | Commercial use allowed (confirmed on its card). Tracks one person; fingers need a separate model | Ran on a rented L4-class GPU; tried on one short strike video |
| SAM 3D Body | Body and hands from single images; jitters over time. Read the licence | Not tried |
| Rokoko Vision, QuickMagic, DeepMotion, Move AI | Free plans are limited; DeepMotion's free plan is non-commercial. Terms of the others are unclear | Not tried |
| **Avoid:** GVHMR, GENMO | Commercial use restricted | – |

### What the video needs
- Fixed camera, whole body in frame, three-quarter angle, plenty of light, 60 fps. A second side angle if possible.
- Film two people **separately** to the same count. Trackers get confused at contact.
- Mark the table with tape; a real table hides the legs. Use a soft or empty plastic prop and hit a cushion. **Never hit a person.**
- At least five takes; choose by eye.
- Without footage, a video generation model can provide a reference. Check the wrist, palm and prop direction separately, because generated video often gets them wrong.

## Motion from text

| Tool | Status | Experience |
|---|---|---|
| [Kimodo SOMA-RP v1.2](https://huggingface.co/nvidia/Kimodo-SOMA-RP-v1.2) | Commercial use allowed (confirmed on its card); do not use the SMPLX version | No object awareness, no fingers. In a small trial, deep forward leans and hands reaching to a head came out badly. Worth trying for walking, gestures and combat |
| HY-Motion | Licence excludes the EU, the UK and South Korea | Avoid for a worldwide game |

## Ready-made clips

| Source | For | Licence |
|---|---|---|
| [MoCap Online Bar](https://mocaponline.com/products/bar) | Sitting at a bar and table, with fingers; list price $44.95 | Commercial use inside a product; files may not be redistributed |
| [Rokoko free clips](https://www.rokoko.com/mocap/free-mocap-assets) | General; also 13 fight clips | Its page allows commercial games |
| [Quaternius](https://quaternius.com/packs/universalanimationlibrary.html), [Mesh2Motion](https://github.com/Mesh2Motion/mesh2motion-app) | Simple base motion | CC0 |
| CMU | Body motion, no fingers | Allowed inside a product, selling the data is not; the official page could not be opened |
| Mixamo | General | Grey area for web games, because the files can be extracted. Do not commit raw files |
| **Avoid:** LAFAN1, Epic Game Animation Sample | – | Non-commercial / Unreal only |

Very specific two-person moves, such as hitting someone with a prop, rarely exist as ready clips. Make them from video or by hand.

## Tools made for agents
Pages read on 28 December 2026; **none tried here**. Try one on a copy, with one hard move, before relying on it.

| Tool | Good for | Limits |
|---|---|---|
| [Handcraft](https://github.com/kevintngo/handcraft) | hands and handled objects, see [hands.md](hands.md) | MIT; refit to your hand |
| [conceptual-smooth-rigging](https://github.com/gokayfem/conceptual-smooth-rigging) | Blender rigging workflow: joints that pinch or lose width, twist along the arm, hands and feet that stay on moving supports. Its deformation page is worth reading | no clear licence for the repository (its bundled add-on is GPL-3.0): read and learn, do not copy files into a game |
| [gait-motion](https://github.com/na-bey/gait-motion) | walk, jog and the change between them on 27 joints, as BVH, plus foot-contact tables. Small and readable | MIT; no body or style, instructions in Japanese; useful as a skeleton to learn from, not as a finished walk |
| [Scenario skills](https://github.com/scenario-labs/skills) | paid AI generation driven from Blender and engines | needs an account and credits: ask first |

Ideas from them that hold without the tools: finish the **hardest 4–8 seconds first**; show the same motion from a second, revealing angle; repair on a copy; test the worst neighbouring frames, not only the reported one.

## Last resort
If two good takes still do not work, hire a freelance animator. Ask for the source file, a clip with all bones baked, and written commercial rights. Spending money is the user's decision.

## What studios actually do
- **Naughty Dog:** a mocap pipeline for The Last of Us, and motion matching and paired melee animations for Part II, are confirmed. Tracing and exaggerating mocap poses is documented only for Uncharted.
- **Embark:** the robots in ARC Raiders move with physics and a learned model, but looked good only after animators supplied reference gaits. No official source was found on how player characters are animated, so do not state it as fact.
- Shared lesson: both rely on reference motion from people and on someone looking at the result.
