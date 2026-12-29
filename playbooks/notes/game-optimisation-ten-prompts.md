---
name: game-optimisation-ten-prompts
title: Ten fixes for a game that stutters with many enemies
description: Ten performance prompts from a horde-game video, the symptom each fixes, and how each applies to a Three.js browser game.
status: documented
captured: 2026-12-29
---
# Ten fixes for a game that stutters with many enemies

## Summary
A creator lists ten optimisation requests to give an AI coding agent, learned on a game with large crowds. The video is tagged for the Godot engine, but every idea also exists for browser games. The creator's closing advice is to ask for frame time before and after each change.

## When to use
- Frame rate drops when crowds, shots or effects appear.
- The game freezes briefly the first time something new shows up.

## The working system
1. **Measure**: record frame time in the worst scene.
2. **Match**: pick the fix whose symptom you see.
3. **Apply one**: change one thing.
4. **Measure again**: keep it only if the worst frames improve.

### The ten
| Symptom | Fix | Three.js note |
|---|---|---|
| Fast bullets pass through | continuous collision along the whole path | Rapier supports it on bodies; or raycast from last to new position |
| Too many sounds at once | cap voices, stop the oldest, mute distant ones | a small pool of audio sources |
| Freeze on first use of an effect | precompile shaders behind the loading screen | renderer.compileAsync |
| Spikes when enemies spawn | create them while loading and reuse | object pool |
| Too many triangles far away | lighter meshes at distance | THREE.LOD or per-instance LOD |
| Many path searches | one shared flow field to the player | a grid computed once per update |
| Everyone checks everyone | spatial grid, check nearby cells only | a hash keyed by cell |
| Unseen enemies drawn | frustum cull each one | three.js culls whole objects; instanced groups need per-instance culling |
| Hidden things drawn | occlusion culling | not built into the WebGL renderer |
| Thousands of skinned bodies | bake far animation to a vertex animation texture, one batch | keep real bones for the nearest few |

### In the Lemuria game (searched at commit cbe6fa8, not run)
| Fix | Found in code |
|---|---|
| Distance detail levels | yes (`avatar-pack/person-body.ts`) |
| Instanced drawing | yes, in nature and land |
| Shader precompile | used in places (`worlds/living-earth/kit/Life.tsx` and two other worlds) |
| Slower updates out of view | yes, for people |
| Spatial grid, flow field, occlusion culling, vertex animation textures | not found |
| Voice cap, object pooling, continuous collision | not checked properly |

## Tools
- `agargaro-instanced-mesh` instancing with per-instance culling, detail levels and skinning.
- `gkjohnson-three-mesh-bvh` fast raycasts.
- `dimforge-rapier` continuous collision detection.
- `zeux-meshoptimizer` makes the lighter meshes.
- `utsuboco-r3f-perf` frame-time readout for React Three Fiber.

## Claims
| Claim | Verdict | Why |
|---|---|---|
| These ten changes reduce cost in crowd scenes | partly | They are established methods, but each helps only if it targets the actual bottleneck. |
| The lessons came from 58 billion AI tokens on one game | unverifiable | The creator's own count; not checkable. |

## Not seen
- The audio was not transcribed.
- The creator's game code was not available.
- The Three.js column is my own advice.

## Agent instructions
1. Do not add any of these without a measured problem.
2. For a multiplayer world with crowds, start with a spatial grid and voice cap, which are cheap.
3. Use vertex animation textures only when hundreds of animated bodies are on screen.
4. Report worst-frame time, not average, before and after.

## Check
Each change has a before and after frame time from the same scene on the weakest target device.

## Sources
- https://www.instagram.com/reel/Dhh2F0ENG2l/ (caption and frames read on 2026-12-29)
