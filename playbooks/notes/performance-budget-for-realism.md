---
name: performance-budget-for-realism
title: Performance budget so realism runs on weak hardware
description: Budgets and techniques for draw calls, textures, geometry, pixels and shadows so a realistic browser game runs without a graphics card.
status: documented
captured: 2026-12-27
---
# Performance budget so realism runs on weak hardware

## Summary
On integrated graphics the limits are pixels shaded and draw calls, followed by texture memory. Spend the budget on what the camera sees and scale the rest automatically.

## When to use
- At the start of any 3D project, and whenever an effect is added.
- The game is smooth on a strong machine only.

## The working system
1. **Measure**: show frame time, draw calls, triangles and texture count.
2. **Pixels**: cap device pixel ratio, render below full resolution when needed, run effects at half resolution.
3. **Draw calls**: instance, batch, merge and share materials.
4. **Assets**: compress with KTX2 and meshopt or Draco.
5. **Tiers**: detect the GPU and choose low, medium or high; adjust resolution while running.

### How to build it
| Item | How | What to tell the agent |
|---|---|---|
| Draw calls | about 100 on mobile per one guide; check renderer.info | report calls before and after |
| Pixel ratio | cap at 2, use 1 or lower on weak devices | add a render-scale slider |
| Textures | 2048 or smaller; ETC1S for colour, UASTC for normal and ORM | convert to KTX2 with gltf-transform |
| Geometry | simplify and quantise; LOD for distance | run meshoptimizer on imported models |
| Instances | InstancedMesh or BatchedMesh with culling | never one mesh per repeated prop |
| Shadows | small map, static where possible, avoid shadowed point lights | one shadow light |
| Post | merge effects into few passes; disable MSAA when a post AA runs | each effect gets a switch and a measured cost |
| Raycasts | BVH | accelerate picking and collision |

## Tools
- `donmccurdy-gltf-transform` compress and convert models.
- `zeux-meshoptimizer` simplification and compression.
- `khronosgroup-ktx-software` KTX2 tools.
- `binomialllc-basis-universal` texture compressor.
- `gkjohnson-three-mesh-bvh` fast raycasts.
- `agargaro-instanced-mesh` culled instances.
- `utsuboco-r3f-perf` R3F overlay.
- `renaudrohlinger-stats-gl` GPU timing.
- `pmndrs-detect-gpu` quality tiers.
- `threejs-example-webgpu-upscaling-taau` temporal upscaling source.
- `utsubo-threejs-100-tips` budget list.
- `iniglowee-threejs-game-optimization` measured fixes.

## Claims
| Claim | Verdict | Why |
|---|---|---|
| KTX2 cuts texture memory several times over | sound | It stays compressed on the GPU; a guide quotes 4-8x. |
| Draco makes rendering faster | misleading | It only shrinks the download; the decoded mesh is the same size. |
| Half-resolution post-processing doubles frame rate | partly | Only when the scene is limited by fill rate. |
| WebGPU is automatically faster than WebGL | unverifiable | No source read measured this for equal scenes. |

## Not seen
- No measurements on the owner's PC.
- The budget figures come from one vendor blog.

## Agent instructions
1. Record a baseline on the target machine before changing anything.
2. Test with the camera in the worst spot, not the start.
3. Keep the low tier playable and add realism only upward from it.
4. Report the frame cost of every visual feature.

## Check
The worst view holds the target frame time on the weakest target device, and switching tiers visibly changes cost.

## Sources
- https://www.utsubo.com/blog/threejs-best-practices-100-tips (budget guide, read on 2026-12-27)
- https://github.com/iniGlowee/threejs-game-optimization (techniques repository, seen on 2026-12-27)
- https://app.cinevva.com/guides/optimize-glb-for-web (GLB compression guide, seen in search on 2026-12-27)
