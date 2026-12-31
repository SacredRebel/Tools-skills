# Topic: Construction, modeling and rendering by stage

Floor plans, agent-driven modeling, site survey, structure and energy checks, takeoff and estimating, rendering and viewers.

- Entries: 47 across 5 categories
- Categories to also check: [`Architecture & Construction`](../categories/architecture-and-construction.md), [`CAD & Parametric Design`](../categories/cad-and-parametric-design.md), [`3D & Immersive`](../categories/3d-and-immersive.md), [`AI Agents & Skills`](../categories/ai-agents-and-skills.md)
- Router: [ROUTER.md](../ROUTER.md)

## Start here (editor's picks for this topic)

- **ArchLang** (library, MIT) Floor plan language that compiles text source to SVG, DXF and PDF with linting and geometric checks. _Use when:_ an agent should write and correct a floor plan as cheap, diffable text. <https://github.com/ChanMeng666/archlang> `id:chanmeng666-archlang`
- **OpenTakeoff** (app, AGPL-3.0) Takeoff and estimating app that measures walls, floors, doors and fixtures on PDF plans and builds bids. _Use when:_ a plan set has to become quantities and a price. <https://github.com/Kentucky-ai/opentakeoff> `id:kentucky-ai-opentakeoff`
- **claude-code-construction** (agent-skill, MIT) Claude Code plugin with project engineer skills: splitting drawings, parsing specs, extracting schedules, bid tabulation, submittal review and RFIs. _Use when:_ working through real drawing sets and specifications. <https://github.com/dleerdefi/claude-code-construction> `id:dleerdefi-claude-code-construction`
- **3D New Era** (app, Apache-2.0) Home design and floor plan editor where an AI draws walls, places furniture and renders photos, with a browser version. _Use when:_ you want to describe a room or house and get an editable 3D design. <https://github.com/3dneweraai/3d-new-era-ai> `id:3dneweraai-3d-new-era-ai`

Step-by-step guide: [`workflows/construction-modeling-and-rendering.md`](../../workflows/construction-modeling-and-rendering.md)

**Cautions:** Nothing was run. Install only with the owner's yes. Engineering results are drafts until a licensed professional signs off.

## How to use this file (do not skip)

1. Write down the task as 2-6 needs (for example: caption, animate, render, add sound).
2. Read EVERY group heading below and the full list under each group that could touch a need. Do not stop at the first match; popular tools are not always the best fit.
3. Shortlist 1-3 candidates per need. Prefer entries marked featured in the shortlist, then compare licence, kind, maintenance and fit.
4. Answer with a TOOL PLAN table: need | chosen tool (url) | why it fits | how to use it in this workflow | fallback.
5. Add a line `Considered and rejected:` naming relevant tools you did not pick and why. This proves you read the list.
6. If a need is not covered here, say so and check the related files linked at the top before searching elsewhere.
7. Links are not installed tools. Check licence, security and cost upstream and ask the user before installing, paying or running third-party code.

## Everything tagged for this topic

### Agent skills and collections (6)

- **awesome-ai-archviz** (collection, CC0-1.0) Curated list of AI tools for turning photos, plans and models into renders and walkthroughs. _Use when:_ Use to look for more architectural visualization tools. <https://github.com/QuantGeekDev/awesome-ai-archviz> `id:quantgeekdev-awesome-ai-archviz`
- **blueprint house skill** (agent-skill, MIT) Skill that writes a whole house as Blender code from a sketch, plan or reference images. _Use when:_ Use for scripted house models that can be edited and re-rendered. <https://github.com/Nyxera0x/blueprint> `id:nyxera0x-blueprint`
- **claude-code-construction** (agent-skill, MIT) Claude Code plugin with project engineer skills: splitting drawings, parsing specs, extracting schedules, bid tabulation, submittal review and RFIs. _Use when:_ working through real drawing sets and specifications. <https://github.com/dleerdefi/claude-code-construction> `id:dleerdefi-claude-code-construction`
- **DDC construction skills** (collection, MIT) Collection of over 200 SKILL.md skills for construction work such as BIM analysis, cost estimation, scheduling and document control. _Use when:_ an agent needs a ready procedure for a construction office task. <https://github.com/datadrivenconstruction/DDC_Skills_for_AI_Agents_in_Construction> `id:datadrivenconstruction-ddc-skills-for-ai-agents-in-construction`
- **floorplan-to-3d-home** (agent-skill, MIT) Skill that builds a 3D apartment in Blender from a PDF or image floor plan, asking about gaps. _Use when:_ the plan is a PDF and dimensions must follow the drawing. <https://github.com/drkhaledalrefay-coder/floorplan-to-3d-home> `id:drkhaledalrefay-floorplan-to-3d-home`
- **Interior design skills (lelemilee)** (collection, MIT) Skills that turn a plan picture or room sizes into a measured 3D model and Blender renders. _Use when:_ Use to go from a client's floor plan to a first 3D model. <https://github.com/lelemilee/interior-design-skills> `id:lelemilee-interior-design-skills`

### MCP servers and agent tools (4)

- **AutoCAD MCP** (agent-tool, MIT) MCP server for drafting that runs live in AutoCAD on Windows or headless on DXF files. _Use when:_ an agent must produce or edit real DXF or DWG drawings; headless mode needs no AutoCAD. <https://github.com/U-C4N/Autocad-MCP> `id:u-c4n-autocad-mcp`
- **Horizun Revit MCP** (agent-tool, Apache-2.0) MCP server and add-in that lets an agent read and change a live Revit 2023-2027 model and reads changes back. _Use when:_ Use only if you have Revit on Windows. <https://github.com/HorizunGroup/horizun-revit-mcp> `id:horizungroup-horizun-revit-mcp`
- **idfkit-mcp** (agent-tool, MIT) MCP server that lets an assistant write, validate and simulate EnergyPlus models. _Use when:_ an agent should run energy studies; simulation needs EnergyPlus installed. <https://github.com/idfkit/idfkit-mcp> `id:idfkit-idfkit-mcp`
- **SketchUp MCP** (agent-tool, unknown) MCP server that lets Claude create and change models inside SketchUp. _Use when:_ Use only if you have SketchUp and want an agent to drive it. <https://github.com/mhyrr/sketchup-mcp> `id:mhyrr-sketchup-mcp`

### Frameworks, libraries and SDKs (11)

- **ArchLang** (library, MIT) Floor plan language that compiles text source to SVG, DXF and PDF with linting and geometric checks. _Use when:_ an agent should write and correct a floor plan as cheap, diffable text. <https://github.com/ChanMeng666/archlang> `id:chanmeng666-archlang`
- **BlenderProc** (library, GPL-3.0) Python pipeline for procedural photorealistic rendering in Blender. _Use when:_ many scenes or views must be rendered by script. <https://github.com/DLR-RM/BlenderProc> `id:dlr-rm-blenderproc`
- **brepjs** (library, Apache-2.0) TypeScript CAD library producing exact solids that agents can write and check. _Use when:_ parts or building elements must be exact solids generated from code. <https://github.com/andymai/brepjs> `id:andymai-brepjs`
- **COMPAS** (framework, MIT) Python framework for computational design and digital fabrication in architecture. _Use when:_ Use for custom geometry and fabrication research, such as domes and shells. <https://github.com/compas-dev/compas> `id:compas-dev-compas`
- **iTwin.js** (library, MIT) Libraries for creating, querying and displaying infrastructure digital twins. _Use when:_ building a large digital twin product on the web. <https://github.com/iTwin/itwinjs-core> `id:itwin-itwinjs-core`
- **LuxCoreRender** (library, Apache-2.0) Physically based unbiased rendering engine. _Use when:_ Use for realistic light in final stills; slow without a graphics card. <https://github.com/LuxCoreRender/LuxCore> `id:luxcorerender-luxcore`
- **Mitsuba 3** (library, unknown) Research renderer for forward and inverse light transport with a CPU backend and an Nvidia GPU backend. _Use when:_ Use for scripted or research rendering from Python. <https://github.com/mitsuba-renderer/mitsuba3> `id:mitsuba-renderer-mitsuba3`
- **Pynite** (library, MIT) Python 3D elastic finite element library for structures. _Use when:_ Use for early structural checks; a licensed engineer still signs off. <https://github.com/JWock82/Pynite> `id:jwock82-pynite`
- **sectionproperties** (library, MIT) Python finite element analysis of arbitrary cross-sections. _Use when:_ a custom beam or profile needs its section properties. <https://github.com/robbievanleeuwen/section-properties> `id:robbievanleeuwen-section-properties`
- **three-gpu-pathtracer** (library, MIT) Path tracer for three.js scenes using WebGL or WebGPU; the WebGPU version is not yet stable. _Use when:_ Use for photo-like stills inside a web 3D scene. <https://github.com/gkjohnson/three-gpu-pathtracer> `id:gkjohnson-three-gpu-pathtracer`
- **TopologicPy** (library, LGPL-3.0) Python library for spatial modelling, topology and graph analysis of buildings. _Use when:_ Use to analyse how rooms and spaces connect. <https://github.com/wassimj/topologicpy> `id:wassimj-topologicpy`

### Apps, platforms, APIs and websites (23)

- **3D New Era** (app, Apache-2.0) Home design and floor plan editor where an AI draws walls, places furniture and renders photos, with a browser version. _Use when:_ you want to describe a room or house and get an editable 3D design. <https://github.com/3dneweraai/3d-new-era-ai> `id:3dneweraai-3d-new-era-ai`
- **ai-floorplan-3d** (utility, MIT) Toolkit where an agent edits a house as JSON and checks measurements against photos. _Use when:_ Use to keep a house model accurate while an agent changes it. <https://github.com/rbritta/ai-floorplan-3d> `id:rbritta-ai-floorplan-3d`
- **Arcada** (app, Apache-2.0) Browser floor planner built with React and PixiJS. _Use when:_ you need a simple 2D planner or code to build one from. <https://github.com/mehanix/arcada> `id:mehanix-arcada`
- **Bidwright** (platform) Open-source takeoff-to-quote workspace: 2D PDF takeoff with calibration and AI assist plus 3D BIM model takeoff, both linked to worksheet line items and BOM exports. _Use when:_ Use for contractor-style workflows where drawing/model takeoff must stay linked to the quote lines it drives. <https://github.com/braedonsaunders/bidwright> `id:bidwright`
- **Buildxact** (platform) Construction estimating and job-management software for residential builders and remodelers, including AI-assisted takeoff features. _Use when:_ a builder needs estimating tied to scheduling and job management rather than estimating alone. <https://www.buildxact.com/> `id:buildxact`
- **City Energy Analyst** (app, MIT) Urban building energy simulation platform for districts. _Use when:_ planning energy for a village or cluster of buildings. <https://github.com/architecture-building-systems/CityEnergyAnalyst> `id:architecture-building-systems-cityenergyanalyst`
- **Cloud2BIM** (utility, MIT) Research code that turns building point clouds into BIM elements. _Use when:_ a scan of an existing building should become a model draft. <https://github.com/VaclavNezerka/Cloud2BIM> `id:vaclavnezerka-cloud2bim`
- **CloudCompare** (app, unknown) Desktop software for processing and comparing 3D point clouds and meshes. _Use when:_ Use to clean, measure or compare scans before modeling. <https://github.com/CloudCompare/CloudCompare> `id:cloudcompare-cloudcompare`
- **EnergyPlus** (app, unknown) Whole-building energy and water use simulation program. _Use when:_ Use to estimate heating, cooling and water use of a design. <https://github.com/NatLabRockies/EnergyPlus> `id:natlabrockies-energyplus`
- **GAVETA apartment picker (Daniil Filatov)** (website, unknown) Demo and paid prompt for an apartment picker where the camera rises from a photo to a floor plan. _Use when:_ Use as a design reference for a property picker; the maker's terms forbid reselling it as a template. <https://filatov.design/sites/gaveta> `id:filatov-gaveta-web-system`
- **house-planner** (app, MIT) Self-hosted private house planner with true-scale 2D plans, 3D preview, satellite overlay, utility networks and a priced material list. _Use when:_ a house must be planned on its real plot with utilities and costs. <https://github.com/egmalt/house-planner> `id:egmalt-house-planner`
- **MutinyBIM** (app, Apache-2.0) Browser BIM where a project team models a building, prints drawings and lets an AI assistant help. _Use when:_ you want collaborative BIM in the browser with agent help. <https://github.com/permitzip/mutinybim> `id:permitzip-mutinybim`
- **NeonPlan 3D** (app, MIT) 3D floor plan for Home Assistant with a built-in editor showing lights, blinds and devices. _Use when:_ a finished house plan should double as its smart home dashboard. <https://github.com/Mastershort/neonplan3d> `id:mastershort-neonplan3d`
- **OpenPlan3D** (app, MIT) Browser floor plan editor with a 3D view and an iPhone room scanning companion app. _Use when:_ Use to draw or scan a home and export a measured plan. <https://github.com/laanlabs/openPlan3D> `id:laanlabs-openplan3d`
- **OpenTakeoff** (app, AGPL-3.0) Takeoff and estimating app that measures walls, floors, doors and fixtures on PDF plans and builds bids. _Use when:_ a plan set has to become quantities and a price. <https://github.com/Kentucky-ai/opentakeoff> `id:kentucky-ai-opentakeoff`
- **Radiance** (app, unknown) Validated daylight and lighting simulation tool. _Use when:_ daylight or glare must be calculated rather than guessed. <https://github.com/LBNL-ETA/Radiance> `id:lbnl-eta-radiance`
- **Roomsmith** (app, MIT) Agent workflow from room photos to measured drawings, renders and a design report. _Use when:_ Use for redesign proposals of an existing room. <https://github.com/Rumeasiyan/roomsmith> `id:rumeasiyan-roomsmith`
- **SketchCraft** (app, MIT) Free offline draw and push-pull 3D modeler that opens SketchUp files and exports glTF, OBJ, STL, DXF and IFC. _Use when:_ you want SketchUp-style modeling without SketchUp. <https://github.com/jasonsutter87/sketchcraft> `id:jasonsutter87-sketchcraft`
- **Sverchok** (utility, GPL-3.0) Node-based parametric geometry add-on for Blender. _Use when:_ shapes such as domes, lattices or sacred geometry should be driven by rules. <https://github.com/nortikin/sverchok> `id:nortikin-sverchok`
- **Sweet Home 3D** (app, GPL) Desktop and web app for drawing a floor plan, adding furniture and viewing it in 3D. _Use when:_ Use to draft a furnished plan quickly without CAD skills. <https://www.sweethome3d.com/> `id:sweet-home-3d`
- **Vibe3D** (platform) AI architectural-visualization platform: converts a 2D floor-plan image into a furnished editable 3D home model with walkthrough, chat edits, rendering and flythrough videos; floor-plan-to-3D is a paid-plan feature. _Use when:_ you need the no-code version of a floor-plan-to-3D-to-cinematic-video pipeline; the code alternative is the Claude+Blender+Seedance workflow documented in research-briefings. <https://vibe3d.ai/> `id:vibe3d`
- **WebODM** (app, AGPL-3.0) Drone image processing app that makes maps, point clouds, elevation models and textured 3D models. _Use when:_ drone photos of a plot should become a map and terrain. <https://github.com/WebODM/WebODM> `id:webodm-webodm`
- **xeokit BIM viewer** (app, AGPL-3.0) Browser 2D and 3D BIM viewer built on the xeokit SDK. _Use when:_ people must view a model in the browser. <https://github.com/xeokit/xeokit-bim-viewer> `id:xeokit-xeokit-bim-viewer`

### Models, research and datasets (1)

- **floorplan-to-3d** (model, MIT) Neural network that finds walls, doors, windows and floors in a plan drawing and extrudes them in a browser viewer. _Use when:_ an existing plan image should become rough 3D walls. <https://github.com/Yytsi/floorplan-to-3d> `id:yytsi-floorplan-to-3d`

### Learning, examples and other (2)

- **apartment3d** (example, unknown) Apartment selector that builds rooms in 3D from an uploaded floor plan and shows sunlight by time of day. _Use when:_ Use to study turning a plan image into a clickable unit viewer. <https://github.com/bayasakh-ai/apartment3d> `id:bayasakh-ai-apartment3d`
- **Aster House** (example, unknown) Apartment explorer with floor selection, filters, shareable views and a flat fallback. _Use when:_ Use to study how a full unit picker handles filters, links and weak devices. <https://github.com/Tryharder782/aster-house> `id:tryharder782-aster-house`

