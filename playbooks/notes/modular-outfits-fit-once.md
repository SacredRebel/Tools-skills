---
name: modular-outfits-fit-once
title: Swappable outfits without clipping
description: Fit each clothing item once on a shared body, hide the skin under it, and check every body and outfit combination by screenshot.
status: documented
captured: 2027-01-02
---
# Swappable outfits without clipping

## Summary
A reel by jc_able asks an AI to build swappable clothing for eight bodies and six outfits. The creator reports a first model finishing in 24 minutes with gaps and missing fingers, and another taking about 17 hours with no clipping they could see. The useful part is the pipeline.

## When to use
- A character creator with several body shapes.
- Auditing an agent's 3D asset work.

## The working system
1. **State the goal**: The prompt shown asks for a modular system where any accessory or clothing item fits every character without clipping.
2. **Gather bodies**: Load all characters and derive one average body.
3. **Fit once**: Fit every clothing item on that single body; the reel marks this the manual step, done by the agent.
4. **Transfer**: Carry the fit to each body shape.
5. **Hide covered skin**: Switch off body polygons under each garment so they cannot poke through.
6. **Photograph and fix**: Render every combination, look for poke-through and gaps, repair and repeat.

## Tools
| Job | Start with |
|---|---|
| Bodies and clothes fitting | `makehumancommunity-mpfb2`, `upliner-charmorph` |
| Outfits in Unity | `bdunderscore-modular-avatar` |

## Claims
| Claim | Verdict | Why |
|---|---|---|
| Hidden skin cannot poke through | sound | Removed polygons are not drawn; MakeHuman documents the same idea as delete groups. |
| About 17 hours gave a clipping-free result | unverifiable | The creator's account; no files to inspect, and motion poses were not all shown. |

## Not seen
- The creator's faster method, offered by comment, was not requested.
- Nothing was built or run.

## Agent instructions
- Keep one base topology for all bodies before fitting clothes.
- Test in walking, crouching and jumping poses, not only in the rest pose.

## Check
A grid of screenshots for all bodies and outfits in three poses shows no skin through cloth.

## Sources
- https://www.instagram.com/reel/DhobghgJGa9/
- https://static.makehumancommunity.org/assets/creatingassets/makeclothes/makeclothes_deletegroups.html
