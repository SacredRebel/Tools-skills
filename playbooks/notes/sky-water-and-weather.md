---
name: sky-water-and-weather
title: Sky, clouds, water and weather
description: Cheap, medium and heavy ways to build sky, clouds, water, rain, snow and wet ground in Three.js.
status: documented
captured: 2026-12-27
---
# Sky, clouds, water and weather

## Summary
Outdoor realism comes from one shared sun and weather state that the sky, water, fog and ground all read. Each element has a cheap fake and an expensive simulation; on weak hardware the fake is usually the right answer.

## When to use
- Outdoor levels, sailing, racing, survival or exploration games.
- Rain or snow that looks like dots pasted over the screen.

## The working system
1. **One weather state**: sun direction, wind, cloud cover, rain amount and wetness in one place that every material reads.
2. **Sky**: a physical sky or HDRI, and fog coloured to match its horizon.
3. **Clouds**: painted sky or billboard clouds first; raymarched clouds only as a high setting.
4. **Water**: scrolling normal maps, then Gerstner waves, then FFT; match reflections to the sky.
5. **Weather**: falling particles that follow the camera, plus surfaces that respond.

### How to build it
| Item | How | What to tell the agent |
|---|---|---|
| Sky (cheap) | HDRI, the three.js sky example or a small scattering function | one sun drives sky colour, shadow direction and fog |
| Atmosphere (medium) | precomputed scattering with aerial perspective | make far hills fade into the air colour |
| Clouds (heavy) | takram clouds, Low preset on weak devices; WebGL (GLSL) only | add a switch and fall back to a skybox |
| Water (cheap) | two scrolling normals, fresnel, depth colour, shore foam | no simulation; make shallows lighter and add a foam edge |
| Open sea (medium to heavy) | Gerstner waves; FFT on a GPU machine | boat bobs using the same wave function as the shader |
| Pool or pond (medium) | heightfield ripples with caustics | add ripples where objects touch |
| Rain (cheap to medium) | instanced streaks recycled around the camera; splashes only on up-facing surfaces | rain must wet the ground, not just fall |
| Wet ground (cheap) | wetness lowers roughness and darkens colour; puddle mask adds ripple normals | wetness builds and dries over time |
| Snow (medium) | mask on up-facing surfaces; one field for height and normals | no snow on vertical walls |

## Tools
- `takram-three-geospatial` atmosphere and volumetric clouds with R3F.
- `wwwtyro-glsl-atmosphere` small sky function.
- `threejs-example-webgpu-sky` physical sky source.
- `threejs-example-webgpu-volume-cloud` simple raymarched cloud.
- `ebruneton-precomputed-atmospheric-scattering` reference atmosphere.
- `threejs-example-webgpu-ocean` basic ocean.
- `martinrenou-threejs-water` reflection, refraction and caustics.
- `jeantimex-threejs-water` interactive water with caustics.
- `spiri0-threejs-webgpu-ifft-ocean` WebGPU FFT ocean.
- `jbouny-fft-ocean` FFT ocean reference.
- `dgreenheck-tidewater` whole coastal scene with ocean, sky and clouds together.
- `ck42bb-procedural-weather-threejs` rain, snow, fog, lightning.
- `threejs-example-webgpu-compute-particles-rain` GPU rain source.
- `ameobea-three-good-godrays` sun shafts.
- `scottstts-threejs-awesome-graphics-agent-skills` precipitation, ocean and cloud skills.

## Claims
| Claim | Verdict | Why |
|---|---|---|
| Raymarched clouds run well in the browser | partly | The library author reports 36-53 FPS on an iPhone 13 at Low and warns they are expensive; no integrated-graphics figure. |
| A full realistic coast runs in a browser tab | partly | Tidewater targets 60 fps on an Apple M5 Pro and lowers resolution elsewhere. |
| Lowering roughness is enough for rain | misleading | Puddles also need a mask, normal changes and ripples, and wetness should follow the rain. |

## Not seen
- Frame rates on a PC without a graphics card.
- I read README and skill summaries, not shader source. The water cost tiers are my own judgement.
- One skill notes that a rain example carries GPL material.

## Agent instructions
1. Build the shared weather state before any effect.
2. Ship the cheap version of each element first and add heavier ones behind switches.
3. Use the same wave function on the CPU for buoyancy as in the vertex shader.
4. Test at midday, sunset and overcast.

## Check
Changing the sun angle updates sky, water reflections, fog and shadows together; the horizon has no seam; rain stops the ground staying dry; the low setting holds the frame rate.

## Sources
- https://raw.githubusercontent.com/takram-design-engineering/three-geospatial/main/packages/clouds/README.md (library README, read on 2026-12-27)
- https://raw.githubusercontent.com/dgreenheck/tidewater/main/README.md (demo README, read on 2026-12-27)
- https://raw.githubusercontent.com/scottstts/Threejs-Awesome-Graphics-Agent-Skills/main/skills/threejs-precipitation-surfaces/SKILL.md (skill file, read on 2026-12-27)
