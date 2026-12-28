# Checks

**S** = has a source. **V** = starting value, not proven; try it on a clip you know is good and adjust. A project's own thresholds take priority. Frame counts are for 30 fps.

| Measure | Passes | Type |
|---|---|---|
| Total slide of a planted foot | ≤ 10 mm. People notice slides under 21 mm in most conditions ([SCA 2011](https://diglib.eg.org/handle/10.2312/SCA.SCA11.287-294)) | V, based on S |
| Speed of a planted foot | ≤ 2.5 cm/s. Real recordings average 2.21 ([source](https://arxiv.org/html/2603.15546)) | V, based on S |
| Victim's first movement | 0–1 frames after contact | V |
| Accepted reaction timing | Fewer than half of viewers accept errors over 150 ms, early or late; a pushing study, not striking ([SIGGRAPH](https://history.siggraph.org/?p=110569)) | S |
| Force order | speed peaks in the order pelvis, chest, hand; by analogy with throwing studies | S, analogy |
| Prop's fastest moment | 0–2 frames before contact | V |
| Wind-up / strike duration | at least 2:1 | V |
| Eyes before head | 25–40 ms ([source](https://pmc.ncbi.nlm.nih.gov/articles/PMC2605952)); above 20–25° the head turns too | S |
| Grip contact | ≤ 15 mm | V |
| Hit contact | ≤ 10 mm | V |
| Torso inside furniture | 0 | V |
| Resting hand to surface | ≤ 5 mm | V |
| Palm direction | ≤ 25° off the surface it holds or rests on | V |
| Elbow bend plane | < 20° per frame while the arm is bent more than 15° | V |
| Arm and leg length | changes ≤ 1–2%; do not stretch to reach | S (vendor guide) |
| Completely frozen hold | no longer than 6 frames | V |
| Blender versus game | ≤ 5 mm and 2° | V |
| Hit-stop | 2–3 frames | V |
| Sound | at most 45 ms before or 125 ms after the picture (ITU-R BT.1359, from a summary) | S, weak |

## Where errors hide when the checks pass
- Only the hand and head are tracked while the elbow jumps. Track **every joint**.
- Only one arm is scanned while the other passes through the chest or the torso enters furniture. Scan both arms, torso, furniture, neighbours and prop separately.
- The same position is tested every time and the broken one is at the far end.
- Bone distance is clean but the skin is inside. Measure depth from the **skin surface**.
- Sparse frames look good and the ones between are broken. Look at every frame.
- Contact timing is adjusted again and again although the hand never reaches the target. Measure the distance first.
- The hand trembles because its contact point is chosen again every frame. Fix the point or move it smoothly.
