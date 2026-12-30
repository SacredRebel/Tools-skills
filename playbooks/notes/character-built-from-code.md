---
name: character-built-from-code
title: A 3D character made from numbers in code
description: A reel shows an anime character with no model file; the open method behind it, what it costs, and what a browser game can borrow.
status: documented
captured: 2026-12-30
---
# A 3D character made from numbers in code

## Summary
TuanDev shows a dressed, walking anime character computed from tables of numbers, rewritten in the Blood language. The post says it started from Anime Pilot by Andrew DiZenzo, which is public and MIT. That repository includes a skill explaining the method for any engine, which is the part worth taking. TuanDev's own version was not found published.

## When to use
- You want an original stylised character you can change by editing numbers.
- You want variations (colours, hair length, clothes) without remodelling.
- You are tuning walk and run so feet match ground speed.

## The working system
1. **Get drawings**: flat front, side and back views, plus a head turnaround.
2. **Build the render loop**: one command that builds, photographs fixed views and overlays them on the drawing.
3. **Write measurements as tables**: every number has a name and the drawing it came from.
4. **Body first**: skeleton, then bare body, then clothes laid on or cut from it.
5. **Toon shader early**: flat colour, one shade tone, an outline, eyes drawn by the shader.
6. **Head, hair, clothes**: get the face accepted before the clothes.
7. **Movement**: a table per pace, then springs for hair and cloth.
8. **Check in the game**: its own light and camera, all round, up close, feet on the floor.

### Pace numbers from the original
| Pace | Metres a second | Seconds per two steps | Ground covered in two steps |
|---|---|---|---|
| Stroll | 0.75 | 1.24 | 0.93 m |
| Walk | 1.45 | 0.93 | 1.35 m |
| Trot | 3.0 | 0.74 | 2.22 m |
| Jog | 4.4 | 0.68 | 2.99 m |
| Run | 5.7 | 0.63 | 3.59 m |
| Sprint | 7.0 | 0.585 | 4.10 m |

These are for a character about her size. The last column is speed times time, added here: compare it with your own clips to find foot sliding.

### For a browser game
| Borrow | Leave |
|---|---|
| Render and overlay loop for checking any character | The full 253,000-triangle mesh, far too heavy for a crowd on a phone |
| Pace table as targets for walk and run | Clay Engine, unless you want to adopt a second engine |
| Toon shading and spring notes for hair and cloth | The reference pictures, which are not under MIT, and her design |

## Tools
- `andrewtdiz-anime-pilot`: the original character and its skill.
- `realtaki-animake`: a follow-on project for fitting characters to views.
- `anomalyco-blood`: the language TuanDev used. It is not needed for the method.

## Claims
| Claim | Verdict | Why |
|---|---|---|
| There is no 3D model file; the character is code | sound | The original says the same; its first run bakes a 15 MB model file from the code, and it also uses three small textures. |
| Changing a number changes her | sound | The original documents this, for example the coat hem. |
| The walk is only six numbers | misleading | The on-screen code shows many more settings for one walk, and the original has six paces with about thirty settings each. |
| Written in Blood | sound | Blood is a real pre-alpha language and the on-screen files match its style; TuanDev's code was not seen. |

## Not seen
- The picture itself: speech was transcribed and on-screen text read by text recognition, so the look of the character and the walk was not judged.
- TuanDev's repository; none was found.
- Part 2 on physics, announced but not part of this reel.
- Nothing was installed or run. Clay Engine's price and licence were not checked.

## Agent instructions
1. Read `.claude/skills/anime-character-in-code/SKILL.md` in the Anime Pilot repository and its `references/iterate.md` first.
2. In a three.js game, apply the method with headless browser screenshots; do not port the game to another engine.
3. Make the character the owner's own: new numbers, clothes, name and emblem, and no real person's likeness.
4. Set a triangle and frame-time budget from the game before building, and add lower-detail versions.
5. Ask the owner before adding a dependency or changing how movement feels.

## Check
Front, side and back renders overlay the owner's drawings, the character holds up from every angle and in the walk, and frame time on a phone preset stays within budget.

## Sources
- https://www.instagram.com/reel/DhhxQaniTaB/ (tuandevapp, seen 2026-12-30: caption, speech and on-screen text)
- https://github.com/andrewtdiz/anime-pilot (README, skill and pace table read 2026-12-30)
- https://github.com/anomalyco/blood (README and licence read 2026-12-30)
