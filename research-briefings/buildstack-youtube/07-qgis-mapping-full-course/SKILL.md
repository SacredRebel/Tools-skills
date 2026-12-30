---
name: qgis-everyday-spatial-analysis
description: Produce publication maps, normalized choropleths, georeferenced scans, digitized vector layers and end-to-end geoprocessing answers in QGIS — the five core workflows extracted from Spatial Thoughts' Introduction to QGIS full course, with exact menu paths, expressions and failure modes.
version: 1.0.0
source_video: https://www.youtube.com/watch?v=pGm7w-LywO0
source_course_page: https://courses.spatialthoughts.com/introduction-to-qgis.html
software_version_tag: QGIS LTR 3.34 (course page tracks 3.x/4.x compatibility)
keywords: [qgis, gis, choropleth, georeferencing, digitizing, geoprocessing, zonal-statistics, isochrones, quickosm, geopackage]
---

# QGIS Everyday Spatial Analysis

Standalone operating procedure for the five workflows that constitute daily professional GIS work, extracted forensically from Spatial Thoughts' 4.5-hour full course. Follow it mechanically; the "Mistakes to avoid" section is the compressed experience of the instructor (Ujaval Gandhi, ex-Google) and the failure modes beginners actually hit.

## Prerequisites

- QGIS installed (LTR recommended; written for 3.34, valid across 3.x; QGIS 4.x moves some dialogs — treat clicks as version-tagged).
- Plugins installed via Plugins → Manage and Install Plugins: **QuickMapServices**, **QuickOSM**; optional **ORS Tools** (requires free API key from openrouteservice.org — sign up, paste key in plugin settings).
- Toolbars enabled via View → Toolbars: Attributes, Data Source Manager, Digitizing, Label, Map Navigation, Project, Selection, Snapping.
- Data organized as GeoPackage (`.gpkg`) working files. Shapefiles are interchange-only.
- Conceptual GIS basics (vector vs. raster, CRS) — if missing, watch "A Practical Introduction to GIS" first.

## Procedure

### Workflow A — Publication map with proportional symbols (the earthquake-infographic pattern)

1. Import vector layers: Data Source Manager (Ctrl+L) → Vector → Add. Import delimited text with coordinates: Delimited Text tab → Custom delimiters → set the actual delimiter (check what the file really is — e.g. Tab) → verify X/Y geometry fields.
2. Subset the data: Select Features by Value (F3) — chain field/value/operator criteria without expressions — or sort the attribute table (double-click column header twice for descending) and Shift-select the top-N rows.
3. Materialize the subset: right-click layer → Export → Save Selected Features As → **GeoPackage**.
4. Set project display CRS: Project → Properties → CRS → for global maps use **EPSG:8857 Equal Earth Greenwich**. Remember: this changes display only, never data.
5. Proportional symbols: Layer Styling → Simple marker → Data-defined override next to Size → **Assistant**. Source = the magnitude field; set input value range and output size range deliberately. Scaling method: *Flannery* (default, perceptually compensated) vs. *surface* (geometrically exact area scaling) — know which you are using and why.
6. Size legend: Layer Styling → Advanced → Data-defined Size Legend → collapsed → manual size classes at round values.
7. Labels: Single labels → build with expression, e.g. `"Location Name" || ';' || 'Deaths:' || "Total Deaths"`. Formatting tab → Wrap on character `;`, wrap lines ~20 chars. Text/Background/Buffer for the boxed look; Callouts tab → Draw callouts.
8. Manual placement: Label toolbar → Move a Label tool → accept the unique key (default `fid`) → drag labels. If labels vanish, toggle "Show unplaced labels".
9. Print layout: Project → New Print Layout → Add Map → set scale explicitly → title, legend, scale bar, north arrow, logos. **Legend**: uncheck Auto-update, delete context layers, rename entries to human language, hide internal headings. Add data-credit text — attribution is a license obligation.
10. Export: PNG for screen, PDF for print (**uncheck "simplify geometries"**), GeoPDF for a file that re-imports into QGIS as layered georeferenced data. Optional: export SVG for finishing in Inkscape/Illustrator — the standard professional cartography pipeline.

**Expected output:** an A4/letter infographic where every legend entry is human-readable, labels never collide with data, and the file carries data credits.

### Workflow B — Table join + normalized choropleth (the NYC-density pattern)

1. Verify cardinality first: both layers need a common key and matching feature counts (right-click → Show feature count). If a table stacks multiple vintages, filter it first (e.g. `"Year" = 2010`).
2. Join: Processing → Toolbox → Vector general → **Join attributes by field value** — input/table-field pairs for both layers; copy only the fields you need; Save to File as `.gpkg`. (Materialized algorithm output, not the virtual Layer-Properties join, when the result must be portable.)
3. Normalize: Processing → Vector table → **Field calculator** (NOT the attribute-table toolbar abacus). Write the density expression with explicit unit conversion, e.g. `5280 * 5280 * ("Population" / "Shape_area")` for sqft→sqmi; wrap in `round()` for readable output.
4. Style: Graduated renderer → colorblind-safe sequential ramp (YlOrBr) → classify → hand-edit class labels into sentences (`> 100000`).
5. Extract subsets as needed: Processing → Extract by attribute.

**Expected output:** a choropleth where color encodes a ratio, never a raw count.

### Workflow C — Georeference a scanned map (the 1924-Bangalore pattern)

1. Load a reference: Web → QuickMapServices → OSM → OSM Standard (canvas becomes EPSG:3857 geography).
2. Layer → Georeferencer → open the scan.
3. Collect GCPs spread across all corners + center. Two techniques: (A) click scan feature → From Map Canvas → click same modern feature (junctions, lake corners that survive); (B) type printed graticule/grid coordinates for sheets where features no longer exist.
4. Choose transformation to match distortion: Linear can't rotate — almost never right; Polynomial 1 (≥3 GCPs) for shift/rotate/scale; Polynomial 2 (≥6 GCPs) for scan skew/paper warp — the usual scan choice.
5. Transformation Settings: Polynomial 2, Nearest Neighbour resampling, target SRS EPSG:3857 (or your project CRS), high-compression profile, **un-check Set target resolution**, keep Save GCP points + Load in QGIS when done.
6. Verify: toggle the warped scan over the basemap; check features that must align; read per-point residuals in the GCP table — one outlier residual usually means one mis-identified point, not a wrong transformation.

**Expected output:** a warped GeoTIFF that sits correctly on modern geography, plus the reusable `.points` GCP file.

### Workflow D — Digitize new vector data with quality enforced (the lost-lakes pattern)

1. Create the layer: Layer → Create Layer → New GeoPackage Layer → geometry type **MultiPolygon** when real-world features fragment (roads splitting waterbodies) — Multi is mandatory, not cosmetic.
2. Configure the attribute form BEFORE digitizing: Layer Properties → Attribute Form → Value Map widgets for controlled vocabularies (e.g. 1/Healthy, 2/Partially Lost, 3/Lost) → not-null constraints → id field non-editable.
3. Enable snapping (magnet icon). Non-negotiable.
4. Digitize: Toggle editing → Add Polygon Feature → left-click vertices, **Backspace deletes last vertex**, right-click finishes → form pops → Save Layer Edits frequently.
5. Fix and extend: Vertex tool reshapes; Advanced Digitizing toolbar → **Add Part** for multi-part features; **Add Ring** for holes.
6. Style with categorized renderer on the controlled field — clean classes by construction.

**Expected output:** a topologically clean layer whose attribute table contains zero typo variants.

### Workflow E — End-to-end geoprocessing answer (the metro-accessibility pattern)

1. Load study-area boundary (GeoJSON loads directly).
2. Query OSM: Vector → QuickOSM → Quick query — Key/Value from the OSM wiki tagging system (e.g. `railway`=`station`), geographic filter In the place name; Advanced → restrict geometry types (Node+Points). Small/medium areas only — see failure modes.
3. Filter to the exact network, e.g. `"operator" = 'Bangalore Metro Rail Corporation Limited'`.
4. **Reproject every layer to the local metric CRS before any distance work**: Processing → Reproject layer → UTM zone for the longitude (e.g. EPSG:32643 for Bangalore, EPSG:32611 for Los Angeles; look zones up on a "what UTM zone am I in" map).
5. Buffer: Processing → Buffer → distance in real units (e.g. 1 kilometer) → **check Dissolve result** so overlaps merge (un-dissolved overlaps double-count population later).
6. Pick a population grid: WorldPop (100 m, constrained variant preferred — zeros where nobody lives), GHSL (250 m), LandScan Global (1 km, free, yearly), NASA GPW (1 km). Evaluate per region; there is no universal best.
7. Zonal statistics: Processing → Zonal statistics → input the dissolved buffer; raster the population grid; prefix with trailing underscore (e.g. `population_`); only the statistics you need (Sum); save output as `.gpkg`.
8. Aggregate: repeat zonal statistics on the whole-city boundary → divide catchment by citywide → percentage-with-access answer.
9. Upgrade the geometry: circular buffers assume crow-flies access. For defensible analysis compute **isochrones** over the street network (ORS Tools → Isochrones from layer; walking mode respects pedestrian exclusions) and rerun the same zonal statistics on the isochrones.

**Expected output:** a numeric answer (e.g. "x% of the city lives within 1 km of transit") with every intermediate layer materialized, count-verified and reprojection-correct.

## Failure modes

- **Buffer/distances in EPSG:4326** — degrees are not meters; results silently garbage. Reproject first, always.
- **Toolbar field calculator edits in place** — destroys source data and cannot chain; the Processing algorithm is the correct tool.
- **Unsaved edits lost** — digitizing lives in memory until Save Layer Edits; crash = rework.
- **QuickOSM/Overpass timeouts on big queries** — ad-hoc Overpass is for small/medium themed pulls; for region/country scale use GeoFabrik daily extracts or Interline city extracts and filter locally.
- **GeoPackage fid fragility** — fids can shift on merges/edits; never hand-edit them, never use them as durable external keys.
- **OSM data drift** — reproducing an OSM-based analysis later yields different counts (new stations, retagging); archive the query result as a file when the answer matters.
- **Shapefile sidecar corruption** — moving/renaming one of the file set breaks the layer; field names truncate to 10 chars. Use GeoPackage.
- **Simplified PDF exports** — default PDF export simplifies geometry; uncheck it for print-quality coastlines/boundaries.
- **Unplaced labels** — manually moved labels can disappear on collision; check Show-unplaced before assuming data loss.

## Mistakes to avoid

1. Choroplething raw counts — normalize or pick another symbolization.
2. Accepting the auto-generated legend — edit it into human language.
3. Digitizing before configuring the attribute form — quality enforced at entry is free, cleanup is not.
4. Snapping off while digitizing adjacent polygons — invisible slivers corrupt every later area/overlay computation.
5. High-order polynomial georeferencing on too few GCPs, or GCPs clustered in one corner — spread control, read residuals.
6. Treating circular buffers as access analysis — they are the first approximation at best.
7. Using project-CRS change as a substitute for layer reprojection — they are different operations with different consequences.
8. Dropping data credits — Natural Earth, OSM, WorldPop and most survey data carry license attribution obligations; credits go on every exported map.

## Verification checklist

After any workflow: feature counts match expectations at every step (Show feature count); layer CRS list is homogeneous and metric before measurement; exported files reopen cleanly; the printed legend contains no file names or internal field names; data credits present; a colleague could reproduce the output from the saved `.qgz` project and the GeoPackage files alone.
