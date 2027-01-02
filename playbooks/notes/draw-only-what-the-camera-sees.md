---
name: draw-only-what-the-camera-sees
title: Draw only what the camera sees
description: Frustum culling shown from above, and how to apply it in a browser game.
status: documented
captured: 2027-01-02
---
# Draw only what the camera sees

## Summary
A reel by kpeezybuilds shows a street from the player's view above a top-down view where only what lies inside the camera's wedge is drawn. A commenter notes the technique is old and standard.

## When to use
- A scene that slows down as it grows.
- Explaining performance work to a client.

## The working system
1. **Measure**: Record frame time and draw calls first.
2. **Bound objects**: Give each mesh a bounding box or sphere.
3. **Cull**: Skip what is outside the view; three.js does this per object by default.
4. **Split big meshes**: Cut the world into chunks so culling can drop parts.
5. **Then hide the hidden**: Add occlusion, distance detail levels and instancing only where measurements call for it.

## Tools
| Job | Start with |
|---|---|
| Faster ray and shape tests | `gkjohnson-three-mesh-bvh` |
| Lighter meshes | `zeux-meshoptimizer` |

## Claims
| Claim | Verdict | Why |
|---|---|---|
| The city exists only while you look | partly | Things out of view are not drawn, but game state and memory still exist. |
| This is new | misleading | View culling has been standard in 3D games for decades. |

## Not seen
- The creator's engine settings and code.

## Agent instructions
- In Lemuria, keep server state independent of what is drawn.
- Report before and after frame times, not impressions.

## Check
Turning the camera away from a dense area lowers draw calls and nothing pops in late.

## Sources
- https://www.instagram.com/reel/DhqHZ7ogR5y/
