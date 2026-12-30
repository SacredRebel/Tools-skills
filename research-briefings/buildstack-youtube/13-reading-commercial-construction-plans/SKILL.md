---
name: construction-plan-set-reading
description: Read a construction plan set as a controlled web of sheets, legends, keynotes, schedules, details, revisions, specifications and MEP systems before modeling, measuring or estimating. Use when asked to interpret architectural/commercial/residential drawings, extract scope from plans, prepare a plan-to-3D handoff, or audit whether a plan set is complete enough for takeoff.
metadata:
  source_video: https://www.youtube.com/watch?v=hftCbMzQm9w
  source_title: "How to Read Commercial Construction Plans: A Beginners Guide"
  source_creator: Jesse Lane
  extracted_on: 2026-12-29
  extraction_note: Method distilled from the video and hardened with execution controls the video omits, especially scale/revision discipline.
---

# Construction Plan-Set Reading

## Purpose

Turn a construction plan set into a **reproducible reading dossier** that another agent or human can use for floor-plan generation, BIM/3D modeling, quantity takeoff, estimating, coordination questions or design review.

The central habit is simple:

> **A plan symbol is usually a pointer, not the answer.** Chase every keynote, wall-type letter, schedule code, detail bubble, revision marker and equipment tag to the sheet, legend, schedule, detail, specification or shop drawing that defines it.

Use this skill when:

- receiving a house, tenant-improvement, commercial, renovation or multifamily plan set;
- preparing a plan-to-3D or plan-to-BIM handoff;
- preparing evidence for quantity takeoff or an estimate;
- checking whether scope is hidden in notes, details, schedules or MEP sheets;
- comparing demolition versus proposed work;
- auditing whether a plan set is complete enough to price or model.

Do **not** use this skill to invent dimensions, guess scale, treat a keynote as self-explanatory, or price directly from a pretty floor plan.

---

## Non-negotiable principles

1. **Frozen evidence first.** Record sheet number, title, revision, date and issue status. Never mix revisions unknowingly.
2. **Scale before measurement.** The source video never teaches scale; execution cannot proceed without it. Confirm printed scale/graphic scale and calibrate PDFs against a reliable dimension. Prefer written dimensions over scaling.
3. **Read the picture before the text, then read the text anyway.** Geometry tells layout; notes and schedules often control actual scope.
4. **No orphan symbols.** Every keynote, type code, detail reference, schedule mark and equipment tag must resolve to a target or be logged as unresolved.
5. **Demolition and proposed are different states.** Do not merge them. Existing, remain, remove, protect and new work must stay distinct.
6. **RCP is not electrical.** Reflected ceiling plans coordinate ceiling systems, lights and air devices; electrical sheets carry power/circuiting/panels.
7. **Drawings and specifications answer different questions.** Drawings primarily locate and quantify; specifications primarily define quality, products, execution and requirements. Read both when both exist.
8. **Shop drawings are fabrication evidence.** Approved shop drawings can be more exact than design intent for millwork, windows, steel, trusses and fabricated components.
9. **MEP is a coordination system, not three isolated trades.** Equipment capacity, electrical power, duct/pipe routing, ceiling type, structure and access must fit together.
10. **Commercial conventions do not automatically equal residential requirements.** Transfer the reading method, not every occupancy/ADA/fire/RTU requirement.
11. **Missing information is data.** Record it as an open question/assumption. Never silently fill it in.
12. **The output must be reusable.** A summary essay is not enough; produce registers/tables another step can consume.

---

## Required inputs

Minimum:

- complete PDF or printed drawing set;
- sheet index or enough sheets to build one;
- permission/context for the project type and jurisdiction;
- PDF viewer with zoom/search or rasterized sheet images;
- a spreadsheet/table/document for the reading dossier.

If available:

- specifications/project manual;
- approved or review-stage shop drawings;
- structural/civil/MEP consultant sets;
- addenda, ASIs, RFIs and revision/issue history;
- CAD/BIM files;
- existing-condition photos, field measurements or laser scan;
- local code/accessibility/fire requirements or a design professional's guidance.

Do not proceed to measurement if the only available artifact is a screenshot or low-resolution image without scale or dimensions.

---

## Output schema: the plan-reading dossier

Produce these tables/registers. Adapt names to the project, but keep the lineage.

### 1. Sheet index

| field | content |
|---|---|
| `sheet_id` | exact sheet number, e.g. A2.1, A4.2, E1, P1 |
| `pdf_page` | physical/PDF page |
| `title` | exact sheet title |
| `discipline` | general/civil/architectural/structural/plumbing/mechanical/electrical/fire/low-voltage/other |
| `revision/date/status` | latest revision, issue date, permit/construction/shop/status |
| `scale` | written scale, graphic scale, NTS/no-scale, or unverified |
| `read_status` | unread/pass-read/extracted/checked |
| `notes` | missing, duplicate, superseded or unclear evidence |

### 2. Convention/legend register

Capture abbreviations, keynote shapes, wall-type letters, hatch meanings, line types, equipment tags, finish codes, detail/elevation/section symbols and revision symbols. Always record the sheet on which the definition appears.

### 3. Scope register

| field | content |
|---|---|
| `scope_id` | stable row id |
| `state` | existing / remain / demolish / protect / new / relocate / verify |
| `location` | room/grid/sheet/detail |
| `system` | wall, door, window, ceiling, finish, plumbing, HVAC, electrical, millwork, equipment |
| `description` | exact scope in project language |
| `source` | keynote/detail/schedule/spec/shop-drawing reference |
| `quantity_hint` | count/length/area only if explicit; do not measure yet |
| `open_question` | missing/conflicting/unverified item |

### 4. Schedule tables

Normalize room finish, door/frame, hardware, window, equipment and mechanical/electrical schedules. Never flatten away the mark/type because that is what links the schedule back to plan symbols.

### 5. Cross-reference log

For every detail/section/elevation/spec/shop-drawing reference: source sheet, target sheet, target detail, viewing direction, status resolved/unresolved, and what the target changes.

### 6. Coordination/RFI register

Conflicts, missing sheets, mismatched schedules, unclear dimensions, unverified scale, required substitutions, utility mismatches, structural concerns, accessibility/egress questions and owner/designer decisions needed.

---

## Executable procedure

### 1. Freeze the evidence set

1. Inventory every file and sheet.
2. Record sheet number, title, revision, date, status and PDF page in the sheet index.
3. Mark superseded sheets as excluded.
4. If only partial disciplines are present, write `not provided` for the missing discipline. Do not infer that no work exists merely because no sheet was provided.

**Failure mode:** mixed revisions or missing sheets.  
**Fix:** stop and ask for the current complete set; if forced to continue, label every output preliminary and revision-uncontrolled.

### 2. Read cover/title/index first

Extract:

- project name/address/location;
- owner, architect, engineers, contractor and contact blocks;
- drawing index;
- abbreviations;
- general notes;
- code summary, occupancy, construction type, wind/seismic or jurisdiction notes where present;
- location/vicinity/site orientation information.

The video demonstrates this at the start of the iPhone-repair and office build-out sets. The point is not trivia: the cover establishes what the set is, who authored it and what project-wide rules govern interpretation.

**Failure mode:** diving into a floor plan and missing a general note that changes scope.  
**Fix:** no geometry extraction until cover/general notes have been pass-read.

### 3. Build the conventions register before interpreting graphics

Read legends and abbreviation tables. Capture the meanings of:

- keynote numbers and shapes;
- wall-type letters;
- hatch patterns;
- dashed/solid demolition graphics;
- finish/paint codes such as PNT-1;
- door/window/equipment marks;
- detail, section and elevation bubbles;
- revision clouds and revision triangles;
- discipline prefixes such as A/M/E/P;
- project-specific acronyms.

Video-taught examples:

- `VIF` = verify in field;
- `GWB` = gypsum wallboard/drywall/sheetrock;
- `ACT` = acoustical ceiling tile;
- `RCP` = reflected ceiling plan;
- `TYP` = typical;
- `OC` = on center;
- `MEP` = mechanical/electrical/plumbing;
- `VE` = value engineering;
- `RTU` = rooftop unit;
- `DTM` = direct-to-metal, in the video's exposed-bar-joist context.

**Failure mode:** assuming a hatch or keyed shape has a universal meaning.  
**Fix:** use the project legend. The video shows circular, square and hexagonal keynotes in different sets; shape is not the lesson, lookup is.

### 4. Orient site, civil and life-safety constraints

Read site/location/vicinity and life-safety sheets before interiors:

1. identify the exact lot, building, tenant suite or work area;
2. extract occupancy/use and construction-type notes;
3. trace egress paths and travel distances;
4. capture exit signs, emergency/egress lighting, extinguishers, strobes/horn strobes, fire-alarm notes;
5. capture accessibility/ADA scope where applicable;
6. read civil grading/drainage/utilities if present — the source video names civil but does not show it.

Commercial warning from the video: an office layout had to be adjusted after fire-marshal comments because egress travel/hallway geometry did not work. Treat egress as design control, not decoration.

**Failure mode:** treating a site/life-safety sheet as zoning or permit proof.  
**Fix:** it is design evidence only. Zoning/legal compliance must come from authoritative zoning/code sources or professionals.

### 5. Read demolition before proposed work

For every demolition sheet:

1. classify items as existing/remain/remove/protect/reuse;
2. follow each demolition keynote to the legend;
3. decode dashed, hatched and solid graphics using the project legend;
4. capture selective demolition constraints such as “carefully remove,” “cap existing,” “soffit to remain,” or salvage/reuse instructions;
5. capture hiddenenabling work: sawcut, trench, cap utilities, patch, repair, temporary support.

Video examples:

- carefully remove portions of concrete slab to cap existing plumbing below slab;
- trenching for power to a cash wrap;
- remove partitions/doors/cabinets while specific soffits remain;
- hatched demolition indicates removal while solid items stay.

**Failure mode:** reading only the proposed floor plan and missing removal/protection cost.  
**Fix:** produce a demolition scope register before extracting new work.

### 6. Compare proposed floor plan against demolition

Move room by room or zone by zone:

1. match the same area in demolition and proposed plans;
2. mark what is new, existing-to-remain, relocated or removed;
3. identify new walls versus existing walls using the set's hatch/line legend;
4. extract room names, door/window openings, fixtures, equipment and major dimensions;
5. capture notes about under-slab conduit, plumbing trenching, patching and repair;
6. record specialty equipment and dedicated power requirements.

In the doctor's office example, sanitary lines were sawcut/trenched through the slab while supply lines could run in ceiling/walls. The instructor warns never to forget termite treatment of exposed dirt before re-pouring concrete; verify local practice, but do not omit soil treatment/backfill/repair scope blindly.

**Failure mode:** treating graphic wall thickness as dimensional truth.  
**Fix:** use written dimensions/details/scale-verified measurements; plan graphics alone are not enough.

### 7. Decode every wall type and rated assembly

For each letter or wall tag:

1. find the wall-type legend;
2. extract stud/framing material, size, gauge and spacing;
3. extract board layers, thickness and sides;
4. extract insulation, bracing, fire caulking, height and termination above ceiling/at structure;
5. extract acoustic/fire/thermal/moisture requirements;
6. chase UL/fire-assembly references where present.

Video examples include:

- non-rated metal-stud partition extending above ACT and braced to structure;
- existing one-hour fire-rated tenant separation with UL documentation;
- firewall infill to six inches above grid with fire caulking/insulation/drywall as required.

**Failure mode:** assuming all walls are the same thickness/assembly.  
**Fix:** model and count each wall type separately. If a UL assembly number is referenced, retrieve/read the exact assembly rather than guessing.

### 8. Read floor-plan scope beyond architecture

A floor plan is not only walls. Scan for:

- doors/windows and their marks;
- plumbing fixtures and floor drains;
- equipment and casework/millwork;
- electrical devices, panels and dedicated circuits;
- access panels and shafts;
- structural columns/bracing/lintel references;
- detail/section/elevation bubbles;
- revision clouds/triangles;
- dimensions and control grids;
- keynote leaders.

If a feature affects openings, heights, structure, services or cost, it must land in the scope register even if the model does not initially show it.

### 9. Prove scale before any measurement

The video omits this, but it is mandatory.

1. Read the scale in the title block/view title.
2. Check whether the sheet is NTS/no scale.
3. Confirm whether each detail uses a different scale.
4. Use a graphic scale if available.
5. Calibrate the PDF against at least one reliable written dimension.
6. Record calibration dimension, sheet, error and uncertainty.
7. Recalibrate when changing sheets or viewports.
8. Prefer written dimensions over scaled measurements whenever both exist.

**Failure mode:** a PDF printed/zoomed at the wrong size or a detail viewport at a different scale.  
**Fix:** stop measuring; calibrate or ask for CAD/BIM/dimensioned evidence. Never let a viewer's zoom percentage become “scale.”

### 10. Read the reflected ceiling plan independently

Extract:

- ceiling type by area: ACT/grid, drywall hard-lid, open structure, soffit, exposed joists;
- ceiling heights and transitions if shown;
- lay-in, surface-mounted, track, pendant or specialty light locations;
- supply/return diffusers and mechanical ceiling devices;
- sprinklers, detectors, speakers, exit signs and access panels if shown;
- soffit/detail references.

The video repeatedly warns that the RCP is not the electrical plan. It coordinates ceiling geometry and devices; the electrical sheet still controls circuits/power.

Commercial-to-residential note: ACT grids/open bar joists are commercial-centric. In house plans, an RCP still matters for ceiling heights, beams, fixtures, ducts and soffits.

### 11. Read every schedule and expand every code

Minimum schedules to look for:

- room finish schedule;
- door/frame schedule;
- door hardware schedule;
- window schedule;
- equipment schedule;
- mechanical equipment schedule;
- electrical panel/fixture schedules;
- millwork/casework schedules if present.

Rules:

1. never treat a code as self-explanatory;
2. map mark/type to all row fields;
3. chase the finish/spec/product reference;
4. cross-check count against plan symbols later;
5. preserve remarks and existing/reuse/new status.

Video examples:

- PNT-1/PNT-2/PNT-3 point to detailed paint/manufacturer/sheens/colors elsewhere;
- door/frame schedule records type, material, glazing and size;
- yogurt equipment schedule maps numbered equipment to exact specifications;
- office window schedule points to window types and details.

**Failure mode:** schedule rows that disagree with the plan.  
**Fix:** log an open coordination item; do not average or choose silently.

### 12. Follow every detail/section/elevation reference

Parse the reference as target detail plus target sheet, for example `2/A4.2` or `A/A1.1` in the video's notation. Then:

1. open the target sheet;
2. find the exact detail number/letter;
3. use arrows/markers to establish viewing direction;
4. interpret a section as a cut through the assembly;
5. interpret an elevation as a standing view in the arrow direction;
6. extract materials, layers, fasteners, flashing/waterproofing, supports, anchors and dimensions;
7. write the result back into the assembly/scope register.

Video examples:

- eleven details on office sheet A4.2; detail 2/A4.2 explains a window type;
- animal-clinic detail A/A1.1 is a directional logo-wall elevation;
- detail 2/A1.1 reads like an x-ray through the wall;
- detail A/A1.2 explains a suspended drop soffit with metal studs at 24 inches on center and half-inch sheetrock.

**Failure mode:** reading the detail but reversing the view direction.  
**Fix:** redraw or annotate the standing/cut position and arrow direction before extraction.

### 13. Read structural evidence before modeling or pricing structure

If structural sheets exist, read foundation/framing plans, sections, schedules and details. Even when they do not, scan architectural details for structural implications:

- lintels over new openings;
- steel plates/angles/anchors;
- bearing/shear walls;
- roof/floor support for equipment;
- bar joists/roof deck;
- slab cuts and repairs;
- attachments to structure.

The source video names structural plans but never teaches a standalone structural set. Therefore mark structural reading as outside the video and use a dedicated structural workflow when needed.

### 14. Read plumbing as two different systems

Separate:

- **water/supply** — pressurized supply from meter/heater/equipment to fixtures;
- **sanitary/drain-waste-vent** — gravity drainage and venting to sewer;
- gas, condensate, grease, medical or specialty systems if present.

For each system trace source → vertical/horizontal distribution → fixture/equipment → tie-in/discharge. Capture pipe sizes, slopes where shown, slab penetrations, trenching, ceiling/wall routing, cleanouts, shutoffs, water heaters and pumps.

Video examples:

- water riser comes from water heater;
- sanitary riser goes out toward sewer;
- sanitary often requires slab trenching because gravity/slope constrains routing, while supply can often run overhead/in walls.

### 15. Read mechanical as equipment plus distribution plus installation details

For mechanical/HVAC:

1. identify equipment tags such as RTU-1;
2. find the equipment schedule;
3. extract capacity, airflow/CFM, electrical voltage/phase, weight, dimensions, fans/compressors/condensers and controls;
4. trace main trunks → branches → diffusers/returns;
5. read roof curb/support/attachment/flashing details;
6. read hanging/support details;
7. read exhaust/makeup-air/condensate details;
8. coordinate with ceiling type and structure.

Video example: RTU-1 is spoken as 1200 CFM with a 240-volt single-phase requirement. Treat project values as project-specific and verify on the actual schedule.

Value-engineering lesson: concealed cylindrical metal ductwork was changed to duct-board trunks with flex branches in the animal clinic because nobody would see it. VE is legitimate only if performance, noise, fire/smoke, access, code and maintenance constraints still pass.

### 16. Read electrical as layout plus circuit topology

Extract:

- fixture and outlet/device locations;
- switching/control;
- circuit numbers and home runs;
- panels/subpanels and panel additions;
- electrical riser/one-line diagrams;
- dedicated equipment circuits;
- low-voltage/signage/data/security/fire-alarm scope;
- exit/emergency lighting and fire-alarm interfaces.

Video examples:

- dedicated circuits for special lasers in exam rooms;
- circuits home-run back to panels;
- a panel addition in the yogurt project;
- low-voltage sheets for signage/other systems in the gym.

Cross-check mechanical/equipment schedules against electrical voltage/phase/load. The video correctly identifies this as general-contractor coordination work.

### 17. Read specifications and project manual when present

The video says to read specifications per division but does not teach how. Use this minimum procedure:

1. build a division/section index;
2. read general requirements that affect all trades;
3. for each scope item, read the relevant product and execution sections;
4. capture required manufacturers/models, performance criteria, submittals, mockups, warranties, testing and installation tolerances;
5. cross-reference spec requirements into the scope register;
6. log drawing/spec conflicts as questions.

Do not use specifications alone to locate work or drawings alone to determine product quality. They are complementary.

### 18. Read shop drawings as fabrication-controlled evidence

For millwork, windows, steel, trusses, equipment or prefabricated components:

1. identify who produced the shop drawing and its revision/status;
2. compare against architectural/design intent;
3. extract exact fabrication dimensions/materials/hardware/anchors/finishes;
4. record architect/engineer review comments;
5. use only approved or accepted status for construction-level decisions;
6. log deviations requiring design acceptance.

Video example: millwork shop drawings for a reception desk are more detailed than the architectural millwork drawing; the architect notes “no bottom cabinets” and the fabricator builds only after approval.

### 19. Run cross-discipline coordination

Before handoff, compare:

- architectural walls/openings versus structural supports;
- ceiling type versus duct/pipe/light/device routing;
- equipment electrical requirements versus panel/circuit design;
- plumbing fixture locations versus sanitary slope/slab trenching;
- window/door schedule versus plan count and details;
- finish schedule versus room names and floor-plan extents;
- shop drawings versus design intent and field dimensions;
- revision clouds versus every affected schedule/detail/discipline.

Output conflicts as questions with exact sheet/detail references.

### 20. Produce the handoff dossier

Final package:

1. sheet index frozen to revision;
2. conventions/legend register;
3. demolition/proposed scope register;
4. wall/assembly table;
5. room/opening/finish/equipment schedule tables;
6. detail-reference and cross-reference log;
7. structural/civil constraints;
8. MEP coordination matrix;
9. scale/calibration record;
10. assumptions/RFIs/open questions;
11. explicit statement of what was not provided or not verified.

Only after this dossier exists should a downstream agent generate a floor plan, model a 3D house, measure quantities or assemble an estimate.

---

## Failure modes and fixes

| Failure mode | Why it happens | Fix |
|---|---|---|
| Measuring before scale is proven | PDFs print/zoom unpredictably; details have different scales | calibrate with written dimension/graphic scale; record uncertainty; use CAD/BIM if available |
| Treating floor plan as complete scope | hidden scope lives in notes/details/specs/MEP | run full sheet/discipline inventory before extraction |
| Ignoring demolition | proposed plan looks clean while removal/protection is costly | produce separate demolition scope register |
| Confusing existing and new hatching | conventions vary by set | read the legend and compare demolition/proposed side by side |
| Treating wall letters as assemblies | A/B/C are arbitrary project codes | resolve through wall-type legend and details |
| Treating RCP as electrical | both show ceiling objects | separate ceiling coordination from power/circuiting sheets |
| Missing detail view direction | arrows/markers are small | annotate stand/cut position and direction before reading |
| Ignoring revision clouds | old and new scope get mixed | freeze revision and trace each cloud/triangle to affected sheets |
| Copying ADA dimensions from memory | instructor himself is unsure about turning clearance | use the plan and current applicable code/authority, not memory |
| Assuming all commercial rules apply to houses | occupancy/fire/ADA/RTU context differs | transfer method, validate requirement for residential project |
| Treating specifications as optional | quality/execution scope is not drawn | spec section register and conflict log |
| Treating shop drawings as optional | fabrication exactness differs from design intent | read approved shop drawings before fabrication-level cost/modeling |
| Accepting equipment tags without utility data | schedules carry CFM/voltage/phase/weight | equipment schedule extraction and MEP cross-check |
| Trusting auto-captions or blurry screenshots | product/system names garble easily | verify on sheet, manufacturer documentation, or mark unverified |
| Silent assumptions | missing data gets hidden in model/cost | assumption/RFI register with owner/designer approval path |

---

## Mistakes to avoid

- Do not say “the plan says” when only a keynote number is visible; read the keynote target first.
- Do not infer structural adequacy from architectural details; flag for structural review.
- Do not treat a life-safety drawing as proof of zoning compliance.
- Do not use the video's `UL 465`-sounding caption as a confirmed assembly number; retrieve the exact sheet/assembly.
- Do not reuse the Kawneer product attribution unless the plan or manufacturer data confirms it; the source caption is garbled.
- Do not count doors/windows until schedule marks and plan symbols reconcile.
- Do not treat equipment/furniture/millwork as free of utility or backing requirements.
- Do not value-engineer concealed ductwork or materials without checking performance, fire, noise, access and maintenance.
- Do not present commercial ADA/fire separation rules as universal single-family requirements.
- Do not pass a plan to 3D/BIM with unknown heights, wall assemblies, opening types or roof/section evidence marked as known.

---

## Commercial-to-residential transfer guide

Directly transferable:

- cover/index/general-notes-first workflow;
- demolition versus proposed comparison;
- keynotes/legends/wall types/schedules/details;
- revision clouds and issue control;
- RCP reading;
- MEP system coordination;
- shop drawing review;
- cross-reference logging.

Usually commercial-specific or heavier in commercial work:

- occupancy classification and formal egress travel-distance analysis;
- horn strobes, exit signage and larger life-safety device packages;
- ADA public-accommodation restroom requirements;
- multi-tenant fire separation/UL assemblies;
- ACT grid and exposed bar-joist ceilings;
- rooftop packaged HVAC units;
- corporate specification divisions and brand/feature-wall requirements;
- low-voltage/signage packages.

Residential still requires egress, fire safety, accessibility when specified, structure, HVAC, plumbing and electrical — but the governing code and sheet package differ. Validate project-specific requirements rather than copying commercial rules wholesale.

---

## Blueprint — how we apply this skill

- **Floor plans:** use this skill before `02_plan-to-house` accepts any architect plan. Output the sheet index, wall/opening/schedule register and open questions before `read_plan.py`, BIMCraft or villa recipe generation.
- **Estimates from house plans:** use this skill before quantity takeoff in `06_estimate`. It finds scope and evidence locations; it does not replace scale calibration, measurement, unit-cost or bid formation.
- **3D concept houses:** use detail/section/elevation evidence as geometry constraints before Blender/Bonsai modeling. Never model heights/assemblies/openings directly from unread plan graphics.
- **3D product shop:** turn window/door/millwork schedule fields into product metadata: manufacturer, system/model, size, material, glazing, finish, hardware, thermal variant and approval status.
- **Not a zoning/investor skill:** this method does not prove zoning, parcel yield, NOI, valuation or financial feasibility.

---

## One-page execution checklist

1. Frozen sheet index complete.
2. Cover/general notes/abbreviations read.
3. Site/life-safety constraints extracted.
4. Demolition scope separated from proposed scope.
5. Wall types and rated assemblies decoded.
6. Floor-plan rooms/openings/equipment captured.
7. Scale proven or measurement blocked.
8. RCP ceiling systems and devices captured.
9. All schedules extracted and codes expanded.
10. Detail/section/elevation references resolved or logged.
11. Structural/civil presence/absence recorded.
12. Plumbing supply/sanitary traced.
13. Mechanical equipment/distribution/details read.
14. Electrical devices/circuits/panels/risers read.
15. Specs and shop drawings incorporated.
16. Cross-discipline conflicts logged.
17. Assumptions/RFIs written explicitly.
18. Handoff dossier produced before 3D, takeoff or estimating.
