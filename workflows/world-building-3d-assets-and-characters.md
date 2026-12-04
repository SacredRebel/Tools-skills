# World building, 3D assets, spatial maps, characters and gamified interfaces

For the owner and agents building game worlds, interactive 3D sites, character-driven interfaces and gamified apps. Start from `routing/topics/world-building-3d-assets-and-characters.md`. Every tool named here is in `catalog/tools.json` (categories "Game & World Building" and "3D & Immersive"). Descriptions come from the projects' own repos; nothing here was run end to end, so test each stage on one small asset first. Related pages: `workflows/agent-team-for-devin-3d-pipeline.md`, `workflows/free-3d-garment-preview-to-shopify.md`, `workflows/sacred-geometry-and-spatial-motion-toolkit.md`.

## Short answer
There is no single "world builder". The practical pipeline is: **engine or editor** (the world) + **asset generation** (3D models, splats, textures) + **characters** (rig, animation, avatar) + **maps** (spatial data) + **interface layer** (gamification, NPCs). Pick one tool per layer.

## 1. The world: engines, editors, generators
| Need | Tools |
|---|---|
| Full engine | `godot` (best open default, big add-on scene), `bevy` and `Fyrox` (Rust), `GDevelop` (no-code), `PlayCanvas` and its `editor`, `Babylon.js` with `BabylonJS/Editor` and `react-babylonjs`, `flame` (Flutter), `pyxel` (retro Python) |
| Maps and levels | `tiled`, `ldtk`, `TrenchBroom`, `Pixelorama`, `goxel` (voxels), `Luanti` (voxel worlds) |
| World lore and maps | `Fantasy-Map-Generator` (states, cultures, burgs, export), `isomiddleearth` (isometric builder example) |
| Procedural | `MarkovJunior` (rule-based dungeons and buildings), `TerraForge3D` and `THREE.Terrain` (terrain), `threejs-procedural-dungeon`, `Hyperfy` (editable web worlds), `WorkAdventure` (spatial 2D world with proximity chat) |
| Agent control | `godot-mcp-pro`, `tomyud1/godot-mcp`, `Godot-MCP`, `unreal-mcp`, `Unreal_mcp`, `godogen` (agent skills that build whole Godot games), `awesome-godot` |

## 2. 3D assets
- **Text or image to 3D:** `Hunyuan3D-2` and `2.1` (PBR), `Step1X-3D`, `ComfyUI-3D-Pack`. Check each model licence before commercial use.
- **Scenes:** `MIDI-3D`, `SceneGen`, `FlashWorld`, `NVlabs/sage` and the `Awesome-3D-Scene-Generation` list. Mostly research code.
- **Capture:** `Meshroom` (photogrammetry), `nerfstudio`, `gaussian-splatting` (reference, non-commercial licence), `gsplat`, `LichtFeld-Studio`.
- **Splats on the web:** `supersplat` (edit), `splat-transform` (compress), `spark` (render in three.js).
- **Pipeline and formats:** `glTF` spec, `BlenderTools` (Unreal), `Blenvy` (Bevy), `ll3m` (LLM writes Blender code). Also see the existing Blender MCP and glTF tools in the catalog.

## 3. Characters: rig, avatar, animate
- **Rigging:** `UniRig` (automatic skeletons), `AniGen` (animatable assets), `cc_blender_tools`, `springbones` (secondary motion).
- **Avatars:** `three-vrm`, `UniVRM`, `VRM-Addon-for-Blender`, `dicebear` (generated avatars), `Ready Player Me` animation library, Godot open animation libraries.
- **2D characters:** `inochi-creator`, `live2d-py`, `psd2live`, `Spine` runtimes and the Spine animation skill, `rigby2d`, `mesh-avatar-studio`, `livliv-dev/player`, `live2d-widget`.
- **Motion capture:** `freemocap`, `EasyMocap`, `kalidokit` (webcam to rig in the browser), `mmpose`, `pose2sim`, `SysMocap`, `XR Animator`, `BlendArMocap`.
- **Retargeting:** `blender-animation-retargeting`, `Motion2MixamoRig`, `mixamo-llm-mocap`, `DigiHuman`.
- **Text to motion:** `motion-diffusion-model`, `HY-Motion-1.0`, `kimodo`, `ai4animationpy`, `prompt2rig`, `ossos` (web IK).

## 4. Spatial maps
`maplibre-gl-js` (open vector maps), `deck.gl` (3D geospatial layers), `kepler.gl`, `3DTilesRendererJS` plus the 3D Tiles spec (stream cities in three.js), `PMTiles` (one-file tile hosting), `maputnik` (style editor), `openfreemap`, `BlenderGIS` (real terrain into Blender). `gods-eye-view` is a cinematic globe interface to study. Cesium tools already in the catalog cover full 3D globes.

## 5. Gamified and character interfaces
- **Gamification:** `skills-service` (points, badges), `HabitTrove` (gamified UX reference), `nakama` (leaderboards, matchmaking, chat).
- **NPCs and companions:** `LLMUnity`, `Interactive-LLM-Powered-NPCs`, `Agentshire` (agents as 3D NPCs), `airi` and `Open-LLM-VTuber` (animated companion interfaces).
- **Story and dialogue:** `dialogic` (Godot), `parchment` and `loreline` (interactive fiction).

## Suggested stacks
- **Web 3D world:** three.js or PlayCanvas + glTF assets (Hunyuan3D or Blender) + `three-vrm` avatar + `kalidokit` for live motion + Lenis/GSAP for scroll.
- **Game prototype:** Godot + `godogen` or `godot-mcp-pro` + `tiled`/`ldtk` + Mixamo-style animation libraries.
- **Lore and maps first:** `Fantasy-Map-Generator` -> export -> `maplibre` or Tiled for an explorable version.
- **Capture a real place:** Meshroom or nerfstudio -> `supersplat` clean-up -> `spark` on a web page.

## Cautions
- Many research models and datasets are non-commercial; read each licence before selling output.
- Mixamo and similar character libraries have their own terms; use only assets you may license.
- Disclose AI-generated characters and voices where platforms require it; do not imitate real people or branded characters.
- Generated meshes need clean-up (topology, scale, textures); test in a glTF viewer and set a polygon and texture budget for web.
- Engine MCP servers can edit and run project code; use a copy of the project and version control.
- Check each tool's licence and security upstream; the catalog lists links, not installs.

## Agent hand-off prompt
```
Read https://tools-skills.vercel.app/ROUTER.md, then routing/topics/world-building-3d-assets-and-characters.md and workflows/world-building-3d-assets-and-characters.md in https://github.com/SacredRebel/Tools-skills. I want to build [world / game / interactive 3D site] with [characters, maps, gamified UI]. Give me a TOOL PLAN with one tool per layer: engine or editor, world and map generation, 3D asset generation, character rig and animation, spatial maps, and the interface or gamification layer. For each give the licence, cost, a fallback and a "Considered and rejected" line. Flag non-commercial licences. Make one small vertical slice first (one room or map, one character, one animation) and show me before expanding.
```
