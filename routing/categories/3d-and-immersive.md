# Category: 3D & Immersive

3D generation, three.js and R3F, Blender control, scene tools. Start here for anything 3D on the web or in Blender.

- Entries: 97 | Featured: 19
- Related topics (cross-category, read these too when they match): [`3d-garment-design-and-shopify-preview`](../topics/3d-garment-design-and-shopify-preview.md), [`motion`](../topics/motion.md), [`print-on-demand-and-fashion`](../topics/print-on-demand-and-fashion.md), [`web-3d-and-creative-coding`](../topics/web-3d-and-creative-coding.md), [`cad-and-hardware`](../topics/cad-and-hardware.md), [`sacred-geometry-and-spatial-motion`](../topics/sacred-geometry-and-spatial-motion.md), [`agent-team-for-devin-3d-pipeline`](../topics/agent-team-for-devin-3d-pipeline.md)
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

- **Blender glTF exporter (Khronos)** (agent-tool, Apache-2.0) Official Khronos glTF 2.0 importer and exporter for Blender, the standard way to export a garment as GLB. _Use when:_ exporting a Blender garment to GLB for Shopify and the web. <https://github.com/KhronosGroup/glTF-Blender-IO> `id:khronosgroup-gltf-blender-io`
- **Blender Lab MCP Server (official)** (agent-tool, GPL-3.0) Blender Lab's official MCP server and add-on: a natural-language interface to Blender's Python API with bundled docs, scene summaries, screenshots and code execution. Needs Blender 5.1 or newer; GPL-3.0. _Use when:_ you want the Blender-maintained route to drive Blender from an LLM; it runs generated code unguarded, so isolate it. <https://projects.blender.org/lab/blender_mcp> `id:blender-lab-blender-mcp`
- **Blender MCP** (agent-tool, MIT) Third-party MCP integration for prompt-assisted 3D modelling, scene creation and manipulation in Blender. Not made by the Blender project; the PyPI package is now mcp-for-blender. _Use when:_ you want an AI agent to build or edit Blender scenes through MCP; it is community-made, not official. <https://github.com/ahujasid/blender-mcp> `id:ahujasid-blender-mcp`
- **Blender Skills (EL4CTEO)** (agent-skill, MIT) 28 agent skills for Blender covering modeling, UVs, texturing, baking, rigging, animation, hair, environments, optimization, export, rendering, simulation and QA, for Claude Code, Codex, Gemini CLI, Copilot and Cursor. Needs Blender 5.2 LTS or newer. _Use when:_ you want an agent to follow real Blender production workflows from modeling to export. <https://github.com/EL4CTEO/blender-skills> `id:el4cteo-blender-skills`
- **blender-agent-studio** (agent-tool, MIT) Free open-source Blender AI plugin: twelve specialist skills plus a local MCP server for asset inspection, multiview evidence renders, reference-image overlays and camera fitting, topology checks and a setup doctor. Tested on Blender 5.2 LTS; needs Bun; installers for Claude Code and Codex. _Use when:_ an agent needs Blender 5.2 skills plus a local MCP server for inspection, multiview evidence renders, reference-image overlays and a setup doctor check. <https://github.com/ifBars/blender-agent-studio> `id:ifbars-blender-agent-studio`
- **blender-skill** (agent-skill, MIT) Agent skill that gives a coding agent a headless Blender 3D asset pipeline: inspect, convert with verify, optimize, bake, render turntables, compare images with PSNR and SSIM, check budgets for web, AR and game targets, batch with a content-hash cache, plus an MCP server. Needs Blender 4.2 or newer. _Use when:_ an agent must check, optimize and render GLB assets with headless Blender, with a cache for batch runs. <https://github.com/kajisho5/blender-skill> `id:kajisho5-blender-skill`
- **cloudai-x/threejs-skills** (agent-skill) Agent skills for Three.js covering scene setup, materials, lighting, camera work and keyframe, skeletal and morph-target animation in Claude Code or Cursor. _Use when:_ an agent needs to generate or debug Three.js scenes and animations without trial-and-error on the API. <https://github.com/cloudai-x/threejs-skills> `id:cloudai-x-threejs-skills`
- **Drapewright** (website) Free browser and iPad tool that opens sewing patterns (PDF, SVG, DXF), sews them on a 3D figure from your measurements and drapes them to check fit, with an open JSON project format. Built for home sewing, not catalogue rendering; source code was announced as coming. _Use when:_ you need a free way to see how a pattern drapes in 3D before cutting. <https://drapewright.com/> `id:drapewright`
- **drei** (library, MIT) useful helpers for react-three-fiber _Use when:_ building React Three Fiber scenes and you want the standard helper kit: orbit and scroll controls, text, environment, shaders, float and camera rigs. <https://github.com/pmndrs/drei> `id:pmndrs-drei`
- **FashionCraft** (app, MIT) Open-source 3D garment design app in Rust: draw 2D patterns, sew them and drape with GPU cloth simulation. Opens and saves DXF-AAMA and DXF-ASTM, SVG and exports glTF, FBX, OBJ and more; Windows, macOS and Linux. _Use when:_ you want a free CLO-style app to try 2D pattern, sew and drape workflows without a licence. <https://github.com/opopina/fashioncraft> `id:opopina-fashioncraft`
- **glTF-Transform** (library, MIT) glTF 2.0 SDK for JavaScript and TypeScript, on Web and Node.js. _Use when:_ shrinking and cleaning a garment GLB (textures, meshes, compression) before uploading to Shopify. <https://github.com/donmccurdy/glTF-Transform> `id:donmccurdy-gltf-transform`
- **glTF-Validator** (utility, Apache-2.0) Official Khronos validator that checks glTF and GLB files for errors before use. _Use when:_ checking that a GLB is valid before uploading to a store. <https://github.com/KhronosGroup/glTF-Validator> `id:khronosgroup-gltf-validator`
- **model-viewer** (library, Apache-2.0) Google's web component for displaying interactive 3D models on the web and in AR; Shopify's 3D product viewer is built on it. _Use when:_ a web page or Shopify theme must show an interactive 3D model with AR; Shopify's 3D viewer is built on it. <https://github.com/google/model-viewer> `id:google-model-viewer`
- **opensew-2 (Blender clothing add-on)** (agent-tool, GPL-3.0) Free open-source Blender add-on for clothing design: draft flat pattern pieces from a character's measurements, sew them, drape them with Blender's cloth solver and bind the finished garment to the rig. _Use when:_ you want a Blender add-on that drafts flat pattern pieces from a character's measurements, sews them and drapes them on the body. <https://github.com/MarcelloMorettoni/opensew-2> `id:marcellomorettoni-opensew-2`
- **postprocessing** (library) Post processing library for three.js with many effects and a merged-pass pipeline. _Use when:_ adding film looks and effects to a three.js render. <https://github.com/pmndrs/postprocessing> `id:pmndrs-postprocessing`
- **React Three Fiber** (library, MIT) React renderer for three.js: build 3D scenes as declarative React components. _Use when:_ you want three.js scenes inside a React app, structured as components. <https://github.com/pmndrs/react-three-fiber> `id:pmndrs-react-three-fiber`
- **three.js** (library, MIT) Lightweight, cross-browser JavaScript 3D library with WebGL and WebGPU renderers plus SVG and CSS3D add-ons. _Use when:_ you need to put interactive 3D graphics on a web page. <https://github.com/mrdoob/three.js> `id:mrdoob-three-js`
- **three.quarks** (library, MIT) General-purpose particle system and VFX engine for three.js with trails and effects. _Use when:_ a three.js scene needs particle trails, smoke or sparks. <https://github.com/Alchemist0823/three.quarks> `id:alchemist0823-three-quarks`
- **vitryne** (app, AGPL-3.0) Open-source browser-based alternative to CLO3D, Browzwear and Style3D: draw precise patterns, sew pieces together, drape on an avatar with GPU cloth simulation, and customize fabrics. Rust and React, AGPL-3.0, self-hostable; what you make with it is yours. _Use when:_ you want a free open-source browser app to draw patterns, sew them and drape them on an avatar as a CLO3D stand-in; needs WebGPU and can be self-hosted. <https://github.com/H4kken/vitryne> `id:h4kken-vitryne`

## Full list by group (every entry in this category)

Large list (97 entries): every entry is listed below in brief. Open the group file for full descriptions of any candidate.

### Agent skills and collections (7) - full detail: [3d-and-immersive/agent-skills-and-collections.md](3d-and-immersive/agent-skills-and-collections.md)

- **Blender Skills (EL4CTEO)** (agent-skill): you want an agent to follow real Blender production workflows from modeling to export. `id:el4cteo-blender-skills`
- **blender-skill** (agent-skill): an agent must check, optimize and render GLB assets with headless Blender, with a cache for batch runs. `id:kajisho5-blender-skill`
- **cloudai-x/threejs-skills** (agent-skill): an agent needs to generate or debug Three.js scenes and animations without trial-and-error on the API. `id:cloudai-x-threejs-skills`
- **awesome 3DReconstruction list** (collection): you want a reading list of papers and resources on 3D reconstruction from images. `id:openmvg-awesome-3dreconstruction-list`
- **Awesome Text to 3D** (collection): you want a reading list of text-to-3D and diffusion-to-3D research. `id:yyeboah-awesome-text-to-3d`
- **motion-capture-data** (collection): you want raw mocap session data to experiment with. `id:storytold-motion-capture-data`
- **Spline Agent Skill (MCP)** (agent-skill): someone else will maintain the 3D result and you want an editable Spline document, not code, such as an interactive 3D hero. `id:spline-agent-skill`

### MCP servers and agent tools (9) - full detail: [3d-and-immersive/mcp-servers-and-agent-tools.md](3d-and-immersive/mcp-servers-and-agent-tools.md)

- **Blender glTF exporter (Khronos)** (agent-tool): exporting a Blender garment to GLB for Shopify and the web. `id:khronosgroup-gltf-blender-io`
- **Blender Lab MCP Server (official)** (agent-tool): you want the Blender-maintained route to drive Blender from an LLM; it runs generated code unguarded, so isolate it. `id:blender-lab-blender-mcp`
- **Blender MCP** (agent-tool): you want an AI agent to build or edit Blender scenes through MCP; it is community-made, not official. `id:ahujasid-blender-mcp`
- **blender-agent-studio** (agent-tool): an agent needs Blender 5.2 skills plus a local MCP server for inspection, multiview evidence renders, reference-image overlays and a setup doctor chec `id:ifbars-blender-agent-studio`
- **opensew-2 (Blender clothing add-on)** (agent-tool): you want a Blender add-on that drafts flat pattern pieces from a character's measurements, sews them and drapes them on the body. `id:marcellomorettoni-opensew-2`
- **blender-mcp** (agent-tool): you want a headless Blender MCP (inspect, convert, optimize, render, run bpy) with no add-on; very new, so review before trusting. `id:nirholas-blender-mcp`
- **ellmos-blender-use-mcp** (agent-tool): you want a stateless headless Blender MCP that verifies exports by reimporting and rendering four views. `id:ellmos-ai-ellmos-blender-use-mcp`
- **glbforge** (agent-tool): you want versioned performance budgets, GLB inspect and diff, SSIM-checked optimization, LOD chains and a pure-TypeScript USDZ writer as a CLI and MCP `id:glbforge-glbforge`
- **MPFB2 (MakeHuman for Blender)** (agent-tool): you want to create human bodies for clothing fit inside Blender. `id:makehumancommunity-mpfb2`

### Frameworks, libraries and SDKs (25) - full detail: [3d-and-immersive/frameworks-libraries-and-sdks.md](3d-and-immersive/frameworks-libraries-and-sdks.md)

- **drei** (library): building React Three Fiber scenes and you want the standard helper kit: orbit and scroll controls, text, environment, shaders, float and camera rigs. `id:pmndrs-drei`
- **glTF-Transform** (library): shrinking and cleaning a garment GLB (textures, meshes, compression) before uploading to Shopify. `id:donmccurdy-gltf-transform`
- **model-viewer** (library): a web page or Shopify theme must show an interactive 3D model with AR; Shopify's 3D viewer is built on it. `id:google-model-viewer`
- **postprocessing** (library): adding film looks and effects to a three.js render. `id:pmndrs-postprocessing`
- **React Three Fiber** (library): you want three.js scenes inside a React app, structured as components. `id:pmndrs-react-three-fiber`
- **three.js** (library): you need to put interactive 3D graphics on a web page. `id:mrdoob-three-js`
- **three.quarks** (library): a three.js scene needs particle trails, smoke or sparks. `id:alchemist0823-three-quarks`
- **assimp** (library): converting between 3D formats such as OBJ, FBX and glTF in code. `id:assimp-assimp`
- **Audio2Face-3D** (sdk): a 3D character should lip-sync and emote from recorded or generated speech. `id:nvidia-audio2face-3d`
- **Babylon.js** (framework): building interactive 3D motion for the web beyond three.js. `id:babylonjs-babylon-js`
- **bevy-mocap** (library): a Bevy character should be driven by ARKit facial capture. `id:storytold-bevy-mocap`
- **cesium** (library): you need a 3D globe or 3D geospatial scene in the browser. `id:cesiumgs-cesium`
- **CloudCamPlugin** (library): you want live depth-camera point clouds rendered in Unreal. `id:storytold-cloudcamplugin`
- **dioramas** (framework): you want a framework for cinematic interactive 3D websites built with AI-generated assets. `id:blendi-remade-dioramas`
- **engine** (library): you want an open-source WebGL and WebGPU 3D engine with an editor for interactive 3D web experiences. `id:playcanvas-engine`
- **FineTrainers (conditioning fork)** (library): you want to fine-tune open video-generation models with LoRA. `id:storytold-finetrainers-conditioning`
- **GarmentCode** (framework): you want sewing patterns defined as Python programs that can be varied and simulated. `id:maria-korosteleva-garmentcode`
- **immersive-web-sdk** (framework): you want WebXR experiences with spatial UI, hand interactions and locomotion on top of three.js. `id:meta-immersive-web-sdk`
- **k4a-sys (Linux patch)** (library): you need Azure Kinect Rust bindings that compile on Linux. `id:storytold-k4a-sys-temp`
- **KTX-Software** (library): GLB textures must be compressed to KTX2 to hit a size budget. `id:khronosgroup-ktx-software`
- **NvidiaWarp-GarmentCode** (library): you need local GPU cloth simulation for generated garments. `id:maria-korosteleva-nvidiawarp-garmentcode`
- **OpenUSD** (library): you want the reference USD library (usd-core Python wheel) to inspect or validate USDZ files. `id:pixaranimationstudios-openusd`
- **react-postprocessing** (library): a React three.js scene needs a cinematic look. `id:pmndrs-react-postprocessing`
- **SMPL-X** (library): you need parametric human bodies to fit and drape garments on. `id:vchoutas-smplx`
- **trimesh** (library): scripting mesh cleanup and conversion in Python. `id:mikedh-trimesh`

### Apps, platforms, APIs and websites (33) - full detail: [3d-and-immersive/apps-platforms-apis-and-websites.md](3d-and-immersive/apps-platforms-apis-and-websites.md)

- **Drapewright** (website): you need a free way to see how a pattern drapes in 3D before cutting. `id:drapewright`
- **FashionCraft** (app): you want a free CLO-style app to try 2D pattern, sew and drape workflows without a licence. `id:opopina-fashioncraft`
- **glTF-Validator** (utility): checking that a GLB is valid before uploading to a store. `id:khronosgroup-gltf-validator`
- **vitryne** (app): you want a free open-source browser app to draw patterns, sew them and drape them on an avatar as a CLO3D stand-in; needs WebGPU and can be self-hoste `id:h4kken-vitryne`
- **ac9_cloth_retopo** (utility): CLO garments exported as meshes need clean topology for rendering or games. `id:openfashion-labs-ac9-cloth-retopo`
- **ambientCG** (website): you need free fabric and material textures for garment previews. `id:ambientcg`
- **Beforewear** (platform): you want AI-generated garments whose prints stay locked to the cloth across seams and folds. `id:beforewear-platform`
- **Blender Seams to Sewing Pattern** (utility): you want to flatten a 3D garment model into printable pattern pieces in Blender. `id:artyredd-blender-seams-to-sewing-pattern`
- **BlenderUSDZ** (utility): you need a USDZ export from Blender for iOS AR Quick Look. `id:robmcrosby-blenderusdz`
- **Clothink: CLO 3D alternatives** (website): comparing free and paid CLO 3D replacements and their licence limits. `id:clothink-clo-3d-alternatives`
- **cloud-worker** (utility): you want to run an open-weights video model on rented GPUs through ComfyUI. `id:storytold-cloud-worker`
- **cloudcam** (app): you want a Rust pipeline from depth cameras to point-cloud streams. `id:storytold-cloudcam`
- **Costumy** (app): you want a lightweight reference for going from 2D pattern pieces to a 3D preview. `id:cdrinmatane-costumy`
- **geometry-script** (utility): you want to script Blender Geometry Nodes in Python to generate procedural geometry and patterns. `id:carson-katri-geometry-script`
- **gltf-pipeline** (utility): converting glTF to GLB and applying Draco compression from the command line. `id:cesiumgs-gltf-pipeline`
- **glTF-Sample-Viewer** (app): you want Khronos's reference PBR renderer to cross-check how a GLB should look. `id:khronosgroup-gltf-sample-viewer`
- **gltfjsx** (utility): turning a GLB into a React Three Fiber component for a custom storefront viewer. `id:pmndrs-gltfjsx`
- **klo3d** (app): following a very early browser CLO3D alternative project; pre-MVP, so not for production yet. `id:jyee4187-klo3d`
- **LiveScan3D** (app): you want multi-sensor live 3D capture of a person or room. `id:storytold-livescan3d`
- **MakeHuman community** (website): you need a free avatar base for garments with no licence trouble. `id:makehuman-community`
- **makehuman2** (app): you need a free adjustable human body base for draping garments; alpha status. `id:makehumancommunity-makehuman2`
- **Marvelous Designer: best 3D clothing design software** (website): you want a neutral-ish map of the 3D garment software landscape. `id:marvelous-designer-best-3d-clothing-design-software`
- **Online3DViewer** (app): you need to preview and convert 3D files in the browser. `id:kovacsv-online3dviewer`
- **point-generator** (utility): Use only as a historical reference for the earlier point-cloud demo. `id:storytold-point-generator`
- **Poly Haven** (website): you need free studio lighting HDRIs for garment renders. `id:poly-haven`
- **Polyfork** (website): you need ready 3D models a coding agent can import and tweak. `id:polyfork-dev`
- **ScanDot** (app): you want to experiment with phone-based 3D point-cloud capture on an ARCore Depth device. `id:faizwashere-scandot`
- **smolglb** (utility): you want a quick browser-based GLB optimizer for a product model. `id:sweriko-smolglb`
- **Style3D** (platform): you want an AI-forward 3D garment pipeline from sketch to production files. `id:style3d-fashion-ai`
- **tgen** (utility): you need seamless procedural textures for fabrics and materials. `id:schalkt-tgen`
- **The New Black AI: CLO3D alternatives** (website): picking tools by whether you need simulation, patterns or just product images. `id:the-new-black-ai-clo3d-alternatives`
- **TURNA: 3D clothing in Blender** (website): making drape previews for free in Blender. `id:turna-3d-clothing-in-blender`
- **xsens-packet-send** (utility): you want to replay recorded Xsens mocap traffic into Unreal for testing. `id:storytold-xsens-packet-send`

### Models, research and datasets (5) - full detail: [3d-and-immersive/models-research-and-datasets.md](3d-and-immersive/models-research-and-datasets.md)

- **ContourCraft** (research): exploring learned multi-garment simulation research. `id:dolorousrtur-contourcraft`
- **FabricDiffusion** (model): you want to extract a print or fabric from a photo and apply it to a 3D garment. `id:humansensinglab-fabric-diffusion`
- **IMAGGarment** (research): researching controllable garment image generation. `id:muzishen-imaggarment`
- **NI-Tex** (model): generating physically based fabric textures for garment meshes from images. `id:sii-hui-ni-tex`
- **Polyfork catalog** (dataset): an agent needs free 3D assets and a machine-readable list of what exists. `id:lucas-martinic-polyfork-catalog`

### Learning, examples and other (18) - full detail: [3d-and-immersive/learning-examples-and-other.md](3d-and-immersive/learning-examples-and-other.md)

- **3DTopia** (repository): you want research code for fast text-to-3D generation, in about five minutes per asset. `id:3dtopia-3dtopia`
- **Azure Kinect Sample for Unity** (example): you want a starting Unity project that reads an Azure Kinect. `id:storytold-azure-kinect-sample-for-unity`
- **Cloth-Simulation-WebGPU** (example): learning how browser cloth solvers work on the GPU. `id:nakjun-cloth-simulation-webgpu`
- **cube 3d text** (repository): you need a web tool that renders 3D cube-style text in any language. `id:easecation-cube-3d-text`
- **cup-demo** (example): studying a 3D product configurator where users place artwork on a product in real time. `id:iosorin-cup-demo`
- **GetLayers 3D Scenes** (gallery): you want cinematic 3D scene designs and the prompts behind them as inspiration or a starting point. `id:getlayers-3d-scenes`
- **Hunyuan3D 1** (repository): you want an open framework for text-to-3D and image-to-3D generation from Tencent Hunyuan. `id:tencent-hunyuan-hunyuan3d-1`
- **image to 3d bbox** (repository): you want a small example of predicting a car's 3D bounding box from a 2D image with a CNN. `id:experiencor-image-to-3d-bbox`
- **image to 3dlab** (repository): you want to turn a prompt or picture into a textured, rigged, animated game character locally on Apple Silicon or NVIDIA. `id:bingeljell-image-to-3dlab`
- **img2threejs** (repository): you want an agent to rebuild an object from a reference image as a procedural, animation-ready Three.js model. `id:img2threejs-img2threejs`
- **modly** (repository): you want a desktop app that makes 3D models from images or prompts entirely on your own GPU. `id:lightningpixel-modly`
- **mvs texturing** (repository): you have a 3D reconstruction from multi-view stereo images and need an algorithm to texture it. `id:nmoehrle-mvs-texturing`
- **Spark (fork)** (repository): you want Gaussian splats inside a three.js scene; for current releases prefer the upstream repository. `id:storytold-spark`
- **stable dreamfusion** (repository): you want to generate 3D models from text or an image with NeRF plus diffusion and export a mesh. `id:ashawkey-stable-dreamfusion`
- **stlTexturizer** (repository): you want to add a physical surface texture to a 3D-print model. `id:cnckitchen-stltexturizer`
- **text2room** (repository): you want research code that builds textured 3D room meshes from a text prompt (ICCV 2023). `id:lukashoel-text2room`
- **Wonder3D** (repository): you want research code that builds a 3D asset from a single image using cross-domain diffusion. `id:xxlong0-wonder3d`
- **XPBD-Cloth** (example): studying a GPU XPBD cloth solver implementation. `id:steampower33-xpbd-cloth`

