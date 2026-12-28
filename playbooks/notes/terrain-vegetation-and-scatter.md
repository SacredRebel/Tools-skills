---
name: terrain-vegetation-and-scatter
title: Terrain, grass, trees and scattered detail
description: How to fill a landscape with believable ground, grass and trees using instancing, LOD and impostors.
status: documented
captured: 2026-12-27
---
# Terrain, grass, trees and scattered detail

## Summary
Landscapes look real through layered ground materials and many small objects placed by rules. The cost is controlled by instancing, culling, lower detail with distance and flat stand-ins far away.

## When to use
- Outdoor worlds that look empty or tiled.
- Frame rate collapses when trees or grass are added.

## The working system
1. **Shape**: a heightmap or noise terrain split into chunks.
2. **Ground materials**: blend rock, soil and grass by slope and height; add a second large-scale colour variation to hide tiling.
3. **Scatter by rules**: seeded placement that respects slope, height and paths, with random scale and rotation.
4. **Distance levels**: full mesh near, simple mesh mid, impostor far, fog beyond.
5. **Life**: one wind function shared by grass, leaves and flags.

### How to build it
| Item | How | What to tell the agent |
|---|---|---|
| Terrain | chunked grid from noise or a heightmap | chunks with lower resolution far away |
| Splat by slope | blend two or three PBR sets in the shader | rock on steep faces, grass on flat ground |
| Grass (cheap) | instanced crossed cards or few-vertex blades only near the camera | grass only within a short radius, fading out |
| Grass (heavy) | GPU compute blades | WebGPU high setting only |
| Trees | instanced mesh with per-instance culling and LOD | no individual Mesh per tree |
| Far forest | octahedral or box impostors | dither the swap so it does not pop |
| Shadows | only near vegetation casts them | far trees cast none |

## Tools
- `dgreenheck-ez-tree` procedural trees.
- `icecreamyou-three-terrain` terrain generation.
- `auburn-fastnoiselite` noise.
- `agargaro-instanced-mesh` culling and LOD for instances.
- `agargaro-batched-mesh-extensions` same for batched meshes.
- `agargaro-octahedral-impostor` far trees.
- `richardmonette-three-impostor` impostor baking.
- `thebenezer-fluffygrass` cheap good grass.
- `ck42bb-procedural-grass-threejs` compute grass with fallback.
- `threejs-example-webgpu-lod-transition` cross-fade between levels.
- `ambientcg` free ground textures.
- `tokisangames-terrain3d` terrain for Godot.
- `scottstts-threejs-awesome-graphics-agent-skills` terrain and vegetation skills.

## Claims
| Claim | Verdict | Why |
|---|---|---|
| Hundreds of thousands of trees run in a browser | partly | The impostor library author shows 200k with BVH culling, LOD and impostors, on unstated hardware. |
| Instancing alone solves vegetation cost | partly | It cuts draw calls but not triangles, shading or overdraw. |

## Not seen
- I did not run any demo.
- Slope blending and scatter rules are standard practice written from my own knowledge, not from a fetched source.

## Agent instructions
1. Set a triangle and draw-call budget and print both on screen.
2. Place everything from one seed so results repeat.
3. Add distance levels before adding more density.
4. Prefer opaque blade geometry over large transparent cards on integrated graphics.

## Check
No visible popping or tiling from the normal camera, no floating or buried trees, and the frame rate holds when looking across the densest area.

## Sources
- https://www.utsubo.com/blog/threejs-best-practices-100-tips (instancing and LOD budgets, read on 2026-12-27)
- https://x.com/agargaro_dev/status/1951044211811246227 (impostor demo post, seen in search on 2026-12-27)
- https://raw.githubusercontent.com/scottstts/Threejs-Awesome-Graphics-Agent-Skills/main/README.md (skill pack README, read on 2026-12-27)
