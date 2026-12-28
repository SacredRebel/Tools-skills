---
name: realism-performance-budgets
title: Frame budgets and cheap tricks for weak hardware
description: Starting budgets for draw calls, textures, shadows and post, plus faked effects that cost little.
status: documented
captured: 2026-12-27
---
# Frame budgets and cheap tricks for weak hardware

## Summary
On a machine without a graphics card the cost is mostly pixels and full-screen passes. Spend on things computed once (baked light, good textures) and fake the rest.

## When to use
- Adding any realism feature to a browser game.
- The fan spins up or frames drop.

## The working system
1. **Set a target**: a frame time on the weakest device, shown on screen.
2. **Cap pixels**: limit device pixel ratio; go down to 1 on integrated graphics.
3. **Cut draw calls**: instance repeats, merge statics; about 100 on mobile.
4. **Cheap shadows**: one shadow light, baked or blob contact shadows, stop updating static shadow maps.
5. **Trim post**: half resolution effects, each one switchable.
6. **Fake it**: baked glow cards, mirrored geometry, animated textures, scrolling noise.
7. **Adapt**: lower quality automatically, without flapping.

### How to build it
| Item | How | What to tell the agent |
|---|---|---|
| Textures | 2048 or less; one 4096 RGBA with mips is about 85 MiB | report total texture memory and compress to KTX2 |
| Lights | 3 or fewer dynamic; a point light shadow renders the scene six times | do not add point light shadows without asking |
| Shadow maps | 512 to 1024 mobile, 1024 to 2048 desktop | use the smallest map that looks acceptable |
| Character shadow | a soft dark blob under the feet | use a blob shadow for characters on low settings |
| Static scene | render only when something changes | use frameloop demand for menus and viewers |
| Quality tiers | drei PerformanceMonitor | add low, medium and high presets with automatic step-down |

## Tools
- `utsubo-threejs-100-tips` the budget numbers.
- `codrops-efficient-threejs-scenes` optimisation tutorial.
- `webdev-slow-roads-case-study` a large world in the browser.
- `80lv-cheap-visual-tricks` faked effects.
- `pmndrs-drei` performance monitor, instances and contact shadows.
- `strandedkitty-three-csm` cascaded shadows when the sun must cover a large area.
- `donmccurdy-gltf-transform` asset compression.

## Claims
| Claim | Verdict | Why |
|---|---|---|
| Keep draw calls near 100 | partly | Repeated by several guides, some likely copying each other; desktop can take far more |
| GPU fill, not JavaScript, is often what heats a laptop | partly | One developer's report; matches the general cost model |
| Baked lighting is nearly free at run time | sound | Forum experts, engine guides and shipped mobile demos |
| Faked effects are normal in shipped games | sound | Developer thread examples and Unity's mobile guidance |
| WebGPU makes a weak machine fast | unverifiable | No benchmark on integrated graphics was found |

## Not seen
- No benchmark for the owner's exact hardware; measure it.
- Advice to drop pixel ratio to 1 on integrated graphics is my inference; the source says cap at 2.
- Screen-space GI, path tracing and volumetrics are heavy; that is general knowledge, not tested here.

## Agent instructions
1. Measure before and after every effect.
2. State whether each feature is cheap or heavy on integrated graphics.
3. Prefer baked or faked versions first.

## Check
The frame-time readout stays inside the target on the weakest device during the busiest moment, with the chosen preset.

## Sources
- https://www.utsubo.com/blog/threejs-best-practices-100-tips (studio tips, read on 2026-12-27)
- https://80.lv/articles/game-dev-shared-cheap-visual-tricks-behind-various-games (trick roundup, search summary seen on 2026-12-27)
- https://docs.unity3d.com/520/Documentation/Manual/MobileOptimizationGraphicsMethods.html (Unity mobile methods, search summary seen on 2026-12-27)
- https://discourse.threejs.org/t/slug-thug-a-browser-game-whose-3d-parts-run-on-three-js/96683 (developer report on GPU fill, search summary seen on 2026-12-27)
