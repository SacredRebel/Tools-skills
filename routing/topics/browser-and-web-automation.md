# Topic: Browser agents, scraping and web automation

Browser agents, headless browsers, crawlers, scrapers and site-to-API tools.

- Entries: 57 across 15 categories
- Categories to also check: [`Browser & Web Automation`](../categories/browser-and-web-automation.md), [`Developer Tools`](../categories/developer-tools.md), [`AI Agents & Skills`](../categories/ai-agents-and-skills.md)
- Router: [ROUTER.md](../ROUTER.md)

## Start here (editor's picks for this topic)

- **browser-use** (framework, MIT) Browser Use: open source browser agent infrastructure _Use when:_ an LLM must operate a real browser to finish web tasks. <https://github.com/browser-use/browser-use> `id:browser-use-browser-use`
- **stagehand** (sdk, MIT) The SDK to extract data and interact with any site on the web. Get started with Claude Code, Codex, Eve, Mastra, and more. _Use when:_ you want an SDK to act on and extract from web pages with natural language. <https://github.com/browserbase/stagehand> `id:browserbase-stagehand`
- **playwright mcp** (agent-tool, Apache-2.0) Playwright MCP server _Use when:_ Give coding agents controlled browser interaction and UI testing through Playwright MCP. <https://github.com/microsoft/playwright-mcp> `id:github-microsoft-playwright-mcp`
- **Crawl4AI** (framework, Apache-2.0) Open-source web crawler and scraper that outputs LLM-ready markdown and structured data, with a hosted cloud option. _Use when:_ pages can be read directly and you need clean text for an agent. <https://github.com/unclecode/crawl4ai> `id:unclecode-crawl4ai`
- **crawlee** (framework, Apache-2.0) Crawlee—A web scraping and browser automation library for Node.js to build reliable crawlers. In JavaScript and TypeScript. Extract data for AI, LLMs, RAG, or GPTs. Download HTML, PDF, JPG, PNG, and other files from websites. Works with Puppeteer, Playwright, Cheerio, JSDOM, and raw HTTP. Both headful and headless mode. With proxy rotation. _Use when:_ building reliable scrapers and browser automation in Node.js. <https://github.com/apify/crawlee> `id:apify-crawlee`

Step-by-step guide: [`workflows/website-to-api-reverse-engineering.md`](../workflows/website-to-api-reverse-engineering.md)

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

### Agent skills and collections (1)

- **reanimate** (agent-skill, MIT) Claude Code skill that reverse-engineers any animation from a live site, recording, gif or Lottie file frame by frame, then records the copy and compares until timing and easing match. _Use when:_ you want to rebuild an animation you like in your own code and prove it moves the same. <https://github.com/NiazMorshed2007/reanimate> `id:niazmorshed2007-reanimate`

### MCP servers and agent tools (10)

- **apify-mcp-server** (agent-tool, MIT) The Apify MCP server enables your AI agents to extract data from social media, search engines, maps, e-commerce sites, or any other website using thousands of ready-made scrapers, crawlers, and automation tools available on the Apify Store. _Use when:_ an agent should call thousands of ready scrapers through MCP. <https://github.com/apify/apify-mcp-server> `id:apify-apify-mcp-server`
- **browse2mcp** (agent-tool, MIT) Records API traffic while you use a site in a browser and generates a TypeScript MCP server with one tool per REST or GraphQL endpoint, with token handling and a login tool. _Use when:_ you want a quick MCP server built from a recorded browsing session. <https://github.com/danielthedm/browse2mcp> `id:danielthedm-browse2mcp`
- **playwright mcp** (agent-tool, Apache-2.0) Playwright MCP server _Use when:_ Give coding agents controlled browser interaction and UI testing through Playwright MCP. <https://github.com/microsoft/playwright-mcp> `id:github-microsoft-playwright-mcp`
- **BrowserForge MCP** (agent-tool, MIT) Local-first Chrome and Firefox extension plus MCP server that gives agents your real browser with human approval for consequential actions, and turns observed traffic into OpenAPI specs and Python, TypeScript, JavaScript or PHP clients. _Use when:_ an agent needs your logged-in browser with click-to-approve safety and API capture. <https://github.com/zoghlamimostafa/BrowserForge-MCP> `id:zoghlamimostafa-browserforge-mcp`
- **FableCut** (agent-tool, MIT) Zero-dependency browser video editor that AI agents can drive — JSON timeline, MCP + REST, live-reloading UI _Use when:_ an AI agent should drive a zero-dependency browser video editor through a JSON timeline and MCP. <https://github.com/ronak-create/FableCut> `id:ronak-create-fablecut`
- **mcp** (agent-tool, Apache-2.0) Browser MCP is a Model Context Provider (MCP) server that allows AI applications to control your browser _Use when:_ an MCP client should control your local browser. <https://github.com/BrowserMCP/mcp> `id:browsermcp-mcp`
- **mcp-playwright** (agent-tool, MIT) Playwright Model Context Protocol Server - Tool to automate Browsers and APIs in Claude Desktop, Cline, Cursor IDE and More 🔌 _Use when:_ you want a Playwright MCP with extra browser and API testing tools. <https://github.com/executeautomation/mcp-playwright> `id:executeautomation-mcp-playwright`
- **OpenCLI** (agent-tool, Apache-2.0) Make Any Website into CLI & Use your logged-in browser by AI agent. _Use when:_ you want any website exposed as a CLI using your logged-in browser. <https://github.com/jackwener/OpenCLI> `id:jackwener-opencli`
- **rever-browser** (agent-tool, MIT) Rust desktop browser pairing a real tab with an agent through 170+ MCP tools for traffic capture, request diffing, JavaScript and WASM analysis and replay. Work in progress and builds from source only. _Use when:_ reversing signed or obfuscated site APIs that need script and bundle analysis. <https://github.com/greekr4/rever-browser> `id:greekr4-rever-browser`
- **unbrowser** (agent-tool, Apache-2.0) Agent-native browser and MCP server for lightweight, Chrome-free web discovery with explicit escalation to a full browser. _Use when:_ agents need cheap page discovery without launching Chrome. <https://github.com/protostatis/unbrowser> `id:protostatis-unbrowser`

### Frameworks, libraries and SDKs (18)

- **browser-use** (framework, MIT) Browser Use: open source browser agent infrastructure _Use when:_ an LLM must operate a real browser to finish web tasks. <https://github.com/browser-use/browser-use> `id:browser-use-browser-use`
- **Crawl4AI** (framework, Apache-2.0) Open-source web crawler and scraper that outputs LLM-ready markdown and structured data, with a hosted cloud option. _Use when:_ pages can be read directly and you need clean text for an agent. <https://github.com/unclecode/crawl4ai> `id:unclecode-crawl4ai`
- **crawlee** (framework, Apache-2.0) Crawlee—A web scraping and browser automation library for Node.js to build reliable crawlers. In JavaScript and TypeScript. Extract data for AI, LLMs, RAG, or GPTs. Download HTML, PDF, JPG, PNG, and other files from websites. Works with Puppeteer, Playwright, Cheerio, JSDOM, and raw HTTP. Both headful and headless mode. With proxy rotation. _Use when:_ building reliable scrapers and browser automation in Node.js. <https://github.com/apify/crawlee> `id:apify-crawlee`
- **Scrapegraph-ai** (library, MIT) Python scraping library that uses LLMs to extract data from pages described in plain language. _Use when:_ you want LLM-driven scraping that adapts to page layout. <https://github.com/ScrapeGraphAI/Scrapegraph-ai> `id:scrapegraphai-scrapegraph-ai`
- **scrapy** (framework, BSD-3-Clause) Scrapy, a fast high-level web crawling & scraping framework for Python. _Use when:_ you need the classic fast Python crawling framework. <https://github.com/scrapy/scrapy> `id:scrapy-scrapy`
- **stagehand** (sdk, MIT) The SDK to extract data and interact with any site on the web. Get started with Claude Code, Codex, Eve, Mastra, and more. _Use when:_ you want an SDK to act on and extract from web pages with natural language. <https://github.com/browserbase/stagehand> `id:browserbase-stagehand`
- **bokeh** (library, BSD-3-Clause) Interactive Data Visualization in the browser, from Python _Use when:_ you need interactive Python visualizations in the browser. <https://github.com/bokeh/bokeh> `id:bokeh-bokeh`
- **crawlee-python** (framework, Apache-2.0) Crawlee—A web scraping and browser automation library for Python to build reliable crawlers. Extract structured data with LLMs via Pydantic AI, or control the browser in natural language with Stagehand. Works with BeautifulSoup, Parsel, Playwright, and raw HTTP. Download HTML, PDF, images, and other files. Proxy rotation included. _Use when:_ building reliable scrapers in Python. <https://github.com/apify/crawlee-python> `id:apify-crawlee-python`
- **cropperjs** (library, MIT) JavaScript image cropper with a simple UI and rich options. _Use when:_ a web app needs a standard image cropping widget. <https://github.com/fengyuanchen/cropperjs> `id:fengyuanchen-cropperjs`
- **Croppie** (library, MIT) JavaScript image cropper with a fast, easy-to-use interface. _Use when:_ you want a lightweight avatar-style cropper. <https://github.com/Foliotek/Croppie> `id:foliotek-croppie`
- **cypress** (framework, MIT) Fast, easy and reliable testing for anything that runs in a browser. _Use when:_ writing end-to-end browser tests. <https://github.com/cypress-io/cypress> `id:cypress-io-cypress`
- **ffmpeg.wasm** (library, MIT) FFmpeg for browser, powered by WebAssembly _Use when:_ a website must process video in the user's browser without a server. <https://github.com/ffmpegwasm/ffmpeg.wasm> `id:ffmpegwasm-ffmpeg-wasm`
- **llm-scraper** (library, MIT) TypeScript library that turns any webpage into typed structured data using an LLM and a schema. _Use when:_ turning a webpage into typed structured data with an LLM. <https://github.com/mishushakov/llm-scraper> `id:mishushakov-llm-scraper`
- **playwright** (framework, Apache-2.0) Playwright is a framework for Web Testing and Automation. It allows testing Chromium, Firefox and WebKit with a single API. _Use when:_ you need dependable cross-browser automation and end-to-end tests. <https://github.com/microsoft/playwright> `id:microsoft-playwright`
- **potrace** (library, GPL-2.0) JavaScript port of Potrace for tracing bitmaps to SVG in the browser. _Use when:_ a web page must vectorize images client-side. <https://github.com/kilobtye/potrace> `id:kilobtye-potrace`
- **puppeteer** (library, Apache-2.0) JavaScript API to control Chrome and Firefox for automation, screenshots and testing. _Use when:_ you drive Chrome from Node.js. <https://github.com/puppeteer/puppeteer> `id:puppeteer-puppeteer`
- **Scrapling** (framework, BSD-3-Clause) 🕷️ The BEST Web Scraping framework that handles everything from a single request to a full-scale crawl! Don't be shy, join here: https://discord.gg/EMgGbDceNQ and follow here for daily tips and tricks: https://x.com/Scrapling_dev _Use when:_ Build website extraction and data collection tools for permitted sources, observing service terms and rate limits. <https://github.com/D4Vinci/Scrapling> `id:github-d4vinci-scrapling`
- **Tone.js** (library, MIT) A Web Audio framework for making interactive music in the browser. _Use when:_ building interactive music and sound in the browser. <https://github.com/Tonejs/Tone.js> `id:tonejs-tone-js`

### Apps, platforms, APIs and websites (26)

- **Drapewright** (website) Free browser and iPad tool that opens sewing patterns (PDF, SVG, DXF), sews them on a 3D figure from your measurements and drapes them to check fit, with an open JSON project format. Built for home sewing, not catalogue rendering; source code was announced as coming. _Use when:_ you need a free way to see how a pattern drapes in 3D before cutting. <https://drapewright.com/> `id:drapewright`
- **firecrawl** (platform, AGPL-3.0) Knowledge infrastructure to make your agents smarter. Search, scrape and access 550+ data providers through one API. _Use when:_ Explore permitted web search, page extraction and structured crawl capabilities. <https://github.com/firecrawl/firecrawl> `id:github-firecrawl-firecrawl`
- **nanobrowser** (app, Apache-2.0) Open-source AI agent for web automation. Use your real, logged-in browser to automate daily tasks. _Use when:_ an agent should automate tasks in your own logged-in Chrome. <https://github.com/nanobrowser/nanobrowser> `id:nanobrowser-nanobrowser`
- **pricebuddy** (app, GPL-3.0) A self hostable app that tracks prices and sends you notifications when prices match your preferences _Use when:_ you want a self-hosted price tracker to power deal posts and price-drop alerts. <https://github.com/jez500/pricebuddy> `id:jez500-pricebuddy`
- **PriceGhost** (app) Self-hosted price tracking app that monitors product prices from many stores. _Use when:_ you need price history for comparison or deal content. <https://github.com/clucraft/PriceGhost> `id:clucraft-priceghost`
- **skyvern** (platform, AGPL-3.0) Automates browser-based workflows with LLMs and computer vision, including on sites with no API. _Use when:_ automating browser workflows on sites with no API. <https://github.com/Skyvern-AI/skyvern> `id:skyvern-ai-skyvern`
- **Auto-Editor app** (app) Desktop and in-browser editor that finds silent and still sections and cuts them, exporting to media files or Premiere, Final Cut and Resolve. Paid one-time license from about $23.99; online version runs locally in the browser. _Use when:_ you want a GUI first pass that removes dead air. <https://app.auto-editor.com/> `id:auto-editor-app`
- **Bardeen** (platform) AI automation tool that works in the browser to automate repetitive web tasks. _Use when:_ automating browser-based sales and ops chores. <https://www.bardeen.ai/> `id:bardeen`
- **browser** (app, AGPL-3.0) Lightpanda: the headless browser designed for AI and automation _Use when:_ agents need a very light headless browser. <https://github.com/lightpanda-io/browser> `id:lightpanda-io-browser`
- **chili3d** (app, AGPL-3.0) A browser-based 3D CAD for AI-assisted, parametric and direct modeling. _Use when:_ you want a browser-based 3D CAD that can be AI-assisted. <https://github.com/xiangechen/chili3d> `id:xiangechen-chili3d`
- **crawlseo** (platform, MIT) Open-source SEO monitoring. GSC + Site Crawler + Core Web Vitals in one dashboard. _Use when:_ you want open-source SEO monitoring combining Search Console, a crawler and Core Web Vitals. <https://github.com/crawlseo/crawlseo> `id:crawlseo-crawlseo`
- **gallery-dl** (utility, GPL-2.0) Command-line downloader for image galleries and media collections from many sites. Respect each site's terms and copyright. _Use when:_ you need to bulk-collect images or media from supported sites you may legally use. <https://github.com/mikf/gallery-dl> `id:mikf-gallery-dl`
- **GitHub1s** (app, MIT) Browser-based, VS Code-style code explorer for GitHub repositories with search, change review and an AI chat; swap github.com for github1s.com. _Use when:_ you want to read a repo in a VS Code-like view without cloning it. <https://github.com/conwnet/github1s> `id:conwnet-github1s`
- **Hermes skill: HAR-derived API client** (website) Full SKILL.md for recording a site's XHR into a HAR and deriving a plain HTTP client, with Playwright and CDP capture scripts. It captures and replays; it does not bypass auth or bot detection. _Use when:_ Use as a ready-made skill text to copy into your own agent. <https://hermes-agent.nousresearch.com/docs/user-guide/skills/optional/web-development/web-development-har-derived-api-client> `id:hermes-har-derived-api-client`
- **Jitter** (platform) Browser tool for making motion design and animated videos, with templates. Freemium; verify current plans. _Use when:_ a designer wants quick motion work without code. <https://jitter.video/> `id:jitter-video`
- **klo3d** (app) Early open-source, free, browser-based 3D garment design project aiming to be a Photopea-style answer to CLO3D. Pre-MVP status: it tracks the build and is not ready to use. _Use when:_ following a very early browser CLO3D alternative project; pre-MVP, so not for production yet. <https://github.com/jyee4187/klo3d> `id:jyee4187-klo3d`
- **linkinator** (utility, MIT) Broken link checker that crawls websites and validates links. Find broken links, dead links, and invalid URLs in websites, documentation, and local files. Perfect for SEO audits and CI/CD. _Use when:_ auditing a site for broken links, including affiliate links. <https://github.com/JustinBeckwith/linkinator> `id:justinbeckwith-linkinator`
- **maxun** (platform, AGPL-3.0) Turn any website into a structured API. Extract, automate, search and monitor the web. _Use when:_ you want to turn a site into structured data without code. <https://github.com/getmaxun/maxun> `id:getmaxun-maxun`
- **miniPaint** (app) Online image editor that runs entirely in the browser with layers and filters. _Use when:_ you want a hackable open-source browser image editor. <https://github.com/viliusle/miniPaint> `id:viliusle-minipaint`
- **Online3DViewer** (app, MIT) A solution to visualize and explore 3D models in your browser. _Use when:_ you need to preview and convert 3D files in the browser. <https://github.com/kovacsv/Online3DViewer> `id:kovacsv-online3dviewer`
- **OpenCut** (app, MIT) The open-source CapCut alternative _Use when:_ you want a free open-source video editor for hand finishing AI-made clips. <https://github.com/OpenCut-app/OpenCut> `id:opencut-app-opencut`
- **openreel-video** (app, MIT) OpenReel Video - Professional browser-based video editor. Open source CapCut alternative. 100% browser-based, no installation, no cloud uploads, no watermarks. _Use when:_ you want a professional browser-based open-source editor. <https://github.com/Augani/openreel-video> `id:augani-openreel-video`
- **Pascal Editor** (app, MIT) Open-source browser-first 3D architecture editor for AECO and scan-to-BIM workflows, with MCP and CLI interfaces. _Use when:_ Editing or automating architectural 3D models and scan-to-BIM processes through a web editor, CLI or agent interface. <https://github.com/pascalorg/editor> `id:pascal-editor`
- **smolglb** (utility, MIT) Web-based GLB optimizer for shrinking 3D models before upload. _Use when:_ you want a quick browser-based GLB optimizer for a product model. <https://github.com/sweriko/smolglb> `id:sweriko-smolglb`
- **SVGcode** (app) Progressive Web App that converts raster images (JPG, PNG, GIF, WebP, AVIF) to SVG vector graphics, using modern browser APIs for file access and clipboard. _Use when:_ you need to turn a bitmap into an SVG without installing anything. <https://github.com/tomayac/SVGcode> `id:tomayac-svgcode`
- **videoclipper (IMG.LY)** (app) IMG.LY's browser video clipper example: trims and reframes long videos into short clips. _Use when:_ Reference for an in-browser clipping UI; no licence declared, so don't reuse its code. <https://github.com/imgly/videoclipper> `id:github-imgly-videoclipper`

### Learning, examples and other (2)

- **claude motion design** (repository, MIT) A Claude Code skill to make motion design videos in pure code: HTML + Playwright + ffmpeg. No After Effects, no Remotion license. _Use when:_ you want Claude Code to make motion-design videos in pure code with HTML, Playwright and ffmpeg, without After Effects or Remotion. <https://github.com/howseen-ai/claude-motion-design> `id:howseen-ai-claude-motion-design`
- **Google Meet Scheduler** (repository, unknown) 😴 Attends classes for you. _Use when:_ you want to study a script that automatically joins scheduled Google Meet classes; consider your institution's rules first. <https://github.com/AmanRaj1608/Google-Meet-Scheduler> `id:amanraj1608-google-meet-scheduler`

