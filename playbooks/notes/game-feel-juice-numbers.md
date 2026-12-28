---
name: game-feel-juice-numbers
title: Game feel: starting numbers for impacts, camera and sound
description: An ordered set of feedback layers with starting values that make actions in a game feel physical.
status: documented
captured: 2026-12-27
---
# Game feel: starting numbers for impacts, camera and sound

## Summary
A game reads as more real when actions answer back through sound, flash, particles, shake and a short freeze. The values below are the juice skill's starting points, to be tuned by playing.

## When to use
- Hits, landings, pickups or crashes feel weightless.
- Graphics improved but the game still feels like a demo.

## The working system
1. **Sound first**: vary pitch about 8% per play and raise it about 5% per combo step.
2. **Hit flash**: struck object white for 60 to 100 ms.
3. **Particles**: 12 to 24 pieces thrown along the impact direction.
4. **Screen shake**: offset is maximum times trauma squared, driven by smooth noise, with a little roll.
5. **Hitstop**: freeze the simulation 40 to 90 ms, keep rendering, never stack.
6. **Squash and stretch**: 25 to 35% on impact, keeping volume.
7. **Camera kick and easing**: small punch toward the force; overshoot on the way in, accelerate on the way out.
8. **Slow motion**: 0.15 to 0.3 speed for about a second, only for the decisive blow.

### How to build it
| Item | How | What to tell the agent |
|---|---|---|
| Switches | one toggle per layer | let me turn each layer on and off to compare |
| Scale by event | tie trauma and freeze length to impact speed | small hits small, big hits big |
| HUD | render outside the shaking camera | the interface must not shake |
| Accessibility | honour prefers-reduced-motion, add shake and flash strength settings | add the settings in the same change |
| Realistic look | prefer subtle shake, dust and sound over cartoon squash on photoreal characters | tune to the art style |

## Tools
- `ch3aly-jpg-juice` skill and library with these values.
- `theclancyjack-juice-it` event-by-event audit with switches.
- `gamedev-skills-game-feel` trauma shake, hit-stop, knockback.
- `sharathravi88-game-feel-skills` coyote time, jump buffer, camera dead zone.
- `m4bwav-game-juice` when juice turns into noise.
- `alchemist0823-three-quarks` particle effects in Three.js.

## Claims
| Claim | Verdict | Why |
|---|---|---|
| These layers make impacts feel stronger | sound | They are standard game-feel practice repeated across several independent skills. |
| The exact numbers are optimal | unverifiable | They are one author's starting points from a new repo. |

## Not seen
- The library was not run. The line about photoreal styles is my advice.

## Agent instructions
1. List every player-visible event and give each a response before coding.
2. Change no game rules.
3. Add layers in the order above and compare with the switches.

## Check
With all switches off the game plays exactly as before; with them on, a fresh tester can tell which hit was harder without reading numbers.

## Sources
- https://github.com/ch3aly-jpg/juice (layers and values, read on 2026-12-27)
- https://github.com/theclancyjack/juice-it (workflow and limits, read on 2026-12-27)
