# Lighting recipes by place and mood

Research date 2026-12-28. [O] marks opened official evidence. [J] marks original judgement without an external URL. All cards, values, sound links and diagnostic suggestions below are [J]. They are experiments for a metre-scale game. They are not measured weather, architectural standards, or settings claimed for a published game.

## How to execute a card [J]

Choose by the action after the title. If the action differs, exchange recipes. A surgery puzzle in a ruined church may need the kitchen worktop treatment. The roof still determines the daylight direction. Record the camera, nearest and farthest required targets, time to react, material samples and causal sound. Use the environment report to establish openings, plausible fixture mounts, light blockers and places to rest the eye.

Each setup gives key then fill. Numbers like 4/1 compare their isolated linear luminance contributions on the same matte grey witness at the action, with fixed normal facing between sources. If one cannot reach that normal, use two identical cards turned to face their respective source and record that convention. A key at zero would mean no key. Values below one let the broad return dominate. Kelvin labels are desired appearances under a common neutral balance. Hex labels are sRGB tints. Convert to linear before scaling. Use a neutral light check on saturated costumes. Distant fill also supplies the default shadow family.

E is exposure offset in stops. First set E0 independently per location so a matte 18% grey witness in the main action under both sources displays around sRGB code 118/255 with the intended view transform. Then multiply scene radiance before that transform by 2 raised to E. Freeze this gain across all tests in that area. For continuous maps interpolate explicit gains across transition zones. Recalibrating every frame defeats darkness. Treat specular and white fabric as separate checks.

Air followed by a distance in metres means half the original object-to-background contrast remains at that range in a simple uniform fog model. Use transmittance exp(−0.693147 × distance / half-distance). Mix toward a lit air colour taken from the far horizon, in linear space. Clear means omit fog. Local steam and spray may need separate masks. Softness describes a desired shadow edge. For a small distant source use angular width in degrees. For local sources use emitter width and measured gap as in light-craft. Confirm on actual receivers. A shadow filter is only an approximation.

Start with one dominant real-time shadow and a static fill. On phone assume each card also replaces fixed lighting with painted or baked gradients, local reflections with a small shared environment and moving grounding with a blob unless a stated check requires more. Style means simplify the cause into graphic shapes. Keep the fallback visible during development. Mobile substitutions must preserve boundaries used in play.

[O] [Fog](https://dev.epicgames.com/documentation/en-us/unreal-engine/volumetric-fog-in-unreal-engine) documents temporal trails from rapid light changes and volume cost tied to resolution. [J] Keep gunfire and instant gags out of long-history fog. [O] [Water](https://oceanservice.noaa.gov/facts/oceanblue.html) explains preferential absorption of red in ocean water. [J] The underwater card is an art translation with independent visibility tests. [O] [Budget](https://unity.com/blog/how-to-create-atmospheric-environments-on-a-budget) shows how a projected architectural shadow can organize a space. [J] Check its purpose before spending on projection.

## Outside and weather [J]

### 01. Noon | judge jump distance

Sun 65 degrees up and sky, 4/1, 5600/8000 K. Use a crisp 0.6 degree sun and short connected foot shadows. Air 300, E0, gentle highlight rolloff. Dry insects sustain the stillness. If paving looks vertical, compare shadow length on steps from landing and takeoff. Lower sun slightly or bevel the edge. Style groups shade into violet wedges. Phone keeps one tracking foot shadow.

### 02. Overcast | read local colour

Bright cloud opening against whole dome, 1/1, 6400/7200 K. Use a 55 degree soft gradient with contact only. Air 180, E0, low bloom or none. Continuous wind replaces hard rhythmic cues. Equal values can flatten a road into grass. Blur the junction, then darken verge material or add sheltered shade. Style paints one sky-facing band. Phone uses hemisphere plus vertex shelter.

### 03. Golden hour | lead toward home

Sun 9 degrees high through a gate against sky, 5/1, 3500/7600 K. Use a 1 degree firm elongated shadow. Air 140, E−0.3, warm shoulder with restrained glare. A distant bell marks the destination. Long bars may mimic blockers. Run across them and compare collision view. Break the fence rhythm. Style uses long peach polygons. Phone bakes the chosen hour.

### 04. Blue hour | discover occupied rooms

Western sky patch and overhead dome, 1.5/1, 6800/9500 K. Broad 25 degree soft shade under eaves. Windows internally 2900 K. Air 220, E−0.8, slight glow on panes alone. Voices mark occupied bays. If every window invites entry, label doors in silhouette and dim upper floors. Count false approaches. Style groups windows by household. Phone uses emissive atlas states.

### 05. Moonlit night | follow a ridge

Moon behind ridge and open sky, 3/1, #cbdafa/#8598bc. A firm 1 degree cast shadow preserves rocks. Air 120, E−1.8, muted chroma with lifted dark toe. Wind changes at exposed crests. Bright cobalt grass reads as noon through a filter. Check a neutral crop without sky. Reduce gain and isolate pale skyline. Style uses two ink values. Phone paints ridge breaks.

### 06. Night street | cross between safe islands

Shielded lamps every crossing against sky, 6/1, 3000/7500 K. Use 0.4 m fixtures with medium post shadows. Air 90, E−0.8, compress hot bulbs. Transformers buzz only near poles. Cars can erase the entire next cue. Test with a parked van and keep a second curb reflector. Style cuts trapezoids around stops. Phone bakes pools and animates headlights alone.

### 07. Rain | distinguish shelter

Shop awning strips against storm sky, 2/1, 4100/7000 K. A 2 m strip gives soft shelter shadows. Air 65, E−0.4, cap streak bloom. Roof drumming changes to individual drops inside. A uniformly mirrored floor hides puddle depth. Orbit with reflections disabled and restore rough islands. Style draws interrupted vertical colour echoes. Phone scrolls sparse camera-near streaks and uses fixed wet masks.

### 08. Snow | read banks and footprints

Low winter sun against snow return, 1.6/1, 5100/7600 K. Use 2 degree softened blue hollows. Air 110, E−0.4, compress whites before clipping. Footfall crunch changes with crust. If the slope disappears, count channel clipping in snow alone and graze it with side light. Style reserves paper white for ridges. Phone uses vertex cavities with transient step decals.

### 09. Dense fog | navigate by range

Hidden sky opening and scattered return, 0.7/1, 6200/6600 K. Broad 70 degree shade with short grounding. Air 18, E0, no added milky grade. Buoy sounds repeat at landmarks. If an obstacle appears after braking must start, measure first visibility at top speed. Extend half-distance or add nearer posts. Style uses discrete depth bands. Phone uses vertex fog on sufficiently subdivided ground.

### 10. Forest | find the clearing

Sun through canopy against green return, 4/1, 5200 K/#acbd99. A 2 degree broken shadow leaves trunks connected. Air 75, E−0.4, soften distant contrast. Bird calls open into wind at clearing. Dapple can resemble pickups. Disable leaf motion, then mask small holes over the trail. Style groups branches into crowns. Phone projects one low-frequency canopy mask.

### 11. Underwater | find the ascent

Surface opening and water return, 2/1, #8fe3ea/#347f91. Use 12 degree diffuse shadows below ledges. Air equivalent 12, E−0.7, attenuate distant reds progressively. Bubbles ascend toward the brighter plane. If caustics read as hazards, freeze and lower their contrast on actors. Verify up direction without HUD. Style draws broad moving loops. Phone scrolls one world-anchored texture on upward faces.

### 12. Desert | separate heat from danger

Sun at 48 degrees against sand return, 3/1, 5800/4600 K. Hard 0.5 degree shadows under rocks. Air 240, E−0.2, weak distant distortion only. Wind scrapes along dune crests. Shimmer on the path may hide mines. Compare moving targets with distortion off and mask nearest playable depth. Style uses flat gold planes and plum lee slopes. Phone drops distortion.

### 13. Cave | infer enclosed scale

Skylight shaft against rock return, 8/1, 7000/4800 K. A 4 m mouth makes soft shadows on near walls and firmer distant cuts. Air 45, E−1.2, protect bright mouth detail. Drips echo beyond visible space. A glowing ceiling with no opening breaks enclosure. Inspect upward and trace each patch. Style cuts one angular wedge. Phone paints shaft spill into stone.

### 14. Torch dungeon | anticipate patrols

Wall flame against sandstone return, 5/1, 2100/3300 K. A 0.25 m flame gives medium moving occlusion. Air 30, E−0.7, small steady halo. Crackle follows fuel. Synchronous flicker makes the whole corridor pulse. Plot summed luminance and hold most spill constant. Style animates flame silhouette alone. Phone shares one dynamic shadow at the encounter and keeps other pools static.

## Rooms [J]

### 15. Living room by day | inspect family traces

Side window against plaster, 3/1, 6100/4700 K. A 2 m opening draws soft sofa shade. Clear, E0, roll off exterior whites. Garden sound enters at glass. If picture frames become white squares, test seated and standing reflections. Tilt frames or move the opening. Style paints a broad diagonal across furniture. Phone bakes daylight and preserves glass accents selectively.

### 16. Living room evening | make a person approachable

Shaded reading light and ceiling return, 2/1, 2800/3500 K. Use a 0.5 m shade with soft cheek shadow. Clear, E−0.5, very low bloom. Fabric rustle carries over a quiet radiator. Orange skin against orange walls disappears. Desaturate return and test head turns on several complexions. Style surrounds faces with quiet masses. Phone adds a chair-local ambient term.

### 17. Bar | pick the speaker

Pendant over counter and back shelf, 3/1, 3200 K/#8eabbc. A 0.6 m soft pool casts bottle shadows away from eyes. Air 35, E−0.8, reduce highlight sparkle. Glass sounds locate service. If bottles win every glance, replace them temporarily with matte blocks. Lower shelf response or simplify normals. Style turns labels into grouped strokes. Phone uses one shelf card with a painted return.

### 18. Card table | protect private information

Pendant and felt return, 2.5/1, 3400 K/#b6bc9a. A 0.75 m diffuser casts soft fingers across felt. Clear, E0, no vignette or depth blur on cards. Chips click on turn handoff. Gloss may reveal hidden ranks in reflections. Inspect every seat with opponents' hands populated. Roughen and exclude private geometry from reflections. Style uses flat rank colours. Phone draws contact ellipses under stacks.

### 19. Kitchen | judge preparation state

Under-cabinet strip against window, 1.5/1, 4300/6000 K. A 1 m source softens knife shadows sideways. Clear except local steam, E0, preserve neutral whites. Sizzle intensifies with browning. A warm grade can fake cooked food. Compare raw and cooked patches after grade and supply shape changes. Style separates three doneness swatches. Phone animates a masked steam sprite away from controls.

### 20. School | locate the active classroom

Tall courtyard windows against painted walls, 3/1, 6200/5100 K. Soft 1.8 m openings break at door recesses. Clear, E0, restrained contrast. A lesson leaks through one doorway. Repeated identical bays erase location. Check the return walk without room numbers. Let blinds differ by use. Style chooses one large board silhouette per class. Phone bakes window rhythms.

### 21. Hospital | find sterile task areas

Ceiling panels against white wall return, 1.2/1, 5000/5300 K. Broad 1.2 m soft shadows below beds. Clear, E+0.2, compress whites without cyan wash. Ventilation pauses near automatic doors. White rails vanish into sheets. Measure rail edges after scaling and add neutral underside bands. Style uses cool outline groups. Phone shares ceiling illumination across bays and keeps bed grounding.

### 22. Office | read monitors and colleagues

Window blinds against ceiling panels, 1.8/1, 5800/4200 K. A 2 m diffuse key makes soft partitions. Clear, E−0.2, prevent screen bloom. Key taps locate occupied desks. Auto gain can pump when reading mail. Push in on a white document and lock the meter outside the display. Style groups desks by lit screens. Phone uses independent readable screen textures.

### 23. Corridor | announce a turn

Side door against overhead utility light, 4/1, 3800/5600 K. A 0.9 m opening makes a firm jamb shadow. Air 55, E−0.4, no edge darkening. Fan sound bends around corner. The end wall can outshine the route. Check the earliest fork frame in blur. Cull distant spill. Style paints an L-shaped floor wash. Phone uses one occluded decal.

### 24. Basement | reveal a low obstacle

Stair bulb and concrete return, 6/1, 3000/4300 K. A 0.15 m bulb makes tight pipe shadows. Air 25, E−1, preserve dark toe detail. Metallic resonance warns of headroom. A crossing shadow can look like a step. Move laterally with depth overlay, then offset the lamp and mark actual pipe edges. Style uses chunky contact bands. Phone bakes occlusion under joists.

### 25. Abandoned house | reconstruct an event

Roof breach against dusty walls, 5/1, 6500/4200 K. A jagged 1 m opening draws medium beam shadows. Air 22 locally, E−0.8, faint shaft without global sepia. Loose roofing rattles overhead. A pristine bright patch amid decay needs a reason. Follow rain path to washed boards and inspect from upstairs. Style uses a torn polygon. Phone paints debris shade and one dust cluster.

### 26. Spaceship | understand power state

Recessed service strips against hull return, 2/1, 4700 K/#a3bfd4. A 2 m run gives soft modular shade. Clear in normal operation, E−0.4, restrict bloom to powered seams. Hum stops by circuit. Glowing walls after shutdown expose stale indirect light. Toggle zones with reflections isolated. Style changes strip shape for backup power. Phone crossfades two vertex colour sets.

### 27. Neon city | select a shop among signs

Target marquee and adjacent reflected shopfronts, 3/1, #ffbf95/#799cd9. A 3 m panel casts soft sidewalk shadows. Air 70, E−0.9, compress signs before adding a small halo. Music leaks on door opening. Saturated channels can collapse text. Inspect each channel and reduce core energy while widening neutral letter interiors. Style assigns one hue per block. Phone uses prepainted halos with depth masks.

### 28. Shop | compare merchandise

Track light against broad ceiling, 2/1, 4100/4800 K. A 0.35 m head gives medium shelf shadows. Clear, E0, neutral grade. Scanner chirp confirms selection. A luminous price tag can beat the item. Hide tags and compare first fixation, then lower inactive tag contrast. Style uses shared shelf bands. Phone bakes shelf occlusion and rotates a single highlight on inspected stock.

## Performance spaces and special cameras [J]

### 29. Stage or show | land a punchline

Follow spot against curtain return, 7/1, 4000 K/#8875b2. A firm cone with 0.4 m source leaves defined leg shadows. Air 40, E−0.3, soft shoulder. A drum stop precedes the reveal. A tracking cone may anticipate the joke. Replay with audio timeline and delay until the gesture. Style snaps between static masks with eased brightness. Phone uses floor oval and actor tint.

### 30. Sports field | track a fast ball both ways

Opposing flood banks, 1.3/1, 5200/5500 K. Broad 8 m banks with soft merged grounding. Air 400, E0, no adaptive gain or motion smear on ball. Crowd swells with possession. Multiple sharp shadows can fake extra balls. Replay identical arcs in reverse against sky, turf and boards. Merge shadows. Style adds contrasting ball border. Phone uses one height-scaled blob per player.

### 31. Vehicle at night | keep road above dashboard

Headlamp return from road and sky, 4/1, 4300/8000 K. Twin 0.2 m sources cast firm roadside shadows. Air 100, E−1, limit windshield glare. Tyre hiss changes on wet surface. Repeating tunnel lights may strobe. Analyse fastest replay offline and soften transitions into continuous strips. Style paints road wedges. Phone projects one combined headlight mask with obstacle clipping.

### 32. Character select | compare costumes honestly

Studio key and pale cyclorama return, 2/1, 5500/6000 K. A 2 m softbox gives broad jaw shadow. Clear, E0, neutral grade matching game output. Cloth sound follows rotation. A showroom rim can imply a false material. Compare front and back with a gameplay neutral station. Style uses the same gameplay ramp. Phone shares a fixed environment with a soft floor disk.

### 33. Product diorama | reveal craft scale

Window card and tabletop return, 3/1, 5000/3900 K. A 0.3 m card over a 0.25 m model yields soft contact-rich shade. Clear, E0, shallow focus outside action. Small wooden knocks suggest mass. Excess blur loses the rear objective. Check near and far clicks at game size. Style paints a curved highlight. Phone blurs a static background once.

### 34. White void | read a white object

Overhead sail and white cove, 1.5/1, 5600/5600 K. A 4 m source gives soft floor contact. Clear, E0, reserve pure white for background. A muted foot tap defines an invisible plane. If shoulders vanish, add dark reflection flags beyond frame and test a full orbit. Style adds a narrow grey contour. Phone uses a baked contact gradient and solid backdrop.

### 35. Playable horror | doubt what lies beyond

Emergency door slit and weak floor return, 9/1, 4100/6300 K. A 0.12 m slit leaves hard frame shadows. Air 16, E−1.6, lifted toe without heavy vignette. A latch rattles behind the door. Black crush may remove the handle. Check a dim phone and a bright room. Widen the reflecting bevel. Style reserves one pale shape. Phone keeps a fixed readable floor band.

### 36. Party arena | track four simultaneous choices

Overhead soft canopy against coloured booths, 1.7/1, 5100 K/#c1b4e2. Broad 5 m soft shadows. Clear, E0, no global colour pulses. Percussion announces lane changes. Confetti may erase team identity. Test maximum overlap in greyscale and clear particle space near heads. Style assigns shapes to teams. Phone limits confetti area and replaces fireworks with expanding ribbons.

### 37. Fantasy shrine | signal a rule change

Open oculus against stone return, 4/1, 5700 K/#94acbe. A 2 m opening gives a medium pedestal shadow. Air 38, E−0.5, glow only inside carved channels. A chord resolves when channels join. If every rune appears active, inspect pre-activation without audio and break the inactive path. Style fills symbols in sequence. Phone animates an emissive mask with baked spill states.

## Adapting and rejecting a recipe [J]

Keep the same geometry, asset identifiers, paths and exposure record. Make two alternatives changing only the dominant direction or source footprint. Generate a plate for key, fill, combined, fallback and the player's final screen. Compare subject identity, action timing, visible shadow cause and the answer a blind reviewer gives. A dramatic image loses if the player misses the verb.

At a seam between cards, choose which source can physically cross. In a stadium tunnel the bright field can light the first landing through the mouth. A distant scoreboard cannot fill the whole service corridor. Place a short gradient for indirect spill. Walk out backwards, wait at the threshold and repeat at both quality extremes. Check sound occlusion at the same point. If darkness is part of a rule, preserve the rule before matching mood.

When a ratio fails, first establish whether the key actually reaches the witness. Check normal orientation, visibility, material, fog and exposure in that order. If the witness matches but the player fails, re-evaluate scale and meaning. A bright, exquisitely lit latch still fails if it is two pixels high. Ask for a silhouette change or a camera adjustment.

## Top 15 rules

[J]

Rule and reason | Exception | Check
---|---|---
Select by verb to prioritize action | Scenic pause | Describe the task
Measure one card to compare sources | Opposed lights | Record normal
Lock exposure to preserve mood | Authored doorway | Wait in threshold
Choose fill from surfaces for cohesion | Graphic flat art | Neutralize wall
Reserve white for shape | Intentional void | Inspect channels
Set air by target range | Local plume | Timed approach
Tie sound to source for presence | Intentional misdirection | Switch source off
Test reverse route to catch glare | Locked camera | Walk back
Protect shared rules on phone | Cosmetic shadow | Replay low tier
Keep private objects private | Deliberate mirror puzzle | Inspect reflections
Limit atmospheric history for motion | Static haze | Cut light abruptly
Separate signals by shape for access | Decorative colours | Remove hue
Preserve contact to imply weight | Floating magic | Lift object
Calibrate highlights on moving surfaces | Fully matte art | Orbit wet floor
Reject unsafe repetition early | Steady light | Analyse fastest capture

## Numbers table

Value | Unit | Condition | Evidence
---|---|---|---
118 | sRGB code | action grey starting calibration | [J]
−1 | stop | half radiance before transform | [J] definition
0.693147 | dimensionless | approximate natural log of two for fog | [J] derivation
12–400 | m | proposed contrasting water and field ranges | [J]
0.12 | m | example narrow emergency opening | [J]
1.3/1 | linear ratio | opposed field banks | [J]

## Faults by appearance

[J]

What you see | Possible causes | Test that separates them | Fix
---|---|---|---
Milky room | Fog or raised blacks | Disable fog | Extend half-distance or reset curve
White snow sheet | Clip or flat normals | Lower gain temporarily | Roll highlights or graze banks
Amber soup | Warm bounce or grade | Bypass grade | Neutralize stronger offender
Purple face in club | Mixed signs or missing fill | Solo each sign | Add pale task source
Ghost shaft | History or overlapping cards | Cut and wait | Exclude fast light or remove duplicate
Night becomes day | Auto meter or bright sky | Freeze meter | Limit gain or reduce sky
Wrong lane chosen | Bright booth or competing effects | Hide confetti | Simplify lane backdrop
White object vanishes | Shared value or glare | Matte preview | Add flag or grey edge

## Unknown or disputed

[J] None of these cards was benchmarked or tested with players. Exact Kelvin conversions, spectra, measured lux, atmospheric scattering, acoustic propagation and device tolerances are not verified. A uniform contrast range cannot describe a layered storm. Keep authored fog separate from navigation truth.

## Sources

- Fog <https://dev.epicgames.com/documentation/en-us/unreal-engine/volumetric-fog-in-unreal-engine>
- Water <https://oceanservice.noaa.gov/facts/oceanblue.html>
- Budget <https://unity.com/blog/how-to-create-atmospheric-environments-on-a-budget>
