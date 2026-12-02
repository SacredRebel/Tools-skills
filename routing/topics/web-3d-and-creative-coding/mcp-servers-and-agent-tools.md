# Web 3D and creative coding: MCP servers and agent tools

Full detail for 5 entries. Back to the index: [../web-3d-and-creative-coding.md](../web-3d-and-creative-coding.md)

Shortlist 1-3 per need, then name what you rejected in the TOOL PLAN (see ROUTER.md).

- **Blender glTF exporter (Khronos)** (agent-tool, Apache-2.0) Official Khronos glTF 2.0 importer and exporter for Blender, the standard way to export a garment as GLB. _Use when:_ exporting a Blender garment to GLB for Shopify and the web. <https://github.com/KhronosGroup/glTF-Blender-IO> `id:khronosgroup-gltf-blender-io`
- **Blender Lab MCP Server (official)** (agent-tool, GPL-3.0) Blender Lab's official MCP server and add-on: a natural-language interface to Blender's Python API with bundled docs, scene summaries, screenshots and code execution. Needs Blender 5.1 or newer; GPL-3.0. _Use when:_ you want the Blender-maintained route to drive Blender from an LLM; it runs generated code unguarded, so isolate it. <https://projects.blender.org/lab/blender_mcp> `id:blender-lab-blender-mcp`
- **Blender MCP** (agent-tool, MIT) Third-party MCP integration for prompt-assisted 3D modelling, scene creation and manipulation in Blender. Not made by the Blender project; the PyPI package is now mcp-for-blender. _Use when:_ you want an AI agent to build or edit Blender scenes through MCP; it is community-made, not official. <https://github.com/ahujasid/blender-mcp> `id:ahujasid-blender-mcp`
- **opensew-2 (Blender clothing add-on)** (agent-tool, GPL-3.0) Free open-source Blender add-on for clothing design: draft flat pattern pieces from a character's measurements, sew them, drape them with Blender's cloth solver and bind the finished garment to the rig. _Use when:_ you want a Blender add-on that drafts flat pattern pieces from a character's measurements, sews them and drapes them on the body. <https://github.com/MarcelloMorettoni/opensew-2> `id:marcellomorettoni-opensew-2`
- **MPFB2 (MakeHuman for Blender)** (agent-tool) MakeHuman plugin for Blender: create and customize human characters inside Blender, useful as a body for clothing fit and drape. _Use when:_ you want to create human bodies for clothing fit inside Blender. <https://github.com/makehumancommunity/mpfb2> `id:makehumancommunity-mpfb2`

