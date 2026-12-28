# Topic: CAD, 3D printing and electronics

Parametric and text-to-CAD, FreeCAD and KiCad MCPs, slicers, OpenSCAD libraries and circuit design as code.

- Entries: 40 across 5 categories
- Categories to also check: [`CAD & Parametric Design`](../categories/cad-and-parametric-design.md), [`3D & Immersive`](../categories/3d-and-immersive.md)
- Router: [ROUTER.md](../ROUTER.md)

## Start here (editor's picks for this topic)

- **cadquery** (library) A python parametric CAD scripting framework based on OCCT _Use when:_ an agent should generate parametric CAD models from Python code. <https://github.com/CadQuery/cadquery> `id:cadquery-cadquery`
- **openscad** (app) Script-based solid 3D CAD modeller where parts are described as code, popular for 3D printing. _Use when:_ you model 3D parts as code for printing. <https://github.com/openscad/openscad> `id:openscad-openscad`
- **freecad-mcp** (agent-tool, MIT) MCP server that lets an agent create and edit FreeCAD documents and objects through the Model Context Protocol. _Use when:_ an agent should drive FreeCAD through MCP. <https://github.com/neka-nat/freecad-mcp> `id:neka-nat-freecad-mcp`
- **CADAM** (app, GPL-3.0) Open-source text-to-CAD web application that generates editable 3D CAD models from prompts. _Use when:_ you want to generate CAD models from text in a web app. <https://github.com/Adam-CAD/CADAM> `id:adam-cad-cadam`
- **FreeCAD** (app, LGPL-2.1) Official source code of FreeCAD, a free and opensource multiplatform 3D parametric modeler. _Use when:_ you want a full free parametric CAD application. <https://github.com/FreeCAD/FreeCAD> `id:freecad-freecad`

## How to use this file (do not skip)

1. Write down the task as 2-6 needs (for example: caption, animate, render, add sound).
2. Read EVERY group heading below and the full list under each group that could touch a need. Do not stop at the first match; popular tools are not always the best fit.
3. Shortlist 1-3 candidates per need. Prefer entries marked featured in the shortlist, then compare licence, kind, maintenance and fit.
4. Answer with a TOOL PLAN table: need | chosen tool (url) | why it fits | how to use it in this workflow | fallback.
5. Add a line `Considered and rejected:` naming relevant tools you did not pick and why. This proves you read the list.
6. If a need is not covered here, say so and check the related files linked at the top before searching elsewhere.
7. Links are not installed tools. Check licence, security and cost upstream and ask the user before installing, paying or running third-party code.

## Everything tagged for this topic

### Agent skills and collections (3)

- **Architectural Concept Design Agent Skill** (agent-skill, MIT) Agent skill for Claude Code, Codex and other assistants that turns building briefs into checked concept designs with CAD drawings, furnished 3D views and area schedules. _Use when:_ Equipping an AI coding agent to transform an architectural brief into validated drawings, visualizations and area calculations. <https://github.com/Mhrnqaruni/ai-agent-skill-architectural-concept-design> `id:architectural-concept-design-agent-skill`
- **CADCraft Corpus** (collection, MIT OR Apache-2.0) Real DXF and DWG test drawings that CADCraft opens, saves in both formats, reopens and compares, reporting what each round trip changed. _Use when:_ you need sample DXF and DWG files for testing CAD import and export. <https://github.com/storytold/cadcraft-corpus> `id:storytold-cadcraft-corpus`
- **kicad-happy** (agent-skill, MIT) AI coding agent skills for KiCad electronics design. Works with Claude Code and OpenAI Codex. Analyze schematics, review PCB layouts, EMC pre-compliance, SPICE simulation, download datasheets, source components, and prep boards for fabrication. _Use when:_ Claude Code or Codex should help with KiCad electronics design. <https://github.com/aklofas/kicad-happy> `id:aklofas-kicad-happy`

### MCP servers and agent tools (3)

- **freecad-mcp** (agent-tool, MIT) MCP server that lets an agent create and edit FreeCAD documents and objects through the Model Context Protocol. _Use when:_ an agent should drive FreeCAD through MCP. <https://github.com/neka-nat/freecad-mcp> `id:neka-nat-freecad-mcp`
- **BIMwright RVT MCP** (agent-tool, Apache-2.0) BIMwright AI-native MCP server for Autodesk Revit, with documented support for Revit 2022–2027. _Use when:_ Evaluating a Revit MCP integration for AI-assisted BIM automation; confirm supported Revit version and setup. <https://github.com/bimwright/rvt-mcp> `id:bimwright-rvt-mcp`
- **KiCAD-MCP-Server** (agent-tool, MIT) KiCAD MCP is a Model Context Protocol (MCP) implementation that enables Large Language Models (LLMs) like Claude to directly interact with KiCAD for printed circuit board design. _Use when:_ an agent should design PCBs with KiCad through MCP. <https://github.com/mixelpixx/KiCAD-MCP-Server> `id:mixelpixx-kicad-mcp-server`

### Frameworks, libraries and SDKs (11)

- **build123d** (library, Apache-2.0) Python library for parametric CAD modeling of precise solids with a clean API. _Use when:_ you want a modern Python CAD API for precise solids. <https://github.com/gumyr/build123d> `id:gumyr-build123d`
- **cadquery** (library) A python parametric CAD scripting framework based on OCCT _Use when:_ an agent should generate parametric CAD models from Python code. <https://github.com/CadQuery/cadquery> `id:cadquery-cadquery`
- **FreeSewing** (library, MIT) JavaScript library and monorepo for parametric sewing patterns: designs are code, driven by measurements and options, with sampling, SVG output and a developer API. Development moved to Codeberg; GitHub holds the original repo. _Use when:_ an agent should generate custom-fit garment patterns programmatically. <https://github.com/freesewing/freesewing> `id:freesewing-freesewing`
- **Anny** (library, Apache-2.0 (some assets NC)) Parametric human body covering infants to elders, built on MakeHuman knowledge. _Use when:_ you generate varied realistic body shapes by code. <https://github.com/naver/anny> `id:naver-anny`
- **atopile** (framework, MIT) Design circuit boards with code! ✨ Get software-like design reuse 🚀, validation, version control and collaboration in hardware; starting with electronics ⚡️ _Use when:_ designing circuit boards as code with reusable modules. <https://github.com/atopile/atopile> `id:atopile-atopile`
- **BOSL2** (library, BSD-2-Clause) The Belfry OpenScad Library, v2.0. An OpenSCAD library of shapes, masks, and manipulators to make working with OpenSCAD easier. BETA _Use when:_ writing OpenSCAD and you need a rich shape and helper library. <https://github.com/BelfrySCAD/BOSL2> `id:belfryscad-bosl2`
- **brepjs** (library, Apache-2.0) TypeScript CAD library producing exact solids that agents can write and check. _Use when:_ parts or building elements must be exact solids generated from code. <https://github.com/andymai/brepjs> `id:andymai-brepjs`
- **GarmentCode** (framework, MIT) Modular programming framework for designing parametric sewing patterns, with a GUI and 3D draping of the generated garments. _Use when:_ you want sewing patterns defined as Python programs that can be varied and simulated. <https://github.com/maria-korosteleva/GarmentCode> `id:maria-korosteleva-garmentcode`
- **pythonocc-core** (library, LGPL-3.0) Python bindings for the OpenCascade kernel: 3D geometry, CAD and BIM operations from code. _Use when:_ you need Python access to the OpenCascade CAD kernel. <https://github.com/tpaviot/pythonocc-core> `id:tpaviot-pythonocc-core`
- **skidl** (library, MIT) SKiDL is a library that lets you design electronic circuits using Python. _Use when:_ describing circuits in Python code. <https://github.com/devbisme/skidl> `id:devbisme-skidl`
- **tscircuit** (framework, MIT) Design real electronics, schematics and PCBs in TypeScript and React, with a live preview. _Use when:_ designing electronics with TypeScript and React. <https://github.com/tscircuit/tscircuit> `id:tscircuit-tscircuit`

### Apps, platforms, APIs and websites (19)

- **CADAM** (app, GPL-3.0) Open-source text-to-CAD web application that generates editable 3D CAD models from prompts. _Use when:_ you want to generate CAD models from text in a web app. <https://github.com/Adam-CAD/CADAM> `id:adam-cad-cadam`
- **FreeCAD** (app, LGPL-2.1) Official source code of FreeCAD, a free and opensource multiplatform 3D parametric modeler. _Use when:_ you want a full free parametric CAD application. <https://github.com/FreeCAD/FreeCAD> `id:freecad-freecad`
- **openscad** (app) Script-based solid 3D CAD modeller where parts are described as code, popular for 3D printing. _Use when:_ you model 3D parts as code for printing. <https://github.com/openscad/openscad> `id:openscad-openscad`
- **Zoo Text-to-CAD UI** (app, MIT) Lightweight Svelte interface for the Zoo Text-to-CAD API. The source repository is archived. _Use when:_ Reviewing a minimal text-to-CAD frontend or earlier Zoo API interface patterns; avoid assuming active maintenance. <https://github.com/KittyCAD/text-to-cad-ui> `id:zoo-text-to-cad-ui`
- **CAD_Sketcher** (utility, GPL-3.0) Blender add-on for constraint-based 2D sketching in the style of CAD software. _Use when:_ you need constraint-based CAD-style sketching inside Blender. <https://github.com/hlorus/CAD_Sketcher> `id:hlorus-cad-sketcher`
- **CADCraft** (app, MIT OR Apache-2.0) Open-source 2D CAD workflow with command line, object snaps, layers, dimensions, hatches, blocks and DXF drawings, native and in the browser. _Use when:_ you need free 2D drafting with familiar AutoCAD-style commands. <https://github.com/storytold/cadcraft> `id:storytold-cadcraft`
- **chili3d** (app, AGPL-3.0) A browser-based 3D CAD for AI-assisted, parametric and direct modeling. _Use when:_ you want a browser-based 3D CAD that can be AI-assisted. <https://github.com/xiangechen/chili3d> `id:xiangechen-chili3d`
- **CQ-editor** (app, Apache-2.0) PyQt GUI editor with a live 3D viewer for writing CadQuery scripts. _Use when:_ you want a GUI to write and preview CadQuery models. <https://github.com/CadQuery/CQ-editor> `id:cadquery-cq-editor`
- **Cura** (app, LGPL-3.0) 3D printer / slicing GUI built on top of the Uranium framework _Use when:_ slicing models for FDM 3D printing. <https://github.com/Ultimaker/Cura> `id:ultimaker-cura`
- **OpenConstructionDesign** (app) Open-source AGPL CAD-BIM editor written in Rust with its own geometry kernel, storing each project as one SQLite file with full change history, running on desktop, browser and CLI with IFC import/export and local, CLI and MCP agent control. _Use when:_ experimenting with agent-driven BIM editing through MCP with preview-then-apply semantics; young project, so prototype before production reliance. <https://github.com/datadrivenconstruction/OpenConstructionDesign> `id:openconstructiondesign`
- **OrcaSlicer** (app, AGPL-3.0) G-code generator for 3D printers (Bambu, Prusa, Voron, VzBot, RatRig, Creality, etc.) _Use when:_ you want a feature-rich slicer with calibration tools. <https://github.com/OrcaSlicer/OrcaSlicer> `id:orcaslicer-orcaslicer`
- **Polyfork** (website) Store of free, remixable low-poly 3D assets that are small programs with adjustable knobs, importable into three.js with one line or downloaded as GLB, FBX, USDZ and OBJ; includes an agent guide. _Use when:_ you need ready 3D models a coding agent can import and tweak. <https://polyfork.dev/> `id:polyfork-dev`
- **PrusaSlicer** (app, AGPL-3.0) G-code generator for 3D printers (RepRap, Makerbot, Ultimaker etc.) _Use when:_ slicing for Prusa and many other FDM printers. <https://github.com/prusa3d/PrusaSlicer> `id:prusa3d-prusaslicer`
- **Rhino + Grasshopper** (platform) Commercial NURBS modeler with the Grasshopper visual parametric environment and a large AEC plugin ecosystem; per-seat license, Mac and Windows. _Use when:_ Use for parametric facade and form-finding work, complex surface modeling, or when collaborators exchange .3dm files. <https://www.rhino3d.com> `id:rhino-grasshopper`
- **Seamly2D** (app, GPL-3.0) Free open-source patternmaking software for Windows, macOS and Linux that reads size charts and individual measurement files, for apparel and other sewn products. _Use when:_ you need to draft parametric patterns that regrade automatically for every size. <https://github.com/FashionFreedom/Seamly2D> `id:fashionfreedom-seamly2d`
- **SolidCraft** (app, Apache-2.0) Open-source parametric 3D CAD in pure Rust: sketch, constrain and build solids with a feature timeline on desktop or in the browser, with a built-in MCP server for AI agents. Community app in the ArtCraft launcher. _Use when:_ you want free parametric 3D CAD that an AI agent can also drive through MCP. <https://github.com/tangency-labs/solidcraft> `id:tangency-labs-solidcraft`
- **solvespace** (app, GPL-3.0) Small open-source parametric 2D and 3D CAD with a constraint solver, good for mechanical parts. _Use when:_ you want a small parametric CAD with constraint solving. <https://github.com/solvespace/solvespace> `id:solvespace-solvespace`
- **Sverchok** (utility, GPL-3.0) Node-based parametric geometry add-on for Blender. _Use when:_ shapes such as domes, lattices or sacred geometry should be driven by rules. <https://github.com/nortikin/sverchok> `id:nortikin-sverchok`
- **Text to CAD (AI Product Design)** (app, MIT) AI-powered text-to-CAD project focused on designing physical products from natural-language prompts. _Use when:_ Exploring AI-assisted creation of CAD models and physical product designs from natural-language requirements. <https://github.com/earthtojake/text-to-cad> `id:text-to-cad-ai-product-design`

### Models, research and datasets (2)

- **Multi-Agent CAD (MAC)** (research, MIT) Multi-agent framework for text-to-CAD generation using a decoupled design and constrained test-time computation. _Use when:_ Researching or adapting multi-agent approaches for generating CAD designs from natural-language input. <https://github.com/Pan-Chera/Multi-Agent-CAD> `id:multi-agent-cad-mac`
- **Text2CAD (NeurIPS Research)** (research) NeurIPS 2024 Spotlight research on generating sequential CAD designs from natural-language prompts. _Use when:_ Studying or experimenting with text-conditioned sequential CAD model generation and associated research code. <https://github.com/SadilKhan/Text2CAD> `id:text2cad-neurips-research`

### Learning, examples and other (2)

- **Architectural Design Pipeline** (repository, MIT) Parametric concept-stage architectural design pipeline producing CAD drawings (DXF/PDF), a furnished Three.js model, and verified area schedules. _Use when:_ Generating consistent architectural concept deliverables and drawings from one parametric building definition. <https://github.com/Mhrnqaruni/architectural-design-pipeline> `id:architectural-design-pipeline`
- **CAD Coder** (repository, unknown) CAD-Coder: Text-to-CAD Generation with Chain-of-Thought and Geometric Reward _Use when:_ you want research code for generating CAD models from text prompts with chain-of-thought and geometric rewards. <https://github.com/gudo7208/CAD-Coder> `id:gudo7208-cad-coder`

