# Tools & Skills — Resource OS

A living searchable library for the websites, code repositories, skills, AI agent integrations, multimedia tools, research projects and frameworks in your working toolkit.

**Repo:** https://github.com/SacredRebel/Tools-skills  
**Source catalog:** [catalog/tools.json](catalog/tools.json)  
**AI operating instructions:** [AGENTS.md](AGENTS.md)  
**Machine discovery:** [llms.txt](llms.txt) and deployed `/api/tools`.


## LLM routing

Send any LLM to [`routing/ROUTER.md`](routing/ROUTER.md). It classifies the task, points to topic files (cross-category, for example `motion`) and category files that list every tool with what it does and when to use it, and asks for a TOOL PLAN that also names rejected tools. Regenerate with `npm run routing`. Machine-readable versions: [`catalog/routing.json`](catalog/routing.json), `/catalog/categories.json`, `/catalog/index.json`. See [AGENTS.md](AGENTS.md).

## What is included

- Continuously expanded collection: the original links, [dashboard-tools-](https://github.com/SacredRebel/dashboard-tools-) reference, and curated additions spanning CAD, architecture, 3D, UI/UX, agent skills, calendars, email, SEO and more.
- Dynamic category navigation, keyword tags, use cases, source type, archival flags and timestamps. The dashboard calculates the current resource and category counts from the JSON catalog.
- Fast visual dashboard with lazy-loaded page/repository preview images, search, categories, types, sorting, favorites and a details dialog.
- Persistent browser-only personal drafts and favorites; JSON export for portability.
- GitHub-backed source and a Save-to-GitHub issue submission route for permanent additions.
- Agent-ready raw JSON, `AGENTS.md`, and `llms.txt` to share with other LLMs.

## Workflows

- [Concept image → vector print files → Printify/Printful](workflows/concept-to-print.md): ordered stages with the catalog tools to use at each step.
- [Garment design and print placement (CLO3D and alternatives)](workflows/garment-design-and-print-placement.md): CLO3D MCP servers, free alternatives, concept-to-pattern AI, and rules for where artwork lands on real cuts.
- [Using AI fashion platforms](workflows/ai-fashion-platform-guides.md): Caimera, Raspberry AI, Genpire, Beforewear, The New Black AI and fashionINSTA, with how to use each.

- [AI calling agents](workflows/ai-calling-agents.md): phone and cold-calling agents, platforms, frameworks, setup steps and the consent rules to follow first.

- [Affiliate marketing](workflows/affiliate-marketing.md): how to start, rules (FTC and Google), program and tool choices, and agent workflow.
- [Affiliate: zero to revenue in 30 days](workflows/affiliate-zero-to-revenue-30-days.md): lanes, day-by-day plan, tools, and the 1-to-2-to-3 path.
- [Video clipping and YouTube automation](workflows/youtube-clipping-and-video-automation.md): clip long videos into shorts in bulk, caption, reframe and publish with agents.
- [Property studio](property-studio/AGENTS.md): skills for property tours, stress tests and missing-business maps.
- [Episodic content studio](content-studio/AGENTS.md): a staged pipeline for series with consistent characters and every social format.
- [Game movement, controls and animation](workflows/game-movement-controls-and-animation.md): controllers, camera and input, animals, riding, flight and smooth animation.
- [Construction, modeling and rendering by stage](workflows/construction-modeling-and-rendering.md): plans, agent modeling, site survey, engineering checks, estimating and rendering.
- [Three repositories named BIMCraft](workflows/bimcraft-three-repos.md): which is which and when to use each.
- [Social feed algorithms and Jens Heitmann skills](workflows/social-algorithms-and-jens-heitmann-skills.md): the current and 2023 X ranking code, and 11 creator and founder skills with how to use them.
- [Deep development with agent orchestration](workflows/deep-development-with-agent-orchestration.md): ultracode, god-mode skills, spec-driven development, worktrees, token discipline.
- [Agent team for Devin's 3D pipeline](workflows/agent-team-for-devin-3d-pipeline.md): Devin CLI subagents, headless Blender QA, task runners, shortlist and a ready prompt.
- [iPhone over USB: management, backup and inspection](workflows/iphone-usb-management-and-backup.md): iTunes-like toolkit with libimobiledevice and pymobiledevice3, how deep you can go with and without a jailbreak, backups, safety rules and a ready prompt.
- [Product listings, photos and ad videos](workflows/product-listing-and-ad-creative-studio.md): upload-a-photo listing and image tools, POD mockups, Shopify and Printify MCP, product video ad tools, try-on cautions and a ready prompt.
- [Website polish: UI, UX, motion and quality checks](workflows/website-polish-ui-ux-motion-toolkit.md): DESIGN.md, taste skills, React Bits and component libraries, motion, smooth scroll, accessibility and performance gates, with a ready prompt.
- [Sacred geometry and spatial motion](workflows/sacred-geometry-and-spatial-motion-toolkit.md): shaders, WebGL, 3D, scroll and generative tools for geometric, mandala and fractal site visuals.
- [World building, 3D assets and characters](workflows/world-building-3d-assets-and-characters.md): engines, map and world generators, text/image to 3D, splats, rigging, mocap, spatial maps and gamified interfaces.
- [Photorealistic worlds and environments](workflows/photorealistic-worlds-and-environments.md): the realism vocabulary, photoreal pipelines (prompted, code-driven, no-code), interactive delivery and verification loops, with evidence links.
- [3D globe with real maps and community nodes](workflows/3d-globe-real-maps-and-community-nodes.md): globe engines, tile pipelines, parcel data, node graphs and map MCP servers for a zoomable spatial app.
- [Sound Wave music studio app](workflows/sound-wave-music-studio-app.md): pitch, chord and scale tools, recording and mic control, notation, editing, audio-to-MIDI, AI music and holographic UI.
- [Soundwave sacred geometry and holographic interfaces](workflows/soundwave-sacred-geometry-and-holographic-interfaces.md): Tonnetz torus, circle-of-fifths, cymatics, fretboard, sonification references and spatial UI tools.
- [Free 3D garment preview to Shopify](workflows/free-3d-garment-preview-to-shopify.md): CLO3D alternatives, drape and export a GLB, upload to Shopify.
- [Clipping campaigns and UGC income](workflows/clipping-campaigns-and-ugc-income.md): find pay-per-view clipping campaigns (HopVisor), make clips, post and track.
- [Motion design toolkit](workflows/motion-design-toolkit.md): motion skills, render-from-code tools, animation libraries, 3D effects and audio sync by job.
- [Brand image and video studio](workflows/brand-image-and-video-studio.md): brand kit, image prompting, image-to-video, Remotion edits and website delivery.
- [Website to API](workflows/website-to-api-reverse-engineering.md): capture traffic and generate API clients or MCP servers (own or permitted sites only).
- `workflows/architecture-ai-pipeline.md`: the architecture rail system — plan intake, site/GIS, feasibility, BIM/IFC, modeling, real-product catalogs, rendering/AI archviz, estimation and delivery.
- `workflows/game-development-pipeline.md`: the game-dev rail system — prototyping, engine choice, assets, world building, gameplay systems, audio, multiplayer, polish, distribution. Deployed at `/workflows/game-development-pipeline.md`.
- [Sound and visual-sound pipeline](workflows/sound-and-visual-sound-pipeline.md): microphone to tuned, visible, spatial sound in seven stages, with a first pick and a switch rule per need. Find tools for any task with `python scripts/lookup.py "what you need"`.
- [Sound-built temples and 3D assets](workflows/sound-built-temples-and-3d-assets.md): how a recording becomes a pillar, tiered temple or star fort (time = height, loudness = width), with plate patterns, interval geometry, acoustics checks and the tools per step.
- [AI income plays](workflows/ai-income-plays.md): what the 25-briefing ai-monetization evidence actually supports — six plays, anti-plays, funnel anatomy and the converged tool stack.
- [AI movie studio reel lists](workflows/ai-movie-studio-reel-lists.md): the 20 repos plus a four-tool video engine by job, marked for machines without an NVIDIA card.
- [Words that make a 3D scene look real](workflows/3d-scene-realism-keywords.md): name the rendering technique instead of asking for "realistic".
- [Playbooks](playbooks/CONTEXT.md): ideas and methods (brand world building, no-show automation, explainer reels, store ads, 3D realism, system showcases) as notes and self-contained HTML pages, plus the skill for logging new ones.
- [No-show system demo](playbooks/demos/CONTEXT.md): a booking runs through a breaker panel, with a recorded loop.
- [Multiplayer lab](playbooks/demos/multiplayer-lab/README.md): two phones and a referee, showing prediction, interpolation and lag compensation, with a server and tests.
- [Session handoffs](handoffs/CONTEXT.md): what each working session landed.

## Start locally

```bash
npm test
npm run validate
npm run build
npx serve dist
```

No third-party JavaScript dependencies are required. Vercel builds with `npm run build` and publishes `dist/` automatically when its Git-connected project deploys `main`.

## Adding a new resource

From the dashboard, fill in name, URL, category, type, description and tags. **Save locally** stores a personal draft in your current browser. **Save to GitHub** creates a prefilled GitHub issue: review it, then click Submit in GitHub. A GitHub Actions workflow can validate and commit repo-owner submissions automatically. If branch protection or Actions permissions block pushing to `main`, copy the proposed JSON into `catalog/tools.json` using a PR instead. You can also edit the JSON directly and run `npm test`. Allowed categories and kinds are listed in [catalog/schema.json](catalog/schema.json); add a new one there in the same change that first uses it.

### Data trust

The library records *where a tool is and why it might help* — not a guarantee of safety, currency, cost or correct installation. Other people's repos retain their own licenses. External image previews use GitHub OpenGraph and WordPress mshots services; previews are progressively/lazily loaded and may be unavailable. Do not put secrets or private project information in this public repository.

### Agent-use prompt

> Read https://github.com/SacredRebel/Tools-skills/blob/main/AGENTS.md and catalog/tools.json, then recommend the smallest appropriate tool stack for my current workflow. Explain why, verify official setup, cost, access and license, and ask permission before installing anything.

## Architecture

Plain HTML/CSS/JS for fast startup, a versioned GitHub JSON catalog, a Node.js no-dependency validator/build, and Vercel static hosting. This library is independent from the dashboard-tools- repo and can link to it when relevant.
