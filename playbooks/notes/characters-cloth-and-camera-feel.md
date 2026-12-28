---
name: characters-cloth-and-camera-feel
title: Characters, cloth and camera feel
description: How to make game characters and the camera that follows them look and move believably in Three.js.
status: documented
captured: 2026-12-27
---
# Characters, cloth and camera feel

## Summary
A character reads as real mainly through movement: blended animation, feet that stay planted and a camera with weight. Skin, hair and eye shaders matter only in close-up.

## When to use
- Characters slide, float or look like mannequins.
- The camera clips walls or hits feel weightless.

## The working system
1. **Model and rig**: a humanoid glTF or VRM with PBR textures.
2. **Animation**: cross-fade idle, walk and run by speed; retarget one shared clip library.
3. **Grounding**: match playback speed to ground speed, add foot IK on slopes, keep a contact shadow.
4. **Camera**: damped follow with collision, then small shake added after placement.
5. **Close-up detail**: glossy eyes with a catchlight, softened skin light, hair cards, simple cloth.

### How to build it
| Item | How | What to tell the agent |
|---|---|---|
| Blending | AnimationMixer weights from speed | no snapping between clips and no foot sliding |
| Foot IK | two-bone solver with a downward ray | feet sit on stairs and slopes |
| Follow camera | frame-rate independent damping, probe ray shortens the arm | camera never enters a wall |
| Shake | keep an unshaken position, add a time-decaying offset after the follow step (one guide uses 0.08 for a hit, 0.4 for an explosion) | shake must not drift the camera |
| Eyes (cheap) | environment reflection or painted catchlight | eyes must not look matte |
| Skin (medium) | roughness variation and normal map first, subsurface only in close-up | do not add screen-space SSS to a distant character |
| Hair | alpha cards with anisotropy; no strand simulation in games | cards, sorted or alpha-hashed |
| Cloth (medium) | painted regions simulated with sphere colliders | cape only, with a bone fallback |

## Tools
- `pixiv-three-vrm` VRM avatars.
- `norio-vrm-game-starter` starter with retargeting, foot IK and camera.
- `nirholas-three-ws-retarget` retarget clips.
- `threejs-example-webgpu-animation-retargeting` official retargeting source.
- `pmndrs-ecctrl` R3F character controller.
- `iniglowee-three-thirdperson-camera` follow camera with collision.
- `yomotsu-camera-controls` smooth camera library.
- `pmndrs-maath` damping helpers.
- `bandinopla-three-simplecloth` cloth on skinned meshes.
- `dgreenheck-spooky-eyeball` eye shader example.
- `threejs-example-webgpu-materials-sss` subsurface source.
- `met4citizen-talkinghead` talking characters.
- `paprika3d-camera-shake` shake method.

## Claims
| Claim | Verdict | Why |
|---|---|---|
| A neural cloth solver dresses characters in real time on the web | unverifiable | Only the README description was seen; no hardware figures. |
| Strand hair is practical in browser games | misleading | The WebGPU strand demo is a research renderer and too costly for weak GPUs. |

## Not seen
- No library was run.
- No maintained three.js head-bob or footstep library was found.
- Animation blending, eye, hair and grounding advice is from my own knowledge.

## Agent instructions
1. Fix sliding feet and camera clipping before any shader work.
2. Judge at gameplay camera distance.
3. Offer a setting to reduce or disable camera shake and head bob.
4. Record a short walk, turn and stop to check transitions.

## Check
Feet stay planted while walking, the camera never passes through geometry, motion feels the same at 30 and 60 fps, and shake can be turned off.

## Sources
- https://paprika3d.com/docs/guides/threejs-camera-shake-hit-feedback (guide, read on 2026-12-27)
- https://github.com/norio/vrm-game-starter (starter repository, seen on 2026-12-27)
- https://github.com/bandinopla/three-simplecloth (repository, seen on 2026-12-27)
- https://github.com/Scthe/frostbitten-hair-webgpu (repository, seen on 2026-12-27)
