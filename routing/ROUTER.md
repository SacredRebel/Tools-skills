# ROUTER: start here (for any LLM or agent)

This repo is a catalog of 3891 tools, skills, MCP servers, repos and sites in 36 categories. Do not read `catalog/tools.json` first. Route in 3 steps.

## Step 1: classify the task

Pick ALL topics and categories that apply. Tasks often span several (for example motion video with sound = `motion` + `video-editing-and-clipping` + `audio-and-music`).

## Step 2: open the matching files

- Topic files (`routing/topics/<topic>.md`) collect every relevant entry across categories for one kind of job. Use them first when a topic matches.
- Category files (`routing/categories/<category>.md`) list every entry in one category with description and when to use it.
- Each file starts with a reading protocol and ends with the full list. Follow the protocol, then output a TOOL PLAN.

## Topics

| Topic | What it covers | Entries | File |
|---|---|---|---|
| `brand-image-and-video-studio` | Brand image and video studio: Everything for professional brand images and videos: official prompt guides, image and video skills, prompt libraries, ComfyUI and FLUX, ima | 234 | [topics/brand-image-and-video-studio.md](topics/brand-image-and-video-studio.md) |
| `deep-development-and-agent-orchestration` | Deep development, architecture and agent orchestration: Spec-driven development and architecture methods, ultracode and dynamic workflows, god-mode discipline skills, subagents, git worktree orche | 64 | [topics/deep-development-and-agent-orchestration.md](topics/deep-development-and-agent-orchestration.md) |
| `3d-garment-design-and-shopify-preview` | 3D garment design and Shopify previews (free CLO3D alternatives): Free and open-source ways to draft, sew and drape garments in 3D (Vitryne, FashionCraft, Blender add-ons, Drapewright), patterns and avatars | 209 | [topics/3d-garment-design-and-shopify-preview.md](topics/3d-garment-design-and-shopify-preview.md) |
| `motion` | Motion design and animation: Everything for making motion: skills that teach timing and easing, render-from-code engines, animation libraries, Lottie and Rive, motion-gr | 180 | [topics/motion.md](topics/motion.md) |
| `video-editing-and-clipping` | Video editing, clipping and YouTube automation: Cutting, clipping, captioning, reframing and publishing video in bulk: AI clippers, ffmpeg MCPs and skills, scene and silence tools, YouTube | 203 | [topics/video-editing-and-clipping.md](topics/video-editing-and-clipping.md) |
| `vector-and-image-prep` | Vectorizing, upscaling and cutting out images: Turning images into clean print or web assets: segmentation and background removal, upscaling, color reduction, raster-to-SVG tracing, AI SV | 134 | [topics/vector-and-image-prep.md](topics/vector-and-image-prep.md) |
| `creator-economy-and-clipping-income` | Creator economy, clipping campaigns and UGC income: Pay-per-view clipping marketplaces and campaign finders (HopVisor, Content Rewards, Vyro, Vues), UGC marketplaces, creator analytics, social | 36 | [topics/creator-economy-and-clipping-income.md](topics/creator-economy-and-clipping-income.md) |
| `affiliate-programs-and-tracking` | Affiliate programs, networks, links and tracking: Affiliate networks and programs, program registries, link managers and trackers, referral software for your own program, Amazon product API  | 71 | [topics/affiliate-programs-and-tracking.md](topics/affiliate-programs-and-tracking.md) |
| `coding-agents-and-skills` | Coding agents, harnesses and skills: Coding agents, harnesses, skills collections, subagents, hooks, templates and best-practice guides for Claude Code, Codex, Cursor and simila | 420 | [topics/coding-agents-and-skills.md](topics/coding-agents-and-skills.md) |
| `rag-memory-documents` | RAG, memory and document parsing: Parsing documents, vector databases, RAG engines, knowledge graphs and agent memory. | 89 | [topics/rag-memory-documents.md](topics/rag-memory-documents.md) |
| `print-on-demand-and-fashion` | Print on demand, garments and fashion: Printful and Printify APIs and MCPs, CLO3D and pattern tools, garment research, AI fashion platforms and print placement. | 110 | [topics/print-on-demand-and-fashion.md](topics/print-on-demand-and-fashion.md) |
| `voice-and-calling-agents` | Voice, speech and AI calling agents: Speech-to-text, text-to-speech, voice cloning, real-time voice agent frameworks and AI phone agents. | 79 | [topics/voice-and-calling-agents.md](topics/voice-and-calling-agents.md) |
| `affiliate-and-marketing` | Affiliate, marketing and SEO: Affiliate networks and MCPs, link tracking, SEO audits and keyword tools, marketing skills, social scheduling and email outreach. | 201 | [topics/affiliate-and-marketing.md](topics/affiliate-and-marketing.md) |
| `mcp-servers` | MCP servers and tooling: MCP servers for many services, MCP directories and registries, SDKs and frameworks for building servers. | 253 | [topics/mcp-servers.md](topics/mcp-servers.md) |
| `browser-and-web-automation` | Browser agents, scraping and web automation: Browser agents, headless browsers, crawlers, scrapers and site-to-API tools. | 100 | [topics/browser-and-web-automation.md](topics/browser-and-web-automation.md) |
| `llm-infrastructure` | LLM infrastructure and fine-tuning: Running, serving, routing and fine-tuning models: inference engines, gateways, local apps and training toolkits. | 52 | [topics/llm-infrastructure.md](topics/llm-infrastructure.md) |
| `evals-and-security` | Evals, observability and security: LLM evals, tracing, red-teaming, agent and MCP scanners, secrets and vulnerability scanning. | 45 | [topics/evals-and-security.md](topics/evals-and-security.md) |
| `workflow-automation` | Workflow automation and orchestration: Visual and code workflow engines, app connectors, automation templates and durable job runners. | 79 | [topics/workflow-automation.md](topics/workflow-automation.md) |
| `web-3d-and-creative-coding` | Web 3D and creative coding: three.js and react-three-fiber, particles, shaders, physics, Blender control and generative art. | 402 | [topics/web-3d-and-creative-coding.md](topics/web-3d-and-creative-coding.md) |
| `ui-design-and-design-to-code` | UI design and design-to-code: Component libraries, design systems, design-to-code and screenshot-to-code, UI skills, anti-slop design skills and AI UI builders. | 172 | [topics/ui-design-and-design-to-code.md](topics/ui-design-and-design-to-code.md) |
| `audio-and-music` | Audio, music and sound effects: Music generation, sound effects, audio analysis, DAWs and audio libraries. | 103 | [topics/audio-and-music.md](topics/audio-and-music.md) |
| `ecommerce` | E-commerce and online stores: Commerce platforms, storefronts, inventory, payments and e-commerce agent skills. | 84 | [topics/ecommerce.md](topics/ecommerce.md) |
| `cad-and-hardware` | CAD, 3D printing and electronics: Parametric and text-to-CAD, FreeCAD and KiCad MCPs, slicers, OpenSCAD libraries and circuit design as code. | 40 | [topics/cad-and-hardware.md](topics/cad-and-hardware.md) |
| `finance-and-trading` | Finance, trading and accounting: Market data, backtesting, quant research, personal finance apps and accounting. Research only, not financial advice. | 42 | [topics/finance-and-trading.md](topics/finance-and-trading.md) |
| `data-and-analytics` | Data, BI and analytics: Notebooks, BI dashboards, text-to-SQL, data quality, labeling, pipelines and geospatial analysis. | 70 | [topics/data-and-analytics.md](topics/data-and-analytics.md) |
| `storytelling-and-visualization` | Storytelling, visualization and diagrams: Charts, diagrams, infographics, whiteboards, screenwriting tools, visual novel and interactive fiction engines, and worldbuilding. | 61 | [topics/storytelling-and-visualization.md](topics/storytelling-and-visualization.md) |
| `architecture-and-bim` | Architecture, BIM and construction: IFC and BIM libraries, Revit automation and MCP, design pipelines and construction tools. | 80 | [topics/architecture-and-bim.md](topics/architecture-and-bim.md) |
| `learning-and-prompting` | Learning AI, prompts and cookbooks: Courses, cookbooks, prompt guides, curated lists and best-practice repos. | 127 | [topics/learning-and-prompting.md](topics/learning-and-prompting.md) |
| `research-and-knowledge` | Research and knowledge tools: Cited AI search, literature review, notebooks, OSINT-style lookups and personal knowledge bases. | 135 | [topics/research-and-knowledge.md](topics/research-and-knowledge.md) |
| `affiliate-content-and-seo` | Affiliate content, SEO, blogs and newsletters: SEO audits and keyword tools, Google's review guidelines, blog and CMS templates, programmatic SEO examples, newsletter tools and analytics  | 98 | [topics/affiliate-content-and-seo.md](topics/affiliate-content-and-seo.md) |
| `token-and-cost-management` | Token, usage and cost management for coding agents: Usage and cost monitors, status lines, prompt-cache tools, repo maps and token-saving context tools, model routing discipline and guides for | 22 | [topics/token-and-cost-management.md](topics/token-and-cost-management.md) |
| `iphone-usb-management-and-backup` | iPhone over USB: management, backups and forensics: Open-source stacks to pair, back up, restore, inspect and automate an iPhone from Windows, macOS or Linux without jailbreaking: libimobilede | 57 | [topics/iphone-usb-management-and-backup.md](topics/iphone-usb-management-and-backup.md) |
| `product-listing-and-ad-creative` | Product listings, product photos and ad videos (print on demand and Shopify): Upload-a-photo listing generators, AI product photography and on-model tools, POD mockups (Printful, Printify, Dynamic Mockups), Shopify and | 115 | [topics/product-listing-and-ad-creative.md](topics/product-listing-and-ad-creative.md) |
| `website-polish-ui-ux-and-motion` | Website polish: UI, UX, motion, React Bits and quality checks: Design-direction files (DESIGN.md), taste and anti-slop skills, React Bits, Magic UI and other component and effect libraries, icons and fon | 201 | [topics/website-polish-ui-ux-and-motion.md](topics/website-polish-ui-ux-and-motion.md) |
| `sacred-geometry-and-spatial-motion` | Sacred geometry, shaders and spatial motion for creative websites: Shader and WebGL libraries, procedural pattern and noise libraries, three.js and React Three Fiber, scroll-driven and spatial motion, partic | 118 | [topics/sacred-geometry-and-spatial-motion.md](topics/sacred-geometry-and-spatial-motion.md) |
| `world-building-3d-assets-and-characters` | World building, 3D assets, characters and gamified interfaces: Game engines and engine MCP servers, map and level editors, procedural world and fantasy map generators, text and image to 3D, gaussian spla | 181 | [topics/world-building-3d-assets-and-characters.md](topics/world-building-3d-assets-and-characters.md) |
| `3d-globe-with-real-map-and-community-nodes` | 3D globe with real maps, parcel lines and community nodes: Globe and map engines (CesiumJS, MapLibre, deck.gl, three-globe), 3D Tiles and photorealistic tiles, vector tile pipelines (tippecanoe, PMTi | 204 | [topics/3d-globe-with-real-map-and-community-nodes.md](topics/3d-globe-with-real-map-and-community-nodes.md) |
| `sound-wave-music-studio-app` | Music studio app: compose, record, analyse and recommend: Web Audio and DSP libraries, pitch, chord and key detection, music theory engines, MIDI and piano-roll editors, notation and guitar tab, wav | 194 | [topics/sound-wave-music-studio-app.md](topics/sound-wave-music-studio-app.md) |
| `sacred-geometry-music-interfaces` | Sacred geometry and music interfaces: Tonnetz, torus, cymatics, fretboard, spatial holographic UI: References and tools for rebuilding music-geometry interfaces: Tonnetz and circle-of-fifths visualisers, Islamic star pattern and polyhedra  | 99 | [topics/sacred-geometry-music-interfaces.md](topics/sacred-geometry-music-interfaces.md) |
| `agent-team-for-devin-3d-pipeline` | Agent team and tools for Devin's 3D clothing pipeline: Devin CLI subagents, skills and hooks, Blender and glTF automation (headless Blender skills and MCP servers), QA tools for landmarks, SSIM a | 59 | [topics/agent-team-for-devin-3d-pipeline.md](topics/agent-team-for-devin-3d-pipeline.md) |
| `whiteboards-canvases-and-dashboards` | Whiteboards, infinite canvases and dashboards: Whiteboard editors, infinite-canvas SDKs, node editors, freehand drawing, pan/zoom, drag-and-drop, local-first sync and draggable dashboard  | 24 | [topics/whiteboards-canvases-and-dashboards.md](topics/whiteboards-canvases-and-dashboards.md) |
| `architecture-ai-pipeline` | Architecture AI pipeline: plans to real 3D concepts: The full rail system for architecture work: plan intake and floorplan parsing, photogrammetry, site/GIS/terrain and urban context, feasibili | 186 | [topics/architecture-ai-pipeline.md](topics/architecture-ai-pipeline.md) |
| `game-development-pipeline` | Game development pipeline: prototype to shipped game: The full rail system for game development: fast prototyping and fantasy consoles, engine choice (Godot/Bevy/Unity/Unreal/raylib/Phaser), art | 370 | [topics/game-development-pipeline.md](topics/game-development-pipeline.md) |
| `sound-and-visual-sound-pipeline` | Sound and visual-sound pipeline: capture, pitch, tuning, synthesis, visuals, cymatics, spatial: The stage-by-stage rail for apps that listen to sound and show it: recording, pitch and feature analysis, just intonation and microtonal tun | 47 | [topics/sound-and-visual-sound-pipeline.md](topics/sound-and-visual-sound-pipeline.md) |
| `ai-income-plays-and-agency-services` | AI income plays, agency services and monetization infrastructure: The tool stack for service- and product-based AI income: automation-agency infrastructure, lead generation and enrichment, creator storefron | 29 | [topics/ai-income-plays-and-agency-services.md](topics/ai-income-plays-and-agency-services.md) |
| `social-algorithms-and-growth` | Social feed algorithms, growth and creator agent skills: What the X feed ranks, how to train agents from YouTube teachers, humanize copy and run Jens Heitmann's creator and founder skills. | 14 | [topics/social-algorithms-and-growth.md](topics/social-algorithms-and-growth.md) |
| `construction-modeling-and-rendering` | Construction, modeling and rendering by stage: Floor plans, agent-driven modeling, site survey, structure and energy checks, takeoff and estimating, rendering and viewers. | 47 | [topics/construction-modeling-and-rendering.md](topics/construction-modeling-and-rendering.md) |
| `game-movement-and-animation` | Game movement, controls and animation: Character, vehicle and flight controllers, camera and input, animals and riding, smooth animation for games. | 27 | [topics/game-movement-and-animation.md](topics/game-movement-and-animation.md) |
| `episodic-content-studio` | Episodic content studio: series, consistency and every social format: Story bible, scripts, storyboards, consistent characters, animation, editing, sound, exports and publishing for episodic series. | 78 | [topics/episodic-content-studio.md](topics/episodic-content-studio.md) |
| `property-studio` | Property studio: showcase, stress test and site analysis: Zoning, parcels, market, feasibility, design, BIM, construction, site, permits and sales tools for property work, routed by stage in propert | 284 | [topics/property-studio.md](topics/property-studio.md) |

## Categories

| Category | Entries | What it covers | File |
|---|---|---|---|
| 3D & Immersive | 598 | 3D generation, three.js and R3F, Blender control, scene tools. Start here for anything 3D on the web or in Blender. | [categories/3d-and-immersive.md](categories/3d-and-immersive.md) |
| AI Agents & Skills | 397 | Agent frameworks, skills collections, MCP servers and SDKs. Start here to extend an agent with skills or tools, or to build one. | [categories/ai-agents-and-skills.md](categories/ai-agents-and-skills.md) |
| AI Image & Video | 149 | Image and video generation, upscaling, background removal and segmentation models and tools. | [categories/ai-image-and-video.md](categories/ai-image-and-video.md) |
| Architecture & Construction | 88 | BIM, Revit MCP, architectural design agents and construction tools. | [categories/architecture-and-construction.md](categories/architecture-and-construction.md) |
| Audio & Music | 200 | Music and audio generation, analysis and sound libraries. | [categories/audio-and-music.md](categories/audio-and-music.md) |
| Browser & Web Automation | 22 | Browser agents, headless browsers, crawlers and scrapers for letting LLMs use and read the web. | [categories/browser-and-web-automation.md](categories/browser-and-web-automation.md) |
| Business Operations | 62 | Invoicing, documents, support, internal tools and print-on-demand business operations. | [categories/business-operations.md](categories/business-operations.md) |
| CAD & Parametric Design | 33 | Code-driven and text-to-CAD tools for parts and products. | [categories/cad-and-parametric-design.md](categories/cad-and-parametric-design.md) |
| Calendar & Scheduling | 19 | Calendar APIs, scheduling and Google Calendar MCP tools. | [categories/calendar-and-scheduling.md](categories/calendar-and-scheduling.md) |
| Coding Agents & Harnesses | 117 | Terminal and IDE coding agents, agent harnesses, orchestration and context tools. Start here to pick or upgrade the agent that writes code. | [categories/coding-agents-and-harnesses.md](categories/coding-agents-and-harnesses.md) |
| Creative Apps & Editors | 89 | Image, vector and design editors, including the SVG and vector toolchain. | [categories/creative-apps-and-editors.md](categories/creative-apps-and-editors.md) |
| Creative Coding | 98 | Animation libraries, generative art, physics and particles for the web. | [categories/creative-coding.md](categories/creative-coding.md) |
| Creator Economy & Monetization | 30 | Platforms and tools for earning as a creator: pay-per-view clipping marketplaces, campaign finders such as HopVisor, UGC marketplaces, creat | [categories/creator-economy-and-monetization.md](categories/creator-economy-and-monetization.md) |
| Data & Analytics | 145 | Dashboards, BI, data tooling and geospatial analysis. | [categories/data-and-analytics.md](categories/data-and-analytics.md) |
| Design & UI | 148 | Component libraries, design systems, design-to-code and UI skills. | [categories/design-and-ui.md](categories/design-and-ui.md) |
| Developer Tools | 194 | General developer utilities, frameworks, MCP-adjacent dev tools and web stack picks. | [categories/developer-tools.md](categories/developer-tools.md) |
| E-commerce & Dropshipping | 50 | Open-source commerce platforms and storefront backends. | [categories/e-commerce-and-dropshipping.md](categories/e-commerce-and-dropshipping.md) |
| Email & Outreach | 37 | Email marketing, cold outreach tooling and email templates. Check consent and anti-spam law first. | [categories/email-and-outreach.md](categories/email-and-outreach.md) |
| Evals, Observability & Safety | 19 | LLM evals, tracing, red-teaming and agent security scanners. Start here before trusting a model, agent or MCP server in production. | [categories/evals-observability-and-safety.md](categories/evals-observability-and-safety.md) |
| Finance & Trading | 44 | Market data, quant research and trading research agents. Research only, not financial advice. | [categories/finance-and-trading.md](categories/finance-and-trading.md) |
| Game & World Building | 47 | Game engines, level and map editors, procedural world and terrain generators, fantasy map makers, voxel tools, engine MCP servers and agent  | [categories/game-and-world-building.md](categories/game-and-world-building.md) |
| Game Development & Engines | 326 | Game engines, physics, navigation and game-dev agent skills. | [categories/game-development-and-engines.md](categories/game-development-and-engines.md) |
| LLM Infrastructure & Fine-tuning | 32 | Running, serving, routing and fine-tuning models: inference engines, gateways, local apps, training toolkits. | [categories/llm-infrastructure-and-fine-tuning.md](categories/llm-infrastructure-and-fine-tuning.md) |
| Learning & Prompt Engineering | 46 | Courses, cookbooks, prompt guides and curated lists for learning AI engineering. | [categories/learning-and-prompt-engineering.md](categories/learning-and-prompt-engineering.md) |
| Marketing & Launch | 130 | Marketing skills, launch lists, affiliate and fashion-business tools. | [categories/marketing-and-launch.md](categories/marketing-and-launch.md) |
| Mobile & Device Management | 53 | iPhone and mobile device tools: USB protocol stacks, backups and backup decryption, firmware restore, sideloading, device automation and pho | [categories/mobile-and-device-management.md](categories/mobile-and-device-management.md) |
| Productivity & Learning | 51 | Notes, docs, workspace MCPs and reference guides. | [categories/productivity-and-learning.md](categories/productivity-and-learning.md) |
| RAG, Memory & Documents | 67 | Document parsing, vector databases, RAG engines and agent memory. Start here when an LLM must read files or remember things. | [categories/rag-memory-and-documents.md](categories/rag-memory-and-documents.md) |
| Research & Data | 64 | Research data, OSINT-style lookups, vector-graphics and garment research code. | [categories/research-and-data.md](categories/research-and-data.md) |
| SEO & Analytics | 71 | SEO audits, Search Console and keyword MCPs, YouTube SEO helpers. | [categories/seo-and-analytics.md](categories/seo-and-analytics.md) |
| Security & Compliance | 56 | Secrets scanning, vulnerability scanning and defensive tooling. Offensive tools are for authorised testing only. | [categories/security-and-compliance.md](categories/security-and-compliance.md) |
| Storytelling & Visualization | 46 | Charts, diagrams, whiteboards and visual explainers. | [categories/storytelling-and-visualization.md](categories/storytelling-and-visualization.md) |
| Video & Motion | 253 | Video editing and clipping, programmatic video, motion design and animation skills. | [categories/video-and-motion.md](categories/video-and-motion.md) |
| Visual Development & OCR | 19 | OCR, screenshot-to-code and design-to-code tools. | [categories/visual-development-and-ocr.md](categories/visual-development-and-ocr.md) |
| Voice & Speech | 72 | Speech-to-text, text-to-speech and voice agent frameworks. | [categories/voice-and-speech.md](categories/voice-and-speech.md) |
| Workflow Automation | 19 | Visual and code workflow engines, app connectors and automation templates. | [categories/workflow-automation.md](categories/workflow-automation.md) |

## Step 3: answer with a TOOL PLAN

```
TASK NEEDS: 1) ... 2) ...
FILES READ: topics/..., categories/...
TOOL PLAN:
need | chosen tool (url) | why it fits | how to use it here | fallback
CONSIDERED AND REJECTED: tool - reason; tool - reason
RISKS / CAUTIONS: licence, cost, consent, security
```

## Worked example: "I need to create some motion"

1. Open `topics/motion.md` and `categories/video-and-motion.md`; also `categories/creative-coding.md` if the output is a web animation.
2. Needs: motion principles, render engine, animation library, sound, export. Pick one skill that teaches timing and easing, one renderer (Remotion or HyperFrames), one library if needed, an audio tool for sync, ffmpeg to finish.
3. Output the TOOL PLAN and name rejected alternatives. Then start using the chosen tools.

## Safety rules for every task

- Do not install, pay, sign up, publish or run third-party code without the user's approval.
- Obey each entry's cautions (consent for calls and recordings, FTC disclosure, licences, scraping terms).
- Never put keys, tokens or personal data into this repo or into prompts.
- `unverified-active` means curated, not audited. Check upstream docs.

