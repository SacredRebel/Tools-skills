# Topic: Data, BI and analytics

Notebooks, BI dashboards, text-to-SQL, data quality, labeling, pipelines and geospatial analysis.

- Entries: 49 across 16 categories
- Categories to also check: [`Data & Analytics`](../categories/data-and-analytics.md), [`Storytelling & Visualization`](../categories/storytelling-and-visualization.md)
- Router: [ROUTER.md](../ROUTER.md)

## Start here (editor's picks for this topic)

- **duckdb** (library, MIT) DuckDB is a high-performance analytical database system _Use when:_ you analyze files with fast in-process SQL. <https://github.com/duckdb/duckdb> `id:duckdb-duckdb`
- **Metabase** (platform) Open-source business intelligence and embedded analytics platform for queries, charts, dashboards and reporting. _Use when:_ Give teams an accessible analytics and reporting layer on top of data sources. <https://github.com/metabase/metabase> `id:github-metabase-metabase`
- **marimo** (app, Apache-2.0) A reactive notebook for Python — run reproducible experiments, query with SQL, execute as a script, deploy as an app, and version with git. Stored as pure Python. All in a modern, AI-native editor. _Use when:_ you want reproducible reactive Python notebooks. <https://github.com/marimo-team/marimo> `id:marimo-team-marimo`
- **WrenAI** (platform) GenBI (Generative BI) for AI agents, an open-source, governed text-to-SQL through an open context layer that turns natural-language questions into trusted dashboards, charts, and SQL across 20+ data sources, such as BigQuery, Snowflake, PostgreSQL, ClickHouse, Amazon Redshift, Databricks and more. _Use when:_ business users should ask data questions in plain language over a governed model. <https://github.com/Canner/WrenAI> `id:canner-wrenai`
- **airflow** (platform, Apache-2.0) Apache Airflow - A platform to programmatically author, schedule, and monitor workflows _Use when:_ scheduling and monitoring batch data pipelines. <https://github.com/apache/airflow> `id:apache-airflow`

## How to use this file (do not skip)

1. Write down the task as 2-6 needs (for example: caption, animate, render, add sound).
2. Read EVERY group heading below and the full list under each group that could touch a need. Do not stop at the first match; popular tools are not always the best fit.
3. Shortlist 1-3 candidates per need. Prefer entries marked featured in the shortlist, then compare licence, kind, maintenance and fit.
4. Answer with a TOOL PLAN table: need | chosen tool (url) | why it fits | how to use it in this workflow | fallback.
5. Add a line `Considered and rejected:` naming relevant tools you did not pick and why. This proves you read the list.
6. If a need is not covered here, say so and check the related files linked at the top before searching elsewhere.
7. Links are not installed tools. Check licence, security and cost upstream and ask the user before installing, paying or running third-party code.

## Everything tagged for this topic

### Agent skills and collections (2)

- **awesome-data-engineering** (collection) Curated list of data engineering tools and frameworks for developers. _Use when:_ choosing data engineering tools. <https://github.com/igorbarinov/awesome-data-engineering> `id:igorbarinov-awesome-data-engineering`
- **data-engineer-handbook** (collection) This is a repo with links to everything you'd ever want to learn about data engineering _Use when:_ you need a map of data engineering resources. <https://github.com/DataExpert-io/data-engineer-handbook> `id:dataexpert-io-data-engineer-handbook`

### MCP servers and agent tools (5)

- **dbt-mcp** (agent-tool, Apache-2.0) A MCP (Model Context Protocol) server for interacting with dbt. _Use when:_ an agent should explore dbt models and metrics. <https://github.com/dbt-labs/dbt-mcp> `id:dbt-labs-dbt-mcp`
- **GenAI Toolbox for Databases** (agent-tool, Apache-2.0) Open-source MCP server from Google for connecting agents to many databases with managed connections and auth. _Use when:_ agents need controlled MCP access to databases such as Postgres, MySQL and BigQuery. <https://github.com/googleapis/genai-toolbox> `id:googleapis-genai-toolbox`
- **gis-mcp** (agent-tool, MIT) A Model Context Protocol (MCP) server implementation that connects Large Language Models (LLMs) to GIS operations using GIS libraries, enabling AI assistants to perform geospatial operations and transformations. _Use when:_ you want an MCP server that connects an agent to GIS operations such as buffers, intersections and projections. <https://github.com/mahdin75/gis-mcp> `id:mahdin75-gis-mcp`
- **postgres-mcp** (agent-tool, MIT) Postgres MCP Pro provides configurable read/write access and performance analysis for you and your AI agents. _Use when:_ an agent should query and tune Postgres safely. <https://github.com/crystaldba/postgres-mcp> `id:crystaldba-postgres-mcp`
- **spec-workflow-mcp** (agent-tool, GPL-3.0) A Model Context Protocol (MCP) server that provides structured spec-driven development workflow tools for AI-assisted software development, featuring a real-time web dashboard and VSCode extension for monitoring and managing your project's progress directly in your development environment. _Use when:_ you want an MCP server and dashboard for structured spec, design and task approval flows. <https://github.com/Pimzino/spec-workflow-mcp> `id:pimzino-spec-workflow-mcp`

### Frameworks, libraries and SDKs (17)

- **dbt Core** (framework, Apache-2.0) Data transformation tool that manages warehouse SQL models as tested, versioned code. _Use when:_ you manage analytics transformations as tested code in a warehouse. <https://github.com/dbt-labs/dbt-core> `id:dbt-labs-dbt-core`
- **dnd-kit** (library, MIT) Modern drag-and-drop toolkit with React and framework adapters, sensors, sortable primitives, keyboard support, screen-reader announcements and customizable collision detection. _Use when:_ you need palette-to-canvas dragging, kanban columns, sortable sidebars, reorderable panels or accessible drag-and-drop outside the freeform canvas engine. <https://github.com/clauderic/dnd-kit> `id:clauderic-dnd-kit`
- **duckdb** (library, MIT) DuckDB is a high-performance analytical database system _Use when:_ you analyze files with fast in-process SQL. <https://github.com/duckdb/duckdb> `id:duckdb-duckdb`
- **polars** (library, MIT) Extremely fast Query Engine for DataFrames, written in Rust _Use when:_ pandas is too slow for your data. <https://github.com/pola-rs/polars> `id:pola-rs-polars`
- **react-grid-layout** (library, MIT) Draggable and resizable React grid layout with responsive breakpoints, serialization, collision handling and dashboard-style tile arrangement. _Use when:_ a React app needs a dashboard mode where widgets snap to breakpoints, resize, serialize positions and rearrange without building grid physics manually. <https://github.com/react-grid-layout/react-grid-layout> `id:react-grid-layout-react-grid-layout`
- **bloggrify** (framework, MIT) Run a blog from Markdown files. Themes, SEO, analytics, newsletter and comments preconfigured. Like Docus, but for blogging. _Use when:_ you want to run a blog from Markdown files with themes, SEO and a newsletter. <https://github.com/bloggrify/bloggrify> `id:bloggrify-bloggrify`
- **drizzle-orm** (library, Apache-2.0) Lightweight typed SQL ORM and query builder for TypeScript supporting Postgres, MySQL and SQLite. _Use when:_ you want a typed SQL toolkit for TypeScript. <https://github.com/drizzle-team/drizzle-orm> `id:drizzle-team-drizzle-orm`
- **duckdb-spatial** (library, MIT) DuckDB spatial extension: geometry types, spatial functions and GeoParquet and GeoJSON readers for SQL geospatial analysis. _Use when:_ you want SQL spatial analysis on large GeoParquet and GeoJSON files with no server. <https://github.com/duckdb/duckdb-spatial> `id:duckdb-duckdb-spatial`
- **evidence** (framework, MIT) Business intelligence as code: build fast, interactive data visualizations in SQL and markdown _Use when:_ you want data reports written as Markdown and SQL. <https://github.com/evidence-dev/evidence> `id:evidence-dev-evidence`
- **gridstack.js** (library, MIT) Framework-agnostic TypeScript dashboard grid library with drag-and-drop, resizing, responsive layouts, touch support and wrappers for major frameworks. _Use when:_ you need a framework-neutral draggable dashboard grid, mobile/touch support, or embedding outside a pure React component tree. <https://github.com/gridstack/gridstack.js> `id:gridstack-gridstack-js`
- **leafmap** (library, MIT) A Python package for interactive mapping and geospatial analysis with minimal coding in a Jupyter environment _Use when:_ you want interactive maps and geospatial analysis in Python notebooks. <https://github.com/opengeos/leafmap> `id:opengeos-leafmap`
- **pandas** (library, BSD-3-Clause) Flexible and powerful data analysis / manipulation library for Python, providing labeled data structures similar to R data.frame objects, statistical functions, and much more _Use when:_ you need the standard Python data analysis library. <https://github.com/pandas-dev/pandas> `id:pandas-dev-pandas`
- **pgvector** (library) Postgres extension for vector similarity search, so embeddings live next to your relational data. _Use when:_ you already run Postgres and want vector search inside it. <https://github.com/pgvector/pgvector> `id:pgvector-pgvector`
- **quantstats** (library, Apache-2.0) Python portfolio analytics: performance metrics, risk stats and HTML tear sheets for quants. _Use when:_ you need portfolio performance analytics and tear sheets. <https://github.com/ranaroussi/quantstats> `id:ranaroussi-quantstats`
- **react-map-components-maplibre** (library) A react component framework for declarative GIS application development. _Use when:_ you want a React component framework for building GIS-style apps on MapLibre. <https://github.com/mapcomponents/react-map-components-maplibre> `id:mapcomponents-react-map-components-maplibre`
- **turf** (library, MIT) A modular geospatial engine written in JavaScript and TypeScript _Use when:_ doing geospatial analysis in JavaScript. <https://github.com/Turfjs/turf> `id:turfjs-turf`
- **Vanna** (framework) Python framework for text-to-SQL that trains on your schema and example queries so users can ask data questions in plain language. _Use when:_ you want a text-to-SQL layer trained on your own schema. <https://github.com/vanna-ai/vanna> `id:vanna-ai-vanna`

### Apps, platforms, APIs and websites (24)

- **affeasy** (platform, AGPL-3.0) Open-source affiliate link platform: create branded, cloaked affiliate links for many networks with analytics, QR codes and geo targeting. AGPL-licensed. _Use when:_ you want to create and manage affiliate links across many networks in one open-source app. <https://github.com/afftester/affeasy> `id:afftester-affeasy`
- **Apache Superset** (platform) Apache's open-source business intelligence platform for exploring data and building dashboards and charts from SQL databases; an alternative to Power BI. _Use when:_ you want self-hosted dashboards and charts over your databases. <https://github.com/apache/superset> `id:apache-superset`
- **Google Search Console** (website) Free Google tool showing search queries, clicks, indexing status and page issues for your site. _Use when:_ you need to see which pages and queries earn search traffic. <https://search.google.com/search-console/about> `id:google-search-console`
- **marimo** (app, Apache-2.0) A reactive notebook for Python — run reproducible experiments, query with SQL, execute as a script, deploy as an app, and version with git. Stored as pure Python. All in a modern, AI-native editor. _Use when:_ you want reproducible reactive Python notebooks. <https://github.com/marimo-team/marimo> `id:marimo-team-marimo`
- **Metabase** (platform) Open-source business intelligence and embedded analytics platform for queries, charts, dashboards and reporting. _Use when:_ Give teams an accessible analytics and reporting layer on top of data sources. <https://github.com/metabase/metabase> `id:github-metabase-metabase`
- **wiseurl** (platform, MIT) The Privacy-First, Self-Hosted Affiliate Link Manager. Open-source, self-hosted, and analytics-ready. Built with Next.js & Supabase. _Use when:_ you want a privacy-first self-hosted link manager with source analytics for affiliate short links. <https://github.com/netwisemedia/wiseurl> `id:netwisemedia-wiseurl`
- **WrenAI** (platform) GenBI (Generative BI) for AI agents, an open-source, governed text-to-SQL through an open context layer that turns natural-language questions into trusted dashboards, charts, and SQL across 20+ data sources, such as BigQuery, Snowflake, PostgreSQL, ClickHouse, Amazon Redshift, Databricks and more. _Use when:_ business users should ask data questions in plain language over a governed model. <https://github.com/Canner/WrenAI> `id:canner-wrenai`
- **anylabeling** (app, GPL-3.0) Effortless AI-assisted data labeling with AI support from YOLO, Segment Anything (SAM+SAM2/2.1+SAM3), MobileSAM!! _Use when:_ labeling images with AI assistance. <https://github.com/vietanhdev/anylabeling> `id:vietanhdev-anylabeling`
- **AutoClipper** (app, MIT) AI-powered desktop app to auto-cut, caption, and publish viral short videos to YouTube, TikTok & Facebook. Built with Electron, Next.js & FFmpeg. _Use when:_ you want a local desktop app that cuts long videos into captioned shorts and schedules them to YouTube, TikTok and Facebook. <https://github.com/revanapriyandi/AutoClipper> `id:revanapriyandi-autoclipper`
- **BlenderGIS** (utility, GPL-3.0) Blender addons to make the bridge between Blender and geographic data _Use when:_ you want to bring real-world maps, terrain and OSM data into Blender. <https://github.com/domlysz/BlenderGIS> `id:domlysz-blendergis`
- **creator-analytics** (app, MIT) Self-hosted archive for YouTube, TikTok, Instagram and LinkedIn analytics, with an MCP server for AI agents. _Use when:_ you want your own database of creator analytics exports with an MCP server for agents; single-user, no auth. <https://github.com/BenAbdou1001/creator-analytics> `id:benabdou1001-creator-analytics`
- **dataease** (platform) Open-source BI and data visualization tool positioned as a Tableau alternative, with dashboards and a chat-style data interface. _Use when:_ you want an open-source Tableau-style BI tool. <https://github.com/dataease/dataease> `id:dataease-dataease`
- **gtr-cof** (app, MIT) Interactive music theory dashboard for guitarists. _Use when:_ you want a design reference for showing keys, circle of fifths and fretboard relationships together for guitar practice. <https://github.com/mikehadlow/gtr-cof> `id:mikehadlow-gtr-cof`
- **jupyterlab** (app, BSD-3-Clause) The standard notebook environment for Python data science, with notebooks, terminals and extensions. _Use when:_ you need the standard notebook environment. <https://github.com/jupyterlab/jupyterlab> `id:jupyterlab-jupyterlab`
- **label-studio** (platform, Apache-2.0) Label Studio is a multi-type data labeling and annotation tool with standardized output format _Use when:_ labeling text, images, audio or video data for ML. <https://github.com/HumanSignal/label-studio> `id:humansignal-label-studio`
- **Lightdash** (platform) Open-source agentic BI platform built on dbt: governed metrics, dashboards and AI agents defined as code, shipped through Git, CI, MCP and a CLI; an alternative to Looker. _Use when:_ you want Looker-style governed analytics that agents can query through MCP. <https://github.com/lightdash/lightdash> `id:lightdash-lightdash`
- **openshortlink** (platform, AGPL-3.0) OpenShort.link is the all-in-one, open-source, serverless URL shortener. It runs 100% on Cloudflare and offers one-click installation. _Use when:_ you want a serverless open-source URL shortener for branded links. <https://github.com/idhamsy/openshortlink> `id:idhamsy-openshortlink`
- **pa11y-dashboard** (app, GPL-3.0) Pa11y Dashboard is a web interface which helps you monitor the accessibility of your websites _Use when:_ you want a dashboard that monitors the accessibility of your pages over time. <https://github.com/pa11y/pa11y-dashboard> `id:pa11y-pa11y-dashboard`
- **Plausible Analytics** (website) Privacy-friendly, lightweight web analytics; also self-hostable. _Use when:_ you want simple traffic stats without cookie banners. <https://plausible.io/> `id:plausible-analytics`
- **QGIS** (app, GPL-2.0) QGIS is a free, open source, cross platform (lin/win/mac) geographical information system (GIS) _Use when:_ working with maps and geospatial data. <https://github.com/qgis/QGIS> `id:qgis-qgis`
- **raider** (platform, MPL-2.0) Affiliates dashboard. Used by affiliates to generate tracking codes and review their balance. _Use when:_ you run your own affiliate program and want affiliates to generate tracking codes and see their stats. <https://github.com/valeriansaliou/raider> `id:valeriansaliou-raider`
- **redash** (platform, BSD-2-Clause) Make Your Company Data Driven. Connect to any data source, easily visualize, dashboard and share your data. _Use when:_ teams share SQL queries and dashboards. <https://github.com/getredash/redash> `id:getredash-redash`
- **Umami** (platform, MIT) Simple, fast, privacy-focused open-source web analytics, a self-hosted alternative to Google Analytics. _Use when:_ you want your own simple site analytics for affiliate pages without cookie banners. <https://github.com/umami-software/umami> `id:umami-software-umami`
- **Visual-Regression-Tracker** (app, Apache-2.0) Backend and Frontend application for tracking differences via image comparison _Use when:_ you want a self-hosted tool to review screenshot differences across builds. <https://github.com/Visual-Regression-Tracker/Visual-Regression-Tracker> `id:visual-regression-tracker-visual-regression-tracker`

### Learning, examples and other (1)

- **data-engineering-zoomcamp** (repository) Data Engineering Zoomcamp is a free 9-week course on building production-ready data pipelines. Join the course here 👇🏼 _Use when:_ learning data engineering from a free course. <https://github.com/DataTalksClub/data-engineering-zoomcamp> `id:datatalksclub-data-engineering-zoomcamp`

