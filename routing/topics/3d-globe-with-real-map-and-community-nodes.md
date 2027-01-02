# Topic: 3D globe with real maps, parcel lines and community nodes

Globe and map engines (CesiumJS, MapLibre, deck.gl, three-globe), 3D Tiles and photorealistic tiles, vector tile pipelines (tippecanoe, PMTiles), open and paid parcel, building and address data, force-graph and H3 aggregation, geocoding and routing, and MCP servers for maps.

- Entries: 210 across 19 categories
- Categories to also check: [`3D & Immersive`](../categories/3d-and-immersive.md), [`Data & Analytics`](../categories/data-and-analytics.md)
- Router: [ROUTER.md](../ROUTER.md)

## Start here (editor's picks for this topic)

- **cesium** (library, Apache-2.0) An open-source JavaScript library for world-class 3D globes and maps :earth_americas: _Use when:_ you need a 3D globe or 3D geospatial scene in the browser. <https://github.com/CesiumGS/cesium> `id:cesiumgs-cesium`
- **maplibre-gl-js** (library) MapLibre GL JS - Interactive vector tile maps in the browser _Use when:_ you want open-source interactive vector maps in the browser, free of vendor lock-in. <https://github.com/maplibre/maplibre-gl-js> `id:maplibre-maplibre-gl-js`
- **deck.gl** (library, MIT) WebGL2 powered visualization framework _Use when:_ you want WebGL layers for large geospatial and 3D map visualisations. <https://github.com/visgl/deck.gl> `id:visgl-deck-gl`
- **globe.gl** (library, MIT) UI component for Globe Data Visualization using ThreeJS/WebGL _Use when:_ you want a ready 3D globe component with points, arcs, polygons, hex bins, labels and custom 3D objects, the fastest start for a community-node globe. <https://github.com/vasturiano/globe.gl> `id:vasturiano-globe-gl`
- **3d-force-graph** (library, MIT) 3D force-directed graph component using ThreeJS/WebGL _Use when:_ you want a 3D force-directed network of nodes and links to show communities and connections. <https://github.com/vasturiano/3d-force-graph> `id:vasturiano-3d-force-graph`
- **PMTiles** (utility) Pyramids of map tiles in a single file on static storage _Use when:_ you want to host map tiles as one static file with no tile server. <https://github.com/protomaps/PMTiles> `id:protomaps-pmtiles`
- **tippecanoe** (utility, BSD-2-Clause) Build vector tilesets from large collections of GeoJSON features. _Use when:_ you want to turn huge GeoJSON files (such as parcels) into small vector tilesets that load fast at any zoom. <https://github.com/felt/tippecanoe> `id:felt-tippecanoe`
- **3DTilesRendererJS** (library, Apache-2.0) Renderer for 3D Tiles in Javascript using three.js, Babylon.js, and r3f _Use when:_ you want to stream massive 3D Tiles scenes (cities, terrain) in three.js or Babylon.js. <https://github.com/NASA-AMMOS/3DTilesRendererJS> `id:nasa-ammos-3dtilesrendererjs`
- **data** (dataset, MIT) Overture Maps Data _Use when:_ you want free global open map data (buildings, places, roads, divisions) in cloud-native formats for a base layer. <https://github.com/OvertureMaps/data> `id:overturemaps-data`
- **Regrid Parcel API** (api) Nationwide US (plus Canada and parts of Europe) parcel boundaries, ownership, zoning, addresses and matched building footprints through REST and a token; also has a tile server and a data store. _Use when:_ you need real property lines for a map, ideally by streaming parcel vector tiles for the viewed area rather than loading the whole country. <https://regrid.com/api> `id:regrid-parcel-api`
- **Cesium ion MCP server** (agent-tool) Cesium's hosted MCP server (OAuth sign-in): an agent can search your ion assets, upload data for tiling, label assets and check tiling status, then wire assets into a CesiumJS viewer. _Use when:_ an agent builds a CesiumJS globe and should find, upload and check 3D Tiles and terrain assets in your Cesium ion account itself. <https://cesium.com/learn/ion/mcp> `id:cesium-ion-mcp-server`
- **Mapbox MCP Server docs** (agent-tool) Official Mapbox MCP server (hosted endpoint, npm or local): geocoding, POI search, directions, isochrones, static maps and offline Turf.js tools such as distance, buffer and area. Needs a Mapbox token. _Use when:_ an agent needs geocoding, routing and quick spatial calculations while building a map or globe app. <https://docs.mapbox.com/api/guides/mcp-server> `id:mapbox-mcp-server-docs`
- **h3-js** (library, Apache-2.0) h3-js provides a JavaScript version of H3, a hexagon-based geospatial indexing system. _Use when:_ you want to bin communities and nodes into hexagonal cells so a globe can aggregate by zoom level. <https://github.com/uber/h3-js> `id:uber-h3-js`
- **three.js** (library, MIT) Lightweight, cross-browser JavaScript 3D library with WebGL and WebGPU renderers plus SVG and CSS3D add-ons. _Use when:_ you need to put interactive 3D graphics on a web page. <https://github.com/mrdoob/three.js> `id:mrdoob-three-js`
- **React Three Fiber** (library, MIT) React renderer for three.js: build 3D scenes as declarative React components. _Use when:_ you want three.js scenes inside a React app, structured as components. <https://github.com/pmndrs/react-three-fiber> `id:pmndrs-react-three-fiber`
- **GSAP** (repository, unknown) GSAP (GreenSock Animation Platform), a JavaScript animation library for the modern web _Use when:_ you need a mature, framework-agnostic JavaScript animation library, including ScrollTrigger scroll animation. <https://github.com/greensock/GSAP> `id:greensock-gsap`
- **cloudai-x/threejs-skills** (agent-skill, MIT) Agent skills for Three.js covering scene setup, materials, lighting, camera work and keyframe, skeletal and morph-target animation in Claude Code or Cursor. _Use when:_ an agent needs to generate or debug Three.js scenes and animations without trial-and-error on the API. <https://github.com/cloudai-x/threejs-skills> `id:cloudai-x-threejs-skills`

Step-by-step guide: [`workflows/3d-globe-real-maps-and-community-nodes.md`](../../workflows/3d-globe-real-maps-and-community-nodes.md)

**Cautions:** Stream tiles by zoom level; check parcel coverage and licences (no free nationwide parcel set); keep tokens server-side; credit data sources; test on a mid-range phone.

## How to use this file (do not skip)

1. Write down the task as 2-6 needs (for example: caption, animate, render, add sound).
2. Read EVERY group heading below and the full list under each group that could touch a need. Do not stop at the first match; popular tools are not always the best fit.
3. Shortlist 1-3 candidates per need. Prefer entries marked featured in the shortlist, then compare licence, kind, maintenance and fit.
4. Answer with a TOOL PLAN table: need | chosen tool (url) | why it fits | how to use it in this workflow | fallback.
5. Add a line `Considered and rejected:` naming relevant tools you did not pick and why. This proves you read the list.
6. If a need is not covered here, say so and check the related files linked at the top before searching elsewhere.
7. Links are not installed tools. Check licence, security and cost upstream and ask the user before installing, paying or running third-party code.

## Everything tagged for this topic

Large list (210 entries): every entry is listed below in brief. Open the group file for full descriptions of any candidate.

### Agent skills and collections (6) - full detail: [3d-globe-with-real-map-and-community-nodes/agent-skills-and-collections.md](3d-globe-with-real-map-and-community-nodes/agent-skills-and-collections.md)

- **awesome-maplibre** (collection): you want the community map of everything that uses or supports MapLibre: plugins, tools, styles and examples. `id:maplibre-awesome-maplibre`
- **cloudai-x/threejs-skills** (agent-skill): an agent needs to generate or debug Three.js scenes and animations without trial-and-error on the API. `id:cloudai-x-threejs-skills`
- **maplibre-agent-skills** (agent-skill): you want community agent skills that teach an AI coding assistant to write correct MapLibre GL JS code. `id:maplibre-maplibre-agent-skills`
- **3d-tiles-samples** (collection): you want sample tilesets to learn and test 3D Tiles loading. `id:cesiumgs-3d-tiles-samples`
- **hyperrealistic3d** (agent-skill): modelling a hero prop to realistic standard. `id:hyper3dp-hyperrealistic3d`
- **jithinolickal/blender** (agent-skill): driving Blender from an agent for general 3D work. `id:jithinolickal-blender`

### MCP servers and agent tools (43) - full detail: [3d-globe-with-real-map-and-community-nodes/mcp-servers-and-agent-tools.md](3d-globe-with-real-map-and-community-nodes/mcp-servers-and-agent-tools.md)

- **Chrome DevTools MCP** (agent-tool): an agent should read real network calls and debug pages in Chrome. `id:chromedevtools-chrome-devtools-mcp`
- **Google Maps Grounding Lite MCP** (agent-tool): an agent must find local businesses and their details, for example shops with no website. `id:google-maps-grounding-lite-mcp`
- **playwright mcp** (agent-tool): Give coding agents controlled browser interaction and UI testing through Playwright MCP. `id:github-microsoft-playwright-mcp`
- **3d-asset-server** (agent-tool): a tool needs one search endpoint across asset sites. `id:arielshad-3d-asset-server`
- **Aleph** (agent-tool): you want to give an LLM satellite imagery, terrain and building data of a location. `id:belluxx-aleph`
- **Audacity MCP** (agent-tool): an agent should drive Audacity directly - cleaning voiceovers, cutting audio, applying effects - instead of manual editing. `id:github-xdarkzx-audacity-mcp`
- **AutoCAD MCP** (agent-tool): an agent must produce or edit real DXF or DWG drawings; headless mode needs no AutoCAD. `id:u-c4n-autocad-mcp`
- **beehiiv MCP server** (agent-tool): an agent should analyze newsletter performance data or draft content and automations inside a beehiiv workspace, e.g. mining A/B-test history for what `id:beehiiv-mcp`
- **blender-assets-mcp** (agent-tool): dressing a Blender scene with free assets. `id:timothefcn-blender-assets-mcp`
- **cc0-mcp** (agent-tool): you need CC0-only asset search from an agent or script. `id:3dcghub-cc0-mcp`
- **Cesium ion MCP server** (agent-tool): an agent builds a CesiumJS globe and should find, upload and check 3D Tiles and terrain assets in your Cesium ion account itself. `id:cesium-ion-mcp-server`
- **comfyui-mcp** (agent-tool): generating textures or concept targets through ComfyUI. `id:artokun-comfyui-mcp`
- **DataForSEO MCP Server** (agent-tool): an agent needs keyword volumes, SERP results or backlink data from the DataForSEO API. `id:dataforseo-mcp-server-typescript`
- **game-asset-mcp (local library)** (agent-tool): agents must find assets already on disk. `id:jbcom-game-asset-mcp`
- **game-assets MCP** (agent-tool): an agent needs free models, textures, sky or sound from many libraries. `id:rare-works-game-assets`
- **gis-mcp** (agent-tool): you want an MCP server that connects an agent to GIS operations such as buffers, intersections and projections. `id:mahdin75-gis-mcp`
- **godot-ai** (agent-tool): an agent works inside the Godot editor. `id:hi-godot-godot-ai`
- **Horizun Revit MCP** (agent-tool): Use only if you have Revit on Windows. `id:horizungroup-horizun-revit-mcp`
- **Hostinger MCP server** (agent-tool): an agent should deploy or administer Hostinger websites, DNS or VPS infrastructure through conversation rather than the hPanel dashboard. `id:hostinger-mcp`
- **idfkit-mcp** (agent-tool): an agent should run energy studies; simulation needs EnergyPlus installed. `id:idfkit-idfkit-mcp`
- **IvanMurzak Unity-MCP** (agent-tool): one MCP stack should cover several engines. `id:ivanmurzak-unity-mcp`
- **Mapbox MCP Server docs** (agent-tool): an agent needs geocoding, routing and quick spatial calculations while building a map or globe app. `id:mapbox-mcp-server-docs`
- **mcp** (agent-tool): you need maps, geocoding and routing coverage inside China through an official MCP server. `id:baidu-maps-mcp`
- **MCP for Unity** (agent-tool): an agent works inside Unity. `id:coplaydev-unity-mcp`
- **Meshy MCP server** (agent-tool): a specific prop does not exist in free libraries. `id:meshy-dev-meshy-mcp-server`
- **open-streetmap-mcp** (agent-tool): you want an MCP server giving an agent OpenStreetMap search, geocoding and routing with no paid key. `id:jagan-shanmugam-open-streetmap-mcp`
- **Orkas VideoStudio** (agent-tool): an agent should cut episodes from files on this machine. `id:orkas-ai-orkas-videostudio`
- **Poly Pizza MCP** (agent-tool): an agent needs quick GLB props. `id:matthewhallcom-poly-pizza-mcp`
- **polyhaven-mcp** (agent-tool): only Poly Haven is needed. `id:rn0000-polyhaven-mcp`
- **PostHog MCP** (agent-tool): an agent must read PostHog product analytics or flags; check the repo first, it is archived upstream. `id:posthog-mcp`
- **Regrid MCP server** (agent-tool): an agent should look up parcels, check county coverage and generate Regrid API code. `id:regrid-mcp-server`
- **Resend MCP** (agent-tool): an agent has to send transactional or outreach email through a Resend account. `id:resend-resend-mcp`
- **Roblox Studio MCP (Chrrxs)** (agent-tool): Studio's built-in MCP server lacks the debugging or profiling tools you need; try it on a test place. `id:chrrxs-robloxstudio-mcp`
- **Search Console MCP (mcp-gsc)** (agent-tool): an agent has to pull Search Console queries, pages and indexing data for an SEO audit. `id:aminforou-mcp-gsc`
- **SketchUp MCP** (agent-tool): Use only if you have SketchUp and want an agent to drive it. `id:mhyrr-sketchup-mcp`
- **three.ws 3D Toolkit MCP** (agent-tool): you want draw calls and triangles with each screenshot. `id:nirholas-three-ws-3d-toolkit`
- **ThreeNative Asset MCP** (agent-tool): an agent should fetch CC0 materials itself. `id:threenativehq-threenative-asset-mcp`
- **Threesmith** (agent-tool): verifying a scene renders at all after a change. `id:laaielichter-threesmith`
- **Tripo MCP** (agent-tool): generating a model with Tripo from an agent. `id:vast-ai-research-tripo-mcp`
- **TubeLab YouTube MCP** (agent-tool): Claude needs real YouTube channel and outlier data for content research instead of guessing from training data. `id:tubelab-youtube-mcp`
- **unreal-engine-mcp** (agent-tool): building in Unreal from an agent. `id:flopperam-unreal-engine-mcp`
- **Vexor** (agent-tool): an agent must locate things in a large project by describing them. `id:scarletkc-vexor`
- **vidIQ for Claude** (agent-tool): you want YouTube keyword and competitor data inside Claude; the connector is free on every vidIQ plan. `id:vidiq-claude-connector`

### Frameworks, libraries and SDKs (75) - full detail: [3d-globe-with-real-map-and-community-nodes/frameworks-libraries-and-sdks.md](3d-globe-with-real-map-and-community-nodes/frameworks-libraries-and-sdks.md)

- **3d-force-graph** (library): you want a 3D force-directed network of nodes and links to show communities and connections. `id:vasturiano-3d-force-graph`
- **deck.gl** (library): you want WebGL layers for large geospatial and 3D map visualisations. `id:visgl-deck-gl`
- **drei** (library): building React Three Fiber scenes and you want the standard helper kit: orbit and scroll controls, text, environment, shaders, float and camera rigs. `id:pmndrs-drei`
- **globe.gl** (library): you want a ready 3D globe component with points, arcs, polygons, hex bins, labels and custom 3D objects, the fastest start for a community-node globe. `id:vasturiano-globe-gl`
- **glTF-Transform** (library): shrinking and cleaning a garment GLB (textures, meshes, compression) before uploading to Shopify. `id:donmccurdy-gltf-transform`
- **h3-js** (library): you want to bin communities and nodes into hexagonal cells so a globe can aggregate by zoom level. `id:uber-h3-js`
- **lenis** (library): a site needs buttery smooth scrolling; pairs well with GSAP ScrollTrigger; respect reduced-motion preferences. `id:darkroomengineering-lenis`
- **litellm** (library): one OpenAI-style interface should reach 100+ LLM providers with spend tracking. `id:berriai-litellm`
- **maplibre-gl-js** (library): you want open-source interactive vector maps in the browser, free of vendor lock-in. `id:maplibre-maplibre-gl-js`
- **postprocessing** (library): adding film looks and effects to a three.js render. `id:pmndrs-postprocessing`
- **React Three Fiber** (library): you want three.js scenes inside a React app, structured as components. `id:pmndrs-react-three-fiber`
- **react-map-gl** (library): your app is React and you want the standard declarative wrapper for MapLibre or Mapbox with deck.gl overlays. `id:visgl-react-map-gl`
- **react-three-map** (library): you want to place react-three-fiber 3D objects (custom models, nodes) on a MapLibre or Mapbox map. `id:rodrigohamuy-react-three-map`
- **terra-draw** (library): you want drawing and editing of points, lines and polygons on MapLibre, Mapbox, Leaflet, OpenLayers or Google Maps with one API. `id:jameslmilner-terra-draw`
- **three-globe** (library): you want the globe as a reusable three.js object to place inside your own scene, camera and effects. `id:vasturiano-three-globe`
- **three.js** (library): you need to put interactive 3D graphics on a web page. `id:mrdoob-three-js`
- **3DTilesRendererJS** (library): you want to stream massive 3D Tiles scenes (cities, terrain) in three.js or Babylon.js. `id:nasa-ammos-3dtilesrendererjs`
- **anymap-ts** (library): you want interactive MapLibre maps in Python and Jupyter. `id:opengeos-anymap-ts`
- **cesium** (library): you need a 3D globe or 3D geospatial scene in the browser. `id:cesiumgs-cesium`
- **cesium-unreal** (library): you want a streamed real-world globe inside Unreal Engine. `id:cesiumgs-cesium-unreal`
- **cobe** (library): you want a tiny 5KB WebGL globe with markers for hero sections and lightweight community maps. `id:shuding-cobe`
- **Delatin** (library): Use to draw a parcel's terrain in the browser without a very heavy model. `id:mapbox-delatin`
- **earthkit** (library): Use in a new WebGPU project only, since it pins much newer three.js versions. `id:romainlg29-earthkit`
- **encom-globe** (library): you want a sci-fi hologram-style globe look to borrow from. `id:arscan-encom-globe`
- **FastNoise2** (library): you need fast procedural noise for terrain, caves or textures and want to design it in a node graph. `id:auburn-fastnoise2`
- **flutter-maplibre-gl** (library): your app is Flutter and you want a MapLibre plugin. `id:maplibre-flutter-maplibre-gl`
- **geo-three** (library): a game needs real-world ground. `id:tentone-geo-three`
- **geojson-vt** (library): you want to slice GeoJSON into vector tiles in the browser on the fly. `id:mapbox-geojson-vt`
- **geopandas** (library): an agent needs Python to clean, join and reproject parcel and boundary data before tiling. `id:geopandas-geopandas`
- **godot_heightmap_plugin** (library): sculpting terrain in Godot. `id:zylann-godot-heightmap-plugin`
- **HexStrike AI MCP Agents** (framework): running authorized penetration tests and you want an MCP execution layer over standard security tooling; requires strict isolation, allowlists and aud `id:hexstrike-ai`
- **IFC-Lite** (library): you need lightweight browser-based IFC viewing or want to expose BIM data to agents through MCP without a heavy desktop application. `id:ifc-lite`
- **L7** (library): you want large-scale WebGL geospatial layers with simple declarative config. `id:antvis-l7`
- **leafmap** (library): you want interactive maps and geospatial analysis in Python notebooks. `id:opengeos-leafmap`
- **LithoSphere** (library): Use to show real or custom map tiles and elevation on a globe. `id:nasa-ammos-lithosphere`
- **mapbox-gl-draw** (library): you want classic draw tools; check its MapLibre-compatible forks and versions first. `id:mapbox-mapbox-gl-draw`
- **mapbox-gl-js** (library): you want a polished globe-capable vector map; note the v2 and later licence needs a Mapbox token and terms, so MapLibre is the open alternative. `id:mapbox-mapbox-gl-js`
- **maplibre-cog-protocol** (library): you want to display Cloud Optimized GeoTIFFs and elevation data directly in MapLibre. `id:geomatico-maplibre-cog-protocol`
- **maplibre-compose** (library): your app is Kotlin Compose Multiplatform and you want MapLibre maps. `id:maplibre-maplibre-compose`
- **maplibre-contour** (library): you want contour lines generated on the fly from raster elevation tiles in MapLibre. `id:onthegomap-maplibre-contour`
- **maplibre-gl-directions** (library): you want to show and edit routing directions on a MapLibre map. `id:maplibre-maplibre-gl-directions`
- **maplibre-gl-export** (library): you want an export-to-PDF or image control for a MapLibre map. `id:watergis-maplibre-gl-export`
- **maplibre-gl-leaflet** (library): you have a Leaflet app and want MapLibre vector rendering with minimal changes. `id:maplibre-maplibre-gl-leaflet`
- **maplibre-gl-lidar** (library): you want LiDAR point clouds visualised inside MapLibre. `id:opengeos-maplibre-gl-lidar`
- **maplibre-gl-terradraw** (library): you want ready MapLibre draw controls built on Terra Draw. `id:watergis-maplibre-gl-terradraw`
- **maplibre-native** (library): you want MapLibre maps in native iOS and Android apps. `id:maplibre-maplibre-native`
- **maplibre-react-native** (library): your mobile app is React Native and you want MapLibre maps. `id:maplibre-maplibre-react-native`
- **maplibre-three-plugin** (library): you want a bridge that renders three.js models inside a MapLibre GL JS map. `id:dvt3d-maplibre-three-plugin`
- **maptiler-sdk-js** (library): you want a MapLibre-based SDK tied to MapTiler Cloud hosted maps, geocoding and terrain. `id:maptiler-maptiler-sdk-js`
- **meshoptimizer** (library): 3D models load or render too slowly and you want to compress and reorder meshes, for example with gltfpack. `id:zeux-meshoptimizer`
- **ngx-maplibre-gl** (library): your app is Angular and you want MapLibre bindings. `id:maplibre-ngx-maplibre-gl`
- **Omega** (framework): you want to build agents or agent teams that run for long periods and improve themselves, and you want an MCP-aware TypeScript base. `id:future-agi-omega`
- **osmnx** (library): analyzing street networks from OpenStreetMap. `id:gboeing-osmnx`
- **pmtiles-rs** (library): you need a Rust PMTiles reader and writer. `id:stadiamaps-pmtiles-rs`
- **py-maplibregl** (library): you want Python bindings for MapLibre GL JS. `id:eoda-dev-py-maplibregl`
- **PyGeoHydro** (library): Use to add flood zones, streams and soil data to a land study. `id:hyriver-pygeohydro`
- **react-force-graph** (library): you want 2D, 3D, VR or AR force-directed graphs as React components. `id:vasturiano-react-force-graph`
- **react-globe.gl** (library): your app is React and you want globe.gl as a component. `id:vasturiano-react-globe-gl`
- **react-map-components-maplibre** (library): you want a React component framework for building GIS-style apps on MapLibre. `id:mapcomponents-react-map-components-maplibre`
- **solid-map-gl** (library): your app is SolidJS and you want MapLibre components. `id:gishub4-solid-map-gl`
- **svelte-maplibre** (library): your app is Svelte and you want declarative MapLibre components. `id:dimfeld-svelte-maplibre`
- **svelte-maplibre-gl** (library): you want a newer Svelte wrapper for MapLibre GL JS. `id:mierune-svelte-maplibre-gl`
- **tellux** (library): you want an open-source Three.js Earth engine for digital globes and digital twins. `id:cyanfish-x-tellux`
- **Terrain3D** (library): a Godot 4 game needs large, sculptable terrain without building your own terrain system. `id:tokisangames-terrain3d`
- **terriajs** (framework): you want a ready platform for 2D and 3D geospatial data catalogs, built on Cesium. `id:terriajs-terriajs`
- **three-forcegraph** (library): you want a force-directed graph as a three.js object to combine with a globe in one scene. `id:vasturiano-three-forcegraph`
- **three-tile** (library): you want a lightweight 3D tile map and terrain framework on three.js. `id:sxguojf-three-tile`
- **THREE.Terrain** (library): you want procedural terrain generation inside a three.js scene. `id:icecreamyou-three-terrain`
- **threejs-worldgen** (library): you want terrain plus grass presets in one package; new and unproven. `id:ahzs645-threejs-worldgen`
- **turf** (library): doing geospatial analysis in JavaScript. `id:turfjs-turf`
- **v-mapbox** (library): you want declarative Vue 3 components that work with both Mapbox GL and MapLibre GL. `id:vinayakkulkarni-v-mapbox`
- **Voxel Tools for Godot** (library): you need Minecraft-style or smooth voxel worlds with digging and building in Godot 4. `id:zylann-godot-voxel`
- **vue-cesium** (library): your app is Vue and you want CesiumJS components. `id:zouyaoji-vue-cesium`
- **vue-maplibre-gl** (library): your app is Vue 3 and you want a MapLibre plugin. `id:indoorequal-vue-maplibre-gl`
- **WebWorldWind** (library): you want an open NASA SDK for a 3D globe with terrain and imagery layers. `id:nasaworldwind-webworldwind`

### Apps, platforms, APIs and websites (55) - full detail: [3d-globe-with-real-map-and-community-nodes/apps-platforms-apis-and-websites.md](3d-globe-with-real-map-and-community-nodes/apps-platforms-apis-and-websites.md)

- **bifrost** (platform): you want a high-performance open-source LLM gateway. `id:maximhq-bifrost`
- **Blender-OSM** (app): a project needs the real urban context around a site as a 3D massing environment in minutes rather than modeled by hand. `id:blender-osm`
- **gateway** (platform): you need a fast AI gateway with guardrails across many models. `id:portkey-ai-gateway`
- **tippecanoe** (utility): you want to turn huge GeoJSON files (such as parcels) into small vector tilesets that load fast at any zoom. `id:felt-tippecanoe`
- **3d-tiles-validator** (utility): you need to validate tilesets you generate before serving them. `id:cesiumgs-3d-tiles-validator`
- **basemaps** (utility): you want to generate your own basemap PMTiles and styles from OpenStreetMap, served from static storage. `id:protomaps-basemaps`
- **Basesheet site base plan** (app): Use to get real site context for any US address before drawing a layout. `id:hthillman-site-base-plan`
- **BeatDesign** (app): you want a Higgsfield-style board you control. `id:beatapi-beatdesign`
- **BlenderGIS** (utility): you want to bring real-world maps, terrain and OSM data into Blender. `id:domlysz-blendergis`
- **Blosm for Blender** (app): Use to block out a city or landscape from real map data; check map and imagery terms before shipping anything. `id:vvoovv-blosm`
- **DevAssistant** (platform): an agent-driven pipeline needs hosted video/image/3D generation through one MCP connection - e.g. turning Blender camera moves plus room stills into p `id:devassistant`
- **font-maker** (utility): you need to convert font files into MapLibre glyph fontstacks for custom label typography. `id:maplibre-font-maker`
- **gltf-pipeline** (utility): converting glTF to GLB and applying Draco compression from the command line. `id:cesiumgs-gltf-pipeline`
- **go-pmtiles** (utility): you want a CLI to extract a region from a planet PMTiles and upload it to static hosting. `id:protomaps-go-pmtiles`
- **Google Map Tiles API overview** (api): you need to choose which Google tile type to stream into a custom map or globe. `id:google-map-tiles-api-overview`
- **Google Map Tiles API: Photorealistic 3D Tiles** (api): you want realistic city detail at close zoom on a globe by streaming tiles instead of modelling buildings; check cost and terms first. `id:google-map-tiles-api-photorealistic-3d-tiles`
- **gotiler** (utility): you want to convert point clouds and gaussian splats into 3D Tiles. `id:mfbonfigli-gotiler`
- **IfcSheet** (app): the model is IFC and you want an open-source drawing set an agent can produce. `id:bimvoice-ifcsheet`
- **kepler.gl** (app): you want a no-code geospatial analysis and map visualisation tool. `id:keplergl-kepler-gl`
- **Lot Split Feasibility** (app): Use as a reference for rule-based lot layout; ask the author about reuse before copying code. `id:hartc17-lot-split-feasibility`
- **mago-3d-tiler** (utility): you want to convert city and building models into 3D Tiles. `id:gaia3d-mago-3d-tiler`
- **maputnik** (app): you want a visual editor to design custom map styles. `id:maplibre-maputnik`
- **martin** (utility): you want a fast tile server for PostGIS, MBTiles and PMTiles. `id:maplibre-martin`
- **Nominatim** (utility): you want to self-host OpenStreetMap geocoding; follow the public usage policy if you use osm.org servers. `id:osm-search-nominatim`
- **Obj2Tiles** (utility): you want to turn an OBJ model of a place into 3D Tiles levels of detail. `id:opendronemap-obj2tiles`
- **Occlusia** (platform): Use to get office-standard 2D drawings from a 3D model without building the drawing engine. `id:occlusia`
- **OpenConstructionDesign** (app): experimenting with agent-driven BIM editing through MCP with preview-then-apply semantics; young project, so prototype before production reliance. `id:openconstructiondesign`
- **openfreemap** (platform): you want free open-source map tiles and styles for sites and apps. `id:hyperknot-openfreemap`
- **OpenGeoWorld** (app): you need a quick interactive 3D model of a real-world place for visualization, demos or geographic storytelling. `id:opengeoworld`
- **openmaptiles** (utility): you want the standard OSM vector tile schema and build pipeline. `id:openmaptiles-openmaptiles`
- **OpenRouter** (platform): you want one key and API for many models. `id:openrouter`
- **openrouteservice** (utility): you want an open routing and isochrone API you can self-host. `id:giscience-openrouteservice`
- **overture-tiles** (utility): you want to build PMTiles of Overture Maps data for a MapLibre base layer. `id:overturemaps-overture-tiles`
- **pg2b3dm** (utility): you want PostGIS footprints (such as parcels or buildings) extruded and served as 3D Tiles. `id:geodan-pg2b3dm`
- **pipewire** (utility): you want to understand and route low-latency audio devices on Linux. `id:pipewire-pipewire`
- **PMTiles** (utility): you want to host map tiles as one static file with no tile server. `id:protomaps-pmtiles`
- **PostSider** (app): an agent should draft posts and a person approves them. `id:lumizone-postsider`
- **Procedural Terrains** (utility): Use to shape landscapes by hand and export them; plugin licences are listed per package. `id:zyfou-proceduralterrains`
- **QGIS** (app): working with maps and geospatial data. `id:qgis-qgis`
- **Regrid Parcel API** (api): you need real property lines for a map, ideally by streaming parcel vector tiles for the viewed area rather than loading the whole country. `id:regrid-parcel-api`
- **Regrid Tileserver API docs** (api): you want real parcel lines to appear only as the user zooms into an area, without storing every parcel yourself. `id:regrid-tileserver-api-docs`
- **Rigmatik** (app): Use to turn a few key poses into a game animation, or to try its free attack clips. `id:rigmatik`
- **spreet** (utility): you need to build MapLibre sprite sheets from your own SVG icons. `id:flother-spreet`
- **Stalkr** (platform): you want brand or competitor mentions across social platforms pushed to your team or an AI agent through MCP or a webhook. `id:stalkr`
- **TerraForge3D** (app): you want a procedural terrain generator and texturing tool exporting heightmaps and meshes. `id:jaysmito101-terraforge3d`
- **terrastories** (app): you want a community geostorytelling app as a model for place-linked community stories. `id:terrastories-terrastories`
- **tilemaker** (utility): you want OpenStreetMap vector tiles built without a database stack. `id:systemed-tilemaker`
- **tileserver-gl** (utility): you want to self-host vector tiles and render raster tiles from MapLibre styles. `id:maptiler-tileserver-gl`
- **titiler** (utility): you want dynamic raster tile services from Cloud Optimized GeoTIFFs for satellite layers. `id:developmentseed-titiler`
- **tylertoo** (utility): you want to convert GeoParquet straight to PMTiles. `id:geoparquet-io-tylertoo`
- **Unreal Heightmap** (app): terrain should look like a real location. `id:manticorp-unrealheightmap`
- **valhalla** (utility): you want an open-source routing engine for travel times and isochrones between nodes. `id:valhalla-valhalla`
- **versatiles-rs** (utility): you want a toolkit to convert, serve and validate map tiles. `id:versatiles-org-versatiles-rs`
- **WhiteboxTools** (utility): Use for terrain analysis of a site's elevation data, slope, drainage and watershed questions before design decisions. `id:whitebox-tools`
- **YellowTDS** (app): you need to split traffic between offers or landing pages. `id:dvygolov-yellowtds`

### Models, research and datasets (10) - full detail: [3d-globe-with-real-map-and-community-nodes/models-research-and-datasets.md](3d-globe-with-real-map-and-community-nodes/models-research-and-datasets.md)

- **data** (dataset): you want free global open map data (buildings, places, roads, divisions) in cloud-native formats for a base layer. `id:overturemaps-data`
- **mapterhorn** (dataset): you want public global terrain tiles for 3D relief on web maps. `id:mapterhorn-mapterhorn`
- **Microsoft US Building Footprints** (dataset): Use to draw building shapes on a city map when local data lacks them. `id:microsoft-usbuildingfootprints`
- **National Wetlands Inventory** (dataset): Use for a first screen of wet areas on a site before paying for a field survey. `id:fws-national-wetlands-inventory`
- **openaddresses** (dataset): you want a global repository of open address, building and some parcel data; coverage and licences vary by source. `id:openaddresses-openaddresses`
- **openfreemap-styles** (dataset): you want the style JSON files for OpenFreeMap to copy and customise. `id:hyperknot-openfreemap-styles`
- **OpenStreetMap** (dataset): you need free, licence-clear map data or tiles for an app instead of a paid commercial maps API. `id:openstreetmap`
- **osm-liberty** (dataset): you want a free ready-made OSM basemap style to restyle for your app. `id:maputnik-osm-liberty`
- **USGS 3D Elevation Program (3DEP)** (dataset): you need free US terrain data for feasibility studies, grading estimates or site analysis instead of commissioning a survey for screening-grade work. `id:usgs-3dep`
- **Ventura County GIS Data Downloads** (dataset): Use as the official starting point for parcel and map layers in Ventura County. `id:ventura-county-gis-downloads`

### Learning, examples and other (21) - full detail: [3d-globe-with-real-map-and-community-nodes/learning-examples-and-other.md](3d-globe-with-real-map-and-community-nodes/learning-examples-and-other.md)

- **GSAP** (repository): you need a mature, framework-agnostic JavaScript animation library, including ScrollTrigger scroll animation. `id:greensock-gsap`
- **3d-tiles** (repository): you need the 3D Tiles specification for streaming geospatial 3D data. `id:cesiumgs-3d-tiles`
- **AEC Model Bridge** (repository): giving AI assistants read access to a live Revit model and approval-gated write operations instead of uncontrolled edits. `id:aec-model-bridge`
- **aeris** (example): you want a reference for a polished real-time 3D map experience in the browser. `id:kewonit-aeris`
- **explore-site** (example): you want a reference app showing Overture themes on a MapLibre map. `id:overturemaps-explore-site`
- **false-earth** (example): studying a WebGPU outdoor scene in R3F. `id:momentchan-false-earth`
- **geocoding-playground** (example): you want an example of in-browser geocoding on Overture data with DuckDB-WASM and no server. `id:walkthru-earth-geocoding-playground`
- **gods-eye-view** (example): you want an example of a cinematic spatial globe interface built in the browser. `id:bilawalsidhu-gods-eye-view`
- **land-acquisition-intel** (repository): you need Claude to screen and rank land parcels against infrastructure and zoning-style criteria without paying for a GIS data subscription. `id:land-acquisition-intel`
- **maplibre-style-spec** (repository): an agent must write or validate MapLibre style JSON, with the spec and validator. `id:maplibre-maplibre-style-spec`
- **maplibre-tile-spec** (repository): you want the next-generation MapLibre vector tile format specification (MLT). `id:maplibre-maplibre-tile-spec`
- **MapStage** (example): you want an example narrative map stage built on MapLibre for animated storytelling. `id:hopechen067-mapstage`
- **mini-macau** (example): you want an example 3D city transit visualisation with MapLibre and deck.gl. `id:asdfghj1237890-mini-macau`
- **OpenShorts** (repository): you need to batch-cut long videos or streams into vertical shorts on your own hardware, or let an agent drive clipping through MCP. `id:mutonby-openshorts`
- **Scenario for Blender** (repository): you want AI generation lanes inside Blender itself, including blockout-to-scene workflows drivable by agents through MCP. `id:scenario-for-blender`
- **Sculta (formerly Forma)** (repository): an agent needs to create or edit real 3D geometry through a tiny scriptable engine instead of driving the full Blender application. `id:sculta-forma`
- **Snyk Agent Scan** (security-tool): Use to review third-party skills; it sends component details to Snyk and can run server commands. `id:snyk-agent-scan`
- **storytelling** (example): telling a place-based story with a scrolling map. `id:mapbox-storytelling`
- **terra** (example): reading how blade grass follows a heightmap. `id:spacejack-terra`
- **threejs-procedural-planets** (example): building a planet seen from space. `id:dgreenheck-threejs-procedural-planets`
- **Unreal Engine Skills for Claude Code** (repository): driving Unreal Editor from Claude Code and you want Epic's maintained MCP tool surface instead of community bridges. `id:unreal-engine-skills-for-claude-code`

