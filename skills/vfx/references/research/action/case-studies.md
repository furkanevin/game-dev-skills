# How shipped games make an event legible

Each first paragraph is **SOURCED** within the limits stated. Camera and style labels are viewing context. **Transfer** paragraphs are **OWN CONCLUSION**, including the failure tests and their alternatives. Sequence gives dependency or playback order unless the artist describes production order. Where no discarded prototype is reported, the transfer paragraph tells you what to reject in your own test. It is not studio history. B analyses describe what an outside artist could establish. Development reports document work on the named game, without guaranteeing that every setting survived release. See the [register](INDEX.md) and [numbers](timing-and-numbers.md).

## Reading contact

### 1. Sakuna: Of Rice and Ruin · side view, drawn-looking action

**SOURCED [Sakuna](https://gamemakers.jp/article/2022_05_11_2382/).** Edelweiss developer Naru describes the problem of a wide shot. A peripheral enemy caught on spikes can interrupt play for a reason the player never saw. He avoids stops for unattended events, discusses freezing the participants and insists on movement in the impact effect. Stopping everything can look like a performance failure.

**Transfer.** Follow the player's current exchange. Hold the bodies, send fragments onwards and inspect the next input. Reject a global pause for distant traps unless the whole group needs to observe that event.

### 2. Super Smash Bros. Ultimate · shared arena, highly varied silhouettes

**SOURCED [Smash](https://news.denfaminicogamer.jp/projectbook/181221) [Lag](https://www.ssbwiki.com/Hitlag) [Jab](https://ultimateframedata.com/mario).** Sakurai connects contact pause and sound to how a blow feels. Community documentation separates when a hit can occur from the delay it can add. Mario's first jab can connect on frames two and three and already lead into another jab on five. Hit pause depends on attack data and modifiers.

**Transfer.** Sketch the miss first. Insert the pause only at confirmed contact and let the next attack interrupt the residue. Reject the assumption that every player is inactive during the entire delay. Smash itself permits directional influence during hitlag.

### 3. Dead Cells · side view, pixel art

**SOURCED [Bake](https://www.gamedeveloper.com/production/art-design-deep-dive-using-a-3d-pipeline-for-2d-animation-in-i-dead-cells-i-) [Weapon](https://www.gamedeveloper.com/design/designing-each-of-the-50-weapons-in-i-dead-cells-i-to-feel-distinctive).** Motion Twin's Thomas Vasseur times a small number of poses, adds intermediate frames, then renders small without smoothing pixel edges. Retiming can happen at the poses before exporting again. Sébastien Bernard describes particles, stops and speed changes working together to sell the heavier weapons.

**Transfer.** Keep the editable pose source until the weapon reaches design approval. Place the slash on exported blade positions. Reject a beautiful baked arc if a faster attack now connects halfway through it. A free camera may need a live strip instead.

### 4. Cuphead · side view, inked film animation

**SOURCED [Cup](https://www.gamedeveloper.com/art/animating-i-cuphead-i-the-verve-of-the-1930s-with-the-tech-of-now) [Cost](https://www.gamedeveloper.com/design/the-unique-development-constraints-of-i-cuphead-i-s-painstakingly-hand-drawn-art).** Studio MDHR's Chad Moldenhauer explains that the drawings run at 24 frames per second while gameplay and movement run at 60. A held drawing still travels across the picture. Adding an attack might cost more than thirty animation frames before implementation.

**Transfer.** Put the projectile's position on the gameplay clock and animate its contour separately. Block the new attack with a few poses before paying for the full sequence. Reject this separation where a deliberate stepped position is itself the rule, as in a grid puzzle.

### 5. Lethal League Blaze · side arena, graphic sports combat

**SOURCED [LL](https://www.gamedeveloper.com/design/developing-the-stylish-indie-hit-fighting-game-i-lethal-league-blaze-i-).** Team Reptile's Dion Koster describes a prototype where hit pause increased with ball speed. Extreme speeds produced waits lasting seconds. The team valued the suspense. Limited character animation made individual poses readable and the knockout gave the camera an opportunity to move closer.

**Transfer.** Make a held beat expose who owns the next reversal. Keep a visible ball and a readable striking pose. Reject the long hold where another threat continues to advance unseen or the player expects an immediate defensive input.

### 6. Diablo IV · overhead dark fantasy

**SOURCED [D4](https://news.blizzard.com/en-gb/article/23746639/diablo-iv-quarterly-updatedecember-2021).** Daniel Briggs contrasts Diablo III's repeated cylindrical Whirlwind damage with an animated pie-shaped area moving with the character in IV. Animation and target information also guide where a hit appears and how the victim is pushed. Daylight and torchlight influence the blade and dust.

**Transfer.** Overlay the active shape, weapon and response vector. If the three diverge, correct data flow before painting. Keep a full circular indication for attacks that actually strike the full disk. The article does not give the angle or a sampling rate for IV.

### 7. Quake · first person, hard-edged early 3D

**SOURCED [Muzzle](https://raw.githubusercontent.com/id-Software/Quake/master/WinQuake/cl_main.c) [Burst](https://github.com/id-Software/Quake/blob/master/WinQuake/cl_tent.c) [Rocket](https://github.com/id-Software/Quake/blob/master/QW/client/cl_ents.c).** id Software's client raises and advances the muzzle light from the entity, varies its radius and assigns a short expiry. QuakeWorld renews a moving rocket light beside its trail. WinQuake's rocket impact reads a position, emits particles, sets a longer decaying light and starts sound there.

**Transfer.** Test firing, flight and impact separately. Reject a light attached to the hand after the rocket leaves. The code's offsets assume its own models. A modern animated weapon needs the actual barrel transform and a near-wall test.

### 8. VALORANT · first person, competitive gunfire

**SOURCED [REG](https://playvalorant.com/en-gb/news/dev/the-state-of-hit-registration/) [VAL](https://playvalorant.com/en-us/news/game-updates/valorant-patch-notes-1-07/) [Skin](https://playvalorant.com/en-us/news/dev/the-craft-and-fantasy-of-valorant-weapon-skins/).** Kevin Lee describes delayed impact feedback left in the world while an enemy crouches into it. The patch attaches confirmed effects to the hit location on the moving character and adds an immediate predicted spark in world space. Smaller head effects help tracking. The skin team separately tests whether sound and visual force imply the wrong damage.

**Transfer.** Reproduce a late crouch and a retreat behind cover. Give prediction a less conclusive shape. Reject two identical success marks. In a local game with one authoritative clock, extra prediction may create ambiguity without providing speed.

### 9. Overwatch 2 · first person, hero cosmetics

**SOURCED [Mask](https://news.blizzard.com/en-gb/article/23875434/deconstructing-the-cyber-demon-genji-mythic-skin-with-the-overwatch-team) [OW](https://news.blizzard.com/en-us/article/23899162/creating-visual-effects-for-a-god-with-the-junker-queen-mythic-skin).** Chris Wilson describes starting with smoky energy at Genji's opening mask and extending the new theme to abilities after seeing the skin in play. The team restricted what opponents see. Greg Knowlton describes the same concern for Junker Queen and a painted bolt tied to a knife strike.

**Transfer.** Develop a cosmetic motif on a low-risk state before applying it to moving threats. Compare enemy identification from the projectile alone. Reject enemy-facing changes that require relearning a familiar attack. A local story reward can justify a larger transformation.

### 10. Forspoken · third person, bright geometric magic

**SOURCED [Magic](https://blog.playstation.com/2022/11/03/how-forspokens-combat-works-and-why-it-looks-so-magical/).** Ryota Nozoe rejected rocks simply appearing. Energy takes geometric form, becomes recognisable matter and returns to magic. Burst Shot pushes rock in four directions to convey its area. The first finished spell established the common transformation for later ones.

**Transfer.** Build the simplest action first. Keep the transition recognisable at low power and reserve complexity for later spells. Reject four strong spokes for a continuous disk if players find apparent safe gaps between them. Add the real edge independently.

### 11. Street Fighter 6 · side view, graphic fighting

**SOURCED [SF](https://blog.playstation.com/2023/08/30/a-k-i-slithers-into-street-fighter-6-on-september-27-full-gameplay-details-revealed/).** Capcom's Andy Wong describes A.K.I.'s projectile bubble, a possible early burst and a follow-up on an already poisoned opponent. Striking the attacker can end poison. The explosion can create an opening for another attack.

**Transfer.** Prototype application, active status, consumption and removal as four separate transitions. Reuse a bubble shape across them but change its direction and attachment. Reject a long decorative poison tail that outlives the state. A cosmetic stain must be unambiguously spent.

## Material and place

### 12. Company of Heroes · high tactical camera, battlefield smoke and flame

**SOURCED [Jet](https://simonschreibt.de/gat/company-of-heroes-flamethrower/) [Shade](https://simonschreibt.de/gat/company-of-heroes-shaded-smoke/).** In two external analyses Simon Trümpler identifies a continuous deforming flame body during rapid changes of direction. For smoke he corrects his first moving-gradient theory to modified normals, the directions used to shade a surface. The precise construction of the flame geometry remains uncertain.

**Transfer.** Draw one connected stream before scattering sparks over it. Rotate the camera against the sun to test smoke shading. Reject disconnected beads for continuous fuel. A sputtering source can deliberately break the connection.

### 13. Fallout 3 · ground-level view, distant destruction

**SOURCED [Cloud](https://simonschreibt.de/gat/fallout-4-the-mushroom-case/).** Trümpler describes textures moving along geometry, with the geometry fading into and out of a larger particle treatment. Early motion remains visible instead of hiding formation entirely behind an initial bright screen. The geometry supplies a route for the rolling material.

**Transfer.** Draw that route in profile and test it without debris. Fade boundaries where the support surface would be exposed. Reject a single profile if the player can fly through the cloud and see its hollow underside.

### 14. Fallout 4 · roaming camera, large-scale plume

**SOURCED [Cloud](https://simonschreibt.de/gat/fallout-4-the-mushroom-case/).** In the later game Trümpler identifies a cloud shape on a particle with a second repeating texture travelling across it. His texture substitution makes the flat support easier to see. The outline can retain the large structure while internal detail moves.

**Transfer.** Choose the silhouette clock separately from internal flow. Freeze both in turn to see whether the plume still rises and curls. Reject obvious sliding texture at close range. Place moving lobes in depth there.

### 15. Star Wars Jedi: Fallen Order · following camera, puddle splash

**SOURCED [Jedi](https://simonschreibt.de/gat/jedi-fallen-order-splishy-splashy/).** Trümpler expected a collection of splash textures. His inspection found substantial use of shaped mesh particles with conventional small drop particles. His account explicitly labels part of the small texture selection as an assumption.

**Transfer.** Build the displaced sheet first so its profile survives a side view, then release small drops around the rim. Reject a broad transparent square if it obscures the foot. A fixed overhead game may communicate the same event with a broken ring alone.

### 16. The Wind Waker · boat camera, graphic sea

**SOURCED [Sea](https://simonschreibt.de/gat/zelda-wind-waker-hyrule-travel-guide/).** The external analysis by Trümpler and Warby describes a subdivided surface centred under the boat. The subdivision permits actual geometric waves. With close inspection the finite working area can be detected in the distance.

**Transfer.** Keep detail near the boat but evaluate wave phase in world coordinates. Test a stationary buoy while the boat turns. Reject a boat-centred solution if separate players need equally detailed interaction on distant shores without separate regions.

### 17. Sea of Thieves · first person, painted ocean

**SOURCED [SEA](https://history.siggraph.org/wp-content/uploads/2022/09/2018-Talks-Ang_The-Technical-Art-of-Sea-of-Thieves.pdf#page=1).** Rare's technical paper describes foam from crests and from intersections near the camera. A previous image is fed back and progressively softened, then combined with painted textures. Calm seas retain intersection foam while rougher conditions change generation and dispersal.

**Transfer.** Stop the boat and see whether old disturbance disperses. Reject a permanently bright line everywhere terrain intersects water. For a tiny still pond, the interaction layer alone may suffice.

### 18. Remember Me · street-level third person, wet city

**SOURCED [RAIN](https://seblagarde.wordpress.com/2012/12/27/water-drop-2a-dynamic-rain-and-its-effects/) [WET](https://seblagarde.wordpress.com/2012/12/10/observe-rainy-world/).** Sébastien Lagarde separates the visible rain field from nearby splashes. An overhead map records surface heights with artist control over participating objects. Special roof or tree drips can reuse that information. Lighting changes visibility and accumulated water survives the last streaks.

**Transfer.** Establish which surfaces get wet before increasing streak count. Reject individual simulation for every distant splash when no viewer can connect it to a drop. Keep the causal pair for a solitary leak. A single top height cannot describe two accessible decks.

### 19. Ghost of Tsushima · following camera, directed wind

**SOURCED [G](https://blog.playstation.com/2021/01/12/how-stunning-visual-effects-bring-ghost-of-tsushima-to-life/).** Matt Vainio describes an early grass displacement that looked wrong on trees and cost too much. A coarse travelling gust worked across foliage with smaller motion layered over it. Local displacement remained useful around a horse. Navigation particles look ahead on rising ground but can coast over a descending slope.

**Transfer.** Compare cropped views of grass, branches and airborne matter before combining them. Reject forcing every particle to follow ground contours. A magical crawling path might need exactly that constraint.

### 20. Ghost of Yōtei · following camera, deep snow

**SOURCED [Tracks](https://blog.playstation.com/2025/10/23/ghost-of-yotei-tech-deep-dive/).** Sucker Punch increases local terrain detail and draws geometry and particle interaction into a buffer that records displacement. Walking, rolling and fighting alter the surface. Branches can release snow particles when disturbed. Sparkle uses stable screen-space noise.

**Transfer.** Preserve a broad rolling track and a narrow footprint in the same surface history. Check that a disturbed tree stops shedding once cleared. Reject an expensive terrain reshape where no visible silhouette changes. A shaded print may carry a distant step.

### 21. Batman: Arkham Origins · raised third person, snowy rooftops

**SOURCED [SN](https://colinbarrebrisebois.com/wp-content/uploads/2022/06/s4614-dx11-rendering-gameworks-batman-arkham-origins.pdf#page=7).** The WB Montréal slides treat snow deformation as relatively broad detail. Runtime height maps record disturbance and relief mapping gives apparent depth on consoles. The game can allocate maps according to surface size, visibility and the presence of actors.

**Transfer.** Separate the storage of the track from its display. Use a cheaper rendering method at distance. Reject freeing the only record when tracks are evidence in a pursuit. Return to an earlier rooftop and check what the story requires to survive.

### 22. Returnal · close third person, alien combat

**SOURCED [R](https://blog.playstation.com/2021/09/16/from-resogun-to-returnal-the-evolving-vfx-magic-that-brought-atropos-to-life/).** Housemarque tried bone chains for tentacles. Long chains cost too much and physical behaviour alone gave limited control over signals. A particle reads its parent's prior frame, producing lag. Tube rendering and designer-directed changes make posture convey attack state. The same relationships can produce lingering ribbons.

**Transfer.** Tie the leading point to the current attack and let following points lag. Reject lag on an exact collision boundary. Measure how many displayed frames a long chain takes to respond when the game runs slowly.

### 23. Saros · third person, interactive fog

**SOURCED [Fog](https://blog.playstation.com/2026/06/17/the-vfx-tech-behind-saros-from-ngp-to-graphite/).** Housemarque found Returnal's fog too smooth for fine detail. It reduced reliance on the previous frame for ambient fog and built a separate detailed pass that samples along viewing rays. Empty groups of cells are skipped. A smoky skull can use a cheaper separate field for impact holes that close over time.

**Transfer.** Separate fine artwork from coarse interaction. For a small game distort a detailed painted plume with a low-resolution disturbance mask. Reject costly fine simulation throughout a room just to show a hole near one projectile. Test a fast camera turn for old fog trails.

### 24. Skull & Bones · ship combat, changing light

**SOURCED [Smoke](https://realtimevfx.com/t/smoke-lighting-and-texture-re-usability-in-skull-bones/5339).** In a development account Mederic describes normal maps giving poor smoke lighting under changing sun and view angles. Four directional lighting images share one texture's channels. A second texture stores a heat-related key. Small colour strips map the data to surface colour and emitted light. This describes a development method, with no verification of the final release settings.

**Transfer.** Change the light direction and palette without rebaking motion. Reject extra channels where a fixed sun and distant smoke never reveal their benefit. Test front and rear lighting because the stored directions alone cannot represent every view.

### 25. Star Wars Battlefront II · ground combat, layered explosion

**SOURCED [SIM](https://simonschreibt.de/gat/battlefront-ii-layered-explosion/).** Trümpler reports matching smoke sheets with six lighting responses in two RGB images and a corresponding emissive element. He distinguishes looping material from sequences with their own buildup and disappearance. His proposed reason for duplicate geometry is speculative.

**Transfer.** Test fire alone, smoke alone and the aligned pair. A shared pivot and frame index let the cloud cover its own glowing interior. Reject a long loop for the initial release if a conspicuous ignition keeps repeating.

## Reward, comfort and the browser

### 26. Hearthstone · tabletop view, illustrated cards

**SOURCED [HS](https://news.blizzard.com/en-gb/article/23964694/inside-battle-net-meet-the-sound-team-behind-hearthstones-harmonic-design).** Blizzard's sound team builds around predictable drag and drop timing, cast and hit. It describes designing for the emotional event rather than reproducing every literal footstep. Clearing ice in a board corner uncovers a small audiovisual reward.

**Transfer.** Reserve the target impact for the rule change and put optional flourish at the edge. Reject long sequential playback when the next player's usable time is shrinking. A solitary untimed reveal can afford a much longer pause.

### 27. Teamfight Tactics · overhead board on desktop and phone

**SOURCED [TFT](https://teamfighttactics.leagueoflegends.com/en-gb/news/dev/bringing-the-festival-to-life/).** Riot describes arenas that must read at both scales without obstructing play. Concept and effects artists collaborated on flipbooks, sequences of pictures that make the holograms move. Reactive board elements celebrate with the player and clickable details give the setting a use.

**Transfer.** Test the smallest board first. Mask occupied squares, selected pieces and the next destination before choreographing the celebration. Reject small important symbols placed behind the player's dragging finger. Board dressing can be optional, a legal move cannot.

### 28. Disney Dreamlight Valley · following camera, domestic fantasy

**SOURCED [Rain](https://disneydreamlightvalley.com/news/update-oct-31) [Hearth](https://disneydreamlightvalley.com/news/update-dec-6).** Gameloft separated storm flashes from rainfall in a hotfix. The option affects the lightning asset and the bright change in clouds, allowing rain to continue. A separate update made many fireplaces manually lightable and identified exceptions. The notes describe visible behaviour, without a shader or emitter recipe.

**Transfer.** Route the source and every illuminated receiver through the same comfort setting. For a fireplace couple the flame, glow and sound to its actual state. Reject hiding only the lightning bolt if the cloud still changes abruptly. Do not assume every decorative appliance is interactive.

### 29. Minecraft · first person, block world

**SOURCED [Portal](https://www.minecraft.net/ja-jp/article/minecraft-java-edition-1-16-2).** Java 1.16.2 allows less distortion for both nausea and the Nether portal overlay. At lower values the nausea signal can become a green overlay. The change is specific about which effect receives the replacement.

**Transfer.** Preserve a readable state when removing camera-filling motion. Add a stable shape or explicit status alongside tint. Reject inferring identical controls for Bedrock on a phone. Test the actual platform before recommending settings.

### 30. SONAR · browser game, delivery before first use

**SOURCED [Sonar](https://web.dev/case-studies/subsonic).** Technical lead Sean Middleditch describes requests that discover additional resources as they load. Completion waits for dependencies, but the chain makes total progress difficult to estimate. This is a loading case. The passage gives no reliable camera description or particle benchmark.

**Transfer.** Trace an effect from level description to material, texture and sound. Check the first visible cast separately from file download. Reject a progress display promising readiness before dependent resources and shader variants are available. A tiny always-resident game can avoid that machinery.

### 31. PowerWash Simulator and its sequel · first person, everyday materials

**SOURCED [Dirt](https://news.xbox.com/en-us/2025/10/23/powerwash-simulator-2-how-futurlab-built-a-sparking-sequel/) [Clock](https://news.xbox.com/en-us/2023/11/16/the-cool-animations-back-to-the-future-special-pack-for-powerwash-simulator/).** FuturLab's Nick McCarthy describes layering difficult and easy dirt in the sequel and matching particles to the texture and colour being removed. The fragments tell the player whether dirt remains. Designers and artists choose the dirty-to-clean contrast together. In the original game's special pack Alannah Meek worked with the artist on functional clock parts that can move during cleaning. A separate animation rewards full completion on the Time Machine.

**Transfer.** Ask the surface which layer is exposed before spawning debris. Keep contact on a moving part in that part's coordinates. Reject a generic spray that implies progress on an already clean patch. In a puzzle about discovering hidden material, revealing its colour early might spoil the answer. Test the stable view described in [player evidence](studies-and-players-2.md).

## How to choose between cases

**OWN CONCLUSION.** Start with the closest decision and camera. A hovering heal in a crowded raid has more in common with the ally visibility problem in Overwatch than with another green effect in a cooking game. Choose one case for meaning, another for the production constraint, and record the conflict. For example, use the exact game area from Diablo, the visual economy of a painted board effect and the age-based playback of a held drawing. Test whether the footprint still agrees with the query when the art advances slowly. If the answer is no, separate those clocks before polishing the drawing.
