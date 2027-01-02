# Category: Architecture & Construction

BIM, Revit MCP, architectural design agents and construction tools.

- Entries: 94 | Featured: 10
- Related topics (cross-category, read these too when they match): [`architecture-and-bim`](../topics/architecture-and-bim.md), [`architecture-ai-pipeline`](../topics/architecture-ai-pipeline.md), [`construction-modeling-and-rendering`](../topics/construction-modeling-and-rendering.md)
- Router: [ROUTER.md](../ROUTER.md)

## How to use this file (do not skip)

1. Write down the task as 2-6 needs (for example: caption, animate, render, add sound).
2. Read EVERY group heading below and the full list under each group that could touch a need. Do not stop at the first match; popular tools are not always the best fit.
3. Shortlist 1-3 candidates per need. Prefer entries marked featured in the shortlist, then compare licence, kind, maintenance and fit.
4. Answer with a TOOL PLAN table: need | chosen tool (url) | why it fits | how to use it in this workflow | fallback.
5. Add a line `Considered and rejected:` naming relevant tools you did not pick and why. This proves you read the list.
6. If a need is not covered here, say so and check the related files linked at the top before searching elsewhere.
7. Links are not installed tools. Check licence, security and cost upstream and ask the user before installing, paying or running third-party code.

## Shortlist: featured picks (read first)

- **Architectural Design Pipeline** (repository, MIT) Parametric concept-stage architectural design pipeline producing CAD drawings (DXF/PDF), a furnished Three.js model, and verified area schedules. _Use when:_ Generating consistent architectural concept deliverables and drawings from one parametric building definition. <https://github.com/Mhrnqaruni/architectural-design-pipeline> `id:architectural-design-pipeline`
- **Bonsai BIM** (app) Free open-source BIM authoring inside Blender: native IFC creation and editing, drawings, quantities and IFC4 support, built on IfcOpenShell. _Use when:_ you must author or edit real IFC BIM models without a Revit license, especially when the rest of the pipeline already lives in Blender. <https://bonsaibim.org> `id:bonsai-bim`
- **engine_web-ifc** (library, MPL-2.0) Reading and writing IFC files with Javascript, at native speeds. _Use when:_ reading and writing IFC files in the browser at native speed. <https://github.com/ThatOpen/engine_web-ifc> `id:thatopen-engine-web-ifc`
- **FloorplanToBlender3d** (repository) Open-source pipeline detecting walls, doors, windows and rooms in 2D floorplan images with computer vision and rebuilding them as 3D Blender models. _Use when:_ Use at the intake stage when a client supplies plan images or PDFs and you need a first-pass 3D shell generated automatically instead of traced by hand. <https://github.com/grebtsew/FloorplanToBlender3d> `id:floorplan-to-blender3d`
- **IfcOpenShell** (library, LGPL-3.0) Open-source IFC library and geometry engine for reading, writing and analyzing BIM models in Python and C++. _Use when:_ reading, writing or checking BIM models in code. <https://github.com/IfcOpenShell/IfcOpenShell> `id:ifcopenshell-ifcopenshell`
- **mnml.ai** (platform) AI rendering platform for architecture: converts sketches, massing screenshots or CAD exports into photorealistic renders in seconds, with style control. _Use when:_ Use for instant concept-quality renders from rough massing models or sketches before committing to a full render pipeline. <https://mnml.ai> `id:mnml-ai`
- **pyRevit** (framework, GPL-3.0) Rapid Application Development (RAD) Environment for Autodesk Revit® _Use when:_ automating Autodesk Revit with Python. <https://github.com/pyrevitlabs/pyRevit> `id:pyrevitlabs-pyrevit`
- **Revit MCP (Original)** (agent-tool, MIT) Original AI-powered Autodesk Revit modeling MCP integration. The upstream repository is archived. _Use when:_ Connecting an AI assistant to Revit modeling workflows; inspect archived upstream before considering it for a new integration. <https://github.com/mcp-servers-for-revit/revit-mcp> `id:revit-mcp-original`
- **TestFit** (platform) Real-time generative site feasibility: instant multifamily, industrial and parking layouts with unit counts, yield and cost feedback while editing constraints. _Use when:_ Use for rapid feasibility studies answering how many units or how much area fits a parcel before any concept design begins. <https://testfit.io> `id:testfit`
- **Twinmotion** (app) Real-time archviz application with one-click sync from CAD and BIM tools, fast high-quality stills, animations and walkthroughs; free for many use cases. _Use when:_ Use for fast client walkthrough videos and real-time presentations of BIM models with minimal setup time. <https://www.twinmotion.com> `id:twinmotion`

## Full list by group (every entry in this category)

Large list (94 entries): every entry is listed below in brief. Open the group file for full descriptions of any candidate.

### Agent skills and collections (8) - full detail: [architecture-and-construction/agent-skills-and-collections.md](architecture-and-construction/agent-skills-and-collections.md)

- **Architectural Concept Design Agent Skill** (agent-skill): Equipping an AI coding agent to transform an architectural brief into validated drawings, visualizations and area calculations. `id:architectural-concept-design-agent-skill`
- **Architecture Grind Skills** (collection): assembling architecture-specific agent skills for documentation and design-development tasks. `id:thearchitecturegrind-ag-skills`
- **awesome-ai-archviz** (collection): Use to look for more architectural visualization tools. `id:quantgeekdev-awesome-ai-archviz`
- **blender-for-architecture** (agent-skill): Use to catch geometry faults before spending time on renders. `id:pereljon-blender-for-architecture`
- **blueprint house skill** (agent-skill): Use for scripted house models that can be edited and re-rendered. `id:nyxera0x-blueprint`
- **floorplan-to-3d-home** (agent-skill): the plan is a PDF and dimensions must follow the drawing. `id:drkhaledalrefay-floorplan-to-3d-home`
- **Interior design skills (lelemilee)** (collection): Use to go from a client's floor plan to a first 3D model. `id:lelemilee-interior-design-skills`
- **interior-restyle** (agent-skill): Use to show a buyer the same layout in another style. `id:okirasov-interior-restyle`

### MCP servers and agent tools (5) - full detail: [architecture-and-construction/mcp-servers-and-agent-tools.md](architecture-and-construction/mcp-servers-and-agent-tools.md)

- **Revit MCP (Original)** (agent-tool): Connecting an AI assistant to Revit modeling workflows; inspect archived upstream before considering it for a new integration. `id:revit-mcp-original`
- **BIMwright RVT MCP** (agent-tool): Evaluating a Revit MCP integration for AI-assisted BIM automation; confirm supported Revit version and setup. `id:bimwright-rvt-mcp`
- **Horizun Revit MCP** (agent-tool): Use only if you have Revit on Windows. `id:horizungroup-horizun-revit-mcp`
- **idfkit-mcp** (agent-tool): an agent should run energy studies; simulation needs EnergyPlus installed. `id:idfkit-idfkit-mcp`
- **MCP Servers for Revit (Sparx Fork)** (agent-tool): Exploring a C# MCP bridge for Revit automation and agent-driven BIM editing; compare with other Revit MCP implementations. `id:mcp-servers-for-revit-sparx-fork`

### Frameworks, libraries and SDKs (17) - full detail: [architecture-and-construction/frameworks-libraries-and-sdks.md](architecture-and-construction/frameworks-libraries-and-sdks.md)

- **engine_web-ifc** (library): reading and writing IFC files in the browser at native speed. `id:thatopen-engine-web-ifc`
- **IfcOpenShell** (library): reading, writing or checking BIM models in code. `id:ifcopenshell-ifcopenshell`
- **pyRevit** (framework): automating Autodesk Revit with Python. `id:pyrevitlabs-pyrevit`
- **ArchLang** (library): an agent should write and correct a floor plan as cheap, diffable text. `id:chanmeng666-archlang`
- **Building Tools** (library): Use to block out a house with openings before detailed modelling or export. `id:ranjian0-building-tools`
- **BuildingNodes** (library): Use to study panel-based facade generation; get permission before reusing its code. `id:durman-buildingnodes`
- **ComfyUI Pascal Editor** (library): Combining AI image workflows in ComfyUI with architectural 3D editing in Pascal Editor. `id:comfyui-pascal-editor`
- **Delatin** (library): Use to draw a parcel's terrain in the browser without a very heavy model. `id:mapbox-delatin`
- **engine_components** (library): building BIM viewers and tools on the web. `id:thatopen-engine-components`
- **IFC-Lite** (library): you need lightweight browser-based IFC viewing or want to expose BIM data to agents through MCP without a heavy desktop application. `id:ifc-lite`
- **Pynite** (library): Use for early structural checks; a licensed engineer still signs off. `id:jwock82-pynite`
- **QTO Buccaneer** (library): Use for scripted, custom quantity extraction and design-to-cost metrics from IFC models when a full ERP is too heavy. `id:qto-buccaneer`
- **sectionproperties** (library): a custom beam or profile needs its section properties. `id:robbievanleeuwen-section-properties`
- **Speckle connectors (speckle-sharp)** (framework): moving design data between AEC applications. `id:specklesystems-speckle-sharp`
- **three-edge-projection** (library): Use to compute clean 2D line views of a mesh in the browser. `id:gkjohnson-three-edge-projection`
- **TopologicPy** (library): Use to analyse how rooms and spaces connect. `id:wassimj-topologicpy`
- **xeokit SDK** (sdk): building a browser BIM viewer that must open large IFC or point-cloud files fast without a game engine. `id:xeokit-sdk`

### Apps, platforms, APIs and websites (52) - full detail: [architecture-and-construction/apps-platforms-apis-and-websites.md](architecture-and-construction/apps-platforms-apis-and-websites.md)

- **Bonsai BIM** (app): you must author or edit real IFC BIM models without a Revit license, especially when the rest of the pipeline already lives in Blender. `id:bonsai-bim`
- **mnml.ai** (platform): Use for instant concept-quality renders from rough massing models or sketches before committing to a full render pipeline. `id:mnml-ai`
- **TestFit** (platform): Use for rapid feasibility studies answering how many units or how much area fits a parcel before any concept design begins. `id:testfit`
- **Twinmotion** (app): Use for fast client walkthrough videos and real-time presentations of BIM models with minimal setup time. `id:twinmotion`
- **3D New Era** (app): you want to describe a room or house and get an editable 3D design. `id:3dneweraai-3d-new-era-ai`
- **ai-floorplan-3d** (utility): Use to keep a house model accurate while an agent changes it. `id:rbritta-ai-floorplan-3d`
- **Arcada** (app): you need a simple 2D planner or code to build one from. `id:mehanix-arcada`
- **ArchiVinci** (platform): Use for rapid client-facing visualization of design directions when a full render pipeline is not yet set up. `id:archivinci`
- **ArkDesign** (platform): Use for developer-grade feasibility-to-schematic work where yield studies must respect building codes. `id:arkdesign-ai`
- **Autodesk Revit** (app): a project requires the industry-standard BIM authoring environment that Revit MCP servers and add-ins in this collection attach to. `id:autodesk-revit`
- **Bidwright** (platform): Use for contractor-style workflows where drawing/model takeoff must stay linked to the quote lines it drives. `id:bidwright`
- **BIMCraft** (app): exploring fully agent-driveable BIM authoring outside the Autodesk ecosystem; early-stage project, so evaluate model compatibility first. `id:bimcraft`
- **BimCraft (CadCraft)** (app): you want to model a building in the browser with nothing to install; a different project from IPedrax/BIMCraft. `id:getcadcraft-bimcraft`
- **BimCraft older builds (Vibeclones mirror)** (app): Use only to open or compare an older CadCraft BimCraft release; take current builds from getcadcraft/bimcraft. `id:vibeclones-bimcraft`
- **BIMserver** (platform): you need a server to store and query BIM models. `id:opensourcebim-bimserver`
- **Bolster** (platform): a building company needs estimating plus client-facing proposal presentation in one system; compare Handoff and Buildxact. `id:bolster`
- **Buildxact** (platform): a builder needs estimating tied to scheduling and job management rather than estimating alone. `id:buildxact`
- **City Energy Analyst** (app): planning energy for a village or cluster of buildings. `id:architecture-building-systems-cityenergyanalyst`
- **Cloud2BIM** (utility): a scan of an existing building should become a model draft. `id:vaclavnezerka-cloud2bim`
- **D5 Render** (app): Use for high-quality real-time renders and walkthroughs with less setup than Unreal Engine and a gentler learning curve. `id:d5-render`
- **Dynamo** (app): automating design tasks with visual programming in Revit. `id:dynamods-dynamo`
- **EnergyPlus** (app): Use to estimate heating, cooling and water use of a design. `id:natlabrockies-energyplus`
- **Finch** (platform): iterating floorplans with constraint optimization while staying inside professional authoring tools. `id:finch3d`
- **Getfloorplan** (platform): finished plans must become polished sales materials quickly without manual visualization work. `id:getfloorplan`
- **Handoff** (platform): you want AI-generated construction estimates without manual takeoff spreadsheets; compare Bolster and Buildxact. `id:handoff-ai`
- **Higharc** (platform): scoping buyer-facing interactive home configurators for production builders rather than one-off custom homes. `id:higharc`
- **house-planner** (app): a house must be planned on its real plot with utilities and costs. `id:egmalt-house-planner`
- **Hypar** (platform): Use for programmatic building layout experiments where rules are expressed as code rather than drawn by hand. `id:hypar`
- **IfcSheet** (app): the model is IFC and you want an open-source drawing set an agent can produce. `id:bimvoice-ifcsheet`
- **Ladybug Tools** (platform): sun studies, daylight autonomy or energy performance should inform real design decisions instead of guesses. `id:ladybug-tools`
- **Maket** (platform): Use for early-stage residential plan exploration when requirements can be stated as text and many variants are wanted fast. `id:maket-ai`
- **Massing** (platform): prototyping self-hosted BIM workflows around open IFC data rather than locked commercial ecosystems; validate the broad feature claims with viewer and `id:massing`
- **MutinyBIM** (app): you want collaborative BIM in the browser with agent help. `id:permitzip-mutinybim`
- **NeonPlan 3D** (app): a finished house plan should double as its smart home dashboard. `id:mastershort-neonplan3d`
- **Occlusia** (platform): Use to get office-standard 2D drawings from a 3D model without building the drawing engine. `id:occlusia`
- **Open Construction Simulator** (app): Exploring construction-site simulation and robotics-oriented construction modeling workflows. `id:open-construction-simulator`
- **OpenConstruction ERP** (platform): Evaluating construction project management, quantity takeoff, budgeting and cost estimation in one ERP system. `id:openconstruction-erp`
- **OpenConstructionDesign** (app): experimenting with agent-driven BIM editing through MCP with preview-then-apply semantics; young project, so prototype before production reliance. `id:openconstructiondesign`
- **OpenPlan3D** (app): Use to draw or scan a home and export a measured plan. `id:laanlabs-openplan3d`
- **OpenTakeoff** (app): a plan set has to become quantities and a price. `id:kentucky-ai-opentakeoff`
- **Pascal Editor** (app): Editing or automating architectural 3D models and scan-to-BIM processes through a web editor, CLI or agent interface. `id:pascal-editor`
- **Radiance** (app): daylight or glare must be calculated rather than guessed. `id:lbnl-eta-radiance`
- **Rayon** (platform): Use for fast collaborative early-stage architectural design in the browser, especially when non-CAD stakeholders must participate. `id:rayon`
- **REimagineHome** (platform): Use for fast client-facing interior style variants and virtual staging of existing rooms without any 3D work. `id:reimaginehome`
- **Roomsmith** (app): Use for redesign proposals of an existing room. `id:rumeasiyan-roomsmith`
- **speckle-server** (platform): AEC teams need to exchange and version design data. `id:specklesystems-speckle-server`
- **Sweet Home 3D** (app): Use to draft a furnished plan quickly without CAD skills. `id:sweet-home-3d`
- **VEXOS by The Render Pros** (platform): Use as a benchmark or vendor when scoping interactive sales-gallery experiences for property developments; not a downloadable tool. `id:the-render-pros-vexos`
- **Vibe3D** (platform): you need the no-code version of a floor-plan-to-3D-to-cinematic-video pipeline; the code alternative is the Claude+Blender+Seedance workflow documente `id:vibe3d`
- **WebODM** (app): drone photos of a plot should become a map and terrain. `id:webodm-webodm`
- **WhiteboxTools** (utility): Use for terrain analysis of a site's elevation data, slope, drainage and watershed questions before design decisions. `id:whitebox-tools`
- **xeokit BIM viewer** (app): people must view a model in the browser. `id:xeokit-xeokit-bim-viewer`

### Models, research and datasets (5) - full detail: [architecture-and-construction/models-research-and-datasets.md](architecture-and-construction/models-research-and-datasets.md)

- **floorplan-to-3d** (model): an existing plan image should become rough 3D walls. `id:yytsi-floorplan-to-3d`
- **Microsoft US Building Footprints** (dataset): Use to draw building shapes on a city map when local data lacks them. `id:microsoft-usbuildingfootprints`
- **National Wetlands Inventory** (dataset): Use for a first screen of wet areas on a site before paying for a field survey. `id:fws-national-wetlands-inventory`
- **OpenConstruction Estimate (DDC CWICR)** (dataset): Looking up construction cost items and resources to support estimating, BOQs and agent-based cost research; verify regional and currency coverage. `id:openconstruction-estimate-ddc-cwicr`
- **Ventura County GIS Data Downloads** (dataset): Use as the official starting point for parcel and map layers in Ventura County. `id:ventura-county-gis-downloads`

### Learning, examples and other (7) - full detail: [architecture-and-construction/learning-examples-and-other.md](architecture-and-construction/learning-examples-and-other.md)

- **Architectural Design Pipeline** (repository): Generating consistent architectural concept deliverables and drawings from one parametric building definition. `id:architectural-design-pipeline`
- **FloorplanToBlender3d** (repository): Use at the intake stage when a client supplies plan images or PDFs and you need a first-pass 3D shell generated automatically instead of traced by han `id:floorplan-to-blender3d`
- **AEC Model Bridge** (repository): giving AI assistants read access to a live Revit model and approval-gated write operations instead of uncontrolled edits. `id:aec-model-bridge`
- **AI Atelier Playbook** (digital-product): implementing the surveyor/jury/detailing/QC agent decomposition for architectural drawing production; the evidence briefing grades its claims. `id:ai-atelier-playbook`
- **Mr Mak Workspace** (repository): Use as a reference structure when building an agent-driven architecture production workspace. `id:mr-mak-workspace`
- **roomGPT** (repository): Use as a self-hostable quick interior restyle mockup tool or as the reference implementation for building your own redesign service. `id:roomgpt`
- **Scene Inlay** (digital-product): building a custom interactive property-sales application on Unreal Engine rather than starting from an empty project. `id:scene-inlay`

