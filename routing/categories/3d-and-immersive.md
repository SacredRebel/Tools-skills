# Category: 3D & Immersive

3D generation, three.js and R3F, Blender control, scene tools. Start here for anything 3D on the web or in Blender.

- Entries: 297 | Featured: 39
- Related topics (cross-category, read these too when they match): [`3d-garment-design-and-shopify-preview`](../topics/3d-garment-design-and-shopify-preview.md), [`motion`](../topics/motion.md), [`print-on-demand-and-fashion`](../topics/print-on-demand-and-fashion.md), [`web-3d-and-creative-coding`](../topics/web-3d-and-creative-coding.md), [`cad-and-hardware`](../topics/cad-and-hardware.md), [`sacred-geometry-and-spatial-motion`](../topics/sacred-geometry-and-spatial-motion.md), [`world-building-3d-assets-and-characters`](../topics/world-building-3d-assets-and-characters.md), [`3d-globe-with-real-map-and-community-nodes`](../topics/3d-globe-with-real-map-and-community-nodes.md), [`sacred-geometry-music-interfaces`](../topics/sacred-geometry-music-interfaces.md), [`agent-team-for-devin-3d-pipeline`](../topics/agent-team-for-devin-3d-pipeline.md), [`architecture-ai-pipeline`](../topics/architecture-ai-pipeline.md), [`game-development-pipeline`](../topics/game-development-pipeline.md), [`construction-modeling-and-rendering`](../topics/construction-modeling-and-rendering.md), [`game-movement-and-animation`](../topics/game-movement-and-animation.md), [`property-studio`](../topics/property-studio.md)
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

- **3D Warehouse** (collection) Huge free library of real manufacturer products, furniture and building components as SketchUp models, convertible to glTF and OBJ. _Use when:_ populating interiors with actual branded real-world products and furniture rather than generic placeholders. <https://3dwarehouse.sketchup.com> `id:sketchup-3d-warehouse`
- **3d-force-graph** (library, MIT) 3D force-directed graph component using ThreeJS/WebGL _Use when:_ you want a 3D force-directed network of nodes and links to show communities and connections. <https://github.com/vasturiano/3d-force-graph> `id:vasturiano-3d-force-graph`
- **awesome-maplibre** (collection, BSD-3-Clause) A collection of awesome things that use or support MapLibre! _Use when:_ you want the community map of everything that uses or supports MapLibre: plugins, tools, styles and examples. <https://github.com/maplibre/awesome-maplibre> `id:maplibre-awesome-maplibre`
- **Blender glTF exporter (Khronos)** (agent-tool, Apache-2.0) Official Khronos glTF 2.0 importer and exporter for Blender, the standard way to export a garment as GLB. _Use when:_ exporting a Blender garment to GLB for Shopify and the web. <https://github.com/KhronosGroup/glTF-Blender-IO> `id:khronosgroup-gltf-blender-io`
- **Blender Lab MCP Server (official)** (agent-tool, GPL-3.0) Blender Lab's official MCP server and add-on: a natural-language interface to Blender's Python API with bundled docs, scene summaries, screenshots and code execution. Needs Blender 5.1 or newer; GPL-3.0. _Use when:_ you want the Blender-maintained route to drive Blender from an LLM; it runs generated code unguarded, so isolate it. <https://projects.blender.org/lab/blender_mcp> `id:blender-lab-blender-mcp`
- **Blender MCP** (agent-tool, MIT) Third-party MCP integration for prompt-assisted 3D modelling, scene creation and manipulation in Blender. Not made by the Blender project; the PyPI package is now mcp-for-blender. _Use when:_ you want an AI agent to build or edit Blender scenes through MCP; it is community-made, not official. <https://github.com/ahujasid/blender-mcp> `id:ahujasid-blender-mcp`
- **Blender Skills (EL4CTEO)** (agent-skill, MIT) 28 agent skills for Blender covering modeling, UVs, texturing, baking, rigging, animation, hair, environments, optimization, export, rendering, simulation and QA, for Claude Code, Codex, Gemini CLI, Copilot and Cursor. Needs Blender 5.2 LTS or newer. _Use when:_ you want an agent to follow real Blender production workflows from modeling to export. <https://github.com/EL4CTEO/blender-skills> `id:el4cteo-blender-skills`
- **blender-agent-studio** (agent-tool, MIT) Free open-source Blender AI plugin: twelve specialist skills plus a local MCP server for asset inspection, multiview evidence renders, reference-image overlays and camera fitting, topology checks and a setup doctor. Tested on Blender 5.2 LTS; needs Bun; installers for Claude Code and Codex. _Use when:_ an agent needs Blender 5.2 skills plus a local MCP server for inspection, multiview evidence renders, reference-image overlays and a setup doctor check. <https://github.com/ifBars/blender-agent-studio> `id:ifbars-blender-agent-studio`
- **Blender-OSM** (app) Blender add-on importing OpenStreetMap data as 3D: buildings with real heights, roads, water and terrain, with satellite imagery overlay. _Use when:_ a project needs the real urban context around a site as a 3D massing environment in minutes rather than modeled by hand. <https://github.com/vvoovv/blender-osm> `id:blender-osm`
- **blender-skill** (agent-skill, MIT) Agent skill that gives a coding agent a headless Blender 3D asset pipeline: inspect, convert with verify, optimize, bake, render turntables, compare images with PSNR and SSIM, check budgets for web, AR and game targets, batch with a content-hash cache, plus an MCP server. Needs Blender 4.2 or newer. _Use when:_ an agent must check, optimize and render GLB assets with headless Blender, with a cache for batch runs. <https://github.com/kajisho5/blender-skill> `id:kajisho5-blender-skill`
- **cloudai-x/threejs-skills** (agent-skill) Agent skills for Three.js covering scene setup, materials, lighting, camera work and keyframe, skeletal and morph-target animation in Claude Code or Cursor. _Use when:_ an agent needs to generate or debug Three.js scenes and animations without trial-and-error on the API. <https://github.com/cloudai-x/threejs-skills> `id:cloudai-x-threejs-skills`
- **deck.gl** (library, MIT) WebGL2 powered visualization framework _Use when:_ you want WebGL layers for large geospatial and 3D map visualisations. <https://github.com/visgl/deck.gl> `id:visgl-deck-gl`
- **Drapewright** (website) Free browser and iPad tool that opens sewing patterns (PDF, SVG, DXF), sews them on a 3D figure from your measurements and drapes them to check fit, with an open JSON project format. Built for home sewing, not catalogue rendering; source code was announced as coming. _Use when:_ you need a free way to see how a pattern drapes in 3D before cutting. <https://drapewright.com/> `id:drapewright`
- **drei** (library, MIT) useful helpers for react-three-fiber _Use when:_ building React Three Fiber scenes and you want the standard helper kit: orbit and scroll controls, text, environment, shaders, float and camera rigs. <https://github.com/pmndrs/drei> `id:pmndrs-drei`
- **FashionCraft** (app, MIT) Open-source 3D garment design app in Rust: draw 2D patterns, sew them and drape with GPU cloth simulation. Opens and saves DXF-AAMA and DXF-ASTM, SVG and exports glTF, FBX, OBJ and more; Windows, macOS and Linux. _Use when:_ you want a free CLO-style app to try 2D pattern, sew and drape workflows without a licence. <https://github.com/opopina/fashioncraft> `id:opopina-fashioncraft`
- **freemocap** (app, AGPL-3.0) Free Motion Capture for Everyone 💀✨ _Use when:_ you want free markerless motion capture from ordinary cameras. <https://github.com/freemocap/freemocap> `id:freemocap-freemocap`
- **globe.gl** (library, MIT) UI component for Globe Data Visualization using ThreeJS/WebGL _Use when:_ you want a ready 3D globe component with points, arcs, polygons, hex bins, labels and custom 3D objects, the fastest start for a community-node globe. <https://github.com/vasturiano/globe.gl> `id:vasturiano-globe-gl`
- **glTF-Transform** (library, MIT) glTF 2.0 SDK for JavaScript and TypeScript, on Web and Node.js. _Use when:_ shrinking and cleaning a garment GLB (textures, meshes, compression) before uploading to Shopify. <https://github.com/donmccurdy/glTF-Transform> `id:donmccurdy-gltf-transform`
- **glTF-Validator** (utility, Apache-2.0) Official Khronos validator that checks glTF and GLB files for errors before use. _Use when:_ checking that a GLB is valid before uploading to a store. <https://github.com/KhronosGroup/glTF-Validator> `id:khronosgroup-gltf-validator`
- **Hunyuan3D-2** (model) High-Resolution 3D Assets Generation with Large Scale Hunyuan3D Diffusion Models. _Use when:_ you want high-resolution 3D asset generation from an image or text; check the model licence for commercial use. <https://github.com/Tencent-Hunyuan/Hunyuan3D-2> `id:tencent-hunyuan-hunyuan3d-2`
- **maplibre-agent-skills** (agent-skill, MIT) Community-maintained agent skills for MapLibre GL JS — helping AI coding assistants write better mapping code _Use when:_ you want community agent skills that teach an AI coding assistant to write correct MapLibre GL JS code. <https://github.com/maplibre/maplibre-agent-skills> `id:maplibre-maplibre-agent-skills`
- **maplibre-gl-js** (library) MapLibre GL JS - Interactive vector tile maps in the browser _Use when:_ you want open-source interactive vector maps in the browser, free of vendor lock-in. <https://github.com/maplibre/maplibre-gl-js> `id:maplibre-maplibre-gl-js`
- **Microsoft TRELLIS** (model) Microsoft's open-source 3D asset generation model turning images or text into detailed textured GLB assets via structured latent radiance fields. _Use when:_ generating textured 3D props, furniture or product models from reference images at higher quality than fast baselines, locally and free. <https://github.com/microsoft/TRELLIS> `id:trellis`
- **model-viewer** (library, Apache-2.0) Google's web component for displaying interactive 3D models on the web and in AR; Shopify's 3D product viewer is built on it. _Use when:_ a web page or Shopify theme must show an interactive 3D model with AR; Shopify's 3D viewer is built on it. <https://github.com/google/model-viewer> `id:google-model-viewer`
- **opensew-2 (Blender clothing add-on)** (agent-tool, GPL-3.0) Free open-source Blender add-on for clothing design: draft flat pattern pieces from a character's measurements, sew them, drape them with Blender's cloth solver and bind the finished garment to the rig. _Use when:_ you want a Blender add-on that drafts flat pattern pieces from a character's measurements, sews them and drapes them on the body. <https://github.com/MarcelloMorettoni/opensew-2> `id:marcellomorettoni-opensew-2`
- **postprocessing** (library) Post processing library for three.js with many effects and a merged-pass pipeline. _Use when:_ adding film looks and effects to a three.js render. <https://github.com/pmndrs/postprocessing> `id:pmndrs-postprocessing`
- **React Three Fiber** (library, MIT) React renderer for three.js: build 3D scenes as declarative React components. _Use when:_ you want three.js scenes inside a React app, structured as components. <https://github.com/pmndrs/react-three-fiber> `id:pmndrs-react-three-fiber`
- **react-map-gl** (library) React friendly API wrapper around MapboxGL JS _Use when:_ your app is React and you want the standard declarative wrapper for MapLibre or Mapbox with deck.gl overlays. <https://github.com/visgl/react-map-gl> `id:visgl-react-map-gl`
- **react-three-map** (library, MIT) Use React and Three.js inside Mapbox and Maplibre _Use when:_ you want to place react-three-fiber 3D objects (custom models, nodes) on a MapLibre or Mapbox map. <https://github.com/RodrigoHamuy/react-three-map> `id:rodrigohamuy-react-three-map`
- **spark** (library, MIT) sparkles: An advanced 3D Gaussian Splatting renderer for THREE.js _Use when:_ you want to render gaussian splats inside a three.js website. <https://github.com/sparkjsdev/spark> `id:sparkjsdev-spark`
- **supersplat** (app, MIT) 3D Gaussian Splat Editor _Use when:_ you want to clean up and edit gaussian splat scenes in the browser. <https://github.com/playcanvas/supersplat> `id:playcanvas-supersplat`
- **terra-draw** (library, MIT) A library for drawing on maps that supports Mapbox, MapLibre, Google Maps, OpenLayers and Leaflet out the box _Use when:_ you want drawing and editing of points, lines and polygons on MapLibre, Mapbox, Leaflet, OpenLayers or Google Maps with one API. <https://github.com/JamesLMilner/terra-draw> `id:jameslmilner-terra-draw`
- **three-globe** (library, MIT) WebGL Globe Data Visualization as a ThreeJS reusable 3D object _Use when:_ you want the globe as a reusable three.js object to place inside your own scene, camera and effects. <https://github.com/vasturiano/three-globe> `id:vasturiano-three-globe`
- **three-vrm** (library, MIT) Use VRM on Three.js _Use when:_ you want to load and animate VRM avatars on a three.js website. <https://github.com/pixiv/three-vrm> `id:pixiv-three-vrm`
- **three.js** (library, MIT) Lightweight, cross-browser JavaScript 3D library with WebGL and WebGPU renderers plus SVG and CSS3D add-ons. _Use when:_ you need to put interactive 3D graphics on a web page. <https://github.com/mrdoob/three.js> `id:mrdoob-three-js`
- **three.quarks** (library, MIT) General-purpose particle system and VFX engine for three.js with trails and effects. _Use when:_ a three.js scene needs particle trails, smoke or sparks. <https://github.com/Alchemist0823/three.quarks> `id:alchemist0823-three-quarks`
- **tippecanoe** (utility, BSD-2-Clause) Build vector tilesets from large collections of GeoJSON features. _Use when:_ you want to turn huge GeoJSON files (such as parcels) into small vector tilesets that load fast at any zoom. <https://github.com/felt/tippecanoe> `id:felt-tippecanoe`
- **uikit** (library) user interfaces for react-three-fiber _Use when:_ you want a flexbox UI toolkit that renders in 3D scenes (panels, buttons, text) for spatial and holographic interfaces. <https://github.com/pmndrs/uikit> `id:pmndrs-uikit`
- **vitryne** (app, AGPL-3.0) Open-source browser-based alternative to CLO3D, Browzwear and Style3D: draw precise patterns, sew pieces together, drape on an avatar with GPU cloth simulation, and customize fabrics. Rust and React, AGPL-3.0, self-hostable; what you make with it is yours. _Use when:_ you want a free open-source browser app to draw patterns, sew them and drape them on an avatar as a CLO3D stand-in; needs WebGPU and can be self-hosted. <https://github.com/H4kken/vitryne> `id:h4kken-vitryne`

## Full list by group (every entry in this category)

Large list (297 entries): every entry is listed below in brief. Open the group file for full descriptions of any candidate.

### Agent skills and collections (18) - full detail: [3d-and-immersive/agent-skills-and-collections.md](3d-and-immersive/agent-skills-and-collections.md)

- **3D Warehouse** (collection): populating interiors with actual branded real-world products and furniture rather than generic placeholders. `id:sketchup-3d-warehouse`
- **awesome-maplibre** (collection): you want the community map of everything that uses or supports MapLibre: plugins, tools, styles and examples. `id:maplibre-awesome-maplibre`
- **Blender Skills (EL4CTEO)** (agent-skill): you want an agent to follow real Blender production workflows from modeling to export. `id:el4cteo-blender-skills`
- **blender-skill** (agent-skill): an agent must check, optimize and render GLB assets with headless Blender, with a cache for batch runs. `id:kajisho5-blender-skill`
- **cloudai-x/threejs-skills** (agent-skill): an agent needs to generate or debug Three.js scenes and animations without trial-and-error on the API. `id:cloudai-x-threejs-skills`
- **maplibre-agent-skills** (agent-skill): you want community agent skills that teach an AI coding assistant to write correct MapLibre GL JS code. `id:maplibre-maplibre-agent-skills`
- **3d-tiles-samples** (collection): you want sample tilesets to learn and test 3D Tiles loading. `id:cesiumgs-3d-tiles-samples`
- **animation-library** (collection): you want a ready animation library for humanoid avatars. `id:readyplayerme-animation-library`
- **awesome 3DReconstruction list** (collection): you want a reading list of papers and resources on 3D reconstruction from images. `id:openmvg-awesome-3dreconstruction-list`
- **Awesome Text to 3D** (collection): you want a reading list of text-to-3D and diffusion-to-3D research. `id:yyeboah-awesome-text-to-3d`
- **awesome-3D-gaussian-splatting** (collection): you want a curated list of 3D Gaussian Splatting papers and tools. `id:mrnerf-awesome-3d-gaussian-splatting`
- **Awesome-3D-Scene-Generation** (collection): you want a curated list of 3D scene generation research. `id:hzxie-awesome-3d-scene-generation`
- **Godot4-OpenAnimationLibraries** (collection): you want ready animation libraries to retarget to Godot 4 skeletons. `id:catprisbrey-godot4-openanimationlibraries`
- **mesh-avatar-studio** (agent-skill): you want a coding agent to turn one illustration into an animated 2D mesh avatar. `id:shinshin86-mesh-avatar-studio`
- **motion-capture-data** (collection): you want raw mocap session data to experiment with. `id:storytold-motion-capture-data`
- **Quixel Megascans** (collection): archviz renders need photoreal scanned materials, rocks and plants, especially inside Unreal Engine or Blender. `id:quixel-megascans`
- **spine-animation-ai** (agent-skill): you want an agent skill that auto-rigs and animates in Spine. `id:genielabsopensource-spine-animation-ai`
- **Spline Agent Skill (MCP)** (agent-skill): someone else will maintain the 3D result and you want an editable Spline document, not code, such as an interactive 3D hero. `id:spline-agent-skill`

### MCP servers and agent tools (11) - full detail: [3d-and-immersive/mcp-servers-and-agent-tools.md](3d-and-immersive/mcp-servers-and-agent-tools.md)

- **Blender glTF exporter (Khronos)** (agent-tool): exporting a Blender garment to GLB for Shopify and the web. `id:khronosgroup-gltf-blender-io`
- **Blender Lab MCP Server (official)** (agent-tool): you want the Blender-maintained route to drive Blender from an LLM; it runs generated code unguarded, so isolate it. `id:blender-lab-blender-mcp`
- **Blender MCP** (agent-tool): you want an AI agent to build or edit Blender scenes through MCP; it is community-made, not official. `id:ahujasid-blender-mcp`
- **blender-agent-studio** (agent-tool): an agent needs Blender 5.2 skills plus a local MCP server for inspection, multiview evidence renders, reference-image overlays and a setup doctor chec `id:ifbars-blender-agent-studio`
- **opensew-2 (Blender clothing add-on)** (agent-tool): you want a Blender add-on that drafts flat pattern pieces from a character's measurements, sews them and drapes them on the body. `id:marcellomorettoni-opensew-2`
- **blender-mcp** (agent-tool): you want a headless Blender MCP (inspect, convert, optimize, render, run bpy) with no add-on; very new, so review before trusting. `id:nirholas-blender-mcp`
- **Cesium ion MCP server** (agent-tool): an agent builds a CesiumJS globe and should find, upload and check 3D Tiles and terrain assets in your Cesium ion account itself. `id:cesium-ion-mcp-server`
- **ellmos-blender-use-mcp** (agent-tool): you want a stateless headless Blender MCP that verifies exports by reimporting and rendering four views. `id:ellmos-ai-ellmos-blender-use-mcp`
- **glbforge** (agent-tool): you want versioned performance budgets, GLB inspect and diff, SSIM-checked optimization, LOD chains and a pure-TypeScript USDZ writer as a CLI and MCP `id:glbforge-glbforge`
- **Mapbox MCP Server docs** (agent-tool): an agent needs geocoding, routing and quick spatial calculations while building a map or globe app. `id:mapbox-mcp-server-docs`
- **MPFB2 (MakeHuman for Blender)** (agent-tool): you want to create human bodies for clothing fit inside Blender. `id:makehumancommunity-mpfb2`

### Frameworks, libraries and SDKs (111) - full detail: [3d-and-immersive/frameworks-libraries-and-sdks.md](3d-and-immersive/frameworks-libraries-and-sdks.md)

- **3d-force-graph** (library): you want a 3D force-directed network of nodes and links to show communities and connections. `id:vasturiano-3d-force-graph`
- **deck.gl** (library): you want WebGL layers for large geospatial and 3D map visualisations. `id:visgl-deck-gl`
- **drei** (library): building React Three Fiber scenes and you want the standard helper kit: orbit and scroll controls, text, environment, shaders, float and camera rigs. `id:pmndrs-drei`
- **globe.gl** (library): you want a ready 3D globe component with points, arcs, polygons, hex bins, labels and custom 3D objects, the fastest start for a community-node globe. `id:vasturiano-globe-gl`
- **glTF-Transform** (library): shrinking and cleaning a garment GLB (textures, meshes, compression) before uploading to Shopify. `id:donmccurdy-gltf-transform`
- **maplibre-gl-js** (library): you want open-source interactive vector maps in the browser, free of vendor lock-in. `id:maplibre-maplibre-gl-js`
- **model-viewer** (library): a web page or Shopify theme must show an interactive 3D model with AR; Shopify's 3D viewer is built on it. `id:google-model-viewer`
- **postprocessing** (library): adding film looks and effects to a three.js render. `id:pmndrs-postprocessing`
- **React Three Fiber** (library): you want three.js scenes inside a React app, structured as components. `id:pmndrs-react-three-fiber`
- **react-map-gl** (library): your app is React and you want the standard declarative wrapper for MapLibre or Mapbox with deck.gl overlays. `id:visgl-react-map-gl`
- **react-three-map** (library): you want to place react-three-fiber 3D objects (custom models, nodes) on a MapLibre or Mapbox map. `id:rodrigohamuy-react-three-map`
- **spark** (library): you want to render gaussian splats inside a three.js website. `id:sparkjsdev-spark`
- **terra-draw** (library): you want drawing and editing of points, lines and polygons on MapLibre, Mapbox, Leaflet, OpenLayers or Google Maps with one API. `id:jameslmilner-terra-draw`
- **three-globe** (library): you want the globe as a reusable three.js object to place inside your own scene, camera and effects. `id:vasturiano-three-globe`
- **three-vrm** (library): you want to load and animate VRM avatars on a three.js website. `id:pixiv-three-vrm`
- **three.js** (library): you need to put interactive 3D graphics on a web page. `id:mrdoob-three-js`
- **three.quarks** (library): a three.js scene needs particle trails, smoke or sparks. `id:alchemist0823-three-quarks`
- **uikit** (library): you want a flexbox UI toolkit that renders in 3D scenes (panels, buttons, text) for spatial and holographic interfaces. `id:pmndrs-uikit`
- **3DTilesRendererJS** (library): you want to stream massive 3D Tiles scenes (cities, terrain) in three.js or Babylon.js. `id:nasa-ammos-3dtilesrendererjs`
- **aframe** (framework): you want an HTML-based framework for VR and spatial web experiences. `id:aframevr-aframe`
- **ai4animationpy** (framework): you want a Python framework for AI-driven character animation. `id:facebookresearch-ai4animationpy`
- **anymap-ts** (library): you want interactive MapLibre maps in Python and Jupyter. `id:opengeos-anymap-ts`
- **AR.js** (library): you want augmented reality on the web with image and marker tracking. `id:ar-js-org-ar-js`
- **assimp** (library): converting between 3D formats such as OBJ, FBX and glTF in code. `id:assimp-assimp`
- **Audio2Face-3D** (sdk): a 3D character should lip-sync and emote from recorded or generated speech. `id:nvidia-audio2face-3d`
- **Babylon.js** (framework): building interactive 3D motion for the web beyond three.js. `id:babylonjs-babylon-js`
- **bevy-mocap** (library): a Bevy character should be driven by ARKit facial capture. `id:storytold-bevy-mocap`
- **BlenderProc** (library): many scenes or views must be rendered by script. `id:dlr-rm-blenderproc`
- **blueprint3d** (library): Use as a base for a room planner; older code. `id:furnishup-blueprint3d`
- **camera-controls** (library): camera moves must glide between views instead of snapping. `id:yomotsu-camera-controls`
- **cesium** (library): you need a 3D globe or 3D geospatial scene in the browser. `id:cesiumgs-cesium`
- **cesium-unreal** (library): you want a streamed real-world globe inside Unreal Engine. `id:cesiumgs-cesium-unreal`
- **CloudCamPlugin** (library): you want live depth-camera point clouds rendered in Unreal. `id:storytold-cloudcamplugin`
- **cobe** (library): you want a tiny 5KB WebGL globe with markers for hero sections and lightweight community maps. `id:shuding-cobe`
- **dicebear** (library): you want generated avatar styles and an avatar API for user profiles and characters. `id:dicebear-dicebear`
- **dioramas** (framework): you want a framework for cinematic interactive 3D websites built with AI-generated assets. `id:blendi-remade-dioramas`
- **encom-globe** (library): you want a sci-fi hologram-style globe look to borrow from. `id:arscan-encom-globe`
- **engine** (library): you want an open-source WebGL and WebGPU 3D engine with an editor for interactive 3D web experiences. `id:playcanvas-engine`
- **FineTrainers (conditioning fork)** (library): you want to fine-tune open video-generation models with LoRA. `id:storytold-finetrainers-conditioning`
- **flutter-maplibre-gl** (library): your app is Flutter and you want a MapLibre plugin. `id:maplibre-flutter-maplibre-gl`
- **GarmentCode** (framework): you want sewing patterns defined as Python programs that can be varied and simulated. `id:maria-korosteleva-garmentcode`
- **geojson-vt** (library): you want to slice GeoJSON into vector tiles in the browser on the fly. `id:mapbox-geojson-vt`
- **gsplat** (library): you want a fast CUDA gaussian splatting library for training and rendering. `id:nerfstudio-project-gsplat`
- **Hypar Elements** (library): Use to generate building elements from code. `id:hypar-io-elements`
- **immersive-web-sdk** (framework): you want WebXR experiences with spatial UI, hand interactions and locomotion on top of three.js. `id:meta-immersive-web-sdk`
- **iTwin.js** (library): building a large digital twin product on the web. `id:itwin-itwinjs-core`
- **k4a-sys (Linux patch)** (library): you need Azure Kinect Rust bindings that compile on Linux. `id:storytold-k4a-sys-temp`
- **kalidokit** (library): you want to drive a rigged character from webcam face, pose and hand tracking in the browser. `id:yeemachine-kalidokit`
- **KTX-Software** (library): GLB textures must be compressed to KTX2 to hit a size budget. `id:khronosgroup-ktx-software`
- **L7** (library): you want large-scale WebGL geospatial layers with simple declarative config. `id:antvis-l7`
- **leva** (library): you want a React GUI panel to tune 3D and shader parameters live. `id:pmndrs-leva`
- **live2d-py** (library): you want Live2D models loaded and animated from Python. `id:easylive2d-live2d-py`
- **live2d-widget** (library): you want a Live2D mascot character widget on a web page. `id:stevenjoezhang-live2d-widget`
- **LuxCoreRender** (library): Use for realistic light in final stills; slow without a graphics card. `id:luxcorerender-luxcore`
- **mapbox-gl-draw** (library): you want classic draw tools; check its MapLibre-compatible forks and versions first. `id:mapbox-mapbox-gl-draw`
- **mapbox-gl-js** (library): you want a polished globe-capable vector map; note the v2 and later licence needs a Mapbox token and terms, so MapLibre is the open alternative. `id:mapbox-mapbox-gl-js`
- **maplibre-cog-protocol** (library): you want to display Cloud Optimized GeoTIFFs and elevation data directly in MapLibre. `id:geomatico-maplibre-cog-protocol`
- **maplibre-compose** (library): your app is Kotlin Compose Multiplatform and you want MapLibre maps. `id:maplibre-maplibre-compose`
- **maplibre-contour** (library): you want contour lines generated on the fly from raster elevation tiles in MapLibre. `id:onthegomap-maplibre-contour`
- **maplibre-gl-directions** (library): you want to show and edit routing directions on a MapLibre map. `id:maplibre-maplibre-gl-directions`
- **maplibre-gl-export** (library): you want an export-to-PDF or image control for a MapLibre map. `id:watergis-maplibre-gl-export`
- **maplibre-gl-leaflet** (library): you have a Leaflet app and want MapLibre vector rendering with minimal changes. `id:maplibre-maplibre-gl-leaflet`
- **maplibre-gl-lidar** (library): you want LiDAR point clouds visualised inside MapLibre. `id:opengeos-maplibre-gl-lidar`
- **maplibre-gl-terradraw** (library): you want ready MapLibre draw controls built on Terra Draw. `id:watergis-maplibre-gl-terradraw`
- **maplibre-native** (library): you want MapLibre maps in native iOS and Android apps. `id:maplibre-maplibre-native`
- **maplibre-react-native** (library): your mobile app is React Native and you want MapLibre maps. `id:maplibre-maplibre-react-native`
- **maplibre-three-plugin** (library): you want a bridge that renders three.js models inside a MapLibre GL JS map. `id:dvt3d-maplibre-three-plugin`
- **maptiler-sdk-js** (library): you want a MapLibre-based SDK tied to MapTiler Cloud hosted maps, geocoding and terrain. `id:maptiler-maptiler-sdk-js`
- **mediapipe** (framework): you want on-device hand, pose and face tracking for gesture control of an interface in the browser or apps. `id:google-ai-edge-mediapipe`
- **Mitsuba 3** (library): Use for scripted or research rendering from Python. `id:mitsuba-renderer-mitsuba3`
- **mmpose** (library): you want a pose estimation toolbox for body, hand and face keypoints. `id:open-mmlab-mmpose`
- **nerfstudio** (framework): you want a collaborative studio to train and view NeRFs and splats from photos or video. `id:nerfstudio-project-nerfstudio`
- **ngx-maplibre-gl** (library): your app is Angular and you want MapLibre bindings. `id:maplibre-ngx-maplibre-gl`
- **NvidiaWarp-GarmentCode** (library): you need local GPU cloth simulation for generated garments. `id:maria-korosteleva-nvidiawarp-garmentcode`
- **OpenUSD** (library): you want the reference USD library (usd-core Python wheel) to inspect or validate USDZ files. `id:pixaranimationstudios-openusd`
- **ossos** (library): you want a web-based character animation and IK system. `id:sketchpunklabs-ossos`
- **Pannellum** (library): Use for walk-around 360 rooms in a property tour. `id:mpetroff-pannellum`
- **Photo Sphere Viewer** (library): a tour needs hotspots and linked 360 scenes. `id:mistic100-photo-sphere-viewer`
- **player** (library): you want a lightweight 2.5D animated character player for a website. `id:livliv-dev-player`
- **pmndrs math** (library): Use for vector and quaternion math in per-frame code without garbage. `id:pmndrs-math`
- **pmtiles-rs** (library): you need a Rust PMTiles reader and writer. `id:stadiamaps-pmtiles-rs`
- **pose2sim** (library): you want 3D kinematics from multiple camera views. `id:perfanalytics-pose2sim`
- **py-maplibregl** (library): you want Python bindings for MapLibre GL JS. `id:eoda-dev-py-maplibregl`
- **react-force-graph** (library): you want 2D, 3D, VR or AR force-directed graphs as React components. `id:vasturiano-react-force-graph`
- **react-globe.gl** (library): your app is React and you want globe.gl as a component. `id:vasturiano-react-globe-gl`
- **react-map-components-maplibre** (library): you want a React component framework for building GIS-style apps on MapLibre. `id:mapcomponents-react-map-components-maplibre`
- **react-planner** (library): Use for a browser plan editor. `id:cvdlab-react-planner`
- **react-postprocessing** (library): a React three.js scene needs a cinematic look. `id:pmndrs-react-postprocessing`
- **react-spring** (library): you want spring-physics animation across React and react-three-fiber. `id:pmndrs-react-spring`
- **react-three-rapier** (library): a React Three Fiber scene needs rigid-body physics without wiring Rapier's WASM API by hand. `id:react-three-rapier`
- **retargeting-threejs** (library): one walk or riding animation must play on a different character. `id:upf-gti-retargeting-threejs`
- **sigma.js** (library): you need to draw very large community graphs (thousands of nodes) fast in 2D. `id:jacomyal-sigma-js`
- **SMPL-X** (library): you need parametric human bodies to fit and drape garments on. `id:vchoutas-smplx`
- **solid-map-gl** (library): your app is SolidJS and you want MapLibre components. `id:gishub4-solid-map-gl`
- **spine-runtimes** (sdk): you want runtimes to play Spine 2D skeletal animations in engines and the web. `id:esotericsoftware-spine-runtimes`
- **svelte-maplibre** (library): your app is Svelte and you want declarative MapLibre components. `id:dimfeld-svelte-maplibre`
- **svelte-maplibre-gl** (library): you want a newer Svelte wrapper for MapLibre GL JS. `id:mierune-svelte-maplibre-gl`
- **tellux** (library): you want an open-source Three.js Earth engine for digital globes and digital twins. `id:cyanfish-x-tellux`
- **terriajs** (framework): you want a ready platform for 2D and 3D geospatial data catalogs, built on Cesium. `id:terriajs-terriajs`
- **three-forcegraph** (library): you want a force-directed graph as a three.js object to combine with a globe in one scene. `id:vasturiano-three-forcegraph`
- **three-gpu-pathtracer** (library): Use for photo-like stills inside a web 3D scene. `id:gkjohnson-three-gpu-pathtracer`
- **three-mesh-bvh** (library): ground checks or collisions against detailed meshes are slow. `id:gkjohnson-three-mesh-bvh`
- **three-tile** (library): you want a lightweight 3D tile map and terrain framework on three.js. `id:sxguojf-three-tile`
- **trimesh** (library): scripting mesh cleanup and conversion in Python. `id:mikedh-trimesh`
- **UniVRM** (library): you want VRM avatar import and export in Unity. `id:vrm-c-univrm`
- **use-gesture** (library): you want drag, pinch and wheel gestures for 3D and UI interaction. `id:pmndrs-use-gesture`
- **v-mapbox** (library): you want declarative Vue 3 components that work with both Mapbox GL and MapLibre GL. `id:vinayakkulkarni-v-mapbox`
- **vue-cesium** (library): your app is Vue and you want CesiumJS components. `id:zouyaoji-vue-cesium`
- **vue-maplibre-gl** (library): your app is Vue 3 and you want a MapLibre plugin. `id:indoorequal-vue-maplibre-gl`
- **WebWorldWind** (library): you want an open NASA SDK for a 3D globe with terrain and imagery layers. `id:nasaworldwind-webworldwind`
- **xr** (library): you want WebXR VR and AR for react-three-fiber, for immersive and hand-driven music interfaces. `id:pmndrs-xr`

### Apps, platforms, APIs and websites (97) - full detail: [3d-and-immersive/apps-platforms-apis-and-websites.md](3d-and-immersive/apps-platforms-apis-and-websites.md)

- **Blender-OSM** (app): a project needs the real urban context around a site as a 3D massing environment in minutes rather than modeled by hand. `id:blender-osm`
- **Drapewright** (website): you need a free way to see how a pattern drapes in 3D before cutting. `id:drapewright`
- **FashionCraft** (app): you want a free CLO-style app to try 2D pattern, sew and drape workflows without a licence. `id:opopina-fashioncraft`
- **freemocap** (app): you want free markerless motion capture from ordinary cameras. `id:freemocap-freemocap`
- **glTF-Validator** (utility): checking that a GLB is valid before uploading to a store. `id:khronosgroup-gltf-validator`
- **supersplat** (app): you want to clean up and edit gaussian splat scenes in the browser. `id:playcanvas-supersplat`
- **tippecanoe** (utility): you want to turn huge GeoJSON files (such as parcels) into small vector tilesets that load fast at any zoom. `id:felt-tippecanoe`
- **vitryne** (app): you want a free open-source browser app to draw patterns, sew them and drape them on an avatar as a CLO3D stand-in; needs WebGPU and can be self-hoste `id:h4kken-vitryne`
- **3d-tiles-validator** (utility): you need to validate tilesets you generate before serving them. `id:cesiumgs-3d-tiles-validator`
- **ac9_cloth_retopo** (utility): CLO garments exported as meshes need clean topology for rendering or games. `id:openfashion-labs-ac9-cloth-retopo`
- **ambientCG** (website): you need free fabric and material textures for garment previews. `id:ambientcg`
- **basemaps** (utility): you want to generate your own basemap PMTiles and styles from OpenStreetMap, served from static storage. `id:protomaps-basemaps`
- **Beforewear** (platform): you want AI-generated garments whose prints stay locked to the cloth across seams and folds. `id:beforewear-platform`
- **BlendArMocap** (utility): you want webcam motion tracking driving a Rigify rig in Blender. `id:cgtinker-blendarmocap`
- **Blender** (app): a project needs full-featured free 3D authoring, rendering or animation, or as the host application for the many Blender MCP and plugin entries. `id:blender`
- **Blender Seams to Sewing Pattern** (utility): you want to flatten a 3D garment model into printable pattern pieces in Blender. `id:artyredd-blender-seams-to-sewing-pattern`
- **blender-animation-retargeting** (utility): you want to transfer animations and poses between rigs in Blender. `id:mwni-blender-animation-retargeting`
- **BlenderGIS** (utility): you want to bring real-world maps, terrain and OSM data into Blender. `id:domlysz-blendergis`
- **BlenderTools** (utility): you want Blender add-ons for a smoother Unreal Engine asset pipeline. `id:epicgames-blendertools`
- **BlenderUSDZ** (utility): you need a USDZ export from Blender for iOS AR Quick Look. `id:robmcrosby-blenderusdz`
- **Blenvy** (utility): you want a Blender-to-Bevy level and component workflow. `id:kaosat-dev-blenvy`
- **cc_blender_tools** (utility): you want to import Character Creator characters into Blender with auto-setup. `id:soupday-cc-blender-tools`
- **Clothink: CLO 3D alternatives** (website): comparing free and paid CLO 3D replacements and their licence limits. `id:clothink-clo-3d-alternatives`
- **cloud-worker** (utility): you want to run an open-weights video model on rented GPUs through ComfyUI. `id:storytold-cloud-worker`
- **cloudcam** (app): you want a Rust pipeline from depth cameras to point-cloud streams. `id:storytold-cloudcam`
- **CloudCompare** (app): Use to clean, measure or compare scans before modeling. `id:cloudcompare-cloudcompare`
- **COLMAP** (utility): turning site or building photos into 3D geometry yourself, free and offline, instead of photogrammetry SaaS. `id:colmap`
- **ComfyUI-3D-Pack** (utility): you want ComfyUI nodes to process 3D meshes and generate 3D assets. `id:mrforexample-comfyui-3d-pack`
- **ComfyUI-Yedp-Action-Director** (utility): you want ControlNet pose and depth passes from Mixamo animations in ComfyUI. `id:yedp123-comfyui-yedp-action-director`
- **Costumy** (app): you want a lightweight reference for going from 2D pattern pieces to a 3D preview. `id:cdrinmatane-costumy`
- **DigiHuman** (app): you want automatic Unity character animation from pose and landmark estimation. `id:danial-kord-digihuman`
- **earth-view** (app): you want an example 3D satellite imagery explorer using NASA GIBS and Copernicus layers. `id:colincode0-earth-view`
- **font-maker** (utility): you need to convert font files into MapLibre glyph fontstacks for custom label typography. `id:maplibre-font-maker`
- **geometry-script** (utility): you want to script Blender Geometry Nodes in Python to generate procedural geometry and patterns. `id:carson-katri-geometry-script`
- **gltf-pipeline** (utility): converting glTF to GLB and applying Draco compression from the command line. `id:cesiumgs-gltf-pipeline`
- **glTF-Sample-Viewer** (app): you want Khronos's reference PBR renderer to cross-check how a GLB should look. `id:khronosgroup-gltf-sample-viewer`
- **gltfjsx** (utility): turning a GLB into a React Three Fiber component for a custom storefront viewer. `id:pmndrs-gltfjsx`
- **go-pmtiles** (utility): you want a CLI to extract a region from a planet PMTiles and upload it to static hosting. `id:protomaps-go-pmtiles`
- **Google Map Tiles API overview** (api): you need to choose which Google tile type to stream into a custom map or globe. `id:google-map-tiles-api-overview`
- **Google Map Tiles API: Photorealistic 3D Tiles** (api): you want realistic city detail at close zoom on a globe by streaming tiles instead of modelling buildings; check cost and terms first. `id:google-map-tiles-api-photorealistic-3d-tiles`
- **gorest-2d-animation-spritesheet-generator** (utility): you want a local agent-assisted 2D animation spritesheet generator. `id:no6kiko-gorest-2d-animation-spritesheet-generator`
- **gotiler** (utility): you want to convert point clouds and gaussian splats into 3D Tiles. `id:mfbonfigli-gotiler`
- **history** (app): you want an example AI-driven interactive globe that explains the history of any location. `id:yorkeccak-history`
- **inochi-creator** (app): you want an open-source 2D puppet rigging app for animated characters. `id:inochi2d-inochi-creator`
- **kepler.gl** (app): you want a no-code geospatial analysis and map visualisation tool. `id:keplergl-kepler-gl`
- **klo3d** (app): following a very early browser CLO3D alternative project; pre-MVP, so not for production yet. `id:jyee4187-klo3d`
- **LichtFeld-Studio** (app): you want to train, inspect and export 3D Gaussian Splatting scenes in one app. `id:mrnerf-lichtfeld-studio`
- **LiveScan3D** (app): you want multi-sensor live 3D capture of a person or room. `id:storytold-livescan3d`
- **LuxCoreRender** (app): unbiased photorealistic still renders are needed without license costs and render time is acceptable. `id:luxcorerender`
- **Magnific** (platform): Use as the finishing step when AI or draft renders need resolution and micro-detail for client presentation. `id:magnific`
- **mago-3d-tiler** (utility): you want to convert city and building models into 3D Tiles. `id:gaia3d-mago-3d-tiler`
- **MakeHuman community** (website): you need a free avatar base for garments with no licence trouble. `id:makehuman-community`
- **makehuman2** (app): you need a free adjustable human body base for draping garments; alpha status. `id:makehumancommunity-makehuman2`
- **maputnik** (app): you want a visual editor to design custom map styles. `id:maplibre-maputnik`
- **martin** (utility): you want a fast tile server for PostGIS, MBTiles and PMTiles. `id:maplibre-martin`
- **Marvelous Designer: best 3D clothing design software** (website): you want a neutral-ish map of the 3D garment software landscape. `id:marvelous-designer-best-3d-clothing-design-software`
- **Meshroom** (app): you want open-source photogrammetry to turn photos into textured 3D models. `id:alicevision-meshroom`
- **Meshy AI** (platform): outsourcing asset generation to a hosted API is acceptable and local open models do not reach the needed quality. `id:meshy-ai`
- **mixamo-llm-mocap** (utility): you want any video turned into a Mixamo-rig animation, with an LLM-friendly spec flow. `id:squall01337-mixamo-llm-mocap`
- **Motion2MixamoRig** (utility): you want human motion from video retargeted onto a Mixamo-rigged character. `id:maxliu22-motion2mixamorig`
- **Obj2Tiles** (utility): you want to turn an OBJ model of a place into 3D Tiles levels of detail. `id:opendronemap-obj2tiles`
- **Online3DViewer** (app): you need to preview and convert 3D files in the browser. `id:kovacsv-online3dviewer`
- **openfreemap** (platform): you want free open-source map tiles and styles for sites and apps. `id:hyperknot-openfreemap`
- **OpenGeoWorld** (app): you need a quick interactive 3D model of a real-world place for visualization, demos or geographic storytelling. `id:opengeoworld`
- **openmaptiles** (utility): you want the standard OSM vector tile schema and build pipeline. `id:openmaptiles-openmaptiles`
- **OSM2World** (utility): generating 3D city geometry from OpenStreetMap in a headless or non-Blender pipeline. `id:osm2world`
- **overture-tiles** (utility): you want to build PMTiles of Overture Maps data for a MapLibre base layer. `id:overturemaps-overture-tiles`
- **pg2b3dm** (utility): you want PostGIS footprints (such as parcels or buildings) extruded and served as 3D Tiles. `id:geodan-pg2b3dm`
- **PMTiles** (utility): you want to host map tiles as one static file with no tile server. `id:protomaps-pmtiles`
- **point-generator** (utility): Use only as a historical reference for the earlier point-cloud demo. `id:storytold-point-generator`
- **Poly Haven** (website): you need free studio lighting HDRIs for garment renders. `id:poly-haven`
- **Polyfork** (website): you need ready 3D models a coding agent can import and tweak. `id:polyfork-dev`
- **prompt2rig** (app): you want a prompt-to-rigged-character-performance pipeline to learn from. `id:blendi-remade-prompt2rig`
- **psd2live** (utility): you want layered PSDs turned into rigged Live2D models automatically. `id:tsunehimatoi-psd2live`
- **rigby2d** (app): you want an open-source 2D skeletal animation editor with auto-rig. `id:jaisurya-dev-art-rigby2d`
- **ScanDot** (app): you want to experiment with phone-based 3D point-cloud capture on an ARCore Depth device. `id:faizwashere-scandot`
- **Sketchfab** (platform): sourcing CC0 or CC-BY assets legally, or embedding interactive 3D models in client presentations and web pages. `id:sketchfab`
- **smolglb** (utility): you want a quick browser-based GLB optimizer for a product model. `id:sweriko-smolglb`
- **splat-transform** (utility): you want to convert and compress splat files for web delivery. `id:playcanvas-splat-transform`
- **spreet** (utility): you need to build MapLibre sprite sheets from your own SVG icons. `id:flother-spreet`
- **springbones** (utility): you want bouncy secondary motion on hair, tails and cloth bones in Blender. `id:artellblender-springbones`
- **Style3D** (platform): you want an AI-forward 3D garment pipeline from sketch to production files. `id:style3d-fashion-ai`
- **SysMocap** (app): you want real-time motion capture driving a 3D virtual character. `id:xianfei-sysmocap`
- **SystemAnimatorOnline** (app): you want browser-based AI full-body motion capture and XR avatar animation. `id:butzyung-systemanimatoronline`
- **terrastories** (app): you want a community geostorytelling app as a model for place-linked community stories. `id:terrastories-terrastories`
- **tgen** (utility): you need seamless procedural textures for fabrics and materials. `id:schalkt-tgen`
- **The New Black AI: CLO3D alternatives** (website): picking tools by whether you need simulation, patterns or just product images. `id:the-new-black-ai-clo3d-alternatives`
- **tilemaker** (utility): you want OpenStreetMap vector tiles built without a database stack. `id:systemed-tilemaker`
- **tileserver-gl** (utility): you want to self-host vector tiles and render raster tiles from MapLibre styles. `id:maptiler-tileserver-gl`
- **titiler** (utility): you want dynamic raster tile services from Cloud Optimized GeoTIFFs for satellite layers. `id:developmentseed-titiler`
- **TurboSquid** (platform): free libraries lack a specific product or furniture piece and buying a model beats modeling it. `id:turbosquid`
- **TURNA: 3D clothing in Blender** (website): making drape previews for free in Blender. `id:turna-3d-clothing-in-blender`
- **tylertoo** (utility): you want to convert GeoParquet straight to PMTiles. `id:geoparquet-io-tylertoo`
- **versatiles-rs** (utility): you want a toolkit to convert, serve and validate map tiles. `id:versatiles-org-versatiles-rs`
- **VRM-Addon-for-Blender** (utility): you want to import, export and edit VRM avatars in Blender. `id:saturday06-vrm-addon-for-blender`
- **worldview** (app): you want to browse global daily NASA satellite imagery and see how GIBS layers are used. `id:nasa-gibs-worldview`
- **xsens-packet-send** (utility): you want to replay recorded Xsens mocap traffic into Unreal for testing. `id:storytold-xsens-packet-send`

### Models, research and datasets (26) - full detail: [3d-and-immersive/models-research-and-datasets.md](3d-and-immersive/models-research-and-datasets.md)

- **Hunyuan3D-2** (model): you want high-resolution 3D asset generation from an image or text; check the model licence for commercial use. `id:tencent-hunyuan-hunyuan3d-2`
- **Microsoft TRELLIS** (model): generating textured 3D props, furniture or product models from reference images at higher quality than fast baselines, locally and free. `id:trellis`
- **AniGen** (model): you want animatable 3D assets generated rather than static meshes. `id:vast-ai-research-anigen`
- **AnimateAnyone** (research): you want to study pose-driven character image animation; check availability and licence. `id:humanaigc-animateanyone`
- **ContourCraft** (research): exploring learned multi-garment simulation research. `id:dolorousrtur-contourcraft`
- **EasyMocap** (research): you want research-grade human motion capture from video. `id:zju3dv-easymocap`
- **FabricDiffusion** (model): you want to extract a print or fabric from a photo and apply it to a 3D garment. `id:humansensinglab-fabric-diffusion`
- **FlashWorld** (research): you want fast high-quality 3D scene generation from text or images. `id:imlixinyang-flashworld`
- **gaussian-splatting** (research): you need the original 3D Gaussian Splatting reference code; check its non-commercial licence. `id:graphdeco-inria-gaussian-splatting`
- **Hunyuan3D-2.1** (model): you want 3D assets from images with production-ready PBR materials; check the licence. `id:tencent-hunyuan-hunyuan3d-2-1`
- **HY-Motion-1.0** (model): you want 3D character animation generated from text; check the licence. `id:tencent-hunyuan-hy-motion-1-0`
- **IMAGGarment** (research): researching controllable garment image generation. `id:muzishen-imaggarment`
- **kimodo** (model): you want a kinematic motion diffusion model for character animation. `id:nv-tlabs-kimodo`
- **ll3m** (research): you want to see how an LLM writes Blender Python to build 3D assets. `id:threedle-ll3m`
- **mapterhorn** (dataset): you want public global terrain tiles for 3D relief on web maps. `id:mapterhorn-mapterhorn`
- **MIDI-3D** (model): you want a 3D scene with several objects generated from a single image. `id:vast-ai-research-midi-3d`
- **motion-diffusion-model** (model): you want text-to-human-motion generation, the reference MDM model. `id:guytevet-motion-diffusion-model`
- **NI-Tex** (model): generating physically based fabric textures for garment meshes from images. `id:sii-hui-ni-tex`
- **openfreemap-styles** (dataset): you want the style JSON files for OpenFreeMap to copy and customise. `id:hyperknot-openfreemap-styles`
- **osm-liberty** (dataset): you want a free ready-made OSM basemap style to restyle for your app. `id:maputnik-osm-liberty`
- **Polyfork catalog** (dataset): an agent needs free 3D assets and a machine-readable list of what exists. `id:lucas-martinic-polyfork-catalog`
- **sage** (research): you want agentic 3D scene generation for simulation environments. `id:nvlabs-sage`
- **SceneGen** (research): you want to study single-image 3D scene generation. `id:mengmouxu-scenegen`
- **Step1X-3D** (model): you want controllable textured 3D generation as an alternative image-to-3D model. `id:stepfun-ai-step1x-3d`
- **TripoSR** (model): Use for quick draft meshes of furniture or objects from one product photo when speed matters more than fidelity. `id:triposr`
- **UniRig** (model): you want automatic skeleton rigging for diverse 3D models. `id:vast-ai-research-unirig`

### Learning, examples and other (34) - full detail: [3d-and-immersive/learning-examples-and-other.md](3d-and-immersive/learning-examples-and-other.md)

- **3d-tiles** (repository): you need the 3D Tiles specification for streaming geospatial 3D data. `id:cesiumgs-3d-tiles`
- **3DTopia** (repository): you want research code for fast text-to-3D generation, in about five minutes per asset. `id:3dtopia-3dtopia`
- **aeris** (example): you want a reference for a polished real-time 3D map experience in the browser. `id:kewonit-aeris`
- **Azure Kinect Sample for Unity** (example): you want a starting Unity project that reads an Azure Kinect. `id:storytold-azure-kinect-sample-for-unity`
- **Cloth-Simulation-WebGPU** (example): learning how browser cloth solvers work on the GPU. `id:nakjun-cloth-simulation-webgpu`
- **cube 3d text** (repository): you need a web tool that renders 3D cube-style text in any language. `id:easecation-cube-3d-text`
- **cup-demo** (example): studying a 3D product configurator where users place artwork on a product in real time. `id:iosorin-cup-demo`
- **explore-site** (example): you want a reference app showing Overture themes on a MapLibre map. `id:overturemaps-explore-site`
- **geocoding-playground** (example): you want an example of in-browser geocoding on Overture data with DuckDB-WASM and no server. `id:walkthru-earth-geocoding-playground`
- **GetLayers 3D Scenes** (gallery): you want cinematic 3D scene designs and the prompts behind them as inspiration or a starting point. `id:getlayers-3d-scenes`
- **glTF** (repository): you need the glTF 3D asset format specification and extensions. `id:khronosgroup-gltf`
- **gods-eye-view** (example): you want an example of a cinematic spatial globe interface built in the browser. `id:bilawalsidhu-gods-eye-view`
- **Hunyuan3D 1** (repository): you want an open framework for text-to-3D and image-to-3D generation from Tencent Hunyuan. `id:tencent-hunyuan-hunyuan3d-1`
- **image to 3d bbox** (repository): you want a small example of predicting a car's 3D bounding box from a 2D image with a CNN. `id:experiencor-image-to-3d-bbox`
- **image to 3dlab** (repository): you want to turn a prompt or picture into a textured, rigged, animated game character locally on Apple Silicon or NVIDIA. `id:bingeljell-image-to-3dlab`
- **img2threejs** (repository): you want an agent to rebuild an object from a reference image as a procedural, animation-ready Three.js model. `id:img2threejs-img2threejs`
- **Infinigen** (repository): a project needs generated natural surroundings, synthetic training scenes or endless environment variation rather than hand-placed assets. `id:infinigen`
- **KitBash3D** (digital-product): renders need high-quality surrounding city or environment buildings fast and the budget allows commercial kits. `id:kitbash3d`
- **maplibre-style-spec** (repository): an agent must write or validate MapLibre style JSON, with the spec and validator. `id:maplibre-maplibre-style-spec`
- **maplibre-tile-spec** (repository): you want the next-generation MapLibre vector tile format specification (MLT). `id:maplibre-maplibre-tile-spec`
- **MapStage** (example): you want an example narrative map stage built on MapLibre for animated storytelling. `id:hopechen067-mapstage`
- **mini-macau** (example): you want an example 3D city transit visualisation with MapLibre and deck.gl. `id:asdfghj1237890-mini-macau`
- **modly** (repository): you want a desktop app that makes 3D models from images or prompts entirely on your own GPU. `id:lightningpixel-modly`
- **mvs texturing** (repository): you have a 3D reconstruction from multi-view stereo images and need an algorithm to texture it. `id:nmoehrle-mvs-texturing`
- **Scenario for Blender** (repository): you want AI generation lanes inside Blender itself, including blockout-to-scene workflows drivable by agents through MCP. `id:scenario-for-blender`
- **Sculta (formerly Forma)** (repository): an agent needs to create or edit real 3D geometry through a tiny scriptable engine instead of driving the full Blender application. `id:sculta-forma`
- **Spark (fork)** (repository): you want Gaussian splats inside a three.js scene; for current releases prefer the upstream repository. `id:storytold-spark`
- **stable dreamfusion** (repository): you want to generate 3D models from text or an image with NeRF plus diffusion and export a mesh. `id:ashawkey-stable-dreamfusion`
- **stlTexturizer** (repository): you want to add a physical surface texture to a 3D-print model. `id:cnckitchen-stltexturizer`
- **text2room** (repository): you want research code that builds textured 3D room meshes from a text prompt (ICCV 2023). `id:lukashoel-text2room`
- **toyxyz RGB MoCap** (repository): walkthroughs or presentations need human motion/avatars captured without mocap hardware. `id:toyxyz-rgbmocap`
- **webxr** (repository): you need the WebXR Device API specification. `id:immersive-web-webxr`
- **Wonder3D** (repository): you want research code that builds a 3D asset from a single image using cross-domain diffusion. `id:xxlong0-wonder3d`
- **XPBD-Cloth** (example): studying a GPU XPBD cloth solver implementation. `id:steampower33-xpbd-cloth`

