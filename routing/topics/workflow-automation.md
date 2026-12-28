# Topic: Workflow automation and orchestration

Visual and code workflow engines, app connectors, automation templates and durable job runners.

- Entries: 79 across 17 categories
- Categories to also check: [`Workflow Automation`](../categories/workflow-automation.md), [`AI Agents & Skills`](../categories/ai-agents-and-skills.md)
- Router: [ROUTER.md](../ROUTER.md)

## Start here (editor's picks for this topic)

- **n8n** (platform) Fair-code workflow automation platform with native AI capabilities. Combine visual building with custom code, self-host or cloud, 400+ integrations. _Use when:_ you want visual workflow automation with native AI nodes you can self-host. <https://github.com/n8n-io/n8n> `id:n8n-io-n8n`
- **Dify** (platform) Open-source platform for building production AI apps and agent workflows with a visual interface, RAG, model management and deployment. _Use when:_ you want a self-hosted visual builder for LLM apps and agents. <https://github.com/langgenius/dify> `id:langgenius-dify`
- **activepieces** (platform) AI Agents & MCPs & AI Workflow Automation • (~400 MCP servers for AI agents) • AI Automation / AI Agent with MCPs • AI Workflows & AI Agents • MCPs for AI Agents _Use when:_ you want Zapier-style automation with hundreds of MCP servers. <https://github.com/activepieces/activepieces> `id:activepieces-activepieces`
- **composio** (platform, MIT) Composio powers 1000+ toolkits, tool search, context management, authentication, and a sandboxed workbench to help you build AI agents that turn intent into action. _Use when:_ agents need 1000+ app integrations with managed auth. <https://github.com/ComposioHQ/composio> `id:composiohq-composio`
- **temporal** (platform, MIT) Durable execution platform: workflows and activities that survive crashes and retry automatically, used to run long-lived jobs and agents reliably. _Use when:_ long-running jobs and agents must survive failures. <https://github.com/temporalio/temporal> `id:temporalio-temporal`

## How to use this file (do not skip)

1. Write down the task as 2-6 needs (for example: caption, animate, render, add sound).
2. Read EVERY group heading below and the full list under each group that could touch a need. Do not stop at the first match; popular tools are not always the best fit.
3. Shortlist 1-3 candidates per need. Prefer entries marked featured in the shortlist, then compare licence, kind, maintenance and fit.
4. Answer with a TOOL PLAN table: need | chosen tool (url) | why it fits | how to use it in this workflow | fallback.
5. Add a line `Considered and rejected:` naming relevant tools you did not pick and why. This proves you read the list.
6. If a need is not covered here, say so and check the related files linked at the top before searching elsewhere.
7. Links are not installed tools. Check licence, security and cost upstream and ask the user before installing, paying or running third-party code.

## Everything tagged for this topic

Large list (79 entries): every entry is listed below in brief. Open the group file for full descriptions of any candidate.

### Agent skills and collections (19) - full detail: [workflow-automation/agent-skills-and-collections.md](workflow-automation/agent-skills-and-collections.md)

- **awesome-agent-orchestration** (collection): you want a map of agent orchestration tools instead of building your own. `id:anhermon-awesome-agent-orchestration`
- **GodMode (NoobyGains)** (agent-skill): you want an engineering-discipline skill set: question the request, verify against current docs, plan, build test-first on the cheapest capable model, `id:noobygains-godmode`
- **ultracode-workflows** (collection): you want ready-made, portable ultracode workflow scripts and a safe way to author new ones for large jobs. `id:hesreallyhim-ultracode-workflows`
- **Architecture Grind Skills** (collection): assembling architecture-specific agent skills for documentation and design-development tasks. `id:thearchitecturegrind-ag-skills`
- **awesome-claude-code-workflows** (collection): you want curated recipes that combine hooks, MCP, skills and agents. `id:ithiria894-awesome-claude-code-workflows`
- **awesome-n8n-templates** (collection): you want ready n8n workflows to copy. `id:enescingoz-awesome-n8n-templates`
- **claude-ai-music-skills** (agent-skill): you want a human plus AI music production workflow with skills and templates for Suno. `id:bitwize-music-studio-claude-ai-music-skills`
- **claude-code-workflows** (collection): you want proven Claude Code workflows and configurations. `id:oneredoak-claude-code-workflows`
- **claude-code-workflows** (collection): you want workflows that keep broad exploration focused on the outcome. `id:shinpr-claude-code-workflows`
- **ComfyUI_examples** (collection): learning ComfyUI by loading official example workflows. `id:comfyanonymous-comfyui-examples`
- **comfyui-workflow-skill** (agent-skill): an agent should turn a plain-language request into a ComfyUI workflow. `id:lingyichen-ai-comfyui-workflow-skill`
- **Everything Claude Code** (agent-skill): you want one installable setup of skills, agents and commands that enforces plan, test and review steps in Claude Code. `id:affaan-m-everything-claude-code`
- **GodModeSkill** (agent-skill): you want a multi-model cross-review workflow that plans, implements and fixes bugs under one command. `id:99xagency-godmodeskill`
- **gstack** (agent-skill): Use opinionated role-based agent workflows for planning, design, code review and release management. `id:github-garrytan-gstack`
- **n8n-skills** (agent-skill): Claude Code should build correct n8n workflows. `id:czlonkowski-n8n-skills`
- **opc** (agent-skill): you want a one-person-company style team in a single Claude Code skill. `id:iamtouchskyer-opc`
- **pro-workflow** (collection): you want a workflow where Claude Code learns from your corrections. `id:rohitg00-pro-workflow`
- **ProjectArchitect** (agent-skill): you want an idea-to-roadmap-to-complete-project workflow for Claude Code. `id:druthulu-projectarchitect`
- **prp** (collection): you want product requirement prompts and workflows for agentic engineering. `id:wirasm-prp`

### MCP servers and agent tools (4) - full detail: [workflow-automation/mcp-servers-and-agent-tools.md](workflow-automation/mcp-servers-and-agent-tools.md)

- **n8n-mcp** (agent-tool): Claude should build and debug n8n workflows directly. `id:czlonkowski-n8n-mcp`
- **PINE** (agent-tool): you want agents that react to events and file or site changes rather than only waiting for chat prompts. `id:pmndre-pine`
- **plugin-ultracode** (agent-tool): you want an ultracode-style plugin for the Codex CLI. `id:just-every-plugin-ultracode`
- **spec-workflow-mcp** (agent-tool): you want an MCP server and dashboard for structured spec, design and task approval flows. `id:pimzino-spec-workflow-mcp`

### Frameworks, libraries and SDKs (14) - full detail: [workflow-automation/frameworks-libraries-and-sdks.md](workflow-automation/frameworks-libraries-and-sdks.md)

- **CrewAI** (framework): a task is best split among specialised agents with defined roles. `id:crewaiinc-crewai`
- **LangGraph** (framework): an agent workflow needs explicit control flow, state and recovery. `id:langchain-ai-langgraph`
- **Archon** (framework): you want YAML-defined agent workflows with one worktree per run. `id:coleam00-archon`
- **ccswarm** (framework): you want repeatable YAML coding flows with quorum review. `id:nwiizo-ccswarm`
- **flowgram.ai** (framework): embedding a visual workflow editor in your product. `id:bytedance-flowgram-ai`
- **haystack** (framework): building production RAG and agent pipelines. `id:deepset-ai-haystack`
- **langchain** (framework): building LLM apps with a large integration ecosystem. `id:langchain-ai-langchain`
- **LoopTroop** (framework): you want repo-scale orchestration with council planning and loop recovery. `id:looptroop-ai-looptroop`
- **mastra** (framework): building agents and workflows in TypeScript. `id:mastra-ai-mastra`
- **mcp-agent** (framework): composing agents from MCP servers with simple workflow patterns. `id:lastmile-ai-mcp-agent`
- **oh-my-openagent** (framework): you want a heavy multi-agent orchestration layer for OpenCode-style agents. `id:code-yeongyu-oh-my-openagent`
- **open-dynamic-workflows** (framework): you want open-source script-as-orchestrator dynamic workflows for AI coding agents. `id:suraj1235-open-dynamic-workflows`
- **ruflo** (framework): you need multi-agent swarms coordinated on top of Claude Code. `id:ruvnet-ruflo`
- **swarms** (framework): you need multi-agent orchestration patterns in Python. `id:kyegomez-swarms`

### Apps, platforms, APIs and websites (36) - full detail: [workflow-automation/apps-platforms-apis-and-websites.md](workflow-automation/apps-platforms-apis-and-websites.md)

- **activepieces** (platform): you want Zapier-style automation with hundreds of MCP servers. `id:activepieces-activepieces`
- **airflow** (platform): scheduling and monitoring batch data pipelines. `id:apache-airflow`
- **ComfyUI** (app): you want a node-based pipeline for image and video diffusion models with an API. `id:comfy-org-comfyui`
- **composio** (platform): agents need 1000+ app integrations with managed auth. `id:composiohq-composio`
- **conductor** (platform): you need durable event-driven workflow orchestration. `id:conductor-oss-conductor`
- **dagster** (platform): orchestrating data pipelines and assets. `id:dagster-io-dagster`
- **Dify** (platform): you want a self-hosted visual builder for LLM apps and agents. `id:langgenius-dify`
- **n8n** (platform): you want visual workflow automation with native AI nodes you can self-host. `id:n8n-io-n8n`
- **skyvern** (platform): automating browser workflows on sites with no API. `id:skyvern-ai-skyvern`
- **temporal** (platform): long-running jobs and agents must survive failures. `id:temporalio-temporal`
- **trigger.dev** (platform): you deploy durable background jobs and AI agents in TypeScript. `id:triggerdotdev-trigger-dev`
- **Agent orchestration for software teams (Replicas)** (website): choosing how to delegate work across many agents. `id:agent-orchestration-for-software-teams-replicas`
- **agent-orchestrator** (app): you want to plan, run and supervise many agents from task to merged PR. `id:orchestratorinc-agent-orchestrator`
- **Agents Office** (app): you want a spatial visual dashboard for a fleet of headless coding agents - watching agents work in a 3D office instead of reading terminal logs. `id:ajsahni-agents-office`
- **Agones** (platform): you run many dedicated server processes on a cluster. `id:agones`
- **AI clipping ComfyUI nodes** (utility): your video pipeline already lives in ComfyUI. `id:anil-matcha-ai-clipping-comfyui`
- **Airtable** (platform): a team needs a hosted no-code database; github-gristlabs-grist-core is the self-hosted alternative. `id:airtable`
- **Anthropic: building effective agents** (website): architecting multi-agent systems and deciding between workflows and autonomous agents. `id:anthropic-building-effective-agents`
- **Asana** (platform): a team needs hosted project and task management; consider opf-openproject or appflowy-io-appflowy as self-hosted alternatives. `id:asana`
- **AutoGPT** (platform): you want the original autonomous-agent platform to build or study. `id:significant-gravitas-autogpt`
- **Blenvy** (utility): you want a Blender-to-Bevy level and component workflow. `id:kaosat-dev-blenvy`
- **Caimera help center: what is Caimera** (website): you want a map of what each Caimera tool does before choosing one. `id:caimera-what-is`
- **ComfyUI-to-Python-Extension** (utility): you want to turn a ComfyUI workflow into a Python script for batch runs. `id:pydn-comfyui-to-python-extension`
- **Craft Common Actions** (utility): you want a worked example of shared release pipelines for a family of native apps. `id:storytold-craft-common-actions`
- **Creago** (platform): generating short styled videos with coding agents and you want a proven library of viral-video-derived style prompts. `id:creago`
- **Gumloop** (platform): you want drag-and-drop AI workflows. `id:gumloop`
- **herdr** (app): you run several coding agents and want one runtime to manage them. `id:herdrdev-herdr`
- **InfiniBot** (platform): you want a self-hosted always-on agent team that runs on the AI subscriptions you already pay for (or free local models) with spatial visualization of `id:mryungceo-infinibot-os`
- **Make** (platform): you want visual, branching workflows across SaaS apps. `id:make`
- **openorchestrator** (app): you want a cockpit that supervises agents across worktrees and warns about file overlaps. `id:gitpcl-openorchestrator`
- **postiz-n8n** (utility): n8n workflows should create Postiz posts. `id:gitroomhq-postiz-n8n`
- **sim** (platform): building, deploying and monitoring agent workflows together. `id:simstudioai-sim`
- **ultracodex** (utility): you want to run Claude Code workflow scripts unchanged on the OpenAI Codex CLI. `id:yuanpingsong-ultracodex`
- **windmill** (platform): turning scripts into workflows and internal tools. `id:windmill-labs-windmill`
- **Zapier** (platform): you want hosted app-to-app automation without coding. `id:zapier`
- **zcf** (utility): you want zero-config setup of Claude Code and Codex workflows. `id:ufomiao-zcf`

### Models, research and datasets (1) - full detail: [workflow-automation/models-research-and-datasets.md](workflow-automation/models-research-and-datasets.md)

- **Unity: Making believable visuals** (research): deciding what to do first in a realism pass. `id:unity-believable-visuals-guide`

### Learning, examples and other (5) - full detail: [workflow-automation/learning-examples-and-other.md](workflow-automation/learning-examples-and-other.md)

- **claude-code-best-practice** (repository): you want proven Claude Code habits for moving from vibe coding to agentic engineering. `id:shanraisshan-claude-code-best-practice`
- **context-engineering-intro** (repository): you want the context-engineering approach and PRP template for AI coding. `id:coleam00-context-engineering-intro`
- **GoHighLevel + n8n AI calling agent** (example): you want a lead-calling workflow wired into a GoHighLevel CRM. `id:tuguidragos-ghl-n8n-ai-calling-agent`
- **n8n-youtube-to-shorts-workflow** (example): you want an n8n workflow that turns long YouTube videos into scheduled Shorts. `id:mismai-li-n8n-youtube-to-shorts-workflow`
- **vision-video-in-a-weekend** (example): making a 2-3 minute product vision video with AI tools and no filming. `id:yuxuant2025-vision-video-in-a-weekend`

