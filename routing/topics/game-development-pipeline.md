# Topic: Game development pipeline: prototype to shipped game

The full rail system for game development: fast prototyping and fantasy consoles, engine choice (Godot/Bevy/Unity/Unreal/raylib/Phaser), art and CC0 assets, world and level building, gameplay physics/AI/narrative systems, audio, multiplayer netcode, polish/juice/shaders, and distribution. Read workflows/game-development-pipeline.md first - it is the stage-by-stage verdict map.

- Entries: 373 across 18 categories
- Categories to also check: [`Game Development & Engines`](../categories/game-development-and-engines.md), [`Game & World Building`](../categories/game-and-world-building.md), [`3D & Immersive`](../categories/3d-and-immersive.md)
- Router: [ROUTER.md](../ROUTER.md)

## Start here (editor's picks for this topic)

- **godot** (framework, MIT) Godot Engine – Multi-platform 2D and 3D game engine _Use when:_ you want a free open-source 2D and 3D engine with a scene editor and animation tools to build worlds, games and gamified interfaces. <https://github.com/godotengine/godot> `id:godotengine-godot`
- **raylib** (library) Simple, immediate-mode C game programming library with bindings in dozens of languages; minimal abstraction over windowing, input, rendering and audio. _Use when:_ you want full control with minimal abstraction — from prototypes to shipped small-to-mid games — or want to learn how games actually work. <https://github.com/raysan5/raylib> `id:raylib`
- **Kenney Assets** (collection) Tens of thousands of CC0 game assets — sprites, 3D models, audio, UI kits, fonts — public domain, no attribution needed. _Use when:_ Use for prototypes, jams and even shipped games needing legally clean placeholder or final art fast. <https://kenney.nl> `id:kenney-assets`
- **Mixamo** (platform) Adobe's free auto-rigging and motion-capture animation library: upload a humanoid mesh, get it rigged with thousands of animations. _Use when:_ characters need rigging and quality animations fast and free — pairs with any engine. <https://www.mixamo.com> `id:mixamo`
- **TIC-80** (app) Fantasy console with deliberate constraints and built-in sprite/map/sound/code editors — a complete tiny game-making computer. _Use when:_ Use for ultra-fast prototyping, game jams and teaching; constraints force scope discipline. <https://github.com/nesbox/TIC-80> `id:tic-80`
- **Colyseus** (framework) Authoritative multiplayer game server framework for Node.js: state synchronization, rooms, matchmaking, official client SDKs for major engines and the web. _Use when:_ Use for multiplayer web and indie games where you own the authoritative server instead of renting lock-in SaaS. <https://github.com/colyseus/colyseus> `id:colyseus`
- **Jolt Physics** (library, MIT) Multi-core friendly rigid body physics and collision detection library for games and VR. Used by Horizon Forbidden West and Death Stranding 2. _Use when:_ you need a production-proven C++ physics engine for a custom game engine or VR title. <https://github.com/jrouwe/JoltPhysics> `id:jrouwe-joltphysics`
- **ldtk** (app, MIT) Modern, lightweight and efficient 2D level editor _Use when:_ you want a modern 2D level editor with auto-tiling rules and clean JSON export. <https://github.com/deepnight/ldtk> `id:deepnight-ldtk`
- **itch.io** (platform) Open indie game marketplace and publishing platform with minimal friction, plus a large indie asset marketplace. _Use when:_ Use for friction-free publishing of prototypes and indie games, and for sourcing affordable niche assets. <https://itch.io> `id:itch-io`
- **Dear ImGui** (library) The de-facto standard immediate-mode debug UI for game and tools development: fast, dependency-free, renderer-agnostic. _Use when:_ Use for debug interfaces, level/entity tools, profilers and engine editors during development. <https://github.com/ocornut/imgui> `id:dear-imgui`
- **godot-mcp** (agent-tool) MCP server that lets Claude and other assistants launch the Godot editor, run projects, capture debug output and manage scenes. _Use when:_ you want an agent to drive Godot directly while building a game. <https://github.com/Coding-Solo/godot-mcp> `id:coding-solo-godot-mcp`

Step-by-step guide: [`workflows/game-development-pipeline.md`](../../workflows/game-development-pipeline.md)

**Cautions:** Engine choice is nearly irreversible - prototype in the candidate engine before committing. Multiplayer architecture (authoritative vs relay) must be decided early. MCP bridges into engines execute with editor privileges. Asset licenses: CC0 safe, CC-BY attribution, asset-store licenses restrict redistribution.

## How to use this file (do not skip)

1. Write down the task as 2-6 needs (for example: caption, animate, render, add sound).
2. Read EVERY group heading below and the full list under each group that could touch a need. Do not stop at the first match; popular tools are not always the best fit.
3. Shortlist 1-3 candidates per need. Prefer entries marked featured in the shortlist, then compare licence, kind, maintenance and fit.
4. Answer with a TOOL PLAN table: need | chosen tool (url) | why it fits | how to use it in this workflow | fallback.
5. Add a line `Considered and rejected:` naming relevant tools you did not pick and why. This proves you read the list.
6. If a need is not covered here, say so and check the related files linked at the top before searching elsewhere.
7. Links are not installed tools. Check licence, security and cost upstream and ask the user before installing, paying or running third-party code.

## Everything tagged for this topic

Large list (373 entries): every entry is listed below in brief. Open the group file for full descriptions of any candidate.

### Agent skills and collections (54) - full detail: [game-development-pipeline/agent-skills-and-collections.md](game-development-pipeline/agent-skills-and-collections.md)

- **3D Warehouse** (collection): populating interiors with actual branded real-world products and furniture rather than generic placeholders. `id:sketchup-3d-warehouse`
- **Awesome GameDev Agent Skills** (agent-skill): Equip a coding agent with game-engine-specific implementation, debugging and development guidance. `id:gamedev-skills-awesome-gamedev-agent-skills`
- **Blender Skills (EL4CTEO)** (agent-skill): you want an agent to follow real Blender production workflows from modeling to export. `id:el4cteo-blender-skills`
- **blender-skills (arjun988)** (agent-skill): an agent should drive Blender for 3D and motion work. `id:arjun988-blender-skills`
- **cloudai-x/threejs-skills** (agent-skill): an agent needs to generate or debug Three.js scenes and animations without trial-and-error on the API. `id:cloudai-x-threejs-skills`
- **dream-loop** (agent-skill): an agent should iterate on 3D visuals with self-critique. `id:achimala-dream-loop`
- **Kenney Assets** (collection): Use for prototypes, jams and even shipped games needing legally clean placeholder or final art fast. `id:kenney-assets`
- **shader-skills** (agent-skill): you want agent skills with 197 procedural GLSL functions across 21 modules and interactive Shadertoy-style examples to generate shaders. `id:gokayfem-shader-skills`
- **Three.js Claude Skill Package** (agent-skill): Claude should write correct Three.js scenes and animation. `id:impertio-studio-threejs-claude-skill-package`
- **anidoodle** (agent-skill): an agent should draw illustrations and looping animations in code. `id:alexgreensh-anidoodle`
- **Anime Pilot** (agent-skill): Use to build an original stylised character in code, or to borrow its pace settings and compare-with-a-drawing loop. `id:andrewtdiz-anime-pilot`
- **Awesome Code Animation** (collection): Use to find a project that already produces a look you want. `id:syydaniel-awesome-code-animation`
- **awesome-3D-gaussian-splatting** (collection): you want a curated list of 3D Gaussian Splatting papers and tools. `id:mrnerf-awesome-3d-gaussian-splatting`
- **Awesome-3D-Scene-Generation** (collection): you want a curated list of 3D scene generation research. `id:hzxie-awesome-3d-scene-generation`
- **awesome-godot** (collection): you want a curated map of Godot plugins, scripts and add-ons. `id:calinou-awesome-godot`
- **C++ 3D Styles** (agent-skill): you want a 3D film rendered from code without a 3D program. `id:petergpt-cpp-3d-styles`
- **Cinecode** (agent-skill): Use for short explainers or story films built in code; the guide is in Turkish. `id:sarpstar-cinecode`
- **Claude Animated Shorts** (agent-skill): you want an agent to produce a stylised animated short end to end on your own PC. `id:mromidev-claude-animated-shorts`
- **Claude animation skills** (collection): Use for quick code-made reels; do not imitate brands or their characters. `id:artemnovitckii-claude-animation-skills`
- **Claude Design Skillstack** (collection): you want a broad pre-built set of 3D and animation skills installed into an agent in one go. `id:freshtechbro-claudedesignskills`
- **Claude Game Skills** (agent-skill): an agent must pick a netcode model before building a co-op or versus web game. `id:xyloforge-claude-game-skills`
- **Colyseus agent skill** (agent-skill): an agent is writing a Colyseus game, so it does not use outdated APIs. `id:colyseus-agent-skill`
- **Conceptual Smooth Rigging** (agent-skill): a Blender character pinches, loses volume or slides its feet, or an agent must build an editable 3D performance from a brief or reference. `id:gokayfem-conceptual-smooth-rigging`
- **Craft Launcher Assets** (collection): you want previews of the Craft apps at their current state. `id:storytold-craft-launcher-assets`
- **Fluent UI Emoji** (collection): a design needs a consistent emoji or icon asset set in several styles. `id:microsoft-fluentui-emoji`
- **Game Creator add-multiplayer** (collection): a single-player browser game made with this kit needs rooms. `id:playableintelligence-game-creator`
- **Game Networking Resources** (collection): a specific netcode problem needs deeper reading. `id:game-networking-resources`
- **GD-Agentic-Skills** (agent-skill): choosing a GI or shadow method in Godot. `id:thedivergentai-gd-agentic-skills`
- **github-media** (collection): you want the intro videos and screenshots used in ArtCraft READMEs. `id:storytold-github-media`
- **glTF-Sample-Assets** (collection): checking that materials render correctly. `id:khronosgroup-gltf-sample-assets`
- **godogen** (agent-skill): you want agent skills that build complete Godot games and 3D projects from a prompt. `id:htdt-godogen`
- **godot-skill-quality** (agent-skill): a Godot 3D scene looks flat; its ideas also transfer to Three.js. `id:laurentvv-godot-skill-quality`
- **Godot4-OpenAnimationLibraries** (collection): you want ready animation libraries to retarget to Godot 4 skeletons. `id:catprisbrey-godot4-openanimationlibraries`
- **GodotPrompter** (agent-skill): configuring Godot's environment. `id:jame581-godotprompter`
- **Letadev parkour skill and kit** (agent-skill): a three.js character needs vaulting, climbing, sliding and rolling with obstacle detection. `id:leta-gamedev`
- **Lottie generator (Diffusion Studio)** (agent-skill): an agent should produce Lottie animations for web or apps. `id:diffusionstudio-lottie`
- **mesh-avatar-studio** (agent-skill): you want a coding agent to turn one illustration into an animated 2D mesh avatar. `id:shinshin86-mesh-avatar-studio`
- **motion-capture-data** (collection): you want raw mocap session data to experiment with. `id:storytold-motion-capture-data`
- **Motion-graphics-skill** (agent-skill): an agent should plan and produce motion graphics end to end. `id:mattypark-motion-graphics-skill`
- **MotionVariants** (collection): you want ready-made Framer Motion variants to paste into a project. `id:chrisabdo-motionvariants`
- **papercraft** (agent-skill): an agent should build pop-up paper-style games, scenes, pages or animations. `id:xikhar-papercraft`
- **pixel2motion** (agent-skill): you want a logo animated for web or video. `id:nolangz-pixel2motion`
- **reanimate** (agent-skill): you want to rebuild an animation you like in your own code and prove it moves the same. `id:niazmorshed2007-reanimate`
- **rossark motion skill** (agent-skill): Use to bring a brand illustration or mascot of your own to life on a page. `id:rossark0-motion-skill`
- **scroll-world** (agent-skill): you want an immersive scroll-driven landing page generated by an agent. `id:oso95-scroll-world`
- **Scrolltide AI Studio skill** (agent-skill): a website or landing page should play like a film as the visitor scrolls. `id:scrolltide-ai-studio-skill`
- **shader-dev (MiniMax skills)** (agent-skill): writing a custom fullscreen or material shader. `id:minimax-ai-skills-shader-dev`
- **skills** (collection): an agent should follow a respected designer-engineer's UI and animation craft rules. `id:emilkowalski-skills`
- **spine-animation-ai** (agent-skill): you want an agent skill that auto-rigs and animates in Spine. `id:genielabsopensource-spine-animation-ai`
- **Spline Agent Skill (MCP)** (agent-skill): someone else will maintain the 3D result and you want an editable Spline document, not code, such as an interactive 3D hero. `id:spline-agent-skill`
- **stick-scene** (agent-skill): a landing page or portfolio needs a light, hand-drawn animation that explains one feature. `id:stick-scene`
- **Stikman Cerita** (agent-skill): you want Indonesian-language stickman stories with ready characters and camera recipes. `id:ridwantamami-stickman-animation-skill`
- **Visualize** (agent-skill): a product or building system needs a turnable 3D explainer with narration. `id:aaryan1524-visualize`
- **WebGPU Three.js TSL skill** (agent-skill): porting GLSL to TSL or writing WebGPU effects. `id:dgreenheck-webgpu-claude-skill`

### MCP servers and agent tools (17) - full detail: [game-development-pipeline/mcp-servers-and-agent-tools.md](game-development-pipeline/mcp-servers-and-agent-tools.md)

- **Blender Lab MCP Server (official)** (agent-tool): you want the Blender-maintained route to drive Blender from an LLM; it runs generated code unguarded, so isolate it. `id:blender-lab-blender-mcp`
- **godot-mcp** (agent-tool): you want an agent to drive Godot directly while building a game. `id:coding-solo-godot-mcp`
- **3d-asset-server** (agent-tool): a tool needs one search endpoint across asset sites. `id:arielshad-3d-asset-server`
- **After Effects MCP** (agent-tool): an agent should script After Effects projects. `id:dakkshin-after-effects-mcp`
- **Animake** (agent-tool): Use to study how to fit an editable character to reference views. `id:realtaki-animake`
- **blender-assets-mcp** (agent-tool): dressing a Blender scene with free assets. `id:timothefcn-blender-assets-mcp`
- **cc0-mcp** (agent-tool): you need CC0-only asset search from an agent or script. `id:3dcghub-cc0-mcp`
- **Cesium ion MCP server** (agent-tool): an agent builds a CesiumJS globe and should find, upload and check 3D Tiles and terrain assets in your Cesium ion account itself. `id:cesium-ion-mcp-server`
- **game-asset-mcp (local library)** (agent-tool): agents must find assets already on disk. `id:jbcom-game-asset-mcp`
- **game-assets MCP** (agent-tool): an agent needs free models, textures, sky or sound from many libraries. `id:rare-works-game-assets`
- **godot-ai** (agent-tool): an agent works inside the Godot editor. `id:hi-godot-godot-ai`
- **godot-mcp** (agent-tool): you want an MCP server plus Godot plugin for AI-assisted game development. `id:tomyud1-godot-mcp`
- **Godot-MCP** (agent-tool): you want an MCP that lets an assistant create and edit Godot game projects. `id:ee0pdt-godot-mcp`
- **godot-mcp-pro** (agent-tool): you want an agent to drive Godot 4 (scenes, animation, 3D) through 160+ MCP tools. `id:youichi-uda-godot-mcp-pro`
- **IvanMurzak Unity-MCP** (agent-tool): one MCP stack should cover several engines. `id:ivanmurzak-unity-mcp`
- **Luanti Voyager** (agent-tool): Use to try AI agents living in a local block world. `id:toddllm-luanti-voyager`
- **polyhaven-mcp** (agent-tool): only Poly Haven is needed. `id:rn0000-polyhaven-mcp`

### Frameworks, libraries and SDKs (127) - full detail: [game-development-pipeline/frameworks-libraries-and-sdks.md](game-development-pipeline/frameworks-libraries-and-sdks.md)

- **3d-force-graph** (library): you want a 3D force-directed network of nodes and links to show communities and connections. `id:vasturiano-3d-force-graph`
- **Colyseus** (framework): Use for multiplayer web and indie games where you own the authoritative server instead of renting lock-in SaaS. `id:colyseus`
- **godot** (framework): you want a free open-source 2D and 3D engine with a scene editor and animation tools to build worlds, games and gamified interfaces. `id:godotengine-godot`
- **Jolt Physics** (library): you need a production-proven C++ physics engine for a custom game engine or VR title. `id:jrouwe-joltphysics`
- **Konva** (library): you need full control over high-performance 2D rendering, hit testing, shapes, layers and custom whiteboard interactions. `id:konvajs-konva`
- **lenis** (library): a site needs buttery smooth scrolling; pairs well with GSAP ScrollTrigger; respect reduced-motion preferences. `id:darkroomengineering-lenis`
- **Lottie Web** (library): you need lightweight vector animations from After Effects playing in a web page instead of video files. `id:airbnb-lottie-web`
- **ogl** (library): you want a tiny, dependency-free WebGL library for custom shader sites where three.js is too heavy. `id:oframe-ogl`
- **postprocessing** (library): adding film looks and effects to a three.js render. `id:pmndrs-postprocessing`
- **raylib** (library): you want full control with minimal abstraction — from prototypes to shipped small-to-mid games — or want to learn how games actually work. `id:raylib`
- **React Three Fiber** (library): you want three.js scenes inside a React app, structured as components. `id:pmndrs-react-three-fiber`
- **shaders** (library): you want ready-made GPU shader backgrounds (mesh gradients, swirls, warps, grain, dithering, voronoi) as drop-in React or vanilla components for hero  `id:paper-design-shaders`
- **three.js** (library): you need to put interactive 3D graphics on a web page. `id:mrdoob-three-js`
- **animaJS** (library): Use to study or add animals with richer motion than simple code-drawn shapes. `id:maxliebscher-animajs`
- **Animate.css** (library): you need quick CSS animation classes. `id:animate-css-animate-css`
- **Anime.js** (library): you want a small animation library for choreographed web animation with timelines and staggers. `id:juliangarnier-anime`
- **AnimXYZ** (library): you want composable CSS animations. `id:ingram-projects-animxyz`
- **AutoAnimate** (library): you want instant smooth transitions on list changes. `id:formkit-auto-animate`
- **Babylon.js** (framework): building interactive 3D motion for the web beyond three.js. `id:babylonjs-babylon-js`
- **bevy** (framework): you want a data-driven Rust game engine for performant simulations and worlds. `id:bevyengine-bevy`
- **BlenderProc** (library): many scenes or views must be rendered by script. `id:dlr-rm-blenderproc`
- **boardgame.io** (framework): Use for table and card games inside a larger game. `id:boardgameio-boardgame-io`
- **Box2D** (library): Use for any 2D game needing robust, battle-tested physics. `id:box2d`
- **BuildingNodes** (library): Use to study panel-based facade generation; get permission before reusing its code. `id:durman-buildingnodes`
- **Bullet Physics** (library): a custom or open engine needs proven 3D physics. `id:bullet3`
- **cannon-es** (library): a small project needs basic rigid bodies; little recent activity. `id:pmndrs-cannon-es`
- **cesium** (library): you need a 3D globe or 3D geospatial scene in the browser. `id:cesiumgs-cesium`
- **Delatin** (library): Use to draw a parcel's terrain in the browser without a very heavy model. `id:mapbox-delatin`
- **dialogic** (library): you want dialogue, visual-novel and character management tooling for Godot games. `id:dialogic-godot-dialogic`
- **dotLottie web** (library): playing compact Lottie files in the browser. `id:lottiefiles-dotlottie-web`
- **engine** (library): you want an open-source WebGL and WebGPU 3D engine with an editor for interactive 3D web experiences. `id:playcanvas-engine`
- **EZ-Tree** (library): a browser 3D scene needs this effect. `id:dgreenheck-ez-tree`
- **FastNoiseLite** (library): you want a fast portable noise library (Perlin, simplex, cellular) in JS, GLSL and other languages for organic motion fields. `id:auburn-fastnoiselite`
- **fdtd** (library): you want a 3D wave simulation to visualise wave propagation and interference. `id:flaport-fdtd`
- **FishNet** (library): a Unity game wants a Mirror alternative with prediction features. `id:fishnet`
- **flame** (framework): you want a Flutter-based 2D game engine for app-embedded game interfaces. `id:flame-engine-flame`
- **Fyrox** (framework): you want a Rust 3D and 2D engine that ships with a scene editor. `id:fyroxengine-fyrox`
- **GameNetworkingSockets** (library): Use for native C++ games needing their own transport. `id:gamenetworkingsockets`
- **GDevelop** (framework): you want a no-code game and interactive-experience builder with events instead of scripts. `id:4ian-gdevelop`
- **geckos.io** (library): lost packets should be skipped rather than delay later ones. `id:geckos-io`
- **GL Transitions** (library): you need ready-made shader transitions between clips or scenes instead of writing your own GLSL. `id:github-gl-transitions-gl-transitions`
- **godot_heightmap_plugin** (library): sculpting terrain in Godot. `id:zylann-godot-heightmap-plugin`
- **godot-motion-matching** (library): Use only in Godot when blend trees feel stiff. `id:guilhermegsousa-godot-motion-matching`
- **itshover** (component-library): buttons and menus need icons that animate on hover. `id:itshover-itshover`
- **JoltPhysics.js** (library): you need stable large stacks, vehicles or ragdolls. `id:jrouwe-joltphysics-js`
- **line-art-animation** (library): Use to show a service at work as a living line drawing on a web page. `id:jdhruv14-line-art-animation`
- **liquid-logo** (library): you want to turn a logo into a flowing liquid-metal effect on a landing page with Paper Shaders. `id:paper-design-liquid-logo`
- **lottie-ios** (library): shipping Lottie animations in an iOS app. `id:airbnb-lottie-ios`
- **lottie-react-native** (library): shipping Lottie animations in a React Native app. `id:lottie-react-native-lottie-react-native`
- **Love2D** (framework): Use for 2D prototypes, jams and small complete games when you want to be playing with ideas within minutes. `id:love2d`
- **luanti** (framework): you want an open-source voxel world platform scriptable in Lua. `id:luanti-org-luanti`
- **ManimGL** (library): Use for maths-style explanations; the community edition is a separate project already listed. `id:3b1b-manim`
- **ManimGX** (library): an agent must make mathematical or 3D explainer animations quickly. `id:academa-labs-manimgx`
- **maplibre-gl-lidar** (library): you want LiDAR point clouds visualised inside MapLibre. `id:opengeos-maplibre-gl-lidar`
- **MarkovJunior** (library): you want a probabilistic rewrite-rule language to generate dungeons, mazes, buildings and textures. `id:mxgmn-markovjunior`
- **Matter.js** (library): a web animation, game or interactive piece needs believable 2D collisions and gravity. `id:liabru-matter-js`
- **meshoptimizer** (library): 3D models load or render too slowly and you want to compress and reorder meshes, for example with gltfpack. `id:zeux-meshoptimizer`
- **Mirror** (library): Use for Unity multiplayer without per-user SaaS costs or lock-in. `id:mirror-networking`
- **motion anything** (library): you want an open-source, chat-driven motion engine where you describe the feel and the AI ships the animation. `id:nexu-io-motion-anything`
- **Motion for Vue** (library): animating a Vue app. `id:motiondivision-motion-vue`
- **MotionMatching for Unity** (library): Use only if the game is built in Unity. `id:jlpm22-motionmatching`
- **Netcode for GameObjects** (library): Use for Unity games that stay with first-party networking. `id:unity-netcode-gameobjects`
- **netfox** (library): Use for Godot games that need prediction and rollback. `id:netfox`
- **NetplayJS** (framework): a small deterministic web game should use rollback. `id:netplayjs`
- **newton-neural** (library): Use for research on learned physics, not yet for a shipped game. `id:newton-physics-newton-neural`
- **NOSHOT First Person Controller** (library): Use for first-person parkour movement in Godot. `id:godot-noshot-controller`
- **ozz-animation** (library): a game needs efficient runtime character animation, blending and skinning outside a commercial engine. `id:guillaumeblanc-ozz-animation`
- **PartyKit and PartyServer** (framework): you want one server object per room without running your own machines. `id:partykit`
- **PeerJS** (library): Use for a simple two-player peer-to-peer prototype. `id:peerjs`
- **Phaser** (framework): Use for 2D games that must run in the browser or embed in web pages. `id:phaser`
- **pixelfx** (library): a game, video or web project needs retro pixel-art effects as code rather than hand-drawn assets. `id:pixelfx`
- **pixijs** (library): you want the fastest 2D WebGL and WebGPU renderer for rich animated canvas UI and particle-heavy pages. `id:pixijs-pixijs`
- **Planetory** (library): Use for a good-looking planet seen from orbit, stored as a small JSON description. `id:oscar-green-planetory`
- **player** (library): you want a lightweight 2.5D animated character player for a website. `id:livliv-dev-player`
- **Playroom Kit** (sdk): Use for casual party games or prototypes; not when the server must enforce rules. `id:playroom-kit`
- **ply2d** (library): pixel art should become a turnable pseudo-3D object in a page or game. `id:danielwh2-ply2d`
- **Popmotion** (library): you need low-level spring and inertia animation. `id:popmotion-popmotion`
- **pqoqubbw icons** (component-library): a React UI needs animated icons without adding an icon font. `id:pqoqubbw-icons`
- **Procedural Planets** (library): you need to design planets visually and show them from space in a web app. `id:zyfou-proceduralplanets`
- **psrdnoise** (library): animated water, clouds or lava need good noise. `id:stegu-psrdnoise`
- **pyxel** (framework): you want a tiny Python retro game engine with built-in pixel editor and sound tools. `id:kitao-pyxel`
- **r3f-scroll-rig** (library): you want 3D meshes synced with DOM elements while scrolling. `id:14islands-r3f-scroll-rig`
- **Rapier** (library): you need a fast physics engine for Rust or WebAssembly projects in games, animation or robotics. `id:dimforge-rapier`
- **raytk** (library): you want a raymarching shader toolkit inside TouchDesigner for fractal and geometric forms. `id:t3kt-raytk`
- **react bits** (library): you want copy-in animated, interactive React and Next.js components for a standout landing page. `id:davidhdev-react-bits`
- **react-babylonjs** (library): you want declarative React components for Babylon.js scenes. `id:brianzinn-react-babylonjs`
- **react-force-graph** (library): you want 2D, 3D, VR or AR force-directed graphs as React components. `id:vasturiano-react-force-graph`
- **react-spring** (library): you want spring-physics animation across React and react-three-fiber. `id:pmndrs-react-spring`
- **react-three-rapier** (library): a React Three Fiber scene needs rigid-body physics without wiring Rapier's WASM API by hand. `id:react-three-rapier`
- **regl** (library): you want functional, stateless WebGL for fast custom visuals such as fractals, particles and procedural patterns. `id:regl-project-regl`
- **retargeting-threejs** (library): one walk or riding animation must play on a different character. `id:upf-gti-retargeting-threejs`
- **Rive runtime** (library): embedding interactive Rive animations. `id:rive-app-rive-runtime`
- **rive-react** (library): using Rive animations in a React app. `id:rive-app-rive-react`
- **Sakuga VFX** (component-library): a playful site needs buttons, toggles or menus that react with expressive animation. `id:sakuga-vfx`
- **scatter** (library): placing rocks and plants naturally in Godot. `id:hungryproton-scatter`
- **shader-doodle** (library): you want a web component that renders a Shadertoy-style GLSL shader inside any HTML page. `id:mmmerl-shader-doodle`
- **shader-park-core** (library): you want to write real-time 2D and 3D shaders in plain JavaScript (SDF shapes, raymarching) without writing GLSL. `id:shader-park-shader-park-core`
- **ShaderKit** (library): your app is SwiftUI and you want composable Metal shaders and holographic UI effects. `id:jamesrochabrun-shaderkit`
- **Sky3D** (library): a Godot game needs a moving sun and sky. `id:tokisangames-sky3d`
- **Snapshot Interpolation** (library): remote players stutter and you want ready-made interpolation. `id:geckos-snapshot-interpolation`
- **spine-runtimes** (sdk): you want runtimes to play Spine 2D skeletal animations in engines and the web. `id:esotericsoftware-spine-runtimes`
- **ssgoi** (library): you need animated page transitions that also work in Safari across SSR frameworks. `id:meursyphus-ssgoi`
- **SwiftUIShaders** (library): you want 41 drop-in SwiftUI Metal shader effects such as kaleidoscope, holographic foil and neon for iOS motion polish. `id:krispuckett-swiftuishaders`
- **swup** (library): a server-rendered site needs animated page transitions. `id:swup-swup`
- **Terrain3D** (library): a Godot 4 game needs large, sculptable terrain without building your own terrain system. `id:tokisangames-terrain3d`
- **The Forge** (framework): you are building a custom AAA-style engine and want a low-level cross-platform renderer to start from. `id:confettifx-the-forge`
- **Theatre.js** (library): you need detailed, editable keyframe animation for the web or Three.js scenes with a visual timeline. `id:theatre-js-theatre`
- **theme-toggle-effect** (library): you want a smooth animated dark and light mode toggle using view transitions. `id:rudrodip-theme-toggle-effect`
- **THREE-CustomShaderMaterial** (library): a browser 3D scene needs this effect. `id:farazzshaikh-three-custom-shader-material`
- **three-ws-retarget** (library): one animation set must drive many characters. `id:nirholas-three-ws-retarget`
- **three.js Procedural Animals** (library): Use for larger animals seen close up, after testing their frame cost on a phone. `id:majidmanzarpour-threejs-procedural-animals`
- **THREE.Terrain** (library): you want procedural terrain generation inside a three.js scene. `id:icecreamyou-three-terrain`
- **trimesh** (library): scripting mesh cleanup and conversion in Python. `id:mikedh-trimesh`
- **troika** (library): you want crisp 3D text (troika-three-text) for note labels in a spatial scene. `id:protectwise-troika`
- **Trystero** (library): Use for serverless co-op among friends where cheating does not matter. `id:trystero`
- **tsl-textures** (library): you want surface variety without image downloads. `id:boytchev-tsl-textures`
- **twgl.js** (library): you want a tiny helper layer over raw WebGL for shader experiments without a full engine. `id:greggman-twgl-js`
- **uWebSockets.js** (library): one server process must hold very many connections. `id:uwebsockets-js`
- **Vanta** (library): a landing page or site needs an animated interactive background quickly; test mobile performance and note the maintenance status before committing. `id:vanta`
- **VFX-JS** (library): adding shader effects to web elements. `id:fand-vfx-js`
- **Voxel Tools for Godot** (library): you need Minecraft-style or smooth voxel worlds with digging and building in Godot 4. `id:zylann-godot-voxel`
- **voxelize** (framework): Use for shared block-building worlds. `id:voxelize-voxelize`
- **vue-cesium** (library): your app is Vue and you want CesiumJS components. `id:zouyaoji-vue-cesium`
- **Wasm-4** (framework): Use for constrained web-native prototypes in Rust, C, Zig, Go or AssemblyScript. `id:wasm-4`
- **WeedsJS** (library): meadows or fields need variety. `id:maxliebscher-weedsjs`
- **ws** (library): writing your own game protocol on Node.js. `id:websockets-ws`
- **ZzFX** (library): you need UI and arcade blips at zero download size. `id:killedbyapixel-zzfx`

### Apps, platforms, APIs and websites (88) - full detail: [game-development-pipeline/apps-platforms-apis-and-websites.md](game-development-pipeline/apps-platforms-apis-and-websites.md)

- **dagster** (platform): orchestrating data pipelines and assets. `id:dagster-io-dagster`
- **Drapewright** (website): you need a free way to see how a pattern drapes in 3D before cutting. `id:drapewright`
- **Fantasy-Map-Generator** (app): you want to generate and edit interactive fantasy world maps with states, religions, cultures and burgs, and export for lore or games. `id:azgaar-fantasy-map-generator`
- **hydra** (utility): you want browser live-coding video-synth visuals (feedback, kaleidoscope, oscillators) for generative backgrounds and motion studies. `id:hydra-synth-hydra`
- **hyperframes** (app): Generate and refine code-editable videos and motion designs using the HyperFrames editor. `id:github-heygen-com-hyperframes`
- **Mixamo** (platform): characters need rigging and quality animations fast and free — pairs with any engine. `id:mixamo`
- **Motion** (website): animating web UI with a modern library. `id:motion-dev`
- **tiled** (app): you want the standard flexible tilemap and level editor with export to most engines. `id:mapeditor-tiled`
- **Twinmotion** (app): Use for fast client walkthrough videos and real-time presentations of BIM models with minimal setup time. `id:twinmotion`
- **10 Claude Animation Styles (prompts)** (website): you need named animation style vocabularies to steer Claude-generated motion pieces. `id:hammad-claude-animation-styles`
- **ai-floorplan-3d** (utility): Use to keep a house model accurate while an agent changes it. `id:rbritta-ai-floorplan-3d`
- **Animouse** (app): walk, run and strafe clips must blend by speed and direction in plain three.js. `id:jango-git-animouse`
- **ArmorPaint** (app): Use to hand-paint wear, decals and materials on a model. `id:armory3d-armorpaint`
- **ArtCraft-X** (app): following ArtCraft's next-generation app; there are no releases yet. `id:storytold-artcraftx`
- **Aseprite** (app): Use for serious pixel-art and sprite animation work. `id:aseprite`
- **Beforewear** (platform): you want AI-generated garments whose prints stay locked to the cloth across seams and folds. `id:beforewear-platform`
- **Blender** (app): a project needs full-featured free 3D authoring, rendering or animation, or as the host application for the many Blender MCP and plugin entries. `id:blender`
- **Blender Lab MCP Server** (website): Claude should drive Blender for cloth, UV and mockup work. `id:blender-lab-mcp-server`
- **blender-animation-retargeting** (utility): you want to transfer animations and poses between rigs in Blender. `id:mwni-blender-animation-retargeting`
- **Buildify** (app): you need many believable buildings from modules. `id:buildify`
- **Cascadeur** (app): one missing move must be made or cleaned by hand; check that the plan allows export and commercial use. `id:cascadeur`
- **Cinevva Auto Rigger** (website): a static character or four-legged model needs a quick rig and preset clips in the browser, without installing Blender. `id:cinevva-auto-rigger`
- **ComfyUI-3D-Pack** (utility): you want ComfyUI nodes to process 3D meshes and generate 3D assets. `id:mrforexample-comfyui-3d-pack`
- **ComfyUI-Yedp-Action-Director** (utility): you want ControlNet pose and depth passes from Mixamo animations in ComfyUI. `id:yedp123-comfyui-yedp-action-director`
- **Convai** (platform): Use as an alternative AI-NPC path, especially with Unreal/Unity integration needs. `id:convai`
- **DevAssistant** (platform): an agent-driven pipeline needs hosted video/image/3D generation through one MCP connection - e.g. turning Blender camera moves plus room stills into p `id:devassistant`
- **DigiHuman** (app): you want automatic Unity character animation from pose and landmark estimation. `id:danial-kord-digihuman`
- **DPaint-js** (app): making pixel art or retro graphics in the browser. `id:steffest-dpaint-js`
- **Edgegap** (platform): dedicated servers need regional hosting without running a cluster. `id:edgegap`
- **Editor** (app): you want a community visual editor for building Babylon.js scenes. `id:babylonjs-editor`
- **Fast-Paced Multiplayer** (website): Read first, before writing any netcode. `id:gambetta-fast-paced-multiplayer`
- **Framer** (platform): you want polished animated marketing sites without code. `id:framer`
- **Freepik AI** (platform): you want AI generation next to stock assets. `id:freepik-ai`
- **Gaffer On Games networking** (website): Read when choosing between lockstep, snapshots and state sync. `id:gaffer-on-games-networking`
- **Gait Motion** (utility): you need a small, offline, editable walk or jog cycle to study or retarget, without motion-capture data or accounts. `id:na-bey-gait-motion`
- **geometry-script** (utility): you want to script Blender Geometry Nodes in Python to generate procedural geometry and patterns. `id:carson-katri-geometry-script`
- **glslViewer** (utility): you want a console GLSL sandbox to live-edit 2D and 3D shaders quickly. `id:patriciogonzalezvivo-glslviewer`
- **GodSVG** (app): you want an editor that works directly on SVG code structure. `id:mewpurpur-godsvg`
- **gorest-2d-animation-spritesheet-generator** (utility): you want a local agent-assisted 2D animation spritesheet generator. `id:no6kiko-gorest-2d-animation-spritesheet-generator`
- **goxel** (app): you want a free 3D voxel editor for blocky characters and world assets. `id:guillaumechereau-goxel`
- **Graphite** (app): you need free vector and raster graphics editor. `id:graphiteeditor-graphite`
- **hyperfy** (platform): you want to host editable 3D virtual worlds on the web. `id:hyperfy-xyz-hyperfy`
- **I-Simpa** (app): you want open-source 3D sound propagation modelling software. `id:universite-gustave-eiffel-i-simpa`
- **inochi-creator** (app): you want an open-source 2D puppet rigging app for animated characters. `id:inochi2d-inochi-creator`
- **Inworld AI** (platform): Use for LLM-driven non-player characters with persistent personality and memory. `id:inworld-ai`
- **itch.io** (platform): Use for friction-free publishing of prototypes and indie games, and for sourcing affordable niche assets. `id:itch-io`
- **Land Feasibility 3D** (app): Use to screen a tract before paying for a survey, or as a starting point for a site-plan tool. `id:chasebuilds-land-feasibility-3d`
- **ldtk** (app): you want a modern 2D level editor with auto-tiling rules and clean JSON export. `id:deepnight-ldtk`
- **ManimGX documentation** (website): an agent needs ManimGX's install steps and API before writing a scene. `id:manimgx-docs`
- **Material Maker** (app): you need to author tileable PBR textures and materials for a game or 3D scene without Substance. `id:rodzill4-material-maker`
- **MaterialCraft** (app): you want a free node-based material authoring tool for games or 3D scenes. `id:storytold-materialcraft`
- **Mesh2Motion** (app): you want a free, open-source Mixamo alternative, especially for animals or creatures, with assets cleared for commercial use. `id:mesh2motion`
- **nakama** (platform): you want a game backend with accounts, leaderboards, chat and matchmaking for gamified apps. `id:heroiclabs-nakama`
- **OSM2World** (utility): generating 3D city geometry from OpenStreetMap in a headless or non-Blender pipeline. `id:osm2world`
- **Patatap** (website): Explore immediate sound-reactive visual patterns and keyboard-driven motion interaction. `id:patatap-sound-animation`
- **Photon** (platform): multiplayer must work at scale quickly and managed infrastructure beats running your own servers. `id:photon-engine`
- **Pixelorama** (app): you want a free pixel-art and sprite animation editor built on Godot. `id:orama-interactive-pixelorama`
- **PlotPlanner** (app): Use as a reference for live re-planning as setbacks and building types change. `id:manandhameliya888-real-estate-map-planner`
- **Polyfork** (website): you need ready 3D models a coding agent can import and tweak. `id:polyfork-dev`
- **Quaternius asset packs** (website): the game needs an animated horse, animals or people without modelling them. `id:quaternius-asset-packs`
- **rigby2d** (app): you want an open-source 2D skeletal animation editor with auto-rig. `id:jaisurya-dev-art-rigby2d`
- **rigcheck** (app): many clips or characters were retargeted and broken ones must be caught before players see them. `id:gourav2609-rigcheck`
- **Rigmatik** (app): Use to turn a few key poses into a game animation, or to try its free attack clips. `id:rigmatik`
- **Rive** (platform): you need interactive animated UI or characters. `id:rive-app-site`
- **Rivet** (platform): each match should be its own stateful actor you can self-host. `id:rivet`
- **Seiche** (app): you want to model how sound moves through a 3D space such as a hall or temple and compare the result with measured recordings. `id:seicheacoustics-seiche`
- **Shadertoy** (platform): Use for learning shader techniques, prototyping visual effects and finding proven approaches to rendering problems. `id:shadertoy`
- **Shopify: 3D ecommerce guide** (website): deciding whether and how to add 3D and AR to a store. `id:shopify-3d-ecommerce-guide`
- **Sketchfab** (platform): sourcing CC0 or CC-BY assets legally, or embedding interactive 3D models in client presentations and web pages. `id:sketchfab`
- **SolidCraft** (app): you want free parametric 3D CAD that an AI agent can also drive through MCP. `id:tangency-labs-solidcraft`
- **solvespace** (app): you want a small parametric CAD with constraint solving. `id:solvespace-solvespace`
- **Source Multiplayer Networking** (website): Read when tuning hit registration and interpolation delay. `id:valve-source-multiplayer-networking`
- **SpacetimeDB** (platform): game state should live in one database-server; read the license first. `id:spacetimedb`
- **springbones** (utility): you want bouncy secondary motion on hair, tails and cloth bones in Blender. `id:artellblender-springbones`
- **TerraForge3D** (app): you want a procedural terrain generator and texturing tool exporting heightmaps and meshes. `id:jaysmito101-terraforge3d`
- **TextureCraft** (app): you need a free alternative to Substance Painter for texturing models. `id:storytold-texturecraft`
- **TextureLab** (app): Material Maker does not suit you. `id:njbrown-texturelab`
- **three-blendtree** (app): only speed-based blending is needed and a full state machine is too much. `id:jmschrack-three-blendtree`
- **three.js animation examples** (app): you need the reference way to blend, layer or retarget clips before adding a library. `id:threejs-official-animation-examples`
- **TIC-80** (app): Use for ultra-fast prototyping, game jams and teaching; constraints force scope discipline. `id:tic-80`
- **TrenchBroom** (app): you want a cross-platform 3D brush level editor for Quake-style maps. `id:trenchbroom-trenchbroom`
- **tsl-Uniform-UI-Vite-Plugin** (utility): you want automatic Tweakpane controls for your three.js shader uniforms while tuning visuals. `id:bhushan6-tsl-uniform-ui-vite-plugin`
- **TurboSquid** (platform): free libraries lack a specific product or furniture piece and buying a model beats modeling it. `id:turbosquid`
- **ucupaint** (app): hand-painting PBR layers for game assets. `id:ucupumar-ucupaint`
- **Unreal Engine** (platform): a project needs a full professional-grade real-time 3D engine for games, virtual production or archviz rather than a lightweight web renderer. `id:unreal-engine`
- **VirtualThreads** (platform): you need garment mockups or short product videos with your exact print file wrapped on moving 3D clothing - especially proofing all-over prints and co `id:virtualthreads`
- **workadventure** (platform): you want a 16-bit-style web world with spatial proximity video chat as a gamified interface base. `id:workadventure-workadventure`
- **Z-Tonnetz** (website): you want a reference for a torus view of harmony with chord detection and decay settings. `id:z-tonnetz`

### Models, research and datasets (21) - full detail: [game-development-pipeline/models-research-and-datasets.md](game-development-pipeline/models-research-and-datasets.md)

- **Hunyuan3D-2** (model): you want high-resolution 3D asset generation from an image or text; check the model licence for commercial use. `id:tencent-hunyuan-hunyuan3d-2`
- **3D prompt collection** (research): looking for prompt wording that produced 3D scenes. `id:petergpt-3d-prompt-collection`
- **AniGen** (model): you want animatable 3D assets generated rather than static meshes. `id:vast-ai-research-anigen`
- **AnimateDiff** (model): you want to animate an existing Stable Diffusion style or character checkpoint. `id:guoyww-animatediff`
- **DeepVIV** (research): you want deep-learning research code for vortex-induced vibrations in fluid mechanics. `id:deepviv`
- **FabricDiffusion** (model): you want to extract a print or fabric from a photo and apply it to a 3D garment. `id:humansensinglab-fabric-diffusion`
- **FlashWorld** (research): you want fast high-quality 3D scene generation from text or images. `id:imlixinyang-flashworld`
- **GarmageNet** (model): studying generative models that output complete sewing pattern sets. `id:style3d-garmagenet-impl`
- **Garment-Pattern-Generator** (dataset): you need garment sewing-pattern data and code for apparel research. `id:maria-korosteleva-garment-pattern-generator`
- **GDC: Inertialization in Gears of War** (research): blends cause mush or foot sliding. `id:gdcvault-inertialization-gears`
- **Godot docs: Environment and post-processing** (research): working on visuals in Godot. `id:godot-docs-environment-post`
- **Godot forum: realistic lighting in Godot 4** (research): you need starting numbers for sun colour, energy and fog. `id:godot-forum-realistic-lighting`
- **Hunyuan3D-2.1** (model): you want 3D assets from images with production-ready PBR materials; check the licence. `id:tencent-hunyuan-hunyuan3d-2-1`
- **HY-Motion-1.0** (model): you want 3D character animation generated from text; check the licence. `id:tencent-hunyuan-hy-motion-1-0`
- **MIDI-3D** (model): you want a 3D scene with several objects generated from a single image. `id:vast-ai-research-midi-3d`
- **sage** (research): you want agentic 3D scene generation for simulation environments. `id:nvlabs-sage`
- **SceneGen** (research): you want to study single-image 3D scene generation. `id:mengmouxu-scenegen`
- **Scroll Back: cameras in side-scrollers** (research): designing how a camera follows a player. `id:gamedeveloper-scroll-back-cameras`
- **Step1X-3D** (model): you want controllable textured 3D generation as an alternative image-to-3D model. `id:stepfun-ai-step1x-3d`
- **The Orange Duck: Dead Blending** (research): implementing smooth animation switches in code. `id:theorangeduck-dead-blending`
- **vto-garment-collisions** (model): you want garments to fit bodies without mesh intersections. `id:isantesteban-vto-garment-collisions`

### Learning, examples and other (66) - full detail: [game-development-pipeline/learning-examples-and-other.md](game-development-pipeline/learning-examples-and-other.md)

- **GSAP** (repository): you need a mature, framework-agnostic JavaScript animation library, including ScrollTrigger scroll animation. `id:greensock-gsap`
- **aeris** (example): you want a reference for a polished real-time 3D map experience in the browser. `id:kewonit-aeris`
- **AI animation pipeline (lyrics to video)** (example): Use as a worked example of making animation without paid tools. `id:xliuliu66x-maker-ai-animation-pipeline`
- **animata** (repository): you want copy-paste animation and interaction snippets for a React site. `id:codse-animata`
- **AnimationTest (HyperJail show)** (example): you want the animation project behind the HyperJail VTuber show. `id:storytold-animationtest`
- **Bending Sandbox** (repository): Use as a starting point for elemental powers. `id:achrefelouafi-avatarcastingabilitiesthreejs`
- **BrowserQuest** (repository): Use as a short, readable example of a web MMO. `id:mozilla-browserquest`
- **By The Lee** (repository): Use for reference on wind and sail forces. `id:leeboardtools-bythelee`
- **ClaudeAnimationBase** (example): you want a starter for Claude-made animations. `id:johnheibel-claudeanimationbase`
- **Elemental Sandbox (line casting)** (repository): Use for aimed line and area spells. `id:achrefelouafi-linearabiltycastingthreejs`
- **GASDocumentation** (repository): Use to design abilities, costs, cooldowns and status effects. `id:tranek-gasdocumentation`
- **GDQuest third-person controller** (example): Use only if the game is built in Godot. `id:gdquest-demos-godot-4-3d-third-person-controller`
- **GetLayers 3D Scenes** (gallery): you want cinematic 3D scene designs and the prompts behind them as inspiration or a starting point. `id:getlayers-3d-scenes`
- **Godot demo projects** (example): you need a minimal working example of a Godot effect. `id:godotengine-godot-demo-projects`
- **Godot TPS demo** (repository): studying how a polished scene is lit and built. `id:godotengine-tps-demo`
- **godot-volumetric-cloud-demo** (example): a Godot sky needs real clouds. `id:clayjohn-godot-volumetric-cloud-demo`
- **GodotGrass** (example): a Godot game needs dense grass. `id:2retr0-godotgrass`
- **GodotOceanWaves** (example): a Godot project needs a realistic sea. `id:2retr0-godotoceanwaves`
- **hanashi-graphics-demo** (example): you want to see a Fyrox scene running in the browser. `id:storytold-hanashi-graphics-demo`
- **Harness Hollow** (repository): Use to study shared-world farming, saving and browser tests for a game. `id:krasimirkralev-harvest-hollow`
- **Hunyuan3D 1** (repository): you want an open framework for text-to-3D and image-to-3D generation from Tencent Hunyuan. `id:tencent-hunyuan-hunyuan3d-1`
- **Hyperbolic-Honeycombs** (example): you want to study hyperbolic honeycombs and sphere packings for advanced sacred-geometry forms. `id:neozhaoliang-hyperbolic-honeycombs`
- **image to 3dlab** (repository): you want to turn a prompt or picture into a textured, rigged, animated game character locally on Apple Silicon or NVIDIA. `id:bingeljell-image-to-3dlab`
- **img2threejs** (repository): you want an agent to rebuild an object from a reference image as a procedural, animation-ready Three.js model. `id:img2threejs-img2threejs`
- **Infinigen** (repository): a project needs generated natural surroundings, synthetic training scenes or endless environment variation rather than hand-placed assets. `id:infinigen`
- **jordglob** (example): Use to study block building on a sphere; ask before reusing code. `id:k1eu-jordglob`
- **Kaetram** (repository): Use to study MMO systems such as quests and items. `id:kaetram-kaetram-open`
- **KitBash3D** (digital-product): renders need high-quality surrounding city or environment buildings fast and the budget allows commercial kits. `id:kitbash3d`
- **matrix** (example): you want a polished web implementation of the Matrix code-rain effect as a reference for shader and canvas text effects. `id:rezmason-matrix`
- **mini-macau** (example): you want an example 3D city transit visualisation with MapLibre and deck.gl. `id:asdfghj1237890-mini-macau`
- **modly** (repository): you want a desktop app that makes 3D models from images or prompts entirely on your own GPU. `id:lightningpixel-modly`
- **motion** (repository): you want a modern animation library for React or plain JavaScript (formerly Framer Motion). `id:motiondivision-motion`
- **Motion** (repository): you want animations and transitions for an iOS app. `id:cosmicmind-motion`
- **motion canvas** (repository): you want to build animated explainer visuals as code and preview them in an editor. `id:motion-canvas-motion-canvas`
- **Motion-Matching (reference)** (example): Use to understand very fluid movement before building or picking a plugin. `id:orangeduck-motion-matching`
- **Notblox** (repository): Use to study synced physics and entities in a browser game. `id:iercann-notblox`
- **oil motion** (repository): you want Claude Code or Codex to build scroll- and mouse-driven web animation. `id:oil-oil-oil-motion`
- **Parkour Game (Godot movement study)** (example): Use only as reading for tuning values; its AGPL license makes copying the code restrictive. `id:dragon-fish-parkour-game`
- **Patch Motion Lab** (example): you want ready motion clips as GLB files for a Three.js scene, or to see how video-derived motion transfers onto a rig before building your own. `id:patch-blendi-motion-lab`
- **physics_rapier_character_controller** (example): you need working source for a Rapier character controller. `id:threejs-example-physics-rapier-character-controller`
- **physics_rapier_vehicle_controller** (example): you need working source for a Rapier vehicle controller. `id:threejs-example-physics-rapier-vehicle-controller`
- **Planet Factory** (example): Use as compact code to learn how plates shape a sphere. `id:aa-blinov-planet-factory`
- **Planet Generator** (example): Use to view as a demo only, since no licence has been chosen. `id:askar-turanazarov-planet-generator`
- **PlanetBuilder** (example): Use as a historical reference for spherical block layouts. `id:svenfrankson-planetbuilder`
- **procedural-animation-godot** (example): Use to study how legs of a horse or fox can adapt to ground. `id:thebogdichhd-procedural-animation-godot`
- **procedural-planets** (example): Use as simple starter code for noise-shaped planets. `id:xenoverseup-procedural-planets`
- **react native motion** (repository): you want an animation helper library for React Native. `id:xotahal-react-native-motion`
- **Roblox Game Boilerplate** (repository): Use to start a Roblox game from a structured base after rewriting its author-specific AGENTS.md. `id:frrazer-roblox-game-boilerplate`
- **Sheer kit** (repository): you need a quick branded logo-reveal loop and want a single-prompt agent-driven Blender recipe to adapt. `id:sheer-kit`
- **sketches** (example): looking for a working pattern for a mechanic or effect. `id:isaac-mason-sketches`
- **Solar System Demo** (example): Use as a starting point for round planets you walk and reshape. `id:zylann-solar-system-demo`
- **Spring-It-On** (example): animation changes pop or feel stiff and you want the underlying formulas. `id:orangeduck-spring-it-on`
- **Sprite stack animation** (example): you want a worked example of animating stacked-sprite characters, with nothing to install. `id:loktar00-sprite-stack-animation`
- **storyteller-bevy** (example): you want a small Rust and Bevy experiment to read. `id:storytold-storyteller-bevy`
- **The Wanted Engine** (digital-product): you want a ready-made production kit for 3D explainer reels and accept creator-reported results as marketing claims. `id:wanted-engine`
- **three-sails** (repository): Use to study sailing movement. `id:qusaialbonni-three-sails`
- **threejs-procedural-dungeon** (example): you want a seeded real-time procedural dungeon generator in three.js to copy from. `id:majidmanzarpour-threejs-procedural-dungeon`
- **threejs-vr-avatar** (example): feet or hands must reach targets. `id:qmisslin-threejs-vr-avatar`
- **toyxyz RGB MoCap** (repository): walkthroughs or presentations need human motion/avatars captured without mocap hardware. `id:toyxyz-rgbmocap`
- **Veloren** (repository): Use for design ideas on travel and groups; copying its code requires GPL. `id:veloren-veloren`
- **Voxel Planet** (example): Use as code for exploring a round block world; no block editing was found. `id:bhudiaxyz-voxel-planet`
- **voxel-engine (vigasilva)** (example): Use to study storing only edits on a huge planet. `id:vigasilva-voxel-engine`
- **WaterThreeJS** (repository): Use for water worlds and water powers. `id:achrefelouafi-waterthreejs`
- **WebGPU Planetary World** (example): Use as a reference for sharing one planet between players. `id:estebanrfp-webgpu-planetary-world`
- **webgpu_animation_retargeting** (example): you need working source for animation retargeting. `id:threejs-example-webgpu-animation-retargeting`
- **World of ClaudeCraft** (repository): Use to study how to share one rules core between client, server and tests. `id:levy-street-world-of-claudecraft`

