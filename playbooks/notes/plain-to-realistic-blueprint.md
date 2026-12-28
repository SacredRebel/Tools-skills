---
name: plain-to-realistic-blueprint
title: Blueprint: how an agent takes a game from plain shapes to realistic
description: An ordered, gated workflow for an agent to raise a Three.js game from plain shapes toward realism while proving each step and its frame cost.
status: documented
captured: 2026-12-27
---
# Blueprint: how an agent takes a game from plain shapes to realistic

## Summary
Realism comes mostly from a few things in a fixed order: framing, then light and colour, then materials, then detail, then motion and feel. Each step is one switch, one before-and-after screenshot and one frame-time number. The order follows the gated score ladder of dream-loop and the measured Blender-to-Three.js test from paprika3d; merging them into one workflow is my own synthesis.

## When to use
- A playable but flat-looking Three.js or R3F game needs to look real.
- An agent keeps adding effects and the picture does not improve.

## The working system
1. **Freeze a baseline**: fixed camera poses, fixed time and seed, a frame-time readout, and saved screenshots before touching graphics.
2. **Set a target**: a real photo, a game still, or a generated image of the same view; keep camera and layout identical so gaps are light and material only.
3. **Shape and scale**: real-world units, sensible camera height and lens, replace the biggest blocky silhouettes first.
4. **Light and colour**: tone mapping, an HDRI environment, one sun that matches the sky's sun, shadows.
5. **Materials**: PBR sets with varied roughness and normal maps, no pure black or white base colour, texture scale in metres.
6. **Grounding and atmosphere**: contact darkening (baked, contact shadows or screen-space AO) and distance haze.
7. **Detail**: bevels, scatter, vegetation, decals, wear.
8. **Post**: anti-aliasing, restrained bloom, grading; expensive effects last or never.
9. **Motion and feel**: wind, water, particles, camera and impact feedback.
10. **Ship check**: compress assets, re-measure on the weakest target device, drop what cannot be seen.

### How to build it
| Item | How | What to tell the agent |
|---|---|---|
| Baseline | Playwright screenshots at named camera poses; `renderer.info` and frame time logged | make a capture script that renders the same views every time |
| Tone mapping | AgX to match Blender 4, or ACES for punchier contrast; with post-processing apply it in the output pass | set tone mapping first, then judge every later step |
| Sky light | HDRI through PMREMGenerator into `scene.environment` | light the scene from one HDRI and match the sun direction to it |
| Shadows | one directional light, 1024 on mobile or 2048 on desktop, normalBias about 0.02, tight shadow frustum | add one fitted shadow and no shadow-casting point lights |
| Static scenes | turn shadow `autoUpdate` off; bake contact shadows once | do not recompute what never moves |
| Materials | CC0 PBR sets; MeshPhysicalMaterial only where clearcoat or glass is visible | give each surface a material with roughness variation |
| Cheap vs heavy | cheap: tone mapping, HDRI, baked AO, fog. medium: one shadow map, bloom, grass instancing. heavy: SSGI, SSR, volumetrics, FFT ocean, path tracing | keep heavy items behind a quality setting that is off by default on weak hardware |
| Assets | glTF with Meshopt or Draco and KTX2 textures | compress before adding more |

## Tools
- `majidmanzarpour-threejs-game-skills` whole-game agent skills with a visual scorecard.
- `scottstts-threejs-awesome-graphics-agent-skills` one skill per graphics system.
- `linegel-threejs-complete-set-of-skill` WebGPU skills with a validation skill.
- `achimala-dream-loop` target image and critic loop.
- `rare-works-game-assets` free asset search with licence credits.
- `mint-threejs-lighting-guide` starting values for lighting.
- `paprika3d-blender-match` measure brightness, clipping and difference from a reference.
- `renaudrohlinger-stats-gl` CPU and GPU time.
- `nuro-finance-threejs-kit` lit playable baseline to start from.
- `pmndrs-postprocessing` merged post effects.
- `n8python-n8ao` screen-space AO.
- `donmccurdy-gltf-transform` compress models and textures.

## Claims
| Claim | Verdict | Why |
|---|---|---|
| Tone mapping and environment light are the biggest first wins | partly | In paprika3d's one test scene differing pixels fell from 99% to 62% with the HDRI and to 5% with AgX; one scene, matching a Blender render, not a general law. |
| Fix layout, then light, then materials, then detail | sound | dream-loop caps the score in exactly that order, and light changes how every material reads. |
| Screen-space GI makes browser games realistic | partly | It helps some scenes but costs a lot of GPU and is not needed for most wins. |

## Not seen
- I did not run any tool or measure any step.
- The merged ten-step order and the cheap/medium/heavy grouping are my inference.
- ACES versus AgX is taste outside the Blender-matching case.

## Agent instructions
1. Build the baseline capture before changing graphics.
2. Do one step per round, behind a switch, and report screenshot pair plus frame time.
3. Revert a change nobody can see in the screenshot or that breaks the frame budget.
4. This PC has no graphics card: judge looks here, never promise frame rates for other hardware from it.
5. Ask the owner before installing tools, spending API credits or publishing.

## Check
Every step has a before/after pair at the same pose, a frame-time number, and a switch; the final view beats the baseline in a blind comparison by a fresh judge.

## Sources
- https://hermesagent.com/docs/user-guide/skills/optional/creative/creative-dream-loop (score ladder and loop, read on 2026-12-27)
- https://paprika3d.com/docs/guides/threejs-looks-different-from-blender (measured lighting test, read on 2026-12-27)
- https://docs.mint.gg/guides/threejs-lighting-shadows-pbr-environment-maps-and-postprocessing-guide (renderer and shadow values, read on 2026-12-27)
