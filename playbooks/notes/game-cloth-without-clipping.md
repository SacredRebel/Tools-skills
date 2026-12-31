---
name: game-cloth-without-clipping
title: Game cloth that does not pass through the body
description: What the NeDO cloth reel shows, what holds up, and how to test capes and robes in a browser game with open libraries.
status: documented
captured: 2026-12-31
---
# Game cloth that does not pass through the body

## Summary
NeDO is a small network that replaces the inner steps of a cloth solver, while a separate truncation step stops pass-through. It is research code. Two browser libraries are the practical place to start.

## When to use
- Capes, robes, skirts or coats in a three.js game.
- Judging claims that cloth clipping is solved.

## The working system
1. **Start simple**: put one cape on one character with a three.js cloth library.
2. **Add body colliders**: cover torso, legs and arms so cloth has something to rest on.
3. **Stress it**: run, jump, spin and teleport while watching for pass-through.
4. **Measure**: record frame time on the weakest target device.
5. **Set a fallback**: use bone animation or stiff cloth where the device or browser cannot cope.
6. **Compare the learned route**: try the WebGPU port only if the simple one fails the test.

## Tools
| Job | Start with |
|---|---|
| Browser cloth | `ig-shadow-walker-openclothsim` |
| Learned solver in the browser | `serdarozturk-three-drape` |
| Research code | `zhojyu-nedo`, `newton-physics-newton-neural` |

## Claims
| Claim | Verdict | Why |
|---|---|---|
| Two layered garments run at 65 FPS with no intersections | unverifiable | Reported by the authors on an RTX 4090; not tested here. |
| Training took 48 minutes | misleading | The project page says about 98 minutes. |
| Cloth clipping is solved | misleading | Small iteration budgets can fail on fast motion, and phones were not shown. |

## Not seen
- No code was installed or run.
- The reel's animations look like an explainer, not the paper's footage.

## Agent instructions
- Test on the target device before changing the game's cloth system.
- Ask before installing anything.

## Check
A character with a cape runs, jumps and spins for one minute at a steady frame rate with no visible pass-through.

## Sources
- https://www.instagram.com/reel/Dhaux5BCo01/
- https://zhoujingyu.com/nedo/
- https://github.com/zhojyu/nedo
- https://github.com/ig-shadow-walker/openClothSim
