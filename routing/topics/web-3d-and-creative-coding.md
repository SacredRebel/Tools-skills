# Topic: Web 3D and creative coding

three.js and react-three-fiber, particles, shaders, physics, Blender control and generative art.

- Entries: 339 across 16 categories
- Categories to also check: [`3D & Immersive`](../categories/3d-and-immersive.md), [`Creative Coding`](../categories/creative-coding.md), [`AI Agents & Skills`](../categories/ai-agents-and-skills.md)
- Router: [ROUTER.md](../ROUTER.md)

## Start here (editor's picks for this topic)

- **three.js** (library, MIT) Lightweight, cross-browser JavaScript 3D library with WebGL and WebGPU renderers plus SVG and CSS3D add-ons. _Use when:_ you need to put interactive 3D graphics on a web page. <https://github.com/mrdoob/three.js> `id:mrdoob-three-js`
- **React Three Fiber** (library, MIT) React renderer for three.js: build 3D scenes as declarative React components. _Use when:_ you want three.js scenes inside a React app, structured as components. <https://github.com/pmndrs/react-three-fiber> `id:pmndrs-react-three-fiber`
- **cloudai-x/threejs-skills** (agent-skill, MIT) Agent skills for Three.js covering scene setup, materials, lighting, camera work and keyframe, skeletal and morph-target animation in Claude Code or Cursor. _Use when:_ an agent needs to generate or debug Three.js scenes and animations without trial-and-error on the API. <https://github.com/cloudai-x/threejs-skills> `id:cloudai-x-threejs-skills`
- **Three.js Claude Skill Package** (agent-skill, MIT) 24 skills for Three.js 3D web development with Claude Code: scene graph, materials, shaders, lighting, animation, post-processing, physics, React Three Fiber, Drei, WebGPU and XR, plus scene-builder and model-optimizer agents. _Use when:_ Claude should write correct Three.js scenes and animation. <https://github.com/Impertio-Studio/Three.js-Claude-Skill-Package> `id:impertio-studio-threejs-claude-skill-package`
- **Blender MCP** (agent-tool, MIT) Third-party MCP integration for prompt-assisted 3D modelling, scene creation and manipulation in Blender. Not made by the Blender project; the PyPI package is now mcp-for-blender. _Use when:_ you want an AI agent to build or edit Blender scenes through MCP; it is community-made, not official. <https://github.com/ahujasid/blender-mcp> `id:ahujasid-blender-mcp`

## How to use this file (do not skip)

1. Write down the task as 2-6 needs (for example: caption, animate, render, add sound).
2. Read EVERY group heading below and the full list under each group that could touch a need. Do not stop at the first match; popular tools are not always the best fit.
3. Shortlist 1-3 candidates per need. Prefer entries marked featured in the shortlist, then compare licence, kind, maintenance and fit.
4. Answer with a TOOL PLAN table: need | chosen tool (url) | why it fits | how to use it in this workflow | fallback.
5. Add a line `Considered and rejected:` naming relevant tools you did not pick and why. This proves you read the list.
6. If a need is not covered here, say so and check the related files linked at the top before searching elsewhere.
7. Links are not installed tools. Check licence, security and cost upstream and ask the user before installing, paying or running third-party code.

## Everything tagged for this topic

Large list (339 entries): every entry is listed below in brief. Open the group file for full descriptions of any candidate.

### Agent skills and collections (37) - full detail: [web-3d-and-creative-coding/agent-skills-and-collections.md](web-3d-and-creative-coding/agent-skills-and-collections.md)

- **Awesome GameDev Agent Skills** (agent-skill): Equip a coding agent with game-engine-specific implementation, debugging and development guidance. `id:gamedev-skills-awesome-gamedev-agent-skills`
- **Blender Skills (EL4CTEO)** (agent-skill): you want an agent to follow real Blender production workflows from modeling to export. `id:el4cteo-blender-skills`
- **blender-skill** (agent-skill): an agent must check, optimize and render GLB assets with headless Blender, with a cache for batch runs. `id:kajisho5-blender-skill`
- **blender-skills (arjun988)** (agent-skill): an agent should drive Blender for 3D and motion work. `id:arjun988-blender-skills`
- **cloudai-x/threejs-skills** (agent-skill): an agent needs to generate or debug Three.js scenes and animations without trial-and-error on the API. `id:cloudai-x-threejs-skills`
- **dream-loop** (agent-skill): an agent should iterate on 3D visuals with self-critique. `id:achimala-dream-loop`
- **iart-ai/motion-skills** (collection): you want one install that gives an agent motion-design, animation and programmatic-video know-how across Remotion, Manim and WebGL. `id:iart-ai-motion-skills`
- **shader-skills** (agent-skill): you want agent skills with 197 procedural GLSL functions across 21 modules and interactive Shadertoy-style examples to generate shaders. `id:gokayfem-shader-skills`
- **Three.js Claude Skill Package** (agent-skill): Claude should write correct Three.js scenes and animation. `id:impertio-studio-threejs-claude-skill-package`
- **anidoodle** (agent-skill): an agent should draw illustrations and looping animations in code. `id:alexgreensh-anidoodle`
- **awesome-3D-gaussian-splatting** (collection): you want a curated list of 3D Gaussian Splatting papers and tools. `id:mrnerf-awesome-3d-gaussian-splatting`
- **Awesome-3D-Scene-Generation** (collection): you want a curated list of 3D scene generation research. `id:hzxie-awesome-3d-scene-generation`
- **Blender Hyperrealism skill** (agent-skill): making renders or baked assets that must look photographed. `id:bartindigital-blender-hyperrealism-skill`
- **Blender101** (agent-skill): lookdev of assets before export. `id:yatharthjorwal-blender101`
- **Claude Design Skillstack** (collection): you want a broad pre-built set of 3D and animation skills installed into an agent in one go. `id:freshtechbro-claudedesignskills`
- **claude-modeling-skills** (agent-skill): an asset must match a real object. `id:colinurbs-claude-modeling-skills`
- **claude-skill-awwwards** (agent-skill): an agent is building a portfolio or marketing site and needs art direction and motion patterns before it writes UI. `id:tponscr-debug-claude-skill-awwwards`
- **Conceptual Smooth Rigging** (agent-skill): a Blender character pinches, loses volume or slides its feet, or an agent must build an editable 3D performance from a brief or reference. `id:gokayfem-conceptual-smooth-rigging`
- **Game Creator add-multiplayer** (collection): a single-player browser game made with this kit needs rooms. `id:playableintelligence-game-creator`
- **hyperrealistic3d** (agent-skill): modelling a hero prop to realistic standard. `id:hyper3dp-hyperrealistic3d`
- **jithinolickal/blender** (agent-skill): driving Blender from an agent for general 3D work. `id:jithinolickal-blender`
- **juice** (agent-skill): you need concrete numbers for hitstop, shake and flash in a canvas or DOM game. `id:ch3aly-jpg-juice`
- **Letadev parkour skill and kit** (agent-skill): a three.js character needs vaulting, climbing, sliding and rolling with obstacle detection. `id:leta-gamedev`
- **MengTo Skills (3d-realism-with-dream-loop, threejs)** (agent-skill): you want a realism-specific variant of the target-image loop. `id:mengto-skills-dream-loop-3d`
- **OpenEyes Claude Blender skills** (agent-skill): you want measurable realism targets instead of adjectives. `id:openeyesai-claude-blender-skills`
- **opus-video-skills** (agent-skill): exploring code-generated video skills. `id:tuzhechen2005-opus-video-skills`
- **papercraft** (agent-skill): an agent should build pop-up paper-style games, scenes, pages or animations. `id:xikhar-papercraft`
- **R3F Skills** (agent-skill): the game is written in React Three Fiber. `id:enzed-r3f-skills`
- **shader-dev (MiniMax skills)** (agent-skill): writing a custom fullscreen or material shader. `id:minimax-ai-skills-shader-dev`
- **Shorts Studio Skills** (agent-skill): you want vertical animated shorts with captions rendered on your own PC without an AI video generator. `id:fahniazz-shorts-studio-skills`
- **Spline Agent Skill (MCP)** (agent-skill): someone else will maintain the 3D result and you want an editable Spline document, not code, such as an interactive 3D hero. `id:spline-agent-skill`
- **three-agent-skills** (agent-skill): you want an agent to avoid common Three.js mistakes. `id:emalorenzo-three-agent-skills`
- **Three.js Game Skills** (agent-skill): an agent should upgrade a browser game's graphics and prove it with screenshots. `id:majidmanzarpour-threejs-game-skills`
- **umbrella** (collection): you want a large set of small TypeScript packages for geometry, colour, hex grids and generative systems. `id:thi-ng-umbrella`
- **Visualize** (agent-skill): a product or building system needs a turnable 3D explainer with narration. `id:aaryan1524-visualize`
- **WebGPU Three.js TSL skill** (agent-skill): porting GLSL to TSL or writing WebGPU effects. `id:dgreenheck-webgpu-claude-skill`
- **wolffe three.js-skills** (agent-skill): you need a material-specific recipe (metal, rust, glass, paint). `id:wolffe-three-js-skills`

### MCP servers and agent tools (14) - full detail: [web-3d-and-creative-coding/mcp-servers-and-agent-tools.md](web-3d-and-creative-coding/mcp-servers-and-agent-tools.md)

- **Blender glTF exporter (Khronos)** (agent-tool): exporting a Blender garment to GLB for Shopify and the web. `id:khronosgroup-gltf-blender-io`
- **Blender Lab MCP Server (official)** (agent-tool): you want the Blender-maintained route to drive Blender from an LLM; it runs generated code unguarded, so isolate it. `id:blender-lab-blender-mcp`
- **Blender MCP** (agent-tool): you want an AI agent to build or edit Blender scenes through MCP; it is community-made, not official. `id:ahujasid-blender-mcp`
- **blender-agent-studio** (agent-tool): an agent needs Blender 5.2 skills plus a local MCP server for inspection, multiview evidence renders, reference-image overlays and a setup doctor chec `id:ifbars-blender-agent-studio`
- **opensew-2 (Blender clothing add-on)** (agent-tool): you want a Blender add-on that drafts flat pattern pieces from a character's measurements, sews them and drapes them on the body. `id:marcellomorettoni-opensew-2`
- **3d-asset-server** (agent-tool): a tool needs one search endpoint across asset sites. `id:arielshad-3d-asset-server`
- **blender-assets-mcp** (agent-tool): dressing a Blender scene with free assets. `id:timothefcn-blender-assets-mcp`
- **blender-mcp** (agent-tool): you want a headless Blender MCP (inspect, convert, optimize, render, run bpy) with no add-on; very new, so review before trusting. `id:nirholas-blender-mcp`
- **ellmos-blender-use-mcp** (agent-tool): you want a stateless headless Blender MCP that verifies exports by reimporting and rendering four views. `id:ellmos-ai-ellmos-blender-use-mcp`
- **godot-mcp-pro** (agent-tool): you want an agent to drive Godot 4 (scenes, animation, 3D) through 160+ MCP tools. `id:youichi-uda-godot-mcp-pro`
- **MPFB2 (MakeHuman for Blender)** (agent-tool): you want to create human bodies for clothing fit inside Blender. `id:makehumancommunity-mpfb2`
- **three.ws 3D Toolkit MCP** (agent-tool): you want draw calls and triangles with each screenshot. `id:nirholas-three-ws-3d-toolkit`
- **threejs-devtools-mcp** (agent-tool): an agent should inspect and tune a live Three.js scene, capture frames and run Playwright helpers. `id:dmitriygolub-threejs-devtools-mcp`
- **Threesmith** (agent-tool): verifying a scene renders at all after a change. `id:laaielichter-threesmith`

### Frameworks, libraries and SDKs (103) - full detail: [web-3d-and-creative-coding/frameworks-libraries-and-sdks.md](web-3d-and-creative-coding/frameworks-libraries-and-sdks.md)

- **3d-force-graph** (library): you want a 3D force-directed network of nodes and links to show communities and connections. `id:vasturiano-3d-force-graph`
- **deck.gl** (library): you want WebGL layers for large geospatial and 3D map visualisations. `id:visgl-deck-gl`
- **globe.gl** (library): you want a ready 3D globe component with points, arcs, polygons, hex bins, labels and custom 3D objects, the fastest start for a community-node globe. `id:vasturiano-globe-gl`
- **godot** (framework): you want a free open-source 2D and 3D engine with a scene editor and animation tools to build worlds, games and gamified interfaces. `id:godotengine-godot`
- **Jolt Physics** (library): you need a production-proven C++ physics engine for a custom game engine or VR title. `id:jrouwe-joltphysics`
- **maplibre-gl-js** (library): you want open-source interactive vector maps in the browser, free of vendor lock-in. `id:maplibre-maplibre-gl-js`
- **ogl** (library): you want a tiny, dependency-free WebGL library for custom shader sites where three.js is too heavy. `id:oframe-ogl`
- **postprocessing** (library): adding film looks and effects to a three.js render. `id:pmndrs-postprocessing`
- **React Three Fiber** (library): you want three.js scenes inside a React app, structured as components. `id:pmndrs-react-three-fiber`
- **shaders** (library): you want ready-made GPU shader backgrounds (mesh gradients, swirls, warps, grain, dithering, voronoi) as drop-in React or vanilla components for hero  `id:paper-design-shaders`
- **three-globe** (library): you want the globe as a reusable three.js object to place inside your own scene, camera and effects. `id:vasturiano-three-globe`
- **three.js** (library): you need to put interactive 3D graphics on a web page. `id:mrdoob-three-js`
- **three.quarks** (library): a three.js scene needs particle trails, smoke or sparks. `id:alchemist0823-three-quarks`
- **tsParticles** (library): a web page needs confetti, fireworks, snow or ambient particle effects with a framework wrapper. `id:tsparticles-tsparticles`
- **Babylon.js** (framework): building interactive 3D motion for the web beyond three.js. `id:babylonjs-babylon-js`
- **bevy** (framework): you want a data-driven Rust game engine for performant simulations and worlds. `id:bevyengine-bevy`
- **BlenderProc** (library): many scenes or views must be rendered by script. `id:dlr-rm-blenderproc`
- **Box2D** (library): Use for any 2D game needing robust, battle-tested physics. `id:box2d`
- **Bullet Physics** (library): a custom or open engine needs proven 3D physics. `id:bullet3`
- **Butterchurn** (library): you want rich ready-made audio-reactive visuals in a web app with little work. `id:butterchurn`
- **camera-controls** (library): camera moves must glide between views instead of snapping. `id:yomotsu-camera-controls`
- **cannon-es** (library): a small project needs basic rigid bodies; little recent activity. `id:pmndrs-cannon-es`
- **canvas-sketch** (framework): you want a framework for generative artwork with export of high-resolution images and video. `id:mattdesl-canvas-sketch`
- **canvas-ui** (component-library): you want creative canvas components where WebGL effects run over real HTML in React, Vue, Svelte or vanilla. `id:davidhdev-canvas-ui`
- **cesium** (library): you need a 3D globe or 3D geospatial scene in the browser. `id:cesiumgs-cesium`
- **cobe** (library): you want a tiny 5KB WebGL globe with markers for hero sections and lightweight community maps. `id:shuding-cobe`
- **css-doodle** (library): generating pattern art and loops with CSS. `id:css-doodle-css-doodle`
- **encom-globe** (library): you want a sci-fi hologram-style globe look to borrow from. `id:arscan-encom-globe`
- **engine** (library): you want an open-source WebGL and WebGPU 3D engine with an editor for interactive 3D web experiences. `id:playcanvas-engine`
- **EZ-Tree** (library): a browser 3D scene needs this effect. `id:dgreenheck-ez-tree`
- **fdtd** (library): you want a 3D wave simulation to visualise wave propagation and interference. `id:flaport-fdtd`
- **fft-ocean** (library): a browser 3D scene needs this effect. `id:jbouny-fft-ocean`
- **Fyrox** (framework): you want a Rust 3D and 2D engine that ships with a scene editor. `id:fyroxengine-fyrox`
- **GDevelop** (framework): you want a no-code game and interactive-experience builder with events instead of scripts. `id:4ian-gdevelop`
- **GL Transitions** (library): you need ready-made shader transitions between clips or scenes instead of writing your own GLSL. `id:github-gl-transitions-gl-transitions`
- **glsl-curl-noise** (library): smoke or dust should swirl. `id:cabbibo-glsl-curl-noise`
- **isobar** (library): you want to create and manipulate musical patterns for algorithmic composition. `id:ideoforms-isobar`
- **JoltPhysics.js** (library): you need stable large stacks, vehicles or ragdolls. `id:jrouwe-joltphysics-js`
- **Kinema** (framework): Use as a working reference for good movement feel, or as a starting point. `id:2600th-kinema`
- **L7** (library): you want large-scale WebGL geospatial layers with simple declarative config. `id:antvis-l7`
- **leva** (library): you want a React GUI panel to tune 3D and shader parameters live. `id:pmndrs-leva`
- **liquid-logo** (library): you want to turn a logo into a flowing liquid-metal effect on a landing page with Paper Shaders. `id:paper-design-liquid-logo`
- **liquidGL** (library): you want GPU-powered Liquid Glass for the web. `id:naughtyduk-liquidgl`
- **LuxCoreRender** (library): Use for realistic light in final stills; slow without a graphics card. `id:luxcorerender-luxcore`
- **ManimGX** (library): an agent must make mathematical or 3D explainer animations quickly. `id:academa-labs-manimgx`
- **mapbox-gl-js** (library): you want a polished globe-capable vector map; note the v2 and later licence needs a Mapbox token and terms, so MapLibre is the open alternative. `id:mapbox-mapbox-gl-js`
- **maplibre-gl-lidar** (library): you want LiDAR point clouds visualised inside MapLibre. `id:opengeos-maplibre-gl-lidar`
- **Matter.js** (library): a web animation, game or interactive piece needs believable 2D collisions and gravity. `id:liabru-matter-js`
- **meshline** (library): trails in an R3F app. `id:pmndrs-meshline`
- **meshoptimizer** (library): 3D models load or render too slowly and you want to compress and reorder meshes, for example with gltfpack. `id:zeux-meshoptimizer`
- **motion anything** (library): you want an open-source, chat-driven motion engine where you describe the feel and the AI ships the animation. `id:nexu-io-motion-anything`
- **N8AO** (library): a browser 3D scene needs this effect. `id:n8python-n8ao`
- **Phaser** (framework): Use for 2D games that must run in the browser or embed in web pages. `id:phaser`
- **pixijs** (library): you want the fastest 2D WebGL and WebGPU renderer for rich animated canvas UI and particle-heavy pages. `id:pixijs-pixijs`
- **Popmotion** (library): you need low-level spring and inertia animation. `id:popmotion-popmotion`
- **procedural-weather-threejs** (library): a scene needs weather quickly. `id:ck42bb-procedural-weather-threejs`
- **r3f-perf** (library): you need draw calls and GPU time on screen. `id:utsuboco-r3f-perf`
- **r3f-scroll-rig** (library): you want 3D meshes synced with DOM elements while scrolling. `id:14islands-r3f-scroll-rig`
- **Rapier** (library): you need a fast physics engine for Rust or WebAssembly projects in games, animation or robotics. `id:dimforge-rapier`
- **raytk** (library): you want a raymarching shader toolkit inside TouchDesigner for fractal and geometric forms. `id:t3kt-raytk`
- **react bits** (library): you want copy-in animated, interactive React and Next.js components for a standout landing page. `id:davidhdev-react-bits`
- **react-babylonjs** (library): you want declarative React components for Babylon.js scenes. `id:brianzinn-react-babylonjs`
- **react-force-graph** (library): you want 2D, 3D, VR or AR force-directed graphs as React components. `id:vasturiano-react-force-graph`
- **react-globe.gl** (library): your app is React and you want globe.gl as a component. `id:vasturiano-react-globe-gl`
- **react-spring** (library): you want spring-physics animation across React and react-three-fiber. `id:pmndrs-react-spring`
- **react-three-lightmap** (library): an R3F scene is static and needs baked soft light. `id:pmndrs-react-three-lightmap`
- **react-three-rapier** (library): a React Three Fiber scene needs rigid-body physics without wiring Rapier's WASM API by hand. `id:react-three-rapier`
- **realism-effects** (library): a browser 3D scene needs this effect. `id:0beqz-realism-effects`
- **recast-navigation-js** (library): many creatures must path around terrain and each other. `id:isaac-mason-recast-navigation-js`
- **regl** (library): you want functional, stateless WebGL for fast custom visuals such as fractals, particles and procedural patterns. `id:regl-project-regl`
- **retargeting-threejs** (library): one walk or riding animation must play on a different character. `id:upf-gti-retargeting-threejs`
- **screen-space-reflections** (library): reading an older WebGL SSR implementation; prefer three.js SSRNode for new work. `id:0beqz-screen-space-reflections`
- **shader-doodle** (library): you want a web component that renders a Shadertoy-style GLSL shader inside any HTML page. `id:mmmerl-shader-doodle`
- **shader-park-core** (library): you want to write real-time 2D and 3D shaders in plain JavaScript (SDF shapes, raymarching) without writing GLSL. `id:shader-park-shader-park-core`
- **ShaderKit** (library): your app is SwiftUI and you want composable Metal shaders and holographic UI effects. `id:jamesrochabrun-shaderkit`
- **sigma.js** (library): you need to draw very large community graphs (thousands of nodes) fast in 2D. `id:jacomyal-sigma-js`
- **space-3d** (library): a browser 3D scene needs this effect. `id:wwwtyro-space-3d`
- **SwiftUIShaders** (library): you want 41 drop-in SwiftUI Metal shader effects such as kaleidoscope, holographic foil and neon for iOS motion polish. `id:krispuckett-swiftuishaders`
- **three-csm** (library): a browser 3D scene needs this effect. `id:strandedkitty-three-csm`
- **three-csm** (library): an older WebGL project needs sharp sun shadows over a large area. `id:vhawk-three-csm`
- **THREE-CustomShaderMaterial** (library): a browser 3D scene needs this effect. `id:farazzshaikh-three-custom-shader-material`
- **three-edge-projection** (library): Use to compute clean 2D line views of a mesh in the browser. `id:gkjohnson-three-edge-projection`
- **three-gamepad-controls** (library): Use to add controller support to a three.js game. `id:luckasnix-three-gamepad-controls`
- **three-geospatial** (library): a browser 3D scene needs this effect. `id:takram-three-geospatial`
- **three-good-godrays** (library): a browser 3D scene needs this effect. `id:ameobea-three-good-godrays`
- **three-gpu-pathtracer** (library): Use for photo-like stills inside a web 3D scene. `id:gkjohnson-three-gpu-pathtracer`
- **three-mesh-bvh** (library): ground checks or collisions against detailed meshes are slow. `id:gkjohnson-three-mesh-bvh`
- **three-nebula** (library): you want data-driven particle effects. `id:creativelifeform-three-nebula`
- **three-pathfinding** (library): Use for simple pathfinding over a prepared navmesh. `id:donmccurdy-three-pathfinding`
- **three-player-controller** (library): a plain three.js game needs a player with camera, vehicles and feet that plant on slopes. `id:hh-hang-three-player-controller`
- **threejs-water** (library): a browser 3D scene needs this effect. `id:martinrenou-threejs-water`
- **threejs-weather** (library): checking for a small ready-made weather package; inspect before use. `id:threejs-weather-npm`
- **threejs-worldgen** (library): you want terrain plus grass presets in one package; new and unproven. `id:ahzs645-threejs-worldgen`
- **trimesh** (library): scripting mesh cleanup and conversion in Python. `id:mikedh-trimesh`
- **troika** (library): you want crisp 3D text (troika-three-text) for note labels in a spatial scene. `id:protectwise-troika`
- **twgl.js** (library): you want a tiny helper layer over raw WebGL for shader experiments without a full engine. `id:greggman-twgl-js`
- **Unlumen UI** (component-library): you need shadcn-compatible React components with canvas or WebGL effects. `id:unlumen-ui`
- **Vanta** (library): a landing page or site needs an animated interactive background quickly; test mobile performance and note the maintenance status before committing. `id:vanta`
- **VFX-JS** (library): adding shader effects to web elements. `id:fand-vfx-js`
- **vue-cesium** (library): your app is Vue and you want CesiumJS components. `id:zouyaoji-vue-cesium`
- **WebGL Fluid Simulation** (library): a browser 3D scene needs this effect. `id:paveldogreat-webgl-fluid-simulation`
- **WebWorldWind** (library): you want an open NASA SDK for a 3D globe with terrain and imagery layers. `id:nasaworldwind-webworldwind`
- **xeokit SDK** (sdk): building a browser BIM viewer that must open large IFC or point-cloud files fast without a game engine. `id:xeokit-sdk`

### Apps, platforms, APIs and websites (87) - full detail: [web-3d-and-creative-coding/apps-platforms-apis-and-websites.md](web-3d-and-creative-coding/apps-platforms-apis-and-websites.md)

- **Blender-OSM** (app): a project needs the real urban context around a site as a 3D massing environment in minutes rather than modeled by hand. `id:blender-osm`
- **Bonsai BIM** (app): you must author or edit real IFC BIM models without a Revit license, especially when the rest of the pipeline already lives in Blender. `id:bonsai-bim`
- **Drapewright** (website): you need a free way to see how a pattern drapes in 3D before cutting. `id:drapewright`
- **hydra** (utility): you want browser live-coding video-synth visuals (feedback, kaleidoscope, oscillators) for generative backgrounds and motion studies. `id:hydra-synth-hydra`
- **TestFit** (platform): Use for rapid feasibility studies answering how many units or how much area fits a parcel before any concept design begins. `id:testfit`
- **ac9_cloth_retopo** (utility): CLO garments exported as meshes need clean topology for rendering or games. `id:openfashion-labs-ac9-cloth-retopo`
- **Agents Office** (app): you want a spatial visual dashboard for a fleet of headless coding agents - watching agents work in a 3D office instead of reading terminal logs. `id:ajsahni-agents-office`
- **Animouse** (app): walk, run and strafe clips must blend by speed and direction in plain three.js. `id:jango-git-animouse`
- **ArtCraft-X** (app): following ArtCraft's next-generation app; there are no releases yet. `id:storytold-artcraftx`
- **Beforewear** (platform): you want AI-generated garments whose prints stay locked to the cloth across seams and folds. `id:beforewear-platform`
- **BlendArMocap** (utility): you want webcam motion tracking driving a Rigify rig in Blender. `id:cgtinker-blendarmocap`
- **Blender** (app): a project needs full-featured free 3D authoring, rendering or animation, or as the host application for the many Blender MCP and plugin entries. `id:blender`
- **Blender Lab MCP Server** (website): Claude should drive Blender for cloth, UV and mockup work. `id:blender-lab-mcp-server`
- **Blender Seams to Sewing Pattern** (utility): you want to flatten a 3D garment model into printable pattern pieces in Blender. `id:artyredd-blender-seams-to-sewing-pattern`
- **blender-animation-retargeting** (utility): you want to transfer animations and poses between rigs in Blender. `id:mwni-blender-animation-retargeting`
- **BlenderGIS** (utility): you want to bring real-world maps, terrain and OSM data into Blender. `id:domlysz-blendergis`
- **BlenderTools** (utility): you want Blender add-ons for a smoother Unreal Engine asset pipeline. `id:epicgames-blendertools`
- **BlenderUSDZ** (utility): you need a USDZ export from Blender for iOS AR Quick Look. `id:robmcrosby-blenderusdz`
- **Blenvy** (utility): you want a Blender-to-Bevy level and component workflow. `id:kaosat-dev-blenvy`
- **Bruno Simon portfolio** (website): collecting references for drivable, game-like 3D portfolio worlds or studying a production-grade Three.js/WebGPU codebase. `id:bruno-simon-site`
- **Buildify** (app): you need many believable buildings from modules. `id:buildify`
- **cables** (platform): you want to prototype audio-reactive visuals by patching nodes before writing code. `id:cables-gl`
- **CAD_Sketcher** (utility): you need constraint-based CAD-style sketching inside Blender. `id:hlorus-cad-sketcher`
- **Cascadeur** (app): one missing move must be made or cleaned by hand; check that the plan allows export and commercial use. `id:cascadeur`
- **cc_blender_tools** (utility): you want to import Character Creator characters into Blender with auto-setup. `id:soupday-cc-blender-tools`
- **charbaby** (app): new realistic characters should be generated on your own machine; check the hardware it needs. `id:directed-games-charbaby`
- **CharMorph** (app): you want an alternative to MPFB inside Blender. `id:upliner-charmorph`
- **Cinevva Auto Rigger** (website): a static character or four-legged model needs a quick rig and preset clips in the browser, without installing Blender. `id:cinevva-auto-rigger`
- **CloudRig** (utility): a production character or unusual creature needs a more configurable control rig than a one-click auto-rigger gives. `id:cloudrig`
- **ComfyUI-3D-Pack** (utility): you want ComfyUI nodes to process 3D meshes and generate 3D assets. `id:mrforexample-comfyui-3d-pack`
- **DeepBump** (app): you have only a colour photo and need surface relief. `id:hugotini-deepbump`
- **DevAssistant** (platform): an agent-driven pipeline needs hosted video/image/3D generation through one MCP connection - e.g. turning Blender camera moves plus room stills into p `id:devassistant`
- **Dream Textures** (app): you want quick concept textures in Blender. `id:carson-katri-dream-textures`
- **editor** (app): you want a browser-based visual editor for WebGL, WebGPU and WebXR scenes. `id:playcanvas-editor`
- **Editor** (app): you want a community visual editor for building Babylon.js scenes. `id:babylonjs-editor`
- **Effekseer** (app): you want to author explosions, magic and other particle effects in an editor and play them in your game. `id:effekseer-effekseer`
- **Foot locking and two-bone IK reference** (app): planted feet slide or legs pop between clips and you want readable code to adapt. `id:mulualem-tekle-ik-test`
- **Gaffer On Games networking** (website): Read when choosing between lockstep, snapshots and state sync. `id:gaffer-on-games-networking`
- **Gait Motion** (utility): you need a small, offline, editable walk or jog cycle to study or retarget, without motion-capture data or accounts. `id:na-bey-gait-motion`
- **Garment Tool for Blender documentation** (website): you want a Blender-based way to build and simulate garments from pattern curves. `id:garment-tool-blender-docs`
- **geometry-script** (utility): you want to script Blender Geometry Nodes in Python to generate procedural geometry and patterns. `id:carson-katri-geometry-script`
- **glslViewer** (utility): you want a console GLSL sandbox to live-edit 2D and 3D shaders quickly. `id:patriciogonzalezvivo-glslviewer`
- **Hypar** (platform): Use for programmatic building layout experiments where rules are expressed as code rather than drawn by hand. `id:hypar`
- **hyperfy** (platform): you want to host editable 3D virtual worlds on the web. `id:hyperfy-xyz-hyperfy`
- **I-Simpa** (app): you want open-source 3D sound propagation modelling software. `id:universite-gustave-eiffel-i-simpa`
- **Lando Norris official site (OFF+BRAND)** (website): collecting references for high-end interactive site design, especially cursor-driven 3D reveals. `id:lando-norris-site`
- **LilySurfaceScraper** (app): you collect materials by pasting links. `id:eliemichel-lilysurfacescraper`
- **LuxCoreRender** (app): unbiased photorealistic still renders are needed without license costs and render time is acceptable. `id:luxcorerender`
- **Maket** (platform): Use for early-stage residential plan exploration when requirements can be stated as text and many variants are wanted fast. `id:maket-ai`
- **ManimGX documentation** (website): an agent needs ManimGX's install steps and API before writing a scene. `id:manimgx-docs`
- **Marvelous Designer: best 3D clothing design software** (website): you want a neutral-ish map of the 3D garment software landscape. `id:marvelous-designer-best-3d-clothing-design-software`
- **MaterialCraft** (app): you want a free node-based material authoring tool for games or 3D scenes. `id:storytold-materialcraft`
- **Mohammed Alkebsi portfolio (MKebsi)** (website): collecting references for scroll-driven particle and point-cloud effects on personal sites. `id:mkebsi-site`
- **NeonPlan 3D** (app): a finished house plan should double as its smart home dashboard. `id:mastershort-neonplan3d`
- **OpenGeoWorld** (app): you need a quick interactive 3D model of a real-world place for visualization, demos or geographic storytelling. `id:opengeoworld`
- **Poly Haven Assets add-on** (app): you assemble scenes in Blender from Poly Haven assets. `id:poly-haven-polyhavenassets`
- **Rapier kinematic character controller example** (app): movement should be fully code-driven for tight feel while Rapier still handles collisions, slopes and steps. `id:doppl3r-kinematic-character-controller-example`
- **rigcheck** (app): many clips or characters were retargeted and broken ones must be caught before players see them. `id:gourav2609-rigcheck`
- **Rigi-All** (utility): an imported or game-asset skeleton needs to become an animator-friendly Rigify rig quickly. `id:rigi-all`
- **Seiche** (app): you want to model how sound moves through a 3D space such as a hall or temple and compare the result with measured recordings. `id:seicheacoustics-seiche`
- **Shadertoy** (platform): Use for learning shader techniques, prototyping visual effects and finding proven approaches to rendering problems. `id:shadertoy`
- **Shopify: 3D ecommerce guide** (website): deciding whether and how to add 3D and AR to a store. `id:shopify-3d-ecommerce-guide`
- **Shopify: creating 3D models for merchants** (website): exporting a Blender garment to a Shopify-ready GLB. `id:shopify-creating-3d-models-for-merchants`
- **SolidCraft** (app): you want free parametric 3D CAD that an AI agent can also drive through MCP. `id:tangency-labs-solidcraft`
- **solvespace** (app): you want a small parametric CAD with constraint solving. `id:solvespace-solvespace`
- **Spector.js** (app): finding why a frame is expensive or a pass is wrong. `id:babylonjs-spector-js`
- **Spectro** (app): you want a fast scrolling spectrogram as a reference or starting point. `id:spectro`
- **springbones** (utility): you want bouncy secondary motion on hair, tails and cloth bones in Blender. `id:artellblender-springbones`
- **StableGen** (app): a bare mesh or whole scene needs AI textures. `id:sakalond-stablegen`
- **Sverchok** (utility): shapes such as domes, lattices or sacred geometry should be driven by rules. `id:nortikin-sverchok`
- **TerraForge3D** (app): you want a procedural terrain generator and texturing tool exporting heightmaps and meshes. `id:jaysmito101-terraforge3d`
- **TexTools** (app): you bake normals, AO and IDs from high to low poly. `id:franmarz-textools-blender`
- **TextureCraft** (app): you need a free alternative to Substance Painter for texturing models. `id:storytold-texturecraft`
- **The Plant Library** (website): you dress environments in Blender before export. `id:the-plant-library`
- **Third-person controller in a Gaussian splat scene** (app): a character must walk inside a splat capture of a real place. `id:icurtis1-third-person-controller-splat`
- **three-blendtree** (app): only speed-based blending is needed and a full state machine is too much. `id:jmschrack-three-blendtree`
- **three.js animation examples** (app): you need the reference way to blend, layer or retarget clips before adding a library. `id:threejs-official-animation-examples`
- **TrenchBroom** (app): you want a cross-platform 3D brush level editor for Quake-style maps. `id:trenchbroom-trenchbroom`
- **Trevor Noah official site (OFF+BRAND)** (website): collecting references for collage-style interactive art direction rather than conventional grid layouts. `id:trevor-noah-site`
- **tsl-Uniform-UI-Vite-Plugin** (utility): you want automatic Tweakpane controls for your three.js shader uniforms while tuning visuals. `id:bhushan6-tsl-uniform-ui-vite-plugin`
- **TURNA: 3D clothing in Blender** (website): making drape previews for free in Blender. `id:turna-3d-clothing-in-blender`
- **ucupaint** (app): hand-painting PBR layers for game assets. `id:ucupumar-ucupaint`
- **UniV** (app): UVs waste texture space. `id:oxicid-univ`
- **VirtualThreads** (platform): you need garment mockups or short product videos with your exact print file wrapped on moving 3D clothing - especially proofing all-over prints and co `id:virtualthreads`
- **VRM-Addon-for-Blender** (utility): you want to import, export and edit VRM avatars in Blender. `id:saturday06-vrm-addon-for-blender`
- **xeokit BIM viewer** (app): people must view a model in the browser. `id:xeokit-xeokit-bim-viewer`
- **Z-Tonnetz** (website): you want a reference for a torus view of harmony with chord detection and decay settings. `id:z-tonnetz`

### Models, research and datasets (28) - full detail: [web-3d-and-creative-coding/models-research-and-datasets.md](web-3d-and-creative-coding/models-research-and-datasets.md)

- **3D prompt collection** (research): looking for prompt wording that produced 3D scenes. `id:petergpt-3d-prompt-collection`
- **bark** (model): generating speech, music-like audio and effects with a transformer model. `id:suno-ai-bark`
- **Blender-to-three.js realism mapping** (research): translating a Blender look into a Three.js pipeline. `id:askalice-threejs-photoreal-issue`
- **Codrops: Building efficient Three.js scenes** (research): a good-looking scene runs slowly. `id:codrops-efficient-threejs-scenes`
- **deepsvg** (model): you want a learned model for generating or interpolating SVG icons. `id:alexandre01-deepsvg`
- **DeepVIV** (research): you want deep-learning research code for vortex-induced vibrations in fluid mechanics. `id:deepviv`
- **FabricDiffusion** (model): you want to extract a print or fabric from a photo and apply it to a 3D garment. `id:humansensinglab-fabric-diffusion`
- **FlashWorld** (research): you want fast high-quality 3D scene generation from text or images. `id:imlixinyang-flashworld`
- **GarmageNet** (model): studying generative models that output complete sewing pattern sets. `id:style3d-garmagenet-impl`
- **Garment-Pattern-Generator** (dataset): you need garment sewing-pattern data and code for apparel research. `id:maria-korosteleva-garment-pattern-generator`
- **GarmentDiffusion** (model): you want a diffusion approach to producing sewing patterns. `id:shenfu-research-garmentdiffusion`
- **ll3m** (research): you want to see how an LLM writes Blender Python to build 3D assets. `id:threedle-ll3m`
- **MIDI-3D** (model): you want a 3D scene with several objects generated from a single image. `id:vast-ai-research-midi-3d`
- **sage** (research): you want agentic 3D scene generation for simulation environments. `id:nvlabs-sage`
- **SceneGen** (research): you want to study single-image 3D scene generation. `id:mengmouxu-scenegen`
- **sketch-rnn** (model): you want a classic model that draws strokes as vector paths. `id:hardmaru-sketch-rnn`
- **Three.js AI prompt takeaways** (research): writing a prompt for a technical game feature. `id:ryanfitzpatrickio-ai-prompts-takeaways`
- **three.js forum: making Three.js look good** (research): an R3F scene looks like old CGI. `id:discourse-threejs-mini-tutorial-look-good`
- **three.js forum: photorealism, light and shadows** (research): planning lighting for a static or semi-static scene. `id:discourse-threejs-photorealism-shadows`
- **three.js forum: why does three.js look so bad** (research): a model looks right in Blender but wrong in Three.js. `id:discourse-threejs-render-comparison`
- **Three.js Journey: Realistic render lesson** (research): a person wants a guided walkthrough. `id:threejs-journey-realistic-render`
- **three.js looks different from Blender** (research): an exported scene looks wrong in the browser. `id:paprika3d-blender-match`
- **three.js manual: Color management** (research): colours look washed out or too dark. `id:threejs-manual-color-management`
- **threejsresources AI skills directory** (research): looking for newer Three.js agent skills. `id:threejsresources-ai-skills`
- **Vibe code a 3D browser game with Claude and Three.js** (research): writing prompts and rules for a coding agent. `id:threejsresources-vibe-code-guide`
- **vto-garment-collisions** (model): you want garments to fit bodies without mesh intersections. `id:isantesteban-vto-garment-collisions`
- **Wael Yasmina: ultra-realistic scenes in Three.js** (research): setting up image-based lighting for the first time. `id:waelyasmina-ultra-realistic-threejs`
- **web.dev: Slow Roads case study** (research): planning a large outdoor browser world. `id:webdev-slow-roads-case-study`

### Learning, examples and other (70) - full detail: [web-3d-and-creative-coding/learning-examples-and-other.md](web-3d-and-creative-coding/learning-examples-and-other.md)

- **Architectural Design Pipeline** (repository): Generating consistent architectural concept deliverables and drawings from one parametric building definition. `id:architectural-design-pipeline`
- **FloorplanToBlender3d** (repository): Use at the intake stage when a client supplies plan images or PDFs and you need a first-pass 3D shell generated automatically instead of traced by han `id:floorplan-to-blender3d`
- **aeris** (example): you want a reference for a polished real-time 3D map experience in the browser. `id:kewonit-aeris`
- **AI Atelier Playbook** (digital-product): implementing the surveyor/jury/detailing/QC agent decomposition for architectural drawing production; the evidence briefing grades its claims. `id:ai-atelier-playbook`
- **aqua-threejs-open** (example): studying interactive water. `id:cybrdelic-aqua-threejs-open`
- **ClaudeAnimationBase** (example): you want a starter for Claude-made animations. `id:johnheibel-claudeanimationbase`
- **cup-demo** (example): studying a 3D product configurator where users place artwork on a product in real time. `id:iosorin-cup-demo`
- **f1-racer** (example): a simple racing base to make realistic step by step. `id:jatt47508-f1-racer`
- **false-earth** (example): studying a WebGPU outdoor scene in R3F. `id:momentchan-false-earth`
- **FluffyGrass** (example): you want good grass that runs on weak hardware. `id:thebenezer-fluffygrass`
- **folio-2025** (example): studying art direction and performance of a polished web world. `id:brunosimon-folio-2025`
- **GetLayers 3D Scenes** (gallery): you want cinematic 3D scene designs and the prompts behind them as inspiration or a starting point. `id:getlayers-3d-scenes`
- **Hunyuan3D 1** (repository): you want an open framework for text-to-3D and image-to-3D generation from Tencent Hunyuan. `id:tencent-hunyuan-hunyuan3d-1`
- **Hyperbolic-Honeycombs** (example): you want to study hyperbolic honeycombs and sphere packings for advanced sacred-geometry forms. `id:neozhaoliang-hyperbolic-honeycombs`
- **image to 3dlab** (repository): you want to turn a prompt or picture into a textured, rigged, animated game character locally on Apple Silicon or NVIDIA. `id:bingeljell-image-to-3dlab`
- **img2threejs** (repository): you want an agent to rebuild an object from a reference image as a procedural, animation-ready Three.js model. `id:img2threejs-img2threejs`
- **Infinigen** (repository): a project needs generated natural surroundings, synthetic training scenes or endless environment variation rather than hand-placed assets. `id:infinigen`
- **islamic-geometry** (example): you want generative computational design code for Islamic geometric patterns. `id:thebeachlab-islamic-geometry`
- **matrix** (example): you want a polished web implementation of the Matrix code-rain effect as a reference for shader and canvas text effects. `id:rezmason-matrix`
- **mini-macau** (example): you want an example 3D city transit visualisation with MapLibre and deck.gl. `id:asdfghj1237890-mini-macau`
- **modly** (repository): you want a desktop app that makes 3D models from images or prompts entirely on your own GPU. `id:lightningpixel-modly`
- **ocean** (example): you want a simple ocean shader to read; unmaintained. `id:jbouny-ocean`
- **open-water** (example): forking a boat game. `id:bob6664569-open-water`
- **Parapet** (example): Use to study the movement feel and code of a small browser parkour game. `id:starknightt-parapet`
- **Parkour Template** (example): Use as a starting point or reference for third-person parkour in three.js. `id:virtuanista-parkour-template`
- **Patch Motion Lab** (example): you want ready motion clips as GLB files for a Three.js scene, or to see how video-derived motion transfers onto a rig before building your own. `id:patch-blendi-motion-lab`
- **physics_rapier_character_controller** (example): you need working source for a Rapier character controller. `id:threejs-example-physics-rapier-character-controller`
- **physics_rapier_vehicle_controller** (example): you need working source for a Rapier vehicle controller. `id:threejs-example-physics-rapier-vehicle-controller`
- **R3F game template** (repository): starting a React Three Fiber adventure game. `id:jclyons52-game-template`
- **Scenario for Blender** (repository): you want AI generation lanes inside Blender itself, including blockout-to-scene workflows drivable by agents through MCP. `id:scenario-for-blender`
- **Sheer kit** (repository): you need a quick branded logo-reveal loop and want a single-prompt agent-driven Blender recipe to adapt. `id:sheer-kit`
- **sketches** (example): looking for a working pattern for a mechanic or effect. `id:isaac-mason-sketches`
- **Spark (fork)** (repository): you want Gaussian splats inside a three.js scene; for current releases prefer the upstream repository. `id:storytold-spark`
- **Studio in a Folder — elasthic** (digital-product): Explore a reusable Claude + Blender/Python workflow for creating and rendering 3D motion films. Check the creator's current terms, purchase access, fi `id:elasthic-studio-in-a-folder`
- **terra** (example): reading how blade grass follows a heightmap. `id:spacejack-terra`
- **The Wanted Engine** (digital-product): you want a ready-made production kit for 3D explainer reels and accept creator-reported results as marketing claims. `id:wanted-engine`
- **three-game-starter** (repository): starting a new plain Three.js game. `id:luckasnix-three-game-starter`
- **three-rc** (example): studying how radiance cascades work in a three.js scene. `id:codyjasonbennett-three-rc`
- **Three.js ocean simulator + skills** (repository): a game needs a realistic sea with no asset downloads. `id:jesusgalindez-threejs-ocean-simulator-skills`
- **threejs-audio-reactive-visual** (example): you want a clean example of wiring audio analysis to three.js geometry and shaders. `id:threejs-audio-reactive-visual`
- **threejs-water** (example): a pool or small water body needs to look clear and responsive. `id:jeantimex-threejs-water`
- **toyxyz RGB MoCap** (repository): walkthroughs or presentations need human motion/avatars captured without mocap hardware. `id:toyxyz-rgbmocap`
- **wasm-boids** (example): Use as a reference for bird flocks or fish schools. `id:tokachi269-wasm-boids`
- **Wavefield** (example): you want a shader-based starting point for cymatics-style visuals driven by live sound. `id:wavefield`
- **waves** (example): you want a compact WebGL FFT ocean example. `id:dli-waves`
- **webgl-water** (example): learning how heightfield water and caustics are done. `id:evanw-webgl-water`
- **webgpu_animation_retargeting** (example): you need working source for animation retargeting. `id:threejs-example-webgpu-animation-retargeting`
- **webgpu_baking_lightprobes** (example): you need working source for baking light probes. `id:threejs-example-webgpu-baking-lightprobes`
- **webgpu_compute_cloth** (example): you need working source for GPU cloth. `id:threejs-example-webgpu-compute-cloth`
- **webgpu_compute_particles_rain** (example): you need working source for GPU rain. `id:threejs-example-webgpu-compute-particles-rain`
- **webgpu_compute_particles_snow** (example): you need working source for GPU snow. `id:threejs-example-webgpu-compute-particles-snow`
- **webgpu_lightprobes** (example): you need working source for a light probe grid for bounced light. `id:threejs-example-webgpu-lightprobes`
- **webgpu_loader_texture_ktx2** (example): you need working source for KTX2 compressed textures. `id:threejs-example-webgpu-loader-texture-ktx2`
- **webgpu_lod_transition** (example): you need working source for smooth LOD cross-fade. `id:threejs-example-webgpu-lod-transition`
- **webgpu_materials_sss** (example): you need working source for subsurface scattering material. `id:threejs-example-webgpu-materials-sss`
- **webgpu_mesh_batch** (example): you need working source for BatchedMesh. `id:threejs-example-webgpu-mesh-batch`
- **webgpu_ocean** (example): you need working source for an ocean plane with sky reflection. `id:threejs-example-webgpu-ocean`
- **webgpu_parallax_occlusion_mapping** (example): you need working source for parallax occlusion mapping. `id:threejs-example-webgpu-parallax-occlusion-mapping`
- **webgpu_postprocessing_ao** (example): you need working source for ground-truth ambient occlusion. `id:threejs-example-webgpu-postprocessing-ao`
- **webgpu_postprocessing_ssgi** (example): you need working source for screen-space global illumination. `id:threejs-example-webgpu-postprocessing-ssgi`
- **webgpu_postprocessing_ssr_stochastic** (example): you need working source for stochastic screen-space reflections. `id:threejs-example-webgpu-postprocessing-ssr-stochastic`
- **webgpu_postprocessing_traa** (example): you need working source for temporal anti-aliasing. `id:threejs-example-webgpu-postprocessing-traa`
- **webgpu_shadow_contact** (example): you need working source for soft contact shadows. `id:threejs-example-webgpu-shadow-contact`
- **webgpu_shadowmap_csm** (example): you need working source for cascaded sun shadows. `id:threejs-example-webgpu-shadowmap-csm`
- **webgpu_sky** (example): you need working source for a physical sky. `id:threejs-example-webgpu-sky`
- **webgpu_upscaling_taau** (example): you need working source for temporal upscaling. `id:threejs-example-webgpu-upscaling-taau`
- **webgpu_volume_cloud** (example): you need working source for a raymarched 3D cloud. `id:threejs-example-webgpu-volume-cloud`
- **webgpu_volume_lighting** (example): you need working source for volumetric light shafts. `id:threejs-example-webgpu-volume-lighting`
- **WebGPU-Ocean** (example): you need splashy 3D liquid as a showpiece. `id:matsuoka-601-webgpu-ocean`
- **woscope** (example): you want to draw harmonic ratios as Lissajous figures, where pure intervals make stable shapes. `id:woscope`

