# Architecture & Construction: MCP servers and agent tools

Full detail for 5 entries. Back to the index: [../architecture-and-construction.md](../architecture-and-construction.md)

Shortlist 1-3 per need, then name what you rejected in the TOOL PLAN (see ROUTER.md).

- **Revit MCP (Original)** (agent-tool, MIT) Original AI-powered Autodesk Revit modeling MCP integration. The upstream repository is archived. _Use when:_ Connecting an AI assistant to Revit modeling workflows; inspect archived upstream before considering it for a new integration. <https://github.com/mcp-servers-for-revit/revit-mcp> `id:revit-mcp-original`
- **BIMwright RVT MCP** (agent-tool, Apache-2.0) BIMwright AI-native MCP server for Autodesk Revit, with documented support for Revit 2022–2027. _Use when:_ Evaluating a Revit MCP integration for AI-assisted BIM automation; confirm supported Revit version and setup. <https://github.com/bimwright/rvt-mcp> `id:bimwright-rvt-mcp`
- **Horizun Revit MCP** (agent-tool, Apache-2.0) MCP server and add-in that lets an agent read and change a live Revit 2023-2027 model and reads changes back. _Use when:_ Use only if you have Revit on Windows. <https://github.com/HorizunGroup/horizun-revit-mcp> `id:horizungroup-horizun-revit-mcp`
- **idfkit-mcp** (agent-tool, MIT) MCP server that lets an assistant write, validate and simulate EnergyPlus models. _Use when:_ an agent should run energy studies; simulation needs EnergyPlus installed. <https://github.com/idfkit/idfkit-mcp> `id:idfkit-idfkit-mcp`
- **MCP Servers for Revit (Sparx Fork)** (agent-tool, MIT) C# fork of the Revit MCP integration for connecting AI agents with Autodesk Revit workflows. _Use when:_ Exploring a C# MCP bridge for Revit automation and agent-driven BIM editing; compare with other Revit MCP implementations. <https://github.com/mcp-servers-for-revit/mcp-servers-for-revit> `id:mcp-servers-for-revit-sparx-fork`

