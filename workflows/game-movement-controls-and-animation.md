# Game movement, controls and animation

Added 2026-12-24. READMEs were skimmed; nothing was installed or run. Default stack: browser, three.js or React Three Fiber, Rapier. Godot and Unity rows are alternatives only.

## Build order
1. Walking and camera that feel good (one controller, camera-controls).
2. Keyboard, then gamepad, then touch.
3. Animals: steering (Yuka), then paths (navmesh).
4. Riding: see the recipe below.
5. Flying.
6. Polish: retargeting, blending, sound, frame rate.

## Riding a horse (recipe, not a library)
No proven ready-made riding library was found. Use an animated horse model (Quaternius). Drive the horse with the character controller, tuned for a wider turn and gait speeds. On mount: hide or disable the player's physics body, parent the rider to a saddle bone, play a seated animation, and move the camera back. On dismount: place the player beside the horse on the ground and restore the body. Match gait animation speed to ground speed so hooves do not slide.

## Flying
ecctrl ships a thrust-driven drone controller and three-player-controller has flying animation states. For a bird or dragon mount: remove gravity, pitch and bank with the stick, lose speed when climbing, gain it when diving.

## Already in the catalog, use these too
Rapier, react-three-rapier, Jolt Physics, Recast Navigation, ozz-animation, Mixamo, GSAP, theatre.js, UniRig (auto-rigging), FreeMoCap, blender-animation-retargeting, godot-mcp-pro.

## 1. Character, vehicle and flight controllers
| Tool (catalog id) | Use it when |
|---|---|
| [ecctrl](https://github.com/pmndrs/ecctrl) (`pmndrs-ecctrl`) | Use when a React Three Fiber game needs walking, driving or drone-style flight on Rapier. |
| [BVHEcctrl](https://github.com/pmndrs/BVHEcctrl) (`pmndrs-bvhecctrl`) | Use when you need light walking over detailed scenery without a physics engine. |
| [three-player-controller](https://github.com/hh-hang/three-player-controller) (`hh-hang-three-player-controller`) | Use when a plain three.js game needs a player with camera, vehicles and feet that plant on slopes. |
| [Kinema](https://github.com/2600th/Kinema) (`2600th-kinema`) | Use as a working reference for good movement feel, or as a starting point. |
| [GDQuest third-person controller](https://github.com/gdquest-demos/godot-4-3d-third-person-controller) (`gdquest-demos-godot-4-3d-third-person-controller`) | Use only if the game is built in Godot. |

## 2. Camera and input
| Tool (catalog id) | Use it when |
|---|---|
| [camera-controls](https://github.com/yomotsu/camera-controls) (`yomotsu-camera-controls`) | Use when camera moves must glide between views instead of snapping. |
| [nipplejs](https://github.com/yoannmoinet/nipplejs) (`yoannmoinet-nipplejs`) | Use when the game must be playable on a phone. |
| [three-gamepad-controls](https://github.com/luckasnix/three-gamepad-controls) (`luckasnix-three-gamepad-controls`) | Use to add controller support to a three.js game. |

## 3. Animals, riding and crowds
| Tool (catalog id) | Use it when |
|---|---|
| [Yuka](https://github.com/Mugen87/yuka) (`mugen87-yuka`) | Use when animals or NPCs should wander, flock, follow or flee. |
| [recast-navigation-js](https://github.com/isaac-mason/recast-navigation-js) (`isaac-mason-recast-navigation-js`) | Use when many creatures must path around terrain and each other. |
| [three-pathfinding](https://github.com/donmccurdy/three-pathfinding) (`donmccurdy-three-pathfinding`) | Use for simple pathfinding over a prepared navmesh. |
| [wasm-boids](https://github.com/tokachi269/wasm-boids) (`tokachi269-wasm-boids`) | Use as a reference for bird flocks or fish schools. |
| [procedural-animation-godot](https://github.com/TheBogdichHD/procedural-animation-godot) (`thebogdichhd-procedural-animation-godot`) | Use to study how legs of a horse or fox can adapt to ground. |
| [Quaternius asset packs](https://quaternius.com) (`quaternius-asset-packs`) | Use when the game needs an animated horse, animals or people without modelling them. |

## 4. Smooth animation
| Tool (catalog id) | Use it when |
|---|---|
| [retargeting-threejs](https://github.com/upf-gti/retargeting-threejs) (`upf-gti-retargeting-threejs`) | Use when one walk or riding animation must play on a different character. |
| [Motion-Matching (reference)](https://github.com/orangeduck/Motion-Matching) (`orangeduck-motion-matching`) | Use to understand very fluid movement before building or picking a plugin. |
| [godot-motion-matching](https://github.com/GuilhermeGSousa/godot-motion-matching) (`guilhermegsousa-godot-motion-matching`) | Use only in Godot when blend trees feel stiff. |
| [MotionMatching for Unity](https://github.com/JLPM22/MotionMatching) (`jlpm22-motionmatching`) | Use only if the game is built in Unity. |

## 5. Performance, state and sound
| Tool (catalog id) | Use it when |
|---|---|
| [three-mesh-bvh](https://github.com/gkjohnson/three-mesh-bvh) (`gkjohnson-three-mesh-bvh`) | Use when ground checks or collisions against detailed meshes are slow. |
| [pmndrs math](https://github.com/pmndrs/math) (`pmndrs-math`) | Use for vector and quaternion math in per-frame code without garbage. |
| [Koota](https://github.com/pmndrs/koota) (`pmndrs-koota`) | Use when many animals, riders and items need organised state. |
| [howler.js](https://github.com/goldfire/howler.js) (`goldfire-howler-js`) | Use for hoofbeats, wind, footsteps and music. |

See also `game-development-pipeline.md`.

## Log
- 2026-12-24: added 22 catalog entries, topic `game-movement-and-animation` and this page. Nothing existing was removed or reworded.
- 2026-12-27: the movement standard and research order are in `character-movement-standard.md`; it comes first.
