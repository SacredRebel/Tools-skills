---
name: space-race-twelve-words
title: Space race game: twelve words that make it look like a film
description: Twelve named techniques that turn a flat-shaded space race into a cinematic one, with how to build each in Three.js.
status: documented
captured: 2026-12-27
---
# Space race game: twelve words that make it look like a film

## Summary
A reel says asking a model to make a game look real will not help, and gives twelve specific words instead. The same space race goes from flat ships and balls to worn metal, asteroids, a nebula sky, glowing engines and twenty thousand rocks. The reel says Claude wrote the whole game in code.

## When to use
- A space, racing or flying game looks like flat toys.
- You need scale and speed, not just prettier colours.

## The working system
1. **Greebles**: panels, vents, real engines
2. **PBR materials**: plastic becomes worn metal
3. **Displacement**: smooth balls become asteroids
4. **Volumetric nebula**: fills the empty sky
5. **Image-based lighting**: that sky lights the ship
6. **Atmosphere**: the planet gets air
7. **Shadow maps**: the tunnel blocks the sun
8. **Plasma exhaust**: paper cones become fire
9. **GPU instancing**: twenty thousand rocks at once
10. **HDR bloom**: bright parts glow
11. **Motion blur**: it feels fast
12. **Color grade**: the game becomes a film

### How to build each word
| Word | How it is built | What to tell the agent |
|---|---|---|
| Greebles | scatter many small boxes, pipes and nozzles over hulls, merged or instanced | add greebles to ships and rings: panels, vents, engines |
| PBR materials | metalness and roughness maps with scratches and edge wear | turn the plastic into worn metal with physically based materials |
| Displacement | push sphere vertices out with 3D noise | displace the spheres with noise into cratered asteroids |
| Volumetric nebula | raymarched noise, or bake a skybox once with space-3d | fill the sky with a volumetric nebula |
| Image-based lighting | use the nebula as the environment map | light the ships from the nebula sky |
| Atmosphere | a rim-glow shell or real scattering from three-geospatial | give the planet an atmosphere |
| Shadow maps | one sun with shadow maps, cascaded if the track is long | add shadow maps so the tunnel and rings cast shadows |
| Plasma exhaust | additive particles or a noise shader on cones | replace exhaust cones with plasma flames |
| GPU instancing | InstancedMesh with per-rock transforms | draw 20,000 asteroids with instancing |
| HDR bloom | render in HDR and bloom only values above 1 | add HDR bloom to engines, lights and sun |
| Motion blur | velocity-based blur, or speed streaks plus wider field of view | add motion blur and speed feel |
| Color grade | tone mapping plus a lookup table | apply one cinematic colour grade |

## Copy-paste prompt
```
Build <the scene> in Three.js, plain shapes first, fixed camera, frame-rate readout.
Then add these one at a time, each with its own on/off switch. Screenshot before and after each one.
1. Greebles: add greebles to ships and rings: panels, vents, engines
2. PBR materials: turn the plastic into worn metal with physically based materials
3. Displacement: displace the spheres with noise into cratered asteroids
4. Volumetric nebula: fill the sky with a volumetric nebula
5. Image-based lighting: light the ships from the nebula sky
6. Atmosphere: give the planet an atmosphere
7. Shadow maps: add shadow maps so the tunnel and rings cast shadows
8. Plasma exhaust: replace exhaust cones with plasma flames
9. GPU instancing: draw 20,000 asteroids with instancing
10. HDR bloom: add HDR bloom to engines, lights and sun
11. Motion blur: add motion blur and speed feel
12. Color grade: apply one cinematic colour grade
Keep only what is visible and stays smooth on <target device>.
```

## Tools
- `wwwtyro-space-3d` nebula skyboxes.
- `takram-three-geospatial` atmosphere.
- `strandedkitty-three-csm` shadows over long tracks.
- `alchemist0823-three-quarks` exhaust particles.
- `pmndrs-postprocessing` bloom and colour grade.
- `0beqz-realism-effects` motion blur.
- `auburn-fastnoiselite` asteroid noise.
- `ambientcg` worn metal textures.
- `cloudai-x-threejs-skills` agent skill: Three.js scenes, materials, lighting and post-processing.
- `gokayfem-shader-skills` agent skill: writing the shaders.
- `impertio-studio-threejs-claude-skill-package` agent skill: more Three.js guidance.
- `dmitriygolub-threejs-devtools-mcp` to let the agent inspect the running scene.
- `mrdoob-three-js` the engine all of this runs on; its examples cover shadows, bloom, water and motion.

## Claims
| Claim | Verdict | Why |
|---|---|---|
| Asking to make it look real will not help | partly | A model may still improve a scene, but a named technique can be checked. |
| Claude wrote this entire game in code | unverifiable | The reel says so; no code or prompts are shown. |

## Not seen
- The twelve full prompts, which sit behind a comment. The words and short descriptions are from the screen; the prompt lines and build methods are mine.

## Agent instructions
1. Build the plain version first with a fixed camera, a frame-rate readout and one on/off switch per word.
2. Add one word at a time, screenshot before and after, and report the frame-rate cost.
3. Drop a word that cannot be seen at the camera distance or that breaks the frame rate on the target device.
4. Ask the owner before installing, paying, publishing or contacting anyone.

## Check
Each word can be switched on and off, the difference is visible in a screenshot, and the target device stays smooth. This PC has no graphics card, so measure there before promising anything.

## Sources
- https://www.instagram.com/reel/DhcADdhgt-P/ (xv.council, 41 s; caption and on-screen text read from still frames on 2026-12-27; audio not heard)
