# Category: Browser & Web Automation

Browser agents, headless browsers, crawlers and scrapers for letting LLMs use and read the web.

- Entries: 22 | Featured: 8
- Related topics (cross-category, read these too when they match): [`mcp-servers`](../topics/mcp-servers.md), [`browser-and-web-automation`](../topics/browser-and-web-automation.md)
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

- **apify-mcp-server** (agent-tool, MIT) The Apify MCP server enables your AI agents to extract data from social media, search engines, maps, e-commerce sites, or any other website using thousands of ready-made scrapers, crawlers, and automation tools available on the Apify Store. _Use when:_ an agent should call thousands of ready scrapers through MCP. <https://github.com/apify/apify-mcp-server> `id:apify-apify-mcp-server`
- **browser-use** (framework, MIT) Browser Use: open source browser agent infrastructure _Use when:_ an LLM must operate a real browser to finish web tasks. <https://github.com/browser-use/browser-use> `id:browser-use-browser-use`
- **crawlee** (framework, Apache-2.0) Crawlee—A web scraping and browser automation library for Node.js to build reliable crawlers. In JavaScript and TypeScript. Extract data for AI, LLMs, RAG, or GPTs. Download HTML, PDF, JPG, PNG, and other files from websites. Works with Puppeteer, Playwright, Cheerio, JSDOM, and raw HTTP. Both headful and headless mode. With proxy rotation. _Use when:_ building reliable scrapers and browser automation in Node.js. <https://github.com/apify/crawlee> `id:apify-crawlee`
- **nanobrowser** (app, Apache-2.0) Open-source AI agent for web automation. Use your real, logged-in browser to automate daily tasks. _Use when:_ an agent should automate tasks in your own logged-in Chrome. <https://github.com/nanobrowser/nanobrowser> `id:nanobrowser-nanobrowser`
- **Scrapegraph-ai** (library, MIT) Python scraping library that uses LLMs to extract data from pages described in plain language. _Use when:_ you want LLM-driven scraping that adapts to page layout. <https://github.com/ScrapeGraphAI/Scrapegraph-ai> `id:scrapegraphai-scrapegraph-ai`
- **scrapy** (framework, BSD-3-Clause) Scrapy, a fast high-level web crawling & scraping framework for Python. _Use when:_ you need the classic fast Python crawling framework. <https://github.com/scrapy/scrapy> `id:scrapy-scrapy`
- **skyvern** (platform, AGPL-3.0) Automates browser-based workflows with LLMs and computer vision, including on sites with no API. _Use when:_ automating browser workflows on sites with no API. <https://github.com/Skyvern-AI/skyvern> `id:skyvern-ai-skyvern`
- **stagehand** (sdk, MIT) The SDK to extract data and interact with any site on the web. Get started with Claude Code, Codex, Eve, Mastra, and more. _Use when:_ you want an SDK to act on and extract from web pages with natural language. <https://github.com/browserbase/stagehand> `id:browserbase-stagehand`

## Full list by group (every entry in this category)

### MCP servers and agent tools (4)

- **apify-mcp-server** (agent-tool, MIT) The Apify MCP server enables your AI agents to extract data from social media, search engines, maps, e-commerce sites, or any other website using thousands of ready-made scrapers, crawlers, and automation tools available on the Apify Store. _Use when:_ an agent should call thousands of ready scrapers through MCP. <https://github.com/apify/apify-mcp-server> `id:apify-apify-mcp-server`
- **browser-harness** (agent-tool, MIT) Let Claude Code, Codex or Cursor use your real Chrome, logged in as you. One prompt to set up. Open source, MIT. _Use when:_ Claude Code or Codex should drive your real logged-in Chrome. <https://github.com/browser-use/browser-harness> `id:browser-use-browser-harness`
- **mcp** (agent-tool, Apache-2.0) Browser MCP is a Model Context Provider (MCP) server that allows AI applications to control your browser _Use when:_ an MCP client should control your local browser. <https://github.com/BrowserMCP/mcp> `id:browsermcp-mcp`
- **OpenCLI** (agent-tool, Apache-2.0) Make Any Website into CLI & Use your logged-in browser by AI agent. _Use when:_ you want any website exposed as a CLI using your logged-in browser. <https://github.com/jackwener/OpenCLI> `id:jackwener-opencli`

### Frameworks, libraries and SDKs (12)

- **browser-use** (framework, MIT) Browser Use: open source browser agent infrastructure _Use when:_ an LLM must operate a real browser to finish web tasks. <https://github.com/browser-use/browser-use> `id:browser-use-browser-use`
- **crawlee** (framework, Apache-2.0) Crawlee—A web scraping and browser automation library for Node.js to build reliable crawlers. In JavaScript and TypeScript. Extract data for AI, LLMs, RAG, or GPTs. Download HTML, PDF, JPG, PNG, and other files from websites. Works with Puppeteer, Playwright, Cheerio, JSDOM, and raw HTTP. Both headful and headless mode. With proxy rotation. _Use when:_ building reliable scrapers and browser automation in Node.js. <https://github.com/apify/crawlee> `id:apify-crawlee`
- **Scrapegraph-ai** (library, MIT) Python scraping library that uses LLMs to extract data from pages described in plain language. _Use when:_ you want LLM-driven scraping that adapts to page layout. <https://github.com/ScrapeGraphAI/Scrapegraph-ai> `id:scrapegraphai-scrapegraph-ai`
- **scrapy** (framework, BSD-3-Clause) Scrapy, a fast high-level web crawling & scraping framework for Python. _Use when:_ you need the classic fast Python crawling framework. <https://github.com/scrapy/scrapy> `id:scrapy-scrapy`
- **stagehand** (sdk, MIT) The SDK to extract data and interact with any site on the web. Get started with Claude Code, Codex, Eve, Mastra, and more. _Use when:_ you want an SDK to act on and extract from web pages with natural language. <https://github.com/browserbase/stagehand> `id:browserbase-stagehand`
- **crawlee-python** (framework, Apache-2.0) Crawlee—A web scraping and browser automation library for Python to build reliable crawlers. Extract structured data with LLMs via Pydantic AI, or control the browser in natural language with Stagehand. Works with BeautifulSoup, Parsel, Playwright, and raw HTTP. Download HTML, PDF, images, and other files. Proxy rotation included. _Use when:_ building reliable scrapers in Python. <https://github.com/apify/crawlee-python> `id:apify-crawlee-python`
- **llm-scraper** (library, MIT) TypeScript library that turns any webpage into typed structured data using an LLM and a schema. _Use when:_ turning a webpage into typed structured data with an LLM. <https://github.com/mishushakov/llm-scraper> `id:mishushakov-llm-scraper`
- **page-agent** (library, MIT) JavaScript in-page GUI agent. Control web interfaces with natural language. _Use when:_ you want an agent running inside a web page to control its UI. <https://github.com/alibaba/page-agent> `id:alibaba-page-agent`
- **playwright** (framework, Apache-2.0) Playwright is a framework for Web Testing and Automation. It allows testing Chromium, Firefox and WebKit with a single API. _Use when:_ you need dependable cross-browser automation and end-to-end tests. <https://github.com/microsoft/playwright> `id:microsoft-playwright`
- **puppeteer** (library, Apache-2.0) JavaScript API to control Chrome and Firefox for automation, screenshots and testing. _Use when:_ you drive Chrome from Node.js. <https://github.com/puppeteer/puppeteer> `id:puppeteer-puppeteer`
- **SeleniumBase** (framework, MIT) Python APIs for web automation, testing, and bypassing bot-detection. _Use when:_ you need Python browser automation and tests with batteries included. <https://github.com/seleniumbase/SeleniumBase> `id:seleniumbase-seleniumbase`
- **trafilatura** (library, Apache-2.0) Python & Command-line tool to gather text and metadata on the Web: Crawling, scraping, extraction, output as CSV, JSON, HTML, MD, TXT, XML _Use when:_ you need clean article text from web pages. <https://github.com/adbar/trafilatura> `id:adbar-trafilatura`

### Apps, platforms, APIs and websites (6)

- **nanobrowser** (app, Apache-2.0) Open-source AI agent for web automation. Use your real, logged-in browser to automate daily tasks. _Use when:_ an agent should automate tasks in your own logged-in Chrome. <https://github.com/nanobrowser/nanobrowser> `id:nanobrowser-nanobrowser`
- **skyvern** (platform, AGPL-3.0) Automates browser-based workflows with LLMs and computer vision, including on sites with no API. _Use when:_ automating browser workflows on sites with no API. <https://github.com/Skyvern-AI/skyvern> `id:skyvern-ai-skyvern`
- **browser** (app, AGPL-3.0) Lightpanda: the headless browser designed for AI and automation _Use when:_ agents need a very light headless browser. <https://github.com/lightpanda-io/browser> `id:lightpanda-io-browser`
- **BrowserAct** (platform) No-code AI web-scraping and browser-automation service shown in the reel as scraping any site without code. _Use when:_ you want no-code scraping or browser automation and accept a hosted service; respect site terms and robots rules. <https://www.browseract.com/> `id:browseract`
- **maxun** (platform, AGPL-3.0) Turn any website into a structured API. Extract, automate, search and monitor the web. _Use when:_ you want to turn a site into structured data without code. <https://github.com/getmaxun/maxun> `id:getmaxun-maxun`
- **steel-browser** (platform, Apache-2.0) Open Source Browser API for AI Agents & Apps. Steel Browser is a batteries-included browser sandbox that lets you automate the web without worrying about infrastructure. _Use when:_ you want a self-hosted browser API for agents. <https://github.com/steel-dev/steel-browser> `id:steel-dev-steel-browser`

