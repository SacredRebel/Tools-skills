# Category: Data & Analytics

Dashboards, BI, data tooling and geospatial analysis.

- Entries: 34 | Featured: 9
- Related topics (cross-category, read these too when they match): [`data-and-analytics`](../topics/data-and-analytics.md), [`storytelling-and-visualization`](../topics/storytelling-and-visualization.md)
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

- **airflow** (platform, Apache-2.0) Apache Airflow - A platform to programmatically author, schedule, and monitor workflows _Use when:_ scheduling and monitoring batch data pipelines. <https://github.com/apache/airflow> `id:apache-airflow`
- **Apache Superset** (platform) Apache's open-source business intelligence platform for exploring data and building dashboards and charts from SQL databases; an alternative to Power BI. _Use when:_ you want self-hosted dashboards and charts over your databases. <https://github.com/apache/superset> `id:apache-superset`
- **dbt Core** (framework, Apache-2.0) Data transformation tool that manages warehouse SQL models as tested, versioned code. _Use when:_ you manage analytics transformations as tested code in a warehouse. <https://github.com/dbt-labs/dbt-core> `id:dbt-labs-dbt-core`
- **duckdb** (library, MIT) DuckDB is a high-performance analytical database system _Use when:_ you analyze files with fast in-process SQL. <https://github.com/duckdb/duckdb> `id:duckdb-duckdb`
- **Grafana** (platform) Open-source observability platform for querying, visualising and alerting on metrics, logs and traces from many data sources; an alternative to Datadog dashboards. _Use when:_ you need dashboards and alerts over infrastructure and application metrics. <https://github.com/grafana/grafana> `id:grafana-grafana`
- **marimo** (app, Apache-2.0) A reactive notebook for Python — run reproducible experiments, query with SQL, execute as a script, deploy as an app, and version with git. Stored as pure Python. All in a modern, AI-native editor. _Use when:_ you want reproducible reactive Python notebooks. <https://github.com/marimo-team/marimo> `id:marimo-team-marimo`
- **Metabase** (platform) Open-source business intelligence and embedded analytics platform for queries, charts, dashboards and reporting. _Use when:_ Give teams an accessible analytics and reporting layer on top of data sources. <https://github.com/metabase/metabase> `id:github-metabase-metabase`
- **polars** (library, MIT) Extremely fast Query Engine for DataFrames, written in Rust _Use when:_ pandas is too slow for your data. <https://github.com/pola-rs/polars> `id:pola-rs-polars`
- **WrenAI** (platform) GenBI (Generative BI) for AI agents, an open-source, governed text-to-SQL through an open context layer that turns natural-language questions into trusted dashboards, charts, and SQL across 20+ data sources, such as BigQuery, Snowflake, PostgreSQL, ClickHouse, Amazon Redshift, Databricks and more. _Use when:_ business users should ask data questions in plain language over a governed model. <https://github.com/Canner/WrenAI> `id:canner-wrenai`

## Full list by group (every entry in this category)

### Agent skills and collections (1)

- **awesome-data-engineering** (collection) Curated list of data engineering tools and frameworks for developers. _Use when:_ choosing data engineering tools. <https://github.com/igorbarinov/awesome-data-engineering> `id:igorbarinov-awesome-data-engineering`

### MCP servers and agent tools (2)

- **dbt-mcp** (agent-tool, Apache-2.0) A MCP (Model Context Protocol) server for interacting with dbt. _Use when:_ an agent should explore dbt models and metrics. <https://github.com/dbt-labs/dbt-mcp> `id:dbt-labs-dbt-mcp`
- **postgres-mcp** (agent-tool, MIT) Postgres MCP Pro provides configurable read/write access and performance analysis for you and your AI agents. _Use when:_ an agent should query and tune Postgres safely. <https://github.com/crystaldba/postgres-mcp> `id:crystaldba-postgres-mcp`

### Frameworks, libraries and SDKs (13)

- **dbt Core** (framework, Apache-2.0) Data transformation tool that manages warehouse SQL models as tested, versioned code. _Use when:_ you manage analytics transformations as tested code in a warehouse. <https://github.com/dbt-labs/dbt-core> `id:dbt-labs-dbt-core`
- **duckdb** (library, MIT) DuckDB is a high-performance analytical database system _Use when:_ you analyze files with fast in-process SQL. <https://github.com/duckdb/duckdb> `id:duckdb-duckdb`
- **polars** (library, MIT) Extremely fast Query Engine for DataFrames, written in Rust _Use when:_ pandas is too slow for your data. <https://github.com/pola-rs/polars> `id:pola-rs-polars`
- **deequ** (library, Apache-2.0) Deequ is a library built on top of Apache Spark for defining "unit tests for data", which measure data quality in large datasets. _Use when:_ running unit tests for data on Spark. <https://github.com/awslabs/deequ> `id:awslabs-deequ`
- **fg-data-profiling** (library, MIT) 1 Line of code data quality profiling & exploratory data analysis for Pandas and Spark DataFrames. _Use when:_ you want one-line exploratory data profiling. <https://github.com/Data-Centric-AI-Community/fg-data-profiling> `id:data-centric-ai-community-fg-data-profiling`
- **kedro** (framework) Kedro is a toolbox for production-ready data science. It uses software engineering best practices to help you create data engineering and data science pipelines that are reproducible, maintainable, and modular. _Use when:_ structuring data science code as maintainable pipelines. <https://github.com/kedro-org/kedro> `id:kedro-org-kedro`
- **leafmap** (library, MIT) A Python package for interactive mapping and geospatial analysis with minimal coding in a Jupyter environment _Use when:_ you want interactive maps and geospatial analysis in Python notebooks. <https://github.com/opengeos/leafmap> `id:opengeos-leafmap`
- **NumPy** (library, BSD-3-Clause) Python array library — converts raw PCM audio (int16) into the float32 arrays faster-whisper consumes; the numeric plumbing between ffmpeg and the transcription model. _Use when:_ Feed raw PCM audio into faster-whisper as float32 arrays, or do any numeric reshaping inside a media pipeline. <https://numpy.org/> `id:numpy`
- **osmnx** (library, MIT) Download, model, analyze, and visualize street networks and other geospatial features from OpenStreetMap. _Use when:_ analyzing street networks from OpenStreetMap. <https://github.com/gboeing/osmnx> `id:gboeing-osmnx`
- **pandas** (library, BSD-3-Clause) Flexible and powerful data analysis / manipulation library for Python, providing labeled data structures similar to R data.frame objects, statistical functions, and much more _Use when:_ you need the standard Python data analysis library. <https://github.com/pandas-dev/pandas> `id:pandas-dev-pandas`
- **pandas-ai** (library) Chat with your database or your datalake (SQL, CSV, parquet). PandasAI makes data analysis conversational using LLMs and RAG. _Use when:_ you want to ask questions of dataframes in plain language. <https://github.com/sinaptik-ai/pandas-ai> `id:sinaptik-ai-pandas-ai`
- **turf** (library, MIT) A modular geospatial engine written in JavaScript and TypeScript _Use when:_ doing geospatial analysis in JavaScript. <https://github.com/Turfjs/turf> `id:turfjs-turf`
- **Vanna** (framework) Python framework for text-to-SQL that trains on your schema and example queries so users can ask data questions in plain language. _Use when:_ you want a text-to-SQL layer trained on your own schema. <https://github.com/vanna-ai/vanna> `id:vanna-ai-vanna`

### Apps, platforms, APIs and websites (18)

- **airflow** (platform, Apache-2.0) Apache Airflow - A platform to programmatically author, schedule, and monitor workflows _Use when:_ scheduling and monitoring batch data pipelines. <https://github.com/apache/airflow> `id:apache-airflow`
- **Apache Superset** (platform) Apache's open-source business intelligence platform for exploring data and building dashboards and charts from SQL databases; an alternative to Power BI. _Use when:_ you want self-hosted dashboards and charts over your databases. <https://github.com/apache/superset> `id:apache-superset`
- **Grafana** (platform) Open-source observability platform for querying, visualising and alerting on metrics, logs and traces from many data sources; an alternative to Datadog dashboards. _Use when:_ you need dashboards and alerts over infrastructure and application metrics. <https://github.com/grafana/grafana> `id:grafana-grafana`
- **marimo** (app, Apache-2.0) A reactive notebook for Python — run reproducible experiments, query with SQL, execute as a script, deploy as an app, and version with git. Stored as pure Python. All in a modern, AI-native editor. _Use when:_ you want reproducible reactive Python notebooks. <https://github.com/marimo-team/marimo> `id:marimo-team-marimo`
- **Metabase** (platform) Open-source business intelligence and embedded analytics platform for queries, charts, dashboards and reporting. _Use when:_ Give teams an accessible analytics and reporting layer on top of data sources. <https://github.com/metabase/metabase> `id:github-metabase-metabase`
- **WrenAI** (platform) GenBI (Generative BI) for AI agents, an open-source, governed text-to-SQL through an open context layer that turns natural-language questions into trusted dashboards, charts, and SQL across 20+ data sources, such as BigQuery, Snowflake, PostgreSQL, ClickHouse, Amazon Redshift, Databricks and more. _Use when:_ business users should ask data questions in plain language over a governed model. <https://github.com/Canner/WrenAI> `id:canner-wrenai`
- **Airbyte** (platform) Open-source data-movement platform with hundreds of connectors to sync data from any source into warehouses and databases; an alternative to Hevo and Fivetran. _Use when:_ you need to move data between apps and a warehouse without paying per row. <https://github.com/airbytehq/airbyte> `id:airbytehq-airbyte`
- **anylabeling** (app, GPL-3.0) Effortless AI-assisted data labeling with AI support from YOLO, Segment Anything (SAM+SAM2/2.1+SAM3), MobileSAM!! _Use when:_ labeling images with AI assistance. <https://github.com/vietanhdev/anylabeling> `id:vietanhdev-anylabeling`
- **Apify** (platform) Marketplace and platform of ready-to-run web scraping and automation tools called Actors, with storage, proxies, schedules and integrations for agents. _Use when:_ an agent needs web data such as transcripts, leads or competitor info without writing a scraper; pricing is usage-based. <https://apify.com/> `id:apify`
- **changedetection.io** (app, Apache-2.0) Self-hostable website change monitoring with alerts for page edits, restocks, prices and other tracked content; offers an MCP interface. _Use when:_ Track changes to permitted public web pages and receive alerts without manually checking sites. <https://github.com/dgtlmoon/changedetection.io> `id:github-dgtlmoon-changedetection-io`
- **dataease** (platform) Open-source BI and data visualization tool positioned as a Tableau alternative, with dashboards and a chat-style data interface. _Use when:_ you want an open-source Tableau-style BI tool. <https://github.com/dataease/dataease> `id:dataease-dataease`
- **Grist** (platform, Apache-2.0) Open-source relational spreadsheet and database workspace with forms, Python formulas and collaborative data views. _Use when:_ Build database-backed spreadsheets and lightweight internal data applications as an Airtable-style alternative. <https://github.com/gristlabs/grist-core> `id:github-gristlabs-grist-core`
- **jupyterlab** (app, BSD-3-Clause) The standard notebook environment for Python data science, with notebooks, terminals and extensions. _Use when:_ you need the standard notebook environment. <https://github.com/jupyterlab/jupyterlab> `id:jupyterlab-jupyterlab`
- **label-studio** (platform, Apache-2.0) Label Studio is a multi-type data labeling and annotation tool with standardized output format _Use when:_ labeling text, images, audio or video data for ML. <https://github.com/HumanSignal/label-studio> `id:humansignal-label-studio`
- **Lightdash** (platform) Open-source agentic BI platform built on dbt: governed metrics, dashboards and AI agents defined as code, shipped through Git, CI, MCP and a CLI; an alternative to Looker. _Use when:_ you want Looker-style governed analytics that agents can query through MCP. <https://github.com/lightdash/lightdash> `id:lightdash-lightdash`
- **QGIS** (app, GPL-2.0) QGIS is a free, open source, cross platform (lin/win/mac) geographical information system (GIS) _Use when:_ working with maps and geospatial data. <https://github.com/qgis/QGIS> `id:qgis-qgis`
- **redash** (platform, BSD-2-Clause) Make Your Company Data Driven. Connect to any data source, easily visualize, dashboard and share your data. _Use when:_ teams share SQL queries and dashboards. <https://github.com/getredash/redash> `id:getredash-redash`
- **unstract** (platform, AGPL-3.0) LLM-Driven Extraction of Unstructured Data — Built for API Deployments & ETL Pipeline Workflows _Use when:_ extracting structured data from documents with LLMs in pipelines. <https://github.com/Zipstack/unstract> `id:zipstack-unstract`

