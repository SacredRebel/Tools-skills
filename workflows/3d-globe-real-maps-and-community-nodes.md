# A zoomable 3D globe with real maps, parcel lines and community nodes

For the owner and agents building a spatial app: a globe you can zoom from space down to a street, with communities as nodes linked by lines, real property lines, a few custom 3D objects, and a game or world-editor feel. Start from `routing/topics/3d-globe-with-real-map-and-community-nodes.md`. Every tool named here is in `catalog/tools.json` (categories "3D & Immersive" and "Data & Analytics"). Vendor facts come from their docs, checked in December 2026; nothing here was run end to end, so build the thin slice at the end first.

## The key idea: stream, do not build
You do not scrape the world or model it as 3D assets. Real map apps never hold the globe: they **stream small tiles for only the area and zoom level on screen**, and load more detail as you zoom. That is how the globe stays fast and realistic.

| Zoom | What loads | Source |
|---|---|---|
| Space to country | Globe sphere, satellite or styled imagery, glow, community clusters (H3 hexes or points), arcs between nodes | Imagery tiles, your GeoJSON aggregated with `h3-js` |
| Region to city | Vector basemap, terrain relief, individual community nodes, link lines | OpenFreeMap, Protomaps PMTiles, terrain tiles (`mapterhorn`) |
| Neighbourhood | Extruded building footprints, labels, your custom 3D objects (glTF) | Overture buildings, Microsoft footprints, or Google Photorealistic 3D Tiles |
| Street and parcel | Property lines as vector tiles, parcel highlight and popups | Regrid tiles and API, or county open data you tile with `tippecanoe` |

## Pick one core stack
1. **MapLibre GL (globe projection) + deck.gl + three.js layer.** Open, free, no token. Best for a custom "gamified" look (style it in `maputnik`), PMTiles hosting, and large data layers. Recommended default.
2. **CesiumJS (+ Cesium ion).** Best if you want a true 3D globe engine with terrain, 3D Tiles, time dynamics and Google Photorealistic 3D Tiles out of the box. Heavier; ion has its own plan limits.
3. **globe.gl / three-globe (+ 3d-force-graph).** The fastest way to a beautiful stylised globe with arcs, points and 3D objects in plain three.js. It does not stream real map detail, so hand off to MapLibre or Cesium when the user zooms in past the overview.
A good hybrid: stylised `three-globe` for the home view, fly-to into MapLibre or Cesium for real detail.

## Layers and the tool for each
- **Globe and camera:** `cesium`, `maplibre-gl-js`, `globe.gl`, `three-globe`, `cobe` (tiny), `tellux`, `WebWorldWind`. Smooth fly-to with GSAP, smooth inputs with Lenis.
- **Nodes and links:** `3d-force-graph` and `three-forcegraph` for graph layouts, `sigma.js` for thousands of nodes in 2D, `deck.gl` ArcLayer for geographic links, `h3-js` to aggregate by zoom, `react-force-graph` for React.
- **Real tiles pipeline:** `tippecanoe` (GeoJSON to vector tiles), `PMTiles` and `go-pmtiles` (one static file, no tile server), `martin` (tile server for PostGIS), `tilemaker` and `protomaps/basemaps` (own basemap), `geojson-vt` (client-side), `mapshaper` (simplify boundaries), `openmaptiles` (schema), `maplibre-style-spec` (valid style JSON).
- **3D Tiles:** `3DTilesRendererJS` (three.js), `cesium-unreal`, generators `mago-3d-tiler`, `pg2b3dm` (PostGIS footprints to 3D), `Obj2Tiles`, `gotiler`, plus `3d-tiles-validator` and `3d-tiles-samples`.
- **Custom 3D objects:** glTF with `gltf-transform`, `meshoptimizer` and `gltf-pipeline` to shrink them; render many with instancing; world-building tools are in `workflows/world-building-3d-assets-and-characters.md`.
- **Data:** `Overture Maps` (free buildings, places, roads, divisions), `OpenAddresses`, `Microsoft building footprints`, `Nominatim` or `photon` (geocoding), `valhalla` and `openrouteservice` (routing and isochrones), `geopandas`, `duckdb-spatial`, `osmnx`, `turf`, `QGIS` and `leafmap` for prep.
- **Parcels (real property lines):** there is **no free nationwide parcel dataset**. Options: `Regrid` (nationwide US, Canada and parts of Europe; REST API, vector tiles at zoom 10 to 21, MCP server; paid and licence-limited), or download county and state open parcel data and tile it yourself with `tippecanoe`. Only request parcels for the viewport at high zoom.
- **Photorealism without modelling:** Google Photorealistic 3D Tiles streamed into CesiumJS (needs billing, attribution and Google's terms). Cheaper: extruded Overture buildings plus satellite imagery.
- **Polish and feel:** `pmndrs/postprocessing` (bloom, vignette), `tsparticles`, three.js shaders (see `workflows/sacred-geometry-and-spatial-motion-toolkit.md`), a custom map style from `maputnik`, and the motion and polish guides.

## MapLibre stack: more tools
- **Framework bindings:** `react-map-gl` (React plus deck.gl), `svelte-maplibre` and `svelte-maplibre-gl`, `vue-maplibre-gl`, `v-mapbox`, `ngx-maplibre-gl` (Angular), `solid-map-gl`, `react-map-components-maplibre`.
- **3D on the map:** `react-three-map` (react-three-fiber objects on MapLibre), `maplibre-three-plugin` (three.js bridge), `maplibre-gl-lidar`.
- **Drawing and editing:** `terra-draw` and `maplibre-gl-terradraw`, `mapbox-gl-draw`.
- **Data in the map:** `maplibre-contour` (contours from elevation tiles), `maplibre-cog-protocol` (GeoTIFF and satellite), `titiler`, `maplibre-gl-directions`, `maplibre-gl-export`.
- **Styles and assets:** `osm-liberty`, `openfreemap-styles`, `maputnik`, `font-maker` (custom label fonts), `spreet` (SVG sprites), `maplibre-style-spec`, `maptiler-sdk-js`, `tileserver-gl`.
- **Tiles and formats:** `maplibre-tile-spec` (next-generation tile format), `overture-tiles`, `tylertoo` (GeoParquet to PMTiles), `pmtiles-rs`, `versatiles-rs`.
- **Native and mobile:** `maplibre-native`, `maplibre-react-native`, `maplibre-compose`, `flutter-maplibre-gl`; Python: `py-maplibregl`, `anymap-ts`.
- **Agents and references:** `maplibre-agent-skills` (teaches an AI assistant correct MapLibre GL JS), `awesome-maplibre`, plus examples `aeris`, `mini-macau`, `Terrastories`, `MapStage`, `geocoding-playground`, `overture explore-site`.

## MCP servers and skills for the agent
- `Cesium ion MCP server` (hosted, OAuth): find and upload 3D Tiles and terrain assets, check tiling status, wire them into a viewer.
- `Mapbox MCP Server`: geocoding, POI search, directions, isochrones and offline Turf tools (needs a Mapbox token).
- `Regrid MCP server`: query parcels, coverage and field definitions; a no-account mode answers coverage questions.
- `open-streetmap-mcp`, `gis-mcp`, `google-maps-grounding-lite-mcp`, `baidu-maps/mcp` (China), `Aleph` (satellite and terrain to an LLM).
- Skills: `cloudai-x/threejs-skills`, GSAP skills, `Impertio` three.js package. For checking the result visually use the Chrome DevTools or Playwright MCP entries already in the catalog.

## Performance rules (smooth zoom)
- Never load all data: tile it (`tippecanoe`, PMTiles) and let the renderer fetch by viewport and zoom.
- Aggregate nodes at low zoom (H3 or clustering) and show individuals only when zoomed in.
- Instance repeated 3D objects; budget draw calls, textures and polygons; compress glTF with Meshopt or Draco and textures with KTX2.
- Cap pixel ratio at 1.5 to 2; use request-on-demand rendering when idle; pause animation when the tab is hidden.
- Cache tiles (service worker or CDN) and host static PMTiles on cheap storage.
- Test on a mid-range phone and honour `prefers-reduced-motion`.

## Cautions
- Parcel and ownership data is regulated and licensed; do not redistribute raw data, and read each provider's terms. Property ownership data is personal information in some places; show only what you may.
- Check attribution requirements (OpenStreetMap, Overture, Google, Mapbox) and show them on screen.
- Do not call the Nominatim public servers in bulk; self-host or use a provider.
- Keep tokens (Cesium ion, Mapbox, Google, Regrid) on a server or restricted by referrer; never commit them.
- Mapbox GL JS v2 and later is not open source and needs a Mapbox token; MapLibre is the open fork.
- Costs: Google 3D Tiles and Regrid are paid; set quotas and alerts.
- Tools in this catalog are links, not installs; check licence and security upstream.

## Thin slice to build first
1. MapLibre globe with an OpenFreeMap or PMTiles basemap. 2. 50 sample community nodes as GeoJSON, clustered with H3. 3. Arcs between linked communities with deck.gl. 4. One custom glTF object on a node. 5. Zoom into one city and tile one county of parcels with tippecanoe. 6. Check frame rate on a phone, then decide whether you need Cesium or Google 3D Tiles.

## Agent hand-off prompt
```
Read https://tools-skills.vercel.app/ROUTER.md, then routing/topics/3d-globe-with-real-map-and-community-nodes.md, workflows/3d-globe-real-maps-and-community-nodes.md, workflows/world-building-3d-assets-and-characters.md and workflows/sacred-geometry-and-spatial-motion-toolkit.md in https://github.com/SacredRebel/Tools-skills. I am building a 3D globe app: communities are nodes linked by lines, I zoom from the whole globe to real maps with real property (parcel) lines, plus custom 3D objects, with a gamified, world-editor feel. Do NOT pre-build or scrape world assets; stream tiles by zoom level. Give me a TOOL PLAN: the core stack (MapLibre + deck.gl, CesiumJS, or hybrid with three-globe) with reasons, the zoom-level data plan, parcel data source with coverage and cost, the tile pipeline (tippecanoe, PMTiles), node and link layers (H3 aggregation, arcs, force graph), custom 3D objects (glTF, instancing), MCP servers to connect (Cesium ion, Mapbox, Regrid, OpenStreetMap), performance budgets and a "Considered and rejected" line. Then build the thin slice from the workflow page (globe, 50 nodes, arcs, one glTF object, one county of parcels) and show me a screenshot and frame rate before adding more. Keep tokens out of the repo, show data attributions, and ask before enabling paid APIs.
```
