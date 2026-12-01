# Topic: Workflow automation and orchestration

Visual and code workflow engines, app connectors, automation templates and durable job runners.

- Entries: 42 across 12 categories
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

### Agent skills and collections (4)

- **awesome-n8n-templates** (collection) 280+ free n8n automation templates — ready-to-use workflows for Gmail, Telegram, Slack, Discord, WhatsApp, Google Drive, Notion, OpenAI, and more. AI agents, RAG chatbots, email automation, social media, DevOps, and document processing. The largest open-source n8n template collection. _Use when:_ you want ready n8n workflows to copy. <https://github.com/enescingoz/awesome-n8n-templates> `id:enescingoz-awesome-n8n-templates`
- **Everything Claude Code** (agent-skill, MIT) Plugin that gives a coding agent a coordinated engineering system: it plans before building, verifies with tests, reviews in fresh context and keeps memory. Installs as the ecc plugin. _Use when:_ you want one installable setup of skills, agents and commands that enforces plan, test and review steps in Claude Code. <https://github.com/affaan-m/everything-claude-code> `id:affaan-m-everything-claude-code`
- **gstack** (agent-skill, MIT) Use Garry Tan's exact Claude Code setup: 23 opinionated tools that serve as CEO, Designer, Eng Manager, Release Manager, Doc Engineer, and QA _Use when:_ Use opinionated role-based agent workflows for planning, design, code review and release management. <https://github.com/garrytan/gstack> `id:github-garrytan-gstack`
- **n8n-skills** (agent-skill, MIT) n8n skillset for Claude Code to build flawless n8n workflows _Use when:_ Claude Code should build correct n8n workflows. <https://github.com/czlonkowski/n8n-skills> `id:czlonkowski-n8n-skills`

### MCP servers and agent tools (2)

- **n8n-mcp** (agent-tool, MIT) MCP server that lets Claude, ChatGPT, Cursor and other AI assistants operate n8n: debug, edit, validate, test and build workflows on any n8n instance _Use when:_ Claude should build and debug n8n workflows directly. <https://github.com/czlonkowski/n8n-mcp> `id:czlonkowski-n8n-mcp`
- **PINE** (agent-tool, MIT) Reactive harness for agents (npm @pmndre/pine): agents react to stimuli such as watched folders, commands and websites, alongside chat, coding, tasks, memory and orchestration. _Use when:_ you want agents that react to events and file or site changes rather than only waiting for chat prompts. <https://github.com/pmndre/pine> `id:pmndre-pine`

### Frameworks, libraries and SDKs (10)

- **CrewAI** (framework) Framework for orchestrating role-playing, collaborating AI agents into crews and flows for research, sales and operations workflows. _Use when:_ a task is best split among specialised agents with defined roles. <https://github.com/crewAIInc/crewAI> `id:crewaiinc-crewai`
- **LangGraph** (framework) Library for building reliable, stateful agent workflows as graphs, with persistence, human-in-the-loop and streaming. _Use when:_ an agent workflow needs explicit control flow, state and recovery. <https://github.com/langchain-ai/langgraph> `id:langchain-ai-langgraph`
- **flowgram.ai** (framework, MIT) FlowGram is an extensible workflow development framework with built-in canvas, form, variable, and materials that helps developers build AI workflow platforms faster and simpler. _Use when:_ embedding a visual workflow editor in your product. <https://github.com/bytedance/flowgram.ai> `id:bytedance-flowgram-ai`
- **haystack** (framework, Apache-2.0) Open-source AI orchestration framework for building context-engineered, production-ready LLM applications. Design modular pipelines and agent workflows with explicit control over retrieval, routing, memory, and generation. Built for scalable agents, RAG, multimodal applications, semantic search, and conversational systems. _Use when:_ building production RAG and agent pipelines. <https://github.com/deepset-ai/haystack> `id:deepset-ai-haystack`
- **langchain** (framework, MIT) Widely used framework for building LLM apps and agents with a huge integration ecosystem. _Use when:_ building LLM apps with a large integration ecosystem. <https://github.com/langchain-ai/langchain> `id:langchain-ai-langchain`
- **mastra** (framework) Mastra is the modern TypeScript framework for AI-powered applications and agents. _Use when:_ building agents and workflows in TypeScript. <https://github.com/mastra-ai/mastra> `id:mastra-ai-mastra`
- **mcp-agent** (framework, Apache-2.0) Build effective agents using Model Context Protocol and simple workflow patterns _Use when:_ composing agents from MCP servers with simple workflow patterns. <https://github.com/lastmile-ai/mcp-agent> `id:lastmile-ai-mcp-agent`
- **oh-my-openagent** (framework) OmO: Just type "mass ulw" keyword with your prompt. Now you are the master of graph engineering. _Use when:_ you want a heavy multi-agent orchestration layer for OpenCode-style agents. <https://github.com/code-yeongyu/oh-my-openagent> `id:code-yeongyu-oh-my-openagent`
- **ruflo** (framework, MIT) The original agent harness. Deploy intelligent multi-player swarms, coordinate autonomous workflows, and build conversational AI systems. Features adaptive memory, self-learning intelligence, federation, vector RAG integration, and native Claude Code / Codex / Hermes and many more Integrated _Use when:_ you need multi-agent swarms coordinated on top of Claude Code. <https://github.com/ruvnet/ruflo> `id:ruvnet-ruflo`
- **swarms** (framework, Apache-2.0) Enterprise-oriented multi-agent orchestration framework in Python with many swarm patterns. _Use when:_ you need multi-agent orchestration patterns in Python. <https://github.com/kyegomez/swarms> `id:kyegomez-swarms`

### Apps, platforms, APIs and websites (23)

- **activepieces** (platform) AI Agents & MCPs & AI Workflow Automation • (~400 MCP servers for AI agents) • AI Automation / AI Agent with MCPs • AI Workflows & AI Agents • MCPs for AI Agents _Use when:_ you want Zapier-style automation with hundreds of MCP servers. <https://github.com/activepieces/activepieces> `id:activepieces-activepieces`
- **airflow** (platform, Apache-2.0) Apache Airflow - A platform to programmatically author, schedule, and monitor workflows _Use when:_ scheduling and monitoring batch data pipelines. <https://github.com/apache/airflow> `id:apache-airflow`
- **composio** (platform, MIT) Composio powers 1000+ toolkits, tool search, context management, authentication, and a sandboxed workbench to help you build AI agents that turn intent into action. _Use when:_ agents need 1000+ app integrations with managed auth. <https://github.com/ComposioHQ/composio> `id:composiohq-composio`
- **conductor** (platform, Apache-2.0) Conductor is an event driven agentic workflow engine providing durable and highly resilient execution engine for applications and AI Agents _Use when:_ you need durable event-driven workflow orchestration. <https://github.com/conductor-oss/conductor> `id:conductor-oss-conductor`
- **dagster** (platform, Apache-2.0) An orchestration platform for the development, production, and observation of data assets. _Use when:_ orchestrating data pipelines and assets. <https://github.com/dagster-io/dagster> `id:dagster-io-dagster`
- **Dify** (platform) Open-source platform for building production AI apps and agent workflows with a visual interface, RAG, model management and deployment. _Use when:_ you want a self-hosted visual builder for LLM apps and agents. <https://github.com/langgenius/dify> `id:langgenius-dify`
- **n8n** (platform) Fair-code workflow automation platform with native AI capabilities. Combine visual building with custom code, self-host or cloud, 400+ integrations. _Use when:_ you want visual workflow automation with native AI nodes you can self-host. <https://github.com/n8n-io/n8n> `id:n8n-io-n8n`
- **skyvern** (platform, AGPL-3.0) Automates browser-based workflows with LLMs and computer vision, including on sites with no API. _Use when:_ automating browser workflows on sites with no API. <https://github.com/Skyvern-AI/skyvern> `id:skyvern-ai-skyvern`
- **temporal** (platform, MIT) Durable execution platform: workflows and activities that survive crashes and retry automatically, used to run long-lived jobs and agents reliably. _Use when:_ long-running jobs and agents must survive failures. <https://github.com/temporalio/temporal> `id:temporalio-temporal`
- **trigger.dev** (platform, Apache-2.0) Trigger.dev – build and deploy durable AI agents and workflows _Use when:_ you deploy durable background jobs and AI agents in TypeScript. <https://github.com/triggerdotdev/trigger.dev> `id:triggerdotdev-trigger-dev`
- **agent-orchestrator** (app, Apache-2.0) Plan, run and supervise fleets of agents from task to merged PR. Desktop (macOS, Windows, Linux) + iPhone & Android apps. Supports Claude Code, Codex & 35+ coding agents. _Use when:_ you want to plan, run and supervise many agents from task to merged PR. <https://github.com/OrchestratorInc/agent-orchestrator> `id:orchestratorinc-agent-orchestrator`
- **AI clipping ComfyUI nodes** (utility, MIT) ComfyUI nodes for AI video clipping that turn long videos and podcasts into short clips, an Opus Clip alternative inside ComfyUI workflows. _Use when:_ your video pipeline already lives in ComfyUI. <https://github.com/Anil-matcha/ai-clipping-comfyui> `id:anil-matcha-ai-clipping-comfyui`
- **AutoGPT** (platform) AutoGPT is the vision of accessible AI for everyone, to use and to build on. Our mission is to provide the tools, so that you can focus on what matters. _Use when:_ you want the original autonomous-agent platform to build or study. <https://github.com/Significant-Gravitas/AutoGPT> `id:significant-gravitas-autogpt`
- **Caimera help center: what is Caimera** (website) Overview of Caimera's tools (Sketch to Image, Image to Sketch with SVG output, Print Designer, Recolor, Tech Pack, Workflows) and note that Workflows can be chained into batch pipelines including from Claude or ChatGPT. _Use when:_ you want a map of what each Caimera tool does before choosing one. <https://help.caimera.ai/en/article/what-is-caimera-1ql1g8q> `id:caimera-what-is`
- **ComfyUI** (app, GPL-3.0) The most powerful and modular diffusion model GUI, api and backend with a graph/nodes interface. The fastest local inference engine in the world. _Use when:_ you want a node-based pipeline for image and video diffusion models with an API. <https://github.com/Comfy-Org/ComfyUI> `id:comfy-org-comfyui`
- **Craft Common Actions** (utility) Reusable GitHub Actions workflows and composite actions that unify CI and multi-platform release pipelines across the ArtCraft desktop and web apps. _Use when:_ you want a worked example of shared release pipelines for a family of native apps. <https://github.com/storytold/craft-common-actions> `id:storytold-craft-common-actions`
- **Gumloop** (platform) No-code platform for building AI automations and agent workflows. _Use when:_ you want drag-and-drop AI workflows. <https://www.gumloop.com/> `id:gumloop`
- **herdr** (app, Apache-2.0) Runtime for running and managing several coding agents side by side. _Use when:_ you run several coding agents and want one runtime to manage them. <https://github.com/herdrdev/herdr> `id:herdrdev-herdr`
- **Make** (platform) Visual automation platform for building multi-step scenarios across apps. _Use when:_ you want visual, branching workflows across SaaS apps. <https://www.make.com/> `id:make`
- **postiz-n8n** (utility, MIT) This is the Postiz n8n custom node repository _Use when:_ n8n workflows should create Postiz posts. <https://github.com/gitroomhq/postiz-n8n> `id:gitroomhq-postiz-n8n`
- **sim** (platform, Apache-2.0) Sim is the collaborative workspace to build, deploy, and monitor AI agents and workflows. Used by 100,000+ builders. _Use when:_ building, deploying and monitoring agent workflows together. <https://github.com/simstudioai/sim> `id:simstudioai-sim`
- **windmill** (platform) Code-first platform for workflows, apps and AI agents, on the fastest self-hostable orchestrator (benchmarked against Airflow, Prefect and Temporal). Business teams build with AI, engineers control what ships. Open-source alternative to Lovable, Retool and n8n. _Use when:_ turning scripts into workflows and internal tools. <https://github.com/windmill-labs/windmill> `id:windmill-labs-windmill`
- **Zapier** (platform) No-code automation connecting thousands of apps, with AI and MCP features. _Use when:_ you want hosted app-to-app automation without coding. <https://zapier.com/> `id:zapier`

### Learning, examples and other (3)

- **claude-code-best-practice** (repository, MIT) from vibe coding to agentic engineering - practice makes claude perfect _Use when:_ you want proven Claude Code habits for moving from vibe coding to agentic engineering. <https://github.com/shanraisshan/claude-code-best-practice> `id:shanraisshan-claude-code-best-practice`
- **GoHighLevel + n8n AI calling agent** (example) Autonomous AI call agent for GoHighLevel using n8n: calls leads, qualifies them and books appointments. _Use when:_ you want a lead-calling workflow wired into a GoHighLevel CRM. <https://github.com/TuguiDragos/ghl-n8n-ai-calling-agent> `id:tuguidragos-ghl-n8n-ai-calling-agent`
- **n8n-youtube-to-shorts-workflow** (example, MIT) Automate video repurposing: Convert long YouTube videos into multiple scheduled Shorts with this n8n workflow. _Use when:_ you want an n8n workflow that turns long YouTube videos into scheduled Shorts. <https://github.com/mismai-li/n8n-youtube-to-shorts-workflow> `id:mismai-li-n8n-youtube-to-shorts-workflow`

