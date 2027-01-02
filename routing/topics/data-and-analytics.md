# Topic: Data, BI and analytics

Notebooks, BI dashboards, text-to-SQL, data quality, labeling, pipelines and geospatial analysis.

- Entries: 73 across 19 categories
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

Large list (73 entries): every entry is listed below in brief. Open the group file for full descriptions of any candidate.

### Agent skills and collections (2) - full detail: [data-and-analytics/agent-skills-and-collections.md](data-and-analytics/agent-skills-and-collections.md)

- **awesome-data-engineering** (collection): choosing data engineering tools. `id:igorbarinov-awesome-data-engineering`
- **data-engineer-handbook** (collection): you need a map of data engineering resources. `id:dataexpert-io-data-engineer-handbook`

### MCP servers and agent tools (10) - full detail: [data-and-analytics/mcp-servers-and-agent-tools.md](data-and-analytics/mcp-servers-and-agent-tools.md)

- **beehiiv MCP server** (agent-tool): an agent should analyze newsletter performance data or draft content and automations inside a beehiiv workspace, e.g. mining A/B-test history for what `id:beehiiv-mcp`
- **dbt-mcp** (agent-tool): an agent should explore dbt models and metrics. `id:dbt-labs-dbt-mcp`
- **GenAI Toolbox for Databases** (agent-tool): agents need controlled MCP access to databases such as Postgres, MySQL and BigQuery. `id:googleapis-genai-toolbox`
- **gis-mcp** (agent-tool): you want an MCP server that connects an agent to GIS operations such as buffers, intersections and projections. `id:mahdin75-gis-mcp`
- **postgres-mcp** (agent-tool): an agent should query and tune Postgres safely. `id:crystaldba-postgres-mcp`
- **PostHog MCP** (agent-tool): an agent must read PostHog product analytics or flags; check the repo first, it is archived upstream. `id:posthog-mcp`
- **Search Console MCP (mcp-gsc)** (agent-tool): an agent has to pull Search Console queries, pages and indexing data for an SEO audit. `id:aminforou-mcp-gsc`
- **spec-workflow-mcp** (agent-tool): you want an MCP server and dashboard for structured spec, design and task approval flows. `id:pimzino-spec-workflow-mcp`
- **TubeLab YouTube MCP** (agent-tool): Claude needs real YouTube channel and outlier data for content research instead of guessing from training data. `id:tubelab-youtube-mcp`
- **vidIQ for Claude** (agent-tool): you want YouTube keyword and competitor data inside Claude; the connector is free on every vidIQ plan. `id:vidiq-claude-connector`

### Frameworks, libraries and SDKs (19) - full detail: [data-and-analytics/frameworks-libraries-and-sdks.md](data-and-analytics/frameworks-libraries-and-sdks.md)

- **dbt Core** (framework): you manage analytics transformations as tested code in a warehouse. `id:dbt-labs-dbt-core`
- **dnd-kit** (library): you need palette-to-canvas dragging, kanban columns, sortable sidebars, reorderable panels or accessible drag-and-drop outside the freeform canvas eng `id:clauderic-dnd-kit`
- **duckdb** (library): you analyze files with fast in-process SQL. `id:duckdb-duckdb`
- **polars** (library): pandas is too slow for your data. `id:pola-rs-polars`
- **react-grid-layout** (library): a React app needs a dashboard mode where widgets snap to breakpoints, resize, serialize positions and rearrange without building grid physics manually `id:react-grid-layout-react-grid-layout`
- **bloggrify** (framework): you want to run a blog from Markdown files with themes, SEO and a newsletter. `id:bloggrify-bloggrify`
- **drizzle-orm** (library): you want a typed SQL toolkit for TypeScript. `id:drizzle-team-drizzle-orm`
- **duckdb-spatial** (library): you want SQL spatial analysis on large GeoParquet and GeoJSON files with no server. `id:duckdb-duckdb-spatial`
- **evidence** (framework): you want data reports written as Markdown and SQL. `id:evidence-dev-evidence`
- **gridstack.js** (library): you need a framework-neutral draggable dashboard grid, mobile/touch support, or embedding outside a pure React component tree. `id:gridstack-gridstack-js`
- **leafmap** (library): you want interactive maps and geospatial analysis in Python notebooks. `id:opengeos-leafmap`
- **pandas** (library): you need the standard Python data analysis library. `id:pandas-dev-pandas`
- **pgvector** (library): you already run Postgres and want vector search inside it. `id:pgvector-pgvector`
- **PyGeoHydro** (library): Use to add flood zones, streams and soil data to a land study. `id:hyriver-pygeohydro`
- **quantstats** (library): you need portfolio performance analytics and tear sheets. `id:ranaroussi-quantstats`
- **react-map-components-maplibre** (library): you want a React component framework for building GIS-style apps on MapLibre. `id:mapcomponents-react-map-components-maplibre`
- **SQLite** (library): an app or agent needs a zero-server local database or fast full-text search over local data. `id:sqlite`
- **turf** (library): doing geospatial analysis in JavaScript. `id:turfjs-turf`
- **Vanna** (framework): you want a text-to-SQL layer trained on your own schema. `id:vanna-ai-vanna`

### Apps, platforms, APIs and websites (35) - full detail: [data-and-analytics/apps-platforms-apis-and-websites.md](data-and-analytics/apps-platforms-apis-and-websites.md)

- **affeasy** (platform): you want to create and manage affiliate links across many networks in one open-source app. `id:afftester-affeasy`
- **Apache Superset** (platform): you want self-hosted dashboards and charts over your databases. `id:apache-superset`
- **Google Search Console** (website): you need to see which pages and queries earn search traffic. `id:google-search-console`
- **marimo** (app): you want reproducible reactive Python notebooks. `id:marimo-team-marimo`
- **Metabase** (platform): Give teams an accessible analytics and reporting layer on top of data sources. `id:github-metabase-metabase`
- **wiseurl** (platform): you want a privacy-first self-hosted link manager with source analytics for affiliate short links. `id:netwisemedia-wiseurl`
- **WrenAI** (platform): business users should ask data questions in plain language over a governed model. `id:canner-wrenai`
- **anylabeling** (app): labeling images with AI assistance. `id:vietanhdev-anylabeling`
- **AutoClipper** (app): you want a local desktop app that cuts long videos into captioned shorts and schedules them to YouTube, TikTok and Facebook. `id:revanapriyandi-autoclipper`
- **Basesheet site base plan** (app): Use to get real site context for any US address before drawing a layout. `id:hthillman-site-base-plan`
- **BlenderGIS** (utility): you want to bring real-world maps, terrain and OSM data into Blender. `id:domlysz-blendergis`
- **Bloomberg Terminal** (platform): institutional-grade market data is required; openbb-finance-openbb is the open-source research alternative without equivalent data coverage. `id:bloomberg-terminal`
- **ChainGPT** (platform): you need crypto- and blockchain-specific AI tooling; verify any contract or trading output independently. `id:chaingpt`
- **Cookie.fun** (website): you need a quick ranking of crypto AI agents by social and on-chain signals; rankings are not investment advice. `id:cookie-fun`
- **creator-analytics** (app): you want your own database of creator analytics exports with an MCP server for agents; single-user, no auth. `id:benabdou1001-creator-analytics`
- **dataease** (platform): you want an open-source Tableau-style BI tool. `id:dataease-dataease`
- **DataFast** (platform): you need to know which marketing channel actually produces paying customers, not just traffic. `id:datafast`
- **gtr-cof** (app): you want a design reference for showing keys, circle of fifths and fretboard relationships together for guitar practice. `id:mikehadlow-gtr-cof`
- **jupyterlab** (app): you need the standard notebook environment. `id:jupyterlab-jupyterlab`
- **label-studio** (platform): labeling text, images, audio or video data for ML. `id:humansignal-label-studio`
- **Lightdash** (platform): you want Looker-style governed analytics that agents can query through MCP. `id:lightdash-lightdash`
- **matomo** (platform): you need self-hosted website analytics. `id:matomo-org-matomo`
- **OpenGeoWorld** (app): you need a quick interactive 3D model of a real-world place for visualization, demos or geographic storytelling. `id:opengeoworld`
- **openshortlink** (platform): you want a serverless open-source URL shortener for branded links. `id:idhamsy-openshortlink`
- **pa11y-dashboard** (app): you want a dashboard that monitors the accessibility of your pages over time. `id:pa11y-pa11y-dashboard`
- **Plausible Analytics** (website): you want simple traffic stats without cookie banners. `id:plausible-analytics`
- **posthog** (platform): a brand kit, website or campaign needs posthog for measuring results. `id:posthog-posthog`
- **QGIS** (app): working with maps and geospatial data. `id:qgis-qgis`
- **raider** (platform): you run your own affiliate program and want affiliates to generate tracking codes and see their stats. `id:valeriansaliou-raider`
- **redash** (platform): teams share SQL queries and dashboards. `id:getredash-redash`
- **Tableau** (platform): an organization standardizes on enterprise BI; github-metabase-metabase is the open-source alternative. `id:tableau`
- **TradeNote** (app): you want a self-hosted journal to review past trades; educational use only. `id:eleven-trading-tradenote`
- **Umami** (platform): you want your own simple site analytics for affiliate pages without cookie banners. `id:umami-software-umami`
- **Visual-Regression-Tracker** (app): you want a self-hosted tool to review screenshot differences across builds. `id:visual-regression-tracker-visual-regression-tracker`
- **WhiteboxTools** (utility): Use for terrain analysis of a site's elevation data, slope, drainage and watershed questions before design decisions. `id:whitebox-tools`

### Models, research and datasets (5) - full detail: [data-and-analytics/models-research-and-datasets.md](data-and-analytics/models-research-and-datasets.md)

- **Microsoft US Building Footprints** (dataset): Use to draw building shapes on a city map when local data lacks them. `id:microsoft-usbuildingfootprints`
- **National Wetlands Inventory** (dataset): Use for a first screen of wet areas on a site before paying for a field survey. `id:fws-national-wetlands-inventory`
- **OpenStreetMap** (dataset): you need free, licence-clear map data or tiles for an app instead of a paid commercial maps API. `id:openstreetmap`
- **USGS 3D Elevation Program (3DEP)** (dataset): you need free US terrain data for feasibility studies, grading estimates or site analysis instead of commissioning a survey for screening-grade work. `id:usgs-3dep`
- **Ventura County GIS Data Downloads** (dataset): Use as the official starting point for parcel and map layers in Ventura County. `id:ventura-county-gis-downloads`

### Learning, examples and other (2) - full detail: [data-and-analytics/learning-examples-and-other.md](data-and-analytics/learning-examples-and-other.md)

- **data-engineering-zoomcamp** (repository): learning data engineering from a free course. `id:datatalksclub-data-engineering-zoomcamp`
- **land-acquisition-intel** (repository): you need Claude to screen and rank land parcels against infrastructure and zoning-style criteria without paying for a GIS data subscription. `id:land-acquisition-intel`

