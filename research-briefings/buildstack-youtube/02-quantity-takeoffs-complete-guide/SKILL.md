---
name: construction-quantity-takeoff
description: Perform a construction quantity takeoff from drawings, specifications, PDFs, CAD or BIM by converting design evidence into a controlled, auditable measurement register. Use when asked to measure quantities, build a bill of quantities/materials, prepare estimating inputs, check an existing takeoff, or extract the method demonstrated in Tim Fairley's Construction Quantity Take-Offs course.
metadata:
  source_video: https://www.youtube.com/watch?v=WqmoxElLuig
  source_title: Construction Quantity Take-Offs – COMPLETE Guide
  extracted_on: 2026-12-29
  extraction_note: Method distilled and corrected; do not copy the video's project-specific quantities.
---

# Construction Quantity Takeoff

## Purpose

Turn construction design information into **objective, auditable quantities** that downstream teams can price, schedule, procure, subcontract, measure or control.

A quantity takeoff answers: **how much physical work is required?** It does **not** answer: what will it cost, how long will it take, or what crew/plant should be used? Those are estimating, scheduling and methodology decisions.

Use this skill for:

- measuring quantities from drawings, PDFs, CAD, BIM or specifications;
- building a measurement register, bill of quantities or bill of materials input;
- checking whether an existing takeoff is complete and internally consistent;
- extracting quantities by discipline: earthworks, trenching, concrete, reinforcement, architectural works, MEP and temporary works;
- converting measured quantities into controlled allowances such as wastage, compaction, laps and terminations.

Do not use this skill to invent dimensions, copy another project's quantities, or present rough ratios as procurement quantities.

---

## Non-negotiable principles

1. **Measurement is not estimating.** Measure physical quantities first. Apply rates, productivity, labour, plant, overhead, risk and margin only in a separate estimating stage.
2. **Purpose controls detail.** A conceptual estimate, detailed estimate, procurement order, subcontract, progress claim and schedule do not need the same breakdown. Define the use before measuring.
3. **Objective before subjective.** Concrete volume, formwork area, pipe length and fixture count are objective. Labour hours, plant hours and crew composition depend on methodology and are not traditional takeoff quantities.
4. **No unproven scale.** Never measure from a PDF or print until the scale has been proven or calibrated against a known dimension.
5. **No uncontrolled revision mix.** Measure from one frozen evidence set. Record every drawing number, revision, date and issue status.
6. **Assumptions are data.** If information is missing, write an explicit assumption with its impact. Never hide it inside a number.
7. **Raw measurements stay separate from derived quantities.** Do not overwrite a measured length with a length already adjusted for wastage or terminations.
8. **Prefer roughly correct and auditable over precisely wrong.** A clean approximation with documented geometry is better than a fragile formula chain nobody can verify.
9. **Automation does not remove responsibility.** AI, auto-count, auto-scale, BIM extraction and table export can all be wrong. A human or checking agent must validate them.
10. **The video's quantities are teaching artifacts.** Never copy its berm, concrete, architecture or MEP totals into real work.

---

## Required input inventory

Before measuring, assemble and freeze:

- drawing set: sheet numbers, titles, revisions, dates, scales, issue status;
- specifications and project-specific measurement rules;
- design reports, basis-of-design documents and methodology statements;
- legends, type codes, finish schedules, door/window schedules, reinforcement notes and service schedules;
- schematics/single-line diagrams plus physical layout drawings;
- BIM/CAD source files if model-based extraction is permitted;
- temporary-works design, logistics plan, safety plan, environmental plan and project schedule when measuring indirect/temporary scope;
- measurement purpose and required output granularity;
- units, rounding rules, waste/allowance policy and required confidence.

If any of these are missing, record the gap. Stop if the gap prevents a meaningful measurement.

---

## Measurement register schema

Use one controlled table/register. Minimum columns:

| Column | Required content |
|---|---|
| `item_id` | Stable row identifier; never reuse after revisions |
| `discipline` | earthworks / concrete / architectural / MEP / temporary / other |
| `system_or_element` | wall type, circuit, pipe service, footing type, joint type, finish code |
| `location` | sheet, grid/axis, room, chainage, level or zone |
| `description` | what is being measured in plain language |
| `spec_or_type` | material, size, grade, finish, service or equipment type |
| `unit` | count, m, m², m³, kg, t, m³/m, etc. |
| `raw_quantity` | measured count/length/area/volume before allowances |
| `dimensions` | source dimensions or measurement components |
| `formula` | derivation used, visible and auditable |
| `allowance_factor` | waste/compaction/termination/lap/rounding factor, if any |
| `final_quantity` | procurement/estimating quantity after documented adjustment |
| `source` | drawing sheet/detail/spec clause/table/model object |
| `scale_or_calibration` | scale used and how it was proven |
| `assumptions` | explicit gaps and approximations |
| `measured_by/date` | accountability |
| `check_status` | unchecked / self-checked / independently checked / accepted |
| `revision` | evidence-set revision or issue identifier |

A bare total without this lineage is not a finished takeoff.

---

## Executable procedure

### 0. Define the decision and tolerance

Write down:

- what decision the quantities support;
- required level of detail;
- acceptable uncertainty;
- rounding and supplier-unit rules;
- whether the output is conceptual, detailed, procurement or contractual.

If this is unclear, ask. Do not guess.

### 1. Freeze the evidence set

Create a document index. Record sheet number, revision, date, title, scale and status. Mark superseded sheets as excluded. If BIM/CAD is used, record file name, version, export date and object/property schema.

**Failure if skipped:** quantities blend multiple revisions and no one can reproduce them.

### 2. Read before measuring

Perform a passive extraction pass:

- title blocks, revision tables, north points, legends and notes;
- general arrangement, sections, elevations, details and schedules;
- specification clauses that change measurement or inclusions;
- implicit construction rules: pour sequence, joints, laps, cover, embedment, access, temporary support;
- service connectivity: what each circuit/system/zone contains;
- missing or contradictory information.

Output an assumption/query register before measuring.

### 3. Build the measurement structure first

Create rows before clicking measurements. Break down by:

- discipline/system;
- material/type/specification;
- location/zone/level/chainage/circuit;
- production or procurement significance;
- finish or construction method.

When uncertain, use more detail rather than less. Detail can be summarized later; missing detail requires remeasurement.

### 4. Prove the measurement scale

For PDF/print measurement:

1. read the printed scale and units;
2. test it against at least one known dimension;
3. calibrate using a reliable dimension if needed;
4. document calibration input, error and affected sheets;
5. use separate viewports/scales when details on one sheet differ;
6. re-check after moving to a new sheet.

Never trust automatic scale detection alone. A wrong scale corrupts every downstream quantity.

### 5. Select the correct measurement technique

| Technique | Use for | Main control |
|---|---|---|
| count | doors, lights, valves, fixtures, equipment | marked count symbols, no double counting |
| linear | pipe, duct, cable, conduit, joints, fencing, drainage | route logic, vertical runs, fittings/terminations |
| area | formwork, paint, tile, vapor barrier, finishes, scaffold face | openings, two faces, slopes, overlaps |
| volume | concrete, excavation, fill, blinding, trench materials | depth, overlap, compaction/swell, geometry |
| weight | reinforcement, structural steel, copper | authoritative unit mass, laps/waste |
| assembly/system | repeated consumables or equipment packages | validated assembly definition and multiplier |
| parametric | early-stage estimate from comparable project | comparability and uncertainty statement |
| model/BIM extraction | classified model objects/properties | model completeness and property audit |

### 6. Measure raw quantities

Measure into the register directly where possible. Keep raw measurements clean:

- count items once and mark or layer them;
- measure routes according to physical installation logic, not just straight plan distance where vertical/routing segments matter;
- measure gross areas before deductions;
- record openings/deductions as separate lines;
- measure irregular geometry in segments or polygons;
- do not silently round while measuring.

### 7. Derive allowances explicitly

Create separate formula columns or rows for:

- wastage;
- compaction/shrinkage/swell;
- laps, splices, hooks and anchorage;
- cable termination allowances;
- supplier-unit rounding;
- construction consumables;
- contingency or risk only if within scope of the quantity exercise.

Example cable derivation:

```text
adjusted cable length = (measured route length + termination allowance end A + termination allowance end B) × (1 + wastage factor)
```

Example from the source course: measured length + 2 m + 2 m, then × 1.05. Treat that as an example pattern, not a universal rule.

### 8. Reconcile before issuing

Perform these checks as a minimum:

- scale/calibration check on every sheet type;
- gross-to-net arithmetic check;
- unit conversion check;
- formula-reference audit;
- opening/deduction audit;
- schematic count versus physical layout count;
- repeated assembly count versus multiplier;
- large-quantity spot remeasurement;
- comparison against sensible ratios or past-project benchmarks, clearly labelled as checks rather than quantities;
- omissions review against the full drawing/schedule/spec inventory.

### 9. Independent review

A second person or agent should check:

- purpose and breakdown fit;
- revision and scale;
- omissions and double counting;
- units and conversions;
- formulas and copied ranges;
- assumptions/exclusions;
- whether final quantities are plausible.

A takeoff is not accepted merely because the spreadsheet calculates.

### 10. Issue and maintain

Issue with:

- evidence-set index;
- measurement register;
- assumptions/exclusions;
- check status;
- revision/date;
- summary by discipline/system/type;
- unresolved queries.

When a revision arrives, compare drawings and update the affected rows, not just the totals.

---

## Discipline recipes

## A. Earthworks

### Inputs

- site layout/alignment and chainage;
- existing ground model/profile;
- finished design surface/profile;
- typical sections;
- topsoil/clearing requirements;
- cut/fill reuse rules;
- compaction, swell and shrinkage assumptions or geotechnical data;
- haul/disposal constraints.

### Measure

- clearing/grubbing footprint area;
- topsoil strip area and/or volume;
- cut volume;
- fill/placement volume;
- spoil/export volume;
- import volume;
- mass haul or quantity × haul distance where required;
- sediment/drainage/control items if in scope.

### Method

- use alignment/chainage and cross-sections for linear civil works;
- use average end-area, grid, surface comparison or 3D model for volume;
- state whether volumes are in-situ, loose or compacted;
- apply swell/shrinkage only after defining the volume basis;
- separate stripping, excavation, placement, compaction and disposal.

### Cautionary lesson from the source video

The berm example catches a decimal error after exporting a table from Bluebeam, but the narration never cleanly rebuilds the geometry. Its final 2,245 m³ fill value is therefore a teaching illustration, not an auditable result. In production, correct the input and recalculate the whole chain.

---

## B. Trenching

### Inputs

- trench profile/cross-section;
- trench length and alignment;
- width/depth by service type;
- bedding, surround, cover, warning tape and backfill specification;
- excavation support, spoil, compaction and reinstatement requirements.

### Measure per metre first

```text
material volume per metre = trench width × layer thickness
```

For the source-course illustration, a 0.6 m wide trench and 0.3 m layer gives:

```text
0.6 × 0.3 = 0.18 m³/m
100 m trench × 0.18 m³/m = 18 m³
```

Measure linear items separately:

```text
warning tape length = number of tape runs × trench length
protective cover length = number of covers across profile × trench length
```

Do not forget excavation, bedding, backfill, compaction, disposal, crossings, thrust blocks, joints, trench support and reinstatement when in scope.

---

## C. Concrete structures

### Quantity families

- vapor barrier / membrane area;
- blinding volume;
- formwork contact area;
- concrete volume;
- number and volume of pours;
- construction/control/expansion joint length;
- reinforcement mass;
- chairs/spacers/consumables where required.

### Formwork

Measure contact surface area by:

- element type;
- face/side;
- height band;
- reuse/type of formwork;
- horizontal versus vertical surfaces.

Deduct or classify openings according to the measurement rule being used. Derive consumables per m² only when the assembly is documented.

### Concrete

```text
volume = length × width × depth
```

For irregular elements, segment them. Record both total volume and placement/pour packaging: a single 50 m³ pour is operationally different from ten 5 m³ pours.

### Joints

Measure linear metres by joint type. Create a joint layout first and count vertical/horizontal runs deliberately. The source video's final values of 1,698 m saw-cut joints and 650 m dowelled joints are internally plausible teaching outputs, not transferable quantities.

### Reinforcement

Use one of two levels:

1. **Ratio/early-stage method**

```text
steel tonnes = concrete volume (m³) × reinforcement ratio (kg/m³) ÷ 1000
```

Use only project-appropriate ratios and label the result conceptual.

2. **Detailed/procurement method**

```text
bar mass = Σ(bar length × bar unit mass)
mesh mass = Σ(mesh area × mesh unit mass)
total mass = bars + mesh + laps + splices + waste/losses as specified
```

Use authoritative unit masses. As one AS/NZS-aligned reference, nominal N12 bar mass is 0.888 kg/m. SL81 square mesh is commonly supplied as a 6.0 m × 2.4 m, 105 kg sheet, equivalent to 7.2917 kg/m² before laps/waste. Verify the actual project standard and supplier table.

---

## D. Architectural works

### Read first

Extract finish/type keys before measuring:

- floor finish codes;
- wall finish/material codes;
- ceiling/roof codes;
- door/window schedules;
- wet-area elevations;
- fixture and equipment schedules.

### Wall workflow

1. measure wall lengths by axis/elevation/type;
2. measure heights by wall segment/type;
3. compute gross wall area;
4. deduct doors, windows and other openings once;
5. allocate net areas to finish types;
6. account for both faces where both are painted/finished;
7. coordinate embedded fixtures with MEP so nothing is omitted or duplicated.

### Worked check from the source course

Bathroom tile height was inferred as window height 1.79 m + 0.10 m = 1.89 m.

```text
tile perimeter = 3.88×2 + 2.00×2 = 11.76 m
tile area = 1.89 × 11.76 = 22.2264 ≈ 22.24 m²
```

If gross wall area is 150.85 m² and both faces are painted except tiled bathroom area:

```text
painting = 2 × 150.85 − 22.24 = 279.46 m²
```

This illustrates why gross-to-net arithmetic must reconcile before issue.

### Other architectural quantities

- floor finish by type and level;
- ceiling finish by type;
- fixture/equipment counts;
- counters/cabinets by length or count as appropriate;
- doors/windows by type/count and associated hardware if in scope.

---

## E. MEP — mechanical, electrical, plumbing and fire

### Read schematics and layouts together

- **Schematic / single-line / table:** connectivity and system hierarchy.
- **Layout:** physical positions and measurable routes.

A distribution-board schedule can act as a schematic even when not drawn as a single-line diagram.

### Mechanical

Measure:

- ductwork and pipe lengths by size/type/material;
- HVAC units, fans, dampers, diffusers/grilles and fittings by count;
- insulation or additional surface/linear quantities where specified.

### Electrical

Measure:

- cable and conduit lengths by circuit/type/size/route;
- outlets, switches, lighting fixtures, distribution boards, metering points and earthing points by count;
- underground ducts and roof/internal routes separately.

Typical derivation:

```text
raw route length
+ termination allowances
× wastage factor
= final cable quantity
```

Validate circuit labels. In the source video the presenter notices incorrect labels; never force mismatched labels into a clean schedule without a query.

### Plumbing / hydraulics

Measure:

- pipe lengths by service, diameter and material;
- fittings, bends, valves and fixtures by count;
- hot-water units and equipment by count/type.

Separate potable/drinking water, hot water, sewer, drainage and rainwater. Pipe colour alone is not enough; read the legend/specification.

### Fire protection

Measure:

- sprinkler pipe length by size/type;
- sprinkler heads, valves, alarms and extinguishers by count;
- wet reticulation separately from dry fire alarm/extinguisher scope.

---

## F. Temporary works, facilities, safety and environment

These quantities often do not appear as permanent geometry. Derive them from methodology and plans.

### Temporary works

Examples: scaffolding, propping/shoring, formwork support, access towers, working pads, temporary drainage.

Inputs: construction methodology, temporary-works design, dimensions, duration, access requirements.

Measure area, volume, count, length or time-based hire quantity as appropriate.

### Site facilities

Examples: crib/lunchrooms, offices, toilets, walkways, laydown, parking, fencing.

Inputs: site logistics plan, peak workforce, site dimensions, schedule and hire duration.

### Safety and environmental

Examples: signage, barriers, fire extinguishers, sediment control, environmental protection equipment.

Inputs: safety management plan, environmental plan, project constraints and site layout.

---

## PDF/Bluebeam-style measurement procedure

When using Bluebeam or an equivalent PDF measurement tool:

1. open the correct drawing revision;
2. read title block, scale, notes and legend;
3. set or calibrate page scale;
4. use appropriate measurement types: length, polylength/perimeter, area, volume, count, cutout;
5. label measurements consistently so they can be grouped/audited;
6. use separate scale viewports for details at different scales;
7. export or copy measurements only after checking units, decimals and scale;
8. paste/link into the register with source references;
9. spot-check exported values because table/export tools can drop decimals or misread text;
10. preserve marked-up files or measurement exports as evidence.

Bluebeam-specific current-context note: the course demonstrates Revu 20 Standard. Bluebeam documentation confirms the measurement concepts, but Revu 20 reached end of support on 2026-07-31 and end of life on 2026-12-31. For new work, verify the supported Revu version and licensing tier.

---

## Spreadsheet implementation rules

- Keep input cells, measured quantities, formulas and final outputs visually distinct.
- Never bury constants inside formulas without labels. Put factors in named/visible cells.
- Use explicit unit conversion rows; never mix mm, m, ft and inches silently.
- Use formulas for totals; do not type totals manually.
- Lock or protect formula columns where possible.
- Add check cells: gross − deductions − net = 0, unit consistency, duplicate item id, missing source.
- Round up to supplier units only at the final procurement step.
- Record the exact rounding rule, e.g. conduit sold in 6 m lengths.
- Keep one row per measurement decision; avoid giant opaque formulas.

---

## Common failure modes

| Failure | Symptom | Required response |
|---|---|---|
| wrong scale | all lengths/areas systematically off | stop, recalibrate, remeasure affected rows |
| mixed revisions | same element measured twice or omitted | freeze evidence set and restart reconciliation |
| unit confusion | m/mm/ft errors, powers-of-ten anomalies | unit audit and conversion table |
| double counting openings | negative or implausibly low net finishes | separate gross and deduction rows |
| count/layout mismatch | schematic count differs from plan count | query design or resolve symbol/scope interpretation |
| silent assumptions | no documented basis for factors | add assumption register or reject quantity |
| auto-count error | repeated symbols missed/misclassified | manual sample count and confidence note |
| table export corruption | decimal or text parsing errors | compare export against source before use |
| false precision | many decimals on rough geometry | round according to evidence and uncertainty |
| copied ratio used as procurement quantity | reinforcement/formwork mismatch | detailed measurement required |
| uncontrolled assembly multiplier | same consumable counted per system and again globally | define assembly boundary |
| missing vertical/routing segments | cables/pipes too short | use sections, risers and installation logic |
| unverified labels | wrong circuit/pipe/finish type | raise query; do not normalize silently |
| numeric chain not reproducible | total cannot be rebuilt from visible inputs | treat as unchecked; remeasure |

---

## Quality gates before issue

A takeoff may not be issued until these are true:

- [ ] measurement purpose and required granularity are written;
- [ ] evidence set is indexed and frozen;
- [ ] drawing scales are proven;
- [ ] assumptions and exclusions are explicit;
- [ ] quantities are broken down by type/system/location sufficiently for the use;
- [ ] raw measurements and allowances are separated;
- [ ] units are consistent and conversions visible;
- [ ] openings/deductions are controlled;
- [ ] counts reconcile between schedules/schematics/layouts where applicable;
- [ ] formulas have been audited;
- [ ] large quantities have been spot-checked;
- [ ] at least one independent review pass is complete;
- [ ] summary totals can be traced back to rows, rows to measurements, and measurements to source sheets;
- [ ] revision, date, measurer and checker are recorded.

---

## Output package

Deliver:

1. measurement register;
2. discipline/system summary;
3. evidence-set index;
4. assumptions and exclusions register;
5. marked-up drawings or measurement exports where available;
6. check notes and unresolved queries;
7. revision-controlled issue copy.

If asked for only a quick takeoff, still provide purpose, units, assumptions and source references. Speed does not excuse untraceable numbers.

---

## What not to do

- Do not copy quantities from the source video or any tutorial into a real project.
- Do not treat a spreadsheet total as evidence if inputs are hidden.
- Do not use parametric reinforcement or production ratios for procurement without detailed measurement.
- Do not trust AI-generated measurements, auto-count or auto-scale without validation.
- Do not silently correct contradictory drawing labels, finish codes or circuit designations.
- Do not price inside the quantity takeoff unless the user explicitly asks for an estimating layer afterwards.
- Do not fabricate missing sections of a drawing set or pretend a rough approximation is exact.

---

## Quick worked examples

### 1. Blinding

```text
measured blinding footprint = 13,611 m²
thickness = 0.05 m
volume = 13,611 × 0.05 = 680.55 m³
```

### 2. Cable adjustment pattern

```text
measured route = 30.0 m
termination allowance = 2 m at each end = 4 m
wastage = 5%
adjusted quantity = (30.0 + 4.0) × 1.05 = 35.7 m
```

### 3. Reinforcement ratio screening check

```text
concrete volume = 131 m³
assumed ratio = 140 kg/m³
estimated steel = 131 × 140 ÷ 1000 = 18.34 t
```

Label this a ratio estimate only. Procurement requires detailed bar/mesh measurement.

### 4. Mesh conversion

```text
SL81 sheet mass = 105 kg
sheet area = 6.0 × 2.4 = 14.4 m²
unit mass = 105 ÷ 14.4 = 7.2917 kg/m²
```

### 5. Wall painting gross-to-net check

```text
gross wall area = 150.85 m²
faces painted = 2
excluded tiled area = 22.24 m²
painting = 150.85 × 2 − 22.24 = 279.46 m²
```

---

## Application blueprint

**Strongest mapping:** this course supplies the auditable quantity register that turns house-plan geometry into a priced estimate. It is the measurement contract between plan/model truth and the owner's pricing pipeline, not a complete pricing or finance system by itself.

Paths below are relative to `Ai apps & Codebase/Real Estate & Development/` unless written as `tools-skills/…`.

- **Estimates from house plans — killer use case.** Feed the register directly into `workflows/06_estimate/CONTEXT.md`: take-off from sheets → compare plan/table/3D lists → supplier price lists → quote intake → `estimate.py check`. Outputs belong in `agents/ceo/work/estimating/houses/<name>/` and `agents/ceo/work/estimating/PRICE-BOOK.csv`. Use local measurement adapters from `04 Assets/Gabriel Immo USA/tools/construction/05_quantities/` (TakeoffCraft/OpenTakeoff) and the catalog rail in `tools-skills/pipelines/architecture.json` stage `estimation` (`openconstruction-erp`, `bidwright`, `ifcopenshell-ifcopenshell`, `qto-buccaneer`, `bonsai-bim`). The video stops at quantities; rates, labour, overhead and margin remain downstream human/company decisions.
- **Floor plans.** Apply the five-step loop from the course — review documents, build the register, choose the measurement tool, measure, review/adjust — inside `workflows/02_plan-to-house/CONTEXT.md` steps 1–5. For external PDFs, write scale calibration evidence before quantities. For internally generated plans, emit the same register from the plan data; never re-measure a raster when the vector/model source exists.
- **3D concept houses.** In the villa pipeline (`04 Assets/Gabriel Immo USA/3d/villa-05-show-v2` and sibling villa folders), houses are data: walls, slabs, roofs, openings, finishes and service runs should carry `element_id`, type, material, dimensions, unit, source parameter and revision. Emit quantities alongside GLB/IFC/house-list generation through Blender Python, BIMCraft `house.txt`, Bonsai/IFC or IfcOpenShell. Openings are deduction objects, not decorative holes. The video informs the quantity decomposition; it does not teach Blender.
- **3D product shop with dropshipped European building materials.** Map counts, sizes, areas and masses into sellable SKUs in `workflows/05_products-3d/CONTEXT.md`, `04 Assets/Gabriel Immo USA/3d/products/batch100/`, and `gabriel-immo/public/models/swap/swap-catalog.json`. Extend product rows with `takeoff_unit`, `pack_size`, `waste_factor`, `rounding_rule`, `sku/model_number`, supplier and lead time. Use `ceil((net_quantity × (1 + waste_factor)) / pack_size)` unless the supplier unit overrides it. Windows/doors become count/type/size line items; tiles, flooring, paint, mesh and facade materials become area/volume-to-pack conversions.
- **Investor numbers — limited upstream mapping only.** Quantity/cost-plan exports may feed construction-cost, duration-risk and contingency inputs in `pipeline/decide/decide.py`, `pipeline/deals/run_deal.py`, `pipeline/underwrite/assumptions.json`, `pipeline/concepts/<parcel>/money-test.json` and later `pipeline/pack/pack.py`. Do not claim NOI, reverse underwriting, IRR or investor-return instruction from this video; those belong to the finance model and future finance-specific training.
- **LA lot search and zoning maps — honest omission.** No direct mapping: the video teaches measurement of issued design documents, not Regrid/QGIS/ZIMAS parcel screening or zoning interpretation. Only after `workflows/01_lots-and-deals` creates a buildable concept can the same register measure that concept's earthworks, floor areas and structure.

**Build order:** freeze the register schema first; build separate PDF-measurement and model-derived adapters; contract-test reconciliation (plan vs schedule vs model); then wire consumers in this order: `06_estimate`, `05_products-3d`, `pipeline/decide`. Do not begin with investor output or dashboard polish before measurement truth is stable.

---

## Agent instructions

When an AI agent executes this skill:

- use current vendor documentation for tool-specific commands;
- never install or license software without user approval;
- never measure from a screenshot when the source drawing is available;
- state when image resolution prevents reliable reading;
- distinguish visual evidence, transcript/narration evidence and independent verification;
- preserve calculations in text or structured files so another agent can audit them;
- ask before making assumptions that materially change procurement or cost;
- if values conflict, report all versions and the reason rather than choosing silently.
