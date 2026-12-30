# Fire, smoke, condensed water and sudden releases

**OWN CONCLUSION** is the default for every instruction, diagnosis and visual model. **START VALUE** applies to all suggested quantities, including dimensions, timings and speeds in tables. These are art trials for a metre-scale scene. **SOURCED** applies only to marked paragraphs. These are depictions, without fire prediction or safety applications.

## Decide what is being replaced

Cover the light and ask where material enters, which part is replenished, what detaches, which way the detached part goes and what remains after supply ends. Draw a line through the source and successive centres of the plume. Mark three widths across it. Draw one pocket of background cutting into the outline. Now advance the pocket upward while the bottom fills again. If the pocket merely fades in place, the result reads as an illuminated sign. If the entire outline translates, the wick appears to launch little ghosts.

**SOURCED [C](https://inchemistry.acs.org/atomic-news/shining-light-on-candles.html) [N](https://www.nist.gov/el/fire-research-division-73300/firegov-fire-service/fire-dynamics).** Levy describes molten wax supplied by the wick, vapour feeding the flame, convection shaping it and incandescent soot contributing yellow. NIST distinguishes energy carried by moving fluid from radiation and conduction. Its compartment example shows that available fuel alone cannot predict burning intensity. Opening a vent can admit oxygen and change the course of a ventilation-limited fire.

**SOURCED [U](https://www.usgs.gov/water-science-school/science/condensation-and-water-cycle?page=1).** The USGS distinguishes gaseous water from visible condensed liquid drops, with examples of cooling air, fogged lenses and suspended cloud droplets. Applying that distinction to a cup or breath below is an artistic analogy. No fixed distance from a spout or outdoor temperature follows from this source.

**SOURCED [G](https://blog.playstation.com/2021/01/12/how-stunning-visual-effects-bring-ghost-of-tsushima-to-life/) [R](https://blog.playstation.com/2021/09/16/from-resogun-to-returnal-the-evolving-vfx-magic-that-brought-atropos-to-life/).** Vainio describes a candle responding to local wind by extinguishing both fire and light and spawning smoke, including overhead smoke. An updraft helped keep leaves from resting unburnt in campfires. Housemarque describes injecting impulses into a velocity field and adding detail where individual particles exposed the coarse motion. Both make events affect neighbouring material.

**SOURCED [VUL](https://developer.nvidia.com/gpugems/gpugems/part-i-natural-effects/chapter-6-fire-vulcan-demo) [S](https://80.lv/articles/creating-stylized-combat-vfx-in-the-zelda-style) [Z](https://80.lv/articles/creating-a-vfx-explosion-in-ue4).** The Vulcan team varied animation starts and particle properties, moved to sorted alpha to handle overlapping flames and smoke and used a smaller render target. Seidel describes an alternative with separately masked flame sides and base and three painted smoke layers. Znoj built stylised smoke from shaped geometry with controllable highlights and described difficult seams between forms. The last two are personal projects, no evidence for how Nintendo or another studio implemented a shipped spell.

## A small build that exposes the mistakes

1. Place the physical opening, wick or contact patch. In side and top view mark where it meets the solid. Give each emitter an area and a local upward or outward direction. Attach the supply to the moving prop. Reserve world positions for shed matter. Rotate the prop through a half turn. Old smoke rotating too reveals a parenting error.
2. Draw an opaque silhouette first. Divide a flame into a low anchored cup, rising narrow tongues and occasional separated tips. Divide smoke into a feeding stem, turning head and fraying exterior. Build the empty spaces between them before colouring. Compare a filled black version against a normal capture. If both resemble a stack of balls, change birth intervals, overlap and taper.
3. Paint a field whose low values survive longest at the base. Drive a cut through it with upward-scrolling broad noise. Add a much smaller distortion confined to the boundary. Let a notch deepen until it disconnects a tip. Move that tip in the same direction as the rising material for the next drawing, then shrink it. A random texture every frame produces crawling grit.
4. Separate illumination from visibility. A flame may have a dense coloured body, a small brighter interior, a thin translucent fringe, weak distortion above and a pool on nearby surfaces. Smoke needs light-facing and shadowed portions. Steam needs a background it can cross. Keep the room visible with the luminous layer off and the plume visible with bloom off.
5. **SOURCED [Energy](https://www.awn.com/animationworld/animated-scene-elemental-magic-classical-art-hand-drawn-effects-animation) [Draw](https://cgworld.jp/feature/201805-yoshida.html).** Gilland starts from energy driving the shape. Yoshida shows an ascending flame in four drawings. The mass rises, narrows above the middle and tears free. Repeat the movement with variations. **OWN CONCLUSION.** Track the same narrowing point across the strip. Keep room light tied to total burning area so each tip needn't relight the room.
6. Cut supply abruptly in a test. The attached part should die first, detached parts continue, the wall loses direct light, an ember or hot surface can remain, and the sound tail belongs to the room. A hard delete at every layer exposes the system. Reset instantly only on a discontinuity such as unloading a level where no observer remains.

## Small sources

### Candle

**SOURCED [Wick](https://arxiv.org/pdf/2112.07240#page=1).** Araya and colleagues summarise earlier experiments with a stationary single flame and oscillation around 10 Hz for merged flames from three or more candles. **Change.** Remove automatic tip dancing in still air. **START VALUE.** Draw a 25 by 8 mm taper with a transparent cooler foot and a dark interruption at the wick. Introduce a draught. Move the tip 2–4 mm while the base holds. Let one side straighten as the other folds.

Paint a tiny reflected stroke on the curved wax and a broader weak patch on the holder. Move the nearest shadow edge a little. At game distance reduce to a short almond and one stable reflected spot. If the flame disappears intermittently as it shrinks, preserve integrated brightness with a dimmer minimum footprint. Check by walking away slowly. A tiny candle should rarely compete with speech. Give the snuff a short air sound and an immediate loss of warm reflection, followed by a thin grey thread that folds and drifts. A dark wick glowing briefly explains where it came from.

### Stove

Choose the mechanism before drawing. A gas ring needs a repeating set of fixed ports. Start 16 small blue wedges around a 9 cm circle, 8–18 mm high, with a brighter inner cone and quieter envelope. Change height together under the control and vary tips slightly. Hide the back through the pot. Flatten the top and spread some colour under the base when the pot sits close. A continuous glowing blue doughnut has lost the jets. Turn off every other port during diagnosis.

A wood stove needs an enclosed bed, uneven visible windows between logs and light limited by metal. Put the brightest openings between blackening faces. Light the floor through the grille, then suppress that patch when the opaque door closes. Keep a small red seam inside the glass and a metal tick well after the flame falls. An electric plate calls for a delayed surface ramp, reflected heat colour and cooling tail, no tongues. Check all three with the pan removed. They should still be identifiable from the support and light alone.

### Torch and camp

A hand torch has a fixed fuel head and a moving wake. Start with a 10 cm head, a 25–45 cm flame and rising strokes moving about 1.5 m/s. Emit from the exposed wrap. Keep the first handbreadth close to the moving head, then reduce attachment up the plume. On a fast sweep, leave the older tongues in air with partial inherited hand velocity. On stopping, let the root turn upright before the wake. Test a reversal. A rigid orange hairpiece needs less attachment, a sprinkler of detached balls needs more continuity near the fuel.

**SOURCED [Pool](https://www.cambridge.org/core/journals/flow/article/computational-examination-of-largescale-pool-fires-variations-in-crosswind-velocity-and-pool-shape/E9A7FF517322D98E9ECBB01169C8F710).** For pool fires the large recurring roll follows roughly 1.5 divided by the square root of diameter in metres, in cycles per second. Doubling diameter does not halve the frequency. **OWN CONCLUSION.** A log bed has gaps and separate feeds. Avoid applying that equation across it. Let tongues trade dominance at openings between logs. Keep an occluding log in front and tie a crack and spark release to a local shift.

Change the fire over a visit. Let a bright seam open, a charred edge drop into the bed, a brief shower rise and the new surface darken. Record the log change in state so the shower cannot repeat every loop. On low settings keep the log occlusion, changing dominant gap, one rising shape and warm receiver. Lose far sparks, expensive refraction and individual shadow lights first.

### Building

Block the room as connected volumes. Mark visible fuel, openings, ceiling line and the face on which soot can accumulate. Draw a darkening upper region spreading laterally under the ceiling, then a rolling mass leaving a high opening and rising past the facade. Feed separate recesses of flame intermittently behind the sill. Stage an exterior plume wider and slower in apparent turnover than the torch. For a 2 m opening try one 1.2 m lobe taking 1.5 s to clear the lintel and larger groups changing over 3–6 s. Uniformly scaling the camp makes a model house.

Keep an unbroken wall between active windows. Use the wall to mask light, select which floor receives the strongest spill and delay soot until the flow has passed. When a door opens change the aperture of visible light immediately. Change the local moving air next. If the story specifies a ventilation response, increase the affected burning region later as a separate authored event. A door does not prescribe a universal flare. Inside, let ceiling smoke reduce contrast in depth and obscure overhead lamps before hiding the ground. Gameplay that requires a visible route needs an agreed lower visibility bound or an independent navigation channel. Test from both sides of the doorway with exposure fixed, then with shipping adaptation.

## Things that leave the source

### Sparks, embers and ash

Distinguish a fast streak from a glowing fragment. For a log crack choose a small origin inside a gap. Send 3–9 points upward and out at 1–4 m/s with strong early drag. Stretch along distance moved during a short exposure, then shorten toward the turn. Let most dim in 0.2–0.6 s, with one slower chip continuing to glow. Give a heavy chip a descending arc and a contact bounce against the actual hearth. Give light ash broadside drift, irregular rotation and no bright tail. In silhouette the chip has area, the spark has direction and ash sometimes almost vanishes edge-on.

**SOURCED [Steel](https://www.jstage.jst.go.jp/article/stem/83/3/83_95/_pdf/-char/en#page=3).** For the studied carbon steels, first breakup is on the order of hundredths of a second. Smaller fragments break sooner. Pure iron showed no comparable bursting. **OWN CONCLUSION.** Start a grinding spark tangent to contact, then branch on the moving path. A short split can fit within one presented frame. Stretch the trajectory across that interval. Do not copy this clock to a log ember.

### Chimney, thick smoke and fog

At a 30 cm flue start one continuous thin stem crossing the lip, then overlapping lobes about 0.4 m across rising at 1–2 m/s. Introduce lateral drift gradually. A change in wind bends the arriving column and advects existing smoke. The distant end should carry a history of gusts. Enlarge the head while opening holes along its boundary and lowering density. Alternate which side rolls under. From above check that smoke emerges from inside the pot. From a hill check that the line tapers into the air without ending at the same height across roofs.

**SOURCED [Smoke](https://realtimevfx.com/t/smoke-lighting-and-texture-re-usability-in-skull-bones/5339) [Shade](https://simonschreibt.de/gat/company-of-heroes-shaded-smoke/).** Mederic found surface normals inadequate for smoke under varying light and stored four light directions. Trümpler identifies altered normals in Company of Heroes. **OWN CONCLUSION.** Try the cheaper surface treatment under the actual allowed views. Rotate into backlight. If each lobe looks like a lit ball, try directional shading on combined density. Keep the feeding region dense enough to hide the flame behind it.

Fog wisps have no necessary point source. Seed long low patches in damp hollows, across a pool or along a cold boundary. Try lengths of 2–6 m and drifting speeds of 0.1–0.4 m/s. Use a broad height fade and slow internal folds moving at slightly different speeds. Remove the top-heavy cauliflower head and ballistic rise. Let a walker divide the nearest layer with a moving capsule and leave two curling edges that close over a second. If a permanent tunnel appears, decay the displacement separately from the density. Preserve a denser distance layer so a foreground hole cannot clear the valley.

### Tea, pot, breath

**SOURCED [Steam](https://spark.iop.org/jet-steam-boiling-flask).** The Institute of Physics describes the clear gap in a flask jet before visible condensed droplets. **Change.** Drop fixed strand spacing and rise time for tea. A cup lacks that nozzle. Begin just inside the liquid ellipse behind the near lip. Let pale strands broaden and disappear unevenly. Move the cup and leave old material behind. Reduce visible height as it cools. Reserve hissing for a pressurised source.

For a pot distribute more sources across exposed water. A bubble cluster can briefly enlarge one plume. Under a lid suppress the centre, gather output at a gap, direct the initial jet along the lip and turn it upward farther out. On lifting, expose a broad short-lived cloud then settle to the open-pot state. Link the lid rattle to the actual lid and water sound to the surface. If vapour is drawn through the lid, switch emitters on the same event that changes the lid transform and collision.

For cold breath gate emission by exhalation. Start at the mouth or paired nostrils, advance 20–40 cm in 0.3–0.6 s, broaden the front, lose forward drive and let ambient drift own the last second. Run a short hard pulse after exertion and a longer quiet one at rest. End new emission during inhalation. Keep the old puff in world space during a head turn. Align the near sound to exhalation. From first person keep the densest region below the aiming line unless breath obstruction is intentional. A constant plume implies a leak.

### Dust

Give impact dust a fan hugging the surface before lift. At a shoe use a 12 cm source, push outward to 35 cm over 0.2 s, then let fines hang and drift for another 0.6 s. Put a few dark grains on shorter arcs. Change the source with the surface. Wet clay can give a displaced ridge and adhered specks, clean metal mostly sound. For floating room dust distribute sparse motes in depth and modulate visibility with the light volume. When the shutter closes, motes should lose illumination without rushing away. Check from outside the beam. A wall of uniformly luminous dots means the lighting mask is missing.

## Explosion as a sequence of transfers

**SOURCED [Hashimoto](https://gigazine.net/news/20111019_anime_effect_cedec2011/).** Hashimoto describes a dense explosion drawing followed by a clearer one as large debris leaves. He allows overlap on a running figure while protecting the eyes. **OWN CONCLUSION.** Draw the exposed character and ground first. On the next drawing remove a large fragment to open that sightline. For the fictional ground burst below R is the maximum visible hot radius. A suspended burst needs no automatic dirt skirt.

|START VALUE after trigger|Build and reason|Failure and inspection|
|---|---|---|
|Before zero if signalled|Show the failing seam or winding charge and the exact gameplay warning independently.|A random impact needs no artificial advance warning. Look for accidental light before the trigger.|
|0–33 ms|At the origin show one compact high contrast break and light the nearest faces. Start the attack sound locally.|If the whole display goes white, remove the screen layer and find the source again.|
|33–100 ms|Grow from about 0.2 R to 0.85 R with unequal lobes. Throw longer thin streaks through gaps. Push a low skirt across the floor.|A slowly inflating ball needs quicker early travel and a broken contour.|
|100–220 ms|Reach R with slowing edges. Punch dark clefts through the light, let opaque fragments overtake it, begin a rising smoky head.|If a hard ring suggests ongoing damage, shorten or fragment it unless the ring actually hits.|
|220–600 ms|Lose most emission, keep a few hot interiors moving behind cooler rolling faces. End direct light with the visible energy.|If smoke appears as a second unrelated explosion, seed it from the previous lobe positions and velocities.|
|0.6–2 s|Let fragments land individually and fines spread. Expose the changed surface. Shift sound to impacts, falling grit and room return.|If all fragments vanish together, use contact and cooling as independent endpoints.|
|2–6 s|Drift and thin residual smoke. Keep a scorch, broken edge or displaced debris where appropriate.|If it looks like a fresh danger zone, break its outline and remove the live accent.|

**SOURCED [Cloud](https://simonschreibt.de/gat/fallout-4-the-mushroom-case/) [Jet](https://simonschreibt.de/gat/company-of-heroes-flamethrower/).** Trümpler's external breakdowns distinguish Fallout 3's moving texture on geometry from Fallout 4's cloud silhouette with repeating interior detail. A Company of Heroes flame stream keeps a continuous body during turns. **OWN CONCLUSION.** For a close expanding roll, draw a curved mesh and travel along it. For a distant locked view, hold the outline and scroll the folds. Check a turn for visible gaps before adding loose sparks.

## Translate the same process six ways

Use the rows as complete treatments for the small flame, long plume, light condensate and burst. Carry the same source positions and event times across them. Change which evidence the drawing can afford.

|Style|Fire and embers|Smoke, steam, breath and dust|Explosion and receiver|
|---|---|---|---|
|Realistic|Layer directional footage or simulated sheets over a dense root. Vary start, prevent repeat landmarks. Keep chips shaded as they cool.|Light density from the scene, retain internal shadow in smoke, much weaker extinction in thin water wisps. Match dust to the receiver.|Use a baked turbulent head plus live directional chips, transient local light and a depth-tested skirt. Check through railings.|
|Painted|Design a long sweeping edge against two short bites, a small hot brush accent and a wandering tip. Paint away a corner each drawing.|Rotate large value masses under a scalloped outer stroke. Lose one side of steam against light. Let dust borrow floor brush marks.|Stage large unequal overlaps, then carve shadow wedges toward the centre. Echo a warm brush stroke on nearby planes.|
|Cartoon|Hold the foot, stretch the tip, pinch off a teardrop and replace from below. Give a coal one late bounce.|Roll smoke lobes over one another in clear poses. Give breath a widening comma, steam a broken S and dust squat curls.|Snap from a compact shape to an uneven star, overshoot into rounded puffs, hold a small soot joke. Use a single flat receiver patch.|
|Low poly|Join two irregular rings to an offset apex. Move upper vertices together, split a small facet at the tip.|Rotate broad faceted shells with open cutouts. A tapered folded strip can carry steam. Scatter a few floor-coloured triangles.|Turn planes outward quickly, remove faces in groups, replace hot faces with shaded lobes. Avoid sorting nested transparent solids.|
|Retro limited 3D|Use crossed cutout tongues with a short indexed animation and a small light pool quantised like the level.|Cycle dithered silhouettes slowly. Separate dense smoke from thin stippled steam by coverage. Lock grain to the intended grid.|Use a scaled burst sprite followed by coarse debris and a fixed scorch. Check rotating camera for disappearing edge-on cards.|
|Pixel|At 6 by 10 pixels keep two root pixels steady, shift the waist one pixel, fork, detach one cluster, close the gap.|Advance a gap through the silhouette rather than translating all pixels. Sparse diagonals suit steam, broad clusters suit soot. Dust settles to single marks.|Try drawings held 1, 2, 3, 4 ticks at 30 Hz, from compact wedge to broken cloud. Replace one local palette band on the floor.|

Review one quiet cycle, one interruption and the aftermath for each style. Compare the first and last interval across a loop, then run several emitters together to reveal repeated gestures. Turn the wind sideways, pass a person close, close the door and return later. If every system changes at exactly the same instant, separate propagation, local response and the time already released matter remains visible. If nothing changes, start with one convincing interaction at the closest source before adding distant detail.

## Two ways to keep a small puff interesting

**SOURCED [SLYNYRD, Pixelblog 31, 2020-12-14 URL, Projectiles and Explosions](https://www.slynyrd.com/blog/2020/12/14/pixelblog-31-shmup-sprite-design).** The artist starts the aerial expansion with thinning rings. Larger masses become more numerous as darkness intrudes, then rise at maximum spread. **SOURCED [supplied X notes](../practitioner-posts.md), Rafles, May 2019.** The author mentions traditional animation and shader work. **Picture only, reported by the supplied observer** — separate stages show drawing, scaling and a final controlled dissolve. Jason Tom Lee's January 2020 sheet, also picture only, compares straight travel with turning paths and changes in shading.

**OWN CONCLUSION.** Give each lobe an identity in your drawing. Mark its outermost pixel at launch, halfway and at breakup. Curve the upper lobe over a side lobe, keeping a dark overlap that travels with it. Let a smaller lobe separate through the growing gap. In the cheap version use the same drawings and move the centre and scale between held contours. On the last drawing threshold a hand-shaped field so the thinnest connecting neck goes first. Check both stepped and interpolated versions beside the character's actual cadence. A mathematically smooth scale can look out of place beside a sprite held for several ticks.

## Source key

- **C** · Max Levy, ACS inChemistry, 2020-12-22, wick and convection sections
- **N** · NIST, Fire Dynamics, updated 2025-09-09, heat transfer and structure curve
- **U** · USGS Water Science School, 2019-06-08, Condensation, examples and clouds
- **G** · Sucker Punch, Matt Vainio, 2021-01-12, Ghost of Tsushima, Wind, animals, Leaves and Duels, biome placement
- **R** · Housemarque, Risto Jankkila and Sharman Jagadeesan, 2021-09-16, Returnal, nodes, fluids and voxeliser
- **VUL** · Hubert Nguyen, NVIDIA, GPU Gems ch 6, Vulcan, animation, blending and performance, undated web edition
- **S** · Soenke Seidel, 80 Level, 2021-01-21, personal Unity study, projectiles through smoke
- **Z** · Gasper Znoj, 80 Level, 2021-04-07, personal UE4 study, mesh, shader and challenges
