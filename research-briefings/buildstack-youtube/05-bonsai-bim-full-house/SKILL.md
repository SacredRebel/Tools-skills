---
name: bonsai-ifc-core-shell-house
description: Model a small house core shell in Bonsai BIM inside Blender as native IFC4X3, using simplified DXF references, type-first planning, spatial-container discipline, editable excavation/opening voids, parametric doors/windows and a parametric roof. Use when a concept or plan must become an auditable IFC core model rather than geometry-only massing.
---

# Bonsai IFC Core-Shell House Skill

Derived from BIMvoice video `JE4Y8sgS9Dk` (“modeling a full house in Bonsai BIM from scratch”), but corrected and hardened. The video ends at a roofed core shell; this skill does **not** claim to produce a complete house, construction documents, finishes, stairs, cost estimate or IFC delivery package.

## When to use

Use this when you need to:

- Convert simplified plan/reference geometry into a semantic IFC4X3 core shell.
- Learn or audit the Bonsai workflow for terrain, excavation, footings, foundation walls, slabs, walls, openings, doors, windows and roof.
- Create reusable wall/slab/door/window types and keep objects correctly contained in an IFC spatial tree.
- Diagnose wrong-container, type-duplication, wall-opening, tessellation or gross/net-quantity failures.

Do **not** use it when:

- You only need fast concept massing or rendering geometry; use the concept/modeling pipeline instead.
- You need production construction documentation, stairs, finishes, beams/columns or detailed IFC export settings; those are outside the source lesson.
- You need exact instructions for a different Bonsai/Blender version without checking current docs.

## Prerequisites

1. Blender plus a compatible Bonsai BIM installation. The exact versions in the source video are **not verified**; check current compatibility before installation.
2. Blender’s DXF importer enabled. It imports DXF, not DWG.
3. QCAD, LibreCAD or another 2D CAD tool if references need cleanup.
4. Basic Blender navigation: viewport controls, object/edit modes, axis-constrained movement.
5. A simplified DXF reference set: plan, elevations/sections, foundation outline, roof outline, opening control lines.
6. A written element/type table with at least: element, IFC class, type name, material/layer, thickness, height/width/sill, storey/container and expected quantity.
7. A written storey/elevation contract. Do not copy the video’s unresolved roof-level inconsistency.

## Demonstrated reference values

Use these as the tutorial’s test data, not universal design values:

| Item | Demonstrated value |
|---|---|
| IFC schema | IFC4X3 |
| Storeys | F1 ≈ −0.90 m, G1 = 0, S1 = 2.90 m; roof reference must be explicitly decided |
| Terrain | Z = −0.30 m relative to finished ground-floor zero |
| Excavation | IfcEarthworksCut, predefined type BASE_EXCAVATION |
| Strip footing | 0.50 m thick, horizontal-layer representation |
| Foundation walls | 0.20 m thick, 0.70 m high, solid concrete, centered on footings |
| Base slab | 0.20 m thick, horizontal layers, base-slab/slab-on-grade semantics |
| External walls | approx. 200 mm hollow/CMU, height 2.70 m |
| Upper floor slab | 0.20 m, distinct floor type `SLB 200F`, elevation 2.90 m |
| Partitions | approx. 150 mm vertical-layer walls, height around 2.70 m |
| Door D01 | approx. 2.0 × 2.2 m; exact swing/panel configuration uncertain |
| Door D2 | 1.0 × 2.2 m |
| Door D03 | approx. 0.95 × 2.1 m |
| Window W1 | sliding, 2.0 × 1.2 m, 1.0 m mullion/vertical offset, 1.0 m sill |
| Second window | single-panel, width approx. 1.2 m; height not verified |
| Roof | parametric, 30° slope, editable footprint/gable controls |

## Spoken arithmetic, reconstructed cautiously

- Upper slab/storey level: `2.7 + 0.2 = 2.9 m`. The caption is garbled as “2.7 + 22.9”, but the reconstruction is supported by the stated wall height, slab thickness and later manual elevation.
- W1 mullion/vertical offset: `2.0 m / 2 = 1.0 m`. The caption is garbled, but the coherent reading is half of the 2 m window width; the instructor notes arithmetic can be typed into the field.

## Procedure

### 1. Freeze references and semantics before opening Blender

- Simplify the drawings to only what the modeler needs.
- Export references as DXF, not DWG.
- Write the element/type table.
- Write the storey/elevation contract and decide exactly what roof level means.

Failure prevented: improvising types/containers/elevations mid-model.

### 2. Create the IFC project and spatial skeleton

1. Create a new IFC4X3 project in Bonsai.
2. Use metric units; select kilograms/time units if quantity/scheduling data matter.
3. Create storeys/containers before geometry: F1, G1, S1 and the roof container.
4. Save immediately with **Save IFC Project / Ctrl+S**.

Important: the `.ifc` is the BIM source of truth. The `.blend` file is not the authoritative model.

### 3. Import reference DXF into controlled collections

1. Select the target collection first.
2. Enable Blender’s AutoCAD DXF import extension if needed.
3. Use `File → Import → AutoCAD DXF`.
4. Separate or control plan/elevation/section references through collections.
5. Use numpad 7 for top view and numpad 1 for front view.
6. Convert only stable, reusable drawing curves into IFC annotation/control-line elements.

Do not leave every imported curve visible all the time; reference clutter causes snapping and container mistakes.

### 4. Create terrain at the correct reference elevation

1. Use the add-element/class search rather than the wall/slab toolbar.
2. Search for the terrain/geographic element.
3. Use a horizontal-layer representation.
4. Place it approximately using axis constraints.
5. Open the `N` panel and numerically correct Z to the contract value (−0.30 m in the tutorial).

### 5. Create an excavation as an IFC feature subtraction

1. Create/select helper geometry only if needed.
2. Select/associate the terrain being cut.
3. Add a feature element: `IfcEarthworksCut`.
4. Set predefined type `BASE_EXCAVATION`.
5. Try the stable tessellation path; if `Tessellation From Object` errors, use a custom representation rather than fighting the failure indefinitely.
6. Press `Alt+O` to visualize the void object.
7. Edit the void boundary as geometry for irregular excavation shapes.
8. Calculate/record quantity, then independently audit it.

The excavation is a void/feature subtraction, not a solid lump of soil.

### 6. Build type-driven strip footings

1. Create a footing type with horizontal layers.
2. In nested layer editing, set the concrete layer thickness (0.50 m in the tutorial), save the inner layer edit, then save the outer layer set.
3. Confirm F1/foundation is the active/default container.
4. Place footing geometry at foundation elevation.
5. Enter horizontal-layer editing.
6. Use `Shift+right-click` to place the 3D cursor and the void/cut tools for inner rectangular void loops.
7. Duplicate void loops with `Shift+D` plus `X`/`Y`; move/adjust with `G` plus axis keys.
8. Commit representation edits before switching context.

Audit: if gross volume and net volume are equal despite inner voids, do not trust the quantity without independent verification.

### 7. Model foundation walls with controlled snapping and joints

1. Create a vertical-layer foundation-wall type.
2. Correct default layer thickness to the design thickness (0.20 m in the tutorial).
3. Set height and center/offset behavior before batch placement.
4. Confirm F1 as default container.
5. Add with the wall-tool Add button or `Shift+A`.
6. Duplicate with `Shift+D` plus axis key.
7. During a move use `G`, then `B` to choose a snap base; use `A` repeatedly to mark and average snap targets.
8. Test `Shift+Y` mitre in your version if appearance requires it. In the source video it fails; the fallback is a straight/extended joint using `Shift+E`-type wall operations.
9. Document the appearance-versus-quantity tradeoff if choosing straight joints.

### 8. Assign materials and styles at type level

1. Create the material once.
2. Create/assign the surface/style once.
3. Select the element **type**, not individual instances.
4. Assign material there.
5. In production, load types/materials/profiles/thicknesses from a template instead of recreating them per project.

### 9. Create the base slab and perimeter walls

1. Create a horizontal-layer slab type, 0.20 m thick in the tutorial.
2. Treat it semantically as a base slab / slab-on-grade, not a normal upper floor.
3. Correct its origin/top elevation numerically using the `N` panel.
4. Duplicate/create the correct external-wall type (approx. 200 mm hollow/CMU in the tutorial).
5. Activate the correct wall type/tool.
6. Select the slab.
7. Press `Shift+A` to semi-automatically generate perimeter walls.
8. Immediately inspect container, elevation and height. In the video the first generation lands in the wrong foundation container/elevation.
9. If the non-shortcut “add walls around” button cannot be found, use the verified `Shift+A` workflow rather than inventing menu paths.

### 10. Create an upper floor with correct semantics

1. Do not reuse the base-slab type as a floor type.
2. Duplicate the slab type only after checking type-duplication behavior.
3. Rename it cleanly (`SLB 200F` in the tutorial).
4. Change predefined type from base slab to floor.
5. Use Copy to Container for the target storey, then manually audit placement.
6. Correct the copied slab elevation numerically (2.90 m in the tutorial).

Copy to Container is a starting operation, not proof of correct placement.

### 11. Align the whole model deliberately

1. Select the house elements.
2. Press `G` to move.
3. Press `B` and choose a meaningful reference corner as snap base.
4. During the transform, use `Shift+Z` to constrain movement to the XY plane.
5. Release only after checking alignment against the reference/origin.

Caution: `Shift+Z` is context-dependent; elsewhere it may be a viewport wireframe toggle.

### 12. Place partitions after structural QA

1. Confirm the external shell, slab and storey containers first.
2. Create the partition-wall type (approx. 150 mm vertical layer in the tutorial).
3. Rename duplicated types immediately; the video shows an erroneous inherited `SLB` prefix.
4. Set G1 as the active/default container.
5. Place/duplicate partitions using center/grid references, `G`, `B`, axis constraints, `Shift+D` and wall-tool-context `Shift+R` rotation where needed.
6. Inspect every run before moving on.

### 13. Insert parametric doors

1. Create door types parametrically; do not hand-model fake door leaves.
2. Set overall width/height and panel/swing parameters in the type.
3. Select correct type and intended host wall.
4. Insert with Add/`Shift+A`.
5. Slide along the wall with `G` + `X`/`Y`.
6. Trust the white opening/reference line more than the blue ghost.
7. Select the wall and press `Shift+G` to regenerate geometry/opening.
8. Verify actual clear opening and host after regeneration.

Tutorial values: D01 approx. 2.0 × 2.2 m; D2 1.0 × 2.2 m; D03 approx. 0.95 × 2.1 m.

### 14. Create unfilled openings as editable void objects

1. Select the host wall.
2. Place the 3D cursor with `Shift+right-click`.
3. Use the wall tool’s Add Void operation (`Shift+O` in current docs; exact recorded key is not certain).
4. Press `Alt+O` to visualize the void.
5. Edit the void object through the IFC item/edit workflow using axis-constrained/numeric moves.
6. Commit the void.

Never represent openings as visually separated fake gaps when the IFC model needs a semantic opening/void.

### 15. Insert parametric windows

1. Create the window type parametrically.
2. Set width, height, panel type, mullion/vertical offset and sill/elevation before insertion.
3. Tutorial W1: sliding, 2.0 × 1.2 m, 1 m mullion/offset, 1 m sill.
4. Insert into the intended host wall.
5. If host selection chooses the wrong wall, snap to the top border/edge of the intended wall or delete and retry.
6. Move with `G` + axis and regenerate host geometry with `Shift+G`.
7. After duplicating a window type, immediately test whether edits affect the original. If they do, discard the duplicate and create a clean new type.

### 16. Create the roof parametrically

1. Read the roof footprint/outline from the dashed reference layer.
2. Long-press the slab toolbar button to expose the roof/stair flyout; a single click may not expose it.
3. Create a parametric roof type.
4. Set slope (30° in the tutorial) and gable/footprint parameters.
5. Place/Add the roof.
6. Assign it to the correct roof container immediately.
7. Move vertically with `G` + `Z` if needed.
8. Enter the parametric/edit workflow and adjust control outline edges with `G` + `X`/`Y`.
9. Extend/cut final walls using the externally verified `Shift+E` operation where appropriate.

Treat exact roof control labels as version-sensitive unless verified in your installed UI.

## Failure modes and fixes

| Failure | Fix |
|---|---|
| Object appears in wrong storey/container | Stop; set correct active/default container; move object through Spatial Container / Object Information; refresh spatial decomposition tree |
| `Tessellation From Object` errors | Use custom representation, then inspect void and quantity manually |
| Reassignment operation throws error | Retry through Object Information, refresh tree, save, inspect result; do not assume first failure means impossible |
| Snapping picks wrong point | Restart transform, use `B` for snap base and `A` to average marks; use orthographic view and axis constraints |
| First wall offset wrong | Correct center/offset-wall behavior before batch duplication |
| `Shift+Y` mitre fails | Use straight/extended joint fallback; record version issue; do not keep clicking blindly |
| Semi-automatic walls wrong elevation/container | Delete/regenerate after correcting default container and wall height; inspect before continuing |
| Non-shortcut button missing | Use documented/demonstrated shortcut operation; note version drift |
| Copy to Container misplaces object | Treat copy as draft; manually correct container/type/elevation |
| Type duplication/selection appears to affect original | Discard the suspect duplicate, create a clean type, test independence immediately; exact mechanism is not proven |
| Blue door/window ghost misleading | Use white opening/reference line and regenerate host with `Shift+G` |
| Window selects wrong host wall | Snap to intended wall top border/edge or delete and retry |
| Gross/net quantities equal when they should differ | Stop estimating; independently calculate/cross-check before use |
| Experimental container icons fail | Disable them; use established spatial decomposition controls and `Alt+H` unhide |
| Crash risk | Save IFC after each meaningful semantic operation |

## Mistakes to avoid

- Do not treat the video’s “full house” title as scope truth. It ends at a core shell.
- Do not copy the unresolved roof/storey elevation inconsistency.
- Do not model before writing the type/element plan.
- Do not import DWG directly into Blender’s DXF importer.
- Do not assign materials instance-by-instance as the main method.
- Do not trust quantity output merely because it appears in a panel.
- Do not assume a duplicated type is independent.
- Do not trust blue insertion ghosts without checking host/opening regeneration.
- Do not rely on experimental container hide/show/isolate icons.
- Do not save only `.blend`; save the IFC model.

## QA gate before calling the core shell complete

- [ ] Spatial tree contains the expected project/site/building/storey hierarchy.
- [ ] Every footing, wall, slab, opening object and roof is in the intended container.
- [ ] Storey elevations match the written contract and roof reference is unambiguous.
- [ ] Type names are clean; no inherited `SLB`/wrong prefixes or accidental linked duplicates.
- [ ] Materials/styles are assigned at type level.
- [ ] Doors/windows are hosted correctly and wall openings regenerate.
- [ ] Excavation and unfilled openings are editable IFC voids, not visual fake gaps.
- [ ] Roof slope/footprint/container are correct.
- [ ] Gross/net quantities are plausible and independently audited.
- [ ] IFC project saves cleanly; errors are fixed or explicitly logged.

## Application blueprint

- **3D concept houses:** use this as the BIM-corrective semantic layer alongside `Real Estate & Development/04 Assets/Gabriel Immo USA/3d/concept-gen`, whose fast GLB/sheets/quantities output is concept geometry rather than native IFC truth.
- **Floor plans:** use simplified DXF/control lines and a type table as an input contract in `Real Estate & Development/workflows/02_plan-to-house`, especially before the BIMCraft/`house.txt` modeling step; local BIMCraft proof lives in `04 Assets/Gabriel Immo USA/bimcraft-test`.
- **Estimates:** feed only audited excavation/footing/slab/wall quantities into `workflows/06_estimate`; cross-check IFC output before it becomes an estimate row or quote line.
- **Product shop:** convert supplier doors/windows/materials into reusable parametric IFC types with real dimensions, sill/mullion parameters, host constraints and materials; connect this thinking to `workflows/05_products-3d` and `swap-catalog.json` rather than generic geometry.
- **LA lots:** use terrain/excavation semantics only after `workflows/01_lots-and-deals` selects a viable parcel; zoning and entitlement remain in ZIMAS/`pipeline/decide` and human review.
- **Investor numbers:** no direct mapping in the source lesson; use quantities as inputs elsewhere, but do not pretend finance was taught.

## Provenance and uncertainty

- Source video: https://www.youtube.com/watch?v=JE4Y8sgS9Dk
- Creator/channel: BIMvoice; host Petru Conduraru; modeler Stefano Verugi.
- Evidence: complete auto-caption transcript (1,773 snippets / 11,774 verbatim-stream lexical tokens / 11,957 raw whitespace tokens / 11,748 marker-stripped lexical tokens), 519 storyboard frames, 20 enlarged evidence frames, thumbnail and external documentation.
- Exact Blender/Bonsai versions in the recording are not verified. Release chronology makes a Bonsai 0.8.x/0.8.5-era build plausible for June 2026, because 0.8.5 was released in April 2026 and 0.9.0 only in autumn 2026; do not treat that as exact proof.
- `Shift+E` for wall extension is explicitly spoken around 1:35–1:36 and externally documented; exact junction behavior can still vary by Bonsai version.
- Exact roof-control labels, some horizontal-layer commit keystrokes, exact door swing/panel configuration and second-window height remain not verified.
