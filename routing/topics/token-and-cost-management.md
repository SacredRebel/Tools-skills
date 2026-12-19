# Topic: Token, usage and cost management for coding agents

Usage and cost monitors, status lines, prompt-cache tools, repo maps and token-saving context tools, model routing discipline and guides for staying efficient on large agent runs.

- Entries: 22 across 5 categories
- Categories to also check: [`Coding Agents & Harnesses`](../categories/coding-agents-and-harnesses.md), [`RAG, Memory & Documents`](../categories/rag-memory-and-documents.md), [`Learning & Prompt Engineering`](../categories/learning-and-prompt-engineering.md)
- Router: [ROUTER.md](../ROUTER.md)

## Start here (editor's picks for this topic)

- **ccusage** (utility) CLI that analyzes local logs to report token usage and cost for Claude Code and other coding agents, run with npx. _Use when:_ you want to see exactly what your coding-agent sessions cost and how many tokens they use. <https://github.com/ccusage/ccusage> `id:ccusage-ccusage`
- **Claude-Code-Usage-Monitor** (utility, MIT) Real-time Claude Code usage monitor with predictions and warnings _Use when:_ you want real-time Claude Code usage with predictions and warnings before limits. <https://github.com/Maciek-roboblog/Claude-Code-Usage-Monitor> `id:maciek-roboblog-claude-code-usage-monitor`
- **cache-tax** (utility, MIT) Keep Claude Code’s prompt cache warm during breaks and show the estimated cost before a cold send. _Use when:_ you want to keep Claude Code's prompt cache warm and see the cost before a break. <https://github.com/karanb192/cache-tax> `id:karanb192-cache-tax`
- **Anthropic: effective context engineering for AI agents** (website) Anthropic's engineering post on managing context for agents: keeping it small and high-signal, compaction, notes outside the context window and subagent isolation. _Use when:_ long agent sessions waste tokens or lose track of the goal. <https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents> `id:anthropic-effective-context-engineering-for-ai-agents`
- **RepoMapper** (utility, MIT) A tool to produce a map of a codebase within a git repository. Based entirely on the "Repo Map" functionality in Aider.chat _Use when:_ you want a compact map of a repository so agents read less. <https://github.com/pdavis68/RepoMapper> `id:pdavis68-repomapper`
- **context-mode** (agent-tool) Free, local plugin that keeps tool output out of your coding agent's context window. Sandbox and SQLite FTS5 search, 99% fewer bytes in context. Works with Claude Code, Codex, Pi, OMP, OpenCode, Gemini CLI, Copilot CLI and 4 more agents. Zero telemetry. _Use when:_ long tool output is flooding your coding agent's context window. <https://github.com/mksglu/context-mode> `id:mksglu-context-mode`

Step-by-step guide: [`workflows/deep-development-with-agent-orchestration.md`](../../workflows/deep-development-with-agent-orchestration.md)

**Cautions:** Measure before scaling; cap every autonomous run; dynamic workflows and agent teams use far more tokens than a normal session.

## How to use this file (do not skip)

1. Write down the task as 2-6 needs (for example: caption, animate, render, add sound).
2. Read EVERY group heading below and the full list under each group that could touch a need. Do not stop at the first match; popular tools are not always the best fit.
3. Shortlist 1-3 candidates per need. Prefer entries marked featured in the shortlist, then compare licence, kind, maintenance and fit.
4. Answer with a TOOL PLAN table: need | chosen tool (url) | why it fits | how to use it in this workflow | fallback.
5. Add a line `Considered and rejected:` naming relevant tools you did not pick and why. This proves you read the list.
6. If a need is not covered here, say so and check the related files linked at the top before searching elsewhere.
7. Links are not installed tools. Check licence, security and cost upstream and ask the user before installing, paying or running third-party code.

## Everything tagged for this topic

### Agent skills and collections (1)

- **prompt-cache-skills** (agent-skill) Drop-in prompt-caching fixes for the LLM agent harness you use. Point your AI coding agent at this repo and it ships the patches. _Use when:_ you want drop-in prompt-caching fixes for your agent harness. <https://github.com/OnlyTerp/prompt-cache-skills> `id:onlyterp-prompt-cache-skills`

### MCP servers and agent tools (4)

- **context-mode** (agent-tool) Free, local plugin that keeps tool output out of your coding agent's context window. Sandbox and SQLite FTS5 search, 99% fewer bytes in context. Works with Claude Code, Codex, Pi, OMP, OpenCode, Gemini CLI, Copilot CLI and 4 more agents. Zero telemetry. _Use when:_ long tool output is flooding your coding agent's context window. <https://github.com/mksglu/context-mode> `id:mksglu-context-mode`
- **claude hud** (agent-tool, MIT) A Claude Code plugin that shows what's happening - context usage, active tools, running agents, and todo progress _Use when:_ Display Claude Code context usage, agent progress, tools and active tasks. <https://github.com/jarrodwatts/claude-hud> `id:github-jarrodwatts-claude-hud`
- **repo-context-mcp** (agent-tool, MIT) MCP server: repo map, code search, and token-aware context packs for AI coding agents _Use when:_ agents need token-aware context packs and code search over a repo. <https://github.com/nduc99911/repo-context-mcp> `id:nduc99911-repo-context-mcp`
- **semble** (agent-tool, MIT) Fast and Accurate Code Search for Agents. Uses 99% fewer tokens than grep+read _Use when:_ agents burn tokens grepping code and you want fast accurate search instead. <https://github.com/MinishLab/semble> `id:minishlab-semble`

### Frameworks, libraries and SDKs (1)

- **design.md** (framework, Apache-2.0) A format specification for describing a visual identity to coding agents. DESIGN.md gives agents a persistent, structured understanding of a design system. _Use when:_ you want the format specification for DESIGN.md, a persistent description of colours, type and rules that coding agents read. <https://github.com/google-labs-code/design.md> `id:google-labs-code-design-md`

### Apps, platforms, APIs and websites (14)

- **Anthropic: effective context engineering for AI agents** (website) Anthropic's engineering post on managing context for agents: keeping it small and high-signal, compaction, notes outside the context window and subagent isolation. _Use when:_ long agent sessions waste tokens or lose track of the goal. <https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents> `id:anthropic-effective-context-engineering-for-ai-agents`
- **cache-tax** (utility, MIT) Keep Claude Code’s prompt cache warm during breaks and show the estimated cost before a cold send. _Use when:_ you want to keep Claude Code's prompt cache warm and see the cost before a break. <https://github.com/karanb192/cache-tax> `id:karanb192-cache-tax`
- **ccusage** (utility) CLI that analyzes local logs to report token usage and cost for Claude Code and other coding agents, run with npx. _Use when:_ you want to see exactly what your coding-agent sessions cost and how many tokens they use. <https://github.com/ccusage/ccusage> `id:ccusage-ccusage`
- **Claude Code dynamic workflows (announcement)** (website) Anthropic's announcement of dynamic workflows: Claude writes orchestration scripts that fan out tens to hundreds of parallel subagents and verify results. The ultracode setting sets xhigh effort and lets Claude decide when to run a workflow. Anthropic warns it can use substantially more tokens, so start on a scoped task. _Use when:_ planning very large Claude Code jobs such as migrations or codebase-wide audits and you want the official behavior and token warning. <https://claude.com/resources/articles/introducing-dynamic-workflows-in-claude-code> `id:claude-code-dynamic-workflows-announcement`
- **Claude-Code-Usage-Monitor** (utility, MIT) Real-time Claude Code usage monitor with predictions and warnings _Use when:_ you want real-time Claude Code usage with predictions and warnings before limits. <https://github.com/Maciek-roboblog/Claude-Code-Usage-Monitor> `id:maciek-roboblog-claude-code-usage-monitor`
- **RepoMapper** (utility, MIT) A tool to produce a map of a codebase within a git repository. Based entirely on the "Repo Map" functionality in Aider.chat _Use when:_ you want a compact map of a repository so agents read less. <https://github.com/pdavis68/RepoMapper> `id:pdavis68-repomapper`
- **agent-monitor** (utility) Visualize your Codex and Claude Code subagents. Advanced traces view, tokens breakdown, and cost usage is also supported. _Use when:_ you want traces and token breakdowns for subagents. <https://github.com/donvito/agent-monitor> `id:donvito-agent-monitor`
- **aider** (app, Apache-2.0) aider is AI pair programming in your terminal _Use when:_ you want a mature terminal pair-programming agent with a repo map and git integration. <https://github.com/Aider-AI/aider> `id:aider-ai-aider`
- **claude-code-cache-fix** (utility) Fixes prompt cache regression in Claude Code that causes up to 20x cost increase on resumed sessions _Use when:_ resuming sessions costs far more than expected due to a prompt cache problem. <https://github.com/cnighswonger/claude-code-cache-fix> `id:cnighswonger-claude-code-cache-fix`
- **claude-code-usage-bar** (utility, MIT) Lightweight Claude Code statusLine: 5h/7d rate-limit usage, reset countdowns, model + context window, prompt-cache age — one line, 3 styles × 9 themes, daemon fast-mode _Use when:_ you want a status line showing 5-hour and 7-day usage and reset times. <https://github.com/leeguooooo/claude-code-usage-bar> `id:leeguooooo-claude-code-usage-bar`
- **Claude-Code-Usage-Monitor** (utility, MIT) Windows taskbar widget for Claude Code, Codex, Cursor and more. Track usage limits and reset times. Free and open source. _Use when:_ you want a Windows taskbar widget for usage limits across Claude Code, Codex and Cursor. <https://github.com/CodeZeno/Claude-Code-Usage-Monitor> `id:codezeno-claude-code-usage-monitor`
- **repo-map** (utility, Apache-2.0) Map a repository as a Markdown tree with LLM-written notes on each file. _Use when:_ you want a Markdown tree of a repo with notes on each file. <https://github.com/cyanheads/repo-map> `id:cyanheads-repo-map`
- **ribbon** (utility, MIT) A slim band above your Claude Code prompt: usage left, reset times, and whether the prompt cache is warm or cold. By Jay E | RoboNuggets _Use when:_ you want usage left and reset times shown above the Claude Code prompt. <https://github.com/robonuggets/ribbon> `id:robonuggets-ribbon`
- **TCalc** (utility, MIT) Local-first workspace token calculator and model recommender for coding agents, with repo maps, VS Code, CLI, and MCP. _Use when:_ you want to estimate tokens and pick a model for a repo before running agents. <https://github.com/Sandesh13fr/TCalc> `id:sandesh13fr-tcalc`

### Models, research and datasets (1)

- **TokenEconomizer** (research, MIT) Experience-Driven Black-Box Cost Control for Coding Agents _Use when:_ you need to cut coding-agent token costs without touching the model. <https://github.com/microsoft/TokenEconomizer> `id:microsoft-tokeneconomizer`

### Learning, examples and other (1)

- **claude-code-memory-setup** (example, MIT) Up to 71.5x fewer tokens per session on Claude Code with Obsidian + Graphify. Persistent memory, codebase knowledge graphs, and chat import pipeline. 🇧🇷 PT-BR included. _Use when:_ you want persistent project memory that cuts tokens per session. <https://github.com/lucasrosati/claude-code-memory-setup> `id:lucasrosati-claude-code-memory-setup`

