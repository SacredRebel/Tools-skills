# Topic: Browser agents, scraping and web automation

Browser agents, headless browsers, crawlers, scrapers and site-to-API tools.

- Entries: 101 across 19 categories
- Categories to also check: [`Browser & Web Automation`](../categories/browser-and-web-automation.md), [`Developer Tools`](../categories/developer-tools.md), [`AI Agents & Skills`](../categories/ai-agents-and-skills.md)
- Router: [ROUTER.md](../ROUTER.md)

## Start here (editor's picks for this topic)

- **browser-use** (framework, MIT) Browser Use: open source browser agent infrastructure _Use when:_ an LLM must operate a real browser to finish web tasks. <https://github.com/browser-use/browser-use> `id:browser-use-browser-use`
- **stagehand** (sdk, MIT) The SDK to extract data and interact with any site on the web. Get started with Claude Code, Codex, Eve, Mastra, and more. _Use when:_ you want an SDK to act on and extract from web pages with natural language. <https://github.com/browserbase/stagehand> `id:browserbase-stagehand`
- **playwright mcp** (agent-tool, Apache-2.0) Playwright MCP server _Use when:_ Give coding agents controlled browser interaction and UI testing through Playwright MCP. <https://github.com/microsoft/playwright-mcp> `id:github-microsoft-playwright-mcp`
- **Crawl4AI** (framework, Apache-2.0) Open-source web crawler and scraper that outputs LLM-ready markdown and structured data, with a hosted cloud option. _Use when:_ pages can be read directly and you need clean text for an agent. <https://github.com/unclecode/crawl4ai> `id:unclecode-crawl4ai`
- **crawlee** (framework, Apache-2.0) Crawlee—A web scraping and browser automation library for Node.js to build reliable crawlers. In JavaScript and TypeScript. Extract data for AI, LLMs, RAG, or GPTs. Download HTML, PDF, JPG, PNG, and other files from websites. Works with Puppeteer, Playwright, Cheerio, JSDOM, and raw HTTP. Both headful and headless mode. With proxy rotation. _Use when:_ building reliable scrapers and browser automation in Node.js. <https://github.com/apify/crawlee> `id:apify-crawlee`

Step-by-step guide: [`workflows/website-to-api-reverse-engineering.md`](../../workflows/website-to-api-reverse-engineering.md)

**Cautions:** Respect site terms; do not bypass logins, CAPTCHAs or bot protection; do not scrape personal data.

## How to use this file (do not skip)

1. Write down the task as 2-6 needs (for example: caption, animate, render, add sound).
2. Read EVERY group heading below and the full list under each group that could touch a need. Do not stop at the first match; popular tools are not always the best fit.
3. Shortlist 1-3 candidates per need. Prefer entries marked featured in the shortlist, then compare licence, kind, maintenance and fit.
4. Answer with a TOOL PLAN table: need | chosen tool (url) | why it fits | how to use it in this workflow | fallback.
5. Add a line `Considered and rejected:` naming relevant tools you did not pick and why. This proves you read the list.
6. If a need is not covered here, say so and check the related files linked at the top before searching elsewhere.
7. Links are not installed tools. Check licence, security and cost upstream and ask the user before installing, paying or running third-party code.

## Everything tagged for this topic

Large list (101 entries): every entry is listed below in brief. Open the group file for full descriptions of any candidate.

### Agent skills and collections (2) - full detail: [browser-and-web-automation/agent-skills-and-collections.md](browser-and-web-automation/agent-skills-and-collections.md)

- **reanimate** (agent-skill): you want to rebuild an animation you like in your own code and prove it moves the same. `id:niazmorshed2007-reanimate`
- **Web Scraper Skill** (agent-skill): Use to collect public data where the site's terms allow it. `id:yfe404-web-scraper`

### MCP servers and agent tools (11) - full detail: [browser-and-web-automation/mcp-servers-and-agent-tools.md](browser-and-web-automation/mcp-servers-and-agent-tools.md)

- **apify-mcp-server** (agent-tool): an agent should call thousands of ready scrapers through MCP. `id:apify-apify-mcp-server`
- **browse2mcp** (agent-tool): you want a quick MCP server built from a recorded browsing session. `id:danielthedm-browse2mcp`
- **playwright mcp** (agent-tool): Give coding agents controlled browser interaction and UI testing through Playwright MCP. `id:github-microsoft-playwright-mcp`
- **BrowserForge MCP** (agent-tool): an agent needs your logged-in browser with click-to-approve safety and API capture. `id:zoghlamimostafa-browserforge-mcp`
- **FableCut** (agent-tool): an AI agent should drive a zero-dependency browser video editor through a JSON timeline and MCP. `id:ronak-create-fablecut`
- **mcp** (agent-tool): an MCP client should control your local browser. `id:browsermcp-mcp`
- **mcp-playwright** (agent-tool): you want a Playwright MCP with extra browser and API testing tools. `id:executeautomation-mcp-playwright`
- **OpenCLI** (agent-tool): you want any website exposed as a CLI using your logged-in browser. `id:jackwener-opencli`
- **rever-browser** (agent-tool): reversing signed or obfuscated site APIs that need script and bundle analysis. `id:greekr4-rever-browser`
- **threejs-devtools-mcp** (agent-tool): an agent should inspect and tune a live Three.js scene, capture frames and run Playwright helpers. `id:dmitriygolub-threejs-devtools-mcp`
- **unbrowser** (agent-tool): agents need cheap page discovery without launching Chrome. `id:protostatis-unbrowser`

### Frameworks, libraries and SDKs (29) - full detail: [browser-and-web-automation/frameworks-libraries-and-sdks.md](browser-and-web-automation/frameworks-libraries-and-sdks.md)

- **browser-use** (framework): an LLM must operate a real browser to finish web tasks. `id:browser-use-browser-use`
- **Crawl4AI** (framework): pages can be read directly and you need clean text for an agent. `id:unclecode-crawl4ai`
- **crawlee** (framework): building reliable scrapers and browser automation in Node.js. `id:apify-crawlee`
- **Scrapegraph-ai** (library): you want LLM-driven scraping that adapts to page layout. `id:scrapegraphai-scrapegraph-ai`
- **scrapy** (framework): you need the classic fast Python crawling framework. `id:scrapy-scrapy`
- **stagehand** (sdk): you want an SDK to act on and extract from web pages with natural language. `id:browserbase-stagehand`
- **bokeh** (library): you need interactive Python visualizations in the browser. `id:bokeh-bokeh`
- **crawlee-python** (framework): building reliable scrapers in Python. `id:apify-crawlee-python`
- **cropperjs** (library): a web app needs a standard image cropping widget. `id:fengyuanchen-cropperjs`
- **Croppie** (library): you want a lightweight avatar-style cropper. `id:foliotek-croppie`
- **cursor-effects** (library): you want playful cursor effects for a site; use sparingly for accessibility and performance. `id:tholman-cursor-effects`
- **cypress** (framework): writing end-to-end browser tests. `id:cypress-io-cypress`
- **ffmpeg.wasm** (library): a website must process video in the user's browser without a server. `id:ffmpegwasm-ffmpeg-wasm`
- **HeadAudio** (library): live voice needs better mouth shapes than a volume or frequency-band estimate. `id:met4citizen-headaudio`
- **lissajous** (library): you want programmatic audio performance and Lissajous patterns in the browser. `id:kylestetz-lissajous`
- **llm-scraper** (library): turning a webpage into typed structured data with an LLM. `id:mishushakov-llm-scraper`
- **MidiPlayerJS** (library): you want to parse and play MIDI files in the browser. `id:grimmdude-midiplayerjs`
- **Mistreevous** (library): character decisions in a web game outgrow if statements and need readable, reusable trees. `id:nikkorn-mistreevous`
- **opus-recorder** (library): recordings must be small, good-quality Opus files made in the browser. `id:opus-recorder`
- **PeerJS** (library): Use for a simple two-player peer-to-peer prototype. `id:peerjs`
- **Phaser** (framework): Use for 2D games that must run in the browser or embed in web pages. `id:phaser`
- **playwright** (framework): you need dependable cross-browser automation and end-to-end tests. `id:microsoft-playwright`
- **potrace** (library): a web page must vectorize images client-side. `id:kilobtye-potrace`
- **puppeteer** (library): you drive Chrome from Node.js. `id:puppeteer-puppeteer`
- **RecordRTC** (library): you need dependable in-browser audio recording with broad browser support. `id:recordrtc`
- **Scrapling** (framework): Build website extraction and data collection tools for permitted sources, observing service terms and rate limits. `id:github-d4vinci-scrapling`
- **standardized-audio-context** (library): a web audio app misbehaves in Safari or Firefox and you want one consistent API. `id:standardized-audio-context`
- **Tone.js** (library): building interactive music and sound in the browser. `id:tonejs-tone-js`
- **unkernel** (library): a web page or Node app needs a disposable Linux environment without a server or container. `id:pithings-unkernel`

### Apps, platforms, APIs and websites (53) - full detail: [browser-and-web-automation/apps-platforms-apis-and-websites.md](browser-and-web-automation/apps-platforms-apis-and-websites.md)

- **Drapewright** (website): you need a free way to see how a pattern drapes in 3D before cutting. `id:drapewright`
- **firecrawl** (platform): Explore permitted web search, page extraction and structured crawl capabilities. `id:github-firecrawl-firecrawl`
- **hydra** (utility): you want browser live-coding video-synth visuals (feedback, kaleidoscope, oscillators) for generative backgrounds and motion studies. `id:hydra-synth-hydra`
- **nanobrowser** (app): an agent should automate tasks in your own logged-in Chrome. `id:nanobrowser-nanobrowser`
- **openDAW** (app): you want a next-generation web digital audio workstation to study or build on. `id:andremichelle-opendaw`
- **pricebuddy** (app): you want a self-hosted price tracker to power deal posts and price-drop alerts. `id:jez500-pricebuddy`
- **PriceGhost** (app): you need price history for comparison or deal content. `id:clucraft-priceghost`
- **skyvern** (platform): automating browser workflows on sites with no API. `id:skyvern-ai-skyvern`
- **supersplat** (app): you want to clean up and edit gaussian splat scenes in the browser. `id:playcanvas-supersplat`
- **AI Town** (app): characters should hold open conversations and a model and hosting bill is acceptable. `id:a16z-infra-ai-town`
- **allkaraoke** (app): you want an example of in-browser pitch detection driving a game UI. `id:asvarox-allkaraoke`
- **Anime2.5DRig** (app): a drawn character should move without manual rigging. `id:852wa-anime2-5drig`
- **Auto-Editor app** (app): you want a GUI first pass that removes dead air. `id:auto-editor-app`
- **Bardeen** (platform): automating browser-based sales and ops chores. `id:bardeen`
- **BimCraft (CadCraft)** (app): you want to model a building in the browser with nothing to install; a different project from IPedrax/BIMCraft. `id:getcadcraft-bimcraft`
- **BimCraft older builds (Vibeclones mirror)** (app): Use only to open or compare an older CadCraft BimCraft release; take current builds from getcadcraft/bimcraft. `id:vibeclones-bimcraft`
- **browser** (app): agents need a very light headless browser. `id:lightpanda-io-browser`
- **BrowserAct** (platform): you want no-code scraping or browser automation and accept a hosted service; respect site terms and robots rules. `id:browseract`
- **chili3d** (app): you want a browser-based 3D CAD that can be AI-assisted. `id:xiangechen-chili3d`
- **Chrome Music Lab** (website): you want proven, simple interaction patterns for teaching sound and harmony visually. `id:chrome-music-lab`
- **Cinevva Animation Library** (website): Use to preview and retarget free clips without opening Blender. `id:cinevva-animation-library`
- **Cinevva Auto Rigger** (website): a static character or four-legged model needs a quick rig and preset clips in the browser, without installing Blender. `id:cinevva-auto-rigger`
- **crawlseo** (platform): you want open-source SEO monitoring combining Search Console, a crawler and Core Web Vitals. `id:crawlseo-crawlseo`
- **daw** (app): you want a browser DAW for ideas on a web music studio interface. `id:gridsound-daw`
- **efflux-tracker** (app): you want a browser tracker-style music making app. `id:igorski-efflux-tracker`
- **gallery-dl** (utility): you need to bulk-collect images or media from supported sites you may legally use. `id:mikf-gallery-dl`
- **GitHub1s** (app): you want to read a repo in a VS Code-like view without cloning it. `id:conwnet-github1s`
- **glTF Compressor** (app): you want to pick compression by eye without installing anything. `id:khronosgroup-gltf-compressor`
- **Hermes skill: HAR-derived API client** (website): Use as a ready-made skill text to copy into your own agent. `id:hermes-har-derived-api-client`
- **Hypar** (platform): Use for programmatic building layout experiments where rules are expressed as code rather than drawn by hand. `id:hypar`
- **isomiddleearth** (app): you want an example isometric world-builder in the browser as inspiration for map-based builder UIs. `id:hasanharman-isomiddleearth`
- **Jitter** (platform): a designer wants quick motion work without code. `id:jitter-video`
- **klo3d** (app): following a very early browser CLO3D alternative project; pre-MVP, so not for production yet. `id:jyee4187-klo3d`
- **Leimma** (website): you want to hear and compare tuning systems in the browser as a design reference. `id:leimma`
- **linkinator** (utility): auditing a site for broken links, including affiliate links. `id:justinbeckwith-linkinator`
- **maxun** (platform): you want to turn a site into structured data without code. `id:getmaxun-maxun`
- **miniPaint** (app): you want a hackable open-source browser image editor. `id:viliusle-minipaint`
- **MutinyBIM** (app): you want collaborative BIM in the browser with agent help. `id:permitzip-mutinybim`
- **noisecraft** (app): you want a visual node-based synth and music platform in the browser. `id:maximecb-noisecraft`
- **Online3DViewer** (app): you need to preview and convert 3D files in the browser. `id:kovacsv-online3dviewer`
- **OpenCut** (app): you want a free open-source video editor for hand finishing AI-made clips. `id:opencut-app-opencut`
- **OpenGeoWorld** (app): you need a quick interactive 3D model of a real-world place for visualization, demos or geographic storytelling. `id:opengeoworld`
- **openreel-video** (app): you want a professional browser-based open-source editor. `id:augani-openreel-video`
- **Pascal Editor** (app): Editing or automating architectural 3D models and scan-to-BIM processes through a web editor, CLI or agent interface. `id:pascal-editor`
- **Rayon** (platform): Use for fast collaborative early-stage architectural design in the browser, especially when non-CAD stakeholders must participate. `id:rayon`
- **Scale Workshop** (app): you need to build or study a just-intonation or microtonal scale and export it (Scala .scl/.kbm) for an instrument or app. `id:scale-workshop`
- **Screaming Frog SEO Spider** (app): you need a full technical crawl of a site you control; the free tier crawls up to 500 URLs. `id:screaming-frog-seo-spider`
- **smolglb** (utility): you want a quick browser-based GLB optimizer for a product model. `id:sweriko-smolglb`
- **SVGcode** (app): you need to turn a bitmap into an SVG without installing anything. `id:tomayac-svgcode`
- **SystemAnimatorOnline** (app): you want browser-based AI full-body motion capture and XR avatar animation. `id:butzyung-systemanimatoronline`
- **Timeline Studio** (app): Use for light editing in the browser; some AI features use WebGPU. `id:martindelophy-ai-video-editor`
- **unlighthouse** (utility): a brand kit, website or campaign needs unlighthouse for measuring results. `id:harlan-zw-unlighthouse`
- **videoclipper (IMG.LY)** (app): Reference for an in-browser clipping UI; no licence declared, so don't reuse its code. `id:github-imgly-videoclipper`

### Models, research and datasets (1) - full detail: [browser-and-web-automation/models-research-and-datasets.md](browser-and-web-automation/models-research-and-datasets.md)

- **Playwright visual comparisons** (research): guarding that a realism change did not break other views. `id:microsoft-playwright-tohavescreenshot`

### Learning, examples and other (5) - full detail: [browser-and-web-automation/learning-examples-and-other.md](browser-and-web-automation/learning-examples-and-other.md)

- **claude motion design** (repository): you want Claude Code to make motion-design videos in pure code with HTML, Playwright and ffmpeg, without After Effects or Remotion. `id:howseen-ai-claude-motion-design`
- **geocoding-playground** (example): you want an example of in-browser geocoding on Overture data with DuckDB-WASM and no server. `id:walkthru-earth-geocoding-playground`
- **gods-eye-view** (example): you want an example of a cinematic spatial globe interface built in the browser. `id:bilawalsidhu-gods-eye-view`
- **Google Meet Scheduler** (repository): you want to study a script that automatically joins scheduled Google Meet classes; consider your institution's rules first. `id:amanraj1608-google-meet-scheduler`
- **Jintone** (example): you want a reference for laying notes out on a just-intonation lattice; study it, mind the AGPL licence. `id:jintone`

