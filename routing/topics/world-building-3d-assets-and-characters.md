# Topic: World building, 3D assets, characters and gamified interfaces

Game engines and engine MCP servers, map and level editors, procedural world and fantasy map generators, text and image to 3D, gaussian splatting, rigging, VRM and Live2D characters, motion capture and text-to-motion, spatial maps and 3D tiles, NPCs and gamification.

- Entries: 184 across 11 categories
- Categories to also check: [`Game & World Building`](../categories/game-and-world-building.md), [`3D & Immersive`](../categories/3d-and-immersive.md)
- Router: [ROUTER.md](../ROUTER.md)

## Start here (editor's picks for this topic)

- **godot** (framework, MIT) Godot Engine – Multi-platform 2D and 3D game engine _Use when:_ you want a free open-source 2D and 3D engine with a scene editor and animation tools to build worlds, games and gamified interfaces. <https://github.com/godotengine/godot> `id:godotengine-godot`
- **Fantasy-Map-Generator** (app) Web application generating interactive and highly customizable maps _Use when:_ you want to generate and edit interactive fantasy world maps with states, religions, cultures and burgs, and export for lore or games. <https://github.com/Azgaar/Fantasy-Map-Generator> `id:azgaar-fantasy-map-generator`
- **Hunyuan3D-2** (model) High-Resolution 3D Assets Generation with Large Scale Hunyuan3D Diffusion Models. _Use when:_ you want high-resolution 3D asset generation from an image or text; check the model licence for commercial use. <https://github.com/Tencent-Hunyuan/Hunyuan3D-2> `id:tencent-hunyuan-hunyuan3d-2`
- **supersplat** (app, MIT) 3D Gaussian Splat Editor _Use when:_ you want to clean up and edit gaussian splat scenes in the browser. <https://github.com/playcanvas/supersplat> `id:playcanvas-supersplat`
- **three-vrm** (library, MIT) Use VRM on Three.js _Use when:_ you want to load and animate VRM avatars on a three.js website. <https://github.com/pixiv/three-vrm> `id:pixiv-three-vrm`
- **freemocap** (app, AGPL-3.0) Free Motion Capture for Everyone 💀✨ _Use when:_ you want free markerless motion capture from ordinary cameras. <https://github.com/freemocap/freemocap> `id:freemocap-freemocap`
- **maplibre-gl-js** (library) MapLibre GL JS - Interactive vector tile maps in the browser _Use when:_ you want open-source interactive vector maps in the browser, free of vendor lock-in. <https://github.com/maplibre/maplibre-gl-js> `id:maplibre-maplibre-gl-js`
- **godogen** (agent-skill, MIT) Skills for Claude Code, Codex and Antigravity to build games, and anything else a game engine renders well _Use when:_ you want agent skills that build complete Godot games and 3D projects from a prompt. <https://github.com/htdt/godogen> `id:htdt-godogen`
- **deck.gl** (library, MIT) WebGL2 powered visualization framework _Use when:_ you want WebGL layers for large geospatial and 3D map visualisations. <https://github.com/visgl/deck.gl> `id:visgl-deck-gl`

Step-by-step guide: [`workflows/world-building-3d-assets-and-characters.md`](../../workflows/world-building-3d-assets-and-characters.md)

**Cautions:** Check licences of models, assets and tilesets (many research models are non-commercial); disclose AI characters; use only assets you own or may license; verify generated 3D and rigs in a viewer before shipping.

## How to use this file (do not skip)

1. Write down the task as 2-6 needs (for example: caption, animate, render, add sound).
2. Read EVERY group heading below and the full list under each group that could touch a need. Do not stop at the first match; popular tools are not always the best fit.
3. Shortlist 1-3 candidates per need. Prefer entries marked featured in the shortlist, then compare licence, kind, maintenance and fit.
4. Answer with a TOOL PLAN table: need | chosen tool (url) | why it fits | how to use it in this workflow | fallback.
5. Add a line `Considered and rejected:` naming relevant tools you did not pick and why. This proves you read the list.
6. If a need is not covered here, say so and check the related files linked at the top before searching elsewhere.
7. Links are not installed tools. Check licence, security and cost upstream and ask the user before installing, paying or running third-party code.

## Everything tagged for this topic

Large list (184 entries): every entry is listed below in brief. Open the group file for full descriptions of any candidate.

### Agent skills and collections (9) - full detail: [world-building-3d-assets-and-characters/agent-skills-and-collections.md](world-building-3d-assets-and-characters/agent-skills-and-collections.md)

- **Blender Skills (EL4CTEO)** (agent-skill): you want an agent to follow real Blender production workflows from modeling to export. `id:el4cteo-blender-skills`
- **maplibre-agent-skills** (agent-skill): you want community agent skills that teach an AI coding assistant to write correct MapLibre GL JS code. `id:maplibre-maplibre-agent-skills`
- **shader-skills** (agent-skill): you want agent skills with 197 procedural GLSL functions across 21 modules and interactive Shadertoy-style examples to generate shaders. `id:gokayfem-shader-skills`
- **100 Avatars** (collection): you need stylised crowd avatars fast. `id:madjin-100avatars`
- **Anime Pilot** (agent-skill): Use to build an original stylised character in code, or to borrow its pace settings and compare-with-a-drawing loop. `id:andrewtdiz-anime-pilot`
- **Awesome Text to 3D** (collection): you want a reading list of text-to-3D and diffusion-to-3D research. `id:yyeboah-awesome-text-to-3d`
- **awesome-3D-gaussian-splatting** (collection): you want a curated list of 3D Gaussian Splatting papers and tools. `id:mrnerf-awesome-3d-gaussian-splatting`
- **Conceptual Smooth Rigging** (agent-skill): a Blender character pinches, loses volume or slides its feet, or an agent must build an editable 3D performance from a brief or reference. `id:gokayfem-conceptual-smooth-rigging`
- **motion-capture-data** (collection): you want raw mocap session data to experiment with. `id:storytold-motion-capture-data`

### MCP servers and agent tools (5) - full detail: [world-building-3d-assets-and-characters/mcp-servers-and-agent-tools.md](world-building-3d-assets-and-characters/mcp-servers-and-agent-tools.md)

- **Aleph** (agent-tool): you want to give an LLM satellite imagery, terrain and building data of a location. `id:belluxx-aleph`
- **Animake** (agent-tool): Use to study how to fit an editable character to reference views. `id:realtaki-animake`
- **Luanti Voyager** (agent-tool): Use to try AI agents living in a local block world. `id:toddllm-luanti-voyager`
- **mcp** (agent-tool): you need maps, geocoding and routing coverage inside China through an official MCP server. `id:baidu-maps-mcp`
- **unreal-engine-mcp** (agent-tool): building in Unreal from an agent. `id:flopperam-unreal-engine-mcp`

### Frameworks, libraries and SDKs (65) - full detail: [world-building-3d-assets-and-characters/frameworks-libraries-and-sdks.md](world-building-3d-assets-and-characters/frameworks-libraries-and-sdks.md)

- **godot** (framework): you want a free open-source 2D and 3D engine with a scene editor and animation tools to build worlds, games and gamified interfaces. `id:godotengine-godot`
- **Jolt Physics** (library): you need a production-proven C++ physics engine for a custom game engine or VR title. `id:jrouwe-joltphysics`
- **maplibre-gl-js** (library): you want open-source interactive vector maps in the browser, free of vendor lock-in. `id:maplibre-maplibre-gl-js`
- **raylib** (library): you want full control with minimal abstraction — from prototypes to shipped small-to-mid games — or want to learn how games actually work. `id:raylib`
- **spark** (library): you want to render gaussian splats inside a three.js website. `id:sparkjsdev-spark`
- **three-vrm** (library): you want to load and animate VRM avatars on a three.js website. `id:pixiv-three-vrm`
- **A-Life SDK** (library): characters should keep living while no player is near. `id:eurusik-alife-sdk`
- **bevy** (framework): you want a data-driven Rust game engine for performant simulations and worlds. `id:bevyengine-bevy`
- **BlenderProc** (library): many scenes or views must be rendered by script. `id:dlr-rm-blenderproc`
- **BuildingNodes** (library): Use to study panel-based facade generation; get permission before reusing its code. `id:durman-buildingnodes`
- **cesium** (library): you need a 3D globe or 3D geospatial scene in the browser. `id:cesiumgs-cesium`
- **Delatin** (library): Use to draw a parcel's terrain in the browser without a very heavy model. `id:mapbox-delatin`
- **ecctrl-vrm** (library): Use to move custom humanoid avatars in React Three Fiber. `id:norio-ecctrl-vrm`
- **Ensemble** (library): Use to study or script friendships, rivalries and social rules; review the advertising clause in its licence first. `id:ensemble-engine-ensemble`
- **EZ-Tree** (library): a browser 3D scene needs this effect. `id:dgreenheck-ez-tree`
- **FastNoise2** (library): you need fast procedural noise for terrain, caves or textures and want to design it in a node graph. `id:auburn-fastnoise2`
- **FastNoiseLite** (library): you want a fast portable noise library (Perlin, simplex, cellular) in JS, GLSL and other languages for organic motion fields. `id:auburn-fastnoiselite`
- **flame** (framework): you want a Flutter-based 2D game engine for app-embedded game interfaces. `id:flame-engine-flame`
- **Fyrox** (framework): you want a Rust 3D and 2D engine that ships with a scene editor. `id:fyroxengine-fyrox`
- **GDevelop** (framework): you want a no-code game and interactive-experience builder with events instead of scripts. `id:4ian-gdevelop`
- **geo-three** (library): a game needs real-world ground. `id:tentone-geo-three`
- **godot_heightmap_plugin** (library): sculpting terrain in Godot. `id:zylann-godot-heightmap-plugin`
- **gsplat** (library): you want a fast CUDA gaussian splatting library for training and rendering. `id:nerfstudio-project-gsplat`
- **HeadTTS** (library): characters need to speak with matching mouths. `id:met4citizen-headtts`
- **leafmap** (library): you want interactive maps and geospatial analysis in Python notebooks. `id:opengeos-leafmap`
- **live2d-py** (library): you want Live2D models loaded and animated from Python. `id:easylive2d-live2d-py`
- **live2d-widget** (library): you want a Live2D mascot character widget on a web page. `id:stevenjoezhang-live2d-widget`
- **LLMUnity** (library): you want to create LLM-driven characters inside Unity. `id:undreamai-llmunity`
- **luanti** (framework): you want an open-source voxel world platform scriptable in Lua. `id:luanti-org-luanti`
- **mapbox-gl-js** (library): you want a polished globe-capable vector map; note the v2 and later licence needs a Mapbox token and terms, so MapLibre is the open alternative. `id:mapbox-mapbox-gl-js`
- **maplibre-contour** (library): you want contour lines generated on the fly from raster elevation tiles in MapLibre. `id:onthegomap-maplibre-contour`
- **MarkovJunior** (library): you want a probabilistic rewrite-rule language to generate dungeons, mazes, buildings and textures. `id:mxgmn-markovjunior`
- **Mistreevous** (library): character decisions in a web game outgrow if statements and need readable, reusable trees. `id:nikkorn-mistreevous`
- **nerfstudio** (framework): you want a collaborative studio to train and view NeRFs and splats from photos or video. `id:nerfstudio-project-nerfstudio`
- **ozz-animation** (library): a game needs efficient runtime character animation, blending and skinning outside a commercial engine. `id:guillaumeblanc-ozz-animation`
- **Pixal3D** (library): the generated mesh must match the reference image. `id:tencentarc-pixal3d`
- **Planetory** (library): Use for a good-looking planet seen from orbit, stored as a small JSON description. `id:oscar-green-planetory`
- **Procedural Planets** (library): you need to design planets visually and show them from space in a web app. `id:zyfou-proceduralplanets`
- **psrdnoise** (library): animated water, clouds or lava need good noise. `id:stegu-psrdnoise`
- **PULSE** (library): Use as reading material on NPC personality; no licence file was found, so do not copy its code. `id:gh0stfish-pulse`
- **py-maplibregl** (library): you want Python bindings for MapLibre GL JS. `id:eoda-dev-py-maplibregl`
- **pyxel** (framework): you want a tiny Python retro game engine with built-in pixel editor and sound tools. `id:kitao-pyxel`
- **Rapier** (library): you need a fast physics engine for Rust or WebAssembly projects in games, animation or robotics. `id:dimforge-rapier`
- **SPAR3D** (library): the back side of a generated model must be corrected. `id:stability-ai-stable-point-aware-3d`
- **Stable Fast 3D** (library): you have a small GPU or free hosted demo and want many props. `id:stability-ai-stable-fast-3d`
- **Talkstate** (library): Use as a reference for free text talk without a paid model; ask the author before reusing code. `id:skorotkiewicz-npc-talkstate`
- **Terrain3D** (library): a Godot 4 game needs large, sculptable terrain without building your own terrain system. `id:tokisangames-terrain3d`
- **The Forge** (framework): you are building a custom AAA-style engine and want a low-level cross-platform renderer to start from. `id:confettifx-the-forge`
- **three-simplecloth** (library): capes, skirts or flags should move with a character. `id:bandinopla-three-simplecloth`
- **three-tile** (library): you want a lightweight 3D tile map and terrain framework on three.js. `id:sxguojf-three-tile`
- **three.js Procedural Animals** (library): Use for larger animals seen close up, after testing their frame cost on a phone. `id:majidmanzarpour-threejs-procedural-animals`
- **THREE.Terrain** (library): you want procedural terrain generation inside a three.js scene. `id:icecreamyou-three-terrain`
- **threejs-worldgen** (library): you want terrain plus grass presets in one package; new and unproven. `id:ahzs645-threejs-worldgen`
- **TRELLIS.2** (library): you have a concept image and a 24GB-class cloud GPU. `id:microsoft-trellis-2`
- **TripoSG** (library): you want shape now and will texture separately. `id:vast-ai-research-triposg`
- **tsl-textures** (library): you want surface variety without image downloads. `id:boytchev-tsl-textures`
- **UniVRM** (library): you want VRM avatar import and export in Unity. `id:vrm-c-univrm`
- **UtilitAI** (library): a character should choose what to do from needs and surroundings. `id:westonvincze-utility-ai`
- **Voxel Tools for Godot** (library): you need Minecraft-style or smooth voxel worlds with digging and building in Godot 4. `id:zylann-godot-voxel`
- **voxelize** (framework): Use for shared block-building worlds. `id:voxelize-voxelize`
- **WebWorldWind** (library): you want an open NASA SDK for a 3D globe with terrain and imagery layers. `id:nasaworldwind-webworldwind`
- **WeedsJS** (library): meadows or fields need variety. `id:maxliebscher-weedsjs`
- **Yuka** (library): animals or NPCs should wander, flock, follow or flee. `id:mugen87-yuka`
- **yuka-kit** (library): already on Yuka and needing ready patterns for enemies and routines. `id:jbcom-yuka-kit`
- **ZzFX** (library): you need UI and arcade blips at zero download size. `id:killedbyapixel-zzfx`

### Apps, platforms, APIs and websites (57) - full detail: [world-building-3d-assets-and-characters/apps-platforms-apis-and-websites.md](world-building-3d-assets-and-characters/apps-platforms-apis-and-websites.md)

- **Blender-OSM** (app): a project needs the real urban context around a site as a 3D massing environment in minutes rather than modeled by hand. `id:blender-osm`
- **Fantasy-Map-Generator** (app): you want to generate and edit interactive fantasy world maps with states, religions, cultures and burgs, and export for lore or games. `id:azgaar-fantasy-map-generator`
- **Mixamo** (platform): characters need rigging and quality animations fast and free — pairs with any engine. `id:mixamo`
- **supersplat** (app): you want to clean up and edit gaussian splat scenes in the browser. `id:playcanvas-supersplat`
- **tiled** (app): you want the standard flexible tilemap and level editor with export to most engines. `id:mapeditor-tiled`
- **100STYLE motion dataset** (website): you need varied walks and runs. `id:100style`
- **Agentshire** (app): you want AI agents shown as 3D NPCs in a game-like town as an agent-dashboard interface idea. `id:agentshire-agentshire`
- **AI Town** (app): characters should hold open conversations and a model and hosting bill is acceptable. `id:a16z-infra-ai-town`
- **Anderson Rohr free mocap packs** (app): you want extra captured moves in FBX to retarget onto a game rig. `id:anderson-rohr-free-mocap`
- **BlendArMocap** (utility): you want webcam motion tracking driving a Rigify rig in Blender. `id:cgtinker-blendarmocap`
- **BlenderGIS** (utility): you want to bring real-world maps, terrain and OSM data into Blender. `id:domlysz-blendergis`
- **Blosm for Blender** (app): Use to block out a city or landscape from real map data; check map and imagery terms before shipping anything. `id:vvoovv-blosm`
- **Buildify** (app): you need many believable buildings from modules. `id:buildify`
- **charbaby** (app): new realistic characters should be generated on your own machine; check the hardware it needs. `id:directed-games-charbaby`
- **CHARM** (app): a move is easier to act out on camera than to find in a library; student project. `id:josephmorris7-charm`
- **CloudRig** (utility): a production character or unusual creature needs a more configurable control rig than a one-click auto-rigger gives. `id:cloudrig`
- **CMU Motion Capture Library** (app): you need an unusual human action and can clean and retarget raw captures yourself. `id:cmu-motion-capture-library`
- **ComfyUI HY-Motion1** (app): a missing clip should be generated from text and a strong GPU is available. `id:jtydhr88-comfyui-hy-motion1`
- **Gait Motion** (utility): you need a small, offline, editable walk or jog cycle to study or retarget, without motion-capture data or accounts. `id:na-bey-gait-motion`
- **geometry-script** (utility): you want to script Blender Geometry Nodes in Python to generate procedural geometry and patterns. `id:carson-katri-geometry-script`
- **Google Maps** (platform): you need local-business discovery or location research; for agent access use google-maps-grounding-lite-mcp. `id:google-maps`
- **goxel** (app): you want a free 3D voxel editor for blocky characters and world assets. `id:guillaumechereau-goxel`
- **Habits Garden** (app): you want a gamified, social habit tracker rather than a plain checklist app. `id:habits-garden`
- **Interactive-LLM-Powered-NPCs** (app): you want LLM-powered NPCs that talk and act in existing games. `id:akshitireddy-interactive-llm-powered-npcs`
- **kepler.gl** (app): you want a no-code geospatial analysis and map visualisation tool. `id:keplergl-kepler-gl`
- **ldtk** (app): you want a modern 2D level editor with auto-tiling rules and clean JSON export. `id:deepnight-ldtk`
- **LichtFeld-Studio** (app): you want to train, inspect and export 3D Gaussian Splatting scenes in one app. `id:mrnerf-lichtfeld-studio`
- **Material Maker** (app): you need to author tileable PBR textures and materials for a game or 3D scene without Substance. `id:rodzill4-material-maker`
- **Meshy** (app): there is no GPU and you accept credits. `id:meshy`
- **Meshy AI** (platform): outsourcing asset generation to a hosted API is acceptable and local open models do not reach the needed quality. `id:meshy-ai`
- **Microsoft Rocketbox** (app): humanoid characters need real captured starts, stops, turns and idles that already share one skeleton. `id:microsoft-rocketbox`
- **mixamo-llm-mocap** (utility): you want any video turned into a Mixamo-rig animation, with an LLM-friendly spec flow. `id:squall01337-mixamo-llm-mocap`
- **Open-LLM-VTuber** (app): you want a hands-free voice chat with an LLM through an animated Live2D character. `id:open-llm-vtuber-open-llm-vtuber`
- **OSM2World** (utility): generating 3D city geometry from OpenStreetMap in a headless or non-Blender pipeline. `id:osm2world`
- **Procedural Terrains** (utility): Use to shape landscapes by hand and export them; plugin licences are listed per package. `id:zyfou-proceduralterrains`
- **prompt2rig** (app): you want a prompt-to-rigged-character-performance pipeline to learn from. `id:blendi-remade-prompt2rig`
- **psd2live** (utility): you want layered PSDs turned into rigged Live2D models automatically. `id:tsunehimatoi-psd2live`
- **QGIS** (app): working with maps and geospatial data. `id:qgis-qgis`
- **Rigi-All** (utility): an imported or game-asset skeleton needs to become an animator-friendly Rigify rig quickly. `id:rigi-all`
- **Rigmatik** (app): Use to turn a few key poses into a game animation, or to try its free attack clips. `id:rigmatik`
- **skills-service** (platform): you want a gamification platform that adds skills, points and badges to training apps. `id:nationalsecurityagency-skills-service`
- **splat-transform** (utility): you want to convert and compress splat files for web delivery. `id:playcanvas-splat-transform`
- **springbones** (utility): you want bouncy secondary motion on hair, tails and cloth bones in Blender. `id:artellblender-springbones`
- **SysMocap** (app): you want real-time motion capture driving a 3D virtual character. `id:xianfei-sysmocap`
- **TerraForge3D** (app): you want a procedural terrain generator and texturing tool exporting heightmaps and meshes. `id:jaysmito101-terraforge3d`
- **terrastories** (app): you want a community geostorytelling app as a model for place-linked community stories. `id:terrastories-terrastories`
- **Text-To-VRMA** (app): VRM characters need a new gesture or action described in words. `id:kirakun0328-text-to-vrma`
- **TextureLab** (app): Material Maker does not suit you. `id:njbrown-texturelab`
- **TrenchBroom** (app): you want a cross-platform 3D brush level editor for Quake-style maps. `id:trenchbroom-trenchbroom`
- **Tripo** (app): you compare hosted generators without a GPU. `id:tripo`
- **Unreal Engine** (platform): a project needs a full professional-grade real-time 3D engine for games, virtual production or archviz rather than a lightweight web renderer. `id:unreal-engine`
- **Unreal Heightmap** (app): terrain should look like a real location. `id:manticorp-unrealheightmap`
- **VRM-Addon-for-Blender** (utility): you want to import, export and edit VRM avatars in Blender. `id:saturday06-vrm-addon-for-blender`
- **VRoid Studio** (app): you want stylised characters that load in three.js through three-vrm. `id:vroid-studio`
- **WebODM** (app): drone photos of a plot should become a map and terrain. `id:webodm-webodm`
- **WhiteboxTools** (utility): Use for terrain analysis of a site's elevation data, slope, drainage and watershed questions before design decisions. `id:whitebox-tools`
- **xsens-packet-send** (utility): you want to replay recorded Xsens mocap traffic into Unreal for testing. `id:storytold-xsens-packet-send`

### Models, research and datasets (16) - full detail: [world-building-3d-assets-and-characters/models-research-and-datasets.md](world-building-3d-assets-and-characters/models-research-and-datasets.md)

- **Hunyuan3D-2** (model): you want high-resolution 3D asset generation from an image or text; check the model licence for commercial use. `id:tencent-hunyuan-hunyuan3d-2`
- **Microsoft TRELLIS** (model): generating textured 3D props, furniture or product models from reference images at higher quality than fast baselines, locally and free. `id:trellis`
- **100STYLE** (dataset): Use to give walks and runs a distinct character; it has no parkour moves. `id:100style-dataset`
- **Bandai Namco Research Motion Dataset** (dataset): Use for research only; the license forbids commercial use. `id:bandai-namco-motion-dataset`
- **FlashWorld** (research): you want fast high-quality 3D scene generation from text or images. `id:imlixinyang-flashworld`
- **floorplan-to-3d** (model): an existing plan image should become rough 3D walls. `id:yytsi-floorplan-to-3d`
- **gaussian-splatting** (research): you need the original 3D Gaussian Splatting reference code; check its non-commercial licence. `id:graphdeco-inria-gaussian-splatting`
- **Hunyuan3D-2.1** (model): you want 3D assets from images with production-ready PBR materials; check the licence. `id:tencent-hunyuan-hunyuan3d-2-1`
- **HY-Motion-1.0** (model): you want 3D character animation generated from text; check the licence. `id:tencent-hunyuan-hy-motion-1-0`
- **motion-diffusion-model** (model): you want text-to-human-motion generation, the reference MDM model. `id:guytevet-motion-diffusion-model`
- **OpenStreetMap** (dataset): you need free, licence-clear map data or tiles for an app instead of a paid commercial maps API. `id:openstreetmap`
- **PartCrafter** (model): a generated prop or vehicle needs parts that move or swap, and a suitable GPU is available. `id:wgsxm-partcrafter`
- **Step1X-3D** (model): you want controllable textured 3D generation as an alternative image-to-3D model. `id:stepfun-ai-step1x-3d`
- **TripoSR** (model): Use for quick draft meshes of furniture or objects from one product photo when speed matters more than fidelity. `id:triposr`
- **Ubisoft La Forge Animation Dataset (LAFAN1)** (dataset): Use for research only; it may not be used commercially or shared in modified form. `id:ubisoft-lafan1`
- **USGS 3D Elevation Program (3DEP)** (dataset): you need free US terrain data for feasibility studies, grading estimates or site analysis instead of commissioning a survey for screening-grade work. `id:usgs-3dep`

### Learning, examples and other (32) - full detail: [world-building-3d-assets-and-characters/learning-examples-and-other.md](world-building-3d-assets-and-characters/learning-examples-and-other.md)

- **APS: Advanced Perception System** (digital-product): an Unreal Engine project wants ready-made NPC perception; study its public documentation for design ideas otherwise. `id:auragame-aps`
- **ArcheAge PlayerBots (master)** (repository): studying companion bot behavior, route graphs or server-side NPC control; needs your own matching game client and server. `id:jensheitmann-archeage-playerbots`
- **eyeseeyou** (example): comparing eye rendering approaches; shading not inspected. `id:foureveur-eyeseeyou`
- **false-earth** (example): studying a WebGPU outdoor scene in R3F. `id:momentchan-false-earth`
- **hanashi-graphics-demo** (example): you want to see a Fyrox scene running in the browser. `id:storytold-hanashi-graphics-demo`
- **Hearsay** (example): Use to study how rumours travel and weaken between characters. `id:yashgurav002-hearsay`
- **img2threejs** (repository): you want an agent to rebuild an object from a reference image as a procedural, animation-ready Three.js model. `id:img2threejs-img2threejs`
- **Infinigen** (repository): a project needs generated natural surroundings, synthetic training scenes or endless environment variation rather than hand-placed assets. `id:infinigen`
- **jordglob** (example): Use to study block building on a sphere; ask before reusing code. `id:k1eu-jordglob`
- **NPC RAG System** (example): Use as reading material on forgetting curves; no licence file was found, so do not copy its code. `id:olil123-npcragsystem`
- **Patch Motion Lab** (example): you want ready motion clips as GLB files for a Three.js scene, or to see how video-derived motion transfers onto a rig before building your own. `id:patch-blendi-motion-lab`
- **physics_rapier_character_controller** (example): you need working source for a Rapier character controller. `id:threejs-example-physics-rapier-character-controller`
- **Planet Factory** (example): Use as compact code to learn how plates shape a sphere. `id:aa-blinov-planet-factory`
- **Planet Generator** (example): Use to view as a demo only, since no licence has been chosen. `id:askar-turanazarov-planet-generator`
- **PlanetBuilder** (example): Use as a historical reference for spherical block layouts. `id:svenfrankson-planetbuilder`
- **procedural-planets** (example): Use as simple starter code for noise-shaped planets. `id:xenoverseup-procedural-planets`
- **Solar System Demo** (example): Use as a starting point for round planets you walk and reshape. `id:zylann-solar-system-demo`
- **Spark (fork)** (repository): you want Gaussian splats inside a three.js scene; for current releases prefer the upstream repository. `id:storytold-spark`
- **Splat Real Estate Viewer** (example): Use as a design reference for a property tour service; no licence was found. `id:retr0-ss-splat-real-estate-viewer`
- **spooky-eyeball** (example): making an eye with iris and glossy cornea. `id:dgreenheck-spooky-eyeball`
- **stable dreamfusion** (repository): you want to generate 3D models from text or an image with NeRF plus diffusion and export a mesh. `id:ashawkey-stable-dreamfusion`
- **storyteller-bevy** (example): you want a small Rust and Bevy experiment to read. `id:storytold-storyteller-bevy`
- **storytelling** (example): telling a place-based story with a scrolling map. `id:mapbox-storytelling`
- **StreamTwo** (example): you want a worked UE project set up for live streaming. `id:storytold-streamtwo`
- **terra** (example): reading how blade grass follows a heightmap. `id:spacejack-terra`
- **threejs-procedural-dungeon** (example): you want a seeded real-time procedural dungeon generator in three.js to copy from. `id:majidmanzarpour-threejs-procedural-dungeon`
- **threejs-procedural-planets** (example): building a planet seen from space. `id:dgreenheck-threejs-procedural-planets`
- **toyxyz RGB MoCap** (repository): walkthroughs or presentations need human motion/avatars captured without mocap hardware. `id:toyxyz-rgbmocap`
- **Veloren** (repository): Use for design ideas on travel and groups; copying its code requires GPL. `id:veloren-veloren`
- **Voxel Planet** (example): Use as code for exploring a round block world; no block editing was found. `id:bhudiaxyz-voxel-planet`
- **voxel-engine (vigasilva)** (example): Use to study storing only edits on a huge planet. `id:vigasilva-voxel-engine`
- **vrm-game-starter** (repository): starting a third-person game with avatars. `id:norio-vrm-game-starter`

