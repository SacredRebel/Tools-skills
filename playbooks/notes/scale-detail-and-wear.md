---
name: scale-detail-and-wear
title: Scale, edges, texture density and wear
description: How to keep object size, texture sharpness and surface ageing consistent so a scene reads as real.
status: documented
captured: 2026-12-27
---
# Scale, edges, texture density and wear

## Summary
Realism in detail comes from consistency more than quantity: real-world sizes, the same texture sharpness everywhere, small bevels, roughness that varies, and wear placed where hands, feet and weather would put it.

## When to use
- Assets from different sources look like they belong to different games.
- A clean scene looks like a showroom.

## The working system
1. **One unit, one metre**: rescale every imported model on the way in.
2. **Pick a texel density**: pixels per metre for the whole project, higher only for hero items.
3. **Bevel hard edges**: small bevels, or a normal map that fakes them.
4. **Vary roughness**: a subtle grayscale map; smoother where handled.
5. **Share detail**: trim sheets and tiling textures for bulk.
6. **Break repeats**: decals, grime and a few unique pieces.
7. **Age with restraint**: edges and ground contact first.

### How to build it
| Item | How | What to tell the agent |
|---|---|---|
| Import check | read the bounding box, compare with a real size | report every model's height in metres and fix the outliers |
| Texel density | checker texture on all meshes | show a checker view so I can see which textures are stretched or blurry |
| Scatter | instanced rocks, grass, litter with random turn and size | scatter small debris along edges and where walls meet ground |
| Decals | projected quads for stains, cracks, signs | add a few decals to break up the largest flat areas |
| Texture memory | compress to KTX2 | convert textures to KTX2 and keep them at 2048 or below |

## Tools
- `donmccurdy-gltf-transform` resize and compress glTF assets.
- `khronosgroup-ktx-software` KTX2 creation.
- `zeux-meshoptimizer` mesh simplification and compression.
- `naughtydog-uncharted4-tech-art` material ageing in a shipped game.
- `farcry3-calibration-notes` capturing your own materials.
- `ambientcg` materials with roughness maps.

## Claims
| Claim | Verdict | Why |
|---|---|---|
| Wrong scale makes a scene look like a toy | sound | Several render sources; lighting falloff and texture size both give it away |
| Consistent texel density matters | sound | Repeated by game artists on forums and trim-sheet write-ups |
| Small imperfections beat large ones | partly | Blender forum opinion, echoed by render blogs |
| Wear belongs on edges and touched areas | sound | Common across independent texturing sources |
| Trim sheets should carry as little detail as possible | partly | One writer's way to hide density differences; over-detail is a risk, not a rule |

## Not seen
- No numeric texel-density target was found in a source; choose one by testing at the gameplay camera.
- Texturing sources were read as search summaries only.

## Agent instructions
1. Check scale before lighting or materials work.
2. Judge detail from the gameplay camera, not from a close-up.
3. Add wear with a reason: who touches it, where water runs, where dirt collects.

## Check
With the checker view on, squares are about the same size across the scene, and a player-height figure next to doors, chairs and cars looks right.

## Sources
- https://blenderartists.org/t/how-to-make-a-3d-model-more-realistic/1331638.md (Blender forum, search summary seen on 2026-12-27)
- https://www.willgibbons.com/realistic-rendering/ (artist blog, search result seen on 2026-12-27)
- https://polycount.com/discussion/179464/survival-horror-realistic-environment-detail (artist forum, search result seen on 2026-12-27)
- https://medium.com/@legacykraft/trim-sheet-detailed-breakdown-bd35c78d16c3 (trim sheet write-up, search result seen on 2026-12-27)
- https://about.my.games/blog/397-trim-sheets-tilemaps-and-terrain-how-we-remaster-game-maps (studio blog, search result seen on 2026-12-27)
- https://advances.realtimerendering.com/other/2016/naughty_dog/index.html (Uncharted 4 material, search result seen on 2026-12-27)
