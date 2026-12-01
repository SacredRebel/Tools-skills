# Category: Coding Agents & Harnesses

Terminal and IDE coding agents, agent harnesses, orchestration and context tools. Start here to pick or upgrade the agent that writes code.

- Entries: 22 | Featured: 2
- Related topics (cross-category, read these too when they match): [`coding-agents-and-skills`](../topics/coding-agents-and-skills.md)
- Router: [ROUTER.md](../ROUTER.md)

## How to use this file (do not skip)

1. Write down the task as 2-6 needs (for example: caption, animate, render, add sound).
2. Read EVERY group heading below and the full list under each group that could touch a need. Do not stop at the first match; popular tools are not always the best fit.
3. Shortlist 1-3 candidates per need. Prefer entries marked featured in the shortlist, then compare licence, kind, maintenance and fit.
4. Answer with a TOOL PLAN table: need | chosen tool (url) | why it fits | how to use it in this workflow | fallback.
5. Add a line `Considered and rejected:` naming relevant tools you did not pick and why. This proves you read the list.
6. If a need is not covered here, say so and check the related files linked at the top before searching elsewhere.
7. Links are not installed tools. Check licence, security and cost upstream and ask the user before installing, paying or running third-party code.

## Shortlist: featured picks (read first)

- **ECC (Everything Claude Code)** (framework, MIT) The agent harness performance optimization system. Skills, instincts, memory, security, and research-first development for Claude Code, Codex, Opencode, Cursor and beyond. _Use when:_ setting up Claude Code, Codex, Cursor or OpenCode with a full ready-made harness of skills, rules, hooks, memory and security checks instead of building one yourself. <https://github.com/affaan-m/ECC> `id:affaan-m-ecc`
- **gemini-cli** (app, Apache-2.0) An open-source AI agent that brings the power of Gemini directly into your terminal. _Use when:_ you want Google's open-source terminal agent as a Claude Code alternative. <https://github.com/google-gemini/gemini-cli> `id:google-gemini-gemini-cli`

## Full list by group (every entry in this category)

### MCP servers and agent tools (1)

- **context-mode** (agent-tool) Free, local plugin that keeps tool output out of your coding agent's context window. Sandbox and SQLite FTS5 search, 99% fewer bytes in context. Works with Claude Code, Codex, Pi, OMP, OpenCode, Gemini CLI, Copilot CLI and 4 more agents. Zero telemetry. _Use when:_ long tool output is flooding your coding agent's context window. <https://github.com/mksglu/context-mode> `id:mksglu-context-mode`

### Frameworks, libraries and SDKs (7)

- **ECC (Everything Claude Code)** (framework, MIT) The agent harness performance optimization system. Skills, instincts, memory, security, and research-first development for Claude Code, Codex, Opencode, Cursor and beyond. _Use when:_ setting up Claude Code, Codex, Cursor or OpenCode with a full ready-made harness of skills, rules, hooks, memory and security checks instead of building one yourself. <https://github.com/affaan-m/ECC> `id:affaan-m-ecc`
- **deepagents** (framework, MIT) Batteries-included agent harness on LangChain with planning, subagents and a file system for long tasks. _Use when:_ you want a batteries-included agent harness with planning and subagents in LangChain. <https://github.com/langchain-ai/deepagents> `id:langchain-ai-deepagents`
- **deepseek-harness** (framework, MIT) DeepSeek's plugin-based agent harness: everything in it is a plugin. Very popular; read its README for scope and safety model. _Use when:_ you want DeepSeek's own plugin-based agent harness; read its README for scope. <https://github.com/deepseek-ai/deepseek-harness> `id:deepseek-ai-deepseek-harness`
- **deer-flow** (framework, MIT) An open-source long-horizon SuperAgent harness that researches, codes, and creates. With the help of sandboxes, memories, tools, skill, subagents and message gateway, it handles different levels of tasks that could take minutes to hours. _Use when:_ you need a long-horizon agent that researches, codes and creates artifacts. <https://github.com/bytedance/deer-flow> `id:bytedance-deer-flow`
- **hermes-agent** (framework, MIT) Open-source self-hosted agent from Nous Research that learns skills and keeps memory across sessions as you use it. _Use when:_ you want a self-hosted agent that keeps learning skills and memory across sessions. <https://github.com/NousResearch/hermes-agent> `id:nousresearch-hermes-agent`
- **oh-my-openagent** (framework) OmO: Just type "mass ulw" keyword with your prompt. Now you are the master of graph engineering. _Use when:_ you want a heavy multi-agent orchestration layer for OpenCode-style agents. <https://github.com/code-yeongyu/oh-my-openagent> `id:code-yeongyu-oh-my-openagent`
- **ruflo** (framework, MIT) The original agent harness. Deploy intelligent multi-player swarms, coordinate autonomous workflows, and build conversational AI systems. Features adaptive memory, self-learning intelligence, federation, vector RAG integration, and native Claude Code / Codex / Hermes and many more Integrated _Use when:_ you need multi-agent swarms coordinated on top of Claude Code. <https://github.com/ruvnet/ruflo> `id:ruvnet-ruflo`

### Apps, platforms, APIs and websites (13)

- **gemini-cli** (app, Apache-2.0) An open-source AI agent that brings the power of Gemini directly into your terminal. _Use when:_ you want Google's open-source terminal agent as a Claude Code alternative. <https://github.com/google-gemini/gemini-cli> `id:google-gemini-gemini-cli`
- **agent-orchestrator** (app, Apache-2.0) Plan, run and supervise fleets of agents from task to merged PR. Desktop (macOS, Windows, Linux) + iPhone & Android apps. Supports Claude Code, Codex & 35+ coding agents. _Use when:_ you want to plan, run and supervise many agents from task to merged PR. <https://github.com/OrchestratorInc/agent-orchestrator> `id:orchestratorinc-agent-orchestrator`
- **agenticSeek** (app, GPL-3.0) Fully Local Manus AI. No APIs, No $200 monthly bills. Enjoy an autonomous agent that thinks, browses the web, and code for the sole cost of electricity. _Use when:_ you want a fully local autonomous agent without paid APIs. <https://github.com/Fosowl/agenticSeek> `id:fosowl-agenticseek`
- **crush** (app) Terminal coding agent from Charm with a polished TUI and support for many model providers. _Use when:_ you want a polished terminal coding agent with many model providers. <https://github.com/charmbracelet/crush> `id:charmbracelet-crush`
- **Cursor** (platform) AI-first code editor with agent mode. _Use when:_ you want an AI IDE rather than a terminal agent. <https://cursor.com/> `id:cursor`
- **Devin** (platform) Cognition's autonomous AI software engineer product. _Use when:_ you want to delegate whole tickets to a hosted coding agent. <https://devin.ai/> `id:devin`
- **GitHub Copilot** (platform) Documentation for GitHub Copilot, GitHub's AI coding assistant and agent. _Use when:_ your team already works in GitHub and VS Code. <https://docs.github.com/copilot> `id:github-copilot`
- **goose** (app, Apache-2.0) an open source, extensible AI agent that goes beyond code suggestions - install, execute, edit, and test with any LLM _Use when:_ you want an extensible local agent that installs, runs and tests code and uses MCP. <https://github.com/aaif-goose/goose> `id:aaif-goose-goose`
- **herdr** (app, Apache-2.0) Runtime for running and managing several coding agents side by side. _Use when:_ you run several coding agents and want one runtime to manage them. <https://github.com/herdrdev/herdr> `id:herdrdev-herdr`
- **Lovable** (platform) AI app builder that generates full-stack web apps from prompts. _Use when:_ you want a working web app prototype from a description. <https://lovable.dev/> `id:lovable`
- **openinterpreter** (app, Apache-2.0) A coding agent for open models like Kimi K3.1 and GLM 5.3 _Use when:_ you want a coding agent that runs on open models. <https://github.com/openinterpreter/openinterpreter> `id:openinterpreter-openinterpreter`
- **qwen-code** (app, Apache-2.0) An open-source AI coding agent that lives in your terminal. _Use when:_ you want a terminal coding agent tuned for Qwen and other open models. <https://github.com/QwenLM/qwen-code> `id:qwenlm-qwen-code`
- **v0** (platform) Vercel's AI tool that generates React and Tailwind UI from prompts. _Use when:_ you want quick UI components and pages in code. <https://v0.dev/> `id:v0`

### Models, research and datasets (1)

- **TokenEconomizer** (research, MIT) Experience-Driven Black-Box Cost Control for Coding Agents _Use when:_ you need to cut coding-agent token costs without touching the model. <https://github.com/microsoft/TokenEconomizer> `id:microsoft-tokeneconomizer`

