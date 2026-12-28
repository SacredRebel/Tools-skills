---
name: scanned-and-generated-assets
title: Making your own assets by scanning or AI generation
description: When to photograph, splat or generate an object, and the clean-up every such asset needs before it looks right in a game.
status: documented
captured: 2026-12-27
---
# Making your own assets by scanning or AI generation

## Summary
Photogrammetry gives true surface detail of real things, Gaussian splats give a real place as a viewable cloud, and image-to-3D gives something that never existed. None of them is game-ready as it comes out: expect baked-in light, dense triangles and poor UVs.

## When to use
- A hero prop or a real local place is not in any library.
- A large number of minor props is needed from concept images.

## The working system
1. **Search first**: a library scan beats your own scan or a generated mesh.
2. **Capture**: 60 to 200 sharp overlapping photos, overcast light, no motion; or a video for splats.
3. **Reconstruct or generate**: Meshroom or COLMAP with OpenMVS locally (slow on CPU); image-to-3D on a hosted service or cloud GPU.
4. **De-light**: remove baked shadows and highlights from the colour map as far as possible.
5. **Retopologise and bake**: low mesh, new UVs, normal and occlusion bake.
6. **Fix roughness**: paint or generate roughness variation; generated values are often uniform.
7. **Ship**: follow the asset-to-browser pipeline. For splats, crop and compress, then render with a splat renderer and add a simple collision mesh.
### How to build it
| Item | How | What to tell the agent |
|---|---|---|
| Concept image for AI | Single object, neutral light, plain background, three-quarter view | "No dramatic lighting in the input image" |
| Splat in game | Spark in the three.js scene, invisible mesh for physics | "Splats do not relight; match the game's sun to the capture" |
| Triage | Orbit the result and check the back and underside | "Reject rather than repair badly broken meshes" |

## Tools
- `alicevision-meshroom` `colmap` `cdcseacave-openmvs` `opendronemap-odm` for photogrammetry
- `playcanvas-supersplat` to clean splats and `sparkjsdev-spark` to render them
- `microsoft-trellis-2` `tencentarc-pixal3d` `tencent-hunyuan-hunyuan3d-2-1` for image-to-3D with PBR on cloud GPUs
- `stability-ai-stable-fast-3d` for quick small props
- `meshy` and `tripo` as paid hosted options
- `sakalond-stablegen` to texture a bare mesh
- `tencent-hunyuan-hunyuan3d-part` to split a mesh into parts
- `wjakob-instant-meshes` for retopology

## Claims
| Claim | Verdict | Why |
|---|---|---|
| Image-to-3D gives game-ready assets | misleading | Meshes need retopology, UV and material work |
| Open models match the best paid generators | unverifiable | One ComfyUI write-up says paid ones still lead; no own comparison was run |
| These models run on any PC | misleading | They need a GPU with several to many GB of memory |
| Splats replace meshes | partly | Excellent for backdrops, weak for relighting, animation and collision |

## Not seen
- No generator was run; quality judgements are from sources and prior knowledge.
- Photo counts and de-lighting steps are general practice.
- Phone capture apps and RealityScan terms were not checked.

## Agent instructions
1. State cost and GPU need before starting a generation.
2. Ask before spending credits.
3. Always show a turntable and triangle count before calling an asset done.

## Check
Under a moving light the object shows no painted-on shadows, the silhouette holds from all sides, and it fits its triangle and texture budget.

## Sources
- https://microsoft.github.io/TRELLIS.2 (project page, seen in search on 2026-12-27)
- https://blog.comfy.org/p/trellis2-and-pixal3d-are-now-native (ComfyUI post, seen in search on 2026-12-27)
- https://github.com/sparkjsdev/spark (splat renderer, seen in search on 2026-12-27)
- https://digitalproduction.com/2026/08/31/open-source-photogrammetry-gets-friendlier.md (photogrammetry news, seen in search on 2026-12-27)
