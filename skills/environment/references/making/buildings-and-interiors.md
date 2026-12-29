# Buildings and interiors | Build one bay in section before repeating it

> SOURCED = the linked page was read. OWN CONCLUSION and START VALUE = our reasoning, adjust by eye. Few of these recipes were built and tested; check each result with its own visual test. Take the parts the camera will meet; the rest is waste.

**OWN CONCLUSION** unless labelled SOURCED. **START VALUES** are visual studies in metres for a game character around 1.75 m tall. They do not specify real structural capacity or building compliance. All triangle and material values are planning estimates. No new scenes were built for this chapter. Inspect the outside, the occupied side and a cut through both before duplicating a kit.

## What the sources establish

**SOURCED** [Historic England, Insulating Timber-Framed Walls, section 2](https://historicengland.org.uk/images-books/publications/eehb-insulating-timber-framed-walls/heag071-insultating-timber-framed-walls/#page=6) distinguishes a main timber frame from its infill or cladding, including examples where later coverings conceal the frame. It identifies joints as important to structural performance. [Canada Mortgage and Housing Corporation, Canadian Wood-Frame House Construction, figures 83–84 and 142–143, hosted copy](https://inspectapedia.com/structure/Canadian_House_Construction_Guide_CMHC.pdf#page=217) describes rafters meeting a ridge and wall plate, distinguishes ridge board from ridge beam, and shows cut and housed stair stringers supporting treads and risers. [Building America Solution Center, window and door flashing](https://basc.pnnl.gov/diy-guides/look-missing-window-and-door-flashing) describes carrying infiltrating water outward and hidden damage where that path fails. Apply the first source to an exposed frame and the second to a separate light-frame alternative. Do not automatically put all their members in the same wall.

**SOURCED** [Joel Burgess and Nathan Purkeypile, Bethesda, GDC 2016 Fallout 4 abstract](https://www.gdcvault.com/play/1022930/-Fallout-4-s-Modular) connects modular art kits with iterative level design for a large number of locations. The public abstract establishes that production goal. [Benjamin Lane and the medieval city team, work described as of December 2017](https://80.lv/articles/vertical-slice-building-a-medieval-city) describe matching dimensions across window and door variants for substitution. [Jefferson Bacquey Habrylo, personal Hogwarts library interpretation, 11 January 2022](https://80.lv/articles/making-harry-potter-inspired-hogwarts-library-in-unreal-engine) describes a 3 m architectural unit and similarly scaled wood trim for architectural pieces and furniture. [Anton Syrvachev, personal Last of Us interpretation, 19 June 2020](https://80.lv/articles/working-on-the-last-of-us-fan-art-environment) describes retaining procedural UVs and adjustable bevels while architecture changed. The last two are artist studies, with no claim about the original games' pipelines.

Choose the repeat unit according to what changes. A designer moving the entrance needs an interchangeable opening. A library artist repeating shelves across multiple floors needs mouldings and floor heights to meet. A ruin artist needs the ability to interrupt a completed bay without rebuilding every intact one. Keep three independent decisions, the bay boundary, the assembly within it and the local history. If changing a door shifts a neighbouring roof joint, those decisions have become entangled.

## A full-size study kit

R is roughness on a 0–1 scale. Painted, timber, plaster, stone and glass surfaces use metalness zero. Triangle counts near / middle / far are per example piece. Edge sizes describe visible softening, not uniform rounding. Keep mating faces planar.

| Piece and dimensions | Parts in build order, bevel | Triangles | Material and visible gate |
|---|---|---|---|
| Footing bay 3 × .48 × .52 | Buried course, projecting base, cap. .012–.035 | 1500 / 360 / 48 | Stone R.82. Step with grade, no floating corners. |
| Timber wall 3 × .24 × 3 | Sill, posts, brace, head, recessed infill. .004–.012 | 1900 / 480 / 72 | Wood .68, lime .88. Diagonal terminates at joints. |
| Masonry bay 3 × .46 × 3 | Core, opening returns, bearing stones, facing. .008–.025 | 3200 / 720 / 90 | Stone .78, mortar .94. Reveal continuous. |
| Beam 4.8 × .19 × .27 | Bearing seats, shaft, end grain, peg. .005–.012 | 440 / 108 / 20 | Oak .66. Both ends supported. |
| Floor 3 × 3 × .25 | Joists, .027 boards, underside. .001–.004 | 1400 / 260 / 24 | Boards .61. Ends meet supports. |
| Door bay 1.2 × .28 × 2.35 | Opening, header, jamb, stop, .046 leaf. .002–.008 | 3500 / 900 / 120 | Paint .53. No collision through arc. |
| Window bay 1.5 × .3 × 1.7 | Head, reveal, sloping sill, sash, pane. .002–.006 | 3100 / 780 / 108 | Glass .1, trim .55. Wall thickness visible from room. |
| Roof slope 3 along ridge × 4.2 | Rafters, deck, battens, covering, cap. .005–.018 | 5500 / 1100 / 72 | Tile .72. Cover overlaps downslope. |
| Eave 3 × .48 projection × .2 | Tails, fascia, soffit or exposed deck, gutter. .003–.009 | 1500 / 360 / 48 | Paint .57, zinc M1 R.48. Underside finished. |
| Stair flight 1.1 wide × 2.24 run × 1.53 rise | Stringers, risers, treads, posts, rail. .003–.009 | 3100 / 850 / 132 | Tread .54, sides .72. Last rise matches first. |
| Hall arch 3 opening × .55 depth × 1.5 rise | Piers, springing, wedge ring, spandrel. .008–.022 | 2400 / 620 / 112 | Dressed stone .7. Intrados visible. |
| Ruined bay 3 × .46 × 3 before loss | Fracture, exposed core, snapped ends, debris. .004–.06 | 5900 / 1200 / 170 | Dust .91, wet core .52. Locate source of rubble. |

### Start at the occupied floor

Place the finished floor line before the outside ground. Draw a person stepping from the approaching path over the threshold and turning inside. Mark the underside of the floor structure below that line and the interior ceiling below the next floor. If the outside ground falls .55 m across the house, keep the floor level and step the visible plinth. Raise one threshold only if its interior floor or landing explains the change. A skirting board descending with the hillside exposes a wall that was conformed to terrain as one mesh.

Trace three vertical lines on the section. One passes through the main roof support into a post or wall down to the base. One passes through a window and shows what carries the wall above the hole. The third follows the outside skin from roofing to the drip beyond the footing. If a line stops in air, supply the missing component or change the design. Once these three lines work, decide which surfaces may be hidden from the actual camera. A closed non-enterable house still exposes eaves and window returns to an approaching player.

## Wall families and openings

### Framed cottage

Start with a projecting stone base raised .25–.45 above the local ground. Lay a horizontal sill above it. At the bay ends stand posts .16–.22 square. Connect their heads with a continuous member. Let a diagonal meet a post below the head and the head well inside the span, creating a visible triangle. In an alternate lower brace continue from sill toward the post. Avoid a beam ending halfway across a plaster patch. Extend the post or move the brace end to a real joint.

Set the infill face .015–.04 behind the timber or almost flush for a plastered finish. Return its edges against the wood so a side glance reveals a shallow step. Introduce a few narrow separation cracks along the edges of an older panel, with tiny plaster losses concentrated near the base. A frame added as strips on a solid flat wall casts the same shadow at every intersection. Instead decide which timber runs continuously and which ends against it. On the room side reveal only the members that actually project through the chosen finish. In a renovated room plaster may cover the entire original frame. A deep reveal or a beam emerging through the finish can still explain the construction.

### Thick masonry and arches

Establish the inside and outside faces independently. Cut the opening through both and connect their boundaries with left and right reveals, head underside and sill. For stone facing choose long corner pieces wrapping alternating sides. Keep the course height continuous around the corner, but move vertical joints. A corner made of two thin facing sheets meeting at a sharp line reveals the shell. Project selected bearing stones slightly and give the visible ends the same surface scale as the front.

For a square opening let a lintel continue .18–.3 beyond each jamb in this visual study. For a rounded arch mark the springing height on both piers. Draw inner and outer arcs from a shared centre. Divide the ring into 11–19 wedges with radial joints and one central crown piece. Extrude through the return. The underside of the inner curve is the intrados. Look up from the threshold and follow a joint inward. A flat dark hole means the ring is just a facade. Above the curve fill the remaining space up to the next course. Keep enough pier on both sides for the arch to appear seated.

For a pointed hall arch use two centres on the springing line. Meet the arcs at one apex, align the mouldings to the same path and carry them down into clustered supports. A small inner roll and a broad recessed order behind the front arch create depth at a distance. If every profile line has the same contrast, remove alternate rolls and deepen the main recess. In a tall library repeat the arch at the bay rhythm and let bookcase uprights meet that rhythm below. Reserve the most complex termination for the central vista or occupied landing.

### Door and window as cuts in a wall

Use the [movable assemblies](props-and-furniture.md) only after the rough hole exists. A doorway needs the wall return, lining, stop, narrower moving leaf and threshold. Keep 3–6 mm visible clearance around the leaf in a close study, exaggerating to 8–12 mm for a small stylised view if it disappears. Open the leaf toward the occupied side and check that its handle misses nearby trim. The threshold changes the floor material beneath the closed leaf. A strip of outside paving visible from inside with the door closed usually means the floor transition is offset.

Choose a window position within the wall thickness. A pane near the outer face leaves a deep inner ledge suited to objects. A recessed sash leaves a deep outside shadow and shallower inside sill. Give the sill a small outward fall, extend the nose .035–.065 beyond the finish and cut a groove underneath near the edge. Let the head protection shed water over the face below. Show streaks beginning at the two ends where runoff concentrates. Heavy staining centred below an intact projecting sill needs a visible leak or an object directing water there.

Look at the opening in daytime from a dark room and at night from outside. Retain a narrow highlight on the reveal and some readable thickness in both directions. If the pane becomes an emissive poster, put a dim interior layer behind it, separate near bars from the glass and let curtains obscure part of the farther surface. In a reachable room the window must correspond to the actual outside position. Compare the sill with a figure standing beside it on each side.

## Roof, edge and rain path

Draw the roof in end view first. On a 6 m clear width use a half run of 3 m and rise of 2.1 m, giving about 35° pitch. Continue the slope beyond the wall by .48 horizontally. The added run drops the tip about .34. A common error extends the roof horizontally at the eave, leaving an unexplained kink. A deliberately flared eave needs a second, visible curving support. Keep the ridge horizontal across a regular rectangular house even when ground falls away.

For the light-frame option place opposing rafters seated over the wall heads. At their top distinguish a thin ridge board aligning the rafters from a deep carrying ridge beam with support below its ends. In a tied roof show low horizontal ties connecting the sides. For an open hall decide where the higher structure carries load. One option is heavy repeated trusses supporting long members parallel to the ridge, with smaller rafters crossing them. Trace a single tile back through batten, rafter, longitudinal support, truss and wall. Delete decorative members that interrupt this explanation or give them a visible fixing.

Lay covering from the low edge upward. Each higher course hides the upper fastening area of the lower one. For a tiled study use .28–.38 exposed length and a smaller visible thickness .015–.035. Offset joints according to the selected tile type. Finish the ridge with caps spanning both slopes. At a gable let the covering meet an edge board or masonry verge. In a valley where two slopes drain inward reserve a continuous lower channel. Put the strongest streaks below its outlet. A ridge sheds in opposite directions. Repeated dark wet stripes along every ridge confuse the two conditions.

Choose an open eave with visible rafter tails and the underside of boards, or a boxed eave with a soffit joining the fascia back to the wall. Carry the fascia around the corner with an explicit end. Attach gutter brackets below the roof edge and give the downpipe a short offset around the projection. End at a drain or a visibly disturbed splash area. Inspect standing against the wall looking straight up. The test should show either one continuous finished underside or real spaces between rafters with deck above. A view into the attic indicates a missing return.

Where a chimney crosses a slope, continue its mass down through the loft toward the stove. Turn a protective skirt around the intersection, higher behind the chimney where runoff arrives. Let the lower apron overlap the covering. A pipe growing only out of a roof plane loses its meaning in an interior cutaway. Tie the flue route to the [stove study](props-and-furniture.md) and keep the penetration consistent when changing roof pitch.

## Floors, stairs and room size

For a timber floor choose the supports, then orient joists across the span between them. Lay the boards across the joists. End short boards on a support and offset neighbouring ends by one or more supports. Keep width in a restricted family such as .14–.21, but vary length more strongly. Carry the board thickness down into the stair opening and show a deeper framing member around the cut ends. A printed dark rectangle around the stairwell fails when seen from below.

Work the stair from finished floor to finished floor. A 3.06 m rise divided into 18 equal rises gives .17 each. Split into two flights of nine. Eight independent treads at .28 give 2.24 m run before each landing, which supplies the final standing surface. If the model also inserts a ninth tread at landing height the landing grows or the flight overshoots. Draw the landing thickness and receiving floor first. Seat the flight between them. A cut stringer follows the sawtooth beneath the steps, while a housed one keeps a straight sloping outer face with the treads entering its side. Choose one and inspect the underside.

Give a tread a .018–.03 projecting nose, more rounded on the front than where it meets the riser. Put a substantial post at changes of direction, carry the sloping rail into it and continue level across the landing. Leave a graspable gap to a wall. Walk down as well as up. A beautiful stair from below can obscure the first descending edge at the top. Check clearance against the ceiling with the actual player camera and collision volume. Keep a smooth movement ramp separate if individual collision steps cause camera bob. The visible feet should still meet the treads.

For a small 3 × 4 m room start with a ceiling around 2.5–2.8. A .24 deep beam there is a dominant object. Keep most supports at walls and use the underside of one beam to establish the direction of span. For a 9 × 15 m hall study use three 3 m bays across and five along, with a high central volume and lower side aisles. Larger scale should appear through more bays, deeper high supports and an upper register of windows. Keep handles, chair seats, book sizes and individual step heights comparable. Scaling every part threefold makes the visitor feel miniature. Check the difference by placing the same door and bench in both spaces.

## Repeat without losing the construction

Make the left boundary and floor line the reference for every straight bay. Store the full bay width even when the visible wall is interrupted. Let one adjoining piece own the shared post. Give a corner its own return thickness. Test an inside and outside corner, a short closure, one door substituted for a window and an upper bay over a lower opening. View a horizontal cut. A double post means both pieces own it. A missing jamb after a swap means an essential element lived in the wrong neighbour. Close a rectangular loop and look for doubled faces, light slits and trim that changes height.

Build two levels of change. The kit controls exact connection planes, floor line, springing height and roof bearing. Within those boundaries allow plaster bulges .005–.018, board end offsets .003–.012 and a few exposed beam edge deviations up to .01. For a much older street let a whole facade lean slightly as one assembly, carrying its windows, ledges and attached signs together. Preserve vertical operation of a recently refitted door with a tapered packing strip. If the door, post and masonry all lean differently, the apparent age becomes a collision problem.

### Damage develops from a cause

Start with a slipped tile above one bay. Expose a dark gap in the covering, darken a run on the deck below and stain the ceiling where the flow encounters an obstruction. At a later stage remove a local plaster patch and expose laths or substrate. Failure concentrated around a wet bearing can leave one joist end low, neighbouring boards drawn toward the depression and a crack along a stiff partition. Do not bend an entire floor uniformly. Keep the other end attached and show where the new low point came from.

For a larger ruin decide which connected assembly was lost. A missing wall section can expose an intact opening return, torn inner face and a rougher core. Leave the outer dressed stones larger than the internal fragments. Put the heaviest recognizable fallen piece below the gap and fan smaller fragments across the landing. Break a roof edge where the supporting member ended. Keep hanging elements only where a nail, remaining tie or lodged end is visible. Look from inside the breach. If every surface has the same smooth outer material the damage is only a cutout. Use different interior layers and shadow depths before adding vegetation.

### Style changes with the same section

| Direction | What to retain and how to check |
|---|---|
| Realistic | Deep returns, material thickness and drainage precede surface wear. Examine the underside of the sill and the opening header in raking light. |
| Hand-painted | Group plaster into one broad field, beams into another. Paint secondary mouldings along their real profiles. Walk past the corner and remove painted depths that slide. |
| Faceted or toon | Double a weak eave lip or trim projection before adding extra outlines. Keep one quiet wall beside the busiest opening. Check the gable as a thumbnail. |
| PS1 or PS2 inspired | Bake minor framing into a small repeated panel but keep door returns and the stair edge. Add separate bars and tile ends at the higher detail tier. Test a sideways pan for blinking joints. |
| Voxel or pixel | Quantize floor and opening heights together. Reserve at least one darker cell for the reveal. Draw the roof as connected steps with a separate underside row. Verify the door still opens visually. |
| Tabletop or cutaway | Thicken exposed wall caps, finish every cut surface, keep furniture human-scaled relative to doors. Remove the near wall as a complete assembly with its attached objects. Orbit a quarter turn to find hanging trim. |

Before accepting the kit, hide all loose furniture. In the empty shell identify where the roof bears, where rain lands, which floor receives the stair and how a person gets through each working opening. Restore furniture and repeat the door and stair sweeps. A blocked opening now belongs to the furnishing pass. A missing return visible only after opening the door belongs to the architecture.
