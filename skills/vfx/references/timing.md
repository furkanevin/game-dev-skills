# Timing, with real figures

Timing decides more than drawing. Block it with flat shapes first.

## Anatomy
| Phase | Task | Typical fault |
|---|---|---|
| **Before** | Collects, points, clears space. May be missing: a stone falls without warning | Light appears before the cause; confirmation postponed to fit a wind-up |
| **Contact** (zero) | One clear, compact sign at the true place. Sound begins here | Everything at once, a white screen |
| **Peak** | Fastest growth first, then slowing. Biggest picture may come later than strongest force | Grows evenly like a balloon |
| **Decay** | Breaks into parts, opens the view, core goes first | One transparent fade for everything |
| **What stays** | Changed surface, late crumbs, thin haze | Nothing, or something that still looks dangerous |

Each property has **its own curve**: position fast then flat; light gone early; size grows on while opacity falls; heavy pieces fly longer than the flash; sound longest. If all curves have the same shape, it looks like a scaled picture.

Contrast makes force: stillness before, emptiness after. Keep two peaks apart, or they become one mush.

### Three examples
**A parry (60 frames/s).** −100 ms blade turns to the light · −33 empty wedge between the blades · **0** short bright notch across, sound · +17 narrow fan back along the push · +50 core gone, fan half as wide · +100 unequal strokes · +180 fighters free · +350 one shaving lands.
**A falling spell.** −1.6 s hand rises · −1.3 uncertain footprint · edges *close* when it stops following · −0.1 inside clears · **0** it falls · edge stays exactly as long as the damage · then broken smoke and a crack.
**A log settling (calm).** 0–2 s seam brightens · 2.5 plate bends · 3 it breaks, one crack · 3.2 lands, soft second sound · 3–6 new gap glows, light on the ground has a new shape · stays for minutes.

## Real figures
(S) each; sources and limits in [research/action/timing-and-numbers.md](research/action/timing-and-numbers.md).

| Thing | Figure | Careful |
|---|---|---|
| Hit stop, Smash Bros. Ultimate | about 0.65 × damage + 6 frames; 10 damage ≈ 12 frames (0.2 s); older titles 6–8 frames | Community measurement; special values exist; other genres differ |
| Shake **with** a short stop or slow motion | 0.1–0.2 s together felt stronger than either alone; at 0.4 s the gain was gone | One comparison study, abstract |
| Light of a gunshot, Quake | goes out after 0.1 s | Light only |
| Light of a rocket impact, Quake | 0.5 s, shrinking | Particles have their own time |
| Simple reaction to an expected light | 0.23 s on average | Choosing and moving comes on top |
| Warning sound and light, VALORANT flash | 0.8 s after the bounce | Not visible from everywhere |
| Drawn animation | 24 per second; "on twos" 12 drawings, "on threes" 8 | Movement along the path may still run at 60 |
| Cuphead | drawings 24, game 60 | |
| Drawn flame | 4 drawings as a simple base; 6–8 with a repeat of about 16 for richer ones | Animators' examples |
| Rain, final speed | drop 0.5 mm ≈ 2 m/s, 2 mm ≈ 7, over 4 mm ≈ 9 | |
| Snow | middle value 0.6 m/s, mostly 0.4–0.8 | One storm |
| Big open fire | "breath" per second ≈ 1.5 / √width in metres | Not for candles |
| A single candle in still air | burns almost still; several merged wicks pulse about 10 times a second | |
| Thunder | about 3 s per kilometre | |
| Crown of a splash | formed within 2–3 thousandths of a second | Shorter than a frame: show one clear drawing |
| Frame budget | 16.7 ms at 60, 33 ms at 30 | For everything, not just effects |

No good source was found for: tea steam, glowing sparks, falling ash in a camp fire, best shake size. Film your own reference.

## Hit stop
**What it does:** both bodies hold the contact for a moment; the eye reads resistance.
**How:** hold the *poses* of the two involved; let sparks, sound and dust go on, or it looks like a stutter. In Sakuna the developer avoided stops for events the player was not watching, and kept movement in the effect **(S)**.
- Light poke: none. Heavy finish: try 60–100 ms. Long dramatic holds only where the *hold itself* is the drama, like Lethal League's fast ball **(S)**.
- Buttons pressed during the stop are remembered.
- One stop per event, not per victim: six enemies must not give six stops.
- Never in online logic; only in the picture.
- Some players miss the weight, others hate the interruption, in the same game **(P)**. Decide by flow: slow heavy fights carry more.

## Shake
Direction of the force, one or two swings, back to exactly the start. It is a spice for the *receiver*: test the effect without any shake first; it must already have weight. Continuous fire or drilling must not become continuous shake. Always a slider that really reaches zero.

## Warnings: count backwards
Last moment at which escape works − way (distance / speed) − getting going − device delay = the moment the player must have **understood**. Before that comes recognising. Test with someone who does not know the attack.

## Drawing rate and play rate
Choose the drawing by elapsed time, not by counting frames, so that 24 drawings per second last the same on every screen. The *position* may move smoothly while the *shape* is held; that is what makes drawn effects crisp. In a shader the same works by stepping the time of the *shape* (`floor(t × 12) / 12`) while place and size stay smooth; it needs large shape changes per step, or it reads as stutter. Held drawings need strong shapes; smooth scaling between two weak ones looks digital.
At 30 frames/s one-frame signs fall between frames: detect the event, show the key shape once for certain. After a hitch, do not replay ten missed flashes.

## Loops
Hide the seam in overlapping lives, not in a cross-fade of everything. Make the rare part rare: two unequal loops plus incidents with a cause. Swapping two flame drawings or playing one backwards now and then breaks the count **(S)**. A continuing effect also has a beginning, a changed state and an end.

## Sound
Attack of the sound at contact (or later by distance). Then body, scatter, room. A long picture with a dead sound feels weightless; so does the reverse. Soft beginnings for calm things. Small variations for repeated ones, but the same meaning, same shape.
