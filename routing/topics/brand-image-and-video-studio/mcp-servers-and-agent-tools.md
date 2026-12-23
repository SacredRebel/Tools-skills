# Brand image and video studio: MCP servers and agent tools

Full detail for 6 entries. Back to the index: [../brand-image-and-video-studio.md](../brand-image-and-video-studio.md)

Shortlist 1-3 per need, then name what you rejected in the TOOL PLAN (see ROUTER.md).

- **kinocut** (agent-tool, Apache-2.0) Guardrailed video editing MCP server for AI agents. FFmpeg, Hyperframes, repurposing tools, Python client, and CLI. Local, fast, free. _Use when:_ an agent should edit video with FFmpeg and HyperFrames through a guardrailed MCP server. <https://github.com/KyaniteLabs/kinocut> `id:kyanitelabs-kinocut`
- **Video Studio Editor** (agent-tool) MCP server plus skill pack that lets Claude Code or Codex watch videos as contact sheets and transcripts, then cut, remove silences, reframe to 9:16, caption, grade and export with FFmpeg, locally and with no cloud keys. _Use when:_ Claude should cut, caption and reformat videos by itself and check its own output. <https://github.com/maowiz/video-studio-editor> `id:maowiz-video-studio-editor`
- **AI Creative Servers (resollo)** (agent-tool, MIT) Self-hosted MCP servers that let AI agents drive GIMP 3 and Inkscape and remove image backgrounds offline with rembg and ONNX. Very new and unstarred. _Use when:_ you want an agent to edit images or SVGs in local GIMP and Inkscape without cloud APIs; vet the code first. <https://github.com/resollo/mcp-servers> `id:resollo-mcp-servers`
- **Bernard Studio** (agent-tool, unknown) Claude Code plugin that walks through making reels, carousels and animated pieces in preset styles from your own footage. _Use when:_ you are on a Mac and want guided social posts from your own footage. <https://github.com/JensHeitmann/bernard-studio> `id:jensheitmann-bernard-studio`
- **ffmpeg-mcp (reels and shorts)** (agent-tool, MIT) FFmpeg MCP server for AI video editing with auto captions and formatting for Instagram Reels, YouTube Shorts and TikTok. _Use when:_ an agent should format and caption vertical videos through MCP. <https://github.com/yubraaj11/ffmpeg-mcp> `id:yubraaj11-ffmpeg-mcp`
- **nanobanana-mcp-server** (agent-tool, MIT) AI image generation MCP server powered by Google Gemini, with smart model selection and 4K output _Use when:_ an agent should generate or edit images with Google's Gemini image models through MCP. <https://github.com/zhongweili/nanobanana-mcp-server> `id:zhongweili-nanobanana-mcp-server`

