# Game Development & Engines: MCP servers and agent tools

Full detail for 3 entries. Back to the index: [../game-development-and-engines.md](../game-development-and-engines.md)

Shortlist 1-3 per need, then name what you rejected in the TOOL PLAN (see ROUTER.md).

- **godot-mcp** (agent-tool) MCP server that lets Claude and other assistants launch the Godot editor, run projects, capture debug output and manage scenes. _Use when:_ you want an agent to drive Godot directly while building a game. <https://github.com/Coding-Solo/godot-mcp> `id:coding-solo-godot-mcp`
- **Roblox Studio MCP (Chrrxs)** (agent-tool, MIT) Community MCP server that lets a coding agent edit a Roblox place, run Luau in live playtests and collect logs, screenshots and profiler captures. _Use when:_ Studio's built-in MCP server lacks the debugging or profiling tools you need; try it on a test place. <https://github.com/Chrrxs/robloxstudio-mcp> `id:chrrxs-robloxstudio-mcp`
- **UnrealClaude** (agent-tool, MIT) Integrates the Claude Code CLI into the Unreal Engine 5.7 editor with a docked chat panel and built-in UE docs context, and runs an MCP server with 20+ tools so other coding agents can use the editor. _Use when:_ you want Claude working inside the Unreal editor on a UE 5.7 project. <https://github.com/Natfii/UnrealClaude> `id:natfii-unrealclaude`

