---
name: photo-to-floor-plan-picker
title: Property picker that flies from a photo into a floor plan
description: How to build a clickable building photo that lifts into a furnished floor plan with a day and night switch, using your own images and open tools.
status: documented
captured: 2026-12-31
---
# Property picker that flies from a photo into a floor plan

## Summary
A visitor sees a realistic picture of a building, clicks one home, and the camera rises over it until the view reads as a floor plan. A switch turns the scene to night. The reference is the GAVETA demo. Build your own version with your own images and code.

## When to use
- Real estate, hotel, venue or office sites where people choose a unit.
- A portfolio piece that shows a service working.

## The working system
1. **Plan first**: draw each home's plan with real room sizes; it drives the shape, labels and price list.
2. **Block out the shape**: make a simple 3D model of the building that follows the plan.
3. **Make matching images**: create day and night views from one fixed camera, plus one with the movable home removed.
4. **Project the images**: lay the pictures onto the simple shape from that camera.
5. **Separate the homes**: give each home its own mesh so it can react to hover and leave the building.
6. **Fly the camera**: rise while narrowing the lens, so perspective flattens into a plan.
7. **Reveal the rooms**: fade in the furnished top view, labels and the unit card.
8. **Change the light**: turn on lamps, then darken the sky, then the ground.
9. **Add a fallback**: give a flat plan and list for weak devices and keyboard users.

## Tools
| Job | Start with |
|---|---|
| Camera moves | `yomotsu-camera-controls`, `theatre-js-theatre` |
| Plan editing | `pascal-editor`, `furnishup-blueprint3d`, `mehanix-arcada` |
| Plan image to 3D | `floorplan-to-blender3d`, `yytsi-floorplan-to-3d`, `bayasakh-ai-apartment3d` |
| Reference builds | `tryharder782-aster-house`, `spectertechnologies9-scroll-residence`, `filatov-gaveta-web-system` |

## Claims
| Claim | Verdict | Why |
|---|---|---|
| The full source and prompt are free | misleading | The post says they are shared; the product page offers a paid subscription and names another system as the free one. |
| The demo is a full 3D model | unverifiable | It loaded one small geometry pair and several flat images; image projection is an inference. |

## Not seen
- The paid prompt and source code.
- The inside of the geometry file or the shaders.
- Performance on a phone.

## Agent instructions
- Do not copy the reference's images, code, name or layout.
- Label generated views as illustrations; real listings need accurate plans, sizes and views.
- Code marked licence `unknown` is for reading only.

## Check
One invented building, one home: click it, the camera reaches a top view, the room list matches the plan, and night mode works.

## Sources
- https://www.threads.com/share/M9qhGhXp9
- https://filatov.design/sites/gaveta
- https://demo.filatov.design/gaveta/
- https://github.com/bayasakh-ai/apartment3d
