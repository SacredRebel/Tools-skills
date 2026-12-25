# toolbox: tools per job

Several options per job on purpose: pick by the property, do not drop the others. Ids are catalog ids. Check each licence before shipping a product.

| Job | Start with | Also |
|---|---|---|
| Read text and tables from plan PDFs | PyMuPDF, docling-project-docling | pdfplumber, camelot-dev-camelot, PaddleOCR |
| Find walls and rooms in plan images | xmarva-floorplan-detection | CubiCasa5k data, MLSTRUCT-MLStructFP, grebtsew FloorplanToBlender3d |
| Draw or edit a plan in the browser | the owner's Pascal editor | cvdlab-react-planner, furnishup-blueprint3d |
| Building model | IfcOpenShell, ThatOpen engine_web-ifc | hypar-io-elements, speckle, Blender |
| Zoning rules | the authority's own code | dmilo75-ai-zoning, National-Zoning-Atlas-zoning-gpt, mtmleczko-nzlud (US data) |
| Pro forma and cash flow | `skills/05_feasibility` | daniel-fink-rangekeeper, UDST-developer, UDST-urbansim |
| Sensitivity | `skills/02_stress-test` | SALib |
| Area and business data | osmnx, Overture Maps | censusdis, afeld-sodapy (city open data) |
| Geometry on parcels | shapely, geopandas | contextily for background maps |
| 3D city maps | maplibre-gl-js | deck.gl, CesiumJS, kepler.gl |
| Tours | `skills/01_showcase-tour` | Pannellum, Photo Sphere Viewer, Gaussian splats |
| Fill documents | python-docx-template | pypdf, WeasyPrint |
