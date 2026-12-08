# Game development pipeline: prototype to shipped game: MCP servers and agent tools

Full detail for 7 entries. Back to the index: [../game-development-pipeline.md](../game-development-pipeline.md)

Shortlist 1-3 per need, then name what you rejected in the TOOL PLAN (see ROUTER.md).

- **Blender Lab MCP Server (official)** (agent-tool, GPL-3.0) Blender Lab's official MCP server and add-on: a natural-language interface to Blender's Python API with bundled docs, scene summaries, screenshots and code execution. Needs Blender 5.1 or newer; GPL-3.0. _Use when:_ you want the Blender-maintained route to drive Blender from an LLM; it runs generated code unguarded, so isolate it. <https://projects.blender.org/lab/blender_mcp> `id:blender-lab-blender-mcp`
- **godot-mcp** (agent-tool) MCP server that lets Claude and other assistants launch the Godot editor, run projects, capture debug output and manage scenes. _Use when:_ you want an agent to drive Godot directly while building a game. <https://github.com/Coding-Solo/godot-mcp> `id:coding-solo-godot-mcp`
- **After Effects MCP** (agent-tool, MIT) MCP server for Adobe After Effects: remote control of compositions, text, shapes and more. Needs a licensed After Effects install. _Use when:_ an agent should script After Effects projects. <https://github.com/Dakkshin/after-effects-mcp> `id:dakkshin-after-effects-mcp`
- **Cesium ion MCP server** (agent-tool) Cesium's hosted MCP server (OAuth sign-in): an agent can search your ion assets, upload data for tiling, label assets and check tiling status, then wire assets into a CesiumJS viewer. _Use when:_ an agent builds a CesiumJS globe and should find, upload and check 3D Tiles and terrain assets in your Cesium ion account itself. <https://cesium.com/learn/ion/mcp> `id:cesium-ion-mcp-server`
- **godot-mcp** (agent-tool, MIT) MCP Server and Godot Plugin for AI-assisted game development _Use when:_ you want an MCP server plus Godot plugin for AI-assisted game development. <https://github.com/tomyud1/godot-mcp> `id:tomyud1-godot-mcp`
- **Godot-MCP** (agent-tool, MIT) An MCP for Godot that lets you create and edit games in the Godot game engine with tools like Claude _Use when:_ you want an MCP that lets an assistant create and edit Godot game projects. <https://github.com/ee0pdt/Godot-MCP> `id:ee0pdt-godot-mcp`
- **godot-mcp-pro** (agent-tool) 162 MCP tools for AI-powered Godot 4 development. Scene, animation, 3D, physics, particles, audio, shader, input simulation, runtime analysis, navigation, testing & more. $15 one-time. _Use when:_ you want an agent to drive Godot 4 (scenes, animation, 3D) through 160+ MCP tools. <https://github.com/youichi-uda/godot-mcp-pro> `id:youichi-uda-godot-mcp-pro`

