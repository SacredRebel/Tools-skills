---
name: skin-eyes-and-hands-from-code
title: Skin, eyes and hands rendered from code
description: A list of eleven realism techniques shown on an imported face and hand, useful as a brief for character rendering.
status: documented
captured: 2027-01-02
---
# Skin, eyes and hands rendered from code

## Summary
A reel by chapter28.kr shows renders from its own engine, Dokkaebi, which it says Claude wrote in C++, CUDA and Python. The caption says the face and hand are existing models.

## When to use
- Planning close-up realism for a character or product film.
- Naming effects precisely when briefing an agent.

## The working system
1. **Start from a good model**: Import the mesh and its skin maps.
2. **Light through skin**: Add subsurface scattering and light passing through thin parts such as an ear.
3. **Eyes**: Make an iris that reacts to light.
4. **Fine detail**: Add fingerprint ridges, veins and melanin-based tone.
5. **Movement**: Rig joints and skin weights, then solve finger collisions.
6. **Cloth**: Simulate fabric in wind and render the shot.

## Tools
| Job | Start with |
|---|---|
| Browser cloth | `ig-shadow-walker-openclothsim` |
| Rendering in the browser | `mrdoob-three-js` |

## Claims
| Claim | Verdict | Why |
|---|---|---|
| Everything but the models was coded by Claude from a single prompt | unverifiable | The maker's statement; the engine and prompt are not public in the reel. |
| This runs in a web game | misleading | These are offline renders from a CUDA engine. |

## Not seen
- The Dokkaebi engine was not found or offered.

## Agent instructions
- Use the technique list as a checklist; pick two that matter at game camera distance.

## Check
Each effect can be switched off and on to show what it adds.

## Sources
- https://www.instagram.com/reel/DhkqAlIOrEF/
