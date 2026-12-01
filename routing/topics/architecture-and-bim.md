# Topic: Architecture, BIM and construction

IFC and BIM libraries, Revit automation and MCP, design pipelines and construction tools.

- Entries: 20 across 3 categories
- Categories to also check: [`Architecture & Construction`](../categories/architecture-and-construction.md), [`CAD & Parametric Design`](../categories/cad-and-parametric-design.md)
- Router: [ROUTER.md](../ROUTER.md)

## Start here (editor's picks for this topic)

- **IfcOpenShell** (library, LGPL-3.0) Open-source IFC library and geometry engine for reading, writing and analyzing BIM models in Python and C++. _Use when:_ reading, writing or checking BIM models in code. <https://github.com/IfcOpenShell/IfcOpenShell> `id:ifcopenshell-ifcopenshell`
- **Revit MCP (Original)** (agent-tool, MIT) Original AI-powered Autodesk Revit modeling MCP integration. The upstream repository is archived. _Use when:_ Connecting an AI assistant to Revit modeling workflows; inspect archived upstream before considering it for a new integration. <https://github.com/mcp-servers-for-revit/revit-mcp> `id:revit-mcp-original`
- **engine_web-ifc** (library, MPL-2.0) Reading and writing IFC files with Javascript, at native speeds. _Use when:_ reading and writing IFC files in the browser at native speed. <https://github.com/ThatOpen/engine_web-ifc> `id:thatopen-engine-web-ifc`
- **pyRevit** (framework, GPL-3.0) Rapid Application Development (RAD) Environment for Autodesk Revit® _Use when:_ automating Autodesk Revit with Python. <https://github.com/pyrevitlabs/pyRevit> `id:pyrevitlabs-pyrevit`

## How to use this file (do not skip)

1. Write down the task as 2-6 needs (for example: caption, animate, render, add sound).
2. Read EVERY group heading below and the full list under each group that could touch a need. Do not stop at the first match; popular tools are not always the best fit.
3. Shortlist 1-3 candidates per need. Prefer entries marked featured in the shortlist, then compare licence, kind, maintenance and fit.
4. Answer with a TOOL PLAN table: need | chosen tool (url) | why it fits | how to use it in this workflow | fallback.
5. Add a line `Considered and rejected:` naming relevant tools you did not pick and why. This proves you read the list.
6. If a need is not covered here, say so and check the related files linked at the top before searching elsewhere.
7. Links are not installed tools. Check licence, security and cost upstream and ask the user before installing, paying or running third-party code.

## Everything tagged for this topic

### Agent skills and collections (1)

- **Architectural Concept Design Agent Skill** (agent-skill, MIT) Agent skill for Claude Code, Codex and other assistants that turns building briefs into checked concept designs with CAD drawings, furnished 3D views and area schedules. _Use when:_ Equipping an AI coding agent to transform an architectural brief into validated drawings, visualizations and area calculations. <https://github.com/Mhrnqaruni/ai-agent-skill-architectural-concept-design> `id:architectural-concept-design-agent-skill`

### MCP servers and agent tools (3)

- **Revit MCP (Original)** (agent-tool, MIT) Original AI-powered Autodesk Revit modeling MCP integration. The upstream repository is archived. _Use when:_ Connecting an AI assistant to Revit modeling workflows; inspect archived upstream before considering it for a new integration. <https://github.com/mcp-servers-for-revit/revit-mcp> `id:revit-mcp-original`
- **BIMwright RVT MCP** (agent-tool, Apache-2.0) BIMwright AI-native MCP server for Autodesk Revit, with documented support for Revit 2022–2027. _Use when:_ Evaluating a Revit MCP integration for AI-assisted BIM automation; confirm supported Revit version and setup. <https://github.com/bimwright/rvt-mcp> `id:bimwright-rvt-mcp`
- **MCP Servers for Revit (Sparx Fork)** (agent-tool, MIT) C# fork of the Revit MCP integration for connecting AI agents with Autodesk Revit workflows. _Use when:_ Exploring a C# MCP bridge for Revit automation and agent-driven BIM editing; compare with other Revit MCP implementations. <https://github.com/mcp-servers-for-revit/mcp-servers-for-revit> `id:mcp-servers-for-revit-sparx-fork`

### Frameworks, libraries and SDKs (8)

- **engine_web-ifc** (library, MPL-2.0) Reading and writing IFC files with Javascript, at native speeds. _Use when:_ reading and writing IFC files in the browser at native speed. <https://github.com/ThatOpen/engine_web-ifc> `id:thatopen-engine-web-ifc`
- **IfcOpenShell** (library, LGPL-3.0) Open-source IFC library and geometry engine for reading, writing and analyzing BIM models in Python and C++. _Use when:_ reading, writing or checking BIM models in code. <https://github.com/IfcOpenShell/IfcOpenShell> `id:ifcopenshell-ifcopenshell`
- **pyRevit** (framework, GPL-3.0) Rapid Application Development (RAD) Environment for Autodesk Revit® _Use when:_ automating Autodesk Revit with Python. <https://github.com/pyrevitlabs/pyRevit> `id:pyrevitlabs-pyrevit`
- **ComfyUI Pascal Editor** (library, unknown) ComfyUI extension that integrates Pascal Editor, a browser-first architectural 3D editor, into ComfyUI workflows. _Use when:_ Combining AI image workflows in ComfyUI with architectural 3D editing in Pascal Editor. <https://github.com/jtydhr88/ComfyUI-PascalEditor> `id:comfyui-pascal-editor`
- **diagrams** (library, MIT) art: Diagram as Code for prototyping cloud system architectures _Use when:_ drawing cloud architecture diagrams from Python code. <https://github.com/mingrammer/diagrams> `id:mingrammer-diagrams`
- **engine_components** (library, MIT) Open BIM components for the web: build IFC viewers and tools on three.js. _Use when:_ building BIM viewers and tools on the web. <https://github.com/ThatOpen/engine_components> `id:thatopen-engine-components`
- **pythonocc-core** (library, LGPL-3.0) Python bindings for the OpenCascade kernel: 3D geometry, CAD and BIM operations from code. _Use when:_ you need Python access to the OpenCascade CAD kernel. <https://github.com/tpaviot/pythonocc-core> `id:tpaviot-pythonocc-core`
- **Speckle connectors (speckle-sharp)** (framework) Speckle connectors and SDK for exchanging design data between AEC tools such as Revit and Rhino. _Use when:_ moving design data between AEC applications. <https://github.com/specklesystems/speckle-sharp> `id:specklesystems-speckle-sharp`

### Apps, platforms, APIs and websites (6)

- **BIMserver** (platform, AGPL-3.0) Open-source BIM server that stores, versions and queries IFC building models. _Use when:_ you need a server to store and query BIM models. <https://github.com/opensourceBIM/BIMserver> `id:opensourcebim-bimserver`
- **Dynamo** (app, Apache-2.0) Open Source Graphical Programming for Computational Design and Automation _Use when:_ automating design tasks with visual programming in Revit. <https://github.com/DynamoDS/Dynamo> `id:dynamods-dynamo`
- **Open Construction Simulator** (app, Apache-2.0) Open-source construction simulation project from Field Robotics Japan. _Use when:_ Exploring construction-site simulation and robotics-oriented construction modeling workflows. <https://github.com/Field-Robotics-Japan/OpenConstructionSimulator> `id:open-construction-simulator`
- **OpenConstruction ERP** (platform, AGPL-3.0) Open-source construction ERP covering bill of quantities, PDF/CAD/BIM takeoff, AI-assisted cost matching and construction-management modules. _Use when:_ Evaluating construction project management, quantity takeoff, budgeting and cost estimation in one ERP system. <https://github.com/datadrivenconstruction/OpenConstructionERP> `id:openconstruction-erp`
- **Pascal Editor** (app, MIT) Open-source browser-first 3D architecture editor for AECO and scan-to-BIM workflows, with MCP and CLI interfaces. _Use when:_ Editing or automating architectural 3D models and scan-to-BIM processes through a web editor, CLI or agent interface. <https://github.com/pascalorg/editor> `id:pascal-editor`
- **speckle-server** (platform) The Speckle Server, Frontend, 3D Viewer, & other JS utilities. _Use when:_ AEC teams need to exchange and version design data. <https://github.com/specklesystems/speckle-server> `id:specklesystems-speckle-server`

### Models, research and datasets (1)

- **OpenConstruction Estimate (DDC CWICR)** (dataset) Multilingual construction cost and work-item database for estimators and AI agents, with regional data and semantic-search integrations. _Use when:_ Looking up construction cost items and resources to support estimating, BOQs and agent-based cost research; verify regional and currency coverage. <https://github.com/datadrivenconstruction/OpenConstructionEstimate-DDC-CWICR> `id:openconstruction-estimate-ddc-cwicr`

### Learning, examples and other (1)

- **Architectural Design Pipeline** (repository, MIT) Parametric concept-stage architectural design pipeline producing CAD drawings (DXF/PDF), a furnished Three.js model, and verified area schedules. _Use when:_ Generating consistent architectural concept deliverables and drawings from one parametric building definition. <https://github.com/Mhrnqaruni/architectural-design-pipeline> `id:architectural-design-pipeline`

