---
name: jet-ski-water-graphics-ladder
title: Jet ski game: nine words that upgrade the water and world
description: Nine named rendering techniques that take a flat jet ski game to a bright coastal one, with how to build each in Three.js.
status: documented
captured: 2026-12-27
---
# Jet ski game: nine words that upgrade the water and world

## Summary
A reel starts from a flat low-poly jet ski game and adds nine named techniques while the ride keeps going. The result has a moving ocean, wakes and spray, a waterfall, clouds, sunbeams and a town. It was built in the browser with three.js.

## When to use
- A water, boat or racing game looks flat.
- You want a before-and-after ride to show a client.

## The working system
1. **High-poly geometry**: smooth, detailed ski, rider and scenery
2. **PBR materials**: paint, plastic and stone that react to light
3. **FFT ocean**: a rolling sea with many wave sizes
4. **Global illumination**: real sky, soft shadows, bounced light
5. **Ray-traced water**: reflections and see-through shallows
6. **Procedural generation**: islands, palms, rocks and houses made by code
7. **Ray-marched clouds**: soft volumetric clouds
8. **Fluid simulation**: foam, wakes, spray and waterfall
9. **Volumetric lighting**: golden sunbeams through mist

### How to build each word
| Word | How it is built | What to tell the agent |
|---|---|---|
| High-poly geometry | more segments, bevels, or better models packed with gltf-transform | replace the blocky ski, rider and buildings with detailed smooth models |
| PBR materials | MeshPhysicalMaterial with roughness, metalness and normal maps | give every surface a physically based material, glossy paint on the ski |
| FFT ocean | wave spectrum computed on the GPU; fft-ocean as a reference, Gerstner waves as the cheap version | make the sea an FFT ocean the ski rides on, with buoyancy |
| Global illumination | environment map plus soft shadows; screen-space GI only if it stays smooth | light the scene from the sky with bounced light and soft shadows |
| Ray-traced water | in a browser usually screen-space or planar reflection plus depth-based refraction | make the water reflect the town and show the bottom in shallows |
| Procedural generation | noise terrain and seeded scattering with instancing | generate coast, rocks, trees and buildings from a seed |
| Ray-marched clouds | raymarched 3D noise in a shader; three-geospatial has clouds | add raymarched clouds lit by the sun |
| Fluid simulation | particles for spray, a foam texture trail for wakes, scrolling noise for the fall | add foam, a wake behind the ski, spray and a waterfall |
| Volumetric lighting | raymarched godrays plus bloom and fog | add golden sunbeams through sea mist at sunset |

## Copy-paste prompt
```
Build <the scene> in Three.js, plain shapes first, fixed camera, frame-rate readout.
Then add these one at a time, each with its own on/off switch. Screenshot before and after each one.
1. High-poly geometry: replace the blocky ski, rider and buildings with detailed smooth models
2. PBR materials: give every surface a physically based material, glossy paint on the ski
3. FFT ocean: make the sea an FFT ocean the ski rides on, with buoyancy
4. Global illumination: light the scene from the sky with bounced light and soft shadows
5. Ray-traced water: make the water reflect the town and show the bottom in shallows
6. Procedural generation: generate coast, rocks, trees and buildings from a seed
7. Ray-marched clouds: add raymarched clouds lit by the sun
8. Fluid simulation: add foam, a wake behind the ski, spray and a waterfall
9. Volumetric lighting: add golden sunbeams through sea mist at sunset
Keep only what is visible and stays smooth on <target device>.
```

## Tools
- `martinrenou-threejs-water` reflection, refraction and caustics shaders.
- `jbouny-fft-ocean` FFT ocean shader reference.
- `takram-three-geospatial` atmosphere and clouds.
- `paveldogreat-webgl-fluid-simulation` how GPU fluid is done.
- `alchemist0823-three-quarks` spray and foam particles.
- `ameobea-three-good-godrays` sunbeams.
- `0beqz-realism-effects` screen-space global illumination.
- `auburn-fastnoiselite` noise for terrain and foam.
- `ambientcg` free PBR textures.
- `donmccurdy-gltf-transform` shrink the models.
- `cloudai-x-threejs-skills` agent skill: Three.js scenes, materials, lighting and post-processing.
- `gokayfem-shader-skills` agent skill: writing the shaders.
- `impertio-studio-threejs-claude-skill-package` agent skill: more Three.js guidance.
- `dmitriygolub-threejs-devtools-mcp` to let the agent inspect the running scene.
- `mrdoob-three-js` the engine all of this runs on; its examples cover shadows, bloom, water and motion.

## Claims
| Claim | Verdict | Why |
|---|---|---|
| Nine words upgrade the game while it keeps running | partly | The reel shows the steps in one ride; its prompts and code are not shown, so hand work cannot be ruled out. |
| Ray-traced water in the browser | partly | Browser games usually fake this with screen-space or planar tricks, not full ray tracing. |

## Not seen
- The creator's prompts and code. The prompt lines and build methods here are mine.
- The wave tube, dolphins, fireworks and balloons at the end are not tied to a named word.

## Agent instructions
1. Build the plain version first with a fixed camera, a frame-rate readout and one on/off switch per word.
2. Add one word at a time, screenshot before and after, and report the frame-rate cost.
3. Drop a word that cannot be seen at the camera distance or that breaks the frame rate on the target device.
4. Ask the owner before installing, paying, publishing or contacting anyone.

## Check
Each word can be switched on and off, the difference is visible in a screenshot, and the target device stays smooth. This PC has no graphics card, so measure there before promising anything.

## Sources
- https://www.instagram.com/reel/Dhcmrspt7hD/ (twentyai.xyz, 60 s; caption and on-screen text read from still frames on 2026-12-27; audio not heard)
