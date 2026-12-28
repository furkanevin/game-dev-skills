# Realistic character animation at TLOU / ARC Raiders level: what is known and what a tiny team can reproduce

Researched 2026-12-28. Source material for the skill.

**Claim labels**
- **[confirmed]** I read it on the linked page. Pages were read through a page-reading tool that extracts and summarises, so check exact wording before quoting.
- **[snippet]** Seen only in a search summary or a secondary site; I did not open the original. Treat as unverified.
- **[inferred]** My engineering judgement or arithmetic. No source states it. Tune it on real frames.
- **[unverified]** I looked and could not confirm it.

## 0. Short version

1. The quality of these games starts with **performed motion**, which people then edit for timing, pose and contact. Blending joint angles by hand skips the performance, which is why it looked fake.
2. Best route here: **film the action, run video-to-motion on a rented GPU, clean it in Blender, bake every bone, and play the clip in the game almost untouched.**
3. Bake **one finished attacker + victim pair per target** (left, right, opposite) offline. Clips are tiny. Do not ask runtime IK to create the three variants.
4. Runtime IK is a small, late, weighted correction at contacts. It must never re-solve the whole arm for the whole clip.
5. Scripts can prove "not broken" (sliding, penetration, jitter, contact error, export loss). Only looking at frames can prove "looks real".

---

## 1. Studio pipelines

### Naughty Dog

| Topic | What is public | Label |
|---|---|---|
| Mocap pipeline, TLOU1 | GDC 2015 talk: tools to capture, manage, clean raw data, convert it to animation curves and retarget to game skeletons. https://gamedeveloper.com/production/video-how-naughty-dog-did-the-motion-capture-for-i-the-last-of-us-i- | confirmed (article; talk not watched) |
| How mocap is pushed (Uncharted-era deck) | Shoot 30 fps video reference; trace the **extreme poses** of the mocap into fewer keys; time-warp to add snap; accentuate poses for silhouette; add keyframed breakdowns where needed; **add fingers from a hand-pose library**. https://www.slideshare.net/mobile/naughty_dog/uncharted-animation-workflow | confirmed for Uncharted; **inferred** to carry over to TLOU |
| Layering (same deck) | Full-body layers, additives and partials. Additives for aim, leans, breathing, flinches, idles; partials for face and reloads; additive spine combined with partial arms. | confirmed for Uncharted |
| Mocap share | About 80% mocap for gameplay, per a 2014 interview with Mike Yosh. https://htxt.co.za/?p=222499 | snippet (page returned 403) |
| Face, TLOU1 | Hand keyframed by the cinematic animation team, per David Lam. https://digitalproduction.com/2014/01/21/verfall-mit-historie-retro-artikel/ | snippet (paywalled) |
| Motion matching, TLOU2 | The studio switched to it. GDC 2021 talk by Michal Mach and Maksym Zhuravlov. https://gdcvault.com/play/1027118/Motion-Matching-in-The-Last | confirmed; clip counts, foot locking and clamping details are behind the login |
| Melee data, TLOU2 | Every melee attack has **attacker and target animations**, start/end conditions (range, facing, line of motion), and timeline tags for hit frames, tracking and invincibility windows. Tells were lengthened versus earlier games. https://gamedeveloper.com/design/how-naughty-dog-defined-melee-attacks-and-behaviors-in-i-the-last-of-us-part-ii-i- | confirmed |
| Melee variants, TLOU2 | Different attack sets by situation, e.g. attacks over a waist-high fence make the player lean back sharply. https://www.4gamer.net/games/364/G036471/20210722007/ | confirmed |
| Melee, TLOU1 | GDC 2014 talk by Anthony Newman, titled "Unsynced", covers how animations were synced. https://gamedeveloper.com/design/video-how-naughty-dog-designed-i-the-last-of-us-i-brutal-melee-system | confirmed it exists; techniques unverified. **Free on GDC's YouTube and worth watching** |
| Environment contact | Melee was animation-based with more collision-based elements added; weapons can hit scenery. https://gameinformer.com/e3-2018/2018/06/15/how-naughty-dog-is-enhancing-the-sequels-combat | confirmed |
| In-game face, TLOU2 | Nearly 20 emotional states for 25 key characters; about 40 hand-sculpted poses per set, ~15,000 poses in total; look-at target **plus small added saccades**; six breathing levels, open or closed mouth; hand-made melee reactions. https://blog.playstation.com/2020/08/28/the-story-behind-the-last-of-us-part-iis-staggeringly-realistic-in-game-character-facial-animation/ | confirmed |

I found no TLOU Part I (remake) animation pipeline source beyond this. Anything specific to it is assumed.

### Embark (ARC Raiders)

| Topic | What is public | Label |
|---|---|---|
| Enemy robots | Physics simulation + reinforcement learning. Policies output target joint angles to PD controllers; separate policy per task, switched by the behaviour tree. Talk by Martin Singh-Blom, GDC 2026. https://www.4gamer.net/games/609/G060942/20260312064/ | confirmed (press report of talk) |
| Why it finally looked good | Reward tuning gave robots that walked but lacked weight and rhythm. **Animator-authored reference gait cycles** plus adversarial imitation gave the visible improvement. The animation director judged results by watching videos. Same source. | confirmed |
| Enemy stack | Physics + learned locomotion + procedural animation. https://80.lv/articles/how-embark-studios-used-unreal-engine-to-create-arc-raiders | confirmed |
| NPC Celeste | Full body mocap and better facial capture from the actor, the first NPC to get it. https://www.pcgamesn.com/arc-raiders/celeste-frozen-trail-update | confirmed |
| **Player characters** | I found no official source on whether they use mocap, keyframe or motion matching. | **unverified; commentary presenting it as fact is assumption** |
| THE FINALS (same studio) | A technical animator describes working on infrastructure for putting mocap data on rigs, and using camera, anticipation and animation to hide input delay in third person. https://www.thefinals.wiki/wiki/Meet_The_Makers%CB%90_Movement | confirmed for that studio, not for ARC Raiders |

**Lesson for us:** even Embark's ML needed an artist's reference and a human eye. Numeric rewards alone did not produce good-looking motion.

---

## 2. Craft as measurable rules

Frames are at 30 fps (33 ms) unless noted.

### Rules with a source

| # | Rule | Number | Source |
|---|---|---|---|
| R1 | Planted feet must not travel | Viewers noticed slides **under 21 mm** in most conditions; corrected motion was preferred | SCA 2011, https://diglib.eg.org/handle/10.2312/SCA.SCA11.287-294 [snippet: abstract] |
| R2 | Foot speed during contact | Real mocap averages **2.21 cm/s**; a strong generator before cleanup 3.87 cm/s | https://arxiv.org/html/2603.15546 [confirmed] |
| R3 | Victim reaction timing | Reactions **more than 150 ms early or late** were accepted less than half the time; both directions equally noticeable | https://history.siggraph.org/?p=110569 [confirmed; pushing, not striking] |
| R4 | Reaction strength | Too strong is forgiven more than too weak; angular distortion hurts; there was some preference for reactions going outward from the attacker | same [confirmed] |
| R5 | Eyes before head | Eye saccade starts about **25–40 ms** before the head; the head joins for shifts above about **20–25°** | https://pmc.ncbi.nlm.nih.gov/articles/PMC2605952 [confirmed] |
| R6 | Flinch latency (bystanders, victim's own reflex) | Blink 20–40 ms, head 60–120 ms, neck 75–121 ms | https://en.wikipedia.org/wiki/Startle_response [snippet] |
| R7 | Force order | Pelvis, trunk, upper arm, forearm, hand: each peaks after the previous one and faster | https://pmc.ncbi.nlm.nih.gov/articles/PMC11565691 [snippet; pitching studies] |
| R8 | Elbow snaps late | In pitching, the elbow begins extending rapidly about **60 ms** before release | search summary of a pitching study [snippet] |
| R9 | Sound sync | Detectable when sound leads by more than **45 ms** or lags by more than **125 ms** | ITU-R BT.1359, https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.1359-1-199811-I!!PDF-E.pdf [snippet] |
| R10 | Body parts must not start or stop together | Torso and head lead, the bent arm trails then snaps just before impact | https://www.gamedeveloper.com/production/the-12-principles-of-animation-in-video-games (from Cooper's *Game Anim*) [confirmed] |
| R11 | Fast means few frames | Recoil to extension over 2 frames reads faster than over 5 | same [confirmed] |
| R12 | Hold after the hit | Hold the strong pose so it reads; too long feels unresponsive | same [confirmed] |
| R13 | Arcs | Fix gross arc breaks, keep some natural ones; perfectly clean arcs everywhere look floaty | same [confirmed] |
| R14 | Filtering | Low-pass body motion around 6–12 Hz, less on fast parts and fingers; over-filtering feels floaty | https://mocaponline.com/blogs/mocap-news/motion-capture-cleanup-guide [confirmed; vendor guide] |
| R15 | Limb stretch | Within 1–2% | same [confirmed; vendor guide] |
| R16 | Hit-stop | 2–5 frames typical | [snippet, weak source]. Smash holds longer for stronger hits: https://www.ssbwiki.com/Hitlag [snippet] |

I found no measured study of overhead strikes with a hand-held object. R7–R8 come from throwing and are used by analogy.

### Working targets [all inferred]

- **Balance:** ground projection of the centre of mass stays inside the support area, except in deliberate lunges, falls or when a hand or thigh takes load. For a seated man, support = seat contact + feet. If the free hand presses on the table, include it.
- **Hip-led:** pelvis speed peak at least 1 frame (at 60 fps, 2) before chest peak, chest before hand. If all peaks share one frame, reject.
- **Impact speed:** bottle-tip speed peaks in the last 0–2 frames before contact. If it peaks 4+ frames earlier, the character is braking and the hit looks weak.
- **Wind-up slower than strike:** at least 2:1 in duration.
- **Anticipation is opposite:** the chest and hand move away from the target before moving toward it.
- **Asymmetry:** no mirrored left/right poses; offset key times on the two arms by 1–3 frames.
- **Living holds:** no hold is truly frozen. Keep breathing at 12–18 breaths/min and 1–3 mm of chest or head drift.
- **Hands:** fingers wrap the bottle with no gap over 5 mm; thumb opposes; wrist under about 60° flexion. Rest hands **on** something (table, thigh, glass), never in the air.
- **Head and gaze:** look at the target before the reach begins; the attacker's gaze stays on the contact point through impact.

### Suggested beat sheet for the 1.5 s bottle gag [inferred]

| Frame (30 fps) | Attacker | Victim | Effects |
|---|---|---|---|
| 0–3 | Eyes, then head to victim | Idle, unaware | |
| 3–10 | Weight shifts to near foot or seat edge; pelvis starts; free hand reaches collar or shoulder | | |
| 10–12 | Grab lands; fingers close over 2 frames | Shoulder gives 2–4 cm **on the same frame**; eyes start to turn | Small cloth sound |
| 12–21 | Wind-up: chest rotates away, bottle rises, elbow bent | Pulled off balance, head turning up | |
| 21–23 | Brief moving hold at the top | Realises; shoulders lift | |
| 23–27 | Strike: pelvis, chest, arm, wrist | Starts to duck, too late | |
| **27** | **Contact** | Head moves on frame 27–28 | Swap, shards, sound, hit-stop |
| 27–30 | Hit-stop 2–3 frames, tiny shake | Same | Camera kick, 4–8 frames decay |
| 30–36 | Follow-through past the head; neck of bottle stays in hand | Head and upper body travel along the hit direction | Shards fall |
| 36–45 | Settle, look at the broken neck (comic beat) | Rebound, dazed sway, hand to head | Last pieces settle |

1.5 s is tight for grab + wind-up + hit + reaction. If it looks rushed, end the *attack* at 1.5 s and let the victim's reaction run on to 2.5–3 s.

---

## 3. Paired and contact animation

### What is documented

- **Warp points** (Gears of War 4): animators mark points in the clip that match physical landmarks; at runtime the game places the same points in the world and bends the **root trajectory** to match, with separate timing for translation, rotation and facing. One clip is evaluated rather than blending several. https://history.siggraph.org/wp-content/uploads/2022/09/2017-Talks-Bollo_High-Performance-Animation-in-Gears-of-War-4.pdf [confirmed, read in full]
- **Transitions:** the same paper cuts to the new clip and decays the pose and velocity difference with a quintic curve ("inertialization") rather than cross-fading. [confirmed]
- **Roles in one scene** (Unreal Contextual Animation): interactor and target each have a clip in a shared scene asset, one is primary, warping aligns the initiator, and different animation sets are chosen by distance or angle. https://vorixo.github.io/devtricks/contextual-anim [confirmed]
- **Constraining hand to prop** during contact, blended in and out: https://mocaponline.com/blogs/mocap-news/motion-capture-cleanup-guide [confirmed]
- Naive IK on close two-person contact can cause collisions and jerky motion: https://eprints.whiterose.ac.uk/106110/1/VRST2014.pdf [snippet]

### Recipe for this case [inferred]

1. Build one Blender scene with both characters, the real table, chairs and bottle at **true game dimensions and seat positions**.
2. Pick one shared origin (e.g. the victim's seat). Export both clips relative to it. Start both on the same clock.
3. Name contacts as data, for example:

```json
{"clip":"bottle_left","fps":60,
 "contacts":[
  {"name":"grab","start":20,"end":60,"from":"attacker.hand.L","to":"victim.shoulder.R","tolCm":1.5},
  {"name":"hit","frame":54,"from":"bottle.body","to":"victim.head.side","tolCm":1.0},
  {"name":"footL","start":0,"end":90,"from":"attacker.foot.L","to":"world","tolCm":1.0}]}
```

4. **Three targets:** use one performance, then make three finished pairs offline.
   - Side targets: turn from the pelvis and re-plant the feet; do not twist only the spine.
   - Do not simply mirror left to right unless the bottle may change hands.
   - Opposite: usually needs its own take, because he must rise and lean over the table. Film it separately.
5. **Safe warp range:** keep offline or runtime warping within roughly 15 cm and 20° per contact. Beyond that, make a new variant.
6. **Heights:** fix differences with the pelvis and spine first, hand IK last. Seated head heights vary less than standing ones, so choose a standard head contact height and let the victim clip meet it.
7. **Victim:** give the grab a response within 0–1 frames, the hit within 0–1 frames, a peak head displacement 2–4 frames later, then a slower return. Order: head, neck, chest, pelvis, arms.
8. **Table:** treat the table edge as a collider in Blender. If the torso enters, move the pelvis back or raise it; do not bend only the spine.

---

## 4. Blender to three.js without loss

### Blender 4.5 glTF exporter

Settings and defaults: https://raw.githubusercontent.com/KhronosGroup/glTF-Blender-IO/blender-v4.5-release/addons/io_scene_gltf2/__init__.py [confirmed]

| Setting | Default | Use |
|---|---|---|
| `export_force_sampling` | True | Keep on: bakes IK and constraints per frame |
| `export_frame_step` | 1 | Keep 1 |
| `export_def_bones` | False | If True, verify that sockets and prop bones survive |
| `export_optimize_animation_size` | True | Set **False** for hero clips while debugging |
| `export_optimize_animation_keep_anim_armature` | True | Keep on, so unmoving bones still get tracks |
| `export_reset_pose_bones` | True | Keep on, prevents pose leaking between actions |
| `export_rest_position_armature` | True | Keep on |
| `export_bake_animation` | False | Turn on if objects such as the bottle move by constraint |
| `export_anim_slide_to_zero` | False | Turn on if the action does not start at frame 0 |

**Bake first anyway** [inferred]: visual-key bake to a clean deform skeleton at 60 fps, all bones, then remove constraints and export that. A strike can turn a joint 30°+ in one 30 fps frame, so 30 fps can clip the peak.

**Compression trap:** gltfpack resamples animation to **30 Hz by default** and stores rotations at 12 bits. Use `-af 60` (or `-af 0`) and `-ar 16` for hero clips, `-kn` to keep named nodes, and `-ac` to keep constant tracks. https://raw.githubusercontent.com/zeux/meshoptimizer/master/gltf/gltfpack.cpp [confirmed for `-af`, `-ar`, `-ac`]

**Size is not a reason to drop bones** [inferred arithmetic]: 65 bones × 90 frames × 8 bytes is about 47 KB per 1.5 s clip at 60 fps before compression.

### three.js r187 behaviour that matters

- Quaternion interpolation takes the short path even if signs flip. https://raw.githubusercontent.com/mrdoob/three.js/r187/src/math/Quaternion.js [confirmed]. Still make baked quaternions sign-continuous so filters and compressors behave [inferred].
- If total action weight is below 1, the mixer blends the remainder with the bone's **saved original state**. https://raw.githubusercontent.com/mrdoob/three.js/r187/src/animation/PropertyMixer.js [confirmed]. So fade-outs with no idle underneath drift toward the original pose. Keep a base action at full coverage.
- **Likely cause of IK drift or jitter:** the mixer writes a bone only when its blended value *changed* since the last frame [confirmed, same file]. If your IK overwrote that bone and the clip is holding still, the mixer does not restore it, so IK can be applied on top of IK [inferred]. Fix: store the clip pose for IK bones after `mixer.update`, solve from that copy, and restore it before the next update.
- `makeClipAdditive` subtracts a reference frame, default frame 0 at 30 fps, and changes the clip in place. Unmatched tracks are skipped. https://raw.githubusercontent.com/mrdoob/three.js/r187/src/animation/AnimationUtils.js [confirmed]. Pass your real fps and a clone.
- `mixer.timeScale = 0` freezes all its actions, which gives simple hit-stop. `setTime` allows exact-frame tests. https://raw.githubusercontent.com/mrdoob/three.js/r187/src/animation/AnimationMixer.js [confirmed]

### Frame order [inferred]

1. Restore clip pose on IK bones.
2. `mixer.update(dt)` for attacker and victim from **one shared clock**.
3. Add breathing or look-at, faded to 0 on bones the hero clip owns.
4. Update world matrices.
5. Contact corrections: feet, then pelvis, then hands.
6. Attach bottle, trigger events, render.

### Where IK may touch a hero clip [inferred]

| Allowed | Not allowed |
|---|---|
| Foot lock to world during planted spans | Solving the whole arm for the whole clip |
| Hand nudge ≤ 3–5 cm inside a contact window, 3–5 frame ease in and out | Recomputing elbow direction from a fixed pole |
| Elbow pole taken from the **clip's own** elbow direction | Replacing wrist rotation (palm flips) |
| Clamp reach to ~98% of arm length | Idle IK left running under the hero clip |

Elbow jitter usually comes from a nearly straight arm or an unstable pole. Palm errors usually come from solving position only, or a wrong bone-axis map in retargeting. Always transfer wrist rotation as well as position.

### Retargeting [inferred]

Match rest poses first; copy rotations relative to rest; scale root translation by leg length (or seat height); then re-fix hands and feet with IK in Blender and re-bake.

**Round-trip test:** load the GLB, step to every frame, and compare world positions of head, hands, feet and pelvis with Blender. Pass: max 5 mm and 2°. Test once with game IK off and once with it on. The second difference shows how much the game is damaging the clip.

---

## 5. Source motion: options today

**4 GB GPU verdict:** nothing worth using runs comfortably on a 4 GB GPU. Kimodo can drop below 3 GB VRAM only by moving its text encoder to the CPU, and it needs a gated Llama-3-8B encoder download. Use a rented GPU.

### Video-to-motion

| Option | Hands / contact / feet | Price | Commercial licence | Where it runs |
|---|---|---|---|---|
| **NVIDIA GEM-X** | World-space body motion, 77-joint output; optional contact/IK cleanup using ankle, foot and **wrist** contacts at 30 Hz; clips up to 60 s; **tracks one person**; finger detail comes from a separate hand model | Free + GPU rental | Code Apache 2.0, model NVIDIA Open Model License; card says ready for commercial use [confirmed]. Includes SAM-licensed parts | Rented GPU; card lists A100 for inference, smaller GPUs untested by me |
| **NVIDIA EgoHand** (hands) | Hand reconstruction used by GEM-X | Free | Card says ready for commercial use, OpenMDW 1.1 [confirmed]; access may be managed | Rented |
| **SAM 3D Body** | Good single-image body + hands; no temporal or world motion by itself, so expect jitter and sliding | Free | SAM License: royalty-free, no non-commercial clause, prohibited uses listed; does not spell out "commercial" [confirmed] | Rented |
| SAM-Body4D | Adds temporal consistency, multi-person, occlusion | Free | Repo MIT, but built on SAM and other models: check each [confirmed MIT only] | Rented |
| **GVHMR** | Good world motion | Free | **Avoid:** commercial only for health; entertainment excluded [confirmed] | n/a |
| GENMO / GEM-SMPL | | | **Avoid:** NVIDIA non-commercial code licence [snippet] | n/a |
| Rokoko Vision 3.0 | One camera, one person, **no fingers**; hidden limbs track badly | Free: 30 s/month. Basic: 600 s/month at $10–12, though the page lists conflicting prices | Not stated for Vision output on pages I read [unverified] | Cloud |
| DeepMotion Animate 3D | Hands +0.5 credit/s; multi-person supported | Free 60 s/month | **Free = non-commercial**; paid plan required [confirmed]; price unverified | Cloud |
| QuickMagic | Hands and multi-person depending on plan; FBX/BVH | From ~$10–12/month [snippet] | Depends on plan; agreement does not say which [confirmed] | Cloud |
| Move AI | One camera (Move One) | ~$18/month starter [snippet] | Free tier appears non-commercial [snippet] | Cloud |

Sources: https://github.com/NVlabs/gem-x , https://huggingface.co/nvidia/GEM-X , https://raw.githubusercontent.com/NVlabs/gem-x/main/docs/DEMO.md , https://raw.githubusercontent.com/NVlabs/gem-x/main/ATTRIBUTIONS.md , https://huggingface.co/nvidia/EgoHand-v1 , https://raw.githubusercontent.com/facebookresearch/sam-3d-body/main/LICENSE , https://github.com/gaomingqi/sam-body4d , https://raw.githubusercontent.com/zju3dv/GVHMR/main/LICENSE , https://github.com/NVlabs/GENMO , https://rokoko.com/pricing/ , https://rokoko.com/products/video , https://www.deepmotion.com/pricing-animate3d , https://www.quickmagic.ai/ , https://docs.quickmagic.ai/docs/agreement.html , https://help.move.ai/en/articles/8851451-move-one-pricing

**Filming rules** [inferred, except occlusion limits, which Rokoko states]
- Film attacker and victim **separately**, against the same audio count, because one-person trackers and depth ambiguity break on contact.
- Use a chair and tape marks where the table edge is. A real table hides the legs.
- Locked phone at 60 fps, fast shutter, bright light, whole body in frame, three-quarter view. Add a second phone from the side as reference for depth.
- Swing a soft foam or empty plastic bottle at a **cushion or marked point, never at a person**.
- Clap at the start for sync. Do 5+ takes; choose by eye.

### Text-to-motion

| Option | Notes | Licence |
|---|---|---|
| **NVIDIA Kimodo SOMA-RP v1.2** | Trained on ~700 h optical mocap. Text plus **hand/foot targets, full-body keyframes and root paths**. 30 fps, max 10 s. BVH export with `--bvh`. Constraint error ~3 cm before cleanup; cleanup makes it exact. No finger motion, no object awareness, one character, foot skating possible. Best on locomotion, gestures, combat, everyday actions; seated striking not documented | NVIDIA Open Model License, card says ready for commercial use; NVIDIA claims no rights in outputs [confirmed]. **Avoid the SMPLX variant** (R&D licence) |
| Tencent HY-Motion 1.0 | 24–26 GB VRAM [snippet] | Commercial allowed under 1M monthly users, but licence and **outputs exclude EU, UK and South Korea** [confirmed]. Bad fit for a public web game |

Sources: https://github.com/nv-tlabs/kimodo , https://huggingface.co/nvidia/Kimodo-SOMA-RP-v1.2 , https://research.nvidia.com/labs/sil/projects/kimodo/docs/key_concepts/limitations.html , https://research.nvidia.com/labs/sil/projects/kimodo/docs/key_concepts/constraints.html , https://research.nvidia.com/labs/sil/projects/kimodo/docs/user_guide/output_formats.html , https://research.nvidia.com/labs/sil/projects/kimodo/docs/getting_started/installation.html , https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/ , https://raw.githubusercontent.com/Tencent-Hunyuan/HY-Motion-1.0/master/License.txt

Kimodo was tested on an L4 (24 GB) among others, so a Colab L4 is a sensible first try [inferred]. A free T4 may fail on system RAM when the text encoder is on the CPU [inferred]. Colab pay-as-you-go is about $9.99 per 100 units [snippet].

### Libraries

| Library | Content | Licence |
|---|---|---|
| **MoCap Online "Bar Drinking"** | 112 files: 48 sitting at bar, 48 at table, 16 standing, with finger motion; $44.95 list, sale at time of reading; Blender/FBX | Commercial use in a product allowed, no standalone redistribution; higher tier above an unstated threshold [confirmed]. https://mocaponline.com/products/bar , https://mocaponline.com/pages/legal |
| **Rokoko free assets** | 263 free clips; separate 13-clip fight pack with fingers, FBX, Mixamo skeleton, 30 fps | Page allows commercial games [confirmed]. https://www.rokoko.com/mocap/free-mocap-assets , https://www.rokoko.com/resources/rokoko-mocap-13-free-fight-animations |
| Quaternius Universal Animation Library | 120+ clips incl. sitting; stylised | CC0 [confirmed]. https://quaternius.com/packs/universalanimationlibrary.html |
| Mixamo | Large general set | Commercial use allowed, raw files may not be distributed, no ML training [forum copy of FAQ; official page returned 403]. A web game serves GLBs that can be extracted; a forum expert flags this as a grey area. https://community.adobe.com/questions-696/mixamo-faq-licensing-royalties-ownership-eula-and-tos-589400 |
| CMU mocap | Old, broad, no fingers | Allowed inside commercial products, no resale of data [snippet; official site timed out]. Some conversions carry NC licences |
| BONES-SEED | Large, BVH | Gated own licence, commercial use **unverified** |
| LAFAN1 | Good locomotion | CC BY-NC-ND [snippet]: **avoid** |
| Epic Game Animation Sample | 500+ | Unreal Engine only [snippet]: **avoid**. https://www.cgchannel.com/2024/06/get-500-free-game-ready-animations-for-use-in-unreal-engine |

I found **no ready-made bottle-over-the-head pair**.

### Suits and people

- Sony mocopi Pro Kit: $1,180 US; BVH and FBX export [snippet]. No fingers [inferred from its sensor placement].
- Rokoko Smartsuit Pro II: sources conflict, roughly $2,000–2,700 without gloves [snippet]. Not worth it for one gag.
- Freelancer: guides suggest about $50–300 per finished second [snippet, weak]. A sensible fallback for this one hero pair. Require source files, all bones baked, and written commercial rights.

---

## 6. Bottle break on a phone budget

**Documented**
- Games normally pre-fracture and swap in the broken version at runtime. https://link.springer.com/article/10.1007/s11042-022-13049-x [snippet]
- *Smash Hit* breaks only a small volume around the impact point, enforces a minimum edge length to avoid slivers, and caps solver work. https://gamedeveloper.com/programming/cracking-destruction [confirmed]
- Cracks in glass travel around 1,500 m/s. https://ceramics.org/ceramic-tech-today/video-speed-of-cracks-in-glass/ [snippet]. So a bottle is broken within one game frame: **never animate cracks spreading**.
- Blender's Cell Fracture is the usual tool; labels need separate handling. https://blenderartists.org/t/bottle-smash/561839 [snippet]

**Build [inferred]**

1. Model the bottle as a **thin shell with thickness**. Solid Voronoi chunks look like rock, a common reason for ugly glass.
2. Pieces: neck and shoulder stay in the hand as **one jagged piece**; 3–5 large curved pieces; 8–14 medium; 20–40 tiny chips as instanced triangles; one short sparkle or dust puff. Sizes must be very uneven, with smaller pieces near the impact.
3. Swap on the exact contact frame. At rest, shards must match the whole bottle's outline.
4. Velocity per piece = bottle velocity at that point (linear + spin) × 0.4–0.7, plus 1–2.5 m/s outward from the impact, plus ±30% random, plus spin of 5–20 rad/s. Most should continue **along the swing**, not explode as a sphere.
5. Gravity 9.8 m/s²; one bounce at 0.2–0.3 restitution on the table plane; settle; fade at 1.5–3 s. No physics engine needed. Alternatively bake the simulation in Blender.
6. Rendering: one shared material, no refraction pass; bright edge or fresnel term, opaque or cheap alpha; 2–4 draw calls using instancing or a merged mesh; no shadows on chips.
7. Liquid: a few stretched droplets and a wet decal help sell weight. Keep it clearly beer or water.
8. Timing: sound triggers on the contact frame. Preload and decode audio, and unlock it on an earlier tap. Layer a dull thunk, a sharp crack, then tinkles 80–400 ms later.
9. Hit-stop: freeze both characters 2–3 frames at 30 fps. Let shards run at 10–20% speed so the frame is not dead.
10. Camera: 1–2 cm or 0.5–1° kick along the hit direction, decaying in 150–250 ms. Offer a reduced-motion setting.

---

## 7. Quality control

### Scripted checks (fail the build) [thresholds inferred unless marked]

| Check | Pass |
|---|---|
| Foot slide in each planted span | Total ≤ 10 mm (viewers noticed under 21 mm, R1); mean speed ≤ 2.5 cm/s (R2) |
| Contact error, grab and hit | ≤ 15 mm grab, ≤ 10 mm hit |
| Penetration: torso/table, arm/table, hand/victim | 0 mm for torso; ≤ 5 mm for soft contacts |
| Hand resting contact in idle | Palm or fingertips ≤ 5 mm from the surface |
| Palm direction | Palm normal within 25° of the grip or surface target |
| Force order | Pelvis, chest, hand peaks in that order |
| Impact | Bottle-tip speed peak within 2 frames before contact |
| Victim onset | Head moves within 0–1 frames of contact; hard limit 150 ms (R3) |
| Jitter | Angular acceleration spikes above the 99th percentile of a good reference clip; direction flips on 3 consecutive frames |
| Elbow | Bend plane changes < 20°/frame while the arm is bent over 15° |
| Limb length | ≤ 1–2% change (R15) |
| Balance | Centre of mass inside support, except in listed frames |
| Dead hold | No span over 6 frames with every joint below 0.2°/frame |
| Export | Blender vs game ≤ 5 mm, 2°; every deform bone has a track |

The percentile method for jitter follows published practice (https://arxiv.org/pdf/2610.13549 [snippet]): use a good mocap clip as the yardstick, not a universal number. **Calibrate every threshold on one known-good clip before trusting it.**

### Checks that need eyes

1. **Side by side** with the reference video at the same frame numbers.
2. **Contact sheet** of key frames: start, grab, top of wind-up, 2 before hit, hit, 2 after, reaction peak, settle. View from the game camera, side and top.
3. **Silhouette:** flat black at phone size. Is the bottle, the head and the direction readable?
4. **Motion trails** of bottle tip, wrist, head and pelvis; look for kinks and uneven spacing.
5. Play at full speed first, three times, before stepping through frames. Then at 25%.
6. Play **without** effects and sound. If it only works with shards, the motion is weak.
7. Final check **in the game, on a phone**, not in Blender.

An agent must open the rendered images and name what it sees at each key frame. "Numbers pass" is not approval. The user gives final approval on video.

Stop rule: if two correction rounds do not fix the same complaint, change the **source take**, not the curves.

---

## 8. Honest gap and recommendation

### Out of reach here
- Motion matching with a large, purpose-shot mocap set and a capture stage.
- Hand-sculpted facial systems on the scale of ~15,000 poses.
- Physics-trained characters: Embark reports years of tuning for one robot's gait.
- Animators judging every contact by trained eye.
- Free movement with contact from any angle and height.

### Not needed here
The game has fixed seats, a fixed table, a mostly fixed camera and few actions. A small set of excellent authored pairs covers it.

### Most realism for least effort [inferred ranking]
1. Real performed motion as the source.
2. Whole skeleton exported and left alone at runtime.
3. Contacts that truly touch: feet, seat, resting hands, grab, bottle to head.
4. Victim reacting on the same frame and strongly enough.
5. Timing edit: slower wind-up, faster strike, short hold.
6. Hit-stop, sound and camera on the exact frame.
7. Eyes, head and breathing layered on idles.
8. Good hand poses from a small library (relaxed, bottle grip, collar grab, flat on table).

### Workflows, ranked

| Rank | Workflow | Why | Risk |
|---|---|---|---|
| **1** | **Film it, GEM-X on a rented GPU, Blender cleanup, bake 3 pairs, thin runtime** | Real weight and timing, exact action, commercial licence, near-zero cost | Setup effort; fingers and contacts need manual fixing |
| 2 | Kimodo with hand and foot targets, then the same cleanup | No filming; easy to make 20 variants; targets fit three directions | Seated bottle strike may be outside what it does well; no object awareness |
| 3 | Buy or download seated base motions + fight clips, splice upper body in Blender | Good idles immediately; fingers included in the bar pack | Splices bring back the "blended" look for the hero hit |
| 4 | Pay a freelancer for the hero pair | Best craft per hour of your time | Cost, brief and rights |
| 5 | Pure keyframing by an AI agent | Free | What already failed; only for small fixes and hand poses |

Use 1 for the hit, 3 for idles, 2 as backup when a take fails, and 4 if two filmed attempts still disappoint.

### First experiment (small, decisive)
1. Film **one** target (left): 5 attacker takes and 5 victim takes.
2. Process the best pair; no cleanup. Put the raw motion on the characters and watch it.
3. If the raw take already feels more alive than the current version, continue. If not, change the take or the tool before cleaning anything.
4. Clean contacts, bake, run the export test with game IK off, then on.
5. Only after approval, make right and opposite.

---

## 9. Not verified

- ARC Raiders player-character animation method.
- Contents of the GDC talks behind logins or in video (TLOU2 motion matching, TLOU1 melee).
- GEM-X quality on seated, occluded or striking motion, and its minimum GPU.
- Kimodo quality for a seated bottle strike.
- Commercial terms for Rokoko Vision output; which QuickMagic plans allow commercial use; current DeepMotion and Move AI prices.
- Mixamo's official wording for web games.
- BONES-SEED commercial terms.
- Any measured kinematics for hitting with a bottle; throwing data is used by analogy.
- All thresholds labelled inferred. None of this was tested in a finished game.
- This is not legal advice; reread each licence on the day of use.
