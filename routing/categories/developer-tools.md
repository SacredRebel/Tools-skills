# Category: Developer Tools

General developer utilities, frameworks, MCP-adjacent dev tools and web stack picks.

- Entries: 194 | Featured: 19
- Related topics (cross-category, read these too when they match): [`affiliate-programs-and-tracking`](../topics/affiliate-programs-and-tracking.md), [`mcp-servers`](../topics/mcp-servers.md), [`browser-and-web-automation`](../topics/browser-and-web-automation.md), [`ui-design-and-design-to-code`](../topics/ui-design-and-design-to-code.md), [`ecommerce`](../topics/ecommerce.md), [`affiliate-content-and-seo`](../topics/affiliate-content-and-seo.md), [`website-polish-ui-ux-and-motion`](../topics/website-polish-ui-ux-and-motion.md), [`agent-team-for-devin-3d-pipeline`](../topics/agent-team-for-devin-3d-pipeline.md), [`whiteboards-canvases-and-dashboards`](../topics/whiteboards-canvases-and-dashboards.md)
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

- **ai** (sdk) The AI Toolkit for TypeScript. From the creators of Next.js, the AI SDK is a free open-source library for building AI-powered applications and agents _Use when:_ building AI features in TypeScript apps with one provider-agnostic SDK. <https://github.com/vercel/ai> `id:vercel-ai`
- **astro-erudite** (example, MIT) An opinionated, unstyled static blogging template built with Astro and native CSS. _Use when:_ you want an unstyled Astro blog template to restyle for your niche. <https://github.com/jktrn/astro-erudite> `id:jktrn-astro-erudite`
- **Chrome DevTools MCP** (agent-tool, Apache-2.0) Official Chrome DevTools MCP server that lets coding agents inspect network requests, console, performance and the DOM in a live Chrome. _Use when:_ an agent should read real network calls and debug pages in Chrome. <https://github.com/ChromeDevTools/chrome-devtools-mcp> `id:chromedevtools-chrome-devtools-mcp`
- **colour** (library, BSD-3-Clause) Colour science for Python: colour conversions and colour-difference metrics such as CIE ΔE 2000. _Use when:_ you must measure colour difference (CIE ΔE 2000) between a render and a reference. <https://github.com/colour-science/colour> `id:colour-science-colour`
- **FreeSewing** (library, MIT) JavaScript library and monorepo for parametric sewing patterns: designs are code, driven by measurements and options, with sampling, SVG output and a developer API. Development moved to Codeberg; GitHub holds the original repo. _Use when:_ an agent should generate custom-fit garment patterns programmatically. <https://github.com/freesewing/freesewing> `id:freesewing-freesewing`
- **fuwari** (example, MIT) Static blog template built with Astro, fast and easy to restyle for a content site. _Use when:_ you want a fast static Astro blog template for an affiliate content site. <https://github.com/saicaca/fuwari> `id:saicaca-fuwari`
- **Ghost** (platform, MIT) Mature open-source publishing platform for blogs, memberships, paid subscriptions and newsletters. _Use when:_ you want a mature publishing platform with newsletters and memberships. <https://github.com/TryGhost/Ghost> `id:tryghost-ghost`
- **lighthouse** (utility, Apache-2.0) Automated auditing, performance metrics, and best practices for the web. _Use when:_ auditing page speed, SEO and accessibility. <https://github.com/GoogleChrome/lighthouse> `id:googlechrome-lighthouse`
- **mitmproxy2swagger** (utility) Converts mitmproxy captures or HAR files into an OpenAPI 3.0 spec to reverse-engineer REST APIs. _Use when:_ you have captured traffic and want an OpenAPI spec without an LLM. <https://github.com/alufers/mitmproxy2swagger> `id:alufers-mitmproxy2swagger`
- **next.js** (framework, MIT) The React framework from Vercel for full-stack web apps with routing, server rendering and API routes. _Use when:_ building a React app with server rendering and routing. <https://github.com/vercel/next.js> `id:vercel-next-js`
- **Ollama** (app) Runs and manages open models such as Llama, Qwen and Mistral locally with a simple CLI and local API. _Use when:_ an agent or app needs a local model endpoint with no cloud dependency. <https://github.com/ollama/ollama> `id:ollama-ollama`
- **opencv** (library, Apache-2.0) Open Source Computer Vision Library: image alignment, feature detection and measurement for Python, C++ and more. _Use when:_ you need to align a render to a mockup, detect landmarks or measure offsets in pixels. <https://github.com/opencv/opencv> `id:opencv-opencv`
- **playwright mcp** (agent-tool, Apache-2.0) Playwright MCP server _Use when:_ Give coding agents controlled browser interaction and UI testing through Playwright MCP. <https://github.com/microsoft/playwright-mcp> `id:github-microsoft-playwright-mcp`
- **reverse api engineer** (agent-skill, MIT) Reverse engineer any website into a typed API client. Works with Claude Code, Codex, Cursor and OpenCode. _Use when:_ Generate a typed client from APIs you own or are authorized to access; avoid bypassing access controls. <https://github.com/kalil0321/reverse-api-engineer> `id:github-kalil0321-reverse-api-engineer`
- **tailwindcss** (framework, MIT) A utility-first CSS framework for rapid UI development. _Use when:_ styling with utility classes. <https://github.com/tailwindlabs/tailwindcss> `id:tailwindlabs-tailwindcss`
- **task** (utility, MIT) Fast cross-platform task runner configured with a Taskfile; can skip steps whose sources and outputs have not changed. _Use when:_ you want a cross-platform task runner that skips unchanged steps using source and output checksums, with no make or bash dependency. <https://github.com/go-task/task> `id:go-task-task`
- **ui** (component-library, MIT) Composable, accessible components with thoughtful defaults. Build your own component library with code you can customize, extend, and make your own. _Use when:_ you want copy-paste accessible React components agents know well. <https://github.com/shadcn-ui/ui> `id:shadcn-ui-ui`
- **vite** (utility, MIT) Fast frontend build tool and dev server with instant hot reload, the default for many modern JS projects. _Use when:_ you want a fast frontend dev server and build tool. <https://github.com/vitejs/vite> `id:vitejs-vite`
- **Yjs** (framework, MIT) MIT-licensed CRDT shared data types for offline-capable collaborative software, with ecosystem providers for persistence, websockets, WebRTC and editor bindings. _Use when:_ a whiteboard document must sync across tabs, devices or users, remain editable offline, or merge concurrent edits without central conflict resolution. <https://github.com/yjs/yjs> `id:yjs-yjs`

## Full list by group (every entry in this category)

Large list (194 entries): every entry is listed below in brief. Open the group file for full descriptions of any candidate.

### Agent skills and collections (10) - full detail: [developer-tools/agent-skills-and-collections.md](developer-tools/agent-skills-and-collections.md)

- **reverse api engineer** (agent-skill): Generate a typed client from APIs you own or are authorized to access; avoid bypassing access controls. `id:github-kalil0321-reverse-api-engineer`
- **awesome-regression-testing** (collection): you want a curated list of visual regression testing tools. `id:mojoaxel-awesome-regression-testing`
- **CADCraft Corpus** (collection): you need sample DXF and DWG files for testing CAD import and export. `id:storytold-cadcraft-corpus`
- **Claude Quickstarts** (collection): you want a working Claude API app to start from instead of building from scratch. `id:anthropics-claude-quickstarts`
- **Craft Contrib** (collection): you want to take part in decisions about the Craft apps or see how they are governed. `id:storytold-craft-contrib`
- **github-media** (collection): you want the intro videos and screenshots used in ArtCraft READMEs. `id:storytold-github-media`
- **launchpad** (agent-skill): you want Claude Code to walk an app from a laptop to live hosting, payments and analytics step by step. `id:shiplaunchpad-launchpad`
- **OpenCloth** (collection): learning how cloth simulation works. `id:mmmovania-opencloth`
- **PhotoCraft Corpus** (collection): you need ground-truth PSD files to test a PSD reader or renderer. `id:storytold-photocraft-corpus`
- **system design primer** (collection): you are learning large-scale system design or preparing for a system design interview. `id:donnemartin-system-design-primer`

### MCP servers and agent tools (13) - full detail: [developer-tools/mcp-servers-and-agent-tools.md](developer-tools/mcp-servers-and-agent-tools.md)

- **Chrome DevTools MCP** (agent-tool): an agent should read real network calls and debug pages in Chrome. `id:chromedevtools-chrome-devtools-mcp`
- **playwright mcp** (agent-tool): Give coding agents controlled browser interaction and UI testing through Playwright MCP. `id:github-microsoft-playwright-mcp`
- **AutoCraft** (agent-tool): an open-source repo has a huge issue and PR backlog that models could triage under strict write checks. `id:storytold-autocraft`
- **fast-anything** (agent-tool): an app is slow in a few hot functions and a full rewrite is too risky or expensive. `id:el4cteo-fast-anything`
- **firecrawl mcp server** (agent-tool): Connect agents to web search, page extraction and crawl workflows through Firecrawl MCP; verify API quota. `id:github-firecrawl-firecrawl-mcp-server`
- **GitMCP** (agent-tool): an AI coding tool keeps guessing at a library's API and you want it to read the repo's own docs via MCP. `id:idosal-git-mcp`
- **Hostinger MCP server** (agent-tool): an agent should deploy or administer Hostinger websites, DNS or VPS infrastructure through conversation rather than the hPanel dashboard. `id:hostinger-mcp`
- **HTML Anything** (agent-tool): you need documents, logs or source files turned into interactive, shareable HTML. `id:html-anything`
- **mcp chrome** (agent-tool): Let a trusted agent interact with the user's browser tabs using a Chrome extension and MCP; review browser permissions. `id:github-hangwin-mcp-chrome`
- **Netlify MCP server** (agent-tool): Claude should deploy a finished static site straight to Netlify. `id:netlify-mcp-server`
- **REA** (agent-tool): you want an agent to reverse engineer how an application or piece of software behaves. `id:rea`
- **rust-anything** (agent-tool): porting slow code to Rust and every step must keep the original behaviour. `id:rust-anything`
- **threejs-devtools-mcp** (agent-tool): an agent should inspect and tune a live Three.js scene, capture frames and run Playwright helpers. `id:dmitriygolub-threejs-devtools-mcp`

### Frameworks, libraries and SDKs (91) - full detail: [developer-tools/frameworks-libraries-and-sdks.md](developer-tools/frameworks-libraries-and-sdks.md)

- **ai** (sdk): building AI features in TypeScript apps with one provider-agnostic SDK. `id:vercel-ai`
- **colour** (library): you must measure colour difference (CIE ΔE 2000) between a render and a reference. `id:colour-science-colour`
- **FreeSewing** (library): an agent should generate custom-fit garment patterns programmatically. `id:freesewing-freesewing`
- **next.js** (framework): building a React app with server rendering and routing. `id:vercel-next-js`
- **opencv** (library): you need to align a render to a mockup, detect landmarks or measure offsets in pixels. `id:opencv-opencv`
- **tailwindcss** (framework): styling with utility classes. `id:tailwindlabs-tailwindcss`
- **ui** (component-library): you want copy-paste accessible React components agents know well. `id:shadcn-ui-ui`
- **Yjs** (framework): a whiteboard document must sync across tabs, devices or users, remain editable offline, or merge concurrent edits without central conflict resolution. `id:yjs-yjs`
- **amazon-paapi** (sdk): you need Amazon product data for review or comparison pages. `id:jorgerosal-amazon-paapi`
- **amw** (library): you want drop-in Amazon product widgets for a website. `id:ltoinel-amw`
- **Android-Image-Cropper** (library): an Android app needs cropping, as an alternative to Compose-Cropper. `id:arthurhub-android-image-cropper`
- **Android-Image-Cropper** (library): you want the actively maintained Android cropper. `id:canhub-android-image-cropper`
- **apaapi** (library): a PHP site must call Amazon's affiliate product API. `id:jakiboy-apaapi`
- **astro** (framework): building fast content-focused sites. `id:withastro-astro`
- **AsyncAPI Generator** (library): you need documentation or code generated from AsyncAPI specifications for event-driven APIs. `id:asyncapi-generator`
- **Automerge** (framework): you want repo-like document history, offline-first synchronization and automatic merging for a durable board document rather than editor-focused CRDT  `id:automerge-automerge`
- **axe-core** (library): automating accessibility checks. `id:dequelabs-axe-core`
- **BackstopJS** (framework): regression-testing web page layouts by screenshots; aimed at CSS, so likely more than a 3D pipeline needs. `id:garris-backstopjs`
- **bin-pack-with-constraints** (library): you need to nest pattern pieces on a fabric width to save material. `id:freesewing-bin-pack-with-constraints`
- **bloggrify** (framework): you want to run a blog from Markdown files with themes, SEO and a newsletter. `id:bloggrify-bloggrify`
- **Blood** (framework): Watch or experiment with it; do not build a product on it yet. `id:anomalyco-blood`
- **canvg** (library): you must rasterize SVG on a canvas in JavaScript. `id:canvg-canvg`
- **Compose-Cropper** (library): an Android app needs a customizable image cropper. `id:smarttoolfactory-compose-cropper`
- **Craft Extensions** (library): you want to build themes or plug-ins for the Craft apps. `id:storytold-craft-extensions`
- **Craft Fonts** (library): a Rust app needs the bundled, redistributable fonts the Craft apps use. `id:storytold-craft-fonts`
- **Craft Libs** (library): you want to reuse or study the Rust building blocks behind the Craft apps. `id:storytold-craft-libs`
- **cropperjs** (library): a web app needs a standard image cropping widget. `id:fengyuanchen-cropperjs`
- **Croppie** (library): you want a lightweight avatar-style cropper. `id:foliotek-croppie`
- **cypress** (framework): writing end-to-end browser tests. `id:cypress-io-cypress`
- **docx** (library): a Word document must be generated from code in Node or the browser. `id:dolanmiu-docx`
- **DOMPurify** (library): untrusted HTML or SVG must be cleaned before it is inserted into a page. `id:cure53-dompurify`
- **drizzle-orm** (library): you want a typed SQL toolkit for TypeScript. `id:drizzle-team-drizzle-orm`
- **ElevenLabs Python SDK** (sdk): scripting ElevenLabs agents and voices from Python. `id:elevenlabs-elevenlabs-python`
- **expo** (framework): building mobile apps with React Native tooling. `id:expo-expo`
- **fabric.js** (library): building an in-browser image or design editor. `id:fabricjs-fabric-js`
- **fastapi** (framework): building Python APIs with automatic OpenAPI docs. `id:fastapi-fastapi`
- **filerobot-image-editor** (library): you want to embed a full image editor in a web app. `id:scaleflex-filerobot-image-editor`
- **flask** (framework): you want a minimal Python web framework. `id:pallets-flask`
- **flutter** (framework): building one app for iOS, Android and web in Dart. `id:flutter-flutter`
- **flutter_image_cropper** (library): a Flutter app needs native cropping. `id:hnvn-flutter-image-cropper`
- **har-to-openapi** (library): you want a deterministic HAR to OpenAPI step in a pipeline. `id:jonluca-har-to-openapi`
- **heic-to** (library): iPhone HEIC photos must be converted to JPEG or PNG client-side. `id:hoppergee-heic-to`
- **hono** (framework): building small fast APIs on edge runtimes. `id:honojs-hono`
- **html-to-image** (library): an app or agent needs to capture a rendered page element as an image. `id:bubkoo-html-to-image`
- **indd-utils** (library): you must read or convert InDesign documents on a machine without Adobe software. `id:storytold-indd-utils`
- **jest-image-snapshot** (library): you want image snapshot assertions in Jest for visual regression. `id:americanexpress-jest-image-snapshot`
- **js-beautify** (library): minified JS, CSS or HTML must be reformatted for reading. `id:beautifier-js-beautify`
- **js-yaml** (library): YAML config must be read or written from JavaScript. `id:nodeca-js-yaml`
- **jsdiff** (library): two texts must be compared and the changes shown or patched. `id:kpdecker-jsdiff`
- **jsQR** (library): a QR code must be read from an image or camera frame in the browser. `id:cozmo-jsqr`
- **JSZip** (library): code must pack or unpack zip archives in the browser or Node. `id:stuk-jszip`
- **lamejs** (library): audio must be encoded to MP3 in the browser without ffmpeg. `id:zhuker-lamejs`
- **libvips** (library): you need very fast, low-memory image processing. `id:libvips-libvips`
- **lunasvg** (library): a C++ project needs to render or edit SVG. `id:sammycage-lunasvg`
- **marked** (library): Markdown must be rendered to HTML in the browser or Node. `id:markedjs-marked`
- **Nice Vibrations** (sdk): Use only for reference: archived haptic tooling and SDK code for mobile vibration. `id:nice-vibrations`
- **node-potrace** (library): a Node script or agent tool needs to vectorize bitmaps. `id:iwsfg-node-potrace`
- **paapi5-php-sdk** (sdk): a PHP site pulls Amazon product data for affiliate content. `id:thewirecutter-paapi5-php-sdk`
- **PapaParse** (library): CSV or TSV must be parsed or generated in the browser or Node. `id:mholt-papaparse`
- **paper.js** (library): you want scriptable vector drawing on the web. `id:paperjs-paper-js`
- **PhoneNumberKit** (library): Parse, validate and format international telephone numbers in Swift apps. `id:github-marmelroy-phonenumberkit`
- **photon** (library): you want image filters running in WebAssembly. `id:silvia-odwyer-photon`
- **pixelmatch** (library): comparing two screenshots pixel by pixel in Node or the browser, as Playwright does internally. `id:mapbox-pixelmatch`
- **potrace** (library): a web page must vectorize images client-side. `id:kilobtye-potrace`
- **potrace** (library): you want the reference Potrace tracer as a dependency. `id:skyrpex-potrace`
- **Prisma** (library): you want a popular typed ORM with a schema file and migrations. `id:prisma-prisma`
- **pypotrace** (library): a Python pipeline needs Potrace vectorization. `id:flupke-pypotrace`
- **python-amazon-paapi** (library): a Python script needs Amazon product data and affiliate links. `id:sergioteula-python-amazon-paapi`
- **python-amazonify** (library): a script must turn product URLs into your tagged Amazon links. `id:rdegges-python-amazonify`
- **qrcode-generator** (library): a QR code image or SVG must be generated client-side. `id:kazuhikoarase-qrcode-generator`
- **Qt for Python (PySide6)** (library): building a native-feeling Python desktop app for Windows, macOS or Linux. `id:qt-for-python-pyside6`
- **React** (library): you need the React source and docs behind most modern web UIs. `id:facebook-react`
- **reg-suit** (framework): you want CI visual regression reports with a hosted snapshot store. `id:reg-viz-reg-suit`
- **resvg** (library): you need reliable SVG to PNG conversion in a pipeline. `id:linebender-resvg`
- **Rete.js** (framework): the canvas is primarily a visual programming or dataflow editor with typed ports and processing semantics rather than a general whiteboard. `id:retejs-rete`
- **ros2** (framework): building robots on the standard open robotics stack. `id:ros2-ros2`
- **satori** (library): an agent must render a layout to SVG or an OG image without a browser. `id:vercel-satori`
- **scikit-image** (library): you need SSIM and other image-similarity metrics in Python. `id:scikit-image-scikit-image`
- **Scrapling** (framework): Build website extraction and data collection tools for permitted sources, observing service terms and rate limits. `id:github-d4vinci-scrapling`
- **sharp** (library): an agent or app needs fast image conversion and resizing in Node. `id:lovell-sharp`
- **SheetJS** (library): Excel files must be read or produced in the browser or Node. `id:sheetjs-sheetjs`
- **SQLite** (library): an app or agent needs a zero-server local database or fast full-text search over local data. `id:sqlite`
- **storybook** (framework): developing and documenting UI components in isolation. `id:storybookjs-storybook`
- **svelte** (framework): building UIs with a compiler-based framework. `id:sveltejs-svelte`
- **svgpathtools** (library): a script must analyze, simplify or transform SVG paths programmatically. `id:mathandy-svgpathtools`
- **text-to-svg** (library): you need text outlined as SVG paths. `id:shrhdk-text-to-svg`
- **thorvg** (library): embedding lightweight SVG and Lottie rendering in an app. `id:thorvg-thorvg`
- **unkernel** (library): a web page or Node app needs a disposable Linux environment without a server or container. `id:pithings-unkernel`
- **Vapi TypeScript server SDK** (sdk): you script Vapi call campaigns from code. `id:vapiai-server-sdk-typescript`
- **Vibration** (library): a Unity game needs custom Android and iOS mobile vibration patterns. `id:vibration`
- **zx** (library): you want shell-style scripts written in JavaScript that run on Windows too. `id:google-zx`

### Apps, platforms, APIs and websites (63) - full detail: [developer-tools/apps-platforms-apis-and-websites.md](developer-tools/apps-platforms-apis-and-websites.md)

- **Ghost** (platform): you want a mature publishing platform with newsletters and memberships. `id:tryghost-ghost`
- **lighthouse** (utility): auditing page speed, SEO and accessibility. `id:googlechrome-lighthouse`
- **mitmproxy2swagger** (utility): you have captured traffic and want an OpenAPI spec without an LLM. `id:alufers-mitmproxy2swagger`
- **Ollama** (app): an agent or app needs a local model endpoint with no cloud dependency. `id:ollama-ollama`
- **task** (utility): you want a cross-platform task runner that skips unchanged steps using source and output checksums, with no make or bash dependency. `id:go-task-task`
- **vite** (utility): you want a fast frontend dev server and build tool. `id:vitejs-vite`
- **Bloatynosy** (utility): documenting or reviewing Windows tweak tools; changes system settings, so run only with the owner's approval. `id:builtbybel-bloatynosy`
- **bun** (utility): you want a fast JavaScript runtime and package manager. `id:oven-sh-bun`
- **cli** (utility): scripting GitHub from the terminal. `id:cli-cli`
- **codehygiene** (utility): you want a fast offline readability check on code, locally or as a skill inside a coding agent. `id:brianbell-x-codehygiene`
- **Craft ARC Runner** (utility): you want a minimal self-hosted Actions runner image for Rust CI. `id:storytold-craft-arc-runner`
- **Craft Common Actions** (utility): you want a worked example of shared release pipelines for a family of native apps. `id:storytold-craft-common-actions`
- **Craft i18n** (utility): you want to translate or reuse the shared UI strings of the Craft apps. `id:storytold-craft-i18n`
- **Craft PR Review** (app): you review a lot of PRs across several repositories. `id:storytold-craft-pr-review-tool`
- **Craft Repo Status** (app): you maintain many repos and want a tray view of PR and build health. `id:storytold-craft-repo-status-app`
- **DeepWiki** (website): you want generated documentation and a Q&A chat to learn a large codebase quickly. `id:deepwiki`
- **deno** (utility): you want a secure TypeScript runtime. `id:denoland-deno`
- **Discord GitHub Ticket Relay** (app): your community lives in Discord but your bugs live in GitHub. `id:storytold-discord-github-ticket-relay`
- **FreeSewing developer docs** (website): an agent needs to generate or customise sewing patterns in code. `id:freesewing-dev`
- **Git** (utility): Version anything locally, or pull the stored GitHub credential (`git credential fill`) to authenticate API calls when gh isn't logged in. `id:git-scm`
- **GitDiagram** (app): you need to understand how an unfamiliar codebase fits together before reading the files. `id:ahmedkhaleel2004-gitdiagram`
- **GitHub** (platform): you need the default home for source control, code review, CI/CD and distribution of the collection's open-source projects. `id:github`
- **GitHub CLI (gh)** (utility): Read or write files in a GitHub repo without a local clone — `gh api repos/.../contents/...` PUTs updated JSON straight to main. `id:github-cli`
- **GitHub1s** (app): you want to read a repo in a VS Code-like view without cloning it. `id:conwnet-github1s`
- **Gitingest** (utility): you want to paste a whole repository into an LLM as one text block, locally or via the URL trick. `id:coderamp-labs-gitingest`
- **GitReverse** (app): you want to recreate or learn from an existing project by reverse-engineering the prompt that could build it. `id:filiksyos-gitreverse`
- **googleapis** (api): you need the public protobuf interface definitions for Google APIs to generate clients or inspect services. `id:googleapis-googleapis`
- **ImageMagick** (utility): you want a command-line image compare and convert tool with metrics. `id:imagemagick-imagemagick`
- **impact.com integrations hub and API reference** (api): scripting impact.com partner tracking and reporting. `id:impact-integrations-hub`
- **IRSA Manager** (utility): pods on a self-managed Kubernetes cluster need AWS IAM roles. `id:storytold-irsa-manager`
- **jambonz feature server** (platform): you want an open-source phone platform to connect AI agents to carriers. `id:jambonz-jambonz-feature-server`
- **Jellykit** (app): a file task (PDF, image, data conversion) must be done locally in the browser without sending the file to a server. `id:jellykitsite-jellykit`
- **jq** (utility): agents must slice JSON on the command line. `id:jqlang-jq`
- **just** (utility): you want a readable command runner for make-style recipes that works on Windows with a configured shell. `id:casey-just`
- **loki** (utility): you want visual regression tests for Storybook components. `id:oblador-loki`
- **magpie** (utility): you want Claude Code or Codex to run on a different model plan than the one it was sold with. `id:yetone-magpie`
- **mitmproxy** (utility): capturing your own app or device traffic for API analysis. `id:mitmproxy-mitmproxy`
- **Netlify** (platform): you need a hosted deploy target for a static or Jamstack site with Git-based builds; Netlify CLI and MCP entries cover automation. `id:netlify`
- **Netlify CLI** (utility): an agent has shell access and should run deploys with a CLI. `id:netlify-cli`
- **Netlify MCP and agent setup docs** (website): you need current connection steps for the Netlify MCP server in a specific agent. `id:netlify-mcp-docs`
- **odiff** (utility): you need very fast image comparison from the command line or Node. `id:dmtrkovalenko-odiff`
- **OmniRoute** (platform): you want Claude Code or another agent to keep working across many providers and free quotas through one endpoint. `id:cheaper-inference-omniroute`
- **openapi-mcp-generator** (utility): you have an OpenAPI spec and want an MCP server for it. `id:harsha-iiiv-openapi-mcp-generator`
- **pdf2svg** (utility): you need to extract PDF pages as SVG. `id:dawbarton-pdf2svg`
- **PhoneBox** (app): you want a spare Android phone to act as a local control surface for PC monitoring, AI coding session status, media keys and automation triggers. `id:phonebox`
- **PyInstaller** (utility): you need to ship a Python tool to users who do not have Python installed. `id:pyinstaller`
- **Python** (platform): Script the connective tissue of a media workflow — parse captions, split storyboard MHTML into sprite images, embed base64 frames, or drive CLI tools  `id:python`
- **ripgrep** (utility): searching codebases fast, as coding agents do. `id:burntsushi-ripgrep`
- **Routr** (platform): you need to run your own SIP routing under a voice-agent project. `id:fonoster-routr`
- **ruff** (utility): linting and formatting Python quickly. `id:astral-sh-ruff`
- **scour** (utility): you want a Python-based SVG minifier. `id:scour-project-scour`
- **SingleFile** (app): you want to keep a source page as evidence before it changes or disappears. `id:gildas-lormeau-singlefile`
- **Stack Picker** (app): you want a clickable stack chooser for your own site or a lead magnet. `id:jensheitmann-stack-picker`
- **Supabase** (platform): an agent-built app needs a ready backend with auth and a database. `id:supabase-supabase`
- **svg2tikz** (utility): SVG artwork must be embedded in a LaTeX document as vector TikZ. `id:xyz2tex-svg2tikz`
- **svgexport** (utility): you want a quick SVG-to-bitmap export step in a script. `id:piqnt-svgexport`
- **svgo** (utility): generated or traced SVGs need to be made small and clean. `id:svg-svgo`
- **T3 Code** (app): you want one fast front end for several coding agents instead of separate terminals. `id:pingdotgg-t3code`
- **Toolbench** (website): a Claude user needs a quick local utility, such as packing files into a prompt or estimating tokens, without installing anything. `id:toolbench-claude-artifact`
- **uithub** (app): you need a quick, filterable text dump of a repo to give an AI assistant as context. `id:janwilmake-uithub`
- **uv** (utility): you want fast Python environments and installs. `id:astral-sh-uv`
- **Visual-Regression-Tracker** (app): you want a self-hosted tool to review screenshot differences across builds. `id:visual-regression-tracker-visual-regression-tracker`
- **voicesummary** (utility): you want to score and analyze what your calling agents said. `id:drdroidlab-voicesummary`

### Learning, examples and other (17) - full detail: [developer-tools/learning-examples-and-other.md](developer-tools/learning-examples-and-other.md)

- **astro-erudite** (example): you want an unstyled Astro blog template to restyle for your niche. `id:jktrn-astro-erudite`
- **fuwari** (example): you want a fast static Astro blog template for an affiliate content site. `id:saicaca-fuwari`
- **Adobe CEP Samples** (example): you want working examples of scripted extension panels for Adobe Creative Cloud apps, such as Premiere Pro or After Effects. `id:adobe-cep-samples`
- **AWS Observability Accelerator (Terraform fork)** (repository): you want opinionated Terraform modules for AWS monitoring; for current releases prefer the upstream repository. `id:storytold-terraform-aws-observability-accelerator`
- **crafthub** (repository): Use only to follow ArtCraft repository history; it holds no tools. `id:storytold-crafthub`
- **egui (fork)** (repository): you want a simple, fast Rust GUI that also runs in the browser; for current releases prefer the upstream repository. `id:storytold-egui`
- **Frequency Anti-Cheat** (repository): you want a basic game anti-cheat reference; it has nothing to do with audio frequency. `id:frequency-anti-cheat`
- **HarfBuzz (fork)** (repository): you want the shaping engine the Craft apps' text stack depends on; for current releases prefer the upstream repository. `id:storytold-harfbuzz`
- **HEAD** (repository): you need a quick guide to which HTML head elements to include and why. `id:joshbuchea-head`
- **html_test** (example): Use only as a scratch HTML example; it has no documentation. `id:storytold-html-test`
- **HTML5 Drag and Drop Anything** (example): learning or teaching HTML5 drag-and-drop with working code and slides. `id:html5-drag-and-drop-anything`
- **Nextjs-tailwindcss-blog-template** (example): you want an SEO-ready Next.js blog template. `id:codebucks27-nextjs-tailwindcss-blog-template`
- **satus** (repository): you want an advanced Next.js starter for content-driven sites from the Lenis team. `id:darkroomengineering-satus`
- **ShipFast** (digital-product): you want a pre-wired Next.js SaaS starter (auth, Stripe, email) instead of assembling the plumbing yourself. `id:shipfast`
- **wgpu (fork)** (repository): you need portable GPU rendering in Rust, native and in the browser; for current releases prefer the upstream repository. `id:storytold-wgpu`
- **winit (fork)** (repository): building native Rust apps that need windows and input on every OS; for current releases prefer the upstream repository. `id:storytold-winit`
- **winprint.rs (fork)** (repository): a Rust app must print to Windows printers; for current releases prefer the upstream repository. `id:storytold-winprint-rs`

