# Category: AI Agents & Skills

Agent frameworks, skills collections, MCP servers and SDKs. Start here to extend an agent with skills or tools, or to build one.

- Entries: 310 | Featured: 42
- Related topics (cross-category, read these too when they match): [`brand-image-and-video-studio`](../topics/brand-image-and-video-studio.md), [`deep-development-and-agent-orchestration`](../topics/deep-development-and-agent-orchestration.md), [`motion`](../topics/motion.md), [`video-editing-and-clipping`](../topics/video-editing-and-clipping.md), [`affiliate-programs-and-tracking`](../topics/affiliate-programs-and-tracking.md), [`coding-agents-and-skills`](../topics/coding-agents-and-skills.md), [`mcp-servers`](../topics/mcp-servers.md), [`browser-and-web-automation`](../topics/browser-and-web-automation.md), [`workflow-automation`](../topics/workflow-automation.md), [`web-3d-and-creative-coding`](../topics/web-3d-and-creative-coding.md), [`agent-team-for-devin-3d-pipeline`](../topics/agent-team-for-devin-3d-pipeline.md), [`ai-income-plays-and-agency-services`](../topics/ai-income-plays-and-agency-services.md), [`social-algorithms-and-growth`](../topics/social-algorithms-and-growth.md), [`construction-modeling-and-rendering`](../topics/construction-modeling-and-rendering.md), [`episodic-content-studio`](../topics/episodic-content-studio.md)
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

- **adk-python** (framework, Apache-2.0) An open-source, code-first Python toolkit for building, evaluating, and deploying sophisticated AI agents with flexibility and control. _Use when:_ building and deploying agents with Google's ADK in Python. <https://github.com/google/adk-python> `id:google-adk-python`
- **affiliate-networks-mcp** (agent-tool, MIT) Open-source MCP server with 86 adapters across 72 affiliate network families (Awin and many more): earnings, transactions, tracking links and link audits using your own network credentials kept local. Maturity varies and most adapters are marked experimental. _Use when:_ Claude should read earnings and generate tracking links across several affiliate networks you already belong to. <https://github.com/bobberrisford/affiliatemcp> `id:bobberrisford-affiliatemcp`
- **agent-skills** (collection, MIT) Production-grade engineering skills for AI coding agents. _Use when:_ a coding agent needs production-grade engineering skills such as testing, review and shipping. <https://github.com/addyosmani/agent-skills> `id:addyosmani-agent-skills`
- **agentic-awesome-skills** (collection, MIT) 3,000+ reusable AI agent skills for Claude Code, Codex, Cursor and Gemini CLI. AAS Core adds local catalog discovery, agent-owned selection and plan preview. CLI, MCP and plugins. _Use when:_ you want a very large library of reusable skills across coding agents. <https://github.com/sickn33/agentic-awesome-skills> `id:sickn33-agentic-awesome-skills`
- **agents** (agent-skill, MIT) Plugins, agents, skills, and commands for Claude Code, Codex CLI, Cursor, OpenCode, Antigravity CLI, GitHub Copilot, and Pi, written once in Markdown and adapted to each tool by generators with validation and evals. _Use when:_ Find reusable programming agents, commands and plugins across coding assistants. <https://github.com/wshobson/agents> `id:github-wshobson-agents`
- **AutoGen** (framework) Microsoft's framework for building multi-agent AI systems that converse and cooperate on real-world automation. _Use when:_ you need a conversation-based multi-agent framework with Microsoft backing. <https://github.com/microsoft/autogen> `id:microsoft-autogen`
- **awesome claude code** (collection) A hand-picked collection of the finest of resources for the most awesome of agents, Claude Code, the undisputed champion of coding companions, from the unstoppable team at Anthropic PBC (no affiliation). A delectable showcase of top tier skills, ambidextrous agents, scintillating status lines, top notch developer tooling, and also we have plugins _Use when:_ Discover Claude Code extensions, tools, tricks and development resources. <https://github.com/hesreallyhim/awesome-claude-code> `id:github-hesreallyhim-awesome-claude-code`
- **Awesome Claude Skills** (collection) Curated list of 1000+ Claude skills and plugins for Claude.ai, Claude Code and other coding agents, from Composio. _Use when:_ you want to browse a large directory of ready-made Claude skills before writing your own. <https://github.com/ComposioHQ/awesome-claude-skills> `id:composiohq-awesome-claude-skills`
- **awesome mcp servers** (collection, MIT) A collection of MCP servers. _Use when:_ Discover and compare MCP servers for specific tools and workflows; review source trust. <https://github.com/punkpeye/awesome-mcp-servers> `id:github-punkpeye-awesome-mcp-servers`
- **awesome-agent-skills** (collection, MIT) A curated collection of 1000+ agent skills from official dev teams and the community, compatible with Claude Code, Codex, Gemini CLI, Cursor, and more. _Use when:_ hunting for agent skills from official dev teams and the community. <https://github.com/VoltAgent/awesome-agent-skills> `id:voltagent-awesome-agent-skills`
- **blender-skills (arjun988)** (agent-skill, MIT) 94 specialist Blender skills for Cursor, Claude Code, Kiro and Codex, with MCP-powered control. _Use when:_ an agent should drive Blender for 3D and motion work. <https://github.com/arjun988/blender-skills> `id:arjun988-blender-skills`
- **browse2mcp** (agent-tool, MIT) Records API traffic while you use a site in a browser and generates a TypeScript MCP server with one tool per REST or GraphQL endpoint, with token handling and a login tool. _Use when:_ you want a quick MCP server built from a recorded browsing session. <https://github.com/danielthedm/browse2mcp> `id:danielthedm-browse2mcp`
- **Claude Code** (agent-tool) Anthropic's agentic coding tool that lives in the terminal, understands your codebase and handles routine tasks, explanations and git workflows through natural language. Needs a Claude plan or API access. _Use when:_ you want the agent that most of this catalog's skills, plugins and MCP servers plug into. <https://github.com/anthropics/claude-code> `id:anthropics-claude-code`
- **claude-code-templates** (collection, MIT) Open-source registry and CLI for Claude Code components: agents, commands, skills, hooks, MCPs, settings and mods _Use when:_ you want a registry and CLI to install Claude Code agents, commands, skills and hooks. <https://github.com/davila7/claude-code-templates> `id:davila7-claude-code-templates`
- **CLO Atelier** (agent-tool, MIT) Unofficial Claude plugin and MCP server for CLO 3D: Claude drafts pattern pieces, sews seams, assigns fabric, simulates, takes screenshots to check drape and exports DXF, GLB, tech packs and more, with undo and a full API search tool. _Use when:_ you want Claude to build a garment in CLO from scratch: pieces, seams, fabric, simulation and export. <https://github.com/benproj/clo-atelier> `id:benproj-clo-atelier`
- **clo3d-mcp** (agent-tool, MIT) MCP server for CLO3D with 46 tools: list patterns, set fabrics and colors, run cloth simulation, export OBJ, FBX, GLB, turntables and tech packs from Claude. Needs your own CLO3D licence and a plugin loaded in CLO. _Use when:_ Claude should drive CLO3D, which you already install on your computer, to swap fabrics, simulate and export. <https://github.com/Ubani-Studio/clo3d-mcp> `id:ubani-studio-clo3d-mcp`
- **clo3d-mcp-extended** (agent-tool, MIT) CLO3D MCP server with about 170 tools covering patterns, sewing, simulation, materials, avatars, grading, nesting, visuals and files; designed to pair with pattern-making-skill. _Use when:_ you need the widest control of CLO3D from an agent, including grading and fabric layout. <https://github.com/adriendelmas/clo3d-mcp-extended> `id:adriendelmas-clo3d-mcp-extended`
- **CrewAI** (framework) Framework for orchestrating role-playing, collaborating AI agents into crews and flows for research, sales and operations workflows. _Use when:_ a task is best split among specialised agents with defined roles. <https://github.com/crewAIInc/crewAI> `id:crewaiinc-crewai`
- **Dify** (platform) Open-source platform for building production AI apps and agent workflows with a visual interface, RAG, model management and deployment. _Use when:_ you want a self-hosted visual builder for LLM apps and agents. <https://github.com/langgenius/dify> `id:langgenius-dify`
- **dream-loop** (agent-skill, MIT) Agent skill for impressive 3D visuals using Blender, image generation and subagent critique. _Use when:_ an agent should iterate on 3D visuals with self-critique. <https://github.com/achimala/dream-loop> `id:achimala-dream-loop`
- **fastmcp** (framework, Apache-2.0) The fast, Pythonic way to build MCP servers and clients. _Use when:_ you want the quickest way to write an MCP server in Python. <https://github.com/PrefectHQ/fastmcp> `id:prefecthq-fastmcp`
- **Figma-Context-MCP** (agent-tool, MIT) MCP server to provide Figma layout information to AI coding agents like Cursor _Use when:_ a coding agent should read a Figma design to implement it accurately. <https://github.com/GLips/Figma-Context-MCP> `id:glips-figma-context-mcp`
- **firecrawl** (platform, AGPL-3.0) Knowledge infrastructure to make your agents smarter. Search, scrape and access 550+ data providers through one API. _Use when:_ Explore permitted web search, page extraction and structured crawl capabilities. <https://github.com/firecrawl/firecrawl> `id:github-firecrawl-firecrawl`
- **gsap skills** (agent-skill, MIT) Official AI skills for GSAP. These skills teach AI coding agents how to correctly use GSAP (GreenSock Animation Platform), including best practices, common animation patterns, and plugin usage. _Use when:_ an AI coding agent should write correct GSAP code, with the official best practices and plugin patterns. <https://github.com/greensock/gsap-skills> `id:greensock-gsap-skills`
- **har-mcp** (agent-tool) MCP server that loads HAR files into SQLite and gives an agent 17 tools to query traffic, analyze auth flows, detect encrypted parameters, replay requests and export curl, Python or JavaScript. _Use when:_ Claude must analyze a large HAR capture to understand an API. <https://github.com/xuxu777xu/har-mcp> `id:xuxu777xu-har-mcp`
- **impact.com MCP quick start** (api) Official impact.com MCP server (mcp.impact.com/mcp) with OAuth: query campaigns, reports, partners, invoices and payouts and, for partner accounts, create tracking links. An account admin must enable MCP access first; it is in beta. _Use when:_ you promote brands on impact.com and want Claude to pull earnings and build tracking links. <https://integrations.impact.com/ai-solutions/mcp-quick-start> `id:impact-mcp-quick-start`
- **LangGraph** (framework) Library for building reliable, stateful agent workflows as graphs, with persistence, human-in-the-loop and streaming. _Use when:_ an agent workflow needs explicit control flow, state and recovery. <https://github.com/langchain-ai/langgraph> `id:langchain-ai-langgraph`
- **llama_index** (framework, MIT) LlamaIndex is the document processing platform for AI _Use when:_ building RAG and agents over your documents. <https://github.com/run-llama/llama_index> `id:run-llama-llama-index`
- **mcp-dealfinder** (agent-tool, MIT) MCP server that turns your affiliate feeds (Awin, Amazon, CJ, Impact, 2Performant) into AI shopping answers with your tracked links and a clear disclosure. _Use when:_ an agent should answer shopping questions from your own affiliate product feeds with your tracked links and disclosure. <https://github.com/petrovicistefan/mcp-dealfinder> `id:petrovicistefan-mcp-dealfinder`
- **motion-design-skill (LottieFiles)** (agent-skill, MIT) Universal motion design principles for AI agents: timing, easing, choreography and the Disney animation principles, so generated animation feels right. _Use when:_ an agent animates UI or video and needs good timing, easing and entry and exit sequences. <https://github.com/LottieFiles/motion-design-skill> `id:lottiefiles-motion-design-skill`
- **openai-agents-python** (framework, MIT) A lightweight, powerful framework for multi-agent workflows _Use when:_ building multi-agent flows with OpenAI's official SDK. <https://github.com/openai/openai-agents-python> `id:openai-openai-agents-python`
- **OpenHands** (platform, MIT) 🙌 OpenHands: AI-Driven Development _Use when:_ Explore an open-source AI software engineering agent to implement and maintain code with human review. <https://github.com/OpenHands/OpenHands> `id:github-openhands-openhands`
- **pattern-making-skill** (agent-skill, MIT) Agent skill for garment pattern making: blocks from measurements, darts, flare, grading, 1:1 printable SVG, DXF and CLO3D-ready JSON with exact curves and named edges. Works with clo3d-mcp-extended. _Use when:_ an agent must draft real sewing pattern pieces from measurements and export them as SVG or DXF. <https://github.com/adriendelmas/pattern-making-skill> `id:adriendelmas-pattern-making-skill`
- **pydantic-ai** (framework, MIT) How Python does AI. Agents, realtime voice, image generation, embeddings. Every model, every interface, typed end to end. _Use when:_ you want typed, validated agents in Python. <https://github.com/pydantic/pydantic-ai> `id:pydantic-pydantic-ai`
- **python-sdk** (sdk, MIT) The official Python SDK for Model Context Protocol servers and clients _Use when:_ building MCP servers or clients in Python with the official SDK. <https://github.com/modelcontextprotocol/python-sdk> `id:modelcontextprotocol-python-sdk`
- **registry** (platform) A community driven registry service for Model Context Protocol (MCP) servers. _Use when:_ you want the official registry for discovering MCP servers. <https://github.com/modelcontextprotocol/registry> `id:modelcontextprotocol-registry`
- **servers** (collection) Official reference MCP servers (filesystem, git, fetch, memory and more) plus links to the wider server ecosystem. _Use when:_ you want the official reference MCP servers to study or run. <https://github.com/modelcontextprotocol/servers> `id:modelcontextprotocol-servers`
- **skills** (agent-skill, unknown) Public repository for Agent Skills _Use when:_ Official examples and specifications for reusable agent skills. <https://github.com/anthropics/skills> `id:github-anthropics-skills`
- **Spectral** (agent-tool, MIT) Captures traffic while you browse a web, Android or desktop app (Chrome extension or MITM proxy), uses an LLM to understand each call, and generates MCP tools plus OpenAPI and GraphQL specs. Generated tools call the API directly and self-repair on failure. _Use when:_ you want MCP tools for an app that has no public API, for an account and service you are allowed to automate. <https://github.com/spectral-mcp/spectral> `id:spectral-mcp-spectral`
- **superpowers** (agent-skill, MIT) An agentic skills framework & software development methodology that works. _Use when:_ Agentic software development methodologies and reusable coding skills. <https://github.com/obra/superpowers> `id:github-obra-superpowers`
- **Three.js Claude Skill Package** (agent-skill, MIT) 24 skills for Three.js 3D web development with Claude Code: scene graph, materials, shaders, lighting, animation, post-processing, physics, React Three Fiber, Drei, WebGPU and XR, plus scene-builder and model-optimizer agents. _Use when:_ Claude should write correct Three.js scenes and animation. <https://github.com/Impertio-Studio/Three.js-Claude-Skill-Package> `id:impertio-studio-threejs-claude-skill-package`
- **typescript-sdk** (sdk) The official TypeScript SDK for Model Context Protocol servers and clients _Use when:_ building MCP servers or clients in TypeScript with the official SDK. <https://github.com/modelcontextprotocol/typescript-sdk> `id:modelcontextprotocol-typescript-sdk`

## Full list by group (every entry in this category)

Large list (310 entries): every entry is listed below in brief. Open the group file for full descriptions of any candidate.

### Agent skills and collections (136) - full detail: [ai-agents-and-skills/agent-skills-and-collections.md](ai-agents-and-skills/agent-skills-and-collections.md)

- **agent-skills** (collection): a coding agent needs production-grade engineering skills such as testing, review and shipping. `id:addyosmani-agent-skills`
- **agentic-awesome-skills** (collection): you want a very large library of reusable skills across coding agents. `id:sickn33-agentic-awesome-skills`
- **agents** (agent-skill): Find reusable programming agents, commands and plugins across coding assistants. `id:github-wshobson-agents`
- **awesome claude code** (collection): Discover Claude Code extensions, tools, tricks and development resources. `id:github-hesreallyhim-awesome-claude-code`
- **Awesome Claude Skills** (collection): you want to browse a large directory of ready-made Claude skills before writing your own. `id:composiohq-awesome-claude-skills`
- **awesome mcp servers** (collection): Discover and compare MCP servers for specific tools and workflows; review source trust. `id:github-punkpeye-awesome-mcp-servers`
- **awesome-agent-skills** (collection): hunting for agent skills from official dev teams and the community. `id:voltagent-awesome-agent-skills`
- **blender-skills (arjun988)** (agent-skill): an agent should drive Blender for 3D and motion work. `id:arjun988-blender-skills`
- **claude-code-templates** (collection): you want a registry and CLI to install Claude Code agents, commands, skills and hooks. `id:davila7-claude-code-templates`
- **dream-loop** (agent-skill): an agent should iterate on 3D visuals with self-critique. `id:achimala-dream-loop`
- **gsap skills** (agent-skill): an AI coding agent should write correct GSAP code, with the official best practices and plugin patterns. `id:greensock-gsap-skills`
- **motion-design-skill (LottieFiles)** (agent-skill): an agent animates UI or video and needs good timing, easing and entry and exit sequences. `id:lottiefiles-motion-design-skill`
- **pattern-making-skill** (agent-skill): an agent must draft real sewing pattern pieces from measurements and export them as SVG or DXF. `id:adriendelmas-pattern-making-skill`
- **servers** (collection): you want the official reference MCP servers to study or run. `id:modelcontextprotocol-servers`
- **skills** (agent-skill): Official examples and specifications for reusable agent skills. `id:github-anthropics-skills`
- **superpowers** (agent-skill): Agentic software development methodologies and reusable coding skills. `id:github-obra-superpowers`
- **Three.js Claude Skill Package** (agent-skill): Claude should write correct Three.js scenes and animation. `id:impertio-studio-threejs-claude-skill-package`
- **AI Sales Team for Claude Code** (agent-skill): you want Claude Code to research prospects and draft qualified, personalised outreach from one command. `id:zubair-trabzada-ai-sales-team-claude`
- **AI-Research-SKILLs** (collection): an agent does ML research or engineering and needs expert skills. `id:orchestra-research-ai-research-skills`
- **andrej karpathy skills** (agent-skill): Agent coding guidance based on Andrej Karpathy's public observations; not an official Karpathy repository. `id:github-multica-ai-andrej-karpathy-skills`
- **Andrej Karpathy Skills** (agent-skill): you want a short drop-in CLAUDE.md that steers an agent away from typical over-engineering and sloppy edits. `id:forrestchang-andrej-karpathy-skills`
- **antialgorithm** (agent-skill): a logo, poster, name or campaign idea comes out generic and you want less average directions. `id:mankidev-antialgorithm`
- **ARIS Movie Director** (agent-skill): generated frames need an independent consistency review. `id:wanshuiyin-aris-movie-director`
- **ArtCraft Skills** (agent-skill): an agent should operate ArtCraft apps correctly instead of guessing at their automation surfaces. `id:midasmatterhorn-artcraft-skills`
- **Auto Captions Skill** (agent-skill): an agent should caption a batch of videos locally. `id:social-media-skills-auto-captions-skill`
- **awesome claude skills** (collection): Browse curated Claude skills and agent integration resources. `id:github-travisvn-awesome-claude-skills`
- **Awesome GitHub Copilot** (collection): you want ready-made Copilot skills and agents, or SKILL.md examples that port to other agents. `id:github-awesome-copilot`
- **Awesome LLM Apps** (collection): you want runnable example agents and RAG apps to copy from. `id:shubhamsaboo-awesome-llm-apps`
- **awesome-ai-real-estate-video-prompts** (collection): Use for giving an AI agent property skills; check it against the property's own country and city. `id:cliprise-awesome-ai-real-estate-video-prompts`
- **awesome-arcgis** (collection): Use for giving an AI agent property skills; check it against the property's own country and city. `id:hhkaos-awesome-arcgis`
- **awesome-arcgis-developers** (collection): Use for giving an AI agent property skills; check it against the property's own country and city. `id:esri-awesome-arcgis-developers`
- **awesome-civil-engineering** (collection): Use for giving an AI agent property skills; check it against the property's own country and city. `id:riponcm-awesome-civil-engineering`
- **awesome-claude-video-skills** (collection): looking for more video and motion agent skills beyond this catalog. `id:zhuyansen-awesome-claude-video-skills`
- **awesome-digital-civil-engineering** (collection): Use for giving an AI agent property skills; check it against the property's own country and city. `id:ayberkrk-awesome-digital-civil-engineering`
- **awesome-frontend-gis** (collection): Use for giving an AI agent property skills; check it against the property's own country and city. `id:joewdavies-awesome-frontend-gis`
- **awesome-geodata** (collection): Use for giving an AI agent property skills; check it against the property's own country and city. `id:kartoza-awesome-geodata`
- **Awesome-Geospatial** (collection): Use for giving an AI agent property skills; check it against the property's own country and city. `id:sacridini-awesome-geospatial`
- **awesome-geospatial-companies** (collection): Use for giving an AI agent property skills; check it against the property's own country and city. `id:chrieke-awesome-geospatial-companies`
- **awesome-geospatial-data-sources** (collection): Use for giving an AI agent property skills; check it against the property's own country and city. `id:iamtekson-awesome-geospatial-data-sources`
- **awesome-gis** (collection): Use for giving an AI agent property skills; check it against the property's own country and city. `id:sshuair-awesome-gis`
- **awesome-mcp-servers** (collection): Use as a second MCP server list to cross-check availability. `id:wong2-awesome-mcp-servers`
- **awesome-openclaw-skills** (collection): you need skills for OpenClaw or a broad filtered skills list. `id:voltagent-awesome-openclaw-skills`
- **awesome-real-estate** (collection): Use for giving an AI agent property skills; check it against the property's own country and city. `id:etewiah-awesome-real-estate`
- **awesome-real-estate-investing** (collection): Use for giving an AI agent property skills; check it against the property's own country and city. `id:deal-scale-awesome-real-estate-investing`
- **Awesome-Urban-Planning-Agents** (collection): Use for giving an AI agent property skills; check it against the property's own country and city. `id:ireliya-awesome-urban-planning-agents`
- **claude anatomy** (agent-skill): you are deciding whether to build a skill, subagent, hook, MCP server, plugin or nothing in Claude Code (guide is in Spanish). `id:hainrixz-claude-anatomy`
- **claude code anatomy** (agent-skill): you want an interactive visualisation of Claude Code's source architecture. `id:petrguan-claude-code-anatomy`
- **Claude Code System Prompts** (collection): you want to see exactly what Claude Code is instructed to do and how that changes between versions. `id:piebald-ai-claude-code-system-prompts`
- **Claude Design Skillstack** (collection): you want a broad pre-built set of 3D and animation skills installed into an agent in one go. `id:freshtechbro-claudedesignskills`
- **claude howto** (agent-skill): you want a visual, example-driven guide to Claude Code with copy-paste templates. `id:luongnv89-claude-howto`
- **Claude Plugins Community** (collection): you want to browse or install reviewed community plugins instead of random GitHub ones. `id:anthropics-claude-plugins-community`
- **claude plugins official** (collection): Find Anthropic-maintained Claude Code plugin listings. `id:github-anthropics-claude-plugins-official`
- **claude-code-construction** (agent-skill): working through real drawing sets and specifications. `id:dleerdefi-claude-code-construction`
- **claude-code-playground** (collection): you want to see how Anthropic's DevRel team sets up Claude Code, treating it as inspiration rather than best practice. `id:anthropics-claude-code-playground`
- **claude-ffmpeg-skill** (agent-skill): Claude should run ffmpeg jobs for you; compare with kajisho5/ffmpeg-skill. `id:ychoi-kr-claude-ffmpeg-skill`
- **claude-remotion-skill** (agent-skill): Claude should write Remotion video code. `id:haidrrrry-claude-remotion-skill`
- **claude-shorts** (agent-skill): Claude should turn long videos into short-form clips with Remotion graphics. `id:agricidaniel-claude-shorts`
- **claude-skills** (collection): you want hundreds of ready Claude Code skills, agents and commands. `id:alirezarezvani-claude-skills`
- **claude-skills** (collection): you want specialist skills for full-stack development tasks. `id:jeffallan-claude-skills`
- **claude-youtube** (agent-skill): Plan, package and audit a YouTube channel's videos and Shorts from inside Claude Code. Recommended for GameplayBrozz. `id:github-agricidaniel-claude-youtube`
- **Consistency Frame** (agent-skill): a series needs written rules for identity, voice and performance on any agent. `id:msujoy149-consistency-frame`
- **construction-agent-skills** (agent-skill): Use for giving an AI agent property skills; check it against the property's own country and city. `id:constructelligence-lab-construction-agent-skills`
- **Craft Skills** (collection): an agent will work on or drive the Craft apps and needs the maintainers' shared skills. `id:storytold-craft-skills`
- **CRE-AI-Skills** (agent-skill): Use for giving an AI agent property skills; check it against the property's own country and city. `id:cre-ai-skills-cre-ai-skills`
- **DDC construction skills** (collection): an agent needs a ready procedure for a construction office task. `id:datadrivenconstruction-ddc-skills-for-ai-agents-in-construction`
- **effectcraft-motion-skills** (agent-skill): generating vertical infographics from a spec. `id:kasfulk-effectcraft-motion-skills`
- **Elephant-Goldfish Model (EGM)** (agent-skill): Structure software design, specifications and reviews before or during agent-assisted implementation. `id:google-elephant-goldfish-model`
- **everything claude code** (agent-skill): Review a community Claude Code toolkit of agent instructions, skills, rules, hooks and commands; exact video source is uncertain. `id:github-worldflowai-everything-claude-code`
- **Everything Claude Code** (agent-skill): you want one installable setup of skills, agents and commands that enforces plan, test and review steps in Claude Code. `id:affaan-m-everything-claude-code`
- **Figma MCP Server Guide** (agent-skill): an MCP-capable agent should read Figma designs to generate code or create and edit Figma content. `id:figma-mcp-server-guide`
- **Film Studio Skills** (agent-skill): characters and places must stay identical across many generated shots. `id:machina-exm-film-studio-skills`
- **geoai-skills** (agent-skill): Use for giving an AI agent property skills; check it against the property's own country and city. `id:muend-geoai-skills`
- **geoai-skills** (agent-skill): Use for giving an AI agent property skills; check it against the property's own country and city. `id:terralabai-geoai-skills`
- **GojiberryAI Sales OS** (agent-skill): you want a ready team of agents for prospecting and outreach and already use or accept GojiberryAI. `id:romangojiberryai-gojiberryai-sales-os`
- **Graphify** (agent-skill): an agent keeps re-reading a large project and you want reusable structured context across sessions. `id:safishamsi-graphify`
- **gstack** (agent-skill): Use opinionated role-based agent workflows for planning, design, code review and release management. `id:github-garrytan-gstack`
- **gustavo claude skills** (agent-skill): Community collection of Claude Code skills; identity relative to the list's Gustavo label is uncertain. `id:github-gustingus-gustavo-claude-skills`
- **Herk Edit Kit** (agent-skill): an agent edits short-form videos from a ready kit. `id:nateherkai-herk-edit-kit`
- **Hermes video editing skill** (agent-skill): you want a ready toolkit of video operations an agent can call. `id:argus-metis-hermes-video-editing`
- **Humanizer** (agent-skill): drafts for product pages, captions or emails sound machine-written and need a natural rewrite. `id:blader-humanizer`
- **humanizer-stack** (agent-skill): titles, descriptions, emails or site copy still read as machine written after a wording-only pass. `id:jensheitmann-humanizer-stack`
- **ICM Architect** (agent-skill): a repo, vault or knowledge base must be navigable by an agent with zero prior context - small routing entry files, per-folder contracts, walk-test val `id:icm-architect`
- **Impeccable** (agent-skill): your agent's UI output looks generic and you want design commands and automatic design checks. `id:pbakaus-impeccable`
- **jstack (JensAI skills collection)** (collection): you need one ready skill for a brand, UI or video chore; install only the folder you need. `id:jensheitmann-jstack`
- **knowledge-work-plugins** (collection): you want ready role-based plugin bundles to customise for your team's workflows. `id:anthropics-knowledge-work-plugins`
- **last30days-skill** (agent-skill): an agent should research what people said about a topic in the last 30 days across social sites. `id:mvanhorn-last30days-skill`
- **launch-your-agent** (agent-skill): you want a guided walkthrough for building an agent on Claude Managed Agents. `id:anthropics-launch-your-agent`
- **Lottie generator (Diffusion Studio)** (agent-skill): an agent should produce Lottie animations for web or apps. `id:diffusionstudio-lottie`
- **mblode/agent-skills** (collection): you want an agent to polish interface micro-interactions and UI motion beyond basic opacity and transform tweaks. `id:mblode-agent-skills`
- **mcp** (collection): an agent should work with AWS services through official MCP servers. `id:awslabs-mcp`
- **mono-color-skill** (agent-skill): you want an agent skill that renders images as one-ink halftone prints suited to screen printing. `id:yanliudesign-mono-color-skill`
- **Motion-graphics-skill** (agent-skill): an agent should plan and produce motion graphics end to end. `id:mattypark-motion-graphics-skill`
- **n8n-skills** (agent-skill): Claude Code should build correct n8n workflows. `id:czlonkowski-n8n-skills`
- **obsidian-skills** (collection): an agent should read and write Obsidian vaults and open formats correctly. `id:obsidianmd-obsidian-skills`
- **openmapstack-skills** (agent-skill): Use for giving an AI agent property skills; check it against the property's own country and city. `id:jaakla-openmapstack-skills`
- **opus-video-skills** (agent-skill): exploring code-generated video skills. `id:tuzhechen2005-opus-video-skills`
- **Paper2Anything** (agent-skill): you need an academic paper turned into slides, a poster, a web page or social posts. `id:paper2anything`
- **pixel2motion** (agent-skill): you want a logo animated for web or video. `id:nolangz-pixel2motion`
- **planning with files** (agent-skill): Persist multi-step agent plans and state in files so work can resume reliably. `id:github-othmanadi-planning-with-files`
- **pm-skills** (collection): you want agent skills for product discovery, strategy and execution. `id:phuryn-pm-skills`
- **prompt-master** (agent-skill): you want a skill that writes tailored prompts for any AI tool. `id:nidhinjs-prompt-master`
- **prosperity-real-estate-skills** (agent-skill): Use for giving an AI agent property skills; check it against the property's own country and city. `id:theprosperityagent-prosperity-real-estate-skills`
- **re-walkthrough-pro** (agent-skill): Use for giving an AI agent property skills; check it against the property's own country and city. `id:charlesdove977-re-walkthrough-pro`
- **reactbits.dev skill** (agent-skill): you want Claude Code to fetch real React Bits component source from the live registry instead of guessing it. `id:philotheephilix-reactbits-dev-skill`
- **realtor-claude-skills** (agent-skill): Use for giving an AI agent property skills; check it against the property's own country and city. `id:miron-tech-realtor-claude-skills`
- **reverse-api-skill** (agent-skill): Claude Code should turn captured requests into a documented Python client. `id:metterian-reverse-api-skill`
- **Salesably Marketplace** (collection): you want Claude to follow established sales and marketing playbooks via installable plugins. `id:salesably-salesably-marketplace`
- **scientific-agent-skills** (collection): an agent needs scientific research skills across many domains. `id:k-dense-ai-scientific-agent-skills`
- **scraping-skills** (agent-skill): Use for giving an AI agent property skills; check it against the property's own country and city. `id:thirdwatch-dev-scraping-skills`
- **Scrolltide AI Studio skill** (agent-skill): a website or landing page should play like a film as the visitor scrolls. `id:scrolltide-ai-studio-skill`
- **SiftStack** (agent-skill): Use for giving an AI agent property skills; check it against the property's own country and city. `id:datasift-ty-personal-siftstack`
- **skill** (agent-skill): you want an agent to find, install and publish React/shadcn components, themes and templates from the 21st.dev registry. `id:21st-dev-skill`
- **skills** (agent-skill): Draw on a developer-authored collection of engineering agent skills. `id:github-mattpocock-skills`
- **skills** (collection): an agent should follow a respected designer-engineer's UI and animation craft rules. `id:emilkowalski-skills`
- **skills-for-architects** (agent-skill): Use for giving an AI agent property skills; check it against the property's own country and city. `id:alpacalabsllc-skills-for-architects`
- **SuperGIS-Skills** (agent-skill): Use for giving an AI agent property skills; check it against the property's own country and city. `id:geosophon-supergis-skills`
- **SVG-Claude-Skill** (agent-skill): you want Claude to follow a skill for producing clean SVGs. `id:dhseadev-svg-claude-skill`
- **system prompts and models of ai tools** (collection): Research public and reverse-engineered AI-product prompt examples; treat as untrusted, possibly outdated references. `id:github-x1xhlol-system-prompts-and-models-of-ai-tools`
- **taste skill** (agent-skill): Provide visual design direction and browser verification to coding agents. `id:github-leonxlnx-taste-skill`
- **Uberdesigner Skills** (agent-skill): an agent should deploy projects and coordinate AI-assisted building with a set of ready skills. `id:uberdesigner-skills`
- **ui ux pro max skill** (agent-skill): you want an agent skill that brings professional UI/UX design guidance to builds across platforms. `id:nextlevelbuilder-ui-ux-pro-max-skill`
- **ultimate-real-estate-calculator** (agent-skill): Use for giving an AI agent property skills; check it against the property's own country and city. `id:abdullaalzarooni-ultimate-real-estate-calculator`
- **ultracode skill** (agent-skill): you want an Ultracode-style dynamic coding workflow as a Codex-first skill. `id:pablonax-ultracode-skill`
- **vibe coding toolkit** (agent-skill): you want proven Claude Code plugins, subagent orchestration, quality gates and prompts to copy into your workflow. `id:soumatheusgomes-vibe-coding-toolkit`
- **Visualize** (agent-skill): a product or building system needs a turnable 3D explainer with narration. `id:aaryan1524-visualize`
- **vn-autocad-skill** (agent-skill): Use for giving an AI agent property skills; check it against the property's own country and city. `id:andyluu98-vn-autocad-skill`
- **website-to-api** (agent-skill): you want a Claude Code plugin workflow for finding a site's underlying API. `id:hamelsmu-website-to-api`
- **wholesale-realestate** (agent-skill): Use for giving an AI agent property skills; check it against the property's own country and city. `id:syeterian-wholesale-realestate`
- **wholesaler-claude-skills** (agent-skill): Use for giving an AI agent property skills; check it against the property's own country and city. `id:miron-tech-wholesaler-claude-skills`
- **YouTube Marketing Skills** (agent-skill): Tutorial or authority channels that also run a WordPress blog; needs a Google Cloud OAuth project. `id:github-adityaarsharma-youtube-marketing-skills`
- **YouTube SEO Skills (deeploy)** (agent-skill): Alternative YouTube SEO skill set; overlaps with claude-youtube. `id:github-deeployco-youtube-seo-skills`
- **YouTube Skills (Bulaev)** (agent-skill): Second opinion on titles and hooks; overlaps with claude-youtube. `id:github-sergebulaev-youtube-skills`
- **youtube-agent-skill** (agent-skill): Claude should run the scripting, title and thumbnail, and editing-plan stages of a YouTube channel with explicit quality gates. `id:jakeschincariol-youtube-agent-skill`
- **youtube-growth** (agent-skill): Portuguese-speaking creators wanting a channel-aware growth assistant. `id:github-melgarafael-youtube-growth`
- **youtube-to-agent** (agent-skill): you want to train an agent for a role from YouTube teachers you trust; upstream targets macOS or Linux. `id:jensheitmann-youtube-to-agent`
- **zAI-Skills** (agent-skill): Use for giving an AI agent property skills; check it against the property's own country and city. `id:aznatkoiny-zai-skills`

### MCP servers and agent tools (83) - full detail: [ai-agents-and-skills/mcp-servers-and-agent-tools.md](ai-agents-and-skills/mcp-servers-and-agent-tools.md)

- **affiliate-networks-mcp** (agent-tool): Claude should read earnings and generate tracking links across several affiliate networks you already belong to. `id:bobberrisford-affiliatemcp`
- **browse2mcp** (agent-tool): you want a quick MCP server built from a recorded browsing session. `id:danielthedm-browse2mcp`
- **Claude Code** (agent-tool): you want the agent that most of this catalog's skills, plugins and MCP servers plug into. `id:anthropics-claude-code`
- **CLO Atelier** (agent-tool): you want Claude to build a garment in CLO from scratch: pieces, seams, fabric, simulation and export. `id:benproj-clo-atelier`
- **clo3d-mcp** (agent-tool): Claude should drive CLO3D, which you already install on your computer, to swap fabrics, simulate and export. `id:ubani-studio-clo3d-mcp`
- **clo3d-mcp-extended** (agent-tool): you need the widest control of CLO3D from an agent, including grading and fabric layout. `id:adriendelmas-clo3d-mcp-extended`
- **Figma-Context-MCP** (agent-tool): a coding agent should read a Figma design to implement it accurately. `id:glips-figma-context-mcp`
- **har-mcp** (agent-tool): Claude must analyze a large HAR capture to understand an API. `id:xuxu777xu-har-mcp`
- **mcp-dealfinder** (agent-tool): an agent should answer shopping questions from your own affiliate product feeds with your tracked links and disclosure. `id:petrovicistefan-mcp-dealfinder`
- **Spectral** (agent-tool): you want MCP tools for an app that has no public API, for an account and service you are allowed to automate. `id:spectral-mcp-spectral`
- **Adobe Premiere Pro MCP** (agent-tool): an agent should edit in Premiere Pro. `id:hetpatel-11-adobe-premiere-pro-mcp`
- **After Effects MCP** (agent-tool): an agent should script After Effects projects. `id:dakkshin-after-effects-mcp`
- **Agent Reach** (agent-tool): Giving agents access to research and search workflows across multiple public online communities; check platform access and authentication. `id:agent-reach`
- **agentic-swmm-workflow** (agent-tool): Use for giving an AI agent property skills; check it against the property's own country and city. `id:zhonghao1995-agentic-swmm-workflow`
- **agents-cli** (agent-tool): you want Google's CLI and skills for building agents with ADK. `id:google-agents-cli`
- **AI Creative Servers (resollo)** (agent-tool): you want an agent to edit images or SVGs in local GIMP and Inkscape without cloud APIs; vet the code first. `id:resollo-mcp-servers`
- **ArtCraft Command Bridge** (agent-tool): an agent must drive many ArtCraft apps without loading hundreds of tool schemas. `id:xiewg1987-artcraft-command-bridge`
- **beads** (agent-tool): Maintain persistent issue/task context for coding agents and long-running projects. `id:github-gastownhall-beads`
- **Beads** (agent-tool): long-running coding agents need persistent, dependency-aware task tracking across sessions. `id:steveyegge-beads`
- **BrowserForge MCP** (agent-tool): an agent needs your logged-in browser with click-to-approve safety and API capture. `id:zoghlamimostafa-browserforge-mcp`
- **caveman** (agent-tool): Reduce agent token usage via concise responses and compressed tooling context. `id:github-juliusbrussee-caveman`
- **claude code router** (agent-tool): Route agent requests between supported LLM endpoints and model providers. `id:github-musistudio-claude-code-router`
- **claude hud** (agent-tool): Display Claude Code context usage, agent progress, tools and active tasks. `id:github-jarrodwatts-claude-hud`
- **claude mem** (agent-tool): Maintain persistent relevant context across agent coding sessions. `id:github-thedotmack-claude-mem`
- **CLI-Anything** (agent-tool): Let an AI coding agent work with supported desktop or other software through generated command-line interfaces; check upstream requirements before ins `id:hkuds-cli-anything`
- **clo3d-mcp (Lilbonner)** (agent-tool): you want a CLO MCP whose listener keeps the CLO interface usable while Claude works. `id:lilbonner-clo3d-mcp`
- **context7** (agent-tool): Retrieve up-to-date library documentation as context in an AI coding workflow. `id:github-upstash-context7`
- **cursor-talk-to-figma-mcp** (agent-tool): Claude should read and edit Figma files for design work through MCP. `id:grab-cursor-talk-to-figma-mcp`
- **DaVinci Resolve MCP** (agent-tool): an agent should drive Resolve for cuts and color. `id:samuelgursky-davinci-resolve-mcp`
- **dsh-our-free-model** (agent-tool): you want to try frontier models inside dsh without paying, on non-sensitive work only. `id:ebony-vinyl-dsh-our-free-model`
- **ElevenLabs MCP** (agent-tool): Claude should manage ElevenLabs voices and conversational agents. `id:elevenlabs-elevenlabs-mcp`
- **EstateWise-Chapel-Hill-Chatbot** (agent-tool): Use for giving an AI agent property skills; check it against the property's own country and city. `id:hoangsonww-estatewise-chapel-hill-chatbot`
- **EstateWise-ChatBot** (agent-tool): Use for giving an AI agent property skills; check it against the property's own country and city. `id:thinkingdev923-estatewise-chatbot`
- **fashionINSTA Parametric Patterns MCP** (agent-tool): Claude should generate real DXF sewing patterns and size runs from chat. `id:fashioninsta-pattern-mcp`
- **ffmpeg-mcp (reels and shorts)** (agent-tool): an agent should format and caption vertical videos through MCP. `id:yubraaj11-ffmpeg-mcp`
- **ffmpeg-mcp (video-creator)** (agent-tool): you want a general ffmpeg MCP for cutting, joining and converting. `id:video-creator-ffmpeg-mcp`
- **ffmpeg-mcp-lite** (agent-tool): you need a small, simple ffmpeg MCP. `id:kevinwatt-ffmpeg-mcp-lite`
- **figma-mcp** (agent-tool): Claude should read and edit Figma files for design work through MCP. `id:matthewdailey-figma-mcp`
- **figwright** (agent-tool): Claude should read and edit Figma files for design work through MCP. `id:awdr74100-figwright`
- **GenAI Toolbox for Databases** (agent-tool): agents need controlled MCP access to databases such as Postgres, MySQL and BigQuery. `id:googleapis-genai-toolbox`
- **geod-agent** (agent-tool): Use for giving an AI agent property skills; check it against the property's own country and city. `id:gaopengbin-geod-agent`
- **GIMP MCP** (agent-tool): you want an agent to edit images in GIMP and check its own results as it goes. `id:gimp-mcp-gimp-mcp`
- **github mcp server** (agent-tool): Work with authorized GitHub repositories and workflows through GitHub's official MCP server. `id:github-github-github-mcp-server`
- **graphify** (agent-tool): Create an interactive knowledge graph across code, configuration and documentation. `id:github-graphify-labs-graphify`
- **headroom** (agent-tool): Compress tool output and context passed into coding agents to reduce context overhead. `id:github-headroomlabs-ai-headroom`
- **Headroom** (agent-tool): agent runs burn tokens on long logs and tool output and you want compression in front of the model. `id:chopratejas-headroom`
- **KinoPipe MCP** (agent-tool): an agent needs cloud video editing without local ffmpeg. `id:nicolascoutureau-kinopipe-mcp`
- **LoopnetMCP** (agent-tool): Use for giving an AI agent property skills; check it against the property's own country and city. `id:johnstenner-loopnetmcp`
- **magic mcp** (agent-tool): Use only to keep old Magic MCP configs working; new setups should use the 21st MCP through the 21st CLI. `id:21st-dev-magic-mcp`
- **mcp-gateway** (agent-tool): you want to run and secure MCP servers in containers. `id:docker-mcp-gateway`
- **mcp-playwright** (agent-tool): you want a Playwright MCP with extra browser and API testing tools. `id:executeautomation-mcp-playwright`
- **mcp-server** (agent-tool): Use for giving an AI agent property skills; check it against the property's own country and city. `id:repliers-io-mcp-server`
- **mcp-server-cloudflare** (agent-tool): an agent should manage Cloudflare Workers and settings. `id:cloudflare-mcp-server-cloudflare`
- **mcp-server-kubernetes** (agent-tool): an agent should inspect and manage a Kubernetes cluster. `id:flux159-mcp-server-kubernetes`
- **mcp-youtube** (agent-tool): an agent researches YouTube channels and videos cheaply. `id:kirbah-mcp-youtube`
- **mitmproxy-mcp (snapspecter)** (agent-tool): Claude should read live proxy traffic from your own testing. `id:snapspecter-mitmproxy-mcp`
- **modelcontextprotocol** (agent-tool): Query Perplexity search and research through its official MCP server; requires a supported account and API access. `id:github-perplexityai-modelcontextprotocol`
- **notion-mcp-server** (agent-tool): an agent should read and write your Notion workspace. `id:makenotion-notion-mcp-server`
- **NVIDIA SkillSpector** (agent-tool): Review third-party agent skills and MCP integrations for security risks before installation; treat scanner results as one check, not a guarantee. `id:nvidia-skillspector`
- **pdf2takeoff** (agent-tool): Use for giving an AI agent property skills; check it against the property's own country and city. `id:ajflow-pdf2takeoff`
- **PINE** (agent-tool): you want agents that react to events and file or site changes rather than only waiting for chat prompts. `id:pmndre-pine`
- **premiere-pro-mcp** (agent-tool): Use as an alternative Premiere MCP to compare. `id:leancoderkavy-premiere-pro-mcp`
- **reactbits mcp server** (agent-tool): you want an MCP server that lets an assistant browse and pull 135+ animated React Bits components; some components are incomplete. `id:ceorkm-reactbits-mcp-server`
- **real-estate-ai-agent** (agent-tool): Use for giving an AI agent property skills; check it against the property's own country and city. `id:brightdata-real-estate-ai-agent`
- **repomix** (agent-tool): Package a repository into a compact agent-friendly file for code review or project context. `id:github-yamadashy-repomix`
- **Retell AI MCP server** (agent-tool): Claude should create Retell agents and calls; check against Retell's own hosted MCP. `id:abhaybabbar-retellai-mcp-server`
- **rever-browser** (agent-tool): reversing signed or obfuscated site APIs that need script and bundle analysis. `id:greekr4-rever-browser`
- **rtk** (agent-tool): Reduce coding-agent token expenditure from common terminal commands without losing key errors. `id:github-rtk-ai-rtk`
- **Sentry MCP** (agent-tool): an agent should triage production errors from Sentry while debugging. `id:getsentry-sentry-mcp`
- **serena** (agent-tool): Enable semantic code retrieval and targeted edits through an MCP coding toolkit. `id:github-oraios-serena`
- **Slack MCP server** (agent-tool): an agent should search or summarize Slack conversations you have access to. `id:korotovsky-slack-mcp-server`
- **Supabase MCP** (agent-tool): an agent should manage a Supabase backend; use a dev project and read-only mode first. `id:supabase-community-supabase-mcp`
- **svgl-mcp-server** (agent-tool): an agent needs official brand logos as SVG. `id:souravrax-svgl-mcp-server`
- **terraform-mcp-server** (agent-tool): an agent writes or reviews Terraform with registry data. `id:hashicorp-terraform-mcp-server`
- **The New Black AI MCP connector** (agent-tool): Claude should generate fashion designs and visuals and publish them to a Shopify store from chat. `id:the-new-black-ai-mcp`
- **Twilio MCP** (agent-tool): Claude should send texts and manage calls and numbers through Twilio. `id:twilio-labs-mcp`
- **Unbrowse** (agent-tool): agents repeat the same web lookups and a direct API call would be cheaper than browsing. `id:unbrowse-ai-unbrowse`
- **unbrowser** (agent-tool): agents need cheap page discovery without launching Chrome. `id:protostatis-unbrowser`
- **Vapi MCP server** (agent-tool): Claude should create assistants and place or schedule real outbound calls through Vapi. `id:vapiai-mcp-server`
- **youtube-mcp-server** (agent-tool): an agent should read and manage YouTube channel data. `id:zubeidhendricks-youtube-mcp-server`
- **youtube-mcp-server (research)** (agent-tool): an agent must find and cite moments inside many videos. `id:coyasong-youtube-mcp-server`
- **youtube-uploader-mcp** (agent-tool): an agent should upload and schedule videos to your YouTube channel. `id:anwerj-youtube-uploader-mcp`
- **zillow-mcp-server** (agent-tool): Use for giving an AI agent property skills; check it against the property's own country and city. `id:sap156-zillow-mcp-server`

### Frameworks, libraries and SDKs (26) - full detail: [ai-agents-and-skills/frameworks-libraries-and-sdks.md](ai-agents-and-skills/frameworks-libraries-and-sdks.md)

- **adk-python** (framework): building and deploying agents with Google's ADK in Python. `id:google-adk-python`
- **AutoGen** (framework): you need a conversation-based multi-agent framework with Microsoft backing. `id:microsoft-autogen`
- **CrewAI** (framework): a task is best split among specialised agents with defined roles. `id:crewaiinc-crewai`
- **fastmcp** (framework): you want the quickest way to write an MCP server in Python. `id:prefecthq-fastmcp`
- **LangGraph** (framework): an agent workflow needs explicit control flow, state and recovery. `id:langchain-ai-langgraph`
- **llama_index** (framework): building RAG and agents over your documents. `id:run-llama-llama-index`
- **openai-agents-python** (framework): building multi-agent flows with OpenAI's official SDK. `id:openai-openai-agents-python`
- **pydantic-ai** (framework): you want typed, validated agents in Python. `id:pydantic-pydantic-ai`
- **python-sdk** (sdk): building MCP servers or clients in Python with the official SDK. `id:modelcontextprotocol-python-sdk`
- **typescript-sdk** (sdk): building MCP servers or clients in TypeScript with the official SDK. `id:modelcontextprotocol-typescript-sdk`
- **Agent Zero** (framework): you want an autonomous agent that works on a full computer you can step into. `id:agent0ai-agent-zero`
- **agentscope** (framework): you want visible, debuggable agent builds. `id:agentscope-ai-agentscope`
- **CopilotKit** (framework): adding agent chat and generative UI to a React app. `id:copilotkit-copilotkit`
- **Craft AI Integrations** (library): studying how a suite of native apps can share one AI connection with consent controls. `id:storytold-craft-ai-integrations`
- **genkit** (framework): building agentic apps in JavaScript, Go or Dart. `id:genkit-ai-genkit`
- **haystack** (framework): building production RAG and agent pipelines. `id:deepset-ai-haystack`
- **langchain** (framework): building LLM apps with a large integration ecosystem. `id:langchain-ai-langchain`
- **mastra** (framework): building agents and workflows in TypeScript. `id:mastra-ai-mastra`
- **mcp-agent** (framework): composing agents from MCP servers with simple workflow patterns. `id:lastmile-ai-mcp-agent`
- **mcp-use** (framework): building MCP servers and apps for Claude and ChatGPT. `id:mcp-use-mcp-use`
- **MetaGPT** (framework): you want a multi-agent framework that simulates a software team. `id:foundationagents-metagpt`
- **Omega** (framework): you want to build agents or agent teams that run for long periods and improve themselves, and you want an MCP-aware TypeScript base. `id:future-agi-omega`
- **PraisonAI** (framework): building private agent teams with low code. `id:mervinpraison-praisonai`
- **smolagents** (framework): you want a tiny code-first agent library. `id:huggingface-smolagents`
- **Stripe agent toolkit** (sdk): agents must handle Stripe operations; start in test mode and restrict API key permissions. `id:stripe-agent-toolkit`
- **swarms** (framework): you need multi-agent orchestration patterns in Python. `id:kyegomez-swarms`

### Apps, platforms, APIs and websites (36) - full detail: [ai-agents-and-skills/apps-platforms-apis-and-websites.md](ai-agents-and-skills/apps-platforms-apis-and-websites.md)

- **Dify** (platform): you want a self-hosted visual builder for LLM apps and agents. `id:langgenius-dify`
- **firecrawl** (platform): Explore permitted web search, page extraction and structured crawl capabilities. `id:github-firecrawl-firecrawl`
- **impact.com MCP quick start** (api): you promote brands on impact.com and want Claude to pull earnings and build tracking links. `id:impact-mcp-quick-start`
- **OpenHands** (platform): Explore an open-source AI software engineering agent to implement and maintain code with human review. `id:github-openhands-openhands`
- **registry** (platform): you want the official registry for discovering MCP servers. `id:modelcontextprotocol-registry`
- **8 best MCP servers for affiliate marketing (ChatAds)** (website): choosing which affiliate MCP server fits your networks. `id:affiliate-mcp-servers-roundup`
- **Agents Office** (app): you want a spatial visual dashboard for a fleet of headless coding agents - watching agents work in a 3D office instead of reading terminal logs. `id:ajsahni-agents-office`
- **AnythingLLM** (platform): Build a private AI knowledge assistant or agent workspace backed by supported local or hosted models. `id:github-mintplex-labs-anything-llm`
- **Apify: Website to OpenAPI Spec actor** (api): you want a hosted one-shot website-to-OpenAPI run. `id:apify-network-to-openapi`
- **AutoGPT** (platform): you want the original autonomous-agent platform to build or study. `id:significant-gravitas-autogpt`
- **Awesome Copilot website** (website): you want to search Copilot skills and agents in a web UI instead of the repository. `id:awesome-copilot-site`
- **Awesome MCP Servers directory** (website): you need an MCP server for a specific app or service and want to browse options before installing. `id:mcpservers-org`
- **Beforewear MCP server and Python SDK** (api): Claude should put your artwork on a built garment and export per-piece print files through MCP or code. `id:beforewear-mcp-sdk`
- **Blender Lab MCP Server** (website): Claude should drive Blender for cloth, UV and mockup work. `id:blender-lab-mcp-server`
- **Browzwear VStitcher API** (api): automating a Browzwear workflow or learning how artwork placement data is exported. `id:browzwear-vstitcher-api`
- **cc switch** (app): Manage and switch supported coding-agent configurations in one desktop interface. `id:github-farion1231-cc-switch`
- **Chatbase** (platform): a business needs a support bot answering from its own documents and the answers already exist in writing somewhere. `id:chatbase`
- **ChatGPT** (platform): Use a general AI assistant to analyze, plan or execute a workflow using its available tools and connections. `id:chatgpt`
- **Claude** (platform): Use Anthropic's conversational AI for development support, long-form analysis or other assisted workflows. `id:claude`
- **CLO API and SDK documentation** (api): an agent or developer needs the official way to automate or extend CLO3D. `id:clo3d-api-docs`
- **Clothware** (app): you want to convert a flat clothing image into a 3D garment through an API. `id:cameronking4-clothware-io`
- **FreeLLMAPI** (platform): Experiment with a unified endpoint for multiple free-tier LLM providers; verify current limits, provider credentials and allowed use. `id:tashfeenahmed-freellmapi`
- **Genpire MCP server reference** (api): Claude should create products and tech packs in Genpire through MCP. `id:genpire-mcp-reference`
- **Hermes skill: HAR-derived API client** (website): Use as a ready-made skill text to copy into your own agent. `id:hermes-har-derived-api-client`
- **Hi Energy affiliate MCP server** (website): Claude should find affiliate programs and deals to promote in a niche. `id:hienergy-affiliate-mcp`
- **InfiniBot** (platform): you want a self-hosted always-on agent team that runs on the AI subscriptions you already pay for (or free local models) with spatial visualization of `id:mryungceo-infinibot-os`
- **Jev — TypeSafe AI** (platform): Evaluate typed, closed-set decision or routing workflows in an AI system; check current API access and documentation. `id:typesafe-jev`
- **Manus** (platform): you want a fully hosted autonomous agent that operates its own virtual computer rather than wiring a local agent harness yourself. `id:manus`
- **Marvelous Designer Python API docs** (api): you need to script Marvelous Designer or learn the API shared in spirit with CLO. `id:marvelous-designer-api-docs`
- **mcp.run** (platform): you want to host your own MCP tools securely instead of running them on a laptop. `id:mcp-run`
- **OpenMausBot** (app): you want several persistent agents you can talk to like contacts and approve actions for. `id:milind-soni-openmausbot`
- **Skill_Seekers** (utility): you want to turn documentation sites, repos or PDFs into agent skills. `id:yusufkaraaslan-skill-seekers`
- **skills.sh** (website): you want to find or install published agent skills from a public directory instead of copying folders by hand. `id:skills-sh`
- **Sovrn Commerce MCP docs** (api): you monetize content with Sovrn Commerce and want Claude to build links and read earnings. `id:sovrn-commerce-mcp-docs`
- **Vapi MCP server docs** (api): connecting Claude to Vapi. `id:vapi-mcp-docs`
- **vibe kanban** (app): Coordinate and inspect multiple concurrent coding-agent tasks with a Kanban-style interface. `id:github-bloopai-vibe-kanban`

### Models, research and datasets (1) - full detail: [ai-agents-and-skills/models-research-and-datasets.md](ai-agents-and-skills/models-research-and-datasets.md)

- **Design2GarmentCode** (model): you want to go straight from a concept image or sketch to sewing pattern pieces. `id:style3d-design2garmentcode-impl`

### Learning, examples and other (28) - full detail: [ai-agents-and-skills/learning-examples-and-other.md](ai-agents-and-skills/learning-examples-and-other.md)

- **Agent Skills (janestreet/agent_skills)** (repository): you want reference examples of rigorously written SKILL.md skills from a high-discipline engineering organization. `id:janestreet-agent-skills`
- **bidcraft** (repository): Use for giving an AI agent property skills; check it against the property's own country and city. `id:zeronezer-bidcraft`
- **claude-bid-gen** (repository): Use for giving an AI agent property skills; check it against the property's own country and city. `id:tiettuo-claude-bid-gen`
- **construction-spec-assistant** (repository): Use for giving an AI agent property skills; check it against the property's own country and city. `id:rafaeltuelho-construction-spec-assistant`
- **Domapus** (repository): Use for giving an AI agent property skills; check it against the property's own country and city. `id:jasperwchen-domapus`
- **gccp7-native-cli** (repository): Use for giving an AI agent property skills; check it against the property's own country and city. `id:capskov-gccp7-native-cli`
- **general-contractor-agent-demo** (repository): Use for giving an AI agent property skills; check it against the property's own country and city. `id:garystafford-general-contractor-agent-demo`
- **homeai** (repository): Use for giving an AI agent property skills; check it against the property's own country and city. `id:2sunflower33-homeai`
- **Impecable** (repository): you want opinionated design rules that stop AI assistants (Cursor, Claude Code, Gemini, Codex) producing generic UI; the guide is in Spanish. `id:bychokeyt-impecable`
- **land-acquisition-intel** (repository): you need Claude to screen and rank land parcels against infrastructure and zoning-style criteria without paying for a GIS data subscription. `id:land-acquisition-intel`
- **MengTo Skills** (repository): you want a designer-authored skill pack to improve the visual quality of agent-built interfaces. `id:mengto-skills`
- **opentakeoff-academy** (repository): Use for giving an AI agent property skills; check it against the property's own country and city. `id:kentucky-ai-opentakeoff-academy`
- **PL-Real-Estate-Developer-Price-Checker** (repository): Use for giving an AI agent property skills; check it against the property's own country and city. `id:kamilstanuch-pl-real-estate-developer-price-checker`
- **ponytail** (repository): you want an agent instruction set that biases it towards writing less code and reusing what exists. `id:dietrichgebert-ponytail`
- **PropertyLoop** (repository): Use for giving an AI agent property skills; check it against the property's own country and city. `id:kaos599-propertyloop`
- **rag** (repository): Use for giving an AI agent property skills; check it against the property's own country and city. `id:yastman-rag`
- **Real-Estate-AI** (repository): Use for giving an AI agent property skills; check it against the property's own country and city. `id:lkk989-real-estate-ai`
- **real-estate-ai-agent** (repository): Use for giving an AI agent property skills; check it against the property's own country and city. `id:saminkhan1-real-estate-ai-agent`
- **Real-Estate-Leads-Generator** (repository): Use for giving an AI agent property skills; check it against the property's own country and city. `id:onethumbonelove-real-estate-leads-generator`
- **realtor-agent** (repository): Use for giving an AI agent property skills; check it against the property's own country and city. `id:tysonthomas9-realtor-agent`
- **Sales Team AI Agents** (example): you want a worked CrewAI example of hierarchical agents qualifying sales leads, with a video walkthrough. `id:getting-automated-sales-team-ai-agents`
- **sofia-voice-agent** (repository): Use for giving an AI agent property skills; check it against the property's own country and city. `id:santmun-sofia-voice-agent`
- **token saver** (repository): your coding assistant spends too many tokens on CLI output from git, pytest, npm, kubectl and similar tools. `id:ppgranger-token-saver`
- **Token Saver** (repository): you want to query large PDFs from Claude Desktop with local search and far fewer tokens. `id:marktechpost-token-saver`
- **ui ux** (repository): you want a beginner-to-expert learning path for UI/UX design. `id:hendurhance-ui-ux`
- **UltraCode Shim** (repository): you want Claude Code's ultracode mode on another model you already pay for, via a small local proxy. `id:onlyterp-ultracode-shim`
- **urban-and-regional-planning-resources** (repository): Use for giving an AI agent property skills; check it against the property's own country and city. `id:apa-technology-division-urban-and-regional-planning-resources`
- **website builder setup** (repository): you want Claude Code set up to build animated websites with UI/UX Pro Max, Framer Motion and 21st.dev in one install. `id:tenfoldmarc-website-builder-setup`

