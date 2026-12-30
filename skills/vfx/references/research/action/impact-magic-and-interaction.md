# Contact, magic and interaction

**OWN CONCLUSION** applies to every unmarked design statement, example, test and table. Quantities outside **SOURCED** paragraphs are **START VALUE**. H means standing character height in world space, or its projected height when sizing a drawing. Milliseconds refer to presentation relative to the event. Preserve the actual game's rules.

## First write the outcome

Run the same swing six times against air, a shield, a soft target, a stone post, an invulnerable target and a target that interrupts it. Save the common swing separately. If the dust, spark, camera and chime are all in the animation clip, the miss will congratulate the attacker. Let the clip supply possible contact times and attachment paths. Let the outcome supply the material, location, direction, strength and authority for response.

**SOURCED [D4](https://news.blizzard.com/en-gb/article/23746639/diablo-iv-quarterly-updatedecember-2021) [REG](https://playvalorant.com/en-gb/news/dev/the-state-of-hit-registration/) [VAL](https://playvalorant.com/en-us/news/game-updates/valorant-patch-notes-1-07/).** Blizzard's combat description makes the moving target area and animation sources of hit position and direction. Riot's case studies distinguish the time sampled for a shot from the later picture of its tracer. Its patch separates quick local spatial evidence from attached confirmed evidence. These are different solutions to making the visual event accountable to play.

Keep an event record with stable ID, simulation tick, viewer, source, target, surface point and normal, incoming velocity, body attachment, outcome, amounts before and after, local prediction status and seed. Include a reference to the live damaging shape where it lasts. Consume once per viewer. On correction keep innocent evidence such as a muzzle puff, revoke speculative decoration and never issue a second reward. On replay reconstruct the same order. Test cancellation just before and just after the apparent peak.

### Divide the moment

**SOURCED [EK](https://www.gamedeveloper.com/programming/the-role-of-animations-in-hit-effects) [LL](https://www.gamedeveloper.com/design/developing-the-stylish-indie-hit-fighting-game-i-lethal-league-blaze-i-) [GOW](https://blog.playstation.com/2022/10/04/game-developers-explain-what-makes-god-of-war-2018s-combat-tick).** Massoudi describes a quick directional damaged pose and slight pause in Epic of Kings. Koster describes increasing the pause with ball speed until it could last seconds, part of Lethal League's drama. He also discusses stronger standalone poses for close camera moments. Wohlwend's interpretation of God of War connects the more distant camera to compensation through heavy sound and animation. That last account is a fellow developer's reading.

|Owner|Before contact|On the outcome|Afterwards|
|---|---|---|---|
|Animation|Expose source, direction and commitment|Meet the actual surface, show resistance or deflection|Carry follow-through or recoil, reopen control|
|Gameplay|Resolve targeting, interrupt and input window|Publish result and active region|End danger explicitly, release locks|
|Effects|Show charge and path without confirming|Locate contact and distinguish material and result|Reveal changed surface, dissipate around the next choice|
|Audio|Give approach or warning with room distance|Attack transient identifies hardness and result|Low body, scatter, return and decay tell scale|
|Camera and haptics|Preserve aim and escape|Optional directional impulse for this viewer|Recover without drift, respect individual settings|
|Interface|Expose cost and availability|Acknowledge actual change|Retain new value, clear temporary emphasis|

**START VALUE • edit a heavy block.** At −130 ms open the negative space between sword and guard. At −50 ms let a stroke follow the last part of the swing. At zero plant a short bright notch across the metal and start a short metallic attack. Hold the two contact poses 50 ms locally if the game permits. Let a handful of shards continue away during the hold. At +50 ms release recoil, cut the notch, let the guard's rim flex and bring in the ringing body. By +120 ms open the sight of the defender's next move. At +300 ms allow one late fragment to hit the ground. A successful guard should read with the guard sound muted and the camera completely still.

Use distinct clocks. The confirmed result belongs to simulation, the held pose to a presentation or explicitly shared gameplay pause, the outgoing particles to a chosen local clock, audio to its scheduled onset. Buffer allowed inputs during a hold. If the opponent continues moving while the local pose hides the next legal action, shorten or remove the hold. For an online game never pause a remote authority from a cosmetic callback. Repeated contacts can share a maximum hold envelope. Queueing a pause per pellet can lock the player out.

**SOURCED [Sakuna](https://gamemakers.jp/article/2022_05_11_2382/) [Korea](https://www.inven.co.kr/webzine/news/?news=121235&site=mobilegame) [Weapon](https://www.gamedeveloper.com/design/designing-each-of-the-50-weapons-in-i-dead-cells-i-to-feel-distinctive).** Naru avoids pausing for peripheral hits and keeps the effect moving during a stop. Moon describes vibrating the struck object itself. Motion Twin combines pauses, particles and speed changes for weight. **Change.** Drop the generic finishing pause and camera amplitude. Compare a local recoil with a hold that leaves sparks moving. Keep aiming stable and provide zero camera movement. Review repeated fire [as a sequence](player-feedback.md).

## Contact by kind

### Hit and slash

**SOURCED [Jab](https://ultimateframedata.com/mario) [Lag](https://www.ssbwiki.com/Hitlag) [Shake](https://www.jstage.jst.go.jp/article/digrajprocsummer/2026/0/2026_11/_article/-char/en).** Mario's first jab can chain before its listed duration ends. Smash hit pause depends on damage and game version. A paired comparison found extra perceived strength from combining shake and time effects at 0.1–0.2 s, lost at 0.4 s. **OWN CONCLUSION.** Draw the incoming direction and surface normal at contact. Decide separately how long each actor, input and effect can wait. See [timing](timing-and-numbers.md).

For a blunt hit compress a short flattened mark perpendicular to force, then let low broad pieces separate near its edges. For a cut use a long narrow opening tangent to the blade path and a few fast tapered strokes continuing beyond it. For a thrust gather a small ring around the entry and send short marks back toward the attacker. For armour that absorbed damage, put the accent on the plate and leave the body quiet. For immunity let the mark glance off a hard outside contour with a distinct hollow sound. Preserve a different signal for a clean miss.

Sample blade base and tip from the same presented skeleton. Connect successive pairs into a strip. Add samples through rapid turns so the arc follows the blade instead of cutting a chord through it. Start after commitment, emphasise fastest travel, stop at interruption and erode from the old end. Try retaining 50–90 ms for a quick slash and 120–180 ms for a broad flourish. Use distance along the strip for material features and time for fading. A trail that grows thicker when frame rate falls needs intermediate samples or a maximum segment distance. Check the back face, an edge-on swing, a teleport and a stopped sword.

### Bullets and projectiles

Separate the camera's aim ray from the muzzle. Pick the legal hit from the game's query and check muzzle obstruction. If a nearby wall intervenes use the game's actual obstruction rule. Never draw an unqualified line through cover to a victim. Place a brief asymmetric muzzle shape beyond the barrel, a smaller receiver light on the weapon, a tracer along a permitted segment and an independent impact on the struck surface. At sustained rates choose fewer cosmetic tracers and a stable low muzzle response. Keep essential enemy tells for every relevant shot.

**SOURCED [Muzzle](https://raw.githubusercontent.com/id-Software/Quake/master/WinQuake/cl_main.c) [Burst](https://github.com/id-Software/Quake/blob/master/WinQuake/cl_tent.c).** Quake offsets its muzzle light up and forward with 0.1 s expiry. Its rocket explosion creates particles, light and sound separately. The light expires after 0.5 s. **OWN CONCLUSION.** Never use that timer to hold the whole impact white. Put a chip and outward grains on stone, a short fan on metal or a set of splinters aligned with wood grain. Check that the next shot is visible through the residue.

For a slow projectile keep the head trackable and separate from a much softer history. Turn the front before curving the wake. At 8 m/s a 0.15 s history covers about 1.2 m on a straight run. If this implies damage along a harmless tail, shorten, perforate or desaturate it. If the trail actually hurts, render its real width and expire each segment exactly with gameplay. Stop old connections at portals and rewinds. Let residue finish independently on the entry side.

**SOURCED [R](https://blog.playstation.com/2021/09/16/from-resogun-to-returnal-the-evolving-vfx-magic-that-brought-atropos-to-life/).** Returnal's node particles can read a parent's previous frame, producing useful lag in chains and trails. Their tentacles can be directed according to enemy state. Exact attachment and intentional following are separate needs.

### Feet, landing and breakage

Trigger from foot contact after floor correction. Read material under the heel and then the toe during push-off. A hard clean floor may need only a small specular interruption and sound. Dry grit kicks back from the loaded toe. A wet sole leaves a changing contact patch on the next surfaces. Try three progressively weaker marks, ending early on absorbent ground. Under a moving platform store the print in platform space and let thrown grains escape with some platform velocity. Slide a foot deliberately. Repeated complete prints during a skid indicate the wrong trigger.

At landing let the first contacting foot or hand own the initial compression. Put a narrow displaced edge beneath it on the same frame. A second foot can widen the fan later. For a heavy fall try 0.15 H outward reach by 100 ms and a lower, wider dust layer by 250 ms. Trigger nearby leaves only within the displaced region. Keep the next jump's feet clear. Test on a ledge. A full circular puff hanging over empty air needs surface clipping and fewer emitters.

For breakage predefine weak seams and the shape left behind. At failure open a narrow high-value fresh edge, release a few large pieces that preserve material thickness, then smaller fast shards, then powder if warranted. Follow the original support. A suspended pane drops from its frame. A loose ceramic vessel keeps motion on impact. Use the largest collisions for sound and secondary chips, capping repeated contacts. Check that the intact object disappears on exactly the frame the fragments replace it. Shadow duplicates can reveal a hidden original.

### Blood or another material

Choose the information first. A landed hit needs a location and a changed target. Biological material, coloured ink, cloth fibres, sparks, leaves, stuffing, fractured glaze or lost pixels can carry that information. For a brief blood depiction keep a small dark contact stain attached, a few directional droplets in world space and optional receiver marks that respect local content settings. Give heavy drops downward travel. Avoid a screen-covering overlay. Switch to a short high-contrast impact wedge and identical hit confirmation in reduced modes. Keep team, critical hit and immunity differences when hue and stains are removed.

## A family of spells

Build each from a source gesture, a rule about movement, a boundary where contact changes it and a remnant. Use the character's prop or posture as a recurring shape. Give different states different silhouettes inside that family. Keep ownership cues independent of element colour.

**SOURCED [SF](https://blog.playstation.com/2023/08/30/a-k-i-slithers-into-street-fighter-6-on-september-27-full-gameplay-details-revealed/) [OW](https://news.blizzard.com/en-us/article/23899162/creating-visual-effects-for-a-god-with-the-junker-queen-mythic-skin).** Capcom describes poison that ends if the attacker is hit, a follow-up on a poisoned opponent and a bubble that can burst early for more area. Blizzard relates lightning to an existing magnetic gauntlet and repeats it across weapon actions. One account specifies state transitions, the other a visual theme.

|Kind|First readable change and travel|Contact, sustained state and exit|Diagnostic|
|---|---|---|---|
|Heal|Open two arcs from the giver toward the receiver. Close toward the wound or depleted gauge over 200 ms.|Join at confirmed gain, lift a small repeated motif and leave the actual new health. Overheal needs its own rule.|If mistaken for poison, remove drifting clouds and reinforce inward repair and gauge change.|
|Shield|Grow a seam from the hand around protected sides, closing only at activation.|Keep faint facets. On impact light the struck facet and spread a diminishing ripple. Break outward on exhaustion, retract on expiry.|Fire from the uncovered side. A full sphere on a frontal guard promises false protection.|
|Poison|Put an irregular deposit at application and a small attached mark near the affected actor.|Use contraction at actual ticks and distinguish stack count from duration. On cleanse lift or break the mark immediately.|Interrupt the source. If the rules end poison there, a remaining cloud must read as spent.|
|Fire|Gather fuel-coloured strokes, throw a hot tapered front with rising scraps.|On hit pool at fuel, establish a precise live ground edge if needed, allow smoke after expiry.|Turn the wind. Ballistic travel can resist it while released sparks bend.|
|Ice|Draw fine straight stress lines racing from the point of origin. Build larger planes behind.|Lock facets at freeze, expose immobilised silhouette, show a separating seam before release, drop melting chips.|If it resembles glass damage alone, connect slow growth and the held pose to the movement restriction.|
|Lightning|Choose endpoints first, form a connected irregular main line with smaller terminating branches.|Show a short stable connection and response at each real recipient. Decay branches before trunk. Use a steady alternative.|Count actual chain recipients with sound off. Decorative branches must stop shy of other actors.|
|Holy or restorative light|Use the world's established symbols, measured symmetry and slow alignment. A shaft can connect overhead space to an exact seal.|Resolve into a held geometric order and release in quiet ascending fragments.|If white light hides affiliation, keep the team contour visible and vary direction for hostile versions.|
|Dark or draining|Remove detail inside a readable contour, pull nearby flecks inward and leave a narrow contrasting rim.|Gather into a contracting void, then return background contrast from outside inward when the drain ends.|Check against black stone. A black disk needs an edge and direction. Keep danger underneath legible.|

**SOURCED [Magic](https://blog.playstation.com/2022/11/03/how-forspokens-combat-works-and-why-it-looks-so-magical/).** In Forspoken, energy becomes geometry, takes material form and returns to magic. Burst Shot scatters rock in four directions to express area. **OWN CONCLUSION.** Sketch the same transformation for the weakest and strongest spell. Keep the family's order of changes while altering the footprint for each outcome. Test with colour removed.

### Portal and warning

Anchor a portal with contact at the base and a stable plane normal. Draw the opening as an expanding aperture within an already known frame. Use a masked destination view where available or a simplified interior with parallax. Move nearby specks inward for entry and outward for exit. Clip travellers consistently at the plane. At transfer split trails, shift audio perspective and show a short destination response. When disabled, close the traversable interior on the rule change and let the outside casing cool. Check oblique views and approach from behind. A decorative spiral that appears passable wastes movement.

**SOURCED [Bounce](https://playvalorant.com/en-us/news/game-updates/valorant-patch-notes-10-06/).** VALORANT's KAY/O flash signals a 0.8 s wind-up on bounce unless less time remains. **OWN CONCLUSION.** Read the actual deadline after collision. Restarting a decorative countdown could tell a late viewer there is time left when there isn't. Project the affected shape onto reachable surfaces, obey cover and indicate tracking until lock. Cancel pending sound with the strike. For a damaging wave show only the moving band as live. Cross each boundary on successive ticks.

## Buttons, pickups and earned attention

Give press, acceptance and result separate evidence. A button can depress by two display pixels on input, retain a small held shadow while waiting and snap back on release outside its bounds. On accepted action send a small stroke to the changed control or object. For a refused action use a closed edge and short restrained sound, plus the reason in a readable channel. A network spinner must not look like a completed purchase. Double tap during delay and check there is one receipt per accepted action.

A pickup needs discovery, collection and destination. Place a quiet asymmetric glint at the object, leaving its silhouette and contact shadow intact. On collection close the ground glint and send a small matching token toward the actual counter in 180–350 ms. Update authoritative quantity independently of that flight and accent the updated field on arrival. For a pile, combine decorative flights and report the aggregate. If inventory is full keep the object in place and point to capacity. Off-screen rewards can start at the field itself without a distracting diagonal across combat.

For level-up reserve two sizes. During danger use a local seal, short recognisable chord and persistent available-point marker. At a safe break offer the larger character flourish and reveal the new choice. Let skip resolve immediately to the correct state. Do not replay the full ceremony every time a menu opens. Test a level gained during defeat and two levels at once. The evidence of what remains available should survive both.

### Cards and board games

**SOURCED [HS](https://news.blizzard.com/en-gb/article/23964694/inside-battle-net-meet-the-sound-team-behind-hearthstones-harmonic-design) [TFT](https://teamfighttactics.leagueoflegends.com/en-gb/news/dev/bringing-the-festival-to-life/).** Hearthstone's team describes musical pacing around predictable card actions and designing for the emotion of cast and hit. It also describes a hidden result from clearing ice at a board corner. TFT's arena work describes clickable effects and reactive celebration. These accounts leave the exact beat lengths open.

**START VALUE.** While dragging a card show an empty source slot, valid destinations and the cost preview. At release settle into the chosen plane over 90 ms. On acceptance stamp the cost and begin a travelling motif from the printed symbol. Reach the target at about 240 ms, briefly interrupt its border and reveal the changed number. Let secondary fragments remain inside the board until about 450 ms. For a counterspell cut the traveller at interception and explicitly return, spend or discard according to the actual rule. A beautiful arrival at the original target would falsely confirm success.

For a row attack move left to right only when order matters. Simultaneous outcomes need one shared beat with multiple local confirmations. For cascading captures draw cause to first tile, resolve that tile, then pass motion to the newly activated neighbour. On fast-forward preserve the final board and a reviewable sequence. In a face-to-face game rotate readable numbers to each seat, avoid leaking hidden choices via particles and check the hand nearest the camera. Put optional reactive toys at the edge and suspend them during targeting. On touch keep legal destinations visible outside the finger.

### Comedy and the last edit

Establish the ordinary result twice. A grand machine stamps a small token on each press. On the next press show a tremendous preparatory compression, clear the stage, then issue a token the size of a pea with a tiny dry click. Hold the empty space for 250 ms. Let one disproportionately large spring fall out after the player has seen the real result. Do not delay actual payment for the joke. If viewers think the button failed, show the counter change earlier. If they miss the spring, reduce competing movement during the hold. After repetition shorten or retire the extra beat.

Review the same interaction with only pose and result, then only effects and sound, then all channels. A satisfying full version should add material, timing and character without changing the reported outcome. Ask what struck what, what was spent, who can act, what still hurts and what changed permanently. Capture the first ambiguous frame. Repair the channel responsible before increasing amplitude anywhere else.

## Source key

- **D4** · Blizzard, Daniel Briggs, Dec 2021, Diablo IV, VFX philosophy, animated targets and intensity
- **REG** · Riot, Kevin Lee, 2020-08-06, VALORANT, both case studies and tradeoffs
- **VAL** · Riot, Jeff Landa, 2020-09-01, VALORANT 1.07, Hit Impact VFX Update
- **EK** · Peyman Massoudi, Game Developer, 2016-03-25, Epic of Kings, hit animations and pauses
- **LL** · Dion Koster, Team Reptile via Game Developer, 2018-12-21, hitpause and Total Drama Camera
- **GOW** · Christian Wohlwend, Naughty Dog via PlayStation, 2022-10-04, God of War commentary, weight passage
- **R** · Housemarque, Risto Jankkila and Sharman Jagadeesan, 2021-09-16, Returnal, nodes, fluids and voxeliser
- **SF** · Andy Wong, Capcom, 2023-08-30, Street Fighter 6, A.K.I. poison and Toxic Blossom
- **OW** · Blizzard, Greg Knowlton, Overwatch 2 Season 2, date absent, lightning and competitive identity
- **HS** · Blizzard, Farr and Brock, Hearthstone sound interview, undated extract, pacing, subjective sound and board corners
- **TFT** · Riot, Audrey Miano with Isaac, 2021-01-08, Festival, concept and VFX sections
