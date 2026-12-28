---
name: why-it-looks-fake
title: Why a 3D scene looks fake, and the fix for each cause
description: A diagnosis list of the mistakes practitioners most often name when a render looks artificial.
status: documented
captured: 2026-12-27
---
# Why a 3D scene looks fake, and the fix for each cause

## Summary
The causes named again and again are flat or missing environment light, wrong colour handling, no contact darkening, razor edges and razor shadows, wrong scale, surfaces that are too clean or too uniform, and visible texture repetition. Most sources are about offline rendering; the causes carry over to real time.

## When to use
- Someone says the game "looks like plastic", "looks floating" or "looks like a toy".
- Reviewing a screenshot before adding any new feature.

## The working system
1. **Look at it grey**: swap all materials to mid grey; if it still looks flat the problem is light.
2. **Check colour handling**: texture colour spaces, normal map direction, tone mapper, exposure.
3. **Check contact**: every object must darken where it meets the ground.
4. **Check scale**: doors about 2 m, figure 1.8 m, texture features at real size.
5. **Check surfaces**: break up uniform roughness, sharp edges and repeats.
6. **Check extras**: turn all post effects off and re-add only those that help.

### How to build it
| Item | How | What to tell the agent |
|---|---|---|
| Plastic look | environment map, roughness maps | add an HDR environment and give each material its own roughness, never one value everywhere |
| Black metals | metals need something to reflect | set scene environment before judging any metal |
| Floating objects | contact shadows or ambient occlusion | ground every object with contact shadows or AO |
| Burnt or muddy | tone mapper and exposure | compare ACES, AgX and Neutral on the same shot and let me pick |
| Flat bumps or inside-out bumps | normal map green channel flipped, or wrong colour space | verify normal maps face the right way and are loaded as linear data |
| CG-sharp edges | small bevels | bevel hard edges so they catch a highlight |
| Obvious tiling | detail layer, rotation, decals | break texture repetition with a second noise layer and decals |

## Tools
- `discourse-threejs-render-comparison` a worked debugging case.
- `n8python-n8ao` ambient occlusion for Three.js.
- `pmndrs-drei` contact and accumulated shadow helpers.
- `threejs-manual-color-management` the colour rules.

## Claims
| Claim | Verdict | Why |
|---|---|---|
| Missing environment map makes PBR look flat and metals black | sound | Several independent guides and forum replies |
| Missing ambient occlusion makes objects float | sound | Several render studios and engine docs say it |
| Perfectly sharp edges read as fake | sound | Repeated across Blender and render sources |
| Wrong colour space on textures or a flipped normal map flattens a model | sound | Forum case where exactly this was the fix, plus the official manual |
| ACES is why it looks fake | partly | Reported clipping and contrast complaints, but other users and demos prefer ACES; it depends on exposure and scene |
| Environment lighting gives shadows too | misleading | Forum replies state image-based light casts no shadows; add a light or bake |
| Over-saturated colour reads as unreal | partly | A few render blogs, no numbers |

## Not seen
- Most cause lists come from archviz and product-render studios seen only as search summaries.
- The grey-material test is common practice; no single source was checked for it.

## Agent instructions
1. Name the suspected cause before changing anything.
2. Fix one cause, screenshot, compare.
3. Do not add bloom, grain or vignette to hide a lighting fault.

## Check
A viewer shown the screenshot for two seconds does not point at a floating object, a glowing or black surface, a repeated tile or a size that feels wrong.

## Sources
- https://discourse.threejs.org/t/photorealistic-render-comparison-why-does-three-js-look-so-bad/25617 (forum debugging thread, read on 2026-12-27)
- https://discourse.threejs.org/t/how-to-get-photorrealism-light-shadows-in-three-js/28874 (forum thread, read on 2026-12-27)
- https://www.360render.com/3d-rendering/why-your-3d-product-renders-look-fake-5-common-lighting-and-material-mistakes/ (studio blog, search summary seen on 2026-12-27)
- https://360archviz.com/rendering-guide/why-does-my-3d-render-look-fake-common-causes-of-the-cgi-look-and-how-studios-fix-them/ (studio blog, search summary seen on 2026-12-27)
- https://medium.com/@dthomas.cam/5-reasons-why-your-3d-renders-look-fake-5d20d8118023 (blog, search summary seen on 2026-12-27)
- https://threejs.org/manual/pages/color-management.html (official manual, search summary seen on 2026-12-27)
