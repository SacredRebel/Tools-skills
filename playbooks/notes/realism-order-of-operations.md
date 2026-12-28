---
name: realism-order-of-operations
title: The order to work in when making a game look real
description: A staged realism pass for a browser 3D game, from reference and scale through light, materials and detail to post effects.
status: documented
captured: 2026-12-27
---
# The order to work in when making a game look real

## Summary
Practitioner advice agrees more on the ingredients than on a fixed order. The order below follows Unity's guide (assets and render settings, then lighting, then modelling and shading, then post) and three.js forum advice that colour space, tone mapping and environment light come before anything fancy. The exact staging is a synthesis, not a single source's recipe.

## When to use
- A scene looks flat and there is a temptation to add effects first.
- Planning an agent's work so each change can be judged on its own.

## The working system
1. **Reference and scale**: collect two or three real photos of the target, set 1 unit = 1 metre, place a 1.8 m figure and fix the gameplay camera.
2. **Colour pipeline**: sRGB for colour textures, linear for data maps, one tone mapper, exposure set.
3. **Environment light**: an HDRI (or generated room) as the scene environment.
4. **Key light and shadows**: one sun matched to the HDRI's bright spot, plus contact shadows.
5. **Materials**: PBR values in believable ranges, with roughness variation.
6. **Contact and bounce**: ambient occlusion, baked where the scene is static.
7. **Geometry and detail**: bevels, better models, decals, scatter, wear.
8. **Atmosphere**: distance fog and sky that match the sun.
9. **Post effects**: antialiasing, mild bloom, grade. Last, each with a switch.
10. **Motion and sound**: camera smoothing, animation blends, impacts, ambience.

### How to build it
| Item | How | What to tell the agent |
|---|---|---|
| Fixed shot | a saved camera and a screenshot per stage | make a fixed camera I can screenshot before and after every step |
| Switches | a small debug panel with one toggle per stage | give each improvement its own on/off toggle and a frame-time readout |
| Lighting first | grey-material view to judge light alone | add a debug mode that makes every surface mid grey so I can judge the lighting |
| Stop rule | keep a change only if visible and still smooth | remove anything I cannot see in the before/after or that breaks the frame budget |

## Tools
- `unity-believable-visuals-guide` the vendor ordering this is based on.
- `discourse-threejs-mini-tutorial-look-good` the basics that are most often skipped.
- `poly-haven` free HDRIs, textures and models.
- `pmndrs-leva` toggles and sliders for React scenes.
- `pmndrs-postprocessing` the last-stage effects.

## Claims
| Claim | Verdict | Why |
|---|---|---|
| Colour space, tone mapping and environment light are the first things to fix | sound | Repeated independently: several forum posters, drcmda's tutorial, more than one blog |
| Lighting matters more than polygon count | partly | Widely repeated (forums, Steam, render studios) but it is opinion; bad silhouettes still show |
| Set render settings and lighting strategy before modelling and shading | partly | One vendor guide, written for an old Unity pipeline |
| There is one correct order | misleading | Sources order the steps differently and treat light, scale and material as interdependent |

## Not seen
- Reddit refused access to the search and fetch tools, so no Reddit thread is used.
- The ten-stage order is my own synthesis.
- The Unity child pages were not opened, only the section list.

## Agent instructions
1. Do the stages in order and do not start post effects before stages 2 to 4 are done.
2. Change one stage at a time, then screenshot the same camera.
3. Report frame time and draw calls with each screenshot.
4. Ask for a reference image if none was given.

## Check
Side by side with the reference photo at the same framing: light direction, shadow softness, brightness of ground against sky, and object size against the figure all match, and each toggle makes a visible difference.

## Sources
- https://docs.unity3d.com/2020.2/Documentation/Manual/BestPracticeMakingBelievableVisuals.html (Unity guide index, read on 2026-12-27)
- https://discourse.threejs.org/t/mini-tutorial-on-making-threejs-look-good-realistic/47989 (forum tutorial, read on 2026-12-27)
- https://discourse.threejs.org/t/how-to-get-photorrealism-light-shadows-in-three-js/28874 (forum thread, read on 2026-12-27)
- https://steamcommunity.com/app/2381520/discussions/0/3827539207872931564 (player discussion on lighting, search summary seen on 2026-12-27)
