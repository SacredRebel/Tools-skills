# Category: CAD & Parametric Design

Code-driven and text-to-CAD tools for parts and products.

- Entries: 33 | Featured: 7
- Related topics (cross-category, read these too when they match): [`cad-and-hardware`](../topics/cad-and-hardware.md), [`architecture-and-bim`](../topics/architecture-and-bim.md), [`architecture-ai-pipeline`](../topics/architecture-ai-pipeline.md), [`construction-modeling-and-rendering`](../topics/construction-modeling-and-rendering.md)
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

- **build123d** (library, Apache-2.0) Python library for parametric CAD modeling of precise solids with a clean API. _Use when:_ you want a modern Python CAD API for precise solids. <https://github.com/gumyr/build123d> `id:gumyr-build123d`
- **CADAM** (app, GPL-3.0) Open-source text-to-CAD web application that generates editable 3D CAD models from prompts. _Use when:_ you want to generate CAD models from text in a web app. <https://github.com/Adam-CAD/CADAM> `id:adam-cad-cadam`
- **cadquery** (library) A python parametric CAD scripting framework based on OCCT _Use when:_ an agent should generate parametric CAD models from Python code. <https://github.com/CadQuery/cadquery> `id:cadquery-cadquery`
- **FreeCAD** (app, LGPL-2.1) Official source code of FreeCAD, a free and opensource multiplatform 3D parametric modeler. _Use when:_ you want a full free parametric CAD application. <https://github.com/FreeCAD/FreeCAD> `id:freecad-freecad`
- **freecad-mcp** (agent-tool, MIT) MCP server that lets an agent create and edit FreeCAD documents and objects through the Model Context Protocol. _Use when:_ an agent should drive FreeCAD through MCP. <https://github.com/neka-nat/freecad-mcp> `id:neka-nat-freecad-mcp`
- **openscad** (app) Script-based solid 3D CAD modeller where parts are described as code, popular for 3D printing. _Use when:_ you model 3D parts as code for printing. <https://github.com/openscad/openscad> `id:openscad-openscad`
- **Zoo Text-to-CAD UI** (app, MIT) Lightweight Svelte interface for the Zoo Text-to-CAD API. The source repository is archived. _Use when:_ Reviewing a minimal text-to-CAD frontend or earlier Zoo API interface patterns; avoid assuming active maintenance. <https://github.com/KittyCAD/text-to-cad-ui> `id:zoo-text-to-cad-ui`

## Full list by group (every entry in this category)

### Agent skills and collections (1)

- **kicad-happy** (agent-skill, MIT) AI coding agent skills for KiCad electronics design. Works with Claude Code and OpenAI Codex. Analyze schematics, review PCB layouts, EMC pre-compliance, SPICE simulation, download datasheets, source components, and prep boards for fabrication. _Use when:_ Claude Code or Codex should help with KiCad electronics design. <https://github.com/aklofas/kicad-happy> `id:aklofas-kicad-happy`

### MCP servers and agent tools (4)

- **freecad-mcp** (agent-tool, MIT) MCP server that lets an agent create and edit FreeCAD documents and objects through the Model Context Protocol. _Use when:_ an agent should drive FreeCAD through MCP. <https://github.com/neka-nat/freecad-mcp> `id:neka-nat-freecad-mcp`
- **AutoCAD MCP** (agent-tool, MIT) MCP server for drafting that runs live in AutoCAD on Windows or headless on DXF files. _Use when:_ an agent must produce or edit real DXF or DWG drawings; headless mode needs no AutoCAD. <https://github.com/U-C4N/Autocad-MCP> `id:u-c4n-autocad-mcp`
- **KiCAD-MCP-Server** (agent-tool, MIT) KiCAD MCP is a Model Context Protocol (MCP) implementation that enables Large Language Models (LLMs) like Claude to directly interact with KiCAD for printed circuit board design. _Use when:_ an agent should design PCBs with KiCad through MCP. <https://github.com/mixelpixx/KiCAD-MCP-Server> `id:mixelpixx-kicad-mcp-server`
- **SketchUp MCP** (agent-tool, unknown) MCP server that lets Claude create and change models inside SketchUp. _Use when:_ Use only if you have SketchUp and want an agent to drive it. <https://github.com/mhyrr/sketchup-mcp> `id:mhyrr-sketchup-mcp`

### Frameworks, libraries and SDKs (9)

- **build123d** (library, Apache-2.0) Python library for parametric CAD modeling of precise solids with a clean API. _Use when:_ you want a modern Python CAD API for precise solids. <https://github.com/gumyr/build123d> `id:gumyr-build123d`
- **cadquery** (library) A python parametric CAD scripting framework based on OCCT _Use when:_ an agent should generate parametric CAD models from Python code. <https://github.com/CadQuery/cadquery> `id:cadquery-cadquery`
- **atopile** (framework, MIT) Design circuit boards with code! ✨ Get software-like design reuse 🚀, validation, version control and collaboration in hardware; starting with electronics ⚡️ _Use when:_ designing circuit boards as code with reusable modules. <https://github.com/atopile/atopile> `id:atopile-atopile`
- **BOSL2** (library, BSD-2-Clause) The Belfry OpenScad Library, v2.0. An OpenSCAD library of shapes, masks, and manipulators to make working with OpenSCAD easier. BETA _Use when:_ writing OpenSCAD and you need a rich shape and helper library. <https://github.com/BelfrySCAD/BOSL2> `id:belfryscad-bosl2`
- **brepjs** (library, Apache-2.0) TypeScript CAD library producing exact solids that agents can write and check. _Use when:_ parts or building elements must be exact solids generated from code. <https://github.com/andymai/brepjs> `id:andymai-brepjs`
- **COMPAS** (framework, MIT) Python framework for computational design and digital fabrication in architecture. _Use when:_ Use for custom geometry and fabrication research, such as domes and shells. <https://github.com/compas-dev/compas> `id:compas-dev-compas`
- **pythonocc-core** (library, LGPL-3.0) Python bindings for the OpenCascade kernel: 3D geometry, CAD and BIM operations from code. _Use when:_ you need Python access to the OpenCascade CAD kernel. <https://github.com/tpaviot/pythonocc-core> `id:tpaviot-pythonocc-core`
- **skidl** (library, MIT) SKiDL is a library that lets you design electronic circuits using Python. _Use when:_ describing circuits in Python code. <https://github.com/devbisme/skidl> `id:devbisme-skidl`
- **tscircuit** (framework, MIT) Design real electronics, schematics and PCBs in TypeScript and React, with a live preview. _Use when:_ designing electronics with TypeScript and React. <https://github.com/tscircuit/tscircuit> `id:tscircuit-tscircuit`

### Apps, platforms, APIs and websites (16)

- **CADAM** (app, GPL-3.0) Open-source text-to-CAD web application that generates editable 3D CAD models from prompts. _Use when:_ you want to generate CAD models from text in a web app. <https://github.com/Adam-CAD/CADAM> `id:adam-cad-cadam`
- **FreeCAD** (app, LGPL-2.1) Official source code of FreeCAD, a free and opensource multiplatform 3D parametric modeler. _Use when:_ you want a full free parametric CAD application. <https://github.com/FreeCAD/FreeCAD> `id:freecad-freecad`
- **openscad** (app) Script-based solid 3D CAD modeller where parts are described as code, popular for 3D printing. _Use when:_ you model 3D parts as code for printing. <https://github.com/openscad/openscad> `id:openscad-openscad`
- **Zoo Text-to-CAD UI** (app, MIT) Lightweight Svelte interface for the Zoo Text-to-CAD API. The source repository is archived. _Use when:_ Reviewing a minimal text-to-CAD frontend or earlier Zoo API interface patterns; avoid assuming active maintenance. <https://github.com/KittyCAD/text-to-cad-ui> `id:zoo-text-to-cad-ui`
- **CAD_Sketcher** (utility, GPL-3.0) Blender add-on for constraint-based 2D sketching in the style of CAD software. _Use when:_ you need constraint-based CAD-style sketching inside Blender. <https://github.com/hlorus/CAD_Sketcher> `id:hlorus-cad-sketcher`
- **chili3d** (app, AGPL-3.0) A browser-based 3D CAD for AI-assisted, parametric and direct modeling. _Use when:_ you want a browser-based 3D CAD that can be AI-assisted. <https://github.com/xiangechen/chili3d> `id:xiangechen-chili3d`
- **CQ-editor** (app, Apache-2.0) PyQt GUI editor with a live 3D viewer for writing CadQuery scripts. _Use when:_ you want a GUI to write and preview CadQuery models. <https://github.com/CadQuery/CQ-editor> `id:cadquery-cq-editor`
- **Cura** (app, LGPL-3.0) 3D printer / slicing GUI built on top of the Uranium framework _Use when:_ slicing models for FDM 3D printing. <https://github.com/Ultimaker/Cura> `id:ultimaker-cura`
- **LibreCAD** (app) LibreCAD is a cross-platform 2D CAD program. It can read DXF/DWG, and write DXF/DWG/PDF/SVG files. It supports point/line/circle/ellipse/parabola/hyperbola/spline primitives. The GUI is highly customizable, and has dozens of translations. _Use when:_ you need free 2D drafting with DXF and DWG support. <https://github.com/LibreCAD/LibreCAD> `id:librecad-librecad`
- **OrcaSlicer** (app, AGPL-3.0) G-code generator for 3D printers (Bambu, Prusa, Voron, VzBot, RatRig, Creality, etc.) _Use when:_ you want a feature-rich slicer with calibration tools. <https://github.com/OrcaSlicer/OrcaSlicer> `id:orcaslicer-orcaslicer`
- **PrusaSlicer** (app, AGPL-3.0) G-code generator for 3D printers (RepRap, Makerbot, Ultimaker etc.) _Use when:_ slicing for Prusa and many other FDM printers. <https://github.com/prusa3d/PrusaSlicer> `id:prusa3d-prusaslicer`
- **Rhino + Grasshopper** (platform) Commercial NURBS modeler with the Grasshopper visual parametric environment and a large AEC plugin ecosystem; per-seat license, Mac and Windows. _Use when:_ Use for parametric facade and form-finding work, complex surface modeling, or when collaborators exchange .3dm files. <https://www.rhino3d.com> `id:rhino-grasshopper`
- **SketchCraft** (app, MIT) Free offline draw and push-pull 3D modeler that opens SketchUp files and exports glTF, OBJ, STL, DXF and IFC. _Use when:_ you want SketchUp-style modeling without SketchUp. <https://github.com/jasonsutter87/sketchcraft> `id:jasonsutter87-sketchcraft`
- **solvespace** (app, GPL-3.0) Small open-source parametric 2D and 3D CAD with a constraint solver, good for mechanical parts. _Use when:_ you want a small parametric CAD with constraint solving. <https://github.com/solvespace/solvespace> `id:solvespace-solvespace`
- **Sverchok** (utility, GPL-3.0) Node-based parametric geometry add-on for Blender. _Use when:_ shapes such as domes, lattices or sacred geometry should be driven by rules. <https://github.com/nortikin/sverchok> `id:nortikin-sverchok`
- **Text to CAD (AI Product Design)** (app, MIT) AI-powered text-to-CAD project focused on designing physical products from natural-language prompts. _Use when:_ Exploring AI-assisted creation of CAD models and physical product designs from natural-language requirements. <https://github.com/earthtojake/text-to-cad> `id:text-to-cad-ai-product-design`

### Models, research and datasets (2)

- **Multi-Agent CAD (MAC)** (research, MIT) Multi-agent framework for text-to-CAD generation using a decoupled design and constrained test-time computation. _Use when:_ Researching or adapting multi-agent approaches for generating CAD designs from natural-language input. <https://github.com/Pan-Chera/Multi-Agent-CAD> `id:multi-agent-cad-mac`
- **Text2CAD (NeurIPS Research)** (research) NeurIPS 2024 Spotlight research on generating sequential CAD designs from natural-language prompts. _Use when:_ Studying or experimenting with text-conditioned sequential CAD model generation and associated research code. <https://github.com/SadilKhan/Text2CAD> `id:text2cad-neurips-research`

### Learning, examples and other (1)

- **CAD Coder** (repository, unknown) CAD-Coder: Text-to-CAD Generation with Chain-of-Thought and Geometric Reward _Use when:_ you want research code for generating CAD models from text prompts with chain-of-thought and geometric rewards. <https://github.com/gudo7208/CAD-Coder> `id:gudo7208-cad-coder`

