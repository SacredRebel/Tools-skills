# Construction, modeling and rendering: tools by stage

Added 2026-12-24 (34 tools). READMEs were skimmed; nothing was installed or run.

## For the agent
1. Take the stage that matches the task, then pick the row whose "use when" fits. Keep the other rows as fallbacks.
2. Read the upstream README before using a tool. Install or run nothing without the owner's yes.
3. This PC has no graphics card: prefer text, browser and CPU tools; treat rendering, photogrammetry and machine learning as slow.
4. Structural, energy and code results are drafts. A licensed engineer or architect signs off.
5. Start light: ArchLang, OpenTakeoff, the construction skills.
6. Do not download "free" V-Ray, Enscape, Chaos Vantage or Autodesk repositories; they look like cracked-software bait.

See also `architecture-ai-pipeline.md` and `bimcraft-three-repos.md`.

## 1. Plan the house
| Tool (catalog id) | Use it when | How to start |
|---|---|---|
| [ArchLang](https://github.com/ChanMeng666/archlang) (`chanmeng666-archlang`) | when an agent should write and correct a floor plan as cheap, diffable text. | Online playground, or npx skills add ChanMeng666/archlang |
| [3D New Era](https://github.com/3dneweraai/3d-new-era-ai) (`3dneweraai-3d-new-era-ai`) | when you want to describe a room or house and get an editable 3D design. | Browser editor; desktop app wants a GPU |
| [house-planner](https://github.com/egmalt/house-planner) (`egmalt-house-planner`) | when a house must be planned on its real plot with utilities and costs. | Needs Node.js 22 and PHP 8.1+ |
| [Arcada](https://github.com/mehanix/arcada) (`mehanix-arcada`) | when you need a simple 2D planner or code to build one from. | Clone and run the web app |
| [NeonPlan 3D](https://github.com/Mastershort/neonplan3d) (`mastershort-neonplan3d`) | when a finished house plan should double as its smart home dashboard. | Install inside Home Assistant |
| [floorplan-to-3d](https://github.com/Yytsi/floorplan-to-3d) (`yytsi-floorplan-to-3d`) | when an existing plan image should become rough 3D walls. | Python venv; hosted preview shows examples |

## 2. Let an agent model it
| Tool (catalog id) | Use it when | How to start |
|---|---|---|
| [MutinyBIM](https://github.com/permitzip/mutinybim) (`permitzip-mutinybim`) | when you want collaborative BIM in the browser with agent help. | Try it in the browser, no account |
| [SketchCraft](https://github.com/jasonsutter87/sketchcraft) (`jasonsutter87-sketchcraft`) | when you want SketchUp-style modeling without SketchUp. | Desktop app for Mac, Windows, Linux |
| [SketchUp MCP](https://github.com/mhyrr/sketchup-mcp) (`mhyrr-sketchup-mcp`) | only if you have SketchUp and want an agent to drive it. | SketchUp extension plus MCP server |
| [brepjs](https://github.com/andymai/brepjs) (`andymai-brepjs`) | when parts or building elements must be exact solids generated from code. | npm install brepjs |
| [AutoCAD MCP](https://github.com/U-C4N/Autocad-MCP) (`u-c4n-autocad-mcp`) | when an agent must produce or edit real DXF or DWG drawings; headless mode needs no AutoCAD. | Add as an MCP server; use headless DXF |
| [Horizun Revit MCP](https://github.com/HorizunGroup/horizun-revit-mcp) (`horizungroup-horizun-revit-mcp`) | only if you have Revit on Windows. | Revit add-in plus MCP client |

## 3. Survey the site
| Tool (catalog id) | Use it when | How to start |
|---|---|---|
| [WebODM](https://github.com/WebODM/WebODM) (`webodm-webodm`) | when drone photos of a plot should become a map and terrain. | Docker install; heavy on CPU and disk |
| [CloudCompare](https://github.com/CloudCompare/CloudCompare) (`cloudcompare-cloudcompare`) | to clean, measure or compare scans before modeling. | Desktop installer |
| [Cloud2BIM](https://github.com/VaclavNezerka/Cloud2BIM) (`vaclavnezerka-cloud2bim`) | when a scan of an existing building should become a model draft. | pip install -r requirements.txt, then a YAML config |

## 4. Check structure, energy and light
| Tool (catalog id) | Use it when | How to start |
|---|---|---|
| [Pynite](https://github.com/JWock82/Pynite) (`jwock82-pynite`) | for early structural checks; a licensed engineer still signs off. | pip install PyniteFEA |
| [sectionproperties](https://github.com/robbievanleeuwen/section-properties) (`robbievanleeuwen-section-properties`) | when a custom beam or profile needs its section properties. | pip install sectionproperties |
| [EnergyPlus](https://github.com/NatLabRockies/EnergyPlus) (`natlabrockies-energyplus`) | to estimate heating, cooling and water use of a design. | Official installer |
| [idfkit-mcp](https://github.com/idfkit/idfkit-mcp) (`idfkit-idfkit-mcp`) | when an agent should run energy studies; simulation needs EnergyPlus installed. | Add as an MCP server |
| [Radiance](https://github.com/LBNL-ETA/Radiance) (`lbnl-eta-radiance`) | when daylight or glare must be calculated rather than guessed. | Official Radiance distribution |
| [City Energy Analyst](https://github.com/architecture-building-systems/CityEnergyAnalyst) (`architecture-building-systems-cityenergyanalyst`) | when planning energy for a village or cluster of buildings. | Desktop installer |

## 5. Quantities, cost and paperwork
| Tool (catalog id) | Use it when | How to start |
|---|---|---|
| [OpenTakeoff](https://github.com/Kentucky-ai/opentakeoff) (`kentucky-ai-opentakeoff`) | when a plan set has to become quantities and a price. | Run it locally; open a PDF plan and set the scale |
| [DDC construction skills](https://github.com/datadrivenconstruction/DDC_Skills_for_AI_Agents_in_Construction) (`datadrivenconstruction-ddc-skills-for-ai-agents-in-construction`) | when an agent needs a ready procedure for a construction office task. | Copy only the skill folder you need |
| [claude-code-construction](https://github.com/dleerdefi/claude-code-construction) (`dleerdefi-claude-code-construction`) | when working through real drawing sets and specifications. | Claude Code plugin named construction |

## 6. Render it
| Tool (catalog id) | Use it when | How to start |
|---|---|---|
| [LuxCoreRender](https://github.com/LuxCoreRender/LuxCore) (`luxcorerender-luxcore`) | for realistic light in final stills; slow without a graphics card. | Use through its Blender add-on |
| [Mitsuba 3](https://github.com/mitsuba-renderer/mitsuba3) (`mitsuba-renderer-mitsuba3`) | for scripted or research rendering from Python. | pip install mitsuba |
| [three-gpu-pathtracer](https://github.com/gkjohnson/three-gpu-pathtracer) (`gkjohnson-three-gpu-pathtracer`) | for photo-like stills inside a web 3D scene. | npm install three-gpu-pathtracer |
| [Sverchok](https://github.com/nortikin/sverchok) (`nortikin-sverchok`) | when shapes such as domes, lattices or sacred geometry should be driven by rules. | Install as a Blender add-on |
| [BlenderProc](https://github.com/DLR-RM/BlenderProc) (`dlr-rm-blenderproc`) | when many scenes or views must be rendered by script. | pip install blenderproc |

## 7. View, analyse and find more
| Tool (catalog id) | Use it when | How to start |
|---|---|---|
| [iTwin.js](https://github.com/iTwin/itwinjs-core) (`itwin-itwinjs-core`) | when building a large digital twin product on the web. | npm packages |
| [xeokit BIM viewer](https://github.com/xeokit/xeokit-bim-viewer) (`xeokit-xeokit-bim-viewer`) | when people must view a model in the browser. | Serve the app and load converted models |
| [TopologicPy](https://github.com/wassimj/topologicpy) (`wassimj-topologicpy`) | to analyse how rooms and spaces connect. | pip install topologicpy (Python 3.12) |
| [COMPAS](https://github.com/compas-dev/compas) (`compas-dev-compas`) | for custom geometry and fabrication research, such as domes and shells. | pip install compas |
| [awesome-ai-archviz](https://github.com/QuantGeekDev/awesome-ai-archviz) (`quantgeekdev-awesome-ai-archviz`) | to look for more architectural visualization tools. | Read the list |

## Log
- 2026-12-24: added 34 catalog entries, topic `construction-modeling-and-rendering` and this page. Nothing existing was removed or reworded.
