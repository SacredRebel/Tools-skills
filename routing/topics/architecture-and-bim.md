# Topic: Architecture, BIM and construction

IFC and BIM libraries, Revit automation and MCP, design pipelines and construction tools.

- Entries: 80 across 13 categories
- Categories to also check: [`Architecture & Construction`](../categories/architecture-and-construction.md), [`CAD & Parametric Design`](../categories/cad-and-parametric-design.md)
- Router: [ROUTER.md](../ROUTER.md)

## Start here (editor's picks for this topic)

- **IfcOpenShell** (library, LGPL-3.0) Open-source IFC library and geometry engine for reading, writing and analyzing BIM models in Python and C++. _Use when:_ reading, writing or checking BIM models in code. <https://github.com/IfcOpenShell/IfcOpenShell> `id:ifcopenshell-ifcopenshell`
- **Revit MCP (Original)** (agent-tool, MIT) Original AI-powered Autodesk Revit modeling MCP integration. The upstream repository is archived. _Use when:_ Connecting an AI assistant to Revit modeling workflows; inspect archived upstream before considering it for a new integration. <https://github.com/mcp-servers-for-revit/revit-mcp> `id:revit-mcp-original`
- **engine_web-ifc** (library, MPL-2.0) Reading and writing IFC files with Javascript, at native speeds. _Use when:_ reading and writing IFC files in the browser at native speed. <https://github.com/ThatOpen/engine_web-ifc> `id:thatopen-engine-web-ifc`
- **pyRevit** (framework, GPL-3.0) Rapid Application Development (RAD) Environment for Autodesk Revit® _Use when:_ automating Autodesk Revit with Python. <https://github.com/pyrevitlabs/pyRevit> `id:pyrevitlabs-pyrevit`

## How to use this file (do not skip)

1. Write down the task as 2-6 needs (for example: caption, animate, render, add sound).
2. Read EVERY group heading below and the full list under each group that could touch a need. Do not stop at the first match; popular tools are not always the best fit.
3. Shortlist 1-3 candidates per need. Prefer entries marked featured in the shortlist, then compare licence, kind, maintenance and fit.
4. Answer with a TOOL PLAN table: need | chosen tool (url) | why it fits | how to use it in this workflow | fallback.
5. Add a line `Considered and rejected:` naming relevant tools you did not pick and why. This proves you read the list.
6. If a need is not covered here, say so and check the related files linked at the top before searching elsewhere.
7. Links are not installed tools. Check licence, security and cost upstream and ask the user before installing, paying or running third-party code.

## Everything tagged for this topic

Large list (80 entries): every entry is listed below in brief. Open the group file for full descriptions of any candidate.

### Agent skills and collections (8) - full detail: [architecture-and-bim/agent-skills-and-collections.md](architecture-and-bim/agent-skills-and-collections.md)

- **Agent-Skills-for-Context-Engineering** (collection): you want skills that teach agents context engineering and multi-agent architecture patterns. `id:muratcankoylan-agent-skills-for-context-engineering`
- **Architectural Concept Design Agent Skill** (agent-skill): Equipping an AI coding agent to transform an architectural brief into validated drawings, visualizations and area calculations. `id:architectural-concept-design-agent-skill`
- **Architecture Grind Skills** (collection): assembling architecture-specific agent skills for documentation and design-development tasks. `id:thearchitecturegrind-ag-skills`
- **blender-for-architecture** (agent-skill): Use to catch geometry faults before spending time on renders. `id:pereljon-blender-for-architecture`
- **blueprint house skill** (agent-skill): Use for scripted house models that can be edited and re-rendered. `id:nyxera0x-blueprint`
- **DDC construction skills** (collection): an agent needs a ready procedure for a construction office task. `id:datadrivenconstruction-ddc-skills-for-ai-agents-in-construction`
- **floorplan-to-3d-home** (agent-skill): the plan is a PDF and dimensions must follow the drawing. `id:drkhaledalrefay-floorplan-to-3d-home`
- **Interior design skills (lelemilee)** (collection): Use to go from a client's floor plan to a first 3D model. `id:lelemilee-interior-design-skills`

### MCP servers and agent tools (4) - full detail: [architecture-and-bim/mcp-servers-and-agent-tools.md](architecture-and-bim/mcp-servers-and-agent-tools.md)

- **Revit MCP (Original)** (agent-tool): Connecting an AI assistant to Revit modeling workflows; inspect archived upstream before considering it for a new integration. `id:revit-mcp-original`
- **BIMwright RVT MCP** (agent-tool): Evaluating a Revit MCP integration for AI-assisted BIM automation; confirm supported Revit version and setup. `id:bimwright-rvt-mcp`
- **Horizun Revit MCP** (agent-tool): Use only if you have Revit on Windows. `id:horizungroup-horizun-revit-mcp`
- **MCP Servers for Revit (Sparx Fork)** (agent-tool): Exploring a C# MCP bridge for Revit automation and agent-driven BIM editing; compare with other Revit MCP implementations. `id:mcp-servers-for-revit-sparx-fork`

### Frameworks, libraries and SDKs (15) - full detail: [architecture-and-bim/frameworks-libraries-and-sdks.md](architecture-and-bim/frameworks-libraries-and-sdks.md)

- **BMAD-METHOD** (framework): you want a full agile agent team method with analyst, PM, architect and dev roles from PRD to code. `id:bmad-code-org-bmad-method`
- **engine_web-ifc** (library): reading and writing IFC files in the browser at native speed. `id:thatopen-engine-web-ifc`
- **IfcOpenShell** (library): reading, writing or checking BIM models in code. `id:ifcopenshell-ifcopenshell`
- **pyRevit** (framework): automating Autodesk Revit with Python. `id:pyrevitlabs-pyrevit`
- **Aegis** (framework): you want coding agents kept architecture-aware with baseline and drift checks. `id:ganyuanran-aegis`
- **ArchLang** (library): an agent should write and correct a floor plan as cheap, diffable text. `id:chanmeng666-archlang`
- **ComfyUI Pascal Editor** (library): Combining AI image workflows in ComfyUI with architectural 3D editing in Pascal Editor. `id:comfyui-pascal-editor`
- **diagrams** (library): drawing cloud architecture diagrams from Python code. `id:mingrammer-diagrams`
- **engine_components** (library): building BIM viewers and tools on the web. `id:thatopen-engine-components`
- **IFC-Lite** (library): you need lightweight browser-based IFC viewing or want to expose BIM data to agents through MCP without a heavy desktop application. `id:ifc-lite`
- **iTwin.js** (library): building a large digital twin product on the web. `id:itwin-itwinjs-core`
- **pythonocc-core** (library): you need Python access to the OpenCascade CAD kernel. `id:tpaviot-pythonocc-core`
- **QTO Buccaneer** (library): Use for scripted, custom quantity extraction and design-to-cost metrics from IFC models when a full ERP is too heavy. `id:qto-buccaneer`
- **Speckle connectors (speckle-sharp)** (framework): moving design data between AEC applications. `id:specklesystems-speckle-sharp`
- **xeokit SDK** (sdk): building a browser BIM viewer that must open large IFC or point-cloud files fast without a game engine. `id:xeokit-sdk`

### Apps, platforms, APIs and websites (39) - full detail: [architecture-and-bim/apps-platforms-apis-and-websites.md](architecture-and-bim/apps-platforms-apis-and-websites.md)

- **Bonsai BIM** (app): you must author or edit real IFC BIM models without a Revit license, especially when the rest of the pipeline already lives in Blender. `id:bonsai-bim`
- **3D New Era** (app): you want to describe a room or house and get an editable 3D design. `id:3dneweraai-3d-new-era-ai`
- **ai-floorplan-3d** (utility): Use to keep a house model accurate while an agent changes it. `id:rbritta-ai-floorplan-3d`
- **Anthropic: building effective agents** (website): architecting multi-agent systems and deciding between workflows and autonomous agents. `id:anthropic-building-effective-agents`
- **Arcada** (app): you need a simple 2D planner or code to build one from. `id:mehanix-arcada`
- **Autodesk Revit** (app): a project requires the industry-standard BIM authoring environment that Revit MCP servers and add-ins in this collection attach to. `id:autodesk-revit`
- **Bidwright** (platform): Use for contractor-style workflows where drawing/model takeoff must stay linked to the quote lines it drives. `id:bidwright`
- **BIMCraft** (app): exploring fully agent-driveable BIM authoring outside the Autodesk ecosystem; early-stage project, so evaluate model compatibility first. `id:bimcraft`
- **BimCraft (CadCraft)** (app): you want to model a building in the browser with nothing to install; a different project from IPedrax/BIMCraft. `id:getcadcraft-bimcraft`
- **BimCraft older builds (Vibeclones mirror)** (app): Use only to open or compare an older CadCraft BimCraft release; take current builds from getcadcraft/bimcraft. `id:vibeclones-bimcraft`
- **BIMserver** (platform): you need a server to store and query BIM models. `id:opensourcebim-bimserver`
- **Bolster** (platform): a building company needs estimating plus client-facing proposal presentation in one system; compare Handoff and Buildxact. `id:bolster`
- **Buildxact** (platform): a builder needs estimating tied to scheduling and job management rather than estimating alone. `id:buildxact`
- **Cloud2BIM** (utility): a scan of an existing building should become a model draft. `id:vaclavnezerka-cloud2bim`
- **Dynamo** (app): automating design tasks with visual programming in Revit. `id:dynamods-dynamo`
- **Finch** (platform): iterating floorplans with constraint optimization while staying inside professional authoring tools. `id:finch3d`
- **GAVETA apartment picker (Daniil Filatov)** (website): Use as a design reference for a property picker; the maker's terms forbid reselling it as a template. `id:filatov-gaveta-web-system`
- **Handoff** (platform): you want AI-generated construction estimates without manual takeoff spreadsheets; compare Bolster and Buildxact. `id:handoff-ai`
- **Higharc** (platform): scoping buyer-facing interactive home configurators for production builders rather than one-off custom homes. `id:higharc`
- **house-planner** (app): a house must be planned on its real plot with utilities and costs. `id:egmalt-house-planner`
- **Hypar** (platform): Use for programmatic building layout experiments where rules are expressed as code rather than drawn by hand. `id:hypar`
- **IfcSheet** (app): the model is IFC and you want an open-source drawing set an agent can produce. `id:bimvoice-ifcsheet`
- **Massing** (platform): prototyping self-hosted BIM workflows around open IFC data rather than locked commercial ecosystems; validate the broad feature claims with viewer and `id:massing`
- **MutinyBIM** (app): you want collaborative BIM in the browser with agent help. `id:permitzip-mutinybim`
- **NeonPlan 3D** (app): a finished house plan should double as its smart home dashboard. `id:mastershort-neonplan3d`
- **Occlusia** (platform): Use to get office-standard 2D drawings from a 3D model without building the drawing engine. `id:occlusia`
- **Open Construction Simulator** (app): Exploring construction-site simulation and robotics-oriented construction modeling workflows. `id:open-construction-simulator`
- **OpenConstruction ERP** (platform): Evaluating construction project management, quantity takeoff, budgeting and cost estimation in one ERP system. `id:openconstruction-erp`
- **OpenConstructionDesign** (app): experimenting with agent-driven BIM editing through MCP with preview-then-apply semantics; young project, so prototype before production reliance. `id:openconstructiondesign`
- **OpenPlan3D** (app): Use to draw or scan a home and export a measured plan. `id:laanlabs-openplan3d`
- **Pascal Editor** (app): Editing or automating architectural 3D models and scan-to-BIM processes through a web editor, CLI or agent interface. `id:pascal-editor`
- **Roomsmith** (app): Use for redesign proposals of an existing room. `id:rumeasiyan-roomsmith`
- **SketchCraft** (app): you want SketchUp-style modeling without SketchUp. `id:jasonsutter87-sketchcraft`
- **SolidKG** (utility): you want an advanced knowledge graph of a codebase for agents. `id:valid-systems-solidkg`
- **speckle-server** (platform): AEC teams need to exchange and version design data. `id:specklesystems-speckle-server`
- **Stack Picker** (app): you want a clickable stack chooser for your own site or a lead magnet. `id:jensheitmann-stack-picker`
- **Sweet Home 3D** (app): Use to draft a furnished plan quickly without CAD skills. `id:sweet-home-3d`
- **Vibe3D** (platform): you need the no-code version of a floor-plan-to-3D-to-cinematic-video pipeline; the code alternative is the Claude+Blender+Seedance workflow documente `id:vibe3d`
- **xeokit BIM viewer** (app): people must view a model in the browser. `id:xeokit-xeokit-bim-viewer`

### Models, research and datasets (3) - full detail: [architecture-and-bim/models-research-and-datasets.md](architecture-and-bim/models-research-and-datasets.md)

- **floorplan-to-3d** (model): an existing plan image should become rough 3D walls. `id:yytsi-floorplan-to-3d`
- **LADBS Building Permits Issued 2020-present** (dataset): prospecting construction or real-estate services in LA - filter new permits by type and value to find active projects and their contractors, as demons `id:ladbs-building-permits`
- **OpenConstruction Estimate (DDC CWICR)** (dataset): Looking up construction cost items and resources to support estimating, BOQs and agent-based cost research; verify regional and currency coverage. `id:openconstruction-estimate-ddc-cwicr`

### Learning, examples and other (11) - full detail: [architecture-and-bim/learning-examples-and-other.md](architecture-and-bim/learning-examples-and-other.md)

- **Architectural Design Pipeline** (repository): Generating consistent architectural concept deliverables and drawings from one parametric building definition. `id:architectural-design-pipeline`
- **AEC Model Bridge** (repository): giving AI assistants read access to a live Revit model and approval-gated write operations instead of uncontrolled edits. `id:aec-model-bridge`
- **agentic-engineering-book** (repository): you want a comprehensive guide to building agentic systems. `id:jayminwest-agentic-engineering-book`
- **AI Atelier Playbook** (digital-product): implementing the surveyor/jury/detailing/QC agent decomposition for architectural drawing production; the evidence briefing grades its claims. `id:ai-atelier-playbook`
- **apartment3d** (example): Use to study turning a plan image into a clickable unit viewer. `id:bayasakh-ai-apartment3d`
- **Aster House** (example): Use to study how a full unit picker handles filters, links and weak devices. `id:tryharder782-aster-house`
- **how-claude-code-works** (repository): you want to understand how Claude Code works inside, to design better workflows. `id:windy3f3f3f3f-how-claude-code-works`
- **intent-driven-template** (example): you want a template that combines specs, ADRs, C4 diagrams and Gherkin for architecture-led AI development. `id:intent-driven-dev-intent-driven-template`
- **Mr Mak Workspace** (repository): Use as a reference structure when building an agent-driven architecture production workspace. `id:mr-mak-workspace`
- **Sunny Acres** (repository): Use as a small, readable example of splitting game rules from drawing. `id:stickn6-sunny-acres`
- **Twitter recommendation algorithm (2023 source)** (repository): you want to study how a large feed system is assembled; for current X behavior use xai-org/x-algorithm. `id:twitter-the-algorithm`

