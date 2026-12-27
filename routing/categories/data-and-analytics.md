# Category: Data & Analytics

Dashboards, BI, data tooling and geospatial analysis.

- Entries: 145 | Featured: 11
- Related topics (cross-category, read these too when they match): [`data-and-analytics`](../topics/data-and-analytics.md), [`storytelling-and-visualization`](../topics/storytelling-and-visualization.md), [`3d-globe-with-real-map-and-community-nodes`](../topics/3d-globe-with-real-map-and-community-nodes.md), [`property-studio`](../topics/property-studio.md)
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
- **data** (dataset, MIT) Overture Maps Data _Use when:_ you want free global open map data (buildings, places, roads, divisions) in cloud-native formats for a base layer. <https://github.com/OvertureMaps/data> `id:overturemaps-data`
- **dbt Core** (framework, Apache-2.0) Data transformation tool that manages warehouse SQL models as tested, versioned code. _Use when:_ you manage analytics transformations as tested code in a warehouse. <https://github.com/dbt-labs/dbt-core> `id:dbt-labs-dbt-core`
- **duckdb** (library, MIT) DuckDB is a high-performance analytical database system _Use when:_ you analyze files with fast in-process SQL. <https://github.com/duckdb/duckdb> `id:duckdb-duckdb`
- **Grafana** (platform) Open-source observability platform for querying, visualising and alerting on metrics, logs and traces from many data sources; an alternative to Datadog dashboards. _Use when:_ you need dashboards and alerts over infrastructure and application metrics. <https://github.com/grafana/grafana> `id:grafana-grafana`
- **h3-js** (library, Apache-2.0) h3-js provides a JavaScript version of H3, a hexagon-based geospatial indexing system. _Use when:_ you want to bin communities and nodes into hexagonal cells so a globe can aggregate by zoom level. <https://github.com/uber/h3-js> `id:uber-h3-js`
- **marimo** (app, Apache-2.0) A reactive notebook for Python — run reproducible experiments, query with SQL, execute as a script, deploy as an app, and version with git. Stored as pure Python. All in a modern, AI-native editor. _Use when:_ you want reproducible reactive Python notebooks. <https://github.com/marimo-team/marimo> `id:marimo-team-marimo`
- **Metabase** (platform) Open-source business intelligence and embedded analytics platform for queries, charts, dashboards and reporting. _Use when:_ Give teams an accessible analytics and reporting layer on top of data sources. <https://github.com/metabase/metabase> `id:github-metabase-metabase`
- **polars** (library, MIT) Extremely fast Query Engine for DataFrames, written in Rust _Use when:_ pandas is too slow for your data. <https://github.com/pola-rs/polars> `id:pola-rs-polars`
- **WrenAI** (platform) GenBI (Generative BI) for AI agents, an open-source, governed text-to-SQL through an open context layer that turns natural-language questions into trusted dashboards, charts, and SQL across 20+ data sources, such as BigQuery, Snowflake, PostgreSQL, ClickHouse, Amazon Redshift, Databricks and more. _Use when:_ business users should ask data questions in plain language over a governed model. <https://github.com/Canner/WrenAI> `id:canner-wrenai`

## Full list by group (every entry in this category)

Large list (145 entries): every entry is listed below in brief. Open the group file for full descriptions of any candidate.

### Agent skills and collections (2) - full detail: [data-and-analytics/agent-skills-and-collections.md](data-and-analytics/agent-skills-and-collections.md)

- **ai-realestate-claude** (agent-skill): Use for market, demand and location research; check it against the property's own country and city. `id:zubair-trabzada-ai-realestate-claude`
- **awesome-data-engineering** (collection): choosing data engineering tools. `id:igorbarinov-awesome-data-engineering`

### MCP servers and agent tools (16) - full detail: [data-and-analytics/mcp-servers-and-agent-tools.md](data-and-analytics/mcp-servers-and-agent-tools.md)

- **Aleph** (agent-tool): you want to give an LLM satellite imagery, terrain and building data of a location. `id:belluxx-aleph`
- **batchdata-mcp-real-estate** (agent-tool): Use for finding parcel, listing and ownership data; check it against the property's own country and city. `id:zellerhaus-batchdata-mcp-real-estate`
- **dbt-mcp** (agent-tool): an agent should explore dbt models and metrics. `id:dbt-labs-dbt-mcp`
- **gaff-check** (agent-tool): Use for zoning, land use or building code checks; check it against the property's own country and city. `id:iarfhlaith-gaff-check`
- **gis-mcp** (agent-tool): you want an MCP server that connects an agent to GIS operations such as buffers, intersections and projections. `id:mahdin75-gis-mcp`
- **Homesage.ai-Real-Estate-APIs** (agent-tool): Use for finding parcel, listing and ownership data; check it against the property's own country and city. `id:zr2021dc-homesage-ai-real-estate-apis`
- **local-austin-mcp** (agent-tool): Use for zoning, land use or building code checks; check it against the property's own country and city. `id:mindwear-capitian-local-austin-mcp`
- **mcp** (agent-tool): you need maps, geocoding and routing coverage inside China through an official MCP server. `id:baidu-maps-mcp`
- **mcp** (agent-tool): Use for market, demand and location research; check it against the property's own country and city. `id:es-ine-mcp`
- **one-roof** (agent-tool): Use for finding parcel, listing and ownership data; check it against the property's own country and city. `id:vedzilla-one-roof`
- **open-streetmap-mcp** (agent-tool): you want an MCP server giving an agent OpenStreetMap search, geocoding and routing with no paid key. `id:jagan-shanmugam-open-streetmap-mcp`
- **postgres-mcp** (agent-tool): an agent should query and tune Postgres safely. `id:crystaldba-postgres-mcp`
- **PostHog MCP** (agent-tool): an agent must read PostHog product analytics or flags; check the repo first, it is archived upstream. `id:posthog-mcp`
- **property-shared** (agent-tool): Use for finding parcel, listing and ownership data; check it against the property's own country and city. `id:paulieb89-property-shared`
- **Regrid MCP server** (agent-tool): an agent should look up parcels, check county coverage and generate Regrid API code. `id:regrid-mcp-server`
- **yerevan-gis-mcp** (agent-tool): Use for zoning, land use or building code checks; check it against the property's own country and city. `id:mheryerznkanyan-yerevan-gis-mcp`

### Frameworks, libraries and SDKs (28) - full detail: [data-and-analytics/frameworks-libraries-and-sdks.md](data-and-analytics/frameworks-libraries-and-sdks.md)

- **dbt Core** (framework): you manage analytics transformations as tested code in a warehouse. `id:dbt-labs-dbt-core`
- **duckdb** (library): you analyze files with fast in-process SQL. `id:duckdb-duckdb`
- **h3-js** (library): you want to bin communities and nodes into hexagonal cells so a globe can aggregate by zoom level. `id:uber-h3-js`
- **polars** (library): pandas is too slow for your data. `id:pola-rs-polars`
- **access** (library): Use to score how underserved an area is. `id:pysal-access`
- **censusdis** (library): Use for US population and household data by area. `id:censusdis-censusdis`
- **contextily** (library): Use for background maps in reports and plots. `id:geopandas-contextily`
- **deequ** (library): running unit tests for data on Spark. `id:awslabs-deequ`
- **duckdb-spatial** (library): you want SQL spatial analysis on large GeoParquet and GeoJSON files with no server. `id:duckdb-duckdb-spatial`
- **fg-data-profiling** (library): you want one-line exploratory data profiling. `id:data-centric-ai-community-fg-data-profiling`
- **geopandas** (library): an agent needs Python to clean, join and reproject parcel and boundary data before tiling. `id:geopandas-geopandas`
- **kedro** (framework): structuring data science code as maintainable pipelines. `id:kedro-org-kedro`
- **Leaflet** (library): Use to put parcels, businesses and results on a web map. `id:leaflet-leaflet`
- **leafmap** (library): you want interactive maps and geospatial analysis in Python notebooks. `id:opengeos-leafmap`
- **Mesa** (framework): Use to simulate how residents or customers move and spend. `id:mesa-mesa`
- **next-sitemap** (library): a brand kit, website or campaign needs next-sitemap for measuring results. `id:iamvishnusankar-next-sitemap`
- **NumPy** (library): Feed raw PCM audio into faster-whisper as float32 arrays, or do any numeric reshaping inside a media pipeline. `id:numpy`
- **osmnx** (library): analyzing street networks from OpenStreetMap. `id:gboeing-osmnx`
- **pandas** (library): you need the standard Python data analysis library. `id:pandas-dev-pandas`
- **pandas-ai** (library): you want to ask questions of dataframes in plain language. `id:sinaptik-ai-pandas-ai`
- **SALib** (library): Use to find which assumption drives a property model's result. `id:salib-salib`
- **schema-dts** (library): you need structured data types for schema.org. `id:google-schema-dts`
- **Shapely** (library): Use for setbacks, coverage and buildable envelopes. `id:shapely-shapely`
- **sodapy** (library): Use to pull city permit and parcel data. `id:afeld-sodapy`
- **spopt** (library): Use to choose the best sites among candidates. `id:pysal-spopt`
- **turf** (library): doing geospatial analysis in JavaScript. `id:turfjs-turf`
- **UrbanSim** (framework): Use for land use and household growth simulation. `id:udst-urbansim`
- **Vanna** (framework): you want a text-to-SQL layer trained on your own schema. `id:vanna-ai-vanna`

### Apps, platforms, APIs and websites (43) - full detail: [data-and-analytics/apps-platforms-apis-and-websites.md](data-and-analytics/apps-platforms-apis-and-websites.md)

- **airflow** (platform): scheduling and monitoring batch data pipelines. `id:apache-airflow`
- **Apache Superset** (platform): you want self-hosted dashboards and charts over your databases. `id:apache-superset`
- **Grafana** (platform): you need dashboards and alerts over infrastructure and application metrics. `id:grafana-grafana`
- **marimo** (app): you want reproducible reactive Python notebooks. `id:marimo-team-marimo`
- **Metabase** (platform): Give teams an accessible analytics and reporting layer on top of data sources. `id:github-metabase-metabase`
- **WrenAI** (platform): business users should ask data questions in plain language over a governed model. `id:canner-wrenai`
- **Airbyte** (platform): you need to move data between apps and a warehouse without paying per row. `id:airbytehq-airbyte`
- **American Legal code library** (website): Use for zoning, land use or building code checks; check it against the property's own country and city. `id:american-legal-codes`
- **anylabeling** (app): labeling images with AI assistance. `id:vietanhdev-anylabeling`
- **Apify** (platform): an agent needs web data such as transcripts, leads or competitor info without writing a scraper; pricing is usage-based. `id:apify`
- **Archistar** (platform): Use for zoning, land use or building code checks; check it against the property's own country and city. `id:archistar`
- **Canada National Model Codes** (website): Use for zoning, land use or building code checks; check it against the property's own country and city. `id:canada-national-codes`
- **changedetection.io** (app): Track changes to permitted public web pages and receive alerts without manually checking sites. `id:github-dgtlmoon-changedetection-io`
- **Clay** (platform): outbound lists need verified contact data at high coverage and one provider alone leaves too many gaps. `id:clay`
- **dataease** (platform): you want an open-source Tableau-style BI tool. `id:dataease-dataease`
- **eCode360** (website): Use for zoning, land use or building code checks; check it against the property's own country and city. `id:ecode360-library`
- **Grist** (platform): Build database-backed spreadsheets and lightweight internal data applications as an Airtable-style alternative. `id:github-gristlabs-grist-core`
- **ICC codes** (website): Use for zoning, land use or building code checks; check it against the property's own country and city. `id:icc-model-codes`
- **jupyterlab** (app): you need the standard notebook environment. `id:jupyterlab-jupyterlab`
- **label-studio** (platform): labeling text, images, audio or video data for ML. `id:humansignal-label-studio`
- **Landstats** (api): Use for finding parcel, listing and ownership data; check it against the property's own country and city. `id:landstats`
- **Lightdash** (platform): you want Looker-style governed analytics that agents can query through MCP. `id:lightdash-lightdash`
- **mapshaper** (utility): you want to simplify and convert boundary files to shrink them for the web. `id:mbloch-mapshaper`
- **matomo** (platform): you need self-hosted website analytics. `id:matomo-org-matomo`
- **Municode library** (website): Use for zoning, land use or building code checks; check it against the property's own country and city. `id:municode-library`
- **National Zoning Atlas** (website): Use for zoning, land use or building code checks; check it against the property's own country and city. `id:national-zoning-atlas-site`
- **Nominatim** (utility): you want to self-host OpenStreetMap geocoding; follow the public usage policy if you use osm.org servers. `id:osm-search-nominatim`
- **openrouteservice** (utility): you want an open routing and isochrone API you can self-host. `id:giscience-openrouteservice`
- **Overture Maps CLI** (utility): Use for businesses and building footprints in an area. `id:overturemaps-overturemaps-py`
- **Parceled** (api): Use for zoning, land use or building code checks; check it against the property's own country and city. `id:parceled-data`
- **photon** (utility): you want fast search-as-you-type geocoding on OpenStreetMap data. `id:komoot-photon`
- **Placestack** (api): Use for zoning, land use or building code checks; check it against the property's own country and city. `id:placestack`
- **posthog** (platform): a brand kit, website or campaign needs posthog for measuring results. `id:posthog-posthog`
- **QGIS** (app): working with maps and geospatial data. `id:qgis-qgis`
- **redash** (platform): teams share SQL queries and dashboards. `id:getredash-redash`
- **Regrid Parcel API** (api): you need real property lines for a map, ideally by streaming parcel vector tiles for the viewed area rather than loading the whole country. `id:regrid-parcel-api`
- **Regrid Tileserver API docs** (api): you want real parcel lines to appear only as the user zooms into an area, without storing every parcel yourself. `id:regrid-tileserver-api-docs`
- **serpbear** (app): you need to track search rankings. `id:towfiqi-serpbear`
- **Tableau** (platform): an organization standardizes on enterprise BI; github-metabase-metabase is the open-source alternative. `id:tableau`
- **unlighthouse** (utility): a brand kit, website or campaign needs unlighthouse for measuring results. `id:harlan-zw-unlighthouse`
- **unstract** (platform): extracting structured data from documents with LLMs in pipelines. `id:zipstack-unstract`
- **valhalla** (utility): you want an open-source routing engine for travel times and isochrones between nodes. `id:valhalla-valhalla`
- **Zoneomics zoning API** (api): Use for zoning, land use or building code checks; check it against the property's own country and city. `id:zoneomics-zoning-api`

### Models, research and datasets (11) - full detail: [data-and-analytics/models-research-and-datasets.md](data-and-analytics/models-research-and-datasets.md)

- **data** (dataset): you want free global open map data (buildings, places, roads, divisions) in cloud-native formats for a base layer. `id:overturemaps-data`
- **ai-zoning** (research): Use as a method for extracting zoning terms at scale. `id:dmilo75-ai-zoning`
- **GlobalMLBuildingFootprints** (dataset): you want worldwide building footprints derived from imagery as a base for extruded 3D buildings. `id:microsoft-globalmlbuildingfootprints`
- **National Zoning and Land Use Database** (dataset): Use for comparing US zoning strictness. `id:mtmleczko-nzlud`
- **Open Zoning Feed Specification** (research): Use for zoning, land use or building code checks; check it against the property's own country and city. `id:open-zoning-feed-spec`
- **openaddresses** (dataset): you want a global repository of open address, building and some parcel data; coverage and licences vary by source. `id:openaddresses-openaddresses`
- **State zoning atlas downloads** (dataset): Use for zoning, land use or building code checks; check it against the property's own country and city. `id:state-zoning-atlas-data`
- **Statistics Canada data** (dataset): Use for market, demand and location research; check it against the property's own country and city. `id:statcan-data`
- **US Census Building Permits Survey** (dataset): Use for market, demand and location research; check it against the property's own country and city. `id:census-building-permits`
- **us-building-codes-dataset** (dataset): Use for zoning, land use or building code checks; check it against the property's own country and city. `id:thexqin-us-building-codes-dataset`
- **zoning-gpt** (research): Use as a reference for zoning extraction and its evaluation. `id:national-zoning-atlas-zoning-gpt`

### Learning, examples and other (45) - full detail: [data-and-analytics/learning-examples-and-other.md](data-and-analytics/learning-examples-and-other.md)

- **360-MLS-Downloader** (repository): Use for finding parcel, listing and ownership data; check it against the property's own country and city. `id:fjimenez77-360-mls-downloader`
- **360-Virtual-Tour-Creator-Softwares** (repository): Use for selling, leasing and managing property; check it against the property's own country and city. `id:gadlol-360-virtual-tour-creator-softwares`
- **actor-zillow-api-scraper** (repository): Use for finding parcel, listing and ownership data; check it against the property's own country and city. `id:cermak-petr-actor-zillow-api-scraper`
- **AI-CAD-Audit-System** (repository): Use for zoning, land use or building code checks; check it against the property's own country and city. `id:2sellyogurt-ai-cad-audit-system`
- **Building_Code_RAG_Using_CodeLlama_and_Qdrant** (repository): Use for zoning, land use or building code checks; check it against the property's own country and city. `id:aniket-work-building-code-rag-using-codellama-and-qdrant`
- **census_area** (repository): Use for market, demand and location research; check it against the property's own country and city. `id:datamade-census-area`
- **census-data-aggregator** (repository): Use for market, demand and location research; check it against the property's own country and city. `id:datadesk-census-data-aggregator`
- **census-data-downloader** (repository): Use for market, demand and location research; check it against the property's own country and city. `id:datadesk-census-data-downloader`
- **censusapi** (repository): Use for market, demand and location research; check it against the property's own country and city. `id:hrecht-censusapi`
- **chiban-oss** (repository): Use for zoning, land use or building code checks; check it against the property's own country and city. `id:chiban-org-chiban-oss`
- **clone-reales-real-estate** (repository): Use for selling, leasing and managing property; check it against the property's own country and city. `id:kangel7-clone-reales-real-estate`
- **CODE-ACCORD** (repository): Use for zoning, land use or building code checks; check it against the property's own country and city. `id:accord-project-code-accord`
- **crm** (repository): Use for selling, leasing and managing property; check it against the property's own country and city. `id:frappe-crm`
- **End-to-End-Airbnb-Price-Prediction** (repository): Use for selling, leasing and managing property; check it against the property's own country and city. `id:kalyanm45-end-to-end-airbnb-price-prediction`
- **gozillow** (repository): Use for finding parcel, listing and ownership data; check it against the property's own country and city. `id:johnbalvin-gozillow`
- **HomeHarvest** (repository): Use for finding parcel, listing and ownership data; check it against the property's own country and city. `id:zacharyhampton-homeharvest`
- **labs-zap-search** (repository): Use for zoning, land use or building code checks; check it against the property's own country and city. `id:nycplanning-labs-zap-search`
- **leaflet.reachability** (repository): Use for market, demand and location research; check it against the property's own country and city. `id:trafforddatalab-leaflet-reachability`
- **mapbox-isochrone** (repository): Use for market, demand and location research; check it against the property's own country and city. `id:mapbox-mapbox-isochrone`
- **MicroCommunity** (repository): Use for selling, leasing and managing property; check it against the property's own country and city. `id:java110-microcommunity`
- **nyc-subway-isochrones** (repository): Use for market, demand and location research; check it against the property's own country and city. `id:chriswhong-nyc-subway-isochrones`
- **OpenProperty** (repository): Use for selling, leasing and managing property; check it against the property's own country and city. `id:clawnify-openproperty`
- **openresync** (repository): Use for finding parcel, listing and ownership data; check it against the property's own country and city. `id:tylercollier-openresync`
- **pandana** (repository): Use for zoning, land use or building code checks; check it against the property's own country and city. `id:udst-pandana`
- **Permit-Forge** (repository): Use for zoning, land use or building code checks; check it against the property's own country and city. `id:makazhanalpamys-permit-forge`
- **property_web_builder** (repository): Use for selling, leasing and managing property; check it against the property's own country and city. `id:etewiah-property-web-builder`
- **PyAEZ** (repository): Use for zoning, land use or building code checks; check it against the property's own country and city. `id:gicait-pyaez`
- **pyzill** (repository): Use for finding parcel, listing and ownership data; check it against the property's own country and city. `id:johnbalvin-pyzill`
- **QgisCadastrePlugin** (repository): Use for finding parcel, listing and ownership data; check it against the property's own country and city. `id:3liz-qgiscadastreplugin`
- **QloApps** (repository): Use for selling, leasing and managing property; check it against the property's own country and city. `id:qloapps-qloapps`
- **r5** (repository): Use for market, demand and location research; check it against the property's own country and city. `id:conveyal-r5`
- **RealEstateCRM** (repository): Use for selling, leasing and managing property; check it against the property's own country and city. `id:prolinkinfo-realestatecrm`
- **realtor** (repository): Use for finding parcel, listing and ownership data; check it against the property's own country and city. `id:cjchika-realtor`
- **RedfinScraper** (repository): Use for finding parcel, listing and ownership data; check it against the property's own country and city. `id:ryansherby-redfinscraper`
- **routingpy** (repository): Use for market, demand and location research; check it against the property's own country and city. `id:routingpy-routingpy`
- **scraping-real-estate-data-with-python** (repository): Use for finding parcel, listing and ownership data; check it against the property's own country and city. `id:oxylabs-scraping-real-estate-data-with-python`
- **second-city-zoning** (repository): Use for zoning, land use or building code checks; check it against the property's own country and city. `id:datamade-second-city-zoning`
- **Smart-Rent-System** (repository): Use for selling, leasing and managing property; check it against the property's own country and city. `id:hitesh-kumar123-smart-rent-system`
- **tpt-building-designer** (repository): Use for zoning, land use or building code checks; check it against the property's own country and city. `id:tpt-solutions-tpt-building-designer`
- **UKCensusAPI** (repository): Use for market, demand and location research; check it against the property's own country and city. `id:virgesmith-ukcensusapi`
- **Vermont-Zoning-Atlas** (repository): Use for zoning, land use or building code checks; check it against the property's own country and city. `id:verso-uvm-vermont-zoning-atlas`
- **virginiazoningatlas** (repository): Use for zoning, land use or building code checks; check it against the property's own country and city. `id:housingforwardva-virginiazoningatlas`
- **web-map** (repository): Use for zoning, land use or building code checks; check it against the property's own country and city. `id:zoningatlas-web-map`
- **zoning-guide-detroit** (repository): Use for zoning, land use or building code checks; check it against the property's own country and city. `id:detroit-urban-tech-meetup-zoning-guide-detroit`
- **zoning.space** (repository): Use for zoning, land use or building code checks; check it against the property's own country and city. `id:zoningspace-zoning-space`

