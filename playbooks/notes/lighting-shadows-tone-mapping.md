---
name: lighting-shadows-tone-mapping
title: Lighting, shadows and tone mapping that look real
description: The order in which to add sky light, sun shadows, ambient occlusion, bounced light and tone mapping in a Three.js game, with what each costs.
status: documented
captured: 2026-12-27
---
# Lighting, shadows and tone mapping that look real

## Summary
Most of the gap between a flat scene and a believable one is light: an environment map, a tone mapper, one well-fitted sun shadow and something that darkens contact points. Screen-space GI, reflections and path tracing come later and cost much more.

## When to use
- A scene looks plastic, washed out or floating.
- A glTF export looks right in Blender and wrong in the browser.
- Before adding any post-processing effect.

## The working system
1. **Colour first**: sRGB output, colour textures tagged sRGB, data textures left linear, AgX or neutral tone mapping, exposure changed on the renderer and not by inflating lights.
2. **Sky light**: load an HDRI, prefilter it (PMREM) and set it as `scene.environment`.
3. **One sun**: a single directional shadow caster with a tight shadow camera; add normal bias only until acne goes. Use cascades (about 3-4) only for large moving scenes.
4. **Contact**: contact shadows or baked AO under objects; screen-space AO (N8AO or GTAO) if the budget allows.
5. **Bounced light**: bake lightmaps or light probes for static levels.
6. **Extras, strong GPU only**: SSGI, SSR, temporal anti-aliasing; path tracing for stills only.

### How to build it
| Item | How | What to tell the agent |
|---|---|---|
| Tone mapping (cheap) | `renderer.toneMapping = AgXToneMapping`; apply it last in the post chain | set AgX and tune exposure before touching any light |
| HDRI light (cheap) | 1k-2k HDRI through PMREMGenerator or drei Environment | light the scene from an HDRI, keep one sun on top |
| Blender match (cheap) | export cameras and punctual lights; sun lux divided by 683 or unitless export mode; same HDRI | compare a screenshot with the Blender render, change one setting at a time |
| Sun shadow (medium) | 512-1024 map on weak hardware, up to 2048 on desktop; tight near/far | one shadow light, tight bounds, no acne, no gap under feet |
| Static shadows (cheap) | turn off shadow auto-update when nothing moves | bake shadows for buildings and terrain |
| Ambient occlusion (medium) | N8AO in WebGL, GTAONode in WebGPU, half resolution | add half-resolution AO and report the frame cost |
| Probes and lightmaps (cheap at runtime) | bake once with a lightmap or probe baker | bake the indirect light of the static level |
| SSGI and SSR (heavy) | WebGPU post nodes followed by TRAA | put behind a high-quality switch, off by default |

## Tools
- `n8python-n8ao` ambient occlusion for WebGL.
- `pmndrs-drei` Environment, contact shadows and soft shadows helpers.
- `pmndrs-postprocessing` merged effect passes.
- `strandedkitty-three-csm` cascaded shadows on WebGL.
- `threejs-example-webgpu-shadowmap-csm` cascaded shadows on WebGPU.
- `threejs-example-webgpu-postprocessing-ao` GTAO source.
- `threejs-example-webgpu-postprocessing-ssgi` SSGI source.
- `threejs-example-webgpu-lightprobes` probe grid source.
- `pmndrs-react-three-lightmap` bake lightmaps in R3F.
- `hoodgail-three-gpu-baker` TSL lightmap baker.
- `pmndrs-gi` real-time diffuse GI, young.
- `gkjohnson-three-gpu-pathtracer` reference stills.
- `khronosgroup-tonemapping` reference tone mappers.
- `ben3d-aaa-lighting-pipeline` pass order with measured costs.
- `paprika3d-blender-match` Blender to three.js settings.
- `scottstts-threejs-awesome-graphics-agent-skills` shadow and GI agent skills.

## Claims
| Claim | Verdict | Why |
|---|---|---|
| AgX in three.js matches Blender's default view | partly | One guide measured a large drop in differing pixels on one scene and saw small sky differences remain. |
| Lightmaps and probes give bounced light nearly free at runtime | sound | The work is done once at bake time; only texture or probe lookups remain. |
| Screen-space GI makes browser games look AAA | partly | It only knows what is on screen, needs temporal filtering and is too heavy for integrated graphics. |

## Not seen
- No measurement was made on this PC; cost words (cheap, medium, heavy) are my judgement.
- The claim that PCFSoftShadowMap is removed from r186 comes from one guide and was not checked against three.js source.
- No Reddit discussions were reached by search.

## Agent instructions
1. Screenshot the scene first and show a frame-rate readout.
2. Apply steps in order, one switch per step, screenshot after each.
3. Do not add bloom or SSGI to hide a missing environment map or missing shadows.
4. Offer low, medium and high settings and default to what the target device sustains.

## Check
Objects sit on the ground, whites are not clipped, shadow sides still show colour, shadows do not crawl during a slow camera pan, and the frame rate on the target device is within budget.

## Sources
- https://ben3d.ca/blog/building-the-aaa-lighting-pipeline-in-threejs (pipeline article, read on 2026-12-27)
- https://paprika3d.com/docs/guides/threejs-looks-different-from-blender (guide, read on 2026-12-27)
- https://www.utsubo.com/blog/threejs-best-practices-100-tips (shadow budgets, read on 2026-12-27)
- https://raw.githubusercontent.com/scottstts/Threejs-Awesome-Graphics-Agent-Skills/main/skills/threejs-shadow-systems/SKILL.md (skill file, read on 2026-12-27)
