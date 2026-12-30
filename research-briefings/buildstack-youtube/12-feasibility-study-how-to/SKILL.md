---
name: property-feasibility-test-fit-rayon
description: Run a property-development spatial feasibility study from a scaled site plan through massing options, live area schedules, indicative validation layouts, client-ready presentations and underwriting handoff.
---

# Property feasibility test-fit and presentation workflow

Use this skill when a candidate property needs a rapid but auditable answer to: **what plausibly fits, in what configuration, with what gross/net area and use mix, and what evidence should flow into underwriting?**

## Scope discipline

This workflow is **not** a complete investment feasibility study. It produces the spatial/test-fit evidence layer only. It does not prove zoning compliance, market demand, construction cost, financing, schedule, tax, exit value, NOI, residual land value or investment return. Pair it with authoritative due diligence before the spatial work and financial modeling after it.

**Input:** candidate parcel or site plan plus a development/use hypothesis.  
**Output:** scaled base plan, annotated constraints, side-by-side massing/program options, live area/assumption schedule, CSV underwriting handoff and client-ready presentation.  
**Reference environment:** Rayon Design. The concepts transfer to CAD/GIS/BIM tools, but exact commands here are Rayon-specific.

## Prerequisites

- A DWG or PDF site plan with a trustworthy known dimension, ideally survey/cadastral geometry.
- Browser access and a Rayon account, or an equivalent CAD environment.
- Current local zoning/setback/height/parking/access information from authoritative sources.
- A written use-mix and business-case hypothesis.
- External market, cost and finance evidence for underwriting; do not use tutorial placeholder numbers as evidence.
- Time expectation: the source video is 32:18, but a careful first execution is more realistically 2–4 hours excluding legal, market and financial diligence.

## Numbered procedure

### 1. Define the decision brief before drawing

Write down the decision to be made: proceed, investigate, renegotiate or walk. Record the use mix, target buyer/tenant, rough revenue hypothesis, known planning constraints and which evidence must be externally verified.

Keep one compliant baseline and at least one credible upside alternative. The video explicitly frames feasibility as comparing a compliant scheme against other business/upside mixes, not as polishing one preferred diagram.

### 2. Import the site plan

In Rayon, choose import and bring in the DWG or PDF site plan. The demonstrated file is named `sitemap`.

At the import-options step, the narrator leaves these off:

- import hidden layers
- import empty layers
- import blocks/uninstanced-block instances

Keep the import lean unless missing geometry forces a re-import. Inspect the temporary import window before accepting it. Confirm that the correct parcel, roadway, neighboring buildings and useful context are visible.

### 3. Scale before anything else

Use the two-point scale workflow. Click two points across a known element. In the video, the instructor knows a building is roughly 24 m; the measured reference reads **24.71 m**. He keeps meters as the unit and continues.

This is the first kill-gate. Every area, rent/m² assumption, parking/space test and yield number inherits this scale. Verify a second independent dimension whenever possible. If units or the reference dimension are wrong, stop and fix the base before zoning or massing.

### 4. Insert, organize and lock the base

Pick an insertion point. The DWG arrives on an import layer with sublayers preserved; sublayers can be toggled similarly to AutoCAD. Once positioned, lock or block the imported base map so it cannot be accidentally shifted while analysis and test-fit geometry are drawn.

### 5. Run the constraint/opportunity pass

Before designing, mark the fundamentals the video calls out: **slope, access and adjacencies**. It warns that ignoring these early creates expensive problems later.

Translate relevant location facts into hypotheses, not conclusions:

- close to transit → possible rent advantage
- near a tech hub → possible coworking/co-living demand
- tourist area → possible short-term-rental upside

Record what evidence would verify or falsify each hypothesis.

### 6. Trace the site boundary as reusable geometry

Use the polyline tool as one continuous shape around the parcel. Edit vertices afterward as needed. Assign a thick colored stroke and save the style as `site boundary`.

The video notes that stroke appearance is relative to drawing scale; the working site sheet is at **1:200**. If the boundary looks wrong at sheet scale, adjust scale-aware styling rather than redrawing geometry.

### 7. Add standardized site-analysis layers

Use a reusable site-analysis symbol set. The video uses Rayon template/library items and `copy as export`, then pastes the symbols into the project. Include:

- north point
- sun path
- prevailing wind direction
- noise source
- key view
- access route
- transport links
- parking position
- visual barriers/screening

These are graphical annotations, not environmental simulations. Label them as analyst input unless a separate model validates them.

### 8. Set the maximum envelope without pretending it is legal proof

Extract or copy the parcel geometry and rotate it orthogonal to the viewport for easier editing. Preserve the true north orientation for analysis sheets.

The video offsets the plot by **2.5 m** as a buffer/planting strip and treats the inner shape as a maximum envelope. This is an example only. Replace it with the actual setbacks, height, coverage, easements, access and other controlling constraints for the parcel.

### 9. Build at least three massing/program alternatives

Start with simple blocks. Compare alternatives side by side. In the video the variants include:

- maximum-envelope scheme with central core
- rear-building/rear-core arrangement
- notched or U-shaped arrangement with roughly 10 m wings

For each option record the business logic: compliant baseline, residential-heavy upside, mixed-use upside, coworking/public/private mix or whatever fits the project. Do not let presentation polish substitute for comparison.

### 10. Make gross/net/core assumptions explicit

The office example uses:

- **80/20 gross-to-net split** as a planning assumption
- **0.5 m external wall thickness**
- approximately **544 m²** maximum gross internal area
- core/services target around **20%**, rounded to about **110 m²**

The arithmetic reconstruction is `0.20 × 544 = 108.8 m² ≈ 110 m²`. Treat 80/20 and 0.5 m as placeholders until replaced by building-type, code and design evidence.

### 11. Prefer wall-enclosed zones for iterative layouts

Rayon supports two workflows:

1. pure zones/shapes — useful for loose first-pass envelopes
2. wall-enclosed zones — better when layouts will iterate

In the wall workflow, create a simple feasibility wall buildup, set thickness and save the wall style. Draw connected walls. Inside a closed wall network, click to create the zone; the area recognizes the enclosure and updates when walls move.

Current Rayon documentation lists **Z** as the Zones shortcut and **DV** for Zone divider. The video speaks the letter “zed” for zone but does not clearly state the divider shortcut.

If a zone does not fill, inspect the wall network for gaps rather than tracing over the error.

### 12. Use zone dividers for program and tenure logic

Use the zone divider where sub-areas should split without adding a real wall. The video divides:

- core into stair, riser and toilets
- office area into private offices and coworking/lettable areas

Use coordinated color themes: office/use areas in one family, cores in another. Keep legend styles reusable.

### 13. Name every zone with a strict option prefix

The smart-table workflow depends on names. The instructor embeds `Option A`, `Option B` and `Option C` in zone titles so tables can filter alternatives.

Use a stricter convention for real work, for example:

```text
OPT-A | office | workspace-01
OPT-A | circulation | corridor-01
OPT-B | core | stair-lift-01
```

Audit row counts after filtering. Fragile or inconsistent names silently corrupt schedules.

### 14. Build the smart table correctly

Create or insert a table and configure it in this order:

1. Set the source/model-space canvas to the floor plan.
2. In categories, turn off walls, windows and block instances.
3. Keep zones as the area-bearing objects.
4. Filter titles to include the desired option prefix, e.g. `option A`.
5. Add `area` as a column.
6. Click rows/zones both ways to test highlighting.
7. Move one wall and confirm the table updates before trusting totals.

Insert the table beside the drawing and scale/format text appropriately. The raw inserted table in the demo is oversized and overlaps geometry; clean it before client use.

### 15. Group totals and preserve an auditable data handoff

Use `group by → name` to collapse detailed rows into decision-level categories. The spoken example totals are:

- **306 m² office**
- **129 m² circulation**
- **91 m² public space**

The narrator says grouped tables cannot be placed directly in model space, but can be exported as CSV for Google Sheets or Excel. Treat CSV as the underwriting handoff. Do not use screenshots as the system of record.

### 16. Add custom properties as labeled assumptions

The video adds a custom zone property named `rental value` and chooses property type `price`. His intentionally rough example is:

- north-facing units: **€200/m²**
- front-facing units: **€350/m²**

He also adds tenure values such as `co-working` and `let`, then exposes rental value and tenure as columns. Earlier in the zoning chapter he suggests additional custom properties such as the **capacity of each space type** and a **return-on-investment benchmark**.

These are plumbing examples, not market evidence. In real use, add fields such as evidence date, source, confidence, unit basis and scenario name. Never allow placeholder rent numbers to enter investor materials unlabeled.

### 17. Validate scale and usability with indicative furniture

Create a sample furnished floor plan for the preferred option. Use standard blocks for desks, meeting tables, reception, dining, kitchen or other program elements. Rayon’s office-space-planning template includes workspace layouts, meeting rooms, reception desks, kitchens, dining areas and leisure spaces.

Use furniture to test scale, flow and usability. Keep the layout indicative. Do not over-invest in final interior design before massing, access, egress, area mix and planning assumptions are accepted.

### 18. Use AI blocks and visuals only as communication aids

The exact demonstrated AI block prompt is:

```text
sofa for office
```

The caption says the instructor enters `generate product`; current Rayon documentation names the feature **Generate block**. The narrated pipeline is: generate an image, understand it, remove the background, generate object representation, produce top/front/side CAD views and estimate dimensions. Insert the block and adjust line style to match existing drawings.

AI-generated dimensions and geometry are not validated in the video. Measure and correct generated blocks before reuse.

The cover-image prompt is only recoverable from fragmented auto-captions. Intended reconstruction, not exact verbatim:

```text
a five-storey rectilinear office building with exposed floors and vertical glass panels; some timber elements within a setting.
```

Treat generated cover/interior/axonometric imagery as inspirational communication. It is not a design proposal, planning representation or validation of daylight/egress/structure/cost.

### 19. Assemble the feasibility report in paper canvas

Move from model canvas to paper canvas. The demonstrated report skeleton uses A3 pages and evolves into:

1. **Cover** — generated/inspirational image, project title, title block, drawing number, address, site location, author/date/revision
2. **Site analysis** — base plan at 1:200, constraints/opportunities, access and key
3. **Options** — side-by-side massing alternatives, key and area labels
4. **Detailed option + schedule** — refined floor plan, grouped area table, rental-value and tenure columns
5. **Validation/detail** — furniture test-fit, zoomed detail, axonometric/interior-like visual
6. **Rear sheet** — closing/back cover

Use viewports/views into the model. Set the site sheet scale, crop option views and insert the live table. Keep document-control metadata visible.

### 20. Share deliberately and preserve revision control

For collaborators, use Share and invite colleagues by email so they can view, comment and mark up inside Rayon.

For clients, the preferred workflow is publish presentation:

1. Toggle publish presentation.
2. Copy/open the live link.
3. After model/page edits, click update/publish changes.
4. The same URL refreshes to the latest version.

This is operationally strong but weak for revision history. Export or archive milestone PDFs and maintain an external revision log before investor or legal reliance. The video does not mention that current Rayon pricing excludes PDF/DWG/DXF export from the free plan.

## Failure modes and fixes

| Failure mode | Symptom | Fix |
|---|---|---|
| Wrong base scale | Areas and rent/m² outputs inconsistent with survey | Recalibrate from two known points; verify a second dimension; restart zoning if necessary |
| Wrong units | Scale factor off by 10, 100 or 1000 | Correct unit/scale before zone creation; Rayon docs note scale-factor correction can be 1000 or 0.001 depending source units |
| Temporary import window blocked | Import does not open in browser | Allow pop-ups/redirects for Rayon and retry |
| Missing DWG content | Needed layers/blocks absent | Re-import with hidden layers or blocks/instances enabled; compare against source CAD |
| Base shifts during editing | Geometry no longer aligns | Lock import layer and keep analysis/zoning on separate layers |
| Broken wall enclosure | Zone will not fill or area is wrong | Close gaps; inspect wall joins; do not trace a fake overlay |
| Static zones requiring manual rework | Areas fail to update after layout edits | Rebuild iterative options with wall-enclosed zones |
| Inconsistent zone names | Smart-table filter omits/mixes spaces | Enforce `OPT-X | use | room` naming and audit counts |
| Wrong table source | Schedule lists unrelated model content | Re-select correct floor-plan canvas before filtering |
| Grouped table cannot be placed | Table exists but insertion fails | Export CSV or use ungrouped insertion; preserve source linkage |
| Raw table overlaps drawing | Sheet is illegible | Scale text/table, crop columns and format before issue |
| Placeholder rents mistaken for evidence | Investor model inflated or misleading | Replace with sourced market evidence and record source/date/confidence |
| AI block wrong scale/dimensions | Furniture invalidates test fit | Measure, rescale and simplify generated geometry before reuse |
| AI imagery mistaken for design | Stakeholders over-read the visual | Label as inspirational; keep it visually subordinate to evidence |
| Live link quietly changes | Client sees unversioned updates | Maintain revision log and milestone PDF/CSV snapshots |
| Spatial package mistaken for feasibility decision | Capital committed without proof | Add legal/zoning, market, cost, schedule, finance and sensitivity analysis |

## Mistakes to avoid

- Do not begin with massing before confirming scale and base geometry.
- Do not treat sun/wind/noise diagrams as simulations unless a separate model produced them.
- Do not assume the 2.5 m buffer, 80/20 split or 0.5 m wall applies to your project.
- Do not present one option; compare credible alternatives.
- Do not let table numbers become detached from source geometry.
- Do not use “over 10,000 blocks” as a verified product fact; official Rayon pages are inconsistent about library size.
- Do not imply that a polished client presentation equals feasibility approval.
- Do not rely on generated images or blocks without dimensional and editorial review.

## Blueprint — how we apply this

| Application area | Exact use |
|---|---|
| LA lot search and zoning maps | After parcel evidence is assembled in the EcoVillage-map atlas/County Record and Regrid/QGIS screening, use this workflow to create the scaled test-fit exhibit. Authoritative zoning still comes from ZIMAS/LAMC or the correct city/county source, never from the drawing itself. |
| Investor numbers | Export smart-table CSV and feed gross/net area, use mix, capacity, rental assumptions and tenure mix into the financial model. The external model must add market evidence, cost, financing, time, tax, NOI and residual land value. |
| Floor plans | Use wall-enclosed zones, core placement, zone dividers and strict option naming as the standard for editable plan generation. Geometry and area schedule must reconcile. |
| Estimates from house plans | Use the area/zone schedule as structured input to quantity takeoff. Add measurements, assemblies, unit costs, waste, labor and contingency externally. |
| 3D concept houses | Use the option comparison and presentation imagery as a constraint/brief package for Blender/Bonsai concept modeling. Rebuild geometry; do not treat AI imagery as BIM or design truth. |
| 3D product shop/configurator | Omit. This workflow has no meaningful bearing on product configurators or dropshipped building-material assets. |

## Quality gate before sharing

- [ ] Base plan scaled and second dimension verified
- [ ] Base layer locked
- [ ] Constraints/opportunities labeled as evidence or hypothesis
- [ ] At least three options compared
- [ ] Gross/net/core assumptions explicit
- [ ] Zone names follow strict convention
- [ ] Smart-table source/category/filter audited
- [ ] One wall moved and table update observed
- [ ] CSV exported with option names and units
- [ ] Placeholder assumptions labeled with source/date/confidence
- [ ] Furniture/visuals labeled indicative
- [ ] Sheets carry project, address, author, date and revision metadata
- [ ] Live-link update/revision policy decided
- [ ] Legal, market, cost and finance diligence routed to the correct next workflow
