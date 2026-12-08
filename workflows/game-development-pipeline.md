# Game development pipeline — prototype to shipped game

The rail system for game development: every stage from proving the fun to publishing and community. Each stage lists the verdict'd best tool first, then alternatives. Tools are catalog entries — read `catalog/tools.json` by id for URLs, licenses and status.

**Machine-readable sibling:** `pipelines/gamedev.json` carries this rail system as structured data (stages, slots, catalog ids, recipes) for agents that prefer JSON over prose; deployed at `/pipelines/gamedev.json`.

**How new tools land:** every game-dev-adjacent tool added to the catalog should be classifiable into exactly one stage below. Agents adding entries should add the id to the matching slot in `pipelines/gamedev.json` in the same commit.

## Stage 0 — Prototype: prove the fun first

The most important discipline in game dev: days in the prototype stage save months downstream.

| Need | Pick | Notes |
|---|---|---|
| Constrained fast prototyping | `tic-80` | Fantasy consoles force scope discipline. `wasm-4` for wasm languages (Rust/C/Zig), `kitao-pyxel` for Python |
| No-code/beginner iteration | `4ian-gdevelop` | Non-programmers start here; Godot is nearly as fast and scales much further |
| Agent-assisted scaffolding | `donchitos-claude-code-game-studios` / `gamedev-skills-awesome-gamedev-agent-skills` | Skill packs that scaffold whole prototype loops |

## Stage 1 — Engine choice: the load-bearing decision

Everything downstream depends on this. Choose by team skills, target platform and game shape — never fashion. Switching engines mid-project is a near-total rewrite.

| Need | Pick | Notes |
|---|---|---|
| Open general-purpose | `godotengine-godot` (featured) | The default open pick: 2D+3D, MIT, fast iteration, no royalties. `bevyengine-bevy` for Rust control; `luanti-org-luanti` for voxel sandboxes |
| Commercial ecosystem | `unity` / `unreal-engine` | Unity for C# breadth + asset store; Unreal for high-end 3D fidelity |
| Minimal-code control | `raylib` (featured) | C with bindings everywhere, learn how games actually work. `love2d` for Lua 2D; `sdl2` when building custom tech |
| Browser-native | `phaser` (2D) / `playcanvas-engine` / `babylonjs-babylon-js` / `mrdoob-three-js` | Web games remove install friction entirely |
| Lightweight mobile+web | `defold` | Very small builds, Lua |

## Stage 2 — Art and assets: CC0 first, real art after proof

| Need | Pick | Notes |
|---|---|---|
| Free CC0 everything | `kenney-assets` (featured) | Tens of thousands of public-domain assets — placeholder to shipped. `itch-io` asset marketplace as backup |
| 3D hub | `blender` | Modeling, rigging, animation — the same hub as the architecture pipeline; `zeux-meshoptimizer` for runtime optimization |
| Pixel art | `aseprite` | The standard; `orama-interactive-pixelorama` free open alternative |
| Rigged characters fast | `mixamo` (featured) | Free auto-rigging + thousands of mocap animations; `guillaumeblanc-ozz-animation` for runtime playback |
| Procedural materials | `rodzill4-material-maker` | Open node-based material authoring; `quixel-megascans` for scanned realism |

## Stage 3 — World and level building

| Need | Pick | Notes |
|---|---|---|
| Tilemap levels | `deepnight-ldtk` / `mapeditor-tiled` | LDtk modern; Tiled the classic |
| 3D levels | `trenchbroom-trenchbroom` | Quake-style brush editing |
| Terrain at scale | `tokisangames-terrain3d` / `zylann-godot-voxel` | Heightmap vs destructible voxels in Godot |
| Procedural generation | `auburn-fastnoise2` / `mxgmn-markovjunior` / `azgaar-fantasy-map-generator` | Noise systems, pattern generation, fantasy maps |

## Stage 4 — Gameplay systems: never hand-roll physics

| Need | Pick | Notes |
|---|---|---|
| 2D physics | `box2d` | The standard |
| 3D physics | `jrouwe-joltphysics` | Modern performance king; `bullet3` the veteran |
| Pathfinding | `recastnavigation-recastnavigation` | Industry-standard navmesh |
| Narrative/dialogue | `dialogic-godot-dialogic` | Authored branching narrative; `inworld-ai`/`convai` for LLM-driven freeform NPCs |
| Agent-driven engine control | `coding-solo-godot-mcp` / `natfii-unrealclaude` | MCP bridges — approval-gated, review before connecting |

## Stage 5 — Audio

| Need | Pick | Notes |
|---|---|---|
| Embedded playback | `mackron-miniaudio` | Single-file playback/mixing; `openal-soft` for positional 3D |
| Adaptive music | `fmod` | Industry standard, free indie tier |
| SFX assets | `kenney-assets` | CC0 sound packs cover prototype needs |

## Stage 6 — Multiplayer: decide the architecture early

Authoritative-server vs relay shapes the entire codebase — decide before writing netcode-adjacent systems.

| Need | Pick | Notes |
|---|---|---|
| Own authoritative server | `colyseus` (featured) | Node/web games you control; `heroiclabs-nakama` for full backend (auth/social/matches) |
| Unity open netcode | `mirror-networking` | No per-CCU fees |
| Managed SaaS | `photon-engine` | When scale must just work — watch per-CCU economics at success |

## Stage 7 — Polish and juice

The last 10% of work that feels like 50% of perceived quality.

| Need | Pick | Notes |
|---|---|---|
| Shader craft | `shadertoy` | Learn techniques, prototype effects |
| Particles | `effekseer-effekseer` | Open particle editor + engine runtimes |
| Debug UI | `dear-imgui` (featured) | The universal debug interface |
| Optimization | `zeux-meshoptimizer` | Mesh compression, LOD, optimization |

## Stage 8 — Distribution

| Need | Pick | Notes |
|---|---|---|
| First publishing | `itch-io` | Zero friction, instant web builds, community feedback — ship early here |
| PC mainstream | `steamworks` | The ceiling — needs polish, worth it when ready |
| Mods/UGC | `mod-io` | Community content extends game lifetime massively |
| Instant web play | browser engines above | Share a link, not an installer |

## Two curated stack recipes

**Web playable prototype in days:** Phaser/PlayCanvas + Kenney placeholders → iterate on feel → free itch.io browser build. Steps in `pipelines/gamedev.json`.

**Open 3D multiplayer indie stack (no SaaS lock-in):** Godot + Blender + Mixamo → Jolt/Recast/Dialogic systems → Colyseus/Nakama servers you own → Effekseer/Shadertoy polish → itch.io early, Steamworks when ready, mod.io for longevity.

## Cross-cutting rules for agents

1. **glTF is the asset interchange spine** — Blender converts nearly anything; engine importers all speak it.
2. **License awareness** — CC0 safe; CC-BY needs attribution; asset-store licenses usually forbid redistribution outside the purchased project.
3. **MCP bridges need review** — agent-driven engine control executes with editor privileges; approval-gated, audited.
4. **The engine decision is nearly irreversible** — spend a day prototyping in the candidate before committing, not a month discovering the mismatch.
