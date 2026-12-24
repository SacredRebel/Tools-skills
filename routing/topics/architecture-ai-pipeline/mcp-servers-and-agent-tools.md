# Architecture AI pipeline: plans to real 3D concepts: MCP servers and agent tools

Full detail for 8 entries. Back to the index: [../architecture-ai-pipeline.md](../architecture-ai-pipeline.md)

Shortlist 1-3 per need, then name what you rejected in the TOOL PLAN (see ROUTER.md).

- **freecad-mcp** (agent-tool, MIT) MCP server that lets an agent create and edit FreeCAD documents and objects through the Model Context Protocol. _Use when:_ an agent should drive FreeCAD through MCP. <https://github.com/neka-nat/freecad-mcp> `id:neka-nat-freecad-mcp`
- **Revit MCP (Original)** (agent-tool, MIT) Original AI-powered Autodesk Revit modeling MCP integration. The upstream repository is archived. _Use when:_ Connecting an AI assistant to Revit modeling workflows; inspect archived upstream before considering it for a new integration. <https://github.com/mcp-servers-for-revit/revit-mcp> `id:revit-mcp-original`
- **Aleph** (agent-tool, MIT) Give satellite imagery, terrain data, buildings, streetview photos to your LLM _Use when:_ you want to give an LLM satellite imagery, terrain and building data of a location. <https://github.com/Belluxx/Aleph> `id:belluxx-aleph`
- **BIMwright RVT MCP** (agent-tool, Apache-2.0) BIMwright AI-native MCP server for Autodesk Revit, with documented support for Revit 2022–2027. _Use when:_ Evaluating a Revit MCP integration for AI-assisted BIM automation; confirm supported Revit version and setup. <https://github.com/bimwright/rvt-mcp> `id:bimwright-rvt-mcp`
- **gis-mcp** (agent-tool, MIT) A Model Context Protocol (MCP) server implementation that connects Large Language Models (LLMs) to GIS operations using GIS libraries, enabling AI assistants to perform geospatial operations and transformations. _Use when:_ you want an MCP server that connects an agent to GIS operations such as buffers, intersections and projections. <https://github.com/mahdin75/gis-mcp> `id:mahdin75-gis-mcp`
- **Horizun Revit MCP** (agent-tool, Apache-2.0) MCP server and add-in that lets an agent read and change a live Revit 2023-2027 model and reads changes back. _Use when:_ Use only if you have Revit on Windows. <https://github.com/HorizunGroup/horizun-revit-mcp> `id:horizungroup-horizun-revit-mcp`
- **MCP Servers for Revit (Sparx Fork)** (agent-tool, MIT) C# fork of the Revit MCP integration for connecting AI agents with Autodesk Revit workflows. _Use when:_ Exploring a C# MCP bridge for Revit automation and agent-driven BIM editing; compare with other Revit MCP implementations. <https://github.com/mcp-servers-for-revit/mcp-servers-for-revit> `id:mcp-servers-for-revit-sparx-fork`
- **open-streetmap-mcp** (agent-tool, MIT) An OpenStreetMap MCP server implementation that enhances LLM capabilities with location-based services and geospatial data. _Use when:_ you want an MCP server giving an agent OpenStreetMap search, geocoding and routing with no paid key. <https://github.com/jagan-shanmugam/open-streetmap-mcp> `id:jagan-shanmugam-open-streetmap-mcp`

