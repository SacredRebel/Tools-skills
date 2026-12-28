---
name: asset-to-browser-pipeline
title: From a source asset to a small realistic file in the browser
description: A repeatable pipeline that takes a scan, library model or generated mesh and ships it as a small GLB that renders well in Three.js on weak hardware.
status: documented
captured: 2026-12-27
---
# From a source asset to a small realistic file in the browser

## Summary
Source assets are far too heavy for the web: film-grade scans, 4K to 8K maps, millions of triangles. Keep the detail that shows (silhouette, normal map, roughness variation, ambient occlusion) and drop the rest. Ship glTF with Meshopt geometry and KTX2 textures, and check every file against a budget. Everything here except baking runs comfortably without a graphics card.

## When to use
- Any model from Poly Haven, Sketchfab, Megascans, photogrammetry or an AI generator before it enters a game.
- A scene loads slowly, stutters on phones or uses too much texture memory.

## The working system
1. **Pick and record**: choose the source, write down its URL, licence and original size next to the file. Keep the untouched original outside the web folder.
2. **Set the budget**: decide screen importance first. Starting point: hero object 20k to 60k triangles and 2K maps; ordinary prop 2k to 10k and 1K; background 200 to 2k and 512 or an impostor.
3. **Clean in Blender**: apply transforms, use metres, put the pivot on the ground, delete hidden faces, merge materials.
4. **Reduce**: decimate or auto-retopologise the dense mesh into a low version; unwrap it.
5. **Bake**: transfer normals and ambient occlusion (and colour if retopologised) from high to low. Cycles on CPU is fine for one prop at 2K; expect minutes.
6. **Export GLB**: metallic-roughness PBR, occlusion, roughness and metalness packed in one texture.
7. **Compress**: run glTF-Transform for dedupe, weld, simplify, texture resize, KTX2 and Meshopt. Use UASTC for normal maps, ETC1S for colour where artefacts are not visible.
8. **Make distance versions**: 2 to 3 LODs, and impostors for trees.
9. **Load once, instance many**: share materials, use instancing or batching for repeats.
10. **Verify**: validator passes, file within budget, side-by-side screenshot with the original under the same HDRI.
### How to build it
| Item | How | What to tell the agent |
|---|---|---|
| Compression | `gltf-transform optimize in.glb out.glb --compress meshopt --texture-compress ktx2` (read `--help` for the installed version; KTX2 needs KTX-Software) | "Optimise every GLB and report size and triangles before and after" |
| Runtime loader | GLTFLoader with MeshoptDecoder and KTX2Loader (with the Basis transcoder path) set | "Wire both decoders once in a shared loader" |
| R3F component | gltfjsx generates the component from the GLB | "Generate, do not hand-write, mesh components" |
| Environment light | 1K HDR for lighting, gain-map or compressed skybox for the background | "Do not ship 8K HDRIs" |
| Budget gate | glTF Asset Auditor or a small script in the build | "Fail the build when a model exceeds its budget" |

## Tools
- `donmccurdy-gltf-transform` for the optimise step
- `zeux-meshoptimizer` for geometry compression and gltfpack
- `khronosgroup-ktx-software` and `binomialllc-basis-universal` for KTX2 textures
- `khronosgroup-gltf-validator` and `khronosgroup-gltf-asset-auditor` for checks
- `khronosgroup-gltf-compressor` for choosing compression by eye
- `khronosgroup-gltf-blender-io` for export
- `wjakob-instant-meshes` and `huxingyi-autoremesher` for retopology
- `franmarz-textools-blender` for baking
- `jpcy-xatlas` for automatic UVs
- `pmndrs-gltfjsx` for R3F components
- `monogrid-gainmap-js` for small HDR skies
- `agargaro-instanced-mesh` and `agargaro-octahedral-impostor` for repeats and distance

## Claims
| Claim | Verdict | Why |
|---|---|---|
| Draco always gives the best result | misleading | A guide seen in search notes it does not compress animation or morph data; Meshopt covers more |
| KTX2 only shrinks the download | misleading | Its main gain is that the texture stays compressed in GPU memory |
| One optimise command is enough for any asset | partly | It helps, but it cannot fix bad UVs, huge material counts or a dense silhouette without review |

## Not seen
- The triangle and texture budgets are my own starting points, not a published standard.
- The command flags and UASTC/ETC1S advice come from prior knowledge; the glTF-Transform docs were not opened in this run.
- No performance was measured on the owner's PC.

## Agent instructions
1. Never place a source file straight into the web build.
2. Report before and after: bytes, triangles, texture sizes, material count.
3. Look at normal maps and colour after KTX2; raise quality on any visible blocking.
4. Prefer baking once over adding real-time effects.

## Check
The GLB passes the validator, meets its budget, loads with no console errors, and a screenshot next to the original is hard to tell apart at the normal viewing distance.

## Sources
- https://app.cinevva.com/guides/optimize-glb-for-web (web GLB guide, seen in search results on 2026-12-27)
- https://github.com/khronosgroup/gltf-compressor (Khronos compressor, seen in search results on 2026-12-27)
- https://github.com/KhronosGroup/glTF-Sample-Assets (reference models, read on 2026-12-27)
