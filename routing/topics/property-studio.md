# Topic: Property studio: showcase, stress test and site analysis

Interactive property tours, investment stress testing, missing-business mapping and the open data behind them.

- Entries: 34 across 7 categories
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

### Frameworks, libraries and SDKs (24)

- **access** (library, BSD-3-Clause) Measures of spatial accessibility to services. _Use when:_ Use to score how underserved an area is. <https://github.com/pysal/access> `id:pysal-access`
- **blueprint3d** (library, MIT) Draw and furnish interior spaces in 3D in the browser. _Use when:_ Use as a base for a room planner; older code. <https://github.com/furnishup/blueprint3d> `id:furnishup-blueprint3d`
- **Camelot** (library, MIT) Extracts tables from text based PDFs. _Use when:_ Use for area schedules and rent rolls in PDFs. <https://github.com/camelot-dev/camelot> `id:camelot-dev-camelot`
- **censusdis** (library, unknown) Python package to find, load and analyse US Census data. _Use when:_ Use for US population and household data by area. <https://github.com/censusdis/censusdis> `id:censusdis-censusdis`
- **contextily** (library, BSD-3-Clause) Background map tiles for geographic plots. _Use when:_ Use for background maps in reports and plots. <https://github.com/geopandas/contextily> `id:geopandas-contextily`
- **Hypar Elements** (library, MIT) Small C# library for building information models. _Use when:_ Use to generate building elements from code. <https://github.com/hypar-io/Elements> `id:hypar-io-elements`
- **Leaflet** (library, BSD-2-Clause) JavaScript library for interactive maps. _Use when:_ Use to put parcels, businesses and results on a web map. <https://github.com/Leaflet/Leaflet> `id:leaflet-leaflet`
- **Mesa** (framework, Apache-2.0) Python library for agent-based modeling and simulation. _Use when:_ Use to simulate how residents or customers move and spend. <https://github.com/mesa/mesa> `id:mesa-mesa`
- **numpy-financial** (library, BSD-3-Clause) Financial functions such as payment, net present value and internal rate of return. _Use when:_ Use for loan and return arithmetic in property models. <https://github.com/numpy/numpy-financial> `id:numpy-numpy-financial`
- **Pannellum** (library, MIT) Lightweight open-source 360 panorama viewer for the web. _Use when:_ Use for walk-around 360 rooms in a property tour. <https://github.com/mpetroff/pannellum> `id:mpetroff-pannellum`
- **pdfplumber** (library, MIT) Extracts text and tables from PDFs. _Use when:_ Use to read rent rolls, loan terms and listings out of PDFs. <https://github.com/jsvine/pdfplumber> `id:jsvine-pdfplumber`
- **Photo Sphere Viewer** (library, MIT) JavaScript library for 360 sphere panoramas with plugins such as markers and virtual tours. _Use when:_ a tour needs hotspots and linked 360 scenes. <https://github.com/mistic100/Photo-Sphere-Viewer> `id:mistic100-photo-sphere-viewer`
- **PyMuPDF** (library, AGPL-3.0) Reads text, vector lines and images from PDFs. _Use when:_ Use to pull dimensions and vector geometry out of plan PDFs; AGPL or commercial. <https://github.com/pymupdf/PyMuPDF> `id:pymupdf-pymupdf`
- **pypdf** (library, unknown) Split, merge and fill PDFs in pure Python. _Use when:_ Use to fill official PDF forms. <https://github.com/py-pdf/pypdf> `id:py-pdf-pypdf`
- **python-docx-template** (library, LGPL-2.1) Fill Word templates with data. _Use when:_ Use to fill application and report documents. <https://github.com/elapouya/python-docx-template> `id:elapouya-python-docx-template`
- **Rangekeeper** (library, MPL-2.0) Cash flow and scenario modelling for real estate development. _Use when:_ Use for phased development pro formas and uncertainty. <https://github.com/daniel-fink/rangekeeper> `id:daniel-fink-rangekeeper`
- **react-planner** (library, MIT) React component to draw a floor plan and view it in 3D. _Use when:_ Use for a browser plan editor. <https://github.com/cvdlab/react-planner> `id:cvdlab-react-planner`
- **SALib** (library, MIT) Python sensitivity analysis methods. _Use when:_ Use to find which assumption drives a property model's result. <https://github.com/SALib/SALib> `id:salib-salib`
- **Shapely** (library, BSD-3-Clause) Geometry operations on points, lines and polygons. _Use when:_ Use for setbacks, coverage and buildable envelopes. <https://github.com/shapely/shapely> `id:shapely-shapely`
- **sodapy** (library, MIT) Python client for Socrata open data portals. _Use when:_ Use to pull city permit and parcel data. <https://github.com/afeld/sodapy> `id:afeld-sodapy`
- **spopt** (library, BSD-3-Clause) Spatial optimization, including facility location models. _Use when:_ Use to choose the best sites among candidates. <https://github.com/pysal/spopt> `id:pysal-spopt`
- **UrbanSim** (framework, BSD-3-Clause) Statistical models of cities and regions. _Use when:_ Use for land use and household growth simulation. <https://github.com/UDST/urbansim> `id:udst-urbansim`
- **UrbanSim developer** (library, BSD-3-Clause) Parcel level pro forma and development models. _Use when:_ Use to test what is financially feasible on many parcels. <https://github.com/UDST/developer> `id:udst-developer`
- **WeasyPrint** (library, BSD-3-Clause) Turns HTML and CSS into PDF documents. _Use when:_ Use to print reports and letters. <https://github.com/Kozea/WeasyPrint> `id:kozea-weasyprint`

### Apps, platforms, APIs and websites (3)

- **floorplan-detection** (utility, MIT) Wall and room detection in floor plan images, returning geometry. _Use when:_ Use to read walls and rooms from a scanned or exported plan. <https://github.com/xmarva/floorplan-detection> `id:xmarva-floorplan-detection`
- **Overture Maps CLI** (utility, MIT) Command line tool to download Overture open map data including places and buildings. _Use when:_ Use for businesses and building footprints in an area. <https://github.com/OvertureMaps/overturemaps-py> `id:overturemaps-overturemaps-py`
- **Vibe3D** (platform) AI architectural-visualization platform: converts a 2D floor-plan image into a furnished editable 3D home model with walkthrough, chat edits, rendering and flythrough videos; floor-plan-to-3D is a paid-plan feature. _Use when:_ you need the no-code version of a floor-plan-to-3D-to-cinematic-video pipeline; the code alternative is the Claude+Blender+Seedance workflow documented in research-briefings. <https://vibe3d.ai/> `id:vibe3d`

### Models, research and datasets (5)

- **ai-zoning** (research, MIT) Code from research that reads zoning rules with language models. _Use when:_ Use as a method for extracting zoning terms at scale. <https://github.com/dmilo75/ai-zoning> `id:dmilo75-ai-zoning`
- **CubiCasa5k** (dataset, unknown) Floor plan image dataset with labelled rooms and walls. _Use when:_ Use to train or evaluate floor plan parsing; check its licence. <https://github.com/CubiCasa/CubiCasa5k> `id:cubicasa-cubicasa5k`
- **MLStructFP** (dataset, MIT) Multi-unit floor plan dataset for wall and room recognition. _Use when:_ Use to train or test floor plan recognition. <https://github.com/MLSTRUCT/MLStructFP> `id:mlstruct-mlstructfp`
- **National Zoning and Land Use Database** (dataset, MIT) Data and code on US municipal land use regulation. _Use when:_ Use for comparing US zoning strictness. <https://github.com/mtmleczko/nzlud> `id:mtmleczko-nzlud`
- **zoning-gpt** (research, unknown) Experimental extraction of zoning terms with GPT models. _Use when:_ Use as a reference for zoning extraction and its evaluation. <https://github.com/National-Zoning-Atlas/zoning-gpt> `id:national-zoning-atlas-zoning-gpt`

### Learning, examples and other (2)

- **land-acquisition-intel** (repository) Claude skill that scores land parcels for datacenters, warehouses, solar farms and industrial sites using free ArcGIS and OpenStreetMap data, outputting ranked CSVs with Google Maps links. _Use when:_ you need Claude to screen and rank land parcels against infrastructure and zoning-style criteria without paying for a GIS data subscription. <https://github.com/Gonzih/land-acquisition-intel> `id:land-acquisition-intel`
- **Scene Inlay** (digital-product) Unreal Engine archviz template for interactive real-estate sales applications: orbit exploration, walkability overlays, unit filtering and time-of-day lighting. _Use when:_ building a custom interactive property-sales application on Unreal Engine rather than starting from an empty project. <https://sceneinlay.com> `id:scene-inlay`

