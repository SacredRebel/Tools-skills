---
name: realistic-walkable-property
title: Build a realistic walkable property
description: Full pipeline for a property experience from floor plan to walking inside and sitting down, with the two routes to realism and the tools for each step.
status: documented
captured: 2026-12-31
---
# Build a realistic walkable property

## Summary
Pick the route by whether the home exists. An existing home is scanned. An unbuilt home is modelled from its plan and lit offline. Walking, sitting, plan views and day or night are added on top. Everything here was read, not run.

## When to use
- A developer selling homes before they are built.
- An agent or owner showing an existing home remotely.

## The working system
1. **Choose the route**: scan for existing homes, model for unbuilt ones.
2. **Fix the plan**: get the architect's drawing, or scan and then check key sizes with a tape or laser.
3. **Build the shell**: walls, openings, stairs and ceilings at real size from one plan file.
4. **Furnish**: use furniture at real dimensions and materials with clear licences.
5. **Light offline**: bake day and night lighting in Blender, or light the scene in Unreal.
6. **Walk**: add a first-person controller with collision and eye height, plus tap-to-move on phones.
7. **Sit**: give each seat an anchor point; on tap, move the camera to seated eye height and allow looking around.
8. **Show the plan**: a top view and room list that stay in step with the walk.
9. **Fit the device**: offer a lighter version or flat photos for weak phones.
10. **Verify**: compare sizes and views with the real drawing before any buyer sees it.

## Routes
| Route | Looks | Runs | Cost driver | Editing |
|---|---|---|---|---|
| Scan to Gaussian splats | Photo-like for what was captured | Browser | Capture time | Hard to move furniture |
| Model with baked light in the browser | Very good with skill | Browser, including phones | Modelling time | Easy to change |
| Unreal with pixel streaming | Highest of the three | Cloud graphics server | Server time and skill | Easy to change |
| Hosted walkthrough service | Very good | Browser | Subscription | Easy |

## Tools
| Job | Start with |
|---|---|
| Draw or scan plans | `pascal-editor`, `laanlabs-openplan3d`, `sweet-home-3d` |
| Agent plan to 3D | `drkhaledalrefay-floorplan-to-3d-home`, `lelemilee-interior-design-skills`, `rbritta-ai-floorplan-3d` |
| Accurate structure and BIM | `bonsai-bim`, `ifcopenshell-ifcopenshell`, `thatopen-engine-components` |
| Realism | `openeyesai-claude-blender-skills`, `saad-git-007-claude-skills`, `poly-haven`, `ambientcg` |
| Walk and sit | `pmndrs-ecctrl`, `gkjohnson-three-mesh-bvh`, `yomotsu-camera-controls` |
| Scan existing homes | `playcanvas-supersplat`, `playcanvas-splat-transform`, `sparkjsdev-spark` |
| Full examples | `echris6-video-to-3d-walkthrough`, `spectertechnologies9-scroll-residence` |
| Buy instead of build | `shapespark`, `3darchstuffs-ue5-archviz` |

## Claims
| Claim | Verdict | Why |
|---|---|---|
| AI can make a perfect, buildable floor plan | unverifiable | Generators produce drafts; an architect or engineer must check structure and code. |
| One ready tool does walking, sitting, plans and night mode | unverifiable | None was found in this search; sitting is custom work. |

## Not seen
- No tool was installed or compared visually.
- World Labs Marble was left out: its maker ends it on 2027-01-08.

## Agent instructions
- Start with one room at full quality before building a whole home.
- Keep one plan file as the source for walls, labels and areas.
- Label renders as illustrations.
- Ask before installing, buying, subscribing or uploading a client's plans or photos.

## Check
In one room on a mid-range phone a visitor can walk, sit, look around, switch day and night and open the plan, and the room sizes match the drawing.

## Sources
- https://github.com/echris6/video-to-3d-walkthrough
- https://openplan3d.com/capture
- https://shapespark.com/
- https://3darchstuffs.com/
- https://docs.worldlabs.ai/discontinuation
