# Topic: Property studio: showcase, stress test and site analysis

Interactive property tours, investment stress testing, missing-business mapping and the open data behind them.

- Entries: 14 across 6 categories
- Categories to also check: [`3D & Immersive`](../categories/3d-and-immersive.md), [`Data & Analytics`](../categories/data-and-analytics.md), [`Finance & Trading`](../categories/finance-and-trading.md), [`RAG, Memory & Documents`](../categories/rag-memory-and-documents.md)
- Router: [ROUTER.md](../ROUTER.md)

## Start here (editor's picks for this topic)

- **Pannellum** (library, MIT) Lightweight open-source 360 panorama viewer for the web. _Use when:_ Use for walk-around 360 rooms in a property tour. <https://github.com/mpetroff/pannellum> `id:mpetroff-pannellum`
- **SALib** (library, MIT) Python sensitivity analysis methods. _Use when:_ Use to find which assumption drives a property model's result. <https://github.com/SALib/SALib> `id:salib-salib`
- **Leaflet** (library, BSD-2-Clause) JavaScript library for interactive maps. _Use when:_ Use to put parcels, businesses and results on a web map. <https://github.com/Leaflet/Leaflet> `id:leaflet-leaflet`

Step-by-step guide: [`workflows/property-studio.md`](../../workflows/property-studio.md)

**Cautions:** Simulations are not forecasts or advice. Verify vacancy, zoning and data licences. No targeting by protected traits.

## How to use this file (do not skip)

1. Write down the task as 2-6 needs (for example: caption, animate, render, add sound).
2. Read EVERY group heading below and the full list under each group that could touch a need. Do not stop at the first match; popular tools are not always the best fit.
3. Shortlist 1-3 candidates per need. Prefer entries marked featured in the shortlist, then compare licence, kind, maintenance and fit.
4. Answer with a TOOL PLAN table: need | chosen tool (url) | why it fits | how to use it in this workflow | fallback.
5. Add a line `Considered and rejected:` naming relevant tools you did not pick and why. This proves you read the list.
6. If a need is not covered here, say so and check the related files linked at the top before searching elsewhere.
7. Links are not installed tools. Check licence, security and cost upstream and ask the user before installing, paying or running third-party code.

## Everything tagged for this topic

### Frameworks, libraries and SDKs (10)

- **access** (library, BSD-3-Clause) Measures of spatial accessibility to services. _Use when:_ Use to score how underserved an area is. <https://github.com/pysal/access> `id:pysal-access`
- **censusdis** (library, unknown) Python package to find, load and analyse US Census data. _Use when:_ Use for US population and household data by area. <https://github.com/censusdis/censusdis> `id:censusdis-censusdis`
- **Leaflet** (library, BSD-2-Clause) JavaScript library for interactive maps. _Use when:_ Use to put parcels, businesses and results on a web map. <https://github.com/Leaflet/Leaflet> `id:leaflet-leaflet`
- **Mesa** (framework, Apache-2.0) Python library for agent-based modeling and simulation. _Use when:_ Use to simulate how residents or customers move and spend. <https://github.com/mesa/mesa> `id:mesa-mesa`
- **numpy-financial** (library, BSD-3-Clause) Financial functions such as payment, net present value and internal rate of return. _Use when:_ Use for loan and return arithmetic in property models. <https://github.com/numpy/numpy-financial> `id:numpy-numpy-financial`
- **Pannellum** (library, MIT) Lightweight open-source 360 panorama viewer for the web. _Use when:_ Use for walk-around 360 rooms in a property tour. <https://github.com/mpetroff/pannellum> `id:mpetroff-pannellum`
- **pdfplumber** (library, MIT) Extracts text and tables from PDFs. _Use when:_ Use to read rent rolls, loan terms and listings out of PDFs. <https://github.com/jsvine/pdfplumber> `id:jsvine-pdfplumber`
- **Photo Sphere Viewer** (library, MIT) JavaScript library for 360 sphere panoramas with plugins such as markers and virtual tours. _Use when:_ a tour needs hotspots and linked 360 scenes. <https://github.com/mistic100/Photo-Sphere-Viewer> `id:mistic100-photo-sphere-viewer`
- **SALib** (library, MIT) Python sensitivity analysis methods. _Use when:_ Use to find which assumption drives a property model's result. <https://github.com/SALib/SALib> `id:salib-salib`
- **spopt** (library, BSD-3-Clause) Spatial optimization, including facility location models. _Use when:_ Use to choose the best sites among candidates. <https://github.com/pysal/spopt> `id:pysal-spopt`

### Apps, platforms, APIs and websites (2)

- **Overture Maps CLI** (utility, MIT) Command line tool to download Overture open map data including places and buildings. _Use when:_ Use for businesses and building footprints in an area. <https://github.com/OvertureMaps/overturemaps-py> `id:overturemaps-overturemaps-py`
- **Vibe3D** (platform) AI architectural-visualization platform: converts a 2D floor-plan image into a furnished editable 3D home model with walkthrough, chat edits, rendering and flythrough videos; floor-plan-to-3D is a paid-plan feature. _Use when:_ you need the no-code version of a floor-plan-to-3D-to-cinematic-video pipeline; the code alternative is the Claude+Blender+Seedance workflow documented in research-briefings. <https://vibe3d.ai/> `id:vibe3d`

### Learning, examples and other (2)

- **land-acquisition-intel** (repository) Claude skill that scores land parcels for datacenters, warehouses, solar farms and industrial sites using free ArcGIS and OpenStreetMap data, outputting ranked CSVs with Google Maps links. _Use when:_ you need Claude to screen and rank land parcels against infrastructure and zoning-style criteria without paying for a GIS data subscription. <https://github.com/Gonzih/land-acquisition-intel> `id:land-acquisition-intel`
- **Scene Inlay** (digital-product) Unreal Engine archviz template for interactive real-estate sales applications: orbit exploration, walkability overlays, unit filtering and time-of-day lighting. _Use when:_ building a custom interactive property-sales application on Unreal Engine rather than starting from an empty project. <https://sceneinlay.com> `id:scene-inlay`

