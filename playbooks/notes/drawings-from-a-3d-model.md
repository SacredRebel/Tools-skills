---
name: drawings-from-a-3d-model
title: Drawings from a 3D model: how Occlusia works and how to build one
description: A computed engine turns a 3D model into styled plans, sections and elevations, and an AI only chooses the settings; this page explains Occlusia, lists open-source parts and ships a small tested engine.
status: documented
captured: 2026-12-28
---
# Drawings from a 3D model: how Occlusia works and how to build one

## Summary
Occlusia is a paid, closed-source engine that reads a 3D building model and computes 2D technical drawings from it, with hatches, line weights and layers. An AI such as Claude or ChatGPT connects to it over MCP and picks the settings; the engine does the geometry. The idea can be rebuilt with open-source parts. A small version ships beside this page in `playbooks/demos/drawing-engine/`: about 250 lines of Python that turn a model into SVG and DXF.

## When to use
- You have 3D models and need repeatable 2D drawings from them
- An AI agent is drawing by writing its own drawing code each time, and it is slow or wrong
- You are designing any tool where an agent needs exact output: put the exact work in the tool, leave the choices to the agent
- Do not use the bundled demo for construction documents, IFC or SketchUp files, or large models

## The working system
1. **Load the model**: keep every object separate and keep its name.
2. **Define views**: a view is a plane and a direction. A plan looks down, a section cuts through, an elevation stands outside.
3. **Cut**: where the plane passes through a solid, build the filled shape.
4. **Project**: keep the edges beyond the plane that describe the form (creases, borders, outlines).
5. **Hide**: split each edge where something in front crosses it and drop the covered pieces.
6. **Style by name**: look up each object name in one settings file: pen, colour, hatch, layer.
7. **Export**: write the drawing to scale (SVG, DXF, PDF).
8. **Check and look**: report unnamed or open objects, render a preview, and only then deliver.

## How the reel describes it
The post is an 80 second narrated animation by the product's own account. In our words:

| Time | Point |
|---|---|
| Start | An AI can already turn a model into 2D drawings, and does well on simple buildings |
| Then | A full set of sections and elevations brings missing or misplaced lines; the AI checks and redoes them, which costs time and tokens |
| Middle | The product computes every line from the model, so views agree, and drawings follow model changes |
| Then | Without it the AI would have to write, test and repair a drawing engine, at your expense |
| End | It works with your preferred AI, including open-weight models |

## How the tool works, from its public docs
| Part | What the docs say |
|---|---|
| Inputs | SketchUp (2021 or later), IFC, FBX, glTF, USD, and live links from SketchUp and Blender plugins |
| Views | Taken from section planes in the model, or placed automatically (a plan per storey, elevations) |
| Styling | Stored by object name, so every "Concrete slab" looks the same; groups can be styled together |
| Standard | One reusable JSON file (`.occc`) with a published JSON Schema |
| Automation | An "Auto config" step reads object names and proposes a style |
| Studio | Runs in the browser; drawing happens on your computer |
| API and MCP | The same engine on their servers, with 27 curated tools and a way to find the other commands |
| Agent help | The server hands the AI a drafting method as a skill, a check tool and a preview image |
| Outputs | DXF with layers and real hatches, PDF to scale, SVG, PNG, JPEG |
| Price | Credits, about 6 to 10 euro cents each; on the API, opening a model and each new drawing cost one, exports cost extra |

The terms forbid reverse engineering the application, so this page uses only what the public site states.

## What makes it work well
| Idea | Why it matters | Copy it as |
|---|---|---|
| Geometry is computed, not generated | Same input, same lines | A normal program with tests |
| Names carry meaning | Styling becomes a lookup | A naming rule for models |
| One standard file | An office look is reused across projects | JSON plus a schema |
| One engine behind UI, API and MCP | No drift between what people and agents get | A library first, wrappers after |
| The agent can look | It catches its own mistakes | A preview tool returning an image |
| A check before drawing | Cheap errors stay cheap | A lint command |
| The method ships with the tool | The agent asks the right questions | A SKILL.md served or bundled |

## The demo engine
```bash
cd playbooks/demos/drawing-engine
pip install -r requirements.txt
python make_house.py house.glb
python engine.py check house.glb standard.json
python engine.py draw house.glb standard.json --out out --scale 50
python test_engine.py
```
It writes a plan, a section and two elevations as SVG and DXF. The DXF has layers per object type and HATCH entities. On the test house, 7 tests passed on 2026-12-28 and the four views were inspected by eye.

| Model size in our timing | Time for four views |
|---|---|
| 240 triangles | 0.2 s |
| 960 triangles | 1.0 s |
| 2,880 triangles | 5.2 s |

Time grows much faster than the model. Real buildings need a compiled or GPU hidden-line step.

**Limits:** no dimensions, text, sheets, PDF, door swings, dashed hidden or overhead lines, curved cut symbols or user-drawn sections. Solids that touch or overlap show seam lines. Cuts need closed solids. It was not tested on files from SketchUp, Blender or a BIM program, and the DXF was checked with ezdxf only, not opened in a CAD program.

## Build your own system
| Stage | Build | Open-source part to start from | Licence |
|---|---|---|---|
| 1. Engine | The demo above | `mikedh-trimesh`, `shapely-shapely`, `mozman-ezdxf` | MIT, BSD-3, MIT |
| 2a. IFC models | Ready drawing tool with MCP | `bimvoice-ifcsheet` | MPL-2.0 |
| 2b. IFC in your own code | SVG plans and elevations | `ifcopenshell-ifcopenshell` (IfcConvert), `bonsai-bim` | LGPL; Bonsai GPL |
| 2c. IFC in the browser | 2D drawing package | `ifc-lite` | MPL-2.0 |
| 3. Faster hidden lines in the browser | Replace the hide step | `gkjohnson-three-edge-projection`, `gkjohnson-three-mesh-bvh` | MIT |
| 3b. Exact CAD solids (STEP) | Replace mesh cut and hide | `gumyr-build123d`, `freecad-freecad` | Apache-2.0; LGPL |
| 4. SketchUp files | Reader for `.skp` | `iamahsanmehmood-openskp` | MIT |
| 5. Web app | Read IFC in the page | `thatopen-engine-web-ifc` | MPL-2.0 |
| 6. Agent access | MCP tools over your library | your code | yours |

Suggested MCP tools for your wrapper, small and clear: `model_open`, `model_survey`, `style_apply`, `drawing_check`, `preview_render`, `export`.

Pick by input first. If your models are IFC, try IfcSheet before writing anything. If they are SketchUp or game-style meshes, grow the demo. The licences above are summaries: read each one before shipping a product.

## Strategies
| Strategy | What to do |
|---|---|
| Deterministic core | Anything that must be exact goes in code with tests |
| Agent as configurator | Let it choose settings, run checks and read previews |
| Convention over prompting | Name objects by material (`Brick wall`, not `Wall 7`) |
| Schema the settings | An agent can write the file and be validated |
| Sell the engine, not the model | The product works with whichever AI the customer has |

The same pattern fits other work, including your game: a level checker, an animation retargeter or an asset exporter as exact tools that an agent drives.

## Tools
`occlusia`, `bimvoice-ifcsheet`, `ifcopenshell-ifcopenshell`, `bonsai-bim`, `ifc-lite`, `gkjohnson-three-edge-projection`, `gkjohnson-three-mesh-bvh`, `gumyr-build123d`, `freecad-freecad`, `iamahsanmehmood-openskp`, `thatopen-engine-web-ifc`, `mikedh-trimesh`, `shapely-shapely`, `mozman-ezdxf`

## Claims
| Claim | Verdict | Why |
|---|---|---|
| An AI can turn a 3D model into 2D drawings | sound | It can write code that does this; the demo here is one example on a simple house |
| Complex buildings bring missing lines and costly retries | unverifiable | Plausible, but the post shows no measurement |
| Every line is calculated from the model | unverifiable | The docs describe a computed engine; we did not run it |
| Drawings follow when the model changes | unverifiable | Documented for live links and re-imports; not tested |
| Without the product an AI must build a whole drawing engine | misleading | Open-source tools already produce IFC drawings, some with MCP servers |
| Works with open-weight models | unverifiable | MCP is an open protocol; results depend on the model |

## Not seen
- Occlusia was not signed into or run; its output quality is unknown
- Its source is closed, so its internal algorithms are unknown. The demo uses standard methods, not theirs
- The post had no caption; its one comment criticised the idea as a weaker reverse of Revit, which is one person's opinion
- The other open-source tools were read about, not installed

## Agent instructions
1. Ask what format the models are in and what must appear on the drawings.
2. For IFC, evaluate `bimvoice-ifcsheet` or IfcConvert first. Ask before installing anything.
3. Otherwise start from `playbooks/demos/drawing-engine/`. Run `python test_engine.py` before changing it.
4. Run `check`, then `draw`, then render the SVG to an image and look at it.
5. For every new feature add a test with numbers worked out by hand.
6. Never draw lines by estimating from a picture of the model.
7. Do not copy or reverse engineer Occlusia; build from the model and the open parts.

## Check
- `python test_engine.py` passes
- The plan shows the wall cut around every opening, and no roof
- The south elevation shows the table only through the door
- The DXF opens in your CAD program with named layers and hatches
- A measured wall on the printed sheet matches the model at the chosen scale

## Sources
- Instagram post: https://www.instagram.com/p/Dhf1eUNs3jN/ (occlusia.app; watched and transcribed 2026-12-28)
- https://occlusia.app/en/developers and https://occlusia.app/en/docs
- https://occlusia.app/en/docs/mcp and https://occlusia.app/en/pricing
- https://github.com/BIMvoice/ifc-sheet
- https://docs.ifcopenshell.org/ifcconvert/usage.html
- https://github.com/gkjohnson/three-edge-projection
- https://github.com/iamahsanmehmood/openskp
