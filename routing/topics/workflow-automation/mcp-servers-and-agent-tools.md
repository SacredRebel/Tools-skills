# Workflow automation and orchestration: MCP servers and agent tools

Full detail for 4 entries. Back to the index: [../workflow-automation.md](../workflow-automation.md)

Shortlist 1-3 per need, then name what you rejected in the TOOL PLAN (see ROUTER.md).

- **n8n-mcp** (agent-tool, MIT) MCP server that lets Claude, ChatGPT, Cursor and other AI assistants operate n8n: debug, edit, validate, test and build workflows on any n8n instance _Use when:_ Claude should build and debug n8n workflows directly. <https://github.com/czlonkowski/n8n-mcp> `id:czlonkowski-n8n-mcp`
- **PINE** (agent-tool, MIT) Reactive harness for agents (npm @pmndre/pine): agents react to stimuli such as watched folders, commands and websites, alongside chat, coding, tasks, memory and orchestration. _Use when:_ you want agents that react to events and file or site changes rather than only waiting for chat prompts. <https://github.com/pmndre/pine> `id:pmndre-pine`
- **plugin-ultracode** (agent-tool) Ultracode plugin for the OpenAI Codex CLI that brings dynamic multi-agent workflows to Codex. _Use when:_ you want an ultracode-style plugin for the Codex CLI. <https://github.com/just-every/plugin-ultracode> `id:just-every-plugin-ultracode`
- **spec-workflow-mcp** (agent-tool, GPL-3.0) A Model Context Protocol (MCP) server that provides structured spec-driven development workflow tools for AI-assisted software development, featuring a real-time web dashboard and VSCode extension for monitoring and managing your project's progress directly in your development environment. _Use when:_ you want an MCP server and dashboard for structured spec, design and task approval flows. <https://github.com/Pimzino/spec-workflow-mcp> `id:pimzino-spec-workflow-mcp`

