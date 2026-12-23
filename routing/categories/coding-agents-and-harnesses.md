# Category: Coding Agents & Harnesses

Terminal and IDE coding agents, agent harnesses, orchestration and context tools. Start here to pick or upgrade the agent that writes code.

- Entries: 117 | Featured: 16
- Related topics (cross-category, read these too when they match): [`deep-development-and-agent-orchestration`](../topics/deep-development-and-agent-orchestration.md), [`coding-agents-and-skills`](../topics/coding-agents-and-skills.md), [`token-and-cost-management`](../topics/token-and-cost-management.md), [`agent-team-for-devin-3d-pipeline`](../topics/agent-team-for-devin-3d-pipeline.md)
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

- **awesome-agent-orchestration** (collection, CC0-1.0) Maps: curated map of agent orchestration and software-factory tools, to adopt instead of rebuilding _Use when:_ you want a map of agent orchestration tools instead of building your own. <https://github.com/anhermon/awesome-agent-orchestration> `id:anhermon-awesome-agent-orchestration`
- **BMAD-METHOD** (framework) Breakthrough Method for Agile Ai Driven Development _Use when:_ you want a full agile agent team method with analyst, PM, architect and dev roles from PRD to code. <https://github.com/bmad-code-org/BMAD-METHOD> `id:bmad-code-org-bmad-method`
- **cache-tax** (utility, MIT) Keep Claude Code’s prompt cache warm during breaks and show the estimated cost before a cold send. _Use when:_ you want to keep Claude Code's prompt cache warm and see the cost before a break. <https://github.com/karanb192/cache-tax> `id:karanb192-cache-tax`
- **ccusage** (utility) CLI that analyzes local logs to report token usage and cost for Claude Code and other coding agents, run with npx. _Use when:_ you want to see exactly what your coding-agent sessions cost and how many tokens they use. <https://github.com/ccusage/ccusage> `id:ccusage-ccusage`
- **Claude Code dynamic workflows (announcement)** (website) Anthropic's announcement of dynamic workflows: Claude writes orchestration scripts that fan out tens to hundreds of parallel subagents and verify results. The ultracode setting sets xhigh effort and lets Claude decide when to run a workflow. Anthropic warns it can use substantially more tokens, so start on a scoped task. _Use when:_ planning very large Claude Code jobs such as migrations or codebase-wide audits and you want the official behavior and token warning. <https://claude.com/resources/articles/introducing-dynamic-workflows-in-claude-code> `id:claude-code-dynamic-workflows-announcement`
- **Claude-Code-Usage-Monitor** (utility, MIT) Real-time Claude Code usage monitor with predictions and warnings _Use when:_ you want real-time Claude Code usage with predictions and warnings before limits. <https://github.com/Maciek-roboblog/Claude-Code-Usage-Monitor> `id:maciek-roboblog-claude-code-usage-monitor`
- **context-mode** (agent-tool) Free, local plugin that keeps tool output out of your coding agent's context window. Sandbox and SQLite FTS5 search, 99% fewer bytes in context. Works with Claude Code, Codex, Pi, OMP, OpenCode, Gemini CLI, Copilot CLI and 4 more agents. Zero telemetry. _Use when:_ long tool output is flooding your coding agent's context window. <https://github.com/mksglu/context-mode> `id:mksglu-context-mode`
- **Devin CLI configuration file reference** (website) Reference for the Devin CLI config: default model, subagent_model, pinned models, permission mode, permissions and read_config_from imports from Claude Code, Cursor, Codex and others. Windows user config lives in %APPDATA%\devin. _Use when:_ routing models and importing Claude Code skills, rules and MCP servers into Devin CLI. <https://docs.devin.ai/cli/reference/configuration/config-file> `id:devin-cli-configuration-file-reference`
- **Devin CLI subagents** (website) How Devin CLI delegates to foreground and background subagents with their own profiles, permissions and optional model, including custom subagents as markdown files in .devin/agents. Background subagents cannot prompt for permissions, so pre-approve tools. _Use when:_ splitting work across a QA, reviewer or researcher subagent in the local Devin. <https://docs.devin.ai/cli/subagents> `id:devin-cli-subagents`
- **ECC (Everything Claude Code)** (framework, MIT) The agent harness performance optimization system. Skills, instincts, memory, security, and research-first development for Claude Code, Codex, Opencode, Cursor and beyond. _Use when:_ setting up Claude Code, Codex, Cursor or OpenCode with a full ready-made harness of skills, rules, hooks, memory and security checks instead of building one yourself. <https://github.com/affaan-m/ECC> `id:affaan-m-ecc`
- **gemini-cli** (app, Apache-2.0) An open-source AI agent that brings the power of Gemini directly into your terminal. _Use when:_ you want Google's open-source terminal agent as a Claude Code alternative. <https://github.com/google-gemini/gemini-cli> `id:google-gemini-gemini-cli`
- **GodMode (NoobyGains)** (agent-skill, MIT) Engineering discipline for AI coding agents: question the request, verify against current docs, plan, build test-first on the cheapest capable model, review with a second model family, prove it before saying done. One repo for Claude Code, Codex, Antigravity, Cursor, Gemini CLI and OpenCode. _Use when:_ you want an engineering-discipline skill set: question the request, verify against current docs, plan, build test-first on the cheapest capable model, cross-review, then prove it works. <https://github.com/NoobyGains/godmode> `id:noobygains-godmode`
- **OpenSpec** (framework, MIT) Spec-driven development (SDD) for AI coding assistants. _Use when:_ you want lightweight spec-driven development that works across many coding assistants. <https://github.com/Fission-AI/OpenSpec> `id:fission-ai-openspec`
- **parallel-code** (app, MIT) Run Claude Code, Codex, Copilot and other agent CLIs in parallel worktrees, then check what each one did before you merge. _Use when:_ you want to run many agent CLIs in separate worktrees and review each diff before merging. <https://github.com/johannesjo/parallel-code> `id:johannesjo-parallel-code`
- **spec-kit** (framework, MIT) Toolkit to help you get started with SDD or any other process! _Use when:_ you want a structured spec, plan and tasks flow before agents write code. <https://github.com/github/spec-kit> `id:github-spec-kit`
- **ultracode-workflows** (collection) Plugin marketplace of shared Claude Code ultracode multi-agent workflow scripts, with a workflow-authoring skill, a live-progress statusline, an observation UI and validator and diagram tools. _Use when:_ you want ready-made, portable ultracode workflow scripts and a safe way to author new ones for large jobs. <https://github.com/hesreallyhim/ultracode-workflows> `id:hesreallyhim-ultracode-workflows`

## Full list by group (every entry in this category)

Large list (117 entries): every entry is listed below in brief. Open the group file for full descriptions of any candidate.

### Agent skills and collections (24) - full detail: [coding-agents-and-harnesses/agent-skills-and-collections.md](coding-agents-and-harnesses/agent-skills-and-collections.md)

- **awesome-agent-orchestration** (collection): you want a map of agent orchestration tools instead of building your own. `id:anhermon-awesome-agent-orchestration`
- **GodMode (NoobyGains)** (agent-skill): you want an engineering-discipline skill set: question the request, verify against current docs, plan, build test-first on the cheapest capable model, `id:noobygains-godmode`
- **ultracode-workflows** (collection): you want ready-made, portable ultracode workflow scripts and a safe way to author new ones for large jobs. `id:hesreallyhim-ultracode-workflows`
- **awesome-claude-code-mods** (collection): browsing Claude Code mods with notes on what each can access. `id:karanb192-awesome-claude-code-mods`
- **awesome-claude-code-subagents** (collection): you need ready subagent definitions for many development roles. `id:voltagent-awesome-claude-code-subagents`
- **awesome-claude-code-workflows** (collection): you want curated recipes that combine hooks, MCP, skills and agents. `id:ithiria894-awesome-claude-code-workflows`
- **claude-code-hooks** (collection): you want installable hooks for safety, cost control and observability. `id:karanb192-claude-code-hooks`
- **claude-code-orchestrator-kit** (collection): you want a kit of agents for bug fixing and security workflows. `id:maslennikov-ig-claude-code-orchestrator-kit`
- **claude-code-subagents** (collection): you want another large set of production-style subagents. `id:0xfurai-claude-code-subagents`
- **claude-code-workflows** (collection): you want proven Claude Code workflows and configurations. `id:oneredoak-claude-code-workflows`
- **claude-code-workflows** (collection): you want workflows that keep broad exploration focused on the outcome. `id:shinpr-claude-code-workflows`
- **claude-leverage** (agent-skill): you want to make a repo AI-first or refactor a legacy codebase. `id:filip-podstavec-claude-leverage`
- **claude-md-templates** (collection): writing or tightening CLAUDE.md files. `id:abhishekray07-claude-md-templates`
- **claude-workflow-v2** (collection): you want a universal Claude Code workflow plugin with agents, skills and hooks. `id:cloudai-x-claude-workflow-v2`
- **context-engineering-kit** (collection): you want hand-crafted skills that improve agent result quality. `id:neolabhq-context-engineering-kit`
- **GodModeSkill** (agent-skill): you want a multi-model cross-review workflow that plans, implements and fixes bugs under one command. `id:99xagency-godmodeskill`
- **opc** (agent-skill): you want a one-person-company style team in a single Claude Code skill. `id:iamtouchskyer-opc`
- **pro-workflow** (collection): you want a workflow where Claude Code learns from your corrections. `id:rohitg00-pro-workflow`
- **ProjectArchitect** (agent-skill): you want an idea-to-roadmap-to-complete-project workflow for Claude Code. `id:druthulu-projectarchitect`
- **prompt-cache-skills** (agent-skill): you want drop-in prompt-caching fixes for your agent harness. `id:onlyterp-prompt-cache-skills`
- **prp** (collection): you want product requirement prompts and workflows for agentic engineering. `id:wirasm-prp`
- **Rocket Fuel skill** (agent-skill): you want a second model to attack a plan before code is written; needs the Codex CLI and a ChatGPT login. `id:jensheitmann-rocket-fuel-skill`
- **skills-curated** (collection): you want community-vetted Claude Code skills from a security firm. `id:trailofbits-skills-curated`
- **spec_driven_develop** (agent-skill): you want architecture-first planning and task decomposition before coding. `id:zhu1090093659-spec-driven-develop`

### MCP servers and agent tools (5) - full detail: [coding-agents-and-harnesses/mcp-servers-and-agent-tools.md](coding-agents-and-harnesses/mcp-servers-and-agent-tools.md)

- **context-mode** (agent-tool): long tool output is flooding your coding agent's context window. `id:mksglu-context-mode`
- **agent-council** (agent-tool): you want several agents to deliberate on a problem inside Claude Code. `id:team-attention-agent-council`
- **conductor** (agent-tool): you want a context-driven plan-then-build plugin for coding agents. `id:gemini-cli-extensions-conductor`
- **plugin-ultracode** (agent-tool): you want an ultracode-style plugin for the Codex CLI. `id:just-every-plugin-ultracode`
- **spec-workflow-mcp** (agent-tool): you want an MCP server and dashboard for structured spec, design and task approval flows. `id:pimzino-spec-workflow-mcp`

### Frameworks, libraries and SDKs (25) - full detail: [coding-agents-and-harnesses/frameworks-libraries-and-sdks.md](coding-agents-and-harnesses/frameworks-libraries-and-sdks.md)

- **BMAD-METHOD** (framework): you want a full agile agent team method with analyst, PM, architect and dev roles from PRD to code. `id:bmad-code-org-bmad-method`
- **ECC (Everything Claude Code)** (framework): setting up Claude Code, Codex, Cursor or OpenCode with a full ready-made harness of skills, rules, hooks, memory and security checks instead of buildi `id:affaan-m-ecc`
- **OpenSpec** (framework): you want lightweight spec-driven development that works across many coding assistants. `id:fission-ai-openspec`
- **spec-kit** (framework): you want a structured spec, plan and tasks flow before agents write code. `id:github-spec-kit`
- **Aegis** (framework): you want coding agents kept architecture-aware with baseline and drift checks. `id:ganyuanran-aegis`
- **agent-os** (framework): you want to inject your codebase standards into agents and write better specs. `id:buildermethods-agent-os`
- **Archon** (framework): you want YAML-defined agent workflows with one worktree per run. `id:coleam00-archon`
- **ccswarm** (framework): you want repeatable YAML coding flows with quorum review. `id:nwiizo-ccswarm`
- **claude-task-master** (framework): a long project needs an AI task manager that turns a PRD into tracked tasks; licence is MIT with Commons Clause (you may sell products built with it,  `id:eyaltoledano-claude-task-master`
- **Continuous-Claude-v3** (framework): long projects lose context between sessions and you want ledgers and handoffs. `id:parcadei-continuous-claude-v3`
- **deepagents** (framework): you want a batteries-included agent harness with planning and subagents in LangChain. `id:langchain-ai-deepagents`
- **deepseek-harness** (framework): you want DeepSeek's own plugin-based agent harness; read its README for scope. `id:deepseek-ai-deepseek-harness`
- **deer-flow** (framework): you need a long-horizon agent that researches, codes and creates artifacts. `id:bytedance-deer-flow`
- **hermes-agent** (framework): you want a self-hosted agent that keeps learning skills and memory across sessions. `id:nousresearch-hermes-agent`
- **LoopTroop** (framework): you want repo-scale orchestration with council planning and loop recovery. `id:looptroop-ai-looptroop`
- **multi-agent-shogun** (framework): you want a hierarchical multi-agent system for Claude Code over tmux. `id:yohey-w-multi-agent-shogun`
- **oh-my-openagent** (framework): you want a heavy multi-agent orchestration layer for OpenCode-style agents. `id:code-yeongyu-oh-my-openagent`
- **open-dynamic-workflows** (framework): you want open-source script-as-orchestrator dynamic workflows for AI coding agents. `id:suraj1235-open-dynamic-workflows`
- **pi-dynamic-workflows** (framework): you want Claude Code style dynamic workflows with real model routing on the Pi agent. `id:quintinshaw-pi-dynamic-workflows`
- **ralph-loop-agent** (library): you want continuous autonomy built on the AI SDK. `id:vercel-labs-ralph-loop-agent`
- **ruflo** (framework): you need multi-agent swarms coordinated on top of Claude Code. `id:ruvnet-ruflo`
- **spec-kitty** (framework): you want spec-driven development with organizational governance and per-task worktrees. `id:spec-kitty-spec-kitty`
- **SuperClaude_Framework** (framework): you want a command and persona overlay for Claude Code; Claude-specific and heavy, so trial only. `id:superclaude-org-superclaude-framework`
- **SWE-agent** (framework): you want an agent that fixes GitHub issues and a research baseline. `id:swe-agent-swe-agent`
- **zenith** (framework): you need a harness that turns agent tasks into continuous improvement loops. `id:intelligent-internet-zenith`

### Apps, platforms, APIs and websites (57) - full detail: [coding-agents-and-harnesses/apps-platforms-apis-and-websites.md](coding-agents-and-harnesses/apps-platforms-apis-and-websites.md)

- **cache-tax** (utility): you want to keep Claude Code's prompt cache warm and see the cost before a break. `id:karanb192-cache-tax`
- **ccusage** (utility): you want to see exactly what your coding-agent sessions cost and how many tokens they use. `id:ccusage-ccusage`
- **Claude Code dynamic workflows (announcement)** (website): planning very large Claude Code jobs such as migrations or codebase-wide audits and you want the official behavior and token warning. `id:claude-code-dynamic-workflows-announcement`
- **Claude-Code-Usage-Monitor** (utility): you want real-time Claude Code usage with predictions and warnings before limits. `id:maciek-roboblog-claude-code-usage-monitor`
- **Devin CLI configuration file reference** (website): routing models and importing Claude Code skills, rules and MCP servers into Devin CLI. `id:devin-cli-configuration-file-reference`
- **Devin CLI subagents** (website): splitting work across a QA, reviewer or researcher subagent in the local Devin. `id:devin-cli-subagents`
- **gemini-cli** (app): you want Google's open-source terminal agent as a Claude Code alternative. `id:google-gemini-gemini-cli`
- **parallel-code** (app): you want to run many agent CLIs in separate worktrees and review each diff before merging. `id:johannesjo-parallel-code`
- **agent-monitor** (utility): you want traces and token breakdowns for subagents. `id:donvito-agent-monitor`
- **agent-orchestrator** (app): you want to plan, run and supervise many agents from task to merged PR. `id:orchestratorinc-agent-orchestrator`
- **agenticSeek** (app): you want a fully local autonomous agent without paid APIs. `id:fosowl-agenticseek`
- **aider** (app): you want a mature terminal pair-programming agent with a repo map and git integration. `id:aider-ai-aider`
- **claude-code-cache-fix** (utility): resuming sessions costs far more than expected due to a prompt cache problem. `id:cnighswonger-claude-code-cache-fix`
- **claude-code-hooks-multi-agent-observability** (utility): you want real-time monitoring of many Claude Code agents through hook events. `id:disler-claude-code-hooks-multi-agent-observability`
- **claude-code-usage-bar** (utility): you want a status line showing 5-hour and 7-day usage and reset times. `id:leeguooooo-claude-code-usage-bar`
- **Claude-Code-Usage-Monitor** (utility): you want a Windows taskbar widget for usage limits across Claude Code, Codex and Cursor. `id:codezeno-claude-code-usage-monitor`
- **cline** (app): you want an autonomous coding agent inside VS Code with human approval steps. `id:cline-cline`
- **codex** (app): you want OpenAI's official coding agent CLI. `id:openai-codex`
- **codex-orchestrator** (utility): Claude Code should delegate tasks to OpenAI Codex agents through tmux. `id:kingbootoshi-codex-orchestrator`
- **continue** (app): you want an open-source customizable AI assistant for IDEs. `id:continuedev-continue`
- **continuous-claude** (utility): you want Claude Code looping continuously and opening PRs. `id:anandchowdhary-continuous-claude`
- **crush** (app): you want a polished terminal coding agent with many model providers. `id:charmbracelet-crush`
- **Cursor** (platform): you want an AI IDE rather than a terminal agent. `id:cursor`
- **Devin** (platform): you want to delegate whole tickets to a hosted coding agent. `id:devin`
- **Devin advanced capabilities (managed Devins)** (website): a task is code-only and parallelizable; cloud VMs cannot use a local GPU or Blender install. `id:devin-advanced-capabilities-managed-devins`
- **Devin CLI extensibility overview** (website): deciding which Devin CLI extension fits a job. `id:devin-cli-extensibility-overview`
- **Devin CLI permissions** (website): pre-approving safe commands and denying risky ones such as editing artwork or running sudo. `id:devin-cli-permissions`
- **Devin CLI quickstart** (website): setting up or checking what the local Devin agent can do on a Windows PC. `id:devin-cli-quickstart`
- **Devin CLI rules and AGENTS.md** (website): writing the project rules Devin reads at the start of every session. `id:devin-cli-rules-and-agents-md`
- **Devin MCP marketplace and plugins** (website): adding Blender, Playwright or GitHub MCP servers to Devin. `id:devin-mcp-marketplace-and-plugins`
- **Devin MCP server** (website): an agent should start or monitor cloud Devin sessions. `id:devin-mcp-server`
- **Devin playbooks and skills** (website): turning a repeated workflow into a reusable Devin skill. `id:devin-playbooks-and-skills`
- **GitHub Copilot** (platform): your team already works in GitHub and VS Code. `id:github-copilot`
- **Google Antigravity** (platform): you want a free Gemini-based agentic IDE or CLI as an alternative or complement to Claude Code. `id:google-antigravity`
- **goose** (app): you want an extensible local agent that installs, runs and tests code and uses MCP. `id:aaif-goose-goose`
- **helmor** (app): you want a local workbench for multi-agent software development. `id:dohooo-helmor`
- **herdr** (app): you run several coding agents and want one runtime to manage them. `id:herdrdev-herdr`
- **isola** (utility): parallel agents need their own services, ports and databases per worktree. `id:cyucelen-isola`
- **kilocode** (platform): you want an all-in-one open-source agentic engineering platform. `id:kilo-org-kilocode`
- **Lovable** (platform): you want a working web app prototype from a description. `id:lovable`
- **maw** (utility): you want agents run automatically in separate worktrees that merge back. `id:boxabirds-maw`
- **multi-agents** (utility): you want agent teams in isolated worktrees with budgets and a benchmark of team versus solo. `id:bichengwang-multi-agents`
- **open-ralph-wiggum** (utility): you want to run an agent in a Ralph loop from a prompt or prompt file. `id:th0rgal-open-ralph-wiggum`
- **opencode** (app): you want a popular open-source terminal coding agent that is not tied to one vendor. `id:anomalyco-opencode`
- **openinterpreter** (app): you want a coding agent that runs on open models. `id:openinterpreter-openinterpreter`
- **openorchestrator** (app): you want a cockpit that supervises agents across worktrees and warns about file overlaps. `id:gitpcl-openorchestrator`
- **qwen-code** (app): you want a terminal coding agent tuned for Qwen and other open models. `id:qwenlm-qwen-code`
- **ralphex** (utility): you want an extended Ralph loop that executes a written plan autonomously. `id:umputun-ralphex`
- **ribbon** (utility): you want usage left and reset times shown above the Claude Code prompt. `id:robonuggets-ribbon`
- **Roo Code** (app): you want a VS Code agent with role-specific modes. `id:roocodeinc-roo-code`
- **sculptor** (app): you want grounded parallel coding agents in sandboxes. `id:imbue-ai-sculptor`
- **simlock** (utility): parallel agents fight over one simulator or device. `id:callstackincubator-simlock`
- **TCalc** (utility): you want to estimate tokens and pick a model for a repo before running agents. `id:sandesh13fr-tcalc`
- **ultracodex** (utility): you want to run Claude Code workflow scripts unchanged on the OpenAI Codex CLI. `id:yuanpingsong-ultracodex`
- **v0** (platform): you want quick UI components and pages in code. `id:v0`
- **zcf** (utility): you want zero-config setup of Claude Code and Codex workflows. `id:ufomiao-zcf`
- **zoetrope** (utility): you want to watch an agent session as a live flow graph. `id:furkankly-zoetrope`

### Models, research and datasets (1) - full detail: [coding-agents-and-harnesses/models-research-and-datasets.md](coding-agents-and-harnesses/models-research-and-datasets.md)

- **TokenEconomizer** (research): you need to cut coding-agent token costs without touching the model. `id:microsoft-tokeneconomizer`

### Learning, examples and other (5) - full detail: [coding-agents-and-harnesses/learning-examples-and-other.md](coding-agents-and-harnesses/learning-examples-and-other.md)

- **agents-md** (example): you want a drop-in AGENTS.md that makes agents behave like senior engineers. `id:ferroxlabs-agents-md`
- **claude-code-hooks-mastery** (example): learning to control Claude Code with hooks. `id:disler-claude-code-hooks-mastery`
- **claude-code-memory-setup** (example): you want persistent project memory that cuts tokens per session. `id:lucasrosati-claude-code-memory-setup`
- **intent-driven-template** (example): you want a template that combines specs, ADRs, C4 diagrams and Gherkin for architecture-led AI development. `id:intent-driven-dev-intent-driven-template`
- **ralph-loop-quickstart** (example): you want a clean quickstart for running a Ralph loop correctly. `id:coleam00-ralph-loop-quickstart`

