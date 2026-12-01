# Vectorizing, upscaling and cutting out images: MCP servers and agent tools

Full detail for 2 entries. Back to the index: [../vector-and-image-prep.md](../vector-and-image-prep.md)

Shortlist 1-3 per need, then name what you rejected in the TOOL PLAN (see ROUTER.md).

- **AI Creative Servers (resollo)** (agent-tool, MIT) Self-hosted MCP servers that let AI agents drive GIMP 3 and Inkscape and remove image backgrounds offline with rembg and ONNX. Very new and unstarred. _Use when:_ you want an agent to edit images or SVGs in local GIMP and Inkscape without cloud APIs; vet the code first. <https://github.com/resollo/mcp-servers> `id:resollo-mcp-servers`
- **svgl-mcp-server** (agent-tool, MIT) MCP server for svgl.app, the library of brand SVG logos. _Use when:_ an agent needs official brand logos as SVG. <https://github.com/souravrax/svgl-mcp-server> `id:souravrax-svgl-mcp-server`

