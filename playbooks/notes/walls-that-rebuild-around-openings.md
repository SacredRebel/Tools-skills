---
name: walls-that-rebuild-around-openings
title: Walls that rebuild around a window
description: How a building game regenerates stonework around openings, and how to use the idea in a property walkthrough or floor-plan editor.
status: documented
captured: 2027-01-02
---
# Walls that rebuild around a window

## Summary
A reel about the game Understone shows a window being placed and the stones re-forming around it. The on-screen captions say the stonework is procedurally generated following masonry patterns, including at corners, with wood, stone and brick for now. The method below is our own suggestion for reproducing it; the reel does not show code.

## When to use
- A property viewer where a client moves a window or door and sees the wall stay believable.
- Lemuria building tools.

## The working system
1. **Store walls as data**: A wall is a line with a height, thickness, material and a list of openings.
2. **Cut first**: Subtract each opening from the wall outline.
3. **Lay courses**: Fill row by row, offset every other row, and trim pieces at openings and ends.
4. **Frame the opening**: Add a lintel, or wedge stones round an arch, and a sill.
5. **Join corners**: Alternate which wall's block runs through at each course.
6. **Rebuild on change**: Recompute only the wall that changed, and draw repeated blocks with instancing.

## Tools
| Job | Start with |
|---|---|
| Cut openings in three.js | `gkjohnson-three-bvh-csg` |
| Browser BIM walls and openings | `thatopen-engine-components` |
| Blender blocking-out | `ranjian0-building-tools`, `durman-buildingnodes` |
| Floor plan editing | `pascal-editor`, `furnishup-blueprint3d` |

## Claims
| Claim | Verdict | Why |
|---|---|---|
| Stonework follows real masonry patterns around corners | unverifiable | The maker's statement in the reel; the game was not played. |
| A generated wall is structurally correct | misleading | It is a visual pattern, not an engineering check. |

## Not seen
- The game's code and any spoken audio.
- Paid Blender brick add-ons found in search were not added.

## Agent instructions
- Build one straight wall with one window first, then corners, then arches.
- For Gabriel Immo, label generated masonry as illustration, not as a survey of the real building.

## Check
Moving a window leaves no block crossing the opening and no gap beside it.

## Sources
- https://www.instagram.com/reel/Dhqerl9qgFF/
