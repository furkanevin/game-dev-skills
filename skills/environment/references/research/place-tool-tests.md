# Changes to `inspect_scene.py`

## What changed

1. **Assemblies (config, hierarchy, collections, collection instances)**
   - Detects multi-part objects from four sources in precedence order:
     1. Optional config `"assemblies": {"Stool*": ["StoolSeat*", "StoolLeg*"]}`
     2. Shared parent in the hierarchy (Empty or Mesh, skipping scene-wrapper root empties) and Blender collection instances (`depsgraph.object_instances`)
     3. Named leaf object collections (excluding generic scene/root collections and whole-room collections)
     4. Touching unnamed parts (below)
   - Inside an assembly, normal contact and small overlap are tracked for connectivity and counted in `assemblies[].internalJoints` rather than reported as faults.
   - Inside an assembly, the tool still checks and reports: `duplicate`, `near duplicate`, visible flickering `coplanar` faces, hidden `enclosed` shells, parts attached to nothing (`support unknown` and `detached part`), and inside-out/open parts (`inside out` via negative signed volume on closed positive-scale shells, `visible back face`, `negative scale`, `open edges`).

2. **Unnamed parts clustering**
   - Recognizes generic default names (`""`, `Mesh.*`, `Cube.*`, `Detail.*`, `Cylinder.*`, `Sphere.*`, `Plane.*`, etc.) when not explicitly referenced by config or parented to a named object.
   - Clusters touching unnamed meshes into unnamed assemblies (`unnamed#1`, `unnamed#2`, ...), reports counts and cluster sizes in `report.md` ("Unnamed parts") and `report.json` (`assemblies`, `unnamedAdvice`), and advises naming or parenting them.

3. **One row per pattern (nothing silently dropped)**
   - Groups findings sharing the same `(kind, assembly/family pair)` into one row in `report.md` and `report.json` (`groups`), showing count, worst case, evidence summary, and one picture.
   - Every individual finding remains in `report.json` (`findings` and `groups[].members`).

4. **Evidence-based ranking and three sections**
   - Measures per-finding evidence: visibility from given `eyes` and `walk` path (`visible`), estimated screen size (`screen`), crossing depth in metres and relative to the smaller object (`depth_m`, `rel_depth`), broken declared relations (`declared_broken`), moving parts (`moving` config key or `"moves against"` relation), back-face share/angular size (`back_share`, `back_screen`), float gap (`float_gap`), and whether two different named objects/assemblies meet (`named_pair`).
   - Splits `report.md` into three sections:
     - **Look first** (pictures rendered)
     - **Probably intended, confirm** (pictures rendered)
     - **Counts only** (compact table, no pictures rendered)
   - Guarantees that undeclared deep crossings of two different named objects, floats, broken declared relations, hidden enclosed objects, wrong sizes, mirrored text, and blocked routes never drop below the first two sections.
   - Added edge-through-face ray probing in `penetration_depth()` so X-crossings of thin slabs (where no vertex or triangle midpoint lies inside the partner) still report true depth and through-cut ratio.
   - Fixed a ray-endpoint sign bug in `point_visible_from_views()` so outward-facing coplanar seams are accurately tested against viewer sightlines.

5. **Diagnostic picture repairs**
   - `unreachable` / `no walk cells` / `blocked start`: top-down color-coded walk map (green reachable, red blocked, blue walls, yellow start) instead of a lone floor mesh.
   - `coplanar` / `duplicate` / `near duplicate`: tight framing on the smaller mesh/coplanar seam with magenta/orange z-fighting stripes.
   - `enclosed`: translucent blue outer shell with camera kept outside so the inner orange object is clearly visible.
   - `sight blocked`: shot from the actual blocked eye with an x-ray inset showing the hidden target behind the blocker.
   - `visible back face` / `inside out`: shot along the seeing ray with back-facing triangles painted bright magenta.
   - `penetration` / `sunk`: shared depth (no depth reset) so the true cut seam shows, sideways unobstructed camera selection, and automatic translucent fallback if the smaller mesh is swallowed inside the larger one.
   - `detached` / `detached part`: sideways view across the gap (low elevation for vertical gaps), plus dimmed full-assembly context for detached parts.
   - `narrow door`: straight-through doorway framing at chest height.
   - `peer size`: 1:1 scale side-by-side split view against the nearest peer.
   - `floating`: low side view with dimmed assembly context when part of an assembly.
   - `uv patches`: stretched UV triangles painted bright magenta on the suspect mesh.
   - `repeated group`: full context of all repeated members and their neighbours.

6. **Speed**
   - Only renders pictures for grouped rows in the first two sections (18 finding pictures instead of 911 on the 482-mesh scene).
   - Vectorized frustum, near-plane, and off-screen triangle culling in the CPU rasterizer.
   - AABB pre-filtering on surface contact, coplanar, and penetration point tests, plus merged single-pass visibility and back-face raycasting.

7. **Compatibility**
   - Single readable file with MIT header, updated `--help`, identical CLI flags, all existing config keys plus optional `"assemblies"` and `"moving"` (and `"moves against"` relation), and all existing JSON fields plus `assemblies`, `unnamedAdvice`, `groups`, and per-finding `section`, `priority`, `pattern`, `assemblies`, `evidence`.

---

## Planted faults table

### Existing benchmark scenes (`test/broken.glb` and `test/pathbroken.glb`)

All 21 planted faults (22 distinct fault items across the two scenes) stay in the first two sections.

| Fault | Found | Section | Missed |
|---|---|---|---|
| `broken`: `Tin` floating over `Counter` (`rests on`) | Yes (`floating`) | Look first | — |
| `broken`: `Jar` sunk into `Counter` (`rests on`) | Yes (`sunk`) | Look first | — |
| `broken`: `Mug0` wrong size (`scale.z = 2.2`) | Yes (`size range`, `peer size`) | Look first | — |
| `broken`: `Mug1` crossing `Mug2` | Yes (`penetration`, `coplanar`) | Look first | — |
| `broken`: `Mug4` crossing `Jar` | Yes (`penetration`) | Look first | — |
| `broken`: `Text` mirrored (`scale.x = -1`) | Yes (`mirrored text`, `negative scale`) | Look first | — |
| `broken`: `Lamp` detached from `Cord` (`hangs from`) | Yes (`detached`) | Look first | — |
| `broken`: `Print` detached from `Back` (`fixed to`) | Yes (`detached`) | Look first | — |
| `broken`: `Hatch` undeclared float over `Worktop` | Yes (`support unknown`) | Look first | — |
| `broken`: `LostBolt` hidden inside `Island` | Yes (`enclosed`) | Look first | — |
| `broken`: `Copy` exact duplicate of `Tin` | Yes (`duplicate`) | Look first | — |
| `broken`: `Offset` 1.7 mm near duplicate of `Tin` | Yes (`near duplicate`) | Look first | — |
| `broken`: `Skin` coplanar with `Counter` top | Yes (`enclosed`, `coplanar`) | Look first / Probably intended, confirm | — |
| `broken`: `Partition` splits walk area | Yes (`unreachable`) | Look first | — |
| `broken`: `Partition` blocks sight to `Menu` and `Tin` | Yes (`sight blocked` x2) | Look first | — |
| `broken`: `Jamb` + `Island` narrow doorway (0.15 m) | Yes (`narrow door`) | Look first | — |
| `broken`: `Reversed` flipped quad | Yes (`visible back face`, `open edges`) | Look first | — |
| `broken`: `Sugar` / `Spoon` / `Napkin` x3 repeated groups | Yes (`repeated group` x3) | Probably intended, confirm | — |
| `broken`: `Mug3` UV scale 0.08x | Yes (`texel density`) | Look first | — |
| `pathbroken`: `Post2` detached from `Hill` (`embedded`) | Yes (`detached`) | Look first | — |
| `pathbroken`: `Post5` oversized (`scale.x = 3.5`) & crosses `Track` | Yes (`peer size`, `penetration`) | Look first | — |
| `pathbroken`: `RockInside` hidden inside `House` | Yes (`enclosed`) | Look first | — |

### New independent scene (`test/terrace.blend`, built by `build_terrace.py`)

Structure: sloped floor (`SlopeFloor`) + upper deck (`UpperDeck`), Empty-parented table (`DiningTable`), Mesh-parented cabinet (`CabinetBody`), leaf collection assembly (`Bench`), config assembly (`Lantern*`), 4 Blender collection-instanced chairs (`Chair_01..04`), moving door (`SwingDoor`), UV crates (`Crate0..3`), and 7 unnamed meshes (`Cube*`, `Mesh*` -> 2 unnamed clusters).

**Honest first untouched run (`out/terrace_first`) before fixing anything:** 10 of 12 planted faults found in `Look first`; **2 of 12 missed** (documented below). After fixing the two root causes (`point_visible_from_views` ray offset sign and edge-through-face probing in `penetration_depth`), **12 of 12** were found in `Look first` (`out/terrace`).

| Fault | Found (first untouched run) | Section (first run -> after fix) | Missed (honest first-run notes) |
|---|---|---|---|
| 1. `Chair_04` level on 6° slope (legs float 8 cm) | Yes (`floating` x4) | Look first -> Look first | — |
| 2. `TableLeg3` detached from parented `DiningTable` while touching floor | Yes (`detached part`) | Look first -> Look first | — |
| 3. `Vase` closed mesh with inward normals, positive scale (`det = +1`) | Yes (`inside out`, `visible back face`) | Look first -> Look first | — |
| 4. `CabinetTrim` visible coplanar face inside `CabinetBody` assembly | **No** | Missed -> **Look first** | Missed on first run: `point_visible_from_views()` offset the ray endpoint `+normal * 0.0005` in front of the surface, stopping 0.4 mm short of hitting it so `visible` was always `False`. |
| 5. `BenchPlankCopy` exact duplicate inside `Bench` collection | Yes (`duplicate`) | Look first -> Look first | — |
| 6. Moving `SwingDoor` crosses instanced `Chair_02` | Yes (`penetration` x2, moving) | Look first -> Look first | — |
| 7. 0.36 m step between `SlopeFloor` and `UpperDeck` blocks walkability | Yes (`unreachable`, 588 cells) | Look first -> Look first | — |
| 8. `Book` overhanging edge of `TableTop` (`rests on`) | Yes (`missed receiver`) | Look first -> Look first | — |
| 9. `Crate2` single face with 6.7x stretched UVs | Yes (`uv patches`) | Look first -> Look first | — |
| 10. `Planter` + `BenchSupportL` deep crossing in corner | Yes (`penetration` x3) | Look first -> Look first | — |
| 11. `LanternCap` oversized in config assembly `Lantern*` | Yes (`size range`) | Look first -> Look first | — |
| 12. `DividerA` + `DividerB` thin-slab X-crossing (no vertex inside partner) | **No** (demoted to `contact`) | Counts only -> **Look first** | Missed as crossing on first run: all vertices and triangle midpoints lay outside the 4 cm thick partner slab, giving `depth = 0`. Fixed by edge-through-face ray probing in `penetration_depth()`. |

---

## False alarms on good scenes

| Scene + config | Before (findings / pictures) | After (Look first + Confirm / Counts only / pictures) | Notes on remaining rows |
|---|---|---|---|
| `cafe2.glb` + `cafe2.json` | 10 findings / 10 pics | **1 Look first + 0 Confirm** / 9 Counts only / **1 pic** | The 1 `Look first` row is `Text` (`support unknown`), which genuinely sits 7 mm in front of the menu board with no contact. The 9 structural wall/floor contacts moved to `Counts only`. |
| `grove2.glb` + `grove2.json` | 3 findings / 3 pics | **1 Look first + 0 Confirm** / 2 Counts only / **1 pic** | The 1 `Look first` row is `Track + House`, where the 18 m `Track` slab genuinely pierces 20.3 cm right through the house and exits behind it (`grove2/item0000.png`). The two shallow sill grazes (`Hill + Door` 7 mm, `Track + Door` 19 mm) moved to `Counts only`. |
| `cafe2.glb` + `cafe2-all.json` (482 meshes, all parts) | **911 findings / 911 pics** | **6 Look first + 12 Confirm (18 rows total)** / 37 Counts only / **18 pics** | 454 `Detail.*` meshes clustered into 21 unnamed assemblies (118 isolated parts), eliminating 492 internal assembly joints from fault rows. Remaining 18 rows in the first two sections are real geometry questions: 1 unreachable strip behind `Service`, 4 visible z-fighting window mullion pairs (`Detail.245+249`), 6 `DetailLabel` peer-size/float items, 1 floating raindrop group (x21), 1 enclosed raindrop-in-skyline group (x6), and 8 deep unnamed-vs-named crossings (e.g. lampshade over placeholder lamp box, windowsill into `Service`, rafters into `Back`, mug handles into mugs). |

---

## Run times (Blender 4.5, `-t 3`)

| Scene | Before | After | Pictures rendered (before -> after) |
|---|---:|---:|---:|
| `broken.glb` + `broken.json` | 4.70 s | **3.13 s** | 53 -> 32 |
| `pathbroken.glb` + `pathbroken.json` | 2.98 s | **2.13 s** | 8 -> 6 |
| `cafe2.glb` + `cafe2.json` | 3.34 s | **2.69 s** | 10 -> 1 |
| `grove2.glb` + `grove2.json` | 2.67 s | **2.51 s** | 3 -> 1 |
| `cafe2.glb` + `cafe2-all.json` (482 meshes) | 36.08 s | **10.49 s** | 911 -> 18 |
| `terrace.blend` + `terrace.json` (62 meshes) | — | **1.76 s** | — -> 24 |

---

## Limits

- Static geometry only: no physics, animation sweeps, cloth/shader displacement, material transparency/alpha, OCR, or exact navmesh generation.
- Walkability uses axis-aligned world bounding boxes for obstacles and a discrete grid (`--cell`, `--radius`, `--height`, `--step`); rotated thin walls occupy a larger box than their true footprint.
- Visibility and screen size are estimated from sampled triangle midpoints against the provided `eyes` and sampled walk path; faults only visible from other viewpoints or camera angles can be marked unseen, and objects occluded by a broken blocker (such as a misplaced wall) appear unseen until the blocker is fixed.
- Unnamed part clustering merges touching unnamed meshes into one assembly; if two separate objects are left unnamed and happen to touch, their crossing is treated as an internal joint until the parts are named or parented.
- Inside an assembly, deep internal crossings between parts of the same object are treated as normal joints unless they are duplicates, visible coplanar faces, enclosed shells, detached parts, or inside-out meshes.
- Texel density requires UVs and either packed/linked image textures or `"texels"` entries in the config. Text mirroring is only flagged on objects matching `"text"` (default `*Text*`, `*Sign*`).
- Silence is not proof that a scene looks right: the tool cannot judge lighting, art direction, composition, or gameplay readability.

---

## How to use (documentation snippet)

Run `inspect_scene.py` inside a clean background Blender 4.5 session on any exported `.glb`, `.gltf`, or trusted `.blend` file:

```powershell
blender -b --factory-startup --disable-autoexec -t 3 --python-exit-code 1 -P inspect_scene.py -- scene.glb --config scene.json --out review
```

1. **Name or parent parts of each object.** Meshes sharing a parent (Empty or Mesh), a named leaf collection, or a config `"assemblies": {"Stool*": ["StoolSeat*", "StoolLeg*"]}` rule are treated as one object so internal joints do not flood the report. Touching unnamed parts (`Cube.*`, `Mesh.*`, `Detail.*`) are clustered automatically with a reminder to name or parent them.
2. **Declare key relations and views in `--config`.** Add `"relations"` (`rests on`, `fixed to`, `hangs from`, `grows from`, `embedded`, `passes through`, `moves against`), `"moving"` for doors or drawers, `"ranges"` for physical sizes, `"eyes"` and `"targets"` for player sightlines, and `"walk"` for floors, walls, doors, and start position.
3. **Read `review/report.md` from top to bottom.**
   - **Look first**: broken declared relations, floats, blocked routes or sightlines, deep crossings between different objects, duplicates, hidden enclosed shells, wrong sizes, mirrored text, visible z-fighting, and inside-out parts. Every row has one picture of the worst case.
   - **Probably intended, confirm**: lower-confidence overlaps, unnamed floats, or repeated groups to verify once.
   - **Counts only**: undeclared shallow contacts and low-impact items summarized in a table without pictures.
4. **Inspect `review/report.json` for full detail.** Every individual finding and group member is preserved in JSON with its measurable evidence (`visible`, `screen`, `depth_m`, `rel_depth`, `declared_broken`, `moving`). Fix real faults, declare intended joints, and re-run after every round.

## Outdoor revision
- Same counts as before on all six older test files, including the 21 planted faults.
- Headland scene: 61 rows in the first section before; 26 with a description of the place. Four of four faults planted by the builder were found.
- Separate check by a second reviewer with two other faults: a roof pushed 1.5 m sideways and a crate lifted 0.12 m. Both were found (detached downspout and new crossings for the roof, "floating" for the crate). The roof itself was reported through its neighbours, not by name as misplaced.
- Light tools, 17 good views: 67 questions before, 30 after. Repeated independently on two pages: questions about hidden subjects outside the picture and about unmeasured state changes were gone.
- Eleven planted light faults and special cases were found in the end; two were missed in the first run and led to corrected limits, so expect unknown cases to be missed too.
