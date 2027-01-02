# Category: Game Development & Engines

Game engines, physics, navigation and game-dev agent skills.

- Entries: 328 | Featured: 7
- Related topics (cross-category, read these too when they match): [`game-development-pipeline`](../topics/game-development-pipeline.md), [`game-movement-and-animation`](../topics/game-movement-and-animation.md)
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
- **Colyseus** (framework) Authoritative multiplayer game server framework for Node.js: state synchronization, rooms, matchmaking, official client SDKs for major engines and the web. _Use when:_ Use for multiplayer web and indie games where you own the authoritative server instead of renting lock-in SaaS. <https://github.com/colyseus/colyseus> `id:colyseus`
- **Dear ImGui** (library) The de-facto standard immediate-mode debug UI for game and tools development: fast, dependency-free, renderer-agnostic. _Use when:_ Use for debug interfaces, level/entity tools, profilers and engine editors during development. <https://github.com/ocornut/imgui> `id:dear-imgui`
- **godot-mcp** (agent-tool) MCP server that lets Claude and other assistants launch the Godot editor, run projects, capture debug output and manage scenes. _Use when:_ you want an agent to drive Godot directly while building a game. <https://github.com/Coding-Solo/godot-mcp> `id:coding-solo-godot-mcp`
- **Jolt Physics** (library, MIT) Multi-core friendly rigid body physics and collision detection library for games and VR. Used by Horizon Forbidden West and Death Stranding 2. _Use when:_ you need a production-proven C++ physics engine for a custom game engine or VR title. <https://github.com/jrouwe/JoltPhysics> `id:jrouwe-joltphysics`
- **raylib** (library) Simple, immediate-mode C game programming library with bindings in dozens of languages; minimal abstraction over windowing, input, rendering and audio. _Use when:_ you want full control with minimal abstraction — from prototypes to shipped small-to-mid games — or want to learn how games actually work. <https://github.com/raysan5/raylib> `id:raylib`

## Full list by group (every entry in this category)

Large list (328 entries): every entry is listed below in brief. Open the group file for full descriptions of any candidate.

### Agent skills and collections (16) - full detail: [game-development-and-engines/agent-skills-and-collections.md](game-development-and-engines/agent-skills-and-collections.md)

- **Awesome GameDev Agent Skills** (agent-skill): Equip a coding agent with game-engine-specific implementation, debugging and development guidance. `id:gamedev-skills-awesome-gamedev-agent-skills`
- **Claude Code Game Studios** (agent-skill): you want structure, review passes and specialist roles around solo game development with Claude. `id:donchitos-claude-code-game-studios`
- **ArtIfexia3D** (agent-skill): Use to turn a photo of a real surface into game materials. `id:donaldtuttle-artifexia3d`
- **Awesome Code Animation** (collection): Use to find a project that already produces a look you want. `id:syydaniel-awesome-code-animation`
- **Claude Game Skills** (agent-skill): an agent must pick a netcode model before building a co-op or versus web game. `id:xyloforge-claude-game-skills`
- **Cloudflare skills** (collection): game rooms will run on Cloudflare Durable Objects. `id:cloudflare-skills`
- **Colyseus agent skill** (agent-skill): an agent is writing a Colyseus game, so it does not use outdated APIs. `id:colyseus-agent-skill`
- **Game Creator add-multiplayer** (collection): a single-player browser game made with this kit needs rooms. `id:playableintelligence-game-creator`
- **Game Networking Resources** (collection): a specific netcode problem needs deeper reading. `id:game-networking-resources`
- **game-dev-skill (Make It Realistic)** (agent-skill): Use as a checklist of realism upgrades for a browser game; ask the author about reuse before copying code. `id:junaedkhandakar-game-dev-skill`
- **game-dev-skills (chenho1998)** (agent-skill): Use to brief a coding agent on a Three.js game stack. `id:chenho1998-game-dev-skills`
- **Letadev parkour skill and kit** (agent-skill): a three.js character needs vaulting, climbing, sliding and rolling with obstacle detection. `id:leta-gamedev`
- **Procedural Clouds skill** (agent-skill): the sky looks empty or flat. `id:ck42bb-procedural-clouds-threejs`
- **Procedural Texture Generation skill** (agent-skill): Use for original seamless materials with no downloads or photographs. `id:cbevss-procedural-texture-generation`
- **Roblox Dev Skill** (agent-skill): Use so a coding agent writes current Luau and checks engine APIs before using them. `id:msayib-roblox-dev-skill`
- **roblox-brain** (agent-skill): an agent already writes Luau but trips on Roblox-specific limits and defaults. `id:tabooharmony-roblox-brain`

### MCP servers and agent tools (7) - full detail: [game-development-and-engines/mcp-servers-and-agent-tools.md](game-development-and-engines/mcp-servers-and-agent-tools.md)

- **godot-mcp** (agent-tool): you want an agent to drive Godot directly while building a game. `id:coding-solo-godot-mcp`
- **Luanti Voyager** (agent-tool): Use to try AI agents living in a local block world. `id:toddllm-luanti-voyager`
- **Minecraft Agentic Builder** (agent-tool): Use to have agents construct offices or structures from a description. `id:noblerworks-minecraft-agentic`
- **minecraft-agent-harness** (agent-tool): Use for several AI agents working in a Minecraft Java server you run. `id:yc-software-minecraft-agent-harness`
- **Roblox Studio MCP (Chrrxs)** (agent-tool): Studio's built-in MCP server lacks the debugging or profiling tools you need; try it on a test place. `id:chrrxs-robloxstudio-mcp`
- **UnrealClaude** (agent-tool): you want Claude working inside the Unreal editor on a UE 5.7 project. `id:natfii-unrealclaude`
- **VibeTextureDesigner** (agent-tool): a model needs believable wear and materials and Blender is available. `id:vinicortez-vibetexturedesigner`

### Frameworks, libraries and SDKs (104) - full detail: [game-development-and-engines/frameworks-libraries-and-sdks.md](game-development-and-engines/frameworks-libraries-and-sdks.md)

- **Colyseus** (framework): Use for multiplayer web and indie games where you own the authoritative server instead of renting lock-in SaaS. `id:colyseus`
- **Dear ImGui** (library): Use for debug interfaces, level/entity tools, profilers and engine editors during development. `id:dear-imgui`
- **Jolt Physics** (library): you need a production-proven C++ physics engine for a custom game engine or VR title. `id:jrouwe-joltphysics`
- **raylib** (library): you want full control with minimal abstraction — from prototypes to shipped small-to-mid games — or want to learn how games actually work. `id:raylib`
- **@pmndrs/upscaler** (library): Use on a WebGPU project that is limited by pixel cost; it has no WebGL fallback. `id:pmndrs-upscaler`
- **@webgamedevkit/audio-engine** (library): Use as a reference for organising game sound events. `id:webgamedevkit-audio-engine`
- **A-Life SDK** (library): characters should keep living while no player is near. `id:eurusik-alife-sdk`
- **ActorSpawningPlugin** (library): you want to spawn actors and content into a running Unreal game from outside. `id:storytold-actorspawningplugin`
- **Advanced Sight** (library): Use for free sight detection in an Unreal project. `id:foos-unreal-advancedsight`
- **AllWeatherJS** (library): Use to give an outdoor game one weather system that drives sky, rain, wind and sound. `id:maxliebscher-allweatherjs`
- **Aniface** (library): Use as a starting point for optional webcam expressions on a player's avatar. `id:alysachan830-aniface`
- **animaJS** (library): Use to study or add animals with richer motion than simple code-drawn shapes. `id:maxliebscher-animajs`
- **BazaarBot** (library): Use as a small reference for prices that follow supply and demand. `id:larsiusprime-bazaarbot`
- **behavior3-ts** (library): designers should edit character behaviour trees visually. `id:codetypess-behavior3-ts`
- **BehaviourTree-AI** (library): one package should cover behaviour trees, utility scoring and state machines. `id:esengine-behaviourtree-ai`
- **boardgame.io** (framework): Use for table and card games inside a larger game. `id:boardgameio-boardgame-io`
- **Box2D** (library): Use for any 2D game needing robust, battle-tested physics. `id:box2d`
- **Bullet Physics** (library): a custom or open engine needs proven 3D physics. `id:bullet3`
- **BVHEcctrl** (library): you need light walking over detailed scenery without a physics engine. `id:pmndrs-bvhecctrl`
- **Defold** (framework): Use for performant small-footprint 2D/3D games, especially targeting mobile and web simultaneously. `id:defold`
- **earthkit** (library): Use in a new WebGPU project only, since it pins much newer three.js versions. `id:romainlg29-earthkit`
- **ecctrl** (library): a React Three Fiber game needs walking, driving or drone-style flight on Rapier. `id:pmndrs-ecctrl`
- **ecctrl-vrm** (library): Use to move custom humanoid avatars in React Three Fiber. `id:norio-ecctrl-vrm`
- **Ensemble** (library): Use to study or script friendships, rivalries and social rules; review the advertising clause in its licence first. `id:ensemble-engine-ensemble`
- **EventCenterPlugin** (library): an Unreal project needs to react to events from outside the engine. `id:storytold-eventcenterplugin`
- **FastNoise2** (library): you need fast procedural noise for terrain, caves or textures and want to design it in a node graph. `id:auburn-fastnoise2`
- **FishNet** (library): a Unity game wants a Mirror alternative with prediction features. `id:fishnet`
- **Fusion** (library): Use to build Roblox menus, shops and HUDs from state. `id:dphfox-fusion`
- **GameNetworkingSockets** (library): Use for native C++ games needing their own transport. `id:gamenetworkingsockets`
- **geckos.io** (library): lost packets should be skipped rather than delay later ones. `id:geckos-io`
- **godot-motion-matching** (library): Use only in Godot when blend trees feel stiff. `id:guilhermegsousa-godot-motion-matching`
- **HeadAudio** (library): live voice needs better mouth shapes than a volume or frequency-band estimate. `id:met4citizen-headaudio`
- **howler.js** (library): Use for hoofbeats, wind, footsteps and music. `id:goldfire-howler-js`
- **inkjs** (library): Use to run ink dialogue scripts in a browser game. `id:y-lohse-inkjs`
- **Kinema** (framework): Use as a working reference for good movement feel, or as a starting point. `id:2600th-kinema`
- **Koota** (library): many animals, riders and items need organised state. `id:pmndrs-koota`
- **LithoSphere** (library): Use to show real or custom map tiles and elevation on a globe. `id:nasa-ammos-lithosphere`
- **Love2D** (framework): Use for 2D prototypes, jams and small complete games when you want to be playing with ideas within minutes. `id:love2d`
- **LXR** (library): Use in an Unreal stealth game where light and shadow should matter; read its own licence first. `id:zurra-lxr`
- **meshoptimizer** (library): 3D models load or render too slowly and you want to compress and reorder meshes, for example with gltfpack. `id:zeux-meshoptimizer`
- **Mirror** (library): Use for Unity multiplayer without per-user SaaS costs or lock-in. `id:mirror-networking`
- **Mistreevous** (library): character decisions in a web game outgrow if statements and need readable, reusable trees. `id:nikkorn-mistreevous`
- **Modular Avatar** (library): Use for swappable clothing in Unity, or to learn how covered skin is masked. `id:bdunderscore-modular-avatar`
- **MotionMatching for Unity** (library): Use only if the game is built in Unity. `id:jlpm22-motionmatching`
- **Neighborly** (library): Use to prototype town histories offline. `id:shijbey-neighborly`
- **Netcode for GameObjects** (library): Use for Unity games that stay with first-party networking. `id:unity-netcode-gameobjects`
- **netfox** (library): Use for Godot games that need prediction and rollback. `id:netfox`
- **NetplayJS** (framework): a small deterministic web game should use rollback. `id:netplayjs`
- **newton-neural** (library): Use for research on learned physics, not yet for a shipped game. `id:newton-physics-newton-neural`
- **nipplejs** (library): the game must be playable on a phone. `id:yoannmoinet-nipplejs`
- **NOSHOT First Person Controller** (library): Use for first-person parkour movement in Godot. `id:godot-noshot-controller`
- **Open Cloth Sim** (library): Use first for moving capes and robes in a browser game. `id:ig-shadow-walker-openclothsim`
- **Open Match** (framework): Use as a reference when designing skill-based matchmaking at scale. `id:open-match`
- **OpenAL Soft** (library): Use for positional/spatial audio in custom engines or games without built-in 3D sound. `id:openal-soft`
- **ozz-animation** (library): a game needs efficient runtime character animation, blending and skinning outside a commercial engine. `id:guillaumeblanc-ozz-animation`
- **PartyKit and PartyServer** (framework): you want one server object per room without running your own machines. `id:partykit`
- **PeerJS** (library): Use for a simple two-player peer-to-peer prototype. `id:peerjs`
- **Perception Package** (library): Use as reading material on sound that goes round corners; no licence file was found. `id:fixer33-perceptionpackage`
- **Phaser** (framework): Use for 2D games that must run in the browser or embed in web pages. `id:phaser`
- **Planetory** (library): Use for a good-looking planet seen from orbit, stored as a small JSON description. `id:oscar-green-planetory`
- **PlanetTech** (library): Use as a reference for planet level of detail and editor design. `id:interstellarjs-planettech`
- **Playroom Kit** (sdk): Use for casual party games or prototypes; not when the server must enforce rules. `id:playroom-kit`
- **ply2d** (library): pixel art should become a turnable pseudo-3D object in a page or game. `id:danielwh2-ply2d`
- **Procedural Planets** (library): you need to design planets visually and show them from space in a web app. `id:zyfou-proceduralplanets`
- **ProfileStore** (library): Use to save player progress without two servers writing the same profile. `id:madstudioroblox-profilestore`
- **PULSE** (library): Use as reading material on NPC personality; no licence file was found, so do not copy its code. `id:gh0stfish-pulse`
- **Questless** (library): Use as a design reference for quests caused by the world. `id:electlive-questless`
- **Recast Navigation** (library): enemies and NPCs must find their way around arbitrary level geometry. `id:recastnavigation-recastnavigation`
- **recast-navigation-js** (library): many creatures must path around terrain and each other. `id:isaac-mason-recast-navigation-js`
- **Runtime Audio Importer** (library): an Unreal game must load audio files that were not packaged with the build. `id:storytold-runtimeaudioimporter`
- **Runtime Files Downloader** (library): an Unreal game needs to fetch files from a server at runtime. `id:storytold-runtimefilesdownloader`
- **SDL** (library): building custom engine technology or needing direct control of windowing, input and audio across platforms. `id:sdl2`
- **SeedOcean** (library): Use to drop a configurable ocean into a scene after testing its frame cost. `id:reed-soul-seedocean`
- **SimpleQBN** (library): lines or quests should appear because of what players have done. `id:videlais-simple-qbn`
- **Snapshot Interpolation** (library): remote players stutter and you want ready-made interpolation. `id:geckos-snapshot-interpolation`
- **Socket.IO** (library): Use for turn-based or casual games that need reconnection more than custom netcode. `id:socket-io`
- **SphereCraft** (library): Use as a reference for a custom WebGPU planet renderer. `id:ai-three-d-spherecraft`
- **Sprite stack engine** (library): you want a lightweight pseudo-3D sprite-stack renderer a chat agent can extend. `id:loktar00-sprite-stack-engine`
- **Steamworks** (sdk): shipping on Steam — required for its platform features beyond basic upload. `id:steamworks`
- **syngen** (library): Use to study synthesised, positioned game sound. `id:nicross-syngen`
- **Talk of the Town** (library): Use as a design reference for town histories and what each person knows. `id:james-owen-ryan-talktown`
- **Talkstate** (library): Use as a reference for free text talk without a paid model; ask the author before reusing code. `id:skorotkiewicz-npc-talkstate`
- **Terrain3D** (library): a Godot 4 game needs large, sculptable terrain without building your own terrain system. `id:tokisangames-terrain3d`
- **The Forge** (framework): you are building a custom AAA-style engine and want a low-level cross-platform renderer to start from. `id:confettifx-the-forge`
- **three-gamepad-controls** (library): Use to add controller support to a three.js game. `id:luckasnix-three-gamepad-controls`
- **three-pathfinding** (library): Use for simple pathfinding over a prepared navmesh. `id:donmccurdy-three-pathfinding`
- **three-player-controller** (library): a plain three.js game needs a player with camera, vehicles and feet that plant on slopes. `id:hh-hang-three-player-controller`
- **three.js Procedural Animals** (library): Use for larger animals seen close up, after testing their frame cost on a phone. `id:majidmanzarpour-threejs-procedural-animals`
- **Three.js Water Free** (library): Use as a second ocean option when you want a small TSL implementation. `id:baditaflorin-threejs-water-free`
- **Trystero** (library): Use for serverless co-op among friends where cheating does not matter. `id:trystero`
- **UE4-OSC** (library): Unreal needs to talk OSC with music or lighting software. `id:storytold-ue4-osc`
- **UnrealZeroMQ** (library): an Unreal project must exchange messages with external processes over ZeroMQ. `id:storytold-unrealzeromq`
- **UtilitAI** (library): a character should choose what to do from needs and surroundings. `id:westonvincze-utility-ai`
- **uWebSockets.js** (library): one server process must hold very many connections. `id:uwebsockets-js`
- **vfx-threejs** (library): Use to play authored effects after reading the licence terms. `id:vfxmake-vfx-threejs`
- **Voxel Tools for Godot** (library): you need Minecraft-style or smooth voxel worlds with digging and building in Godot 4. `id:zylann-godot-voxel`
- **voxelize** (framework): Use for shared block-building worlds. `id:voxelize-voxelize`
- **Wasm-4** (framework): Use for constrained web-native prototypes in Rust, C, Zig, Go or AssemblyScript. `id:wasm-4`
- **Wawa Lipsync** (library): Use to make a 3D or 2D character's mouth follow recorded or live speech in a web app. `id:wass08-wawa-lipsync`
- **wLipSync** (library): Use for browser lip sync that can be calibrated to a particular voice. `id:mrxz-wlipsync`
- **ws** (library): writing your own game protocol on Node.js. `id:websockets-ws`
- **XState** (library): Use to model quest, mission and creature states. `id:statelyai-xstate`
- **Yuka** (library): animals or NPCs should wander, flock, follow or flee. `id:mugen87-yuka`
- **yuka-kit** (library): already on Yuka and needing ready patterns for enemies and routines. `id:jbcom-yuka-kit`

### Apps, platforms, APIs and websites (40) - full detail: [game-development-and-engines/apps-platforms-apis-and-websites.md](game-development-and-engines/apps-platforms-apis-and-websites.md)

- **Agones** (platform): you run many dedicated server processes on a cluster. `id:agones`
- **AI Town** (app): characters should hold open conversations and a model and hosting bill is acceptable. `id:a16z-infra-ai-town`
- **Animouse** (app): walk, run and strafe clips must blend by speed and direction in plain three.js. `id:jango-git-animouse`
- **Blink** (utility): remote events cost too much bandwidth or need typed validation. `id:1axen-blink`
- **Edgegap** (platform): dedicated servers need regional hosting without running a cluster. `id:edgegap`
- **Effekseer** (app): you want to author explosions, magic and other particle effects in an editor and play them in your game. `id:effekseer-effekseer`
- **Fast-Paced Multiplayer** (website): Read first, before writing any netcode. `id:gambetta-fast-paced-multiplayer`
- **FMOD** (platform): audio ambition exceeds engine basics — adaptive scores, bus mixing, audio-engineer workflows. `id:fmod`
- **Foot locking and two-bone IK reference** (app): planted feet slide or legs pop between clips and you want readable code to adapt. `id:mulualem-tekle-ik-test`
- **Gaffer On Games networking** (website): Read when choosing between lockstep, snapshots and state sync. `id:gaffer-on-games-networking`
- **GoNorth** (app): Use to organise many storylines and quests. `id:steffendx-gonorth`
- **itch.io** (platform): Use for friction-free publishing of prototypes and indie games, and for sourcing affordable niche assets. `id:itch-io`
- **Luau Language Server** (utility): Use for autocomplete and type errors when editing Roblox code outside Studio. `id:johnnymorganz-luau-lsp`
- **Material Maker** (app): you need to author tileable PBR textures and materials for a game or 3D scene without Substance. `id:rodzill4-material-maker`
- **mod.io** (platform): a game needs mod support or UGC without building hosting, moderation and distribution infrastructure. `id:mod-io`
- **Patina** (utility): Use to make editable, tileable materials that no free library has. `id:kim2091-patina-toolset`
- **Photon** (platform): multiplayer must work at scale quickly and managed infrastructure beats running your own servers. `id:photon-engine`
- **planet-gen** (utility): Use to render planet textures offline. `id:ra100-planet-gen`
- **Procedural Terrains** (utility): Use to shape landscapes by hand and export them; plugin licences are listed per package. `id:zyfou-proceduralterrains`
- **Quaternius asset packs** (website): the game needs an animated horse, animals or people without modelling them. `id:quaternius-asset-packs`
- **Rapier kinematic character controller example** (app): movement should be fully code-driven for tight feel while Rapier still handles collisions, slopes and steps. `id:doppl3r-kinematic-character-controller-example`
- **Rigmatik** (app): Use to turn a few key poses into a game animation, or to try its free attack clips. `id:rigmatik`
- **Rivet** (platform): each match should be its own stateful actor you can self-host. `id:rivet`
- **Rojo** (utility): the whole project should live in Git or be built in CI, beyond what Script Sync covers. `id:rojo-rbx-rojo`
- **Rokit** (utility): Use so every machine and agent runs the same Rojo, selene and Wally versions. `id:rojo-rbx-rokit`
- **selene** (utility): Use to catch code mistakes before running a Roblox or Lua game. `id:kampfkarren-selene`
- **Simulations (economy designer)** (utility): Use to test an economy's balance before writing it; check AGPL terms before putting its code in a game. `id:zntznt-simulations`
- **Sketchbook** (app): Use as a reading reference for character state design and vehicle enter and exit; it is archived. `id:swift502-sketchbook`
- **Source Multiplayer Networking** (website): Read when tuning hit registration and interpolation delay. `id:valve-source-multiplayer-networking`
- **SpacetimeDB** (platform): game state should live in one database-server; read the license first. `id:spacetimedb`
- **StyLua** (utility): Use to keep agent-written and hand-written Lua consistent. `id:johnnymorganz-stylua`
- **tectonics** (utility): Use to study plate-drawing interfaces; ask before reusing code. `id:kgsherman-tectonics`
- **Third-person controller in a Gaussian splat scene** (app): a character must walk inside a splat capture of a real place. `id:icurtis1-third-person-controller-splat`
- **three-blendtree** (app): only speed-based blending is needed and a full state machine is too much. `id:jmschrack-three-blendtree`
- **three.js animation examples** (app): you need the reference way to blend, layer or retarget clips before adding a library. `id:threejs-official-animation-examples`
- **TIC-80** (app): Use for ultra-fast prototyping, game jams and teaching; constraints force scope discipline. `id:tic-80`
- **Unity** (platform): the team knows C#, needs the asset-store ecosystem, or targets many platforms with one codebase. `id:unity`
- **Unreal Engine** (platform): a project needs a full professional-grade real-time 3D engine for games, virtual production or archviz rather than a lightweight web renderer. `id:unreal-engine`
- **Wally** (utility): Use to install and pin shared Luau packages. `id:upliftgames-wally`
- **World Orogen** (utility): Use to author planet maps; check GPL terms before putting its code in your own product. `id:raguilar011095-world-orogen`

### Models, research and datasets (25) - full detail: [game-development-and-engines/models-research-and-datasets.md](game-development-and-engines/models-research-and-datasets.md)

- **80.lv: cheap visual tricks behind games** (research): an effect is too expensive to simulate. `id:80lv-cheap-visual-tricks`
- **Adobe: The PBR Guide part 2** (research): textures react wrongly to light. `id:adobe-pbr-guide-part-2`
- **AlphaSignal: dream-loop critic loop** (research): an agent's visual work needs an outside judge. `id:alphasignal-dream-loop-writeup`
- **Calibrating Lighting and Materials in Far Cry 3** (research): making textures from your own photos. `id:farcry3-calibration-notes`
- **Codrops: Building efficient Three.js scenes** (research): a good-looking scene runs slowly. `id:codrops-efficient-threejs-scenes`
- **GDC: Inertialization in Gears of War** (research): blends cause mush or foot sliding. `id:gdcvault-inertialization-gears`
- **GDC: Juicing Your Cameras With Math** (research): a camera feels stiff or shake feels random. `id:gdcvault-juicing-cameras`
- **Godot docs: Environment and post-processing** (research): working on visuals in Godot. `id:godot-docs-environment-post`
- **Godot forum: realistic lighting in Godot 4** (research): you need starting numbers for sun colour, energy and fog. `id:godot-forum-realistic-lighting`
- **NeDO (Neural Deformable Optimizer)** (research): Use to study learned cloth simulation; the reference code targets NVIDIA cards. `id:zhojyu-nedo`
- **PBRify Remix** (model): Use to give an old flat colour texture depth and roughness. `id:kim2091-pbrify-remix`
- **Scroll Back: cameras in side-scrollers** (research): designing how a camera follows a player. `id:gamedeveloper-scroll-back-cameras`
- **The Orange Duck: Dead Blending** (research): implementing smooth animation switches in code. `id:theorangeduck-dead-blending`
- **The Technical Art of Uncharted 4** (research): studying how a shipped game layered materials. `id:naughtydog-uncharted4-tech-art`
- **three.js forum: making Three.js look good** (research): an R3F scene looks like old CGI. `id:discourse-threejs-mini-tutorial-look-good`
- **three.js forum: photorealism, light and shadows** (research): planning lighting for a static or semi-static scene. `id:discourse-threejs-photorealism-shadows`
- **three.js forum: why does three.js look so bad** (research): a model looks right in Blender but wrong in Three.js. `id:discourse-threejs-render-comparison`
- **Three.js Journey: Realistic render lesson** (research): a person wants a guided walkthrough. `id:threejs-journey-realistic-render`
- **three.js manual: Color management** (research): colours look washed out or too dark. `id:threejs-manual-color-management`
- **Unity: Making believable visuals** (research): deciding what to do first in a realism pass. `id:unity-believable-visuals-guide`
- **Unreal: Physically based materials** (research): picking believable base colours. `id:epic-pbr-materials-docs`
- **Vibe code a 3D browser game with Claude and Three.js** (research): writing prompts and rules for a coding agent. `id:threejsresources-vibe-code-guide`
- **Wael Yasmina: ultra-realistic scenes in Three.js** (research): setting up image-based lighting for the first time. `id:waelyasmina-ultra-realistic-threejs`
- **web.dev: Slow Roads case study** (research): planning a large outdoor browser world. `id:webdev-slow-roads-case-study`
- **Yellow light and blue shadows** (research): shadows look grey and dead. `id:hargreaves-yellow-light-blue-shadows`

### Learning, examples and other (136) - full detail: [game-development-and-engines/learning-examples-and-other.md](game-development-and-engines/learning-examples-and-other.md)

- **Ability Casting Sandbox** (repository): Use for ultimate abilities. `id:achrefelouafi-abilitycastingthreejs`
- **AnimationTest (HyperJail show)** (example): you want the animation project behind the HyperJail VTuber show. `id:storytold-animationtest`
- **APEX GT** (example): studying a realistic-leaning WebGL racer. `id:sharoofkhan8917-apex-gt`
- **APS: Advanced Perception System** (digital-product): an Unreal Engine project wants ready-made NPC perception; study its public documentation for design ideas otherwise. `id:auragame-aps`
- **aqua-threejs-open** (example): studying interactive water. `id:cybrdelic-aqua-threejs-open`
- **ArcheAge PlayerBots (master)** (repository): studying companion bot behavior, route graphs or server-side NPC control; needs your own matching game client and server. `id:jensheitmann-archeage-playerbots`
- **Asteria** (example): Use to study views across huge scales; confirm the licence before reusing code. `id:adamjsturrock-asteria`
- **Bending Sandbox** (repository): Use as a starting point for elemental powers. `id:achrefelouafi-avatarcastingabilitiesthreejs`
- **Biomes** (repository): Use to study the architecture of a large browser world. `id:ill-inc-biomes-game`
- **BrowserQuest** (repository): Use as a short, readable example of a web MMO. `id:mozilla-browserquest`
- **By The Lee** (repository): Use for reference on wind and sail forces. `id:leeboardtools-bythelee`
- **chidori** (repository): Use to study seal sequences; read only, no licence. `id:abrahamkong-chidori`
- **Cozy Meadow Farm** (repository): Use to study first-person farming, lighting and sound in the browser. `id:max-2004-123-cozy-meadow-farm`
- **Elemental Arena** (repository): Use to see spell effects inside a game loop. `id:waitlens-elemental-arena`
- **Elemental Sandbox (line casting)** (repository): Use for aimed line and area spells. `id:achrefelouafi-linearabiltycastingthreejs`
- **eyeseeyou** (example): comparing eye rendering approaches; shading not inspected. `id:foureveur-eyeseeyou`
- **f1-racer** (example): a simple racing base to make realistic step by step. `id:jatt47508-f1-racer`
- **false-earth** (example): studying a WebGPU outdoor scene in R3F. `id:momentchan-false-earth`
- **FluffyGrass** (example): you want good grass that runs on weak hardware. `id:thebenezer-fluffygrass`
- **folio-2025** (example): studying art direction and performance of a polished web world. `id:brunosimon-folio-2025`
- **frostbitten-hair-webgpu** (example): researching strand hair; far too heavy for game use on weak GPUs. `id:scthe-frostbitten-hair-webgpu`
- **GASDocumentation** (repository): Use to design abilities, costs, cooldowns and status effects. `id:tranek-gasdocumentation`
- **GDQuest third-person controller** (example): Use only if the game is built in Godot. `id:gdquest-demos-godot-4-3d-third-person-controller`
- **Godot demo projects** (example): you need a minimal working example of a Godot effect. `id:godotengine-godot-demo-projects`
- **Godot TPS demo** (repository): studying how a polished scene is lit and built. `id:godotengine-tps-demo`
- **godot-volumetric-cloud-demo** (example): a Godot sky needs real clouds. `id:clayjohn-godot-volumetric-cloud-demo`
- **GodotGrass** (example): a Godot game needs dense grass. `id:2retr0-godotgrass`
- **GodotOceanWaves** (example): a Godot project needs a realistic sea. `id:2retr0-godotoceanwaves`
- **hanashi-graphics-demo** (example): you want to see a Fyrox scene running in the browser. `id:storytold-hanashi-graphics-demo`
- **Hand Cast Ability Sandbox** (repository): Use to study casting from the hand. `id:achrefelouafi-handcastabilitythreejs`
- **Harness Hollow** (repository): Use to study shared-world farming, saving and browser tests for a game. `id:krasimirkralev-harvest-hollow`
- **Harvest Haven** (repository): Use as a small licensed starting point for a browser farm loop. `id:carlomigueldy-harvest-haven`
- **Hearsay** (example): Use to study how rumours travel and weaken between characters. `id:yashgurav002-hearsay`
- **Hollowbrook** (repository): Use to study how many life-game functions fit in a browser game without an engine. `id:wolfxxx-hollowbrook-farming`
- **Hyper-realistic 3D game engine** (repository): studying a from-scratch realistic WebGPU renderer. `id:palych65-hyper-realistic-3d-game-engine`
- **HyperJail** (example): you want an example of a UE5 VTuber show driven by motion capture. `id:storytold-hyperjail`
- **jordglob** (example): Use to study block building on a sphere; ask before reusing code. `id:k1eu-jordglob`
- **Jutsu hand-seal recogniser** (repository): Use for optional webcam gesture casting. `id:parshvcrafts-naruto`
- **Jutsu Hero** (repository): Use to study seal timing; no commercial use. `id:bunkerapps-jutsu-hero`
- **Kaetram** (repository): Use to study MMO systems such as quests and items. `id:kaetram-kaetram-open`
- **last-stop-motel** (example): copying a worker-based breakage setup. `id:cyberdreadx-last-stop-motel`
- **Living World (browser village)** (example): Use as a design reference for needs and daily choices; do not copy code without permission. `id:lochheadr92-living-world`
- **Meadowlight Farm** (repository): Use to study testable game state, saving and replay. `id:0xel1yahu-meadowlight-farm`
- **mmo-engine (justynroberts)** (repository): Use to study server tick, parties and load testing; read only, no licence. `id:justynroberts-mmo-world`
- **Motion-Matching (reference)** (example): Use to understand very fluid movement before building or picking a plugin. `id:orangeduck-motion-matching`
- **nanite-webgpu** (example): studying extreme geometry LOD. `id:scthe-nanite-webgpu`
- **Notblox** (repository): Use to study synced physics and entities in a browser game. `id:iercann-notblox`
- **NPC RAG System** (example): Use as reading material on forgetting curves; no licence file was found, so do not copy its code. `id:olil123-npcragsystem`
- **ocean** (example): you want a simple ocean shader to read; unmaintained. `id:jbouny-ocean`
- **open-water** (example): forking a boat game. `id:bob6664569-open-water`
- **Paraglider Trainer** (repository): Use to study gliding feel; read only, no licence. `id:pawas-shrivastava-paraglider-sim`
- **Parapet** (example): Use to study the movement feel and code of a small browser parkour game. `id:starknightt-parapet`
- **Parkour Game (Godot movement study)** (example): Use only as reading for tuning values; its AGPL license makes copying the code restrictive. `id:dragon-fish-parkour-game`
- **Parkour Template** (example): Use as a starting point or reference for third-person parkour in three.js. `id:virtuanista-parkour-template`
- **physics_rapier_character_controller** (example): you need working source for a Rapier character controller. `id:threejs-example-physics-rapier-character-controller`
- **physics_rapier_vehicle_controller** (example): you need working source for a Rapier vehicle controller. `id:threejs-example-physics-rapier-vehicle-controller`
- **Planet Factory** (example): Use as compact code to learn how plates shape a sphere. `id:aa-blinov-planet-factory`
- **Planet Generator** (example): Use to view as a demo only, since no licence has been chosen. `id:askar-turanazarov-planet-generator`
- **PlanetBuilder** (example): Use as a historical reference for spherical block layouts. `id:svenfrankson-planetbuilder`
- **Procedural World Generation** (example): Use as a source or reference for believable geography and biomes on a planet. `id:davudk-procedural-world-generation`
- **procedural-animation-godot** (example): Use to study how legs of a horse or fox can adapt to ground. `id:thebogdichhd-procedural-animation-godot`
- **procedural-planets** (example): Use as simple starter code for noise-shaped planets. `id:xenoverseup-procedural-planets`
- **Quick_Grass** (example): ground looks bare and you want to study cheap dense grass. `id:simondevyoutube-quick-grass`
- **R3F game template** (repository): starting a React Three Fiber adventure game. `id:jclyons52-game-template`
- **Roblox Game Boilerplate** (repository): Use to start a Roblox game from a structured base after rewriting its author-specific AGENTS.md. `id:frrazer-roblox-game-boilerplate`
- **sketches** (example): looking for a working pattern for a mechanic or effect. `id:isaac-mason-sketches`
- **Solar System Demo** (example): Use as a starting point for round planets you walk and reshape. `id:zylann-solar-system-demo`
- **Splash** (example): comparing fluid rendering approaches. `id:matsuoka-601-splash`
- **spooky-eyeball** (example): making an eye with iris and glossy cornea. `id:dgreenheck-spooky-eyeball`
- **Spring-It-On** (example): animation changes pop or feel stiff and you want the underlying formulas. `id:orangeduck-spring-it-on`
- **Sprite stack animation** (example): you want a worked example of animating stacked-sprite characters, with nothing to install. `id:loktar00-sprite-stack-animation`
- **Storm Passage** (example): studying storm mood and water. `id:heldeneye-storm-passage`
- **storyteller-bevy** (example): you want a small Rust and Bevy experiment to read. `id:storytold-storyteller-bevy`
- **StreamTwo** (example): you want a worked UE project set up for live streaming. `id:storytold-streamtwo`
- **Sunny Acres** (repository): Use as a small, readable example of splitting game rules from drawing. `id:stickn6-sunny-acres`
- **Talons Farm** (repository): Use to study economy, crafting queues and offline timers. `id:muammeryldrm42-farm-game`
- **terra** (example): reading how blade grass follows a heightmap. `id:spacejack-terra`
- **TetSim** (example): something should squash and wobble. `id:zalo-tetsim`
- **three-game-starter** (repository): starting a new plain Three.js game. `id:luckasnix-three-game-starter`
- **three-grass-demo** (example): learning the basic wind-sway shader. `id:james-smyth-three-grass-demo`
- **three-rc** (example): studying how radiance cascades work in a three.js scene. `id:codyjasonbennett-three-rc`
- **three-sails** (repository): Use to study sailing movement. `id:qusaialbonni-three-sails`
- **Three.js ocean simulator + skills** (repository): a game needs a realistic sea with no asset downloads. `id:jesusgalindez-threejs-ocean-simulator-skills`
- **threejs-agent-game-starter** (repository): an agent will build the game and asset compression matters. `id:bandinopla-threejs-agent-game-starter`
- **ThreeJS-Game-Template** (repository): you need a controllable character before graphics work. `id:iwolski99-threejs-game-template`
- **threejs-kit** (repository): you want a decent-looking baseline with perf checks on day one. `id:nuro-finance-threejs-kit`
- **threejs-procedural-planets** (example): building a planet seen from space. `id:dgreenheck-threejs-procedural-planets`
- **threejs-vfx** (repository): Use to pick spell effects for many schools of magic. `id:majidmanzarpour-threejs-vfx`
- **threejs-vr-avatar** (example): feet or hands must reach targets. `id:qmisslin-threejs-vr-avatar`
- **threejs-water** (example): a pool or small water body needs to look clear and responsive. `id:jeantimex-threejs-water`
- **Threejs-WebGPU-IFFT-Ocean** (example): an open sea needs many wave scales on a GPU machine. `id:spiri0-threejs-webgpu-ifft-ocean`
- **ThreeNative** (repository): the same game should ship to web and desktop. `id:threenativehq-threenative-engine`
- **tidewater** (example): you want to see and copy how a whole realistic scene fits together. `id:dgreenheck-tidewater`
- **Tinyplanet** (example): Use as a look reference for small planets; ask before reusing code. `id:lasseastrup-tinyplanet`
- **Ultra Elements** (repository): spell effects must run on phones. `id:humpalumps-ultra-elements`
- **Unreal Engine Skills for Claude Code** (repository): driving Unreal Editor from Claude Code and you want Epic's maintained MCP tool surface instead of community bridges. `id:unreal-engine-skills-for-claude-code`
- **UnrealEngineSkyAtmosphere** (example): porting a fast lookup-table sky to WebGPU. `id:sebh-unrealengineskyatmosphere`
- **Veloren** (repository): Use for design ideas on travel and groups; copying its code requires GPL. `id:veloren-veloren`
- **Voxel Planet** (example): Use as code for exploring a round block world; no block editing was found. `id:bhudiaxyz-voxel-planet`
- **voxel-engine (vigasilva)** (example): Use to study storing only edits on a huge planet. `id:vigasilva-voxel-engine`
- **vrm-game-starter** (repository): starting a third-person game with avatars. `id:norio-vrm-game-starter`
- **wasm-boids** (example): Use as a reference for bird flocks or fish schools. `id:tokachi269-wasm-boids`
- **WaterBall** (example): a stylised water planet or orb. `id:matsuoka-601-waterball`
- **WaterThreeJS** (repository): Use for water worlds and water powers. `id:achrefelouafi-waterthreejs`
- **Wave Riders** (example): forking a racing game on water. `id:developmentation-wave-riders`
- **waves** (example): you want a compact WebGL FFT ocean example. `id:dli-waves`
- **Web Ocean 3D** (example): Use as reference code for sea and island scenes on strong hardware. `id:2600th-web-ocean-3d`
- **webgl-water** (example): learning how heightfield water and caustics are done. `id:evanw-webgl-water`
- **WebGPU Planetary World** (example): Use as a reference for sharing one planet between players. `id:estebanrfp-webgpu-planetary-world`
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
- **webgpu-spring-mesh** (example): learning position-based dynamics in TSL. `id:erik2810-webgpu-spring-mesh`
- **webgpu-water** (example): the project is already on WebGPU and needs pool water. `id:jeantimex-webgpu-water`
- **Wings** (example): Use as reference code for birds that flock and land. `id:dannygelman1-wings`
- **World of ClaudeCraft** (repository): Use to study how to share one rules core between client, server and tests. `id:levy-street-world-of-claudecraft`

