# Category: Game Development & Engines

Game engines, physics, navigation and game-dev agent skills.

- Entries: 29 | Featured: 4
- Related topics (cross-category, read these too when they match): none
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

- **Awesome GameDev Agent Skills** (agent-skill, Apache-2.0) Collection of game-development AI agent skills and a skill router covering Godot, Unity, Unreal, Roblox, Three.js, Phaser and additional engines; upstream README describes 79 skills. _Use when:_ Equip a coding agent with game-engine-specific implementation, debugging and development guidance. <https://github.com/gamedev-skills/awesome-gamedev-agent-skills> `id:gamedev-skills-awesome-gamedev-agent-skills`
- **Claude Code Game Studios** (agent-skill, MIT) Turns a Claude Code session into a coordinated game-dev studio of 49 agents, 74 skills, hooks and rules, with design reviews and QA gates; can build a playable browser game from a one-page brief. _Use when:_ you want structure, review passes and specialist roles around solo game development with Claude. <https://github.com/Donchitos/Claude-Code-Game-Studios> `id:donchitos-claude-code-game-studios`
- **godot-mcp** (agent-tool) MCP server that lets Claude and other assistants launch the Godot editor, run projects, capture debug output and manage scenes. _Use when:_ you want an agent to drive Godot directly while building a game. <https://github.com/Coding-Solo/godot-mcp> `id:coding-solo-godot-mcp`
- **Jolt Physics** (library, MIT) Multi-core friendly rigid body physics and collision detection library for games and VR. Used by Horizon Forbidden West and Death Stranding 2. _Use when:_ you need a production-proven C++ physics engine for a custom game engine or VR title. <https://github.com/jrouwe/JoltPhysics> `id:jrouwe-joltphysics`

## Full list by group (every entry in this category)

### Agent skills and collections (2)

- **Awesome GameDev Agent Skills** (agent-skill, Apache-2.0) Collection of game-development AI agent skills and a skill router covering Godot, Unity, Unreal, Roblox, Three.js, Phaser and additional engines; upstream README describes 79 skills. _Use when:_ Equip a coding agent with game-engine-specific implementation, debugging and development guidance. <https://github.com/gamedev-skills/awesome-gamedev-agent-skills> `id:gamedev-skills-awesome-gamedev-agent-skills`
- **Claude Code Game Studios** (agent-skill, MIT) Turns a Claude Code session into a coordinated game-dev studio of 49 agents, 74 skills, hooks and rules, with design reviews and QA gates; can build a playable browser game from a one-page brief. _Use when:_ you want structure, review passes and specialist roles around solo game development with Claude. <https://github.com/Donchitos/Claude-Code-Game-Studios> `id:donchitos-claude-code-game-studios`

### MCP servers and agent tools (2)

- **godot-mcp** (agent-tool) MCP server that lets Claude and other assistants launch the Godot editor, run projects, capture debug output and manage scenes. _Use when:_ you want an agent to drive Godot directly while building a game. <https://github.com/Coding-Solo/godot-mcp> `id:coding-solo-godot-mcp`
- **UnrealClaude** (agent-tool, MIT) Integrates the Claude Code CLI into the Unreal Engine 5.7 editor with a docked chat panel and built-in UE docs context, and runs an MCP server with 20+ tools so other coding agents can use the editor. _Use when:_ you want Claude working inside the Unreal editor on a UE 5.7 project. <https://github.com/Natfii/UnrealClaude> `id:natfii-unrealclaude`

### Frameworks, libraries and SDKs (15)

- **Jolt Physics** (library, MIT) Multi-core friendly rigid body physics and collision detection library for games and VR. Used by Horizon Forbidden West and Death Stranding 2. _Use when:_ you need a production-proven C++ physics engine for a custom game engine or VR title. <https://github.com/jrouwe/JoltPhysics> `id:jrouwe-joltphysics`
- **ActorSpawningPlugin** (library) Unreal Engine plugin to spawn all kinds of content in-engine. _Use when:_ you want to spawn actors and content into a running Unreal game from outside. <https://github.com/storytold/ActorSpawningPlugin> `id:storytold-actorspawningplugin`
- **EventCenterPlugin** (library) Work-in-progress Unreal Engine plugin to subscribe to external events; tried Redis PubSub first and moved to WebSockets. _Use when:_ an Unreal project needs to react to events from outside the engine. <https://github.com/storytold/EventCenterPlugin> `id:storytold-eventcenterplugin`
- **FastNoise2** (library, MIT) Modular, node-based noise generation library using SIMD, with a visual Node Editor, for fast procedural terrain and textures. _Use when:_ you need fast procedural noise for terrain, caves or textures and want to design it in a node graph. <https://github.com/Auburn/FastNoise2> `id:auburn-fastnoise2`
- **meshoptimizer** (library, MIT) Mesh optimization library for faster rendering and smaller files, with gltfpack for optimizing glTF assets. C and C++ interface. _Use when:_ 3D models load or render too slowly and you want to compress and reorder meshes, for example with gltfpack. <https://github.com/zeux/meshoptimizer> `id:zeux-meshoptimizer`
- **ozz-animation** (library, MIT) Open-source C++ 3D skeletal animation library and toolset for runtime playback, blending and skinning. _Use when:_ a game needs efficient runtime character animation, blending and skinning outside a commercial engine. <https://github.com/guillaumeblanc/ozz-animation> `id:guillaumeblanc-ozz-animation`
- **Recast Navigation** (library) Navigation-mesh generation and pathfinding for games: builds navmeshes from level geometry, calculates paths and simulates crowds with collision avoidance (Recast, Detour and DetourCrowd). _Use when:_ enemies and NPCs must find their way around arbitrary level geometry. <https://github.com/recastnavigation/recastnavigation> `id:recastnavigation-recastnavigation`
- **Runtime Audio Importer** (library, MIT) Open-source Unreal Engine plugin that imports MP3, WAV and FLAC audio at runtime, usable from C++ and Blueprints with no external libraries. Fork of the original plugin. _Use when:_ an Unreal game must load audio files that were not packaged with the build. <https://github.com/storytold/RuntimeAudioImporter> `id:storytold-runtimeaudioimporter`
- **Runtime Files Downloader** (library, MIT) Unreal Engine plugin that downloads any file over HTTP into device memory, usable from C++ and Blueprints and about 30 KB. Fork of the original plugin. _Use when:_ an Unreal game needs to fetch files from a server at runtime. <https://github.com/storytold/RuntimeFilesDownloader> `id:storytold-runtimefilesdownloader`
- **Sprite stack engine** (library, MIT) Small plain-WebGL2 sprite-stacking renderer with no libraries: scenes are stacks of flat slices drawn as textured quads with a freely turning, tilting camera. Designed by loktar00 and written by Claude. _Use when:_ you want a lightweight pseudo-3D sprite-stack renderer a chat agent can extend. <https://github.com/loktar00/sprite-stack-engine> `id:loktar00-sprite-stack-engine`
- **Terrain3D** (library, MIT) High performance, editable terrain system for Godot 4, written in C++ as a GDExtension addon and usable from GDScript, C# and other languages. Terrains from 64m to 65.5km regions. _Use when:_ a Godot 4 game needs large, sculptable terrain without building your own terrain system. <https://github.com/TokisanGames/Terrain3D> `id:tokisangames-terrain3d`
- **The Forge** (framework, Apache-2.0) Cross-platform rendering framework for building a custom engine, supporting DirectX 12, Vulkan and console-class APIs across desktop, Steam Deck and more. _Use when:_ you are building a custom AAA-style engine and want a low-level cross-platform renderer to start from. <https://github.com/ConfettiFX/The-Forge> `id:confettifx-the-forge`
- **UE4-OSC** (library, MIT) OSC (Open Sound Control) plugin for Unreal Engine 4 Blueprints. Fork of the original plugin. _Use when:_ Unreal needs to talk OSC with music or lighting software. <https://github.com/storytold/UE4-OSC> `id:storytold-ue4-osc`
- **UnrealZeroMQ** (library) Unreal Engine 4 plugin for ZeroMQ using cppzmq bindings. _Use when:_ an Unreal project must exchange messages with external processes over ZeroMQ. <https://github.com/storytold/UnrealZeroMQ> `id:storytold-unrealzeromq`
- **Voxel Tools for Godot** (library, MIT) C++ module and extension for creating volumetric terrains in Godot Engine 4. _Use when:_ you need Minecraft-style or smooth voxel worlds with digging and building in Godot 4. <https://github.com/Zylann/godot_voxel> `id:zylann-godot-voxel`

### Apps, platforms, APIs and websites (3)

- **Effekseer** (app, MIT) Particle effect editing tool and runtime for creating game visual effects, with plug-ins for many engines. _Use when:_ you want to author explosions, magic and other particle effects in an editor and play them in your game. <https://github.com/effekseer/Effekseer> `id:effekseer-effekseer`
- **Material Maker** (app, MIT) Godot-based tool to create textures procedurally with a node graph and to paint 3D models. _Use when:_ you need to author tileable PBR textures and materials for a game or 3D scene without Substance. <https://github.com/RodZill4/material-maker> `id:rodzill4-material-maker`
- **Unreal Engine** (platform) Epic Games' real-time 3D creation engine and editor used for games, film, simulation, architecture and immersive experiences. _Use when:_ a project needs a full professional-grade real-time 3D engine for games, virtual production or archviz rather than a lightweight web renderer. <https://www.unrealengine.com/> `id:unreal-engine`

### Learning, examples and other (7)

- **AnimationTest (HyperJail show)** (example) UE5 project for the HyperJail VTuber show. _Use when:_ you want the animation project behind the HyperJail VTuber show. <https://github.com/storytold/AnimationTest> `id:storytold-animationtest`
- **hanashi-graphics-demo** (example) Demo of the Fyrox engine's WebAssembly build. _Use when:_ you want to see a Fyrox scene running in the browser. <https://github.com/storytold/hanashi-graphics-demo> `id:storytold-hanashi-graphics-demo`
- **HyperJail** (example) UE5-powered VTubing experiment from the Storyteller team. _Use when:_ you want an example of a UE5 VTuber show driven by motion capture. <https://github.com/storytold/HyperJail> `id:storytold-hyperjail`
- **Sprite stack animation** (example) Starter kit for walking sprite-stacked characters on a plain 2D canvas: PNG slice strips, a distance-based gait with planted feet and two-bone IK, and a step-by-step tutorial. _Use when:_ you want a worked example of animating stacked-sprite characters, with nothing to install. <https://github.com/loktar00/sprite-stack-animation> `id:loktar00-sprite-stack-animation`
- **storyteller-bevy** (example) A team member's exploration of the Bevy game engine in Rust, with a Node.js front end. _Use when:_ you want a small Rust and Bevy experiment to read. <https://github.com/storytold/storyteller-bevy> `id:storytold-storyteller-bevy`
- **StreamTwo** (example) Unreal Engine project for the team's second Twitch stream, including several Legend of Zelda maps and small assets. _Use when:_ you want a worked UE project set up for live streaming. <https://github.com/storytold/StreamTwo> `id:storytold-streamtwo`
- **Unreal Engine Skills for Claude Code** (repository) Official Epic Games plugin for Claude Code that exposes hundreds of Unreal Editor tools through MCP with a discover-and-dispatch flow of toolset listing, schema description and validated invocation. _Use when:_ driving Unreal Editor from Claude Code and you want Epic's maintained MCP tool surface instead of community bridges. <https://github.com/EpicGames/unreal-engine-skills-for-claude-code-plugin> `id:unreal-engine-skills-for-claude-code`

