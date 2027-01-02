# Topic: Architecture AI pipeline: plans to real 3D concepts

The full rail system for architecture work: plan intake and floorplan parsing, photogrammetry, site/GIS/terrain and urban context, feasibility and generative planning, BIM authoring and IFC, 3D modeling and AI asset generation, real-product catalogs, rendering/walkthroughs/AI archviz, quantities and delivery. Read workflows/architecture-ai-pipeline.md first - it is the stage-by-stage verdict map.

- Entries: 191 across 14 categories
- Categories to also check: [`Architecture & Construction`](../categories/architecture-and-construction.md), [`CAD & Parametric Design`](../categories/cad-and-parametric-design.md), [`3D & Immersive`](../categories/3d-and-immersive.md)
- Router: [ROUTER.md](../ROUTER.md)

## Start here (editor's picks for this topic)

- **FloorplanToBlender3d** (repository) Open-source pipeline detecting walls, doors, windows and rooms in 2D floorplan images with computer vision and rebuilding them as 3D Blender models. _Use when:_ Use at the intake stage when a client supplies plan images or PDFs and you need a first-pass 3D shell generated automatically instead of traced by hand. <https://github.com/grebtsew/FloorplanToBlender3d> `id:floorplan-to-blender3d`
- **Blender-OSM** (app) Blender add-on importing OpenStreetMap data as 3D: buildings with real heights, roads, water and terrain, with satellite imagery overlay. _Use when:_ a project needs the real urban context around a site as a 3D massing environment in minutes rather than modeled by hand. <https://github.com/vvoovv/blender-osm> `id:blender-osm`
- **TestFit** (platform) Real-time generative site feasibility: instant multifamily, industrial and parking layouts with unit counts, yield and cost feedback while editing constraints. _Use when:_ Use for rapid feasibility studies answering how many units or how much area fits a parcel before any concept design begins. <https://testfit.io> `id:testfit`
- **Bonsai BIM** (app) Free open-source BIM authoring inside Blender: native IFC creation and editing, drawings, quantities and IFC4 support, built on IfcOpenShell. _Use when:_ you must author or edit real IFC BIM models without a Revit license, especially when the rest of the pipeline already lives in Blender. <https://bonsaibim.org> `id:bonsai-bim`
- **IfcOpenShell** (library, LGPL-3.0) Open-source IFC library and geometry engine for reading, writing and analyzing BIM models in Python and C++. _Use when:_ reading, writing or checking BIM models in code. <https://github.com/IfcOpenShell/IfcOpenShell> `id:ifcopenshell-ifcopenshell`
- **Microsoft TRELLIS** (model) Microsoft's open-source 3D asset generation model turning images or text into detailed textured GLB assets via structured latent radiance fields. _Use when:_ generating textured 3D props, furniture or product models from reference images at higher quality than fast baselines, locally and free. <https://github.com/microsoft/TRELLIS> `id:trellis`
- **3D Warehouse** (collection) Huge free library of real manufacturer products, furniture and building components as SketchUp models, convertible to glTF and OBJ. _Use when:_ populating interiors with actual branded real-world products and furniture rather than generic placeholders. <https://3dwarehouse.sketchup.com> `id:sketchup-3d-warehouse`
- **Twinmotion** (app) Real-time archviz application with one-click sync from CAD and BIM tools, fast high-quality stills, animations and walkthroughs; free for many use cases. _Use when:_ Use for fast client walkthrough videos and real-time presentations of BIM models with minimal setup time. <https://www.twinmotion.com> `id:twinmotion`
- **mnml.ai** (platform) AI rendering platform for architecture: converts sketches, massing screenshots or CAD exports into photorealistic renders in seconds, with style control. _Use when:_ Use for instant concept-quality renders from rough massing models or sketches before committing to a full render pipeline. <https://mnml.ai> `id:mnml-ai`
- **Blender MCP** (agent-tool, MIT) Third-party MCP integration for prompt-assisted 3D modelling, scene creation and manipulation in Blender. Not made by the Blender project; the PyPI package is now mcp-for-blender. _Use when:_ you want an AI agent to build or edit Blender scenes through MCP; it is community-made, not official. <https://github.com/ahujasid/blender-mcp> `id:ahujasid-blender-mcp`
- **AEC Model Bridge** (repository) Open-source MCP server and native Revit add-in for live model inspection, QA checks and controlled AI-assisted changes, where writes are drafted as plans, reviewed in a Revit panel and executed only after approval. _Use when:_ giving AI assistants read access to a live Revit model and approval-gated write operations instead of uncontrolled edits. <https://github.com/Sam-AEC/aec-model-bridge> `id:aec-model-bridge`
- **engine_web-ifc** (library, MPL-2.0) Reading and writing IFC files with Javascript, at native speeds. _Use when:_ reading and writing IFC files in the browser at native speed. <https://github.com/ThatOpen/engine_web-ifc> `id:thatopen-engine-web-ifc`
- **engine_components** (library, MIT) Open BIM components for the web: build IFC viewers and tools on three.js. _Use when:_ building BIM viewers and tools on the web. <https://github.com/ThatOpen/engine_components> `id:thatopen-engine-components`

Step-by-step guide: [`workflows/architecture-ai-pipeline.md`](../../workflows/architecture-ai-pipeline.md)

**Cautions:** MCP bridges into authoring tools (Revit, Blender, AutoCAD) execute with host privileges - prefer approval-gated bridges and review before connecting. SaaS feasibility/AI-render stages upload client plans - check privacy posture first. Licenses: CC0 assets are safe, CC-BY needs attribution, marketplace and SaaS outputs need commercial-use terms checked. The estimation stage is thin in open tooling; quantities should come from the IFC model itself.

## How to use this file (do not skip)

1. Write down the task as 2-6 needs (for example: caption, animate, render, add sound).
2. Read EVERY group heading below and the full list under each group that could touch a need. Do not stop at the first match; popular tools are not always the best fit.
3. Shortlist 1-3 candidates per need. Prefer entries marked featured in the shortlist, then compare licence, kind, maintenance and fit.
4. Answer with a TOOL PLAN table: need | chosen tool (url) | why it fits | how to use it in this workflow | fallback.
5. Add a line `Considered and rejected:` naming relevant tools you did not pick and why. This proves you read the list.
6. If a need is not covered here, say so and check the related files linked at the top before searching elsewhere.
7. Links are not installed tools. Check licence, security and cost upstream and ask the user before installing, paying or running third-party code.

## Everything tagged for this topic

Large list (191 entries): every entry is listed below in brief. Open the group file for full descriptions of any candidate.

### Agent skills and collections (11) - full detail: [architecture-ai-pipeline/agent-skills-and-collections.md](architecture-ai-pipeline/agent-skills-and-collections.md)

- **3D Warehouse** (collection): populating interiors with actual branded real-world products and furniture rather than generic placeholders. `id:sketchup-3d-warehouse`
- **Blender Skills (EL4CTEO)** (agent-skill): you want an agent to follow real Blender production workflows from modeling to export. `id:el4cteo-blender-skills`
- **anidoodle** (agent-skill): an agent should draw illustrations and looping animations in code. `id:alexgreensh-anidoodle`
- **Architectural Concept Design Agent Skill** (agent-skill): Equipping an AI coding agent to transform an architectural brief into validated drawings, visualizations and area calculations. `id:architectural-concept-design-agent-skill`
- **awesome-ai-archviz** (collection): Use to look for more architectural visualization tools. `id:quantgeekdev-awesome-ai-archviz`
- **CADCraft Corpus** (collection): you need sample DXF and DWG files for testing CAD import and export. `id:storytold-cadcraft-corpus`
- **DDC construction skills** (collection): an agent needs a ready procedure for a construction office task. `id:datadrivenconstruction-ddc-skills-for-ai-agents-in-construction`
- **Interior design skills (lelemilee)** (collection): Use to go from a client's floor plan to a first 3D model. `id:lelemilee-interior-design-skills`
- **interior-restyle** (agent-skill): Use to show a buyer the same layout in another style. `id:okirasov-interior-restyle`
- **opus-video-skills** (agent-skill): exploring code-generated video skills. `id:tuzhechen2005-opus-video-skills`
- **umbrella** (collection): you want a large set of small TypeScript packages for geometry, colour, hex grids and generative systems. `id:thi-ng-umbrella`

### MCP servers and agent tools (8) - full detail: [architecture-ai-pipeline/mcp-servers-and-agent-tools.md](architecture-ai-pipeline/mcp-servers-and-agent-tools.md)

- **freecad-mcp** (agent-tool): an agent should drive FreeCAD through MCP. `id:neka-nat-freecad-mcp`
- **Revit MCP (Original)** (agent-tool): Connecting an AI assistant to Revit modeling workflows; inspect archived upstream before considering it for a new integration. `id:revit-mcp-original`
- **Aleph** (agent-tool): you want to give an LLM satellite imagery, terrain and building data of a location. `id:belluxx-aleph`
- **BIMwright RVT MCP** (agent-tool): Evaluating a Revit MCP integration for AI-assisted BIM automation; confirm supported Revit version and setup. `id:bimwright-rvt-mcp`
- **gis-mcp** (agent-tool): you want an MCP server that connects an agent to GIS operations such as buffers, intersections and projections. `id:mahdin75-gis-mcp`
- **Horizun Revit MCP** (agent-tool): Use only if you have Revit on Windows. `id:horizungroup-horizun-revit-mcp`
- **MCP Servers for Revit (Sparx Fork)** (agent-tool): Exploring a C# MCP bridge for Revit automation and agent-driven BIM editing; compare with other Revit MCP implementations. `id:mcp-servers-for-revit-sparx-fork`
- **open-streetmap-mcp** (agent-tool): you want an MCP server giving an agent OpenStreetMap search, geocoding and routing with no paid key. `id:jagan-shanmugam-open-streetmap-mcp`

### Frameworks, libraries and SDKs (60) - full detail: [architecture-ai-pipeline/frameworks-libraries-and-sdks.md](architecture-ai-pipeline/frameworks-libraries-and-sdks.md)

- **build123d** (library): you want a modern Python CAD API for precise solids. `id:gumyr-build123d`
- **cadquery** (library): an agent should generate parametric CAD models from Python code. `id:cadquery-cadquery`
- **engine_web-ifc** (library): reading and writing IFC files in the browser at native speed. `id:thatopen-engine-web-ifc`
- **FreeSewing** (library): an agent should generate custom-fit garment patterns programmatically. `id:freesewing-freesewing`
- **IfcOpenShell** (library): reading, writing or checking BIM models in code. `id:ifcopenshell-ifcopenshell`
- **postprocessing** (library): adding film looks and effects to a three.js render. `id:pmndrs-postprocessing`
- **abcjs** (library): you want to render and play ABC notation in a web app. `id:paulrosen-abcjs`
- **Anny** (library): you generate varied realistic body shapes by code. `id:naver-anny`
- **bgfx** (library): writing a custom engine renderer in native code, not for a three.js game. `id:bkaradzic-bgfx`
- **BlenderProc** (library): many scenes or views must be rendered by script. `id:dlr-rm-blenderproc`
- **BOSL2** (library): writing OpenSCAD and you need a rich shape and helper library. `id:belfryscad-bosl2`
- **brepjs** (library): parts or building elements must be exact solids generated from code. `id:andymai-brepjs`
- **canvg** (library): you must rasterize SVG on a canvas in JavaScript. `id:canvg-canvg`
- **ComfyUI Pascal Editor** (library): Combining AI image workflows in ComfyUI with architectural 3D editing in Pascal Editor. `id:comfyui-pascal-editor`
- **css-doodle** (library): generating pattern art and loops with CSS. `id:css-doodle-css-doodle`
- **Delatin** (library): Use to draw a parcel's terrain in the browser without a very heavy model. `id:mapbox-delatin`
- **engine_components** (library): building BIM viewers and tools on the web. `id:thatopen-engine-components`
- **FastNoise2** (library): you need fast procedural noise for terrain, caves or textures and want to design it in a node graph. `id:auburn-fastnoise2`
- **FLIP** (library): pixel counts mislead and you need how different it looks. `id:nvlabs-flip`
- **GarmentCode** (framework): you want sewing patterns defined as Python programs that can be varied and simulated. `id:maria-korosteleva-garmentcode`
- **GaussianSplats3D** (library): showing captured real places; spark is the newer choice. `id:mkkellogg-gaussiansplats3d`
- **geo-three** (library): a game needs real-world ground. `id:tentone-geo-three`
- **godot_heightmap_plugin** (library): sculpting terrain in Godot. `id:zylann-godot-heightmap-plugin`
- **IFC-Lite** (library): you need lightweight browser-based IFC viewing or want to expose BIM data to agents through MCP without a heavy desktop application. `id:ifc-lite`
- **Infographic** (framework): generating infographics from structured data or text. `id:antvis-infographic`
- **isobar** (library): you want to create and manipulate musical patterns for algorithmic composition. `id:ideoforms-isobar`
- **iTwin.js** (library): building a large digital twin product on the web. `id:itwin-itwinjs-core`
- **leafmap** (library): you want interactive maps and geospatial analysis in Python notebooks. `id:opengeos-leafmap`
- **libspatialaudio** (library): you want ambisonic encoding, decoding and binaural rendering in C++. `id:videolan-libspatialaudio`
- **lunasvg** (library): a C++ project needs to render or edit SVG. `id:sammycage-lunasvg`
- **LuxCoreRender** (library): Use for realistic light in final stills; slow without a graphics card. `id:luxcorerender-luxcore`
- **maplibre-contour** (library): you want contour lines generated on the fly from raster elevation tiles in MapLibre. `id:onthegomap-maplibre-contour`
- **meshoptimizer** (library): 3D models load or render too slowly and you want to compress and reorder meshes, for example with gltfpack. `id:zeux-meshoptimizer`
- **Mitsuba 3** (library): Use for scripted or research rendering from Python. `id:mitsuba-renderer-mitsuba3`
- **MLT Multimedia Framework** (framework): an agent should build a long timeline as a file and render it without a window. `id:mltframework-mlt`
- **OpenMVS** (library): you finish a COLMAP solve into a textured mesh on CPU. `id:cdcseacave-openmvs`
- **opensheetmusicdisplay** (library): you want to display MusicXML sheet music in the browser. `id:opensheetmusicdisplay-opensheetmusicdisplay`
- **osmnx** (library): analyzing street networks from OpenStreetMap. `id:gboeing-osmnx`
- **PyGeoHydro** (library): Use to add flood zones, streams and soil data to a land study. `id:hyriver-pygeohydro`
- **pythonocc-core** (library): you need Python access to the OpenCascade CAD kernel. `id:tpaviot-pythonocc-core`
- **QTO Buccaneer** (library): Use for scripted, custom quantity extraction and design-to-cost metrics from IFC models when a full ERP is too heavy. `id:qto-buccaneer`
- **react-map-components-maplibre** (library): you want a React component framework for building GIS-style apps on MapLibre. `id:mapcomponents-react-map-components-maplibre`
- **resvg** (library): you need reliable SVG to PNG conversion in a pipeline. `id:linebender-resvg`
- **Revideo** (framework): you need code-driven video rendered via an API. `id:midrender-revideo`
- **satori** (library): an agent must render a layout to SVG or an OG image without a browser. `id:vercel-satori`
- **Speckle connectors (speckle-sharp)** (framework): moving design data between AEC applications. `id:specklesystems-speckle-sharp`
- **SphereCraft** (library): Use as a reference for a custom WebGPU planet renderer. `id:ai-three-d-spherecraft`
- **Sprite stack engine** (library): you want a lightweight pseudo-3D sprite-stack renderer a chat agent can extend. `id:loktar00-sprite-stack-engine`
- **Terrain3D** (library): a Godot 4 game needs large, sculptable terrain without building your own terrain system. `id:tokisangames-terrain3d`
- **The Forge** (framework): you are building a custom AAA-style engine and want a low-level cross-platform renderer to start from. `id:confettifx-the-forge`
- **thorvg** (library): embedding lightweight SVG and Lottie rendering in an app. `id:thorvg-thorvg`
- **three-gpu-pathtracer** (library): Use for photo-like stills inside a web 3D scene. `id:gkjohnson-three-gpu-pathtracer`
- **three-tile** (library): you want a lightweight 3D tile map and terrain framework on three.js. `id:sxguojf-three-tile`
- **THREE.Terrain** (library): you want procedural terrain generation inside a three.js scene. `id:icecreamyou-three-terrain`
- **threejs-worldgen** (library): you want terrain plus grass presets in one package; new and unproven. `id:ahzs645-threejs-worldgen`
- **turf** (library): doing geospatial analysis in JavaScript. `id:turfjs-turf`
- **vexflow** (library): you want to render music notation and guitar tablature on a page. `id:0xfe-vexflow`
- **Voxel Tools for Godot** (library): you need Minecraft-style or smooth voxel worlds with digging and building in Godot 4. `id:zylann-godot-voxel`
- **WebWorldWind** (library): you want an open NASA SDK for a 3D globe with terrain and imagery layers. `id:nasaworldwind-webworldwind`
- **xeokit SDK** (sdk): building a browser BIM viewer that must open large IFC or point-cloud files fast without a game engine. `id:xeokit-sdk`

### Apps, platforms, APIs and websites (78) - full detail: [architecture-ai-pipeline/apps-platforms-apis-and-websites.md](architecture-ai-pipeline/apps-platforms-apis-and-websites.md)

- **Blender-OSM** (app): a project needs the real urban context around a site as a 3D massing environment in minutes rather than modeled by hand. `id:blender-osm`
- **Bonsai BIM** (app): you must author or edit real IFC BIM models without a Revit license, especially when the rest of the pipeline already lives in Blender. `id:bonsai-bim`
- **CADAM** (app): you want to generate CAD models from text in a web app. `id:adam-cad-cadam`
- **FreeCAD** (app): you want a full free parametric CAD application. `id:freecad-freecad`
- **mnml.ai** (platform): Use for instant concept-quality renders from rough massing models or sketches before committing to a full render pipeline. `id:mnml-ai`
- **openscad** (app): you model 3D parts as code for printing. `id:openscad-openscad`
- **TestFit** (platform): Use for rapid feasibility studies answering how many units or how much area fits a parcel before any concept design begins. `id:testfit`
- **Twinmotion** (app): Use for fast client walkthrough videos and real-time presentations of BIM models with minimal setup time. `id:twinmotion`
- **Zoo Text-to-CAD UI** (app): Reviewing a minimal text-to-CAD frontend or earlier Zoo API interface patterns; avoid assuming active maintenance. `id:zoo-text-to-cad-ui`
- **3D New Era** (app): you want to describe a room or house and get an editable 3D design. `id:3dneweraai-3d-new-era-ai`
- **ArchiVinci** (platform): Use for rapid client-facing visualization of design directions when a full render pipeline is not yet set up. `id:archivinci`
- **Autodesk Revit** (app): a project requires the industry-standard BIM authoring environment that Revit MCP servers and add-ins in this collection attach to. `id:autodesk-revit`
- **basemaps** (utility): you want to generate your own basemap PMTiles and styles from OpenStreetMap, served from static storage. `id:protomaps-basemaps`
- **Basesheet site base plan** (app): Use to get real site context for any US address before drawing a layout. `id:hthillman-site-base-plan`
- **Bidwright** (platform): Use for contractor-style workflows where drawing/model takeoff must stay linked to the quote lines it drives. `id:bidwright`
- **BIMCraft** (app): exploring fully agent-driveable BIM authoring outside the Autodesk ecosystem; early-stage project, so evaluate model compatibility first. `id:bimcraft`
- **BimCraft (CadCraft)** (app): you want to model a building in the browser with nothing to install; a different project from IPedrax/BIMCraft. `id:getcadcraft-bimcraft`
- **BimCraft older builds (Vibeclones mirror)** (app): Use only to open or compare an older CadCraft BimCraft release; take current builds from getcadcraft/bimcraft. `id:vibeclones-bimcraft`
- **BIMserver** (platform): you need a server to store and query BIM models. `id:opensourcebim-bimserver`
- **Blender** (app): a project needs full-featured free 3D authoring, rendering or animation, or as the host application for the many Blender MCP and plugin entries. `id:blender`
- **BlenderGIS** (utility): you want to bring real-world maps, terrain and OSM data into Blender. `id:domlysz-blendergis`
- **Blosm for Blender** (app): Use to block out a city or landscape from real map data; check map and imagery terms before shipping anything. `id:vvoovv-blosm`
- **CAD_Sketcher** (utility): you need constraint-based CAD-style sketching inside Blender. `id:hlorus-cad-sketcher`
- **CADCraft** (app): you need free 2D drafting with familiar AutoCAD-style commands. `id:storytold-cadcraft`
- **chili3d** (app): you want a browser-based 3D CAD that can be AI-assisted. `id:xiangechen-chili3d`
- **Cloud2BIM** (utility): a scan of an existing building should become a model draft. `id:vaclavnezerka-cloud2bim`
- **COLMAP** (utility): turning site or building photos into 3D geometry yourself, free and offline, instead of photogrammetry SaaS. `id:colmap`
- **CQ-editor** (app): you want a GUI to write and preview CadQuery models. `id:cadquery-cq-editor`
- **D5 Render** (app): Use for high-quality real-time renders and walkthroughs with less setup than Unreal Engine and a gentler learning curve. `id:d5-render`
- **Finch** (platform): iterating floorplans with constraint optimization while staying inside professional authoring tools. `id:finch3d`
- **Getfloorplan** (platform): finished plans must become polished sales materials quickly without manual visualization work. `id:getfloorplan`
- **Hypar** (platform): Use for programmatic building layout experiments where rules are expressed as code rather than drawn by hand. `id:hypar`
- **IfcSheet** (app): the model is IFC and you want an open-source drawing set an agent can produce. `id:bimvoice-ifcsheet`
- **Magnific** (platform): Use as the finishing step when AI or draft renders need resolution and micro-detail for client presentation. `id:magnific`
- **Maket** (platform): Use for early-stage residential plan exploration when requirements can be stated as text and many variants are wanted fast. `id:maket-ai`
- **Massing** (platform): prototyping self-hosted BIM workflows around open IFC data rather than locked commercial ecosystems; validate the broad feature claims with viewer and `id:massing`
- **Meshroom** (app): you want open-source photogrammetry to turn photos into textured 3D models. `id:alicevision-meshroom`
- **Meshy AI** (platform): outsourcing asset generation to a hosted API is acceptable and local open models do not reach the needed quality. `id:meshy-ai`
- **MoonRay** (app): Use for offline film-quality renders such as trailers or key art; it does not run in a browser game. `id:openmoonray-moonray`
- **MutinyBIM** (app): you want collaborative BIM in the browser with agent help. `id:permitzip-mutinybim`
- **Nominatim** (utility): you want to self-host OpenStreetMap geocoding; follow the public usage policy if you use osm.org servers. `id:osm-search-nominatim`
- **Obj2Tiles** (utility): you want to turn an OBJ model of a place into 3D Tiles levels of detail. `id:opendronemap-obj2tiles`
- **Occlusia** (platform): Use to get office-standard 2D drawings from a 3D model without building the drawing engine. `id:occlusia`
- **OpenConstruction ERP** (platform): Evaluating construction project management, quantity takeoff, budgeting and cost estimation in one ERP system. `id:openconstruction-erp`
- **OpenConstructionDesign** (app): experimenting with agent-driven BIM editing through MCP with preview-then-apply semantics; young project, so prototype before production reliance. `id:openconstructiondesign`
- **OpenGeoWorld** (app): you need a quick interactive 3D model of a real-world place for visualization, demos or geographic storytelling. `id:opengeoworld`
- **openmaptiles** (utility): you want the standard OSM vector tile schema and build pipeline. `id:openmaptiles-openmaptiles`
- **OSM2World** (utility): generating 3D city geometry from OpenStreetMap in a headless or non-Blender pipeline. `id:osm2world`
- **Pascal Editor** (app): Editing or automating architectural 3D models and scan-to-BIM processes through a web editor, CLI or agent interface. `id:pascal-editor`
- **photon** (utility): you want fast search-as-you-type geocoding on OpenStreetMap data. `id:komoot-photon`
- **Polyfork** (website): you need ready 3D models a coding agent can import and tweak. `id:polyfork-dev`
- **Procedural Terrains** (utility): Use to shape landscapes by hand and export them; plugin licences are listed per package. `id:zyfou-proceduralterrains`
- **QGIS** (app): working with maps and geospatial data. `id:qgis-qgis`
- **Radiance** (app): daylight or glare must be calculated rather than guessed. `id:lbnl-eta-radiance`
- **Rayon** (platform): Use for fast collaborative early-stage architectural design in the browser, especially when non-CAD stakeholders must participate. `id:rayon`
- **REimagineHome** (platform): Use for fast client-facing interior style variants and virtual staging of existing rooms without any 3D work. `id:reimaginehome`
- **Rhino + Grasshopper** (platform): Use for parametric facade and form-finding work, complex surface modeling, or when collaborators exchange .3dm files. `id:rhino-grasshopper`
- **Roomsmith** (app): Use for redesign proposals of an existing room. `id:rumeasiyan-roomsmith`
- **ScanDot** (app): you want to experiment with phone-based 3D point-cloud capture on an ARCore Depth device. `id:faizwashere-scandot`
- **Seamly2D** (app): you need to draft parametric patterns that regrade automatically for every size. `id:fashionfreedom-seamly2d`
- **Shapespark** (platform): Use to deliver a realistic browser walkthrough from SketchUp or Revit without coding. `id:shapespark`
- **SketchCraft** (app): you want SketchUp-style modeling without SketchUp. `id:jasonsutter87-sketchcraft`
- **SolidCraft** (app): you want free parametric 3D CAD that an AI agent can also drive through MCP. `id:tangency-labs-solidcraft`
- **solvespace** (app): you want a small parametric CAD with constraint solving. `id:solvespace-solvespace`
- **speckle-server** (platform): AEC teams need to exchange and version design data. `id:specklesystems-speckle-server`
- **Sverchok** (utility): shapes such as domes, lattices or sacred geometry should be driven by rules. `id:nortikin-sverchok`
- **Sweet Home 3D** (app): Use to draft a furnished plan quickly without CAD skills. `id:sweet-home-3d`
- **TerraForge3D** (app): you want a procedural terrain generator and texturing tool exporting heightmaps and meshes. `id:jaysmito101-terraforge3d`
- **Text to CAD (AI Product Design)** (app): Exploring AI-assisted creation of CAD models and physical product designs from natural-language requirements. `id:text-to-cad-ai-product-design`
- **tilemaker** (utility): you want OpenStreetMap vector tiles built without a database stack. `id:systemed-tilemaker`
- **Unreal Engine** (platform): a project needs a full professional-grade real-time 3D engine for games, virtual production or archviz rather than a lightweight web renderer. `id:unreal-engine`
- **Unreal Heightmap** (app): terrain should look like a real location. `id:manticorp-unrealheightmap`
- **valhalla** (utility): you want an open-source routing engine for travel times and isochrones between nodes. `id:valhalla-valhalla`
- **VEXOS by The Render Pros** (platform): Use as a benchmark or vendor when scoping interactive sales-gallery experiences for property developments; not a downloadable tool. `id:the-render-pros-vexos`
- **Vibe3D** (platform): you need the no-code version of a floor-plan-to-3D-to-cinematic-video pipeline; the code alternative is the Claude+Blender+Seedance workflow documente `id:vibe3d`
- **WebODM** (app): drone photos of a plot should become a map and terrain. `id:webodm-webodm`
- **WhiteboxTools** (utility): Use for terrain analysis of a site's elevation data, slope, drainage and watershed questions before design decisions. `id:whitebox-tools`
- **xeokit BIM viewer** (app): people must view a model in the browser. `id:xeokit-xeokit-bim-viewer`

### Models, research and datasets (16) - full detail: [architecture-ai-pipeline/models-research-and-datasets.md](architecture-ai-pipeline/models-research-and-datasets.md)

- **Microsoft TRELLIS** (model): generating textured 3D props, furniture or product models from reference images at higher quality than fast baselines, locally and free. `id:trellis`
- **bark** (model): generating speech, music-like audio and effects with a transformer model. `id:suno-ai-bark`
- **deepsvg** (model): you want a learned model for generating or interpolating SVG icons. `id:alexandre01-deepsvg`
- **GarmageNet** (model): studying generative models that output complete sewing pattern sets. `id:style3d-garmagenet-impl`
- **GarmentDiffusion** (model): you want a diffusion approach to producing sewing patterns. `id:shenfu-research-garmentdiffusion`
- **Microsoft US Building Footprints** (dataset): Use to draw building shapes on a city map when local data lacks them. `id:microsoft-usbuildingfootprints`
- **Multi-Agent CAD (MAC)** (research): Researching or adapting multi-agent approaches for generating CAD designs from natural-language input. `id:multi-agent-cad-mac`
- **National Wetlands Inventory** (dataset): Use for a first screen of wet areas on a site before paying for a field survey. `id:fws-national-wetlands-inventory`
- **OpenStreetMap** (dataset): you need free, licence-clear map data or tiles for an app instead of a paid commercial maps API. `id:openstreetmap`
- **osm-liberty** (dataset): you want a free ready-made OSM basemap style to restyle for your app. `id:maputnik-osm-liberty`
- **sketch-rnn** (model): you want a classic model that draws strokes as vector paths. `id:hardmaru-sketch-rnn`
- **Text2CAD (NeurIPS Research)** (research): Studying or experimenting with text-conditioned sequential CAD model generation and associated research code. `id:text2cad-neurips-research`
- **Three.js Journey: Realistic render lesson** (research): a person wants a guided walkthrough. `id:threejs-journey-realistic-render`
- **TripoSR** (model): Use for quick draft meshes of furniture or objects from one product photo when speed matters more than fidelity. `id:triposr`
- **USGS 3D Elevation Program (3DEP)** (dataset): you need free US terrain data for feasibility studies, grading estimates or site analysis instead of commissioning a survey for screening-grade work. `id:usgs-3dep`
- **Ventura County GIS Data Downloads** (dataset): Use as the official starting point for parcel and map layers in Ventura County. `id:ventura-county-gis-downloads`

### Learning, examples and other (18) - full detail: [architecture-ai-pipeline/learning-examples-and-other.md](architecture-ai-pipeline/learning-examples-and-other.md)

- **Architectural Design Pipeline** (repository): Generating consistent architectural concept deliverables and drawings from one parametric building definition. `id:architectural-design-pipeline`
- **FloorplanToBlender3d** (repository): Use at the intake stage when a client supplies plan images or PDFs and you need a first-pass 3D shell generated automatically instead of traced by han `id:floorplan-to-blender3d`
- **3darchstuffs UE5 archviz templates** (digital-product): Use to judge Unreal quality or start from a template; check each item's terms. `id:3darchstuffs-ue5-archviz`
- **AEC Model Bridge** (repository): giving AI assistants read access to a live Revit model and approval-gated write operations instead of uncontrolled edits. `id:aec-model-bridge`
- **CAD Coder** (repository): you want research code for generating CAD models from text prompts with chain-of-thought and geometric rewards. `id:gudo7208-cad-coder`
- **ClaudeAnimationBase** (example): you want a starter for Claude-made animations. `id:johnheibel-claudeanimationbase`
- **false-earth** (example): studying a WebGPU outdoor scene in R3F. `id:momentchan-false-earth`
- **Godot demo projects** (example): you need a minimal working example of a Godot effect. `id:godotengine-godot-demo-projects`
- **img2threejs** (repository): you want an agent to rebuild an object from a reference image as a procedural, animation-ready Three.js model. `id:img2threejs-img2threejs`
- **islamic-geometry** (example): you want generative computational design code for Islamic geometric patterns. `id:thebeachlab-islamic-geometry`
- **land-acquisition-intel** (repository): you need Claude to screen and rank land parcels against infrastructure and zoning-style criteria without paying for a GIS data subscription. `id:land-acquisition-intel`
- **roomGPT** (repository): Use as a self-hostable quick interior restyle mockup tool or as the reference implementation for building your own redesign service. `id:roomgpt`
- **Scene Inlay** (digital-product): building a custom interactive property-sales application on Unreal Engine rather than starting from an empty project. `id:scene-inlay`
- **Spark (fork)** (repository): you want Gaussian splats inside a three.js scene; for current releases prefer the upstream repository. `id:storytold-spark`
- **terra** (example): reading how blade grass follows a heightmap. `id:spacejack-terra`
- **threejs-procedural-planets** (example): building a planet seen from space. `id:dgreenheck-threejs-procedural-planets`
- **Video to 3D walkthrough** (example): Use to study how to reach photo-like quality in a browser walkthrough. `id:echris6-video-to-3d-walkthrough`
- **wgpu (fork)** (repository): you need portable GPU rendering in Rust, native and in the browser; for current releases prefer the upstream repository. `id:storytold-wgpu`

