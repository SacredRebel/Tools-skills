---
name: lighting-and-colour-rules
title: Lighting and colour rules with starting numbers
description: Rules and starting values for base colour, metalness, sun, sky, tone mapping and baking.
status: documented
captured: 2026-12-27
---
# Lighting and colour rules with starting numbers

## Summary
Keep material values inside what real surfaces do, light with a sky plus one sun, let the sun be warm and the fill cool, work in linear and tone map once at the end, and bake whatever does not move.

## When to use
- Choosing colours for materials or setting up a sun and sky.
- Targeting a machine with a weak graphics chip.

## The working system
1. **Base colour in real ranges**: Epic's linear values: charcoal and fresh asphalt 0.02, worn asphalt 0.08, soil 0.13, grass 0.21, desert sand 0.36, fresh concrete 0.51, fresh snow 0.81.
2. **Metalness is 0 or 1**: in-between values only for a deliberate transition such as dust on metal.
3. **Sky fills, sun shapes**: environment map for fill and reflections, one directional light for shadows.
4. **Warm against cool**: warm sun, cooler sky-lit shadows; shadows are not plain black.
5. **One tone map at the end**: keep passes linear, then tone map and convert to sRGB.
6. **Bake the static**: lightmaps or baked AO from Blender on a second UV set.

### How to build it
| Item | How | What to tell the agent |
|---|---|---|
| Noon sun (Godot numbers, one user) | colour 1.0, 0.96, 0.89; energy 1.0; thin fog 0.01 | start noon with a slightly warm white sun and very light fog |
| Morning sun (same user) | low angle, energy 0.5, denser fog 0.03 | for morning lower the sun, dim it and thicken the haze |
| Tone mapper | ACES for punch, AgX to keep hue in highlights, Khronos Neutral to keep product colours | show all three on one shot |
| Brightness units | Three.js r155 and later uses physical light falloff | if an old scene turned dark after upgrading, raise intensities, do not add ambient |
| Baking | Cycles bake, load as lightMap or aoMap; glTF carries AO but not lightmaps | bake lighting for everything that never moves and load the lightmap with its own UV set |

## Tools
- `epic-pbr-materials-docs` measured base colour table.
- `adobe-pbr-guide-part-2` texture value checks.
- `ambientcg` free PBR textures.
- `poly-haven` free HDRIs.
- `godot-forum-realistic-lighting` time-of-day presets.
- `gkjohnson-three-gpu-pathtracer` a ground-truth image to compare against (heavy, needs a GPU).
- `hargreaves-yellow-light-blue-shadows` why warm light and cool shadow.

## Claims
| Claim | Verdict | Why |
|---|---|---|
| Real base colours never reach pure black or pure white | sound | Epic, Adobe (about 30 to 240 sRGB) and community charts agree on the shape, not the exact ends |
| Non-metals below 0.2 are too dark | misleading | Unity says this for painted surfaces; Epic measures asphalt and soil well below it |
| Metalness should be binary | sound | Epic guidance, consistent with PBR practice |
| Warm key with cool shadows looks natural outdoors | sound | Repeated by several independent lighting writers |
| AgX is the best tone mapper | partly | Keeps hue better per Godot docs but costs more there; taste differs |
| Baking is required for archviz-level interiors in Three.js | partly | Stated by drcmda and others; screen-space or path-traced GI can get close on a strong GPU |
| The Godot numbers are correct values | unverifiable | One person's preference, stated as a starting point |

## Not seen
- The albedo table and Adobe values were read as search summaries, not on the pages.
- That weak hardware should always prefer baking is my inference from the costs involved.

## Agent instructions
1. Clamp base colours to the measured range unless the art direction says otherwise.
2. Use one sun with shadows; extra lights need a reason.
3. Never apply tone mapping twice (renderer and post pass).
4. Bake static lighting before reaching for real-time GI.

## Check
No channel is clipped flat in the sky or crushed to zero in shadows, a white wall and a black tyre both keep detail, and metals show the surroundings.

## Sources
- https://dev.epicgames.com/documentation/unreal-engine/physically-based-materials-in-unreal-engine (base colour table, search summary seen on 2026-12-27)
- https://www.adobe.com/learn/substance-3d-designer/web/the-pbr-guide-part-2 (PBR guide, search summary seen on 2026-12-27)
- https://docs.unity3d.com/Manual/StandardShaderMaterialCharts.html (Unity value chart, search result seen on 2026-12-27)
- https://forum.godotengine.org/t/tutorial-realistic-lighting-in-godot-4/87219 (forum tutorial, read on 2026-12-27)
- https://docs.godotengine.org/en/stable/tutorials/3d/environment_and_post_processing.html (Godot docs, search summary seen on 2026-12-27)
- https://discourse.threejs.org/t/how-to-get-photorrealism-light-shadows-in-three-js/28874 (forum thread, read on 2026-12-27)
- https://discourse.threejs.org/t/apply-uv-coordinates-and-lightmaps-baked-from-blender-to-mesh/63910 (lightmap thread, search summary seen on 2026-12-27)
- https://www.shawnhargreaves.com/blog/yellow-light-and-blue-shadows.html (blog, search result seen on 2026-12-27)
