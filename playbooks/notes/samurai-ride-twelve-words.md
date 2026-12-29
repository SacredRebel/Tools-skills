---
name: samurai-ride-twelve-words
title: Twelve words that turn a block horse ride into a film scene
description: The twelve graphics words from a samurai horse-ride video, what each one changed on screen, and how to add each in Three.js.
status: documented
captured: 2026-12-28
---
# Twelve words that turn a block horse ride into a film scene

## Summary
A creator takes one blocky horse ride and adds twelve named graphics techniques one at a time, keeping the same track and camera. The result reads like a sunset film shot. The words are useful because each one can be asked for, switched on and checked by itself. The words below were read from the on-screen titles of the video.

## When to use
- A riding, racing or third-person game looks like cubes on a flat lawn.
- You want a ranch or riding scene to feel cinematic.

## The working system
1. **Lock the shot**: keep one camera, one track and one character while you upgrade.
2. **Add one word**: build only that technique, with a switch to turn it off.
3. **Compare**: screenshot before and after from the same spot.
4. **Measure**: note the frame time on the weakest target device.
5. **Keep or drop**: keep it only if the change is visible and affordable.

### How to build it
| Item | How | What to tell the agent |
|---|---|---|
| 1. Procedural grass | instanced blades placed by code, thinner with distance | grow grass blades along the track, fewer far away |
| 2. Wind field | one noise function read by grass, leaves, banners and mane | one shared wind drives everything that can move |
| 3. PBR materials | colour, normal, roughness and metalness maps | make metal, wood, cloth and leather each react to light differently |
| 4. Cascaded shadows | split the sun shadow into near and far maps | the horse casts a crisp shadow and distant buildings still have one |
| 5. Translucent leaves | add backlight to leaf shaders when the sun is behind | maple leaves glow where the low sun comes through |
| 6. Particle petals | small cards drifting around the camera | leaves and petals fill the air near the rider |
| 7. Cloth simulation | points joined by springs, or a vertex wave for far flags | the banner folds and lags behind the horse |
| 8. Screen space reflections | or a planar mirror on a flat road | the wet road reflects rider, lanterns and sky |
| 9. Volumetric fog | height fog first, raymarched fog only on strong devices | push the temple far back with haze |
| 10. Rim light | a light from behind or a fresnel edge term in the shader | draw a bright edge around the rider so it stands out from fog |
| 11. Motion blur | blur the background by speed, keep the rider sharp | speed up the ground without smearing the hero |
| 12. Filmic tone mapping | AgX or ACES, then a gentle grade | warm sunset colours with no clipped whites |

## Tools
- `ck42bb-procedural-grass-threejs` grass.
- `strandedkitty-three-csm` cascaded shadows.
- `0beqz-screen-space-reflections` wet road reflections.
- `0beqz-realism-effects` motion blur.
- `pmndrs-postprocessing` merged effect passes.
- `higgsfield-ai` the service the video uses to make 3D assets.
- `epidemic-sound` the sound library the video uses for gallop, sword and wind.

## Claims
| Claim | Verdict | Why |
|---|---|---|
| A game that looks like cubes on a lawn is probably missing these twelve words | partly | The words do name real upgrades, but shapes, art direction and camera matter too. |
| The video shows a finished game | misleading | The creator's own post says it is a 3D render. |
| Assets can be made through an MCP connector and placed in the game by the agent | unverifiable | Shown on screen; not tried. |

## Not seen
- The prompts and links sent to people who follow and comment were not collected.
- The audio was not transcribed; the words come from on-screen text.
- The How column is my own implementation advice, not the creator's code.

## Agent instructions
1. Ask which device must run smoothly before adding anything.
2. Use a fake first on phones: blob shadow, height fog, mirrored road, vertex-wave flags.
3. Add words in the order above, one switch each, with a screenshot pair.
4. Never let an effect change speed, controls or rules.

## Check
All twelve have a switch, each change is visible in a before-and-after pair, and the weakest target device holds its frame time with its preset.

## Sources
- https://www.threads.com/@leohartman.ai/post/Dhgog5SDv11 (video frames read on 2026-12-28)
