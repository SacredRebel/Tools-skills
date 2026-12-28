---
name: destruction-particles-and-physics
title: Destruction, particles and physical feel
description: How to make impacts, breakage, smoke and debris convincing without simulating everything.
status: documented
captured: 2026-12-27
---
# Destruction, particles and physical feel

## Summary
An impact feels real when several small responses happen in the same moment: sound, particles, debris, a mark on the surface and a camera kick. Most of this can be faked with pooled objects.

## When to use
- Shooting, smashing, driving or melee that feels hollow.
- Physics objects that jitter or tank the frame rate.

## The working system
1. **Physics base**: Rapier or Jolt with a fixed time step and simple colliders.
2. **Pre-fracture**: break meshes at load time and swap them in on hit.
3. **Layered impact**: sound, flash, dust, chips, decal, shake.
4. **Budget**: pool particles and debris; put resting bodies to sleep and remove old ones.

### How to build it
| Item | How | What to tell the agent |
|---|---|---|
| Colliders | boxes, capsules and convex hulls, not render meshes | simple colliders only |
| Fracture | three-pinata pieces prepared before the hit | cap the live fragment count |
| Holes | boolean subtraction | only on a few key walls |
| Debris | instanced mesh fed by the physics transforms | no new objects per hit |
| Smoke and sparks | pooled sprites, soft edges, additive for sparks only | few large soft sprites cost fill rate, keep them short |
| Trails | mesh lines | tracers and tyre trails |
| GPU destruction (heavy) | WebGPU rigid-body solver | showpiece only, strong GPU |

## Tools
- `dimforge-rapier` physics.
- `react-three-rapier` physics in R3F.
- `jrouwe-joltphysics-js` heavier-duty physics.
- `dgreenheck-three-pinata` fracture and slice.
- `gkjohnson-three-bvh-csg` holes and cuts.
- `adriisuizo-breakable-js` GPU destruction.
- `cyberdreadx-last-stop-motel` worker physics breakage example.
- `alchemist0823-three-quarks` particle effects.
- `fand-vfx-js` effects on web elements.
- `pmndrs-meshline` trails.
- `cabbibo-glsl-curl-noise` swirling motion.
- `threejs-example-physics-rapier-vehicle-controller` vehicle source.

## Claims
| Claim | Verdict | Why |
|---|---|---|
| Browser destruction can be physically realistic | partly | The demos seen use approximate Voronoi fracture, not stress simulation. |
| Layered feedback matters more than simulation accuracy | partly | Common game-design practice; I did not fetch a study. |

## Not seen
- No demo was run, so frame costs are unknown.
- The layered-impact recipe and collider advice are my own knowledge.

## Agent instructions
1. Build one complete impact before adding more effects.
2. Set hard caps for particles, fragments and decals.
3. Run physics in a worker if the frame time spikes.
4. Give a reduced-effects setting.

## Check
Each hit has visible and audible response within one frame or two, frame rate recovers after many hits, and nothing jitters at rest.

## Sources
- https://github.com/dgreenheck/three-pinata (library repository, seen on 2026-12-27)
- https://github.com/AdriiSuizo/breakable.js (library repository, seen on 2026-12-27)
- https://github.com/cyberdreadx/last-stop-motel (demo repository, seen on 2026-12-27)
