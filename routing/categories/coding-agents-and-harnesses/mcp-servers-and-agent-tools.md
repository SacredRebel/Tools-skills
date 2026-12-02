# Coding Agents & Harnesses: MCP servers and agent tools

Full detail for 5 entries. Back to the index: [../coding-agents-and-harnesses.md](../coding-agents-and-harnesses.md)

Shortlist 1-3 per need, then name what you rejected in the TOOL PLAN (see ROUTER.md).

- **context-mode** (agent-tool) Free, local plugin that keeps tool output out of your coding agent's context window. Sandbox and SQLite FTS5 search, 99% fewer bytes in context. Works with Claude Code, Codex, Pi, OMP, OpenCode, Gemini CLI, Copilot CLI and 4 more agents. Zero telemetry. _Use when:_ long tool output is flooding your coding agent's context window. <https://github.com/mksglu/context-mode> `id:mksglu-context-mode`
- **agent-council** (agent-tool, MIT) Multi-agent collaboration plugin for Claude Code - orchestrate multiple AI agents (Codex CLI, Gemini CLI, etc.) for diverse perspectives _Use when:_ you want several agents to deliberate on a problem inside Claude Code. <https://github.com/team-attention/agent-council> `id:team-attention-agent-council`
- **conductor** (agent-tool, Apache-2.0) A plugin for AI coding agents (Antigravity, Claude Code) enabling Spec-Driven Development to specify, plan, and implement software features. _Use when:_ you want a context-driven plan-then-build plugin for coding agents. <https://github.com/gemini-cli-extensions/conductor> `id:gemini-cli-extensions-conductor`
- **plugin-ultracode** (agent-tool) Ultracode plugin for the OpenAI Codex CLI that brings dynamic multi-agent workflows to Codex. _Use when:_ you want an ultracode-style plugin for the Codex CLI. <https://github.com/just-every/plugin-ultracode> `id:just-every-plugin-ultracode`
- **spec-workflow-mcp** (agent-tool, GPL-3.0) A Model Context Protocol (MCP) server that provides structured spec-driven development workflow tools for AI-assisted software development, featuring a real-time web dashboard and VSCode extension for monitoring and managing your project's progress directly in your development environment. _Use when:_ you want an MCP server and dashboard for structured spec, design and task approval flows. <https://github.com/Pimzino/spec-workflow-mcp> `id:pimzino-spec-workflow-mcp`

