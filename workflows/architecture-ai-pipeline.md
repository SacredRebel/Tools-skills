# Architecture AI pipeline — from client plans to real 3D concepts

The rail system for architecture work: every stage of turning a client's plans, parcel or idea into 3D concepts, real-product interiors, renders and buildable documentation. Each stage lists the verdict'd best tool first, then alternatives. Tools are catalog entries — read `catalog/tools.json` by id for URLs, licenses and status. Local offline copies of some tools exist in the owner's Tools & Skills library (security-scanned 2026-12-06); prefer fresh upstream clones when online.

**Machine-readable sibling:** `pipelines/architecture.json` carries this rail system as structured data (stages, slots, catalog ids, recipes) for agents that prefer JSON over prose; deployed at `/pipelines/architecture.json`.

**How new tools land:** every architecture-adjacent tool added to the catalog should be classifiable into exactly one stage below (or propose a new stage in this file). Agents adding entries should state the stage in a commit message or verification note.

## Stage 0 — Intake: getting the client's input into machine form

The bottleneck nobody plans for. Clients bring PDFs, scans, DWG files, photos of existing buildings, or just an address.

| Need | Pick | Notes |
|---|---|---|
| Plan image/PDF → first-pass 3D shell | `floorplan-to-blender3d` (featured) | CV-detects walls/doors/windows, rebuilds in Blender. Rough but automatic — a starting shell, not a finished model |
| Photos of existing building/site → 3D | `alicevision-meshroom` or `colmap` | Photogrammetry. Meshroom is the easier GUI path; COLMAP is the scriptable power path. Drone imagery: OpenDroneMap (`opendronemap-obj2tiles` and related entries) |
| Hand sketches/rough massing → presentable visual | `mnml-ai` | Seconds per concept render; skip if input is already a clean model |

**Watch out:** DWG is proprietary; conversion usually routes through LibreCAD/ODA converters or Blender CAD import add-ons. Validate real client files early — intake edge cases (rotated scans, multi-floor PDFs) decide whether automation holds.

## Stage 1 — Site, maps and context

Real architecture starts from a real place: parcel, terrain, zoning, surroundings.

| Need | Pick | Notes |
|---|---|---|
| GIS analysis, parcel and zoning data | `qgis-qgis` | The open standard; scriptable with Python. `whitebox-tools` for terrain/DEM, slope, drainage |
| Real urban context as 3D massing | `blender-osm` (featured) | Buildings with real heights + terrain + satellite overlay inside Blender in minutes. `osm2world` for non-Blender/headless conversion |
| Web-based 3D globe and map presentation | `cesiumgs-cesium` / `maplibre-maplibre-gl-js` / `keplergl-kepler-gl` | Cesium for 3D tiles and terrain at planetary scale; MapLibre for fast 2D/2.5D vector maps; Kepler for data exploration |
| Land acquisition and parcel intelligence | `land-acquisition-intel` | Agent-native land/parcel research tooling already in the catalog |
| Procedural nature/surroundings | `infinigen` | Generated environments when real context isn't the point |

## Stage 2 — Feasibility and generative planning

Before design: how much fits, at what cost, under which rules.

| Need | Pick | Notes |
|---|---|---|
| Instant site feasibility (units, yield, parking) | `testfit` (featured) | Commercial, but nothing open comes close for multifamily/site layout speed |
| Code-aware schematic layouts for developers | `arkdesign-ai` | Yield studies respecting building codes |
| AI residential plan variants from text constraints | `maket-ai` | Fast early exploration; `finch3d` when working inside Rhino/Revit |
| Fully code-driven generative building | `hypar` | Building systems as composable functions — the most agent-compatible paradigm |
| Self-hosted IFC-native platform | `openconstructiondesign` / `massing` | Already cataloged; validate broad claims before committing |

**Honest verdict:** this stage is SaaS-dominated. Open-source feasibility engines barely exist — a real gap and an opportunity for building your own on top of Stage 3/4 tools.

## Stage 3 — BIM authoring and IFC: the truthful model

The core decision: IFC is the open backbone; avoid lock-in traps early.

| Need | Pick | Notes |
|---|---|---|
| Author/edit real BIM without Revit | `bonsai-bim` (featured) | Native IFC authoring inside Blender, built on IfcOpenShell. Free, open, serious |
| Programmatic IFC manipulation | `ifcopenshell-ifcopenshell` | The library everything open in BIM builds on; Python-scriptable — extremely agent-friendly |
| Browser BIM viewer/app framework | `thatopen-engine` (featured) or `xeokit-sdk` | That Open = modern component kit (successor of IFC.js); xeokit = battle-tested viewer incl. point clouds |
| BIM collaboration/exchange | `specklesystems-speckle-server` | Versioned model exchange between tools — the "git for AEC data" |
| Agent-driven BIM/CAD control | `aec-model-bridge` (approval-gated Revit MCP), `bimcraft`, `ifc-lite` | Already cataloged; agent-native bridges are the differentiating frontier — verify security before connecting to real authoring tools |

## Stage 4 — Modeling, parametrics and asset creation

| Need | Pick | Notes |
|---|---|---|
| General 3D DCC, agent-driven | Blender + `ahujasid-blender-mcp` | Blender is the pipeline's gravitational center: intake, OSM context, BIM (Bonsai), rendering all live here. The MCP bridge makes it agent-drivable |
| Parametric/free CAD | `freecad-freecad` / `openscad-openscad` | FreeCAD for parametric BIM-ish solid modeling; OpenSCAD for pure code-defined geometry |
| Commercial parametric power | `rhino-grasshopper` | When facade complexity, .3dm collaboration or the Grasshopper ecosystem justifies the license |
| AI-generated objects/furniture | `trellis` (featured) → `triposr` for speed, `meshy-ai` for hosted quality, `tencent-hunyuan-hunyuan3d-1` | TRELLIS is the quality pick locally; generates textured GLB from reference images — key for turning supplier product photos into 3D |
| AI sculpting/design assist | `sculta-forma` | Already cataloged |

## Stage 5 — Real products and asset catalogs

The difference between a demo and a buildable concept: real, purchasable objects.

| Need | Pick | Notes |
|---|---|---|
| Real manufacturer products as models | `sketchup-3d-warehouse` (featured) | The largest free source of actual branded furniture/fixtures; convert SKP → glTF |
| CC0/CC-BY assets + embeddable viewer | `sketchfab` | Check per-model licenses; the embed viewer doubles as client-presentation tech |
| Scanned photoreal materials/vegetation | `quixel-megascans` / `ambientcg` / polyfork of Poly Haven (`lucas-martinic-polyfork-catalog`) | ambientCG and Poly Haven are clean CC0 — safest commercially |
| Premium environment/city kits | `kitbash3d` / `turbosquid` | Commercial; buy when it beats modeling |

**Supplier-product pipeline note:** for real supplier catalogs, expect to generate models yourself — supplier photo → `trellis`/`triposr` → GLB with real dimensions → priced item in the estimate. No catalog of "real supplier products as 3D" exists off the shelf; this is build territory.

## Stage 6 — Rendering, walkthroughs and client-facing visualization

| Need | Pick | Notes |
|---|---|---|
| Fast real-time archviz + walkthrough video | `twinmotion` (featured) | One-click BIM sync, minimal setup, free for many uses |
| Real-time ray-traced alternative | `d5-render` | Generous free tier, AI atmosphere, gentler than Unreal |
| Maximum quality/control real-time | `unreal-engine` | The ceiling — archviz templates, sequencer for camera moves; heavier setup |
| Free unbiased stills | `luxcorerender` or Blender Cycles | When render time is cheap and licenses aren't |
| Instant AI concept renders | `mnml-ai` / `archivinci` | Sketch/massing screenshot → styled photoreal in seconds; ideal for early client alignment |
| Interior restyle/staging of existing rooms | `reimaginehome` / self-hostable `roomgpt` | Photo-in, styled-room-out; virtual staging for real-estate marketing |
| Environmental truth in design | `ladybug-tools` | Solar/daylight/energy analysis — renders that inform, not just impress |

## Stage 7 — Estimation and quantities

**Upgraded 2026-12-06: this stage now has an open backbone.**

| Need | Pick | Notes |
|---|---|---|
| Full cost estimation from the model | `openconstruction-erp` (featured) | The missing piece: open-source construction ERP — BOQ editor, takeoff from IFC/Revit/CAD/PDF, AI cost-item matching, cost databases for 40+ markets, 4D/5D cost tracking. AGPL, pip-installable, self-hosted |
| Takeoff linked to quotes | `bidwright` | 2D PDF + 3D model takeoff tied to quote line items, AI-assisted |
| Scripted quantity extraction | `ifcopenshell-ifcopenshell` / `qto-buccaneer` / `bonsai-bim` | Quantities from the truthful model; QTO Buccaneer adds YAML-defined metrics and Excel reports |
| Construction documents | `massing` / `openconstructiondesign` | Validate broad claims before relying |

Real supplier pricing multiplies model quantities — supplier data is owner territory. OpenConstructionERP's cost databases cover 40+ markets as the baseline; your real supplier relationships make it sharper than any SaaS.

## Stage 8 — Delivery: putting it in front of the client

| Need | Pick | Notes |
|---|---|---|
| Interactive 3D in the browser | `thatopen-engine`/xeokit for BIM truth; three.js/React-three-fiber ecosystem entries for presentation polish | glTF/GLB is the interchange spine — everything above can export it |
| Web globe/site context presentation | `cesiumgs-cesium` with 3D tiles | Streamed terrain + photogrammetry tiles |
| Automated marketing visuals/tours | `getfloorplan` | Plans → branded 2D/3D sales materials |
| Embeddable portfolio pieces | `sketchfab` viewer embeds | Zero-infrastructure interactive embeds |

## Cross-cutting rules for agents

1. **glTF/GLB is the interchange spine.** Every stage should export it; Blender converts nearly anything to it. IFC is the truth format for building data; glTF is the truth format for presentation.
2. **Licenses decide real-world usability.** CC0 (ambientCG, Poly Haven) is safe; CC-BY needs attribution; marketplace licenses restrict redistribution; SaaS outputs (Meshy, mnml.ai) — read commercial-use terms before client delivery.
3. **Security before connection.** MCP bridges into authoring tools (Revit, Blender, AutoCAD) execute commands with the host's privileges — use the approval-gated ones, review before connecting, never pipe untrusted model output straight into them.
4. **SaaS stages leak client data.** Feasibility and AI-render SaaS means uploading client plans — check privacy posture before using real client material.
5. **The agent-native frontier is the moat.** `blender-mcp`, `aec-model-bridge`, IfcOpenShell's Python API, Hypar's functions-as-buildings — the pipeline compounds in value the more stages become scriptable end-to-end.

## Proven end-to-end recipes (from owner-captured field evidence)

**Floor plan → cinematic walkthrough** (captured in `research-briefings/captures-dec-2026/asset-7844-floorplan-walkthrough-higgsfield.html`): Claude rebuilds the floor plan as a 3D Blender scene (writes/runs Blender Python — see `ahujasid-blender-mcp`); one hand-drawn line over the plan becomes the camera path; per-room stills are generated with chosen materials/references; a video-generation MCP (`devassistant`, Higgsfield class, Seedance 2.5 model) receives the Blender camera move as driving video plus first/last room stills as start/end frames and returns a photoreal walkthrough that follows the path while keeping layout, materials and lighting consistent. The recipe maps exactly onto stages 0, 4 and 6 — no stage missing.

**Zoning/development-potential scanning** (captured in `research-briefings/captures-dec-2026/asset-7839-claude-zoning-development.html`): an agent pulls public parcel data + building footprints + zoning regulations (Regrid entries cover parcel APIs), computes max buildable square footage per parcel, filters by height/setback/permitted-use conflicts, ranks survivors by untapped potential, renders an interactive 3D model of conceptual massing — the feasibility stage (2) executed purely with data + an LLM, no SaaS needed.

**AI archviz concept chain** (consensus across the 24 briefings in `research-briefings/architecture-video-briefings/` — showitbetter, landspace-architecture, melos-azemi, formas): rough massing or model screenshot → Nano Banana-class image models render styled architectural concepts (iterate materials/lighting/context with structured prompts) → `magnific` upscales to presentation detail → optional Higgsfield/Seedance-class image-to-video for animated reveals. This chain is how working architects are actually shipping client visuals in the field evidence — it complements, not replaces, the real-time renderers in stage 6. `rayon` (collaborative browser floor plans/massing) is the rising early-design tool across the same briefings.

