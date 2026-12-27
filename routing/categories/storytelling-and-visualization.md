# Category: Storytelling & Visualization

Charts, diagrams, whiteboards and visual explainers.

- Entries: 46 | Featured: 6
- Related topics (cross-category, read these too when they match): [`data-and-analytics`](../topics/data-and-analytics.md), [`storytelling-and-visualization`](../topics/storytelling-and-visualization.md), [`whiteboards-canvases-and-dashboards`](../topics/whiteboards-canvases-and-dashboards.md)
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

- **d3** (library, ISC) Bring data to life with SVG, Canvas and HTML. :bar_chart::chart_with_upwards_trend::tada: _Use when:_ you need full control over custom data visualization in the browser. <https://github.com/d3/d3> `id:d3-d3`
- **echarts** (library, Apache-2.0) Apache ECharts is a powerful, interactive charting and data visualization library for browser _Use when:_ you need rich interactive charts quickly. <https://github.com/apache/echarts> `id:apache-echarts`
- **excalidraw** (app, MIT) Open-source virtual whiteboard with hand-drawn diagrams, an embeddable React component, scene JSON, assets, export formats, collaboration hooks and extensive drawing tools. _Use when:_ you want a complete MIT-licensed whiteboard editor to embed or study for a local app, especially sketch-style diagrams, scene export and local persistence. <https://github.com/excalidraw/excalidraw> `id:excalidraw-excalidraw`
- **mermaid** (library, MIT) Generation of diagrams like flowcharts or sequence diagrams from text in a similar manner as markdown _Use when:_ LLMs should draw flowcharts and diagrams from text. <https://github.com/mermaid-js/mermaid> `id:mermaid-js-mermaid`
- **next-ai-draw-io** (app, Apache-2.0) Draw and edit draw.io diagrams by chatting with an AI, available as a web app, desktop app and MCP server. _Use when:_ an agent should generate and edit editable draw.io diagrams from text. <https://github.com/DayuanJiang/next-ai-draw-io> `id:dayuanjiang-next-ai-draw-io`
- **renpy** (framework) The Ren'Py visual novel engine: write branching stories in a simple script language and ship to desktop, mobile and web. _Use when:_ making a visual novel or branching story game. <https://github.com/renpy/renpy> `id:renpy-renpy`

## Full list by group (every entry in this category)

### Agent skills and collections (11)

- **Archify** (agent-skill, Apache-2.0) Agent skill that turns anything you want to understand, plan or share into an interactive visual; works with Claude Code, Codex, Cursor, OpenCode and Copilot. _Use when:_ you want an agent to explain a system or plan as an interactive page rather than plain text. <https://github.com/tt-a1i/archify> `id:tt-a1i-archify`
- **Awesome-Story-Generation** (collection) This repository collects an extensive list of awesome papers about Story Generation / Storytelling, exclusively focusing on the era of Large Language Models (LLMs). _Use when:_ researching LLM story generation methods. <https://github.com/yingpengma/Awesome-Story-Generation> `id:yingpengma-awesome-story-generation`
- **Codebase to Course** (agent-skill, unknown) Claude Code skill that turns a codebase into a single-page interactive HTML course with animations, quizzes and plain-English code translations. _Use when:_ someone needs to learn how a repository works through a guided page. <https://github.com/zarazhangrui/codebase-to-course> `id:zarazhangrui-codebase-to-course`
- **diagram-design** (agent-skill) Agent skill that draws diagrams as one self-contained HTML and SVG file in your brand: 52 diagram types, imports from draw.io, Mermaid, Excalidraw and PlantUML. _Use when:_ you need clean architecture or flow diagrams that match a brand instead of default Mermaid output. <https://github.com/cathrynlavery/diagram-design> `id:cathrynlavery-diagram-design`
- **HTML plan** (agent-skill, unknown) Agent skill that writes a self-contained HTML plan with a working prototype of the proposed solution. _Use when:_ an idea needs a plan that can be tried in the browser before it is built. <https://github.com/StivenKN/html-plan> `id:stivenkn-html-plan`
- **lieflat-charts** (agent-skill) Data visualization skill for AI agents that turns data into polished interactive charts. _Use when:_ an agent should turn data into polished interactive charts. <https://github.com/larashero3-dotcom/lieflat-charts> `id:larashero3-dotcom-lieflat-charts`
- **make-html** (agent-skill, unknown) Runtime-neutral agent skill for producing single-file HTML artifacts with diagrams, interactivity and browser validation. _Use when:_ any agent that reads local skills should answer with a shareable HTML file. <https://github.com/fuller-stack-dev/make-html> `id:fuller-stack-dev-make-html`
- **Onepage** (agent-skill, MIT) Agent skill that turns roadmaps, architecture notes, plans and research summaries into single-page or chaptered presentation HTML. _Use when:_ structured project material has to be presented as a polished report page. <https://github.com/wjhuang88/onepage-skill> `id:wjhuang88-onepage-skill`
- **screenwriting-skills** (agent-skill, MIT) Professional agent skills for screenwriting, television writing and dramaturgy _Use when:_ an agent should write or critique screenplays and TV scripts. <https://github.com/jtydhr88/screenwriting-skills> `id:jtydhr88-screenwriting-skills`
- **story-skills** (agent-skill, MIT) Agent Skills for end-to-end story writing in markdown, packaged as Codex and Claude Code plugins. _Use when:_ an agent should help plan and write stories end to end. <https://github.com/danjdewhurst/story-skills> `id:danjdewhurst-story-skills`
- **Visual Explainer** (agent-skill, MIT) Agent skill that generates self-contained HTML pages or slide decks for diagrams, diff reviews, plan audits, data tables and project recaps. _Use when:_ an agent's answer about a system or plan would be unreadable as terminal text. <https://github.com/nicobailon/visual-explainer> `id:nicobailon-visual-explainer`

### MCP servers and agent tools (1)

- **Plannotator** (agent-tool, Apache-2.0 OR MIT) Browser surface for annotating plans, specs, markdown, HTML artifacts and diffs and sending the feedback back to a coding agent. _Use when:_ you want to mark up an agent's plan or HTML page instead of describing changes in chat. <https://github.com/backnotprop/plannotator> `id:backnotprop-plannotator`

### Frameworks, libraries and SDKs (22)

- **d3** (library, ISC) Bring data to life with SVG, Canvas and HTML. :bar_chart::chart_with_upwards_trend::tada: _Use when:_ you need full control over custom data visualization in the browser. <https://github.com/d3/d3> `id:d3-d3`
- **echarts** (library, Apache-2.0) Apache ECharts is a powerful, interactive charting and data visualization library for browser _Use when:_ you need rich interactive charts quickly. <https://github.com/apache/echarts> `id:apache-echarts`
- **mermaid** (library, MIT) Generation of diagrams like flowcharts or sequence diagrams from text in a similar manner as markdown _Use when:_ LLMs should draw flowcharts and diagrams from text. <https://github.com/mermaid-js/mermaid> `id:mermaid-js-mermaid`
- **renpy** (framework) The Ren'Py visual novel engine: write branching stories in a simple script language and ship to desktop, mobile and web. _Use when:_ making a visual novel or branching story game. <https://github.com/renpy/renpy> `id:renpy-renpy`
- **bokeh** (library, BSD-3-Clause) Interactive Data Visualization in the browser, from Python _Use when:_ you need interactive Python visualizations in the browser. <https://github.com/bokeh/bokeh> `id:bokeh-bokeh`
- **diagrams** (library, MIT) art: Diagram as Code for prototyping cloud system architectures _Use when:_ drawing cloud architecture diagrams from Python code. <https://github.com/mingrammer/diagrams> `id:mingrammer-diagrams`
- **evidence** (framework, MIT) Business intelligence as code: build fast, interactive data visualizations in SQL and markdown _Use when:_ you want data reports written as Markdown and SQL. <https://github.com/evidence-dev/evidence> `id:evidence-dev-evidence`
- **Infographic** (framework, MIT) An Infographic Generation and Rendering Framework, bring words to life with AI! _Use when:_ generating infographics from structured data or text. <https://github.com/antvis/Infographic> `id:antvis-infographic`
- **ink** (framework, MIT) inkle's open source scripting language for writing interactive narrative. _Use when:_ writing branching narrative scripts for games and stories. <https://github.com/inkle/ink> `id:inkle-ink`
- **map storyteling** (library, unknown) Interactive map storytelling web application that transforms journeys, locations, and experiences into engaging visual narratives. Built with React, TypeScript, and modern mapping technologies, featuring interactive maps, timelines, route visualization, and location-based media content. _Use when:_ you want a React and TypeScript example of an interactive map that turns journeys into visual narratives. <https://github.com/salsasabila16/map-storyteling> `id:salsasabila16-map-storyteling`
- **Monogatari** (framework, MIT) Monogatari is a simple web visual novel engine, created to bring Visual Novels to the web. _Use when:_ you want a simple web visual novel engine. <https://github.com/Monogatari/Monogatari> `id:monogatari-monogatari`
- **plot** (library, ISC) A concise API for exploratory data visualization implementing a layered grammar of graphics _Use when:_ you want concise exploratory plots in JavaScript. <https://github.com/observablehq/plot> `id:observablehq-plot`
- **plotly.js** (library, MIT) Open-source JavaScript charting library behind Plotly and Dash _Use when:_ you need rich interactive and 3D charts in the browser. <https://github.com/plotly/plotly.js> `id:plotly-plotly-js`
- **recharts** (library, MIT) Composable chart library for React built on D3, with declarative components. _Use when:_ you need composable React charts. <https://github.com/recharts/recharts> `id:recharts-recharts`
- **seaborn** (library, BSD-3-Clause) Statistical data visualization for Python built on matplotlib, with attractive defaults. _Use when:_ you need statistical plots in Python. <https://github.com/mwaskom/seaborn> `id:mwaskom-seaborn`
- **StoryMap** (library, unknown) expirimenting with storyteling on webpage _Use when:_ you want a small experiment in telling a story on a web page. <https://github.com/daanvr/StoryMap> `id:daanvr-storymap`
- **streamlit** (framework, Apache-2.0) Streamlit — The agent-native framework for data apps and dashboards. _Use when:_ you want a quick Python data app or dashboard. <https://github.com/streamlit/streamlit> `id:streamlit-streamlit`
- **TimelineJS3** (library, MPL-2.0) Open-source tool for building rich interactive timelines from a spreadsheet or JSON, from Northwestern's Knight Lab. _Use when:_ telling a story as an interactive timeline. <https://github.com/NUKnightLab/TimelineJS3> `id:nuknightlab-timelinejs3`
- **tldraw** (library, tldraw license) Source-available infinite-canvas SDK for React with shapes, drawing, text, arrows, assets, undo/redo, custom shapes/tools and sync options. _Use when:_ you want a polished embeddable whiteboard SDK and can accept its production licensing or watermark terms; otherwise prefer Excalidraw or React Flow for a permissively licensed base. <https://github.com/tldraw/tldraw> `id:tldraw-tldraw`
- **victory** (library) A collection of composable React components for building interactive data visualizations _Use when:_ you want composable charts for React and React Native. <https://github.com/FormidableLabs/victory> `id:formidablelabs-victory`
- **vizzu-lib** (library, Apache-2.0) Library for animated data visualizations and data stories. _Use when:_ you want animated, story-style data visualizations. <https://github.com/vizzuhq/vizzu-lib> `id:vizzuhq-vizzu-lib`
- **WebGAL** (framework, MPL-2.0) Web-based visual novel engine with a simple scripting language and an editor, so stories run in the browser. _Use when:_ building a visual novel that runs in the browser. <https://github.com/OpenWebGAL/WebGAL> `id:openwebgal-webgal`

### Apps, platforms, APIs and websites (8)

- **excalidraw** (app, MIT) Open-source virtual whiteboard with hand-drawn diagrams, an embeddable React component, scene JSON, assets, export formats, collaboration hooks and extensive drawing tools. _Use when:_ you want a complete MIT-licensed whiteboard editor to embed or study for a local app, especially sketch-style diagrams, scene export and local persistence. <https://github.com/excalidraw/excalidraw> `id:excalidraw-excalidraw`
- **next-ai-draw-io** (app, Apache-2.0) Draw and edit draw.io diagrams by chatting with an AI, available as a web app, desktop app and MCP server. _Use when:_ an agent should generate and edit editable draw.io diagrams from text. <https://github.com/DayuanJiang/next-ai-draw-io> `id:dayuanjiang-next-ai-draw-io`
- **betterfountain** (app, MIT) Visual Studio Code extension for writing screenplays in the Fountain format with preview and PDF export. _Use when:_ writing screenplays in Fountain inside VS Code. <https://github.com/piersdeseilligny/betterfountain> `id:piersdeseilligny-betterfountain`
- **chronicler** (app) Chronicler is a free, offline worldbuilding tool and local wiki for writers, game masters, and tabletop RPG creators. It saves your notes as plain Markdown files on your computer. No sign-up, no subscription, no cloud. Your world stays on your device. _Use when:_ you build fictional worlds in a local wiki. <https://github.com/mak-kirkland/chronicler> `id:mak-kirkland-chronicler`
- **Himalayan Academy Jyotisa - Our Inner Sky** (website) Himalayan Academy's interactive Vedic astrology (Jyotisa) sky and birth-chart tool. _Use when:_ you need a reference interactive Vedic chart and sky visualization for astrology-interface design work. <https://www.himalayanacademy.com/planets/> `id:himalayan-academy-jyotisa`
- **kanka** (platform) Worldbuilding and tabletop RPG campaign manager for characters, locations, timelines and notes. _Use when:_ managing RPG campaigns and settings. <https://github.com/owlchester/kanka> `id:owlchester-kanka`
- **notebook** (platform, MIT) Notebook.ai is a set of tools for writers, game designers, and roleplayers to create magnificent universes – and everything within them. _Use when:_ planning characters and worlds for stories and games. <https://github.com/indentlabs/notebook> `id:indentlabs-notebook`
- **starc** (app, GPL-3.0) Open-source desktop screenwriting software for scripts, outlines and story planning. _Use when:_ you want open-source screenwriting software. <https://github.com/story-apps/starc> `id:story-apps-starc`

### Learning, examples and other (4)

- **Data Visualization Storytelling** (repository, unknown) A showcase of where storytelling meets data. This portfolio features my strongest visualization work—ranging from scrollytelling experiences to storyteling graphics , predictive trend visuals, Excel dashboards, and creative chart designs. Each project demonstrates my approach to visual insight generation, data interpretation, and design thinking. _Use when:_ you want portfolio examples of scrollytelling and data-visualisation storytelling. <https://github.com/0re0re/Data_Visualization-Storytelling> `id:0re0re-data-visualization-storytelling`
- **HTML effectiveness examples** (gallery, Apache-2.0) Gallery of standalone HTML examples showing agent output as code reviews, design systems, slide decks, reports and small editors. _Use when:_ you want a model page to copy before asking an agent for an HTML deliverable. <https://github.com/ThariqS/html-effectiveness> `id:thariqs-html-effectiveness`
- **storytelling** (example, BSD-3-Clause) Template for scroll-driven map stories (scrollytelling) built on Mapbox. _Use when:_ telling a place-based story with a scrolling map. <https://github.com/mapbox/storytelling> `id:mapbox-storytelling`
- **storytelling 2024 25** (repository, MIT) 🎭 Storyteling for Data Science and Artificial Intelligence - PUC-SP University _Use when:_ you want course material on storytelling for data science and AI (PUC-SP). <https://github.com/Mindful-AI-Research/storytelling-2024-25> `id:mindful-ai-research-storytelling-2024-25`

