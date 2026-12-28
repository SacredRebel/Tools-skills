---
name: 3d-realism-keyword-ladder
title: Make a generated 3D scene real one named technique at a time
description: Replace vague requests such as make it realistic with named rendering techniques, switched on one by one in the same scene and compared.
status: documented
captured: 2026-12-27
---
# The 3D realism keyword ladder

## Summary
Vague adjectives give an agent nothing to act on; the name of a technique does. Keep one scene and one camera, add one word, look, and keep it only if it earns its cost. The method and words come from four reels showing three.js games and scenes.

## When to use
- An agent's 3D scene looks flat, plastic or like a toy.
- You want a before-and-after showpiece where each upgrade is visible.

## The working system
1. **Block it out**: build the scene plainly with a fixed camera and a frame-rate readout.
2. **Surfaces**: procedural noise and textures, PBR materials, roughness, normal maps, displacement, greebles, alpha masking, subsurface scattering.
3. **Light**: HDRI sky, soft shadows (PCSS), ambient occlusion (GTAO), planar reflection, volumetric light, emissive with bloom.
4. **Water and air**: Gerstner waves, buoyancy, Jacobian foam, depth absorption, flow maps, raymarched clouds, atmosphere, nebula, particles, fractal lightning.
5. **Motion and structure**: cloth simulation, inverse kinematics, Voronoi fracture, fractal trees, GPU instancing.
6. **Finish**: motion blur, plasma exhaust or other effects, colour grade.
7. **Compare and prune**: toggle each switch, keep what changes the picture, note what it costs.

### What each word changes
| Word | What it does |
|---|---|
| Gerstner waves | rolling ocean shape instead of a flat sheet |
| Jacobian foam | foam where the water surface folds |
| Depth absorption | shallow water looks clear, deep water dark |
| Greebles | small panels and vents that give machines scale |
| Subsurface scattering | light passing into snow, skin or leaves |
| Alpha masking | leaf shapes cut from flat cards |
| Voronoi fracture | objects break into irregular pieces |
| Inverse kinematics | limbs reach for a target |
| GPU instancing | many copies drawn cheaply |

## Tools
- `cloudai-x-threejs-skills` for Three.js implementation guidance.
- `ahujasid-blender-mcp` when assets are built in Blender.

## Claims
| Claim | Verdict | Why |
|---|---|---|
| Asking to make it look real does not help much | partly | A model may still improve a scene, but it cannot be checked the way a named technique can. |
| Only the words changed between the flat and the finished version | unverifiable | One reel says so; its prompts and code were not available. |

## Not seen
- The full prompts are behind comment prompts and were not collected.
- All twelve words of the space reel were later read and are in [space-race-twelve-words](space-race-twelve-words.html).

## Agent instructions
1. Ask what the scene must show and which device it must run smoothly on.
2. Add one technique per step with a switch for each; keep the camera fixed.
3. Screenshot before and after every step and report the frame-rate cost.
4. Drop any technique that cannot be seen at the chosen camera distance.
5. Respect reduced-motion settings and offer a low-quality mode.

## Check
The owner can toggle each technique, the difference is visible, and the target device holds a smooth frame rate with the chosen set.

## Sources
- https://www.instagram.com/reel/DhbFapateJF/ (snow rally, holcdenis)
- https://www.instagram.com/reel/DhW7PdXTx3u/ (pirate chase, ali.builds.things)
- https://www.instagram.com/reel/DhcADdhgt-P/ (space race, xv.council)
- https://www.instagram.com/reel/DhPKVtHNrFF/ (jungle cabin, twentyai.xyz)
