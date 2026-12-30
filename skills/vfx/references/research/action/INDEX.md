# Research base for a game VFX skill

English research notes, 29 December 2026. Read the chapter matching the task and the review chapter. The local environment skill owns the place and the underlying lighting. Animation owns the performed action. The proposed effects skill owns evidence of a change, the behaviour of released material and what the player can still read while it happens.

|Question|Report|
|---|---|
|What must win attention, and for how long?|[Principles and readability](principles-and-readability.md), including the complete guide review|
|What feeds, detaches, glows, cools or lingers?|[Fire, smoke, steam and explosion](fire-smoke-steam-explosion.md)|
|Which surfaces receive weather, and does the wind agree?|[Water, weather and nature](water-weather-nature.md)|
|What happened to whom and how should it feel?|[Impact, magic and interaction](impact-magic-and-interaction.md)|
|What data should be drawn, stored or simulated?|[Craft and technology](craft-and-technology.md)|
|What can go wrong for actual players?|[Player feedback](player-feedback.md)|
|How do I isolate the cause and show the repair?|[Review and measure](review-and-measure.md)|
|How did shipped teams solve similar problems?|[31 cases](case-studies.md)|
|Which numbers were actually reported?|[Timing and numbers](timing-and-numbers.md)|
|What did experiments and another group of players find?|[Studies and players 2](studies-and-players-2.md)|

**Evidence convention.** All instructions, judgements and interpretations are **OWN CONCLUSION**. Numerical trials are **START VALUE**. A linked key in the evidence column means **SOURCED** for A or B and **PLAYERS** for C. The register supplies author or group, game or topic, date when visible and relevant portion. Missing dates mean undated in the opened material, accessed 2026-12-29. A source supports the stated observation. The transfer to a different game remains an inference. **MEASURED** is limited to the synthetic grid in the review report. Historical studio numbers remain sourced.

## 35 rules in evidence order

Start with the risk of harm, then controlled comparisons, documented changes and measured constraints. Later rows rely more on transferring an example. This is an editorial order, without a numerical quality score.

|#|OWN CONCLUSION and a way to test it|Strongest evidence and limit|
|---|---|---|
|1|Remove decorative flashes first. Analyse all remaining sources together before viewing.|[VOID](https://forums.warframe.com/topic/1518177-bright-flashingflickering-light-during-void-fissures-epilepsy-emergency/) connects a player report to a staff decision. [FIX](https://forums.warframe.com/topic/1519695-update-435-amirs-shockwave/?comment=13594512&do=findComment) records removal. [X](https://docs.xbox.com/fr/build/game-principles/accessibility/xag-deep-dives/xag-118-photosensitivity) and [WC](https://www.w3.org/TR/WCAG22/) frame different tests.|
|2|Keep identity and direction readable when hues converge. Test team, footprint and state separately.|[Colour](https://opg.optica.org/josaa/abstract.cfm?uri=josaa-42-5-B365) surveys 241 affected gamers. [Search](https://www.sciencedirect.com/science/article/pii/S0003687021002751) measures clutter costs, a separate hazard when adding labels.|
|3|Compare absent, moderate and intense embellishment before polishing. Measure performance alongside enjoyment.|[Juice](https://www.sciencedirect.com/science/article/pii/S1875952118300879) compares four versions with 3,018 people in one action RPG.|
|4|Test target search under clutter with experienced players too.|[Search](https://www.sciencedirect.com/science/article/pii/S0003687021002751) found no compensating performance advantage in its 58-person comparison.|
|5|Try time effects alone and with shake. Keep the least disruptive combination that still reads.|[Shake](https://www.jstage.jst.go.jp/article/digrajprocsummer/2026/0/2026_11/_article/-char/en) found a short pairing advantage that disappeared at 0.4 s. Abstract only.|
|6|Offer a stable camera during continuous tools and verify mode transitions.|[Aim](https://steamcommunity.com/app/1290000/discussions/0/3191368254812352852) documents the reason. [Wash](https://www.reddit.com/r/PowerWashSimulator/comments/1ugirwx) includes both relief and preference for sensitivity controls.|
|7|Use colour to reinforce a second visible distinction. Ask which side owns a field with audio muted.|[WC](https://www.w3.org/TR/WCAG22/) §1.4.1 and [YV](https://www.reddit.com/r/VALORANT/comments/n6c5sx), about eight mixed VALORANT contributions, show why outline settings alone deserve scrutiny.|
|8|Emit the result from a resolved event. Keep a miss, a block and damage visibly different.|[REG](https://playvalorant.com/en-gb/news/dev/the-state-of-hit-registration/) and [VAL](https://playvalorant.com/en-us/news/game-updates/valorant-patch-notes-1-07/) distinguish predicted location from confirmed body impact.|
|9|Give a hazard a tell and a distinct end. Test the last moment a decision can work.|[POE](https://store.steampowered.com/news/posts/?appids=238960&enddate=1586469622&feed=steam_community_announcements) added a charge before detonation and changed mist and frequency together.|
|10|Check first use, repetition and sustained play on a weak device. Report slow intervals.|[AND](https://developer.android.com/games/optimize/framerate) contrasts very different slow tails at equal average rate. [T](https://developer.mozilla.org/en-US/docs/Web/API/EXT_disjoint_timer_query) describes optional timer support.|
|11|Budget pixel work as well as counts. Compare near and distant runs with the same births.|[OFF](https://developer.nvidia.com/gpugems/gpugems3/part-iv-image-effects/chapter-23-high-speed-screen-particles) reports a one-call workload dominated by particle pixels. [MD](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/WebGL_best_practices) covers browser resource constraints.|
|12|Drive an active effect from the actual moving query. Compare the weapon, swept area and target response on each tick.|[D4](https://news.blizzard.com/en-gb/article/23746639/diablo-iv-quarterly-updatedecember-2021) describes an animated pie-shaped area and animation-informed impact direction.|
|13|Tune every receiver against one observed wind category. Isolate tree, flag, grass, smoke and precipitation.|[B](https://www.weather.gov/media/pah/Skywarn/BEAUFORTSCALEHANDOUT.pdf#page=1) provides observable ordering. [G](https://blog.playstation.com/2021/01/12/how-stunning-visual-effects-bring-ghost-of-tsushima-to-life/) describes retuning a system that worked for grass alone.|
|14|Separate broad travelling gusts, material response and local disturbance. Check arrival and recovery independently.|[G](https://blog.playstation.com/2021/01/12/how-stunning-visual-effects-bring-ghost-of-tsushima-to-life/) uses coarse shared patterns and local displacement. [R](https://blog.playstation.com/2021/09/16/from-resogun-to-returnal-the-evolving-vfx-magic-that-brought-atropos-to-life/) uses a runtime field and impulses.|
|15|Spend exact collision on the drop someone can follow. Sample the rest plausibly on exposed receivers.|[RAIN](https://seblagarde.wordpress.com/2012/12/27/water-drop-2a-dynamic-rain-and-its-effects/) separates statistical splashes and special drips. Historical console costs stay local to that test.|
|16|Test costumes against a shared gameplay baseline. Preserve a recognisable source even off screen.|[UP](https://www.leagueoflegends.com/en-au/news/dev/dev-behind-the-scenes-of-vfx-updates/) requires matched indicator size. [OW](https://news.blizzard.com/en-us/article/23899162/creating-visual-effects-for-a-god-with-the-junker-queen-mythic-skin) describes identifying a hero by shots alone.|
|17|Find the smallest shape that carries that choice. Hide everything else and point to the safe side.|[Riot pp 6–9](https://web.archive.org/web/20201112035123/https://nexus.leagueoflegends.com/wp-content/uploads/2017/10/VFX_Styleguide_final_public_hidpjqwx7lqyx0pjj3ss.pdf#page=6) separates a shield perimeter from decorative circuitry and compares two opposite range errors.|
|18|Write what the viewer must decide first. Ask them to act before they describe the effect.|[D4](https://news.blizzard.com/en-gb/article/23746639/diablo-iv-quarterly-updatedecember-2021) ranks a lethal attack above a valuable drop. Another genre may put the drop first.|
|19|Rank by current consequence, then spend contrast and sound where needed. Repeat with overlapping kits.|[CL](https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/) discusses damage, control and cross-kit hierarchy. [VS](https://steamcommunity.com/app/1794680/discussions/0/4631482569784862180/) includes roughly seven reports and observations about late builds.|
|20|Keep quality, intensity, motion and ownership controls independent. Verify the resulting picture at zero.|[FF](https://na.finalfantasyxiv.com/lodestone/playguide/db/text_command/9241c2b27da/) documents actor groups. [WA](https://forums.warframe.com/topic/1484346-separate-visual-effects-intensity-for-gameplay-and-appearance/) is one cosmetic tradeoff. [MR](https://www.marvelrivals.com/20260722/41525_1308589.html) documents a local toggle.|
|21|Check alpha from import through filtering to composition. Test red against transparent green and white.|[AL](https://ciechanow.ski/alpha-compositing/) explains interpolation contamination. [COL](https://threejs.org/manual/pages/color-management.html) separates linear operations and output.|
|22|Treat a hold as a deliberate allocation of control. Graph it beside actual frame intervals.|[LL](https://www.gamedeveloper.com/design/developing-the-stylish-indie-hit-fighting-game-i-lethal-league-blaze-i-) allows extreme drama. [DK](https://www.lavanguardia.com/vida/20250710/10876902/donkey-kong-bananza-nintendo-switch-2-entrevista.amp.html) distinguishes intentional emphasis from performance loss.|
|23|Let weather outlive its source through wetness, tracks and foam. Walk away and return.|[WET](https://seblagarde.wordpress.com/2012/12/10/observe-rainy-world/) records different drying rates. [SN](https://colinbarrebrisebois.com/wp-content/uploads/2022/06/s4614-dx11-rendering-gameworks-batman-arkham-origins.pdf#page=7) allocates local displacement. [SEA](https://history.siggraph.org/wp-content/uploads/2022/09/2018-Talks-Ang_The-Technical-Art-of-Sea-of-Thieves.pdf#page=1) carries foam history.|
|24|Choose the data to keep editable at runtime. Rotate a light around the cheapest adequate bake.|[SIM](https://simonschreibt.de/gat/battlefront-ii-layered-explosion/) describes directional data from external analysis. [R](https://blog.playstation.com/2021/09/16/from-resogun-to-returnal-the-evolving-vfx-magic-that-brought-atropos-to-life/) documents live simulation for other needs.|
|25|Keep fire attached at the supply and release older matter. Turn a torch around sharply.|[C](https://inchemistry.acs.org/atomic-news/shining-light-on-candles.html) explains the wick supply. [G](https://blog.playstation.com/2021/01/12/how-stunning-visual-effects-bring-ghost-of-tsushima-to-life/) describes local wind, extinction and replacement smoke.|
|26|Distinguish visible condensate from invisible supply. Change openness, cooling and background in the test.|[U](https://www.usgs.gov/water-science-school/science/condensation-and-water-cycle?page=1) describes droplets and cooling. Cup dimensions remain proposed.|
|27|Show state changes, including cleanse, interruption and consumption. Test every exit route.|[SF](https://blog.playstation.com/2023/08/30/a-k-i-slithers-into-street-fighter-6-on-september-27-full-gameplay-details-revealed/) describes poison ending on attacker hit and a distinct follow-up on poisoned targets.|
|28|Give water large motion, fine normal motion and contact response separate jobs. Freeze each pass.|[W](https://developer.nvidia.com/gpugems/gpugems/part-i-natural-effects/chapter-1-effective-water-simulation-physical-models) separates scales. [SEA](https://history.siggraph.org/wp-content/uploads/2022/09/2018-Talks-Ang_The-Technical-Art-of-Sea-of-Thieves.pdf#page=1) distinguishes peaks from intersections. [PW](https://www.slynyrd.com/blog/2018/10/12/pixelblog-10-water-in-motion) gives a pixel alternative.|
|29|Choose a timing curve for each property. Compare peak speed, size and obstruction separately.|[Riot pp 32–36](https://web.archive.org/web/20201112035123/https://nexus.leagueoflegends.com/wp-content/uploads/2017/10/VFX_Styleguide_final_public_hidpjqwx7lqyx0pjj3ss.pdf#page=32) includes position curves and a lingering-opacity comparison. No universal frame counts.|
|30|Make the leading form legible in silhouette. Simplify interiors before increasing light.|[Riot pp 28–30](https://web.archive.org/web/20201112035123/https://nexus.leagueoflegends.com/wp-content/uploads/2017/10/VFX_Styleguide_final_public_hidpjqwx7lqyx0pjj3ss.pdf#page=28) contrasts fragmented and tapered forms. [PX](https://www.slynyrd.com/blog/2020/12/14/pixelblog-31-shmup-sprite-design) discusses outlined pixel shots.|
|31|Make rewards arrive somewhere meaningful. Put optional playfulness outside targeting and reading.|[HS](https://news.blizzard.com/en-gb/article/23964694/inside-battle-net-meet-the-sound-team-behind-hearthstones-harmonic-design) describes fixed beats and board secrets. [WP](https://forums.warframe.com/topic/1474133-popping-arcane-packs-at-loid-is-blindinghurts/) has two Warframe pack complaints.|
|32|Make weight survive removal of camera shake. Test sound, pose and displacement independently.|[GOW](https://blog.playstation.com/2022/10/04/game-developers-explain-what-makes-god-of-war-2018s-combat-tick) is a peer interpretation. [DA](https://www.reddit.com/r/DestinyTheGame/comments/evu2jf) reports two favourable experiences. [Sakuna](https://gamemakers.jp/article/2022_05_11_2382/) gives a local alternative.|
|33|Give trails a history and an expiry. Clear connections across discontinuities.|[R](https://blog.playstation.com/2021/09/16/from-resogun-to-returnal-the-evolving-vfx-magic-that-brought-atropos-to-life/) describes lagged nodes. The teleport reset is an engineering inference.|
|34|Measure the occupied part of the task, alongside whole-screen change and duration.|MEASURED [grid check](review-and-measure.md) finds identical total area with zero, partial or full target overlap.|
|35|Ask what became possible after a change. Keep a missing answer visible.|[PR](https://www.reddit.com/r/pathofexile/comments/fplwi3) includes about six mixed Delirium replies. [DC](https://www.reddit.com/r/diablo4/comments/14kjf7u) gives a floor-visibility result without matching patch confirmation.|

## Disagreements that change the choice

**OWN CONCLUSION.** Resolve conflicts by asking what fails when either choice is taken away.

- **One candle or a broad fire.** [Wick](https://arxiv.org/pdf/2112.07240#page=1) reports a steady solitary flame in the cited conditions. [Pool](https://www.cambridge.org/core/journals/flow/article/computational-examination-of-largescale-pool-fires-variations-in-crosswind-velocity-and-pool-shape/E9A7FF517322D98E9ECBB01169C8F710) relates recurring motion to diameter for pool fires. Select the physical regime before animating a pulse.
- **Cheap normals or directional smoke.** [Shade](https://simonschreibt.de/gat/company-of-heroes-shaded-smoke/) identifies a working surface approximation. [Smoke](https://realtimevfx.com/t/smoke-lighting-and-texture-re-usability-in-skull-bones/5339) reports poor results under changing light. Test at the actual extremes of sun and camera movement.
- **More emphasis or less.** [Juice](https://www.sciencedirect.com/science/article/pii/S1875952118300879) favours intermediate amounts in one game. [Touch](https://uwaterloo.ca/haptic-experience-lab/projects/juicy-haptic-design-vibrotactile-embellishments-can-improve) finds little separation between two vibration strengths. [Shake](https://www.jstage.jst.go.jp/article/digrajprocsummer/2026/0/2026_11/_article/-char/en) finds that the benefit of pairing changes with duration. Change one property after testing a combined treatment.
- **Keep moving or freeze.** [Sakuna](https://gamemakers.jp/article/2022_05_11_2382/) protects unrelated action in a wide view. [Lag](https://www.ssbwiki.com/Hitlag) documents fighter-specific stops and modifiers. An off-centre trap and the shared focus of a duel deserve separate clocks.
- **Solid peak or transparent peak.** Riot's importance scale rewards opacity while its closing example protects simultaneous reads. Use a solid leading edge where location matters and a short or transparent interior when tracking must continue. Measure the time the target disappears.
- **Long hold or slight pause.** Koster's ball builds suspense during a shared dramatic interval. Massoudi describes a slight pause. Wilds players disagree about repeated interruptions. Check whether the next choice advances for anyone else. Preserve input and shorten a local hold when it hides a continuing threat.
- **Paint, procedure or live simulation.** Blizzard's painted bolt and Housemarque's responsive air solve different problems. Use drawing for a signature contour, a field for changing direction and a baked response for lighting when shape can repeat. Render one shot from behind before committing.
- **A bright alternating projectile or steady visibility.** The pixel tutorial proposes alternating frames. Accessibility evidence takes priority. Use a stable double contour or motion within a stable value envelope and test the combined field. Avoid assuming small sprites stay small in aggregate.
- **Spectacle or suppression.** The same Goobies reviewer enjoys escalation and loses the character. Keep peripheral escalation, central legibility and optional cosmetic intensity. Test a basic map and one demanding navigation.
- **A measured frame or a perceived event.** An authority can be correct while delayed feedback tells a different story. Compare the input, query, rendered result and player's account before editing either gameplay or the effect.

## Supplied practitioner observations

**SOURCED B [practitioner-posts.md](../practitioner-posts.md), supplied observer's 29 December 2026 record, read in full.** This is the source consulted for the following entries. Original X posts and clips were not independently replayed. The file preserves attribution and links. Its own conclusions and popularity counts are excluded as proof.

|Place in notes|What the record supports|OWN CONCLUSION to try|
|---|---|---|
|Asher Zhu, 2020-07-25, smoke|Author reports four lighting directions plus approximations and temperature.|Compare memory against relighting on a moving torch.|
|Klemen Lozar, 2018-01-06, fire|Author reports distorted noise, vertical control and rounded masking on a simple surface.|Change the noise alone before rebuilding the mesh.|
|Studio Laaya, 2026-03-05|Picture only. Low open cone, logs and contrast steps visible to observer.|Inspect from above before inferring a complete retro shader.|
|Rafles, 2019-05-18|Author mentions drawing and shader work. Scale and last-frame dissolve are picture only.|Test fewer drawings with controlled breakup.|
|Jason Tom Lee, 2020-01-05|Picture only. Sheet compares curved travel, easing and shade.|Mark one lobe across frames and follow its turn.|
|Tuatara, 2026-10-29|Author reports a deformed rotating torus and world-space gradient for pouring.|Prove opening, interruption and last drop before trusting the loop.|
|Saralie Wagström, 2022-09-27|Author describes shared world coordinates, distance-dependent normals, repeated river motion and vertex transitions.|Check joins, distant tiling and common sparkle between water types.|
|Deepnight Games, 2021-05-12|Author reports additive particles and oscillating emission position.|Test a moving source in a limited palette.|
|Simon Trümpler, 2020-07-09|Partial thread in notes. Later article [SIM](https://simonschreibt.de/gat/battlefront-ii-layered-explosion/) read directly.|Separate reported texture data from inferred engine assembly.|
|hesher, 2026-10-25 and geodraws, 2024-06-15|Authors describe a simple distortion input and prolonged timing refinement respectively.|Low material complexity need not imply low editing effort. No production estimate follows.|
|Mohamed Ashraf, 2026-12-14|Picture only for pale arc, small warm contact, ground rings and muted surroundings. Author reports timed sound layers.|Check the contact without sound and the arc against a busy floor.|
|Chiro Visuals, 2026-09-07 and Meng To, 2026-12-19|Authors report preparing abilities at load to address stutter and using moving concept material before rebuilding effects.|Profile cold use and compare motion references. No licence or speed claim transfers.|

**PLAYERS [same file, Players](../practitioner-posts.md).** The WarOwl and Jay3 samples and their matching studio checks are in report six. Shincry welcomed hit stop before Monster Hunter Wilds, while Khayyaam Fury valued pace in a different fighting game. Two opinions across different contexts. The Bananza relay was replaced with the original Spanish interview. An unnamed-game nausea report cannot identify a game-specific intervention.

## Source register

A denotes studio or developer testimony about their own work, including official change notes. B denotes technical, scientific, artistic or standards evidence. C denotes individual player evidence. Use C for lived experience even if a studio disagrees. Use the studio record for what shipped. A first-party explanation of intention cannot settle perception. Section readings cover the indicated material, without assuming linked videos, external assets, other pages of discussion or all patch entries were read. No search result snippets serve as sources.

|Link|Rank|Author, date or version and location|Extent read|
|---|---|---|---|
|[Guide](https://web.archive.org/web/20201112035123/https://nexus.leagueoflegends.com/wp-content/uploads/2017/10/VFX_Styleguide_final_public_hidpjqwx7lqyx0pjj3ss.pdf)|A|Riot Games League VFX discipline, 2017 per supplied archive provenance, pp 1–37|All text and pictures, static|
|[X notes](../practitioner-posts.md)|B|Supplied observer, 2026-12-29, names above|Entire local digest, partial clip observations|
|[CL](https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/)|A|Riot, bananaband1t, 2021-03-12, Clarity in League, goals, abilities and Leona|Relevant passages|
|[UP](https://www.leagueoflegends.com/en-au/news/dev/dev-behind-the-scenes-of-vfx-updates/)|A|Riot, Sirhaian and Riru, 2022-04-25, VFX Updates, skin guidelines and steps 1–7|Relevant passages|
|[REG](https://playvalorant.com/en-gb/news/dev/the-state-of-hit-registration/)|A|Riot, Kevin Lee, 2020-08-06, VALORANT, both case studies and tradeoffs|Relevant passages|
|[TFT](https://teamfighttactics.leagueoflegends.com/en-gb/news/dev/bringing-the-festival-to-life/)|A|Riot, Audrey Miano with Isaac, 2021-01-08, Festival, concept and VFX sections|Relevant passages|
|[D4](https://news.blizzard.com/en-gb/article/23746639/diablo-iv-quarterly-updatedecember-2021)|A|Blizzard, Daniel Briggs, Dec 2021, Diablo IV, VFX philosophy, animated targets and intensity|Relevant passages|
|[G](https://blog.playstation.com/2021/01/12/how-stunning-visual-effects-bring-ghost-of-tsushima-to-life/)|A|Sucker Punch, Matt Vainio, 2021-01-12, Ghost of Tsushima, Wind, animals, Leaves and Duels, biome placement|Relevant passages|
|[R](https://blog.playstation.com/2021/09/16/from-resogun-to-returnal-the-evolving-vfx-magic-that-brought-atropos-to-life/)|A|Housemarque, Risto Jankkila and Sharman Jagadeesan, 2021-09-16, Returnal, nodes, fluids and voxeliser|Relevant passages|
|[ED](https://www.riotgames.com/en/artedu/visual-effects)|A|Riot Art Education, undated, episode 7 companion text only, opening paragraphs|Companion only, no video|
|[RAIN](https://seblagarde.wordpress.com/2012/12/27/water-drop-2a-dynamic-rain-and-its-effects/)|A|Sébastien Lagarde, Dontnod, 2012-12-27, Water drop 2a, splashes, drops, edges and intensity|Relevant passages|
|[SEA](https://history.siggraph.org/wp-content/uploads/2022/09/2018-Talks-Ang_The-Technical-Art-of-Sea-of-Thieves.pdf#page=1)|A|Ang, Catling, Cifariello Ciardi and Kozin, Rare, SIGGRAPH 2018 talk paper, water paragraphs|Talk paper, water sections|
|[PLAN](https://store.steampowered.com/news/posts/?appids=238960&enddate=1585522761&feed=steam_community_announcements)|A|Grinding Gear Games, Mar 2020, Delirium, Improving Delirium Monster Visuals and fog|Relevant passages|
|[POE](https://store.steampowered.com/news/posts/?appids=238960&enddate=1586469622&feed=steam_community_announcements)|A|Grinding Gear Games, Mar 2020, Path of Exile 3.10.1 deployment, Delirium changes|Relevant passages|
|[LAST](https://blog.playstation.com/?p=331610)|A|Naughty Dog, Matthew Gallant, 2020-06-09, The Last of Us II, Motion Sickness|Relevant passages|
|[OW](https://news.blizzard.com/en-us/article/23899162/creating-visual-effects-for-a-god-with-the-junker-queen-mythic-skin)|A|Blizzard, Greg Knowlton, Overwatch 2 Season 2, date absent, lightning and competitive identity|Relevant passages|
|[DEST](https://www.bungie.net/7/en/News/article/48657)|A|Bungie 2.7.1, Hard Light attribution withdrawn|No readable text on recheck|
|[VAL](https://playvalorant.com/en-us/news/game-updates/valorant-patch-notes-1-07/)|A|Riot, Jeff Landa, 2020-09-01, VALORANT 1.07, Hit Impact VFX Update|Relevant passages|
|[SN](https://colinbarrebrisebois.com/wp-content/uploads/2022/06/s4614-dx11-rendering-gameworks-batman-arkham-origins.pdf#page=7)|A|Barré-Brisebois, WB Games Montréal, 2014 Batman rendering slides, Deformable Snow Surfaces, Our Approach 1–2|Slide text, selected sections|
|[LL](https://www.gamedeveloper.com/design/developing-the-stylish-indie-hit-fighting-game-i-lethal-league-blaze-i-)|A|Dion Koster, Team Reptile via Game Developer, 2018-12-21, hitpause and Total Drama Camera|Relevant passages|
|[HS](https://news.blizzard.com/en-gb/article/23964694/inside-battle-net-meet-the-sound-team-behind-hearthstones-harmonic-design)|A|Blizzard, Farr and Brock, Hearthstone sound interview, undated extract, pacing, subjective sound and board corners|Relevant passages|
|[SF](https://blog.playstation.com/2023/08/30/a-k-i-slithers-into-street-fighter-6-on-september-27-full-gameplay-details-revealed/)|A|Andy Wong, Capcom, 2023-08-30, Street Fighter 6, A.K.I. poison and Toxic Blossom|Relevant passages|
|[FIX](https://forums.warframe.com/topic/1519695-update-435-amirs-shockwave/?comment=13594512&do=findComment)|A|Digital Extremes, Aug 2026, Warframe PC 43.5, Void Fissure removal and LittleLeoniePrime reply|Relevant note and reply|
|[FF](https://na.finalfantasyxiv.com/lodestone/playguide/db/text_command/9241c2b27da/)|A|Square Enix, Final Fantasy XIV Eorzea Database, battleeffect command, undated|Relevant passages|
|[CS](https://store.steampowered.com/news/posts/?enddate=1776810705&feed=steam_community_announcements)|A|Valve, Steam announcements, 2026-04-21, Counter-Strike 2 Update, recoil bullet|Relevant passages|
|[DK](https://www.lavanguardia.com/vida/20250710/10876902/donkey-kong-bananza-nintendo-switch-2-entrevista.amp.html)|A|Nintendo director Kazuya Takahashi, La Vanguardia, 2025-07-10, performance answer in Spanish|Spanish interview passage|
|[MR](https://www.marvelrivals.com/20260722/41525_1308589.html)|A|Marvel Rivals team, 2026-07-23, Team-Up VFX Toggle|Relevant passages|
|[ARCH](https://news.blizzard.com/en-gb/article/24092663/diablo-iv-patch-notes-1-0-1-2)|A|Blizzard, Diablo IV 1.0–1.2, archive search for Blighted Corpse only|Negative search only|
|[N](https://www.nist.gov/el/fire-research-division-73300/firegov-fire-service/fire-dynamics)|B|NIST, Fire Dynamics, updated 2025-09-09, heat transfer and structure curve|Relevant sections|
|[C](https://inchemistry.acs.org/atomic-news/shining-light-on-candles.html)|B|Max Levy, ACS inChemistry, 2020-12-22, wick and convection sections|Relevant sections|
|[U](https://www.usgs.gov/water-science-school/science/condensation-and-water-cycle?page=1)|B|USGS Water Science School, 2019-06-08, Condensation, examples and clouds|Relevant sections|
|[B](https://www.weather.gov/media/pah/Skywarn/BEAUFORTSCALEHANDOUT.pdf#page=1)|B|NWS Paducah, undated, Beaufort handout p1, land rows 0–7|Land table|
|[I](https://danielilett.com/2020-03-11-tut3-11-fire-frames/)|B|Daniel Ilett, 2020-03-11, Fire Frames, fragment shader and ramps|Relevant sections|
|[S](https://80.lv/articles/creating-stylized-combat-vfx-in-the-zelda-style)|B|Soenke Seidel, 80 Level, 2021-01-21, personal Unity study, projectiles through smoke|Relevant sections|
|[Z](https://80.lv/articles/creating-a-vfx-explosion-in-ue4)|B|Gasper Znoj, 80 Level, 2021-04-07, personal UE4 study, mesh, shader and challenges|Relevant sections|
|[WET](https://seblagarde.wordpress.com/2012/12/10/observe-rainy-world/)|B|Sébastien Lagarde, 2012-12-10, Water drop 1, puddles, ripples and lighting|Relevant sections|
|[GOW](https://blog.playstation.com/2022/10/04/game-developers-explain-what-makes-god-of-war-2018s-combat-tick)|B|Christian Wohlwend, Naughty Dog via PlayStation, 2022-10-04, God of War commentary, weight passage|Relevant sections|
|[VUL](https://developer.nvidia.com/gpugems/gpugems/part-i-natural-effects/chapter-6-fire-vulcan-demo)|B|Hubert Nguyen, NVIDIA, GPU Gems ch 6, Vulcan, animation, blending and performance, undated web edition|Implementation passages|
|[OFF](https://developer.nvidia.com/gpugems/gpugems3/part-iv-image-effects/chapter-23-high-speed-screen-particles)|B|Iain Cantlay, NVIDIA, GPU Gems 3 ch 23, off-screen rendering, edges and table 23-1, undated web edition|Method and results table|
|[L](https://www.weather.gov/safety/lightning-science-return-stroke)|B|NOAA NWS, undated, Understanding Lightning, Return Stroke opening|Relevant sections|
|[TH](https://www.weather.gov/safety/lightning-science-thunder)|B|NOAA NWS, undated, Understanding Lightning, Thunder paragraphs 2–4|Relevant sections|
|[W](https://developer.nvidia.com/gpugems/gpugems/part-i-natural-effects/chapter-1-effective-water-simulation-physical-models)|B|Mark Finch, GPU Gems ch 1, undated NVIDIA web edition, two simulations and Gerstner Waves|Relevant sections|
|[EK](https://www.gamedeveloper.com/programming/the-role-of-animations-in-hit-effects)|B|Peyman Massoudi, Game Developer, 2016-03-25, Epic of Kings, hit animations and pauses|Relevant sections|
|[GPU](https://threejs.org/manual/pages/webgpurenderer)|B|three.js authors, WebGPURenderer manual, introduction and migration limitations|Relevant sections|
|[COL](https://threejs.org/manual/pages/color-management.html)|B|three.js authors, Color Management, input, working and output spaces|Relevant sections|
|[WEB](https://threejs.org/docs/pages/WebGLRenderer)|B|three.js authors, WebGLRenderer, output and info counters|Relevant sections|
|[Q](https://github.com/Alchemist0823/three.quarks)|B|Forrest Sun and contributors, three.quarks repository, README usage and licence|README and licence link|
|[MIT](https://raw.githubusercontent.com/mrdoob/three.js/dev/LICENSE)|B|three.js authors, dev branch licence, copyright 2010–2026, notice clause|Licence text|
|[QM](https://raw.githubusercontent.com/Alchemist0823/three.quarks/master/LICENSE)|B|Forrest Sun, three.quarks master licence, copyright 2019, notice clause|Licence text|
|[MD](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/WebGL_best_practices)|B|MDN contributors, 2026-10-31, WebGL best practices, memory, readback and back buffer|Relevant sections|
|[NI](https://dev.epicgames.com/documentation/unreal-engine/scalability-and-best-practices-for-niagara?lang=en-US)|B|Epic Games, UE 5.9 Niagara scalability, pooling paragraph|Relevant sections|
|[AL](https://ciechanow.ski/alpha-compositing/)|B|Bartosz Ciechanowski, 2019-07-24, Alpha Compositing, premultiplication, filtering and source-over|Relevant sections|
|[AND](https://developer.android.com/games/optimize/framerate)|B|Android Developers, Frame Rate, stability scenarios 1 and 3|Relevant sections|
|[INST](https://threejs.org/docs/pages/InstancedMesh)|B|three.js authors, InstancedMesh, opening|Relevant sections|
|[PT](https://threejs.org/docs/pages/PointsMaterial.html)|B|three.js authors, PointsMaterial, size|Relevant sections|
|[SH](https://threejs.org/docs/pages/ShaderMaterial.html)|B|three.js authors, ShaderMaterial, opening limitation|Relevant sections|
|[BL](https://threejs.org/docs/pages/UnrealBloomPass.html)|B|three.js authors, UnrealBloomPass, setup and threshold|Relevant sections|
|[DEC](https://threejs.org/docs/pages/DecalGeometry.html)|B|three.js authors, DecalGeometry, constructor and corner warning|Relevant sections|
|[X](https://docs.xbox.com/fr/build/game-principles/accessibility/xag-deep-dives/xag-118-photosensitivity)|B|Microsoft, 2026-12-07, Xbox 118, French edition, luminance, red and spatial patterns|Relevant sections|
|[XM](https://docs.xbox.com/build/game-principles/accessibility/xag-deep-dives/xag-117-visual-distractions-motion)|B|Microsoft, 2026-12-07, Xbox 117, motion and field of view|Relevant sections|
|[WC](https://www.w3.org/TR/WCAG22/)|B|W3C, WCAG 2.2 Recommendation, 2024-12-12, 1.4.1, 2.3.1–3, general flash and red flash thresholds glossary|Recommendation and glossary excerpts|
|[XC](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103)|B|Microsoft, Xbox 103, colour reliance paragraph, undated extract|Relevant sections|
|[CH](https://publikationen.bibliothek.kit.edu/1000183457/162983697#page=2)|B|Chen, Burtscher and Gerling, MuC 2024, Gaming Sickness, §§2–3 and limitations|Methods, findings and limits|
|[SC](https://www.scope.org.uk/campaigns/research-policy/accessibility-in-gaming)|B|Scope UK and Censuswide, Dec 2020 survey, methodology and accessibility features table|Method and graph 4a|
|[SIM](https://simonschreibt.de/gat/battlefront-ii-layered-explosion/)|B|Simon Trümpler, 2023-04-25, Battlefront II Layered Explosion, atlas and lighting analysis|Article text, outside analysis|
|[T](https://developer.mozilla.org/en-US/docs/Web/API/EXT_disjoint_timer_query)|B|MDN contributors, 2026-10-30, timer query extension, availability and disjoint status|Relevant sections|
|[PX](https://www.slynyrd.com/blog/2020/12/14/pixelblog-31-shmup-sprite-design)|B|SLYNYRD, Pixelblog 31, 2020-12-14 URL, Projectiles and Explosions|Relevant sections|
|[PW](https://www.slynyrd.com/blog/2018/10/12/pixelblog-10-water-in-motion)|B|SLYNYRD, Pixelblog 10, 2018-10-12 URL, waterfall and sparkle loop|Relevant sections|
|[PR](https://www.reddit.com/r/pathofexile/comments/fplwi3)|C|Path of Exile Reddit, fplwi3, Delirium red, OP and mixed replies|Selected posts|
|[DR](https://www.reddit.com/r/DeepRockGalactic/comments/1uufjjx)|C|Deep Rock Galactic Reddit, Citysurvivor, 1uufjjx, opening report|OP and suggestion|
|[DB](https://www.reddit.com/r/DestinyTheGame/comments/dxz5vg)|C|DestinyTheGame Reddit, dxz5vg, sickness OP and mixed replies|Selected posts|
|[DA](https://www.reddit.com/r/DestinyTheGame/comments/evu2jf)|C|DestinyTheGame Reddit, evu2jf, Crucible OP and reply|OP and reply|
|[WT](https://forums.warframe.com/topic/1538239-reduce-teammate-visual-effects-does-not-reduce-visual-effects-enough/)|C|Warframe forum, Dec 15, Reduce Teammate, opening post|Selected posts|
|[VS](https://steamcommunity.com/app/1794680/discussions/0/4631482569784862180/)|C|Vampire Survivors Steam, Nov 2024, visibility thread, opening and replies|Selected posts|
|[VN](https://steamcommunity.com/app/1794680/discussions/0/4756452199564007441/)|C|Vampire Survivors Steam, Sep 2024–Nov 2025, attack effects, numbers discussion|Selected posts|
|[VG](https://steamcommunity.com/app/1794680/discussions/0/3418810183138137783/)|C|Vampire Survivors Steam, Jun 2022, Gruestien posts|Selected posts|
|[WA](https://forums.warframe.com/topic/1484346-separate-visual-effects-intensity-for-gameplay-and-appearance/)|C|Warframe forum, 2025-12-21, Appearance proposal, opening comparison|Selected posts|
|[WF](https://forums.warframe.com/topic/1540219-accessibility-option-add-a-show-full-ally-ability-effects-toggle/)|C|Warframe forum, full ally toggle, opening and replies|Selected posts|
|[DC](https://www.reddit.com/r/diablo4/comments/14kjf7u)|C|Diablo IV Reddit, 2023-06-27, 1.0.3 discussion, edit and dungeon replies|Selected comments and edit|
|[YR](https://www.reddit.com/r/VALORANT/comments/hvd7yf)|C|VALORANT Reddit, hvd7yf, Reyna, OP and replies|Selected posts|
|[YV](https://www.reddit.com/r/VALORANT/comments/n6c5sx)|C|VALORANT Reddit, n6c5sx, Viper, opening and colour vision replies|Selected posts|
|[PB](https://www.reddit.com/r/pathofexile/comments/fiywxo)|C|Path of Exile Reddit, Delirium mod text, opening complaint|Opening claim only|
|[WB](https://forums.warframe.com/topic/127140-effects-blindness-cant-see-the-game-through-the-visual-effects/)|C|Warframe forum, 2013-11-02, Effects Blindness, OP and bloom replies|Selected posts|
|[WP](https://forums.warframe.com/topic/1474133-popping-arcane-packs-at-loid-is-blindinghurts/)|C|Warframe forum, Oct 2025, Loid pack thread and relic reply|Selected posts|
|[MH](https://www.reddit.com/r/MonsterHunterWilds/comments/1viwc1c)|C|MonsterHunterWilds Reddit, hammer impact question and replies|Selected posts|
|[MS](https://steamcommunity.com/app/2246340/discussions/0/596268332586453585/)|C|Monster Hunter Wilds Steam, March 3, hitstop thread, opening and replies|Selected posts|
|[VOID](https://forums.warframe.com/topic/1518177-bright-flashingflickering-light-during-void-fissures-epilepsy-emergency/)|C|Warframe forum, July–Aug 2026, Void fissures, OP, replies and staff post by [DE]Violet on Aug 5|OP, replies and staff response|
|[GO](https://steamcommunity.com/id/challengeroyalyt/recommended/4536190/)|C|MaDaBronze, Goobies 2 Demo Steam review, May 8, clutter and growth|Review text|
|[FE](https://steamcommunity.com/id/andri_fahlevi/recommended/4009730/)|C|xzero, Feed the Reactor Steam review, Jan 14, late game|Review text|

### Second collection

77 additional documents, counted by distinct page or code file. Multiple pages can concern one game. A thread counts once. Accessed 29 December 2026. Dates omitted where unavailable in the material used. For anonymous or pseudonymous reports the linked opening and replies identify the speakers. The companion reports give approximate counts. Technical readings use the indicated section only. No video viewing is claimed.

|Link|Rank|Author, date or version and location|Extent read|
|---|---|---|
|[Smash](https://news.denfaminicogamer.jp/projectbook/181221)|A|Masahiro Sakurai, Denfaminicogamer, 2018-12-21, hit stop and sound interview in Japanese|Indicated text or table|
|[Bounce](https://playvalorant.com/en-us/news/game-updates/valorant-patch-notes-10-06/)|A|Ashley Tsao, Riot, 2025-04-01, patch 10.06 KAY/O|Indicated text or table|
|[Sakuna](https://gamemakers.jp/article/2022_05_11_2382/)|A|Naru, Edelweiss via GameMakers Japan, 2022-05-11, §3 hit stop|Indicated text or table|
|[Weapon](https://www.gamedeveloper.com/design/designing-each-of-the-50-weapons-in-i-dead-cells-i-to-feel-distinctive)|A|Sébastien Bernard, Motion Twin via Game Developer 2017-07-07, fighting references|Indicated text or table|
|[Bake](https://www.gamedeveloper.com/production/art-design-deep-dive-using-a-3d-pipeline-for-2d-animation-in-i-dead-cells-i-)|A|Thomas Vasseur, Motion Twin, 2018-01-25, key poses, export and retiming|Indicated text or table|
|[Skin](https://playvalorant.com/en-us/news/dev/the-craft-and-fantasy-of-valorant-weapon-skins/)|A|Khanolkar and Marino, Riot 2020-05-18, first-person limits and animation|Indicated text or table|
|[Magic](https://blog.playstation.com/2022/11/03/how-forspokens-combat-works-and-why-it-looks-so-magical/)|A|Ryota Nozoe, Luminous Productions 2022-11-03, common rule and Burst Shot|Indicated text or table|
|[Tracks](https://blog.playstation.com/2025/10/23/ghost-of-yotei-tech-deep-dive/)|A|Sucker Punch 2025-10-23, snow and streaming|Indicated text or table|
|[Fog](https://blog.playstation.com/2026/06/17/the-vfx-tech-behind-saros-from-ngp-to-graphite/)|A|Housemarque, Jagadeesan and Toivanen 2026-06-17, fog history and movement|Indicated text or table|
|[Mask](https://news.blizzard.com/en-gb/article/23875434/deconstructing-the-cyber-demon-genji-mythic-skin-with-the-overwatch-team)|A|Chris Wilson, Blizzard, Cyber Demon Genji, mask and audience|Indicated text or table|
|[Rain](https://disneydreamlightvalley.com/news/update-oct-31)|A|Gameloft, October 31 2022 hotfix, storm flash toggle|Indicated text or table|
|[Hearth](https://disneydreamlightvalley.com/news/update-dec-6)|A|Gameloft, Missions in Uncharted Space, Dec 6 update 2022, fireplace exceptions|Indicated text or table|
|[Portal](https://www.minecraft.net/ja-jp/article/minecraft-java-edition-1-16-2)|A|Mojang, Java 1.16.2, distortion settings|Indicated text or table|
|[Hobbit](https://web.dev/case-studies/hobbit)|A|Daniel Isaksson, web.dev, mobile WebGL, low resolution textures|Indicated text or table|
|[Sonar](https://web.dev/case-studies/subsonic)|A|Sean Middleditch, web.dev, SONAR chained resource loader|Indicated text or table|
|[Muzzle](https://raw.githubusercontent.com/id-Software/Quake/master/WinQuake/cl_main.c)|A|id Software, Quake WinQuake cl_main.c, EF_MUZZLEFLASH branch|Relevant source code|
|[Burst](https://github.com/id-Software/Quake/blob/master/WinQuake/cl_tent.c)|A|id Software, Quake WinQuake cl_tent.c, beam expiry and TE_EXPLOSION|Relevant source code|
|[Rocket](https://github.com/id-Software/Quake/blob/master/QW/client/cl_ents.c)|A|id Software, QuakeWorld cl_ents.c, EF_ROCKET branch|Relevant source code|
|[Aim](https://steamcommunity.com/app/1290000/discussions/0/3191368254812352852)|A|FuturLab, WashWashWash, FAQ started March 2022, motion sickness section on update 0.9|Indicated text or table|
|[Dirt](https://news.xbox.com/en-us/2025/10/23/powerwash-simulator-2-how-futurlab-built-a-sparking-sequel/)|A|Nick McCarthy, FuturLab via Xbox Wire 2025-10-23, PowerWash Simulator 2 dirt layers|Indicated text or table|
|[Clock](https://news.xbox.com/en-us/2023/11/16/the-cool-animations-back-to-the-future-special-pack-for-powerwash-simulator/)|A|Alannah Meek via Jess Green, FuturLab 2023-11-16, moving parts and completion animation|Indicated text or table|
|[Smoke](https://realtimevfx.com/t/smoke-lighting-and-texture-re-usability-in-skull-bones/5339)|B|Mederic, Ubisoft Skull & Bones development, 2018-08-08, masks and four directions, original forum post|Indicated text or table|
|[Cloud](https://simonschreibt.de/gat/fallout-4-the-mushroom-case/)|B|Simon Trümpler, 2015-12-23, Fallout 3 and 4 UV animation comparison|Indicated text or table|
|[Sea](https://simonschreibt.de/gat/zelda-wind-waker-hyrule-travel-guide/)|B|Simon Trümpler and Warby, 2014-11-26, Wind Waker water plane|Indicated text or table|
|[Jet](https://simonschreibt.de/gat/company-of-heroes-flamethrower/)|B|Simon Trümpler, 2013-08-20, Company of Heroes stream analysis|Indicated text or table|
|[Shade](https://simonschreibt.de/gat/company-of-heroes-shaded-smoke/)|B|Simon Trümpler, 2013-08-09, Shaded Smoke correction|Indicated text or table|
|[Jedi](https://simonschreibt.de/gat/jedi-fallen-order-splishy-splashy/)|B|Simon Trümpler, 2023-05-22, Fallen Order splash breakdown|Indicated text or table|
|[Draw](https://cgworld.jp/feature/201805-yoshida.html)|B|Tōru Yoshida, CGWORLD, May 2018, exposure sheet, missile and flame demonstration report in Japanese|Indicated text or table|
|[Energy](https://www.awn.com/animationworld/animated-scene-elemental-magic-classical-art-hand-drawn-effects-animation)|B|Joseph Gilland, AWN, 2006-07-19, Elemental Magic excerpt on underlying energy and collision|Indicated text or table|
|[Jab](https://ultimateframedata.com/mario)|B|Ultimate Frame Data, Mario, Jab 1 row, community data|Indicated text or table|
|[Lag](https://www.ssbwiki.com/Hitlag)|B|SmashWiki, Hitlag, formula and modifiers, community reconstruction|Indicated text or table|
|[Drop](https://ntrs.nasa.gov/api/citations/20180002207/downloads/20180002207.pdf#page=15)|B|Gatlin and Petersen, NASA TM 2018-219882, §1.2|Relevant paper or manual pages|
|[Pool](https://www.cambridge.org/core/journals/flow/article/computational-examination-of-largescale-pool-fires-variations-in-crosswind-velocity-and-pool-shape/E9A7FF517322D98E9ECBB01169C8F710)|B|Scott and Domino, Flow 2022, pool fires introduction citing Cetegen and Ahmed 1993|Indicated text or table|
|[Snow](https://acp.copernicus.org/articles/25/16729/2025/acp-25-16729-2025.html)|B|Donovan et al., Atmospheric Chemistry and Physics 25, 2025, snowflake study, measured parameter quartiles|Indicated text or table|
|[Crown](https://public.websites.umich.edu/~rddeegan/PDF/CrownSplash.pdf#page=3)|B|Zhang et al., Physics of Fluids 2010, table I and fig 3|Relevant paper or manual pages|
|[Wick](https://arxiv.org/pdf/2112.07240#page=1)|B|Araya, Ito and Kitahata, 2022 preprint, introductory account of earlier candle work|Relevant paper or manual pages|
|[Search](https://www.sciencedirect.com/science/article/pii/S0003687021002751)|B|Applied Ergonomics 99, 2022, 103628, abstract and introductory text|Indicated text or table|
|[React](https://www.frontiersin.org/journals/human-neuroscience/articles/10.3389/fnhum.2015.00131/full)|B|Woods et al., Frontiers 2015, experiment 1 and abstract|Indicated text or table|
|[Juice](https://www.sciencedirect.com/science/article/pii/S1875952118300879)|B|Entertainment Computing 34, 2020, 100359, results summary, discussion and limitations|Indicated text or table|
|[Touch](https://uwaterloo.ca/haptic-experience-lab/projects/juicy-haptic-design-vibrotactile-embellishments-can-improve)|B|Waterloo Haptic Experience Lab, Juicy Haptic Design, Breakout study summary|Indicated text or table|
|[Shake](https://www.jstage.jst.go.jp/article/digrajprocsummer/2026/0/2026_11/_article/-char/en)|B|Sugiyama and Inoue, DiGRA Japan 2026, abstract only|Abstract only|
|[Colour](https://opg.optica.org/josaa/abstract.cfm?uri=josaa-42-5-B365)|B|Mazur, Hovis and Ramaswamy, JOSA A 2025, abstract only|Abstract only|
|[Impact](https://www.researchgate.net/publication/362693866_What_Features_Influence_Impact_Feel_A_Study_of_Impact_Feedback_in_Action_Games)|B|Lin et al., What Features Influence Impact Feel, preprint abstract only|Abstract only|
|[Flash](https://onlinelibrary.wiley.com/doi/10.1684/j.1950-6945.2002.tb00481.x)|B|Kasteleijn-Nolst Trenité et al., 2002, European study, abstract only|Abstract only|
|[Sick](https://journals.sagepub.com/doi/10.1518/001872008X250755)|B|Stoffregen et al., Human Factors 2008, abstract only|Abstract only|
|[Cup](https://www.gamedeveloper.com/art/animating-i-cuphead-i-the-verve-of-the-1930s-with-the-tech-of-now)|B|Chad Moldenhauer via Game Developer 2016-04-12, quoted interview on clocks|Indicated text or table|
|[Cost](https://www.gamedeveloper.com/design/the-unique-development-constraints-of-i-cuphead-i-s-painstakingly-hand-drawn-art)|B|Chad Moldenhauer via Game Developer 2017-06-29, quoted attack cost|Indicated text or table|
|[Korea](https://www.inven.co.kr/webzine/news/?news=121235&site=mobilegame)|B|Moon Sung-jun, Zepetto via Inven KGC 2014 Korean report, local victim vibration|Indicated text or table|
|[Switch](https://cgworld.jp/feature/201912-cedec-smashbros.html)|B|CGWORLD CEDEC 2019 report, Japanese, fighter stress setup, character lighting and ledge visibility|Indicated text or table|
|[Hashimoto](https://gigazine.net/news/20111019_anime_effect_cedec2011/)|B|Takashi Hashimoto, CEDEC 2011 via GIGAZINE 2011-10-19, flame order, explosion debris and holds|Japanese session dialogue, selected exchanges|
|[Steel](https://www.jstage.jst.go.jp/article/stem/83/3/83_95/_pdf/-char/en#page=3)|B|Taro Kimura and Chihiro Inoue, 2022, Analysis on bursting mechanism of carbon steel sparks, fig 8 discussion|Abstract, apparatus and results|
|[Bluth](https://www.awn.com/animationworld/animated-scene-classical-hand-drawn-special-effects-animation-facing-extinction)|B|Joseph Gilland, AWN 2006-03-17, Don Bluth highlights and division of work|First-person account|
|[Steam](https://spark.iop.org/jet-steam-boiling-flask)|B|Institute of Physics, Jet of steam from a boiling flask, gap at nozzle|Explanatory notes and observation|
|[Ash](https://www.nature.com/articles/s41598-022-08711-1)|B|Scientific Reports, 2022, Sakurajima tephra study, instrument comparison fig 5|Results and detection limits|
|[Compute](https://github.com/mrdoob/three.js/blob/dev/examples/webgpu_compute_particles.html)|B|three.js dev example webgpu_compute_particles, array declarations and dispatch code|Relevant source code|
|[Mali](https://developer.arm.com/-/media/Files/pdf/graphics-and-multimedia/Guides/DUI0555C_mali_optimization_guide.pdf#page=91)|B|Arm Mali OpenGL ES optimisation guide DUI0555C, Check for overdraw|Relevant paper or manual pages|
|[Tex](https://threejs.org/manual/pages/textures.html)|B|three.js authors, Textures manual, memory calculation|Indicated text or table|
|[Tile](https://developer.apple.com/videos/play/wwdc2020/10602/?time=1008)|B|Apple WWDC 2020 session 10602, written transcript, tile load, store and blending|Transcript sections|
|[Sheet](https://developer.mozilla.org/en-US/docs/Games/Tutorials/2D_breakout_game_Phaser/Animations_and_tweens)|B|MDN contributors, Phaser Breakout animation frame list|Indicated text or table|
|[Rate](https://dev.epicgames.com/documentation/en-us/unreal-engine/paper-2d-flipbooks-in-unreal-engine)|B|Epic Games, Paper 2D flipbook manual, key durations|Indicated text or table|
|[Go](https://www.reddit.com/r/pokemongo/comments/1lvmlx0)|C|Pokémon GO evolution skip request, opening|Selected player text|
|[Spire](https://www.reddit.com/r/slaythespire/comments/1rmjqn7)|C|Slay the Spire subreddit, fast mode, opening and burn reply, instalment unclear|Selected player text|
|[Cards](https://www.reddit.com/r/hearthstone/comments/1pmirw0)|C|Hearthstone turn timer, opening and sceptical reply|Selected player text|
|[Farm](https://www.reddit.com/r/StardewValley/comments/uajnkv)|C|Stardew Valley flash inventory, main post|Selected player text|
|[Farm2](https://forums.stardewvalley.net/threads/disable-flash-effects-option-should-have-more-effect.38784/)|C|Stardew Valley forum, disable flash proposal, opening|Selected player text|
|[Poker](https://www.reddit.com/r/balatro/comments/1yscgqs/weird_eye_symptoms/)|C|Balatro letter movement, opening|Selected player text|
|[Sound](https://www.reddit.com/r/balatro/comments/1izvwqz)|C|Balatro favourite sound, score ignition reply|Selected player text|
|[Blocks](https://www.reddit.com/r/SteamDeck/comments/1t08q52)|C|Tetris Effect Connected, Steam Deck performance report|Selected player text|
|[Bed](https://www.reddit.com/r/Minecraft/comments/1ntrcui)|C|Minecraft Bedrock mobile portal report|Selected player text|
|[City](https://www.reddit.com/r/CitiesSkylines/comments/1guovv6)|C|Cities Skylines remastered cloud thread, question, reply and follow-up|Selected player text|
|[Storm](https://www.reddit.com/r/DreamlightValley/comments/xbx6ji)|C|Dreamlight Valley flashing lights, opening and replies|Selected player text|
|[Glitch](https://www.reddit.com/r/DreamlightValley/comments/1wsnahg/i_dont_normally_complain_about_things_in_game/)|C|Dreamlight Valley later tool glitch, setting reply|Selected player text|
|[Civ](https://www.reddit.com/r/CivVII/comments/1rs53jf)|C|Civilization VII quick combat, question and response|Selected player text|
|[Saw](https://www.reddit.com/r/SatisfactoryGame/comments/1nqz3fz)|C|Satisfactory chainsaw shake, edited opening and setting reply|Selected player text|
|[Party](https://www.reddit.com/r/ffxiv/comments/179oipj)|C|Final Fantasy XIV limited effects, opening and ground reply|Selected player text|
|[Goal](https://www.reddit.com/r/RocketLeague/comments/1u2xk4o)|C|Rocket League favourite goal explosions, opening and Party Time replies|Selected player text|
|[Wash](https://www.reddit.com/r/PowerWashSimulator/comments/1ugirwx)|C|PowerWash Simulator, SouthernLibra1 thread, opening and free aim and sensitivity reports|Selected player text|

### Twelve checks against the first reports

**SOURCED** where confirmed. The first two are the disputed claims. Section names matter more than line numbers in changing web extracts.

|Source and place|Result|
|---|---|
|[D4](https://news.blizzard.com/en-gb/article/23746639/diablo-iv-quarterly-updatedecember-2021), Daniel Briggs, Visual Effects, Whirlwind|Confirmed with narrower wording. “In Diablo IV, Whirlwind is an animated pie shape that animates with your character.” The preceding comparison describes repeated cylinder checks in III. The development account does not establish a fixed rotation or final release behaviour.|
|[DEST](https://www.bungie.net/7/en/News/article/48657), update 2.7.1|Unverified. No usable page text on the second pass. Withdraw the claim about the official wording. [DB](https://www.reddit.com/r/DestinyTheGame/comments/dxz5vg) and [DA](https://www.reddit.com/r/DestinyTheGame/comments/evu2jf) remain separate player evidence.|
|[VAL](https://playvalorant.com/en-us/news/game-updates/valorant-patch-notes-1-07/), Hit Impact VFX Update|Confirmed. The effect attached to the character corresponds to a server-confirmed impact.|
|[G](https://blog.playstation.com/2021/01/12/how-stunning-visual-effects-bring-ghost-of-tsushima-to-life/), wind|Confirmed. A coarser gust pattern helps different systems agree.|
|[R](https://blog.playstation.com/2021/09/16/from-resogun-to-returnal-the-evolving-vfx-magic-that-brought-atropos-to-life/), node particles|Confirmed. Parent information in the described system can be one frame old.|
|[POE](https://store.steampowered.com/news/posts/?appids=238960&enddate=1586469622&feed=steam_community_announcements), 3.10.1 Delirium|Confirmed. A charge precedes the explosion. Other changes occurred alongside it.|
|[FIX](https://forums.warframe.com/topic/1519695-update-435-amirs-shockwave/?comment=13594512&do=findComment), Void Fissure line|Confirmed through patch text quoted in the reply. This is evidence of removal, with weaker provenance than an independently accessible original line.|
|[OFF](https://developer.nvidia.com/gpugems/gpugems3/part-iv-image-effects/chapter-23-high-speed-screen-particles), table 23-1|Confirmed. The full-resolution example pairs 46.9 million particle pixels with 25 FPS on the named hardware.|
|[SC](https://www.scope.org.uk/campaigns/research-policy/accessibility-in-gaming), graph 4a|Confirmed. The 19% concerns display options with removal of certain effects as an example.|
|[MR](https://www.marvelrivals.com/20260722/41525_1308589.html), Team-Up VFX Toggle|Confirmed. Global or individual hero selection affects the user's own screen.|
|[RAIN](https://seblagarde.wordpress.com/2012/12/27/water-drop-2a-dynamic-rain-and-its-effects/), splash cost|Confirmed. The PS3 example separates roughly 0.32 ms for 256-square depth and 0.33 ms for heavy splashes.|
|[SEA](https://history.siggraph.org/wp-content/uploads/2022/09/2018-Talks-Ang_The-Technical-Art-of-Sea-of-Thieves.pdf#page=1), talk paper p1|Confirmed. The foam treatment distinguishes calm, normal and storm conditions.|


## Rejected and limited evidence

- Round two excluded search-only results, blocked biomedical records, unattributed mirrors and video listings without usable text. Japanese demonstrations and Korean conference reporting supplied concrete steps. French, Chinese and Polish searches yielded no additional claims retained from those languages. Five abstract-only studies are explicitly limited to their summaries.
- An Animal Crossing stage reaction exposed little beyond title and flair. Excluded from the count. The Tetris performance anecdote remains player evidence only. No reliable evidence of a patch rollback was found in the new sample.
**OWN CONCLUSION.** These are decisions about evidential use, without a judgement on the creators.

- The duplicated timing-versus-particles percentage in the supplied notes accompanies asset promotion and lacks a measurement method. Excluded. The VFX Apprentice summary is also unnecessary as evidence for Riot's rules given the complete guide. A student's curve may be a useful drawing exercise.
- A Pedro Medeiros smoke post exposed a page and date without enough accessible pictorial instruction for the intended analysis. The Nuclear Throne Control500 article and several Blender manual pages failed to open. No implementation claims were taken from those results. Blender steps are a proposed workflow.
- A Batman GDC listing offered a session description only. The separate rendering slides supported the actual claims. Riot's education companion supports its written principles only. No timecodes or unwatched video demonstrations are attributed.
- A survey development paper about gaming experience and cybersickness describes a questionnaire. It was unsuitable for estimating how many people benefited from a setting. Scope's survey and the small interview study answer different questions.
- An older WCAG working draft and archived Xbox pages were set aside where the recommendation and current Xbox pages were available. Automated descriptions of slide pictures were excluded as evidence of rendering behaviour. The 80 Level Unity reconstruction is evidence for its author's own process only.
- Reports that a mod fixes frame drops, a developer will never implement an option or a studio made shake for balance were not accepted without verification. The Diablo archive phrase search is recorded for transparency. Missing a phrase cannot prove a fix never shipped.

## Still only opinion

**OWN CONCLUSION.** The precise parry strip, tabletop candle dimensions, typical spark extinction, tea gap, ash drift, local wind response times, room-scale explosion schedule, comedy beats, preferred colour motifs and most style conversions remain proposals. So do the diagnostic thresholds and the order of the rules. No mobile particle ceiling, medical safety guarantee or universal minimum telegraph follows from these reports.


## Open questions before turning this into a skill

**OWN CONCLUSION.** Prioritise controlled comparisons. Which original players returned after a patch, and where did a studio actually reverse one? Can we obtain dated exposure sheets for hand-drawn splash, dust and lightning and calibrated films of tea, ash and sparks?

1. At what task size does a broken contour become slower to read than a solid one? Compare reaction, confidence and false alarms across overhead, side and first-person cameras, including touch obstruction.
2. Which wind cues dominate when apparent speeds disagree? Test isolated and combined crops with varied foliage stiffness, perspective and shelter. Keep a side-view physical baseline alongside subjective categories.
3. How much low-resolution smoke is worthwhile on representative phones? Measure warmed browser and native builds, sustained load, context loss and the cost of a separate pass. No portable emitter ceiling follows from desktop or console numbers.
4. What survives reductions for people with varied colour vision, motion sensitivity and hearing? Seek screened, voluntary evaluation with accessible defaults. Never use participants as flash detectors. Test combined settings, first boot and transitions.
5. Which positive results persist over hours? Find post-change reports from the original affected players, including unsuccessful outcomes. Quiet players, mobile-first audiences, children and players who left are poorly represented here.
6. More direct frame-by-frame evidence would improve drawn comedy, classic animation, side-view indie games and close-up natural phenomena. Source video timing, display calibration and verified hardware captures remain open. The authored schedules should be replaced with project measurements when they exist.

A useful first draft of the eventual skill should require a short event description, a clear playable picture, one reversible layer change, a diagnostic that catches the original failure and a real-view retest. Keep the reports as evidence and examples. Do not make a solo developer reproduce every diagnostic for every puff.
