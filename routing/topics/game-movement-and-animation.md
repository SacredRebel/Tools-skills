# Topic: Game movement, controls and animation

Character, vehicle and flight controllers, camera and input, animals and riding, smooth animation for games.

- Entries: 27 across 2 categories
- Categories to also check: [`Game Development & Engines`](../categories/game-development-and-engines.md), [`3D & Immersive`](../categories/3d-and-immersive.md)
- Router: [ROUTER.md](../ROUTER.md)

## Start here (editor's picks for this topic)

- **ecctrl** (library, MIT) Physics-driven character, vehicle, drone and custom-gravity controllers for React Three Fiber and Rapier, with touch controls. _Use when:_ a React Three Fiber game needs walking, driving or drone-style flight on Rapier. <https://github.com/pmndrs/ecctrl> `id:pmndrs-ecctrl`
- **Kinema** (framework, MIT) Small browser 3D platformer and framework with a tuned controller, creatures, portals, vehicles, level editor, gamepad and touch. _Use when:_ Use as a working reference for good movement feel, or as a starting point. <https://github.com/2600th/Kinema> `id:2600th-kinema`
- **Yuka** (library, MIT) JavaScript game AI library with agents, steering behaviors and state and goal driven logic. _Use when:_ animals or NPCs should wander, flock, follow or flee. <https://github.com/Mugen87/yuka> `id:mugen87-yuka`
- **Quaternius asset packs** (website, unknown) Free low-poly game asset packs including animated animals and characters. _Use when:_ the game needs an animated horse, animals or people without modelling them. <https://quaternius.com> `id:quaternius-asset-packs`

Step-by-step guide: [`workflows/game-movement-controls-and-animation.md`](../../workflows/game-movement-controls-and-animation.md)

**Cautions:** Nothing was run. Check frame rate on a machine without a graphics card; install only with the owner's yes.

## How to use this file (do not skip)

1. Write down the task as 2-6 needs (for example: caption, animate, render, add sound).
2. Read EVERY group heading below and the full list under each group that could touch a need. Do not stop at the first match; popular tools are not always the best fit.
3. Shortlist 1-3 candidates per need. Prefer entries marked featured in the shortlist, then compare licence, kind, maintenance and fit.
4. Answer with a TOOL PLAN table: need | chosen tool (url) | why it fits | how to use it in this workflow | fallback.
5. Add a line `Considered and rejected:` naming relevant tools you did not pick and why. This proves you read the list.
6. If a need is not covered here, say so and check the related files linked at the top before searching elsewhere.
7. Links are not installed tools. Check licence, security and cost upstream and ask the user before installing, paying or running third-party code.

## Everything tagged for this topic

### Frameworks, libraries and SDKs (19)

- **BVHEcctrl** (library, MIT) Character controller for React Three Fiber that uses three-mesh-bvh collision instead of a physics engine. _Use when:_ you need light walking over detailed scenery without a physics engine. <https://github.com/pmndrs/BVHEcctrl> `id:pmndrs-bvhecctrl`
- **camera-controls** (library, MIT) Camera control for three.js with smooth transitions. _Use when:_ camera moves must glide between views instead of snapping. <https://github.com/yomotsu/camera-controls> `id:yomotsu-camera-controls`
- **ecctrl** (library, MIT) Physics-driven character, vehicle, drone and custom-gravity controllers for React Three Fiber and Rapier, with touch controls. _Use when:_ a React Three Fiber game needs walking, driving or drone-style flight on Rapier. <https://github.com/pmndrs/ecctrl> `id:pmndrs-ecctrl`
- **ecctrl-vrm** (library, MIT) Fork of the ecctrl character controller that drives VRM avatars with foot placement and a climbing demo. _Use when:_ Use to move custom humanoid avatars in React Three Fiber. <https://github.com/norio/ecctrl-vrm> `id:norio-ecctrl-vrm`
- **godot-motion-matching** (library, MIT) Motion matching extension integrated with Godot AnimationTree. _Use when:_ Use only in Godot when blend trees feel stiff. <https://github.com/GuilhermeGSousa/godot-motion-matching> `id:guilhermegsousa-godot-motion-matching`
- **howler.js** (library, MIT) Web audio library with sprites and spatial sound. _Use when:_ Use for hoofbeats, wind, footsteps and music. <https://github.com/goldfire/howler.js> `id:goldfire-howler-js`
- **Kinema** (framework, MIT) Small browser 3D platformer and framework with a tuned controller, creatures, portals, vehicles, level editor, gamepad and touch. _Use when:_ Use as a working reference for good movement feel, or as a starting point. <https://github.com/2600th/Kinema> `id:2600th-kinema`
- **Koota** (library, ISC) Entity component system for state in real-time apps and games. _Use when:_ many animals, riders and items need organised state. <https://github.com/pmndrs/koota> `id:pmndrs-koota`
- **MotionMatching for Unity** (library, MIT) Motion matching implementation for the Unity engine. _Use when:_ Use only if the game is built in Unity. <https://github.com/JLPM22/MotionMatching> `id:jlpm22-motionmatching`
- **nipplejs** (library, MIT) Virtual joystick for touch screens. _Use when:_ the game must be playable on a phone. <https://github.com/yoannmoinet/nipplejs> `id:yoannmoinet-nipplejs`
- **NOSHOT First Person Controller** (library, MIT) Godot first-person controller with sprint, slide, wall run and vertical wall run. _Use when:_ Use for first-person parkour movement in Godot. <https://github.com/theRealUnd3rdog/Godot_Noshot_Controller> `id:godot-noshot-controller`
- **pmndrs math** (library, MIT) Small allocation-free math library for web graphics. _Use when:_ Use for vector and quaternion math in per-frame code without garbage. <https://github.com/pmndrs/math> `id:pmndrs-math`
- **recast-navigation-js** (library, MIT) Recast and Detour navigation meshes and crowd simulation for web and Node, with three.js integration. _Use when:_ many creatures must path around terrain and each other. <https://github.com/isaac-mason/recast-navigation-js> `id:isaac-mason-recast-navigation-js`
- **retargeting-threejs** (library, Apache-2.0) Animation and pose retargeting between 3D humanoid characters in three.js. _Use when:_ one walk or riding animation must play on a different character. <https://github.com/upf-gti/retargeting-threejs> `id:upf-gti-retargeting-threejs`
- **three-gamepad-controls** (library, MIT) Gamepad input for three.js with sticks, buttons and haptics; not yet at version 1.0. _Use when:_ Use to add controller support to a three.js game. <https://github.com/luckasnix/three-gamepad-controls> `id:luckasnix-three-gamepad-controls`
- **three-mesh-bvh** (library, MIT) Bounding volume hierarchy that speeds up raycasting and spatial queries on three.js meshes. _Use when:_ ground checks or collisions against detailed meshes are slow. <https://github.com/gkjohnson/three-mesh-bvh> `id:gkjohnson-three-mesh-bvh`
- **three-pathfinding** (library, MIT) Navigation mesh pathfinding for three.js. _Use when:_ Use for simple pathfinding over a prepared navmesh. <https://github.com/donmccurdy/three-pathfinding> `id:donmccurdy-three-pathfinding`
- **three-player-controller** (library, MIT) First and third person controller for three.js with camera obstacle avoidance, vehicles, flying animations and foot IK. _Use when:_ a plain three.js game needs a player with camera, vehicles and feet that plant on slopes. <https://github.com/hh-hang/three-player-controller> `id:hh-hang-three-player-controller`
- **Yuka** (library, MIT) JavaScript game AI library with agents, steering behaviors and state and goal driven logic. _Use when:_ animals or NPCs should wander, flock, follow or flee. <https://github.com/Mugen87/yuka> `id:mugen87-yuka`

### Apps, platforms, APIs and websites (4)

- **Quaternius asset packs** (website, unknown) Free low-poly game asset packs including animated animals and characters. _Use when:_ the game needs an animated horse, animals or people without modelling them. <https://quaternius.com> `id:quaternius-asset-packs`
- **Rapier kinematic character controller example** (app, unknown) Small example of a kinematic character controller with Rapier and three.js. _Use when:_ movement should be fully code-driven for tight feel while Rapier still handles collisions, slopes and steps. <https://github.com/doppl3r/kinematic-character-controller-example> `id:doppl3r-kinematic-character-controller-example`
- **Sketchbook** (app, MIT) Archived three.js playground with third-person character states, vehicles and follow camera. _Use when:_ Use as a reading reference for character state design and vehicle enter and exit; it is archived. <https://github.com/swift502/Sketchbook> `id:swift502-sketchbook`
- **Third-person controller in a Gaussian splat scene** (app, unknown) Third-person character controller walking a Gaussian splat scene with Rapier and three.js. _Use when:_ a character must walk inside a splat capture of a real place. <https://github.com/icurtis1/third-person-controller-splat> `id:icurtis1-third-person-controller-splat`

### Learning, examples and other (4)

- **GDQuest third-person controller** (example, unknown) Godot 4 demo with a third-person character controller. _Use when:_ Use only if the game is built in Godot. <https://github.com/gdquest-demos/godot-4-3d-third-person-controller> `id:gdquest-demos-godot-4-3d-third-person-controller`
- **Motion-Matching (reference)** (example, MIT) Source for the article demos on motion matching and learned motion matching. _Use when:_ Use to understand very fluid movement before building or picking a plugin. <https://github.com/orangeduck/Motion-Matching> `id:orangeduck-motion-matching`
- **procedural-animation-godot** (example, MIT) Procedural animation system for four-legged creatures in Godot 4.4. _Use when:_ Use to study how legs of a horse or fox can adapt to ground. <https://github.com/TheBogdichHD/procedural-animation-godot> `id:thebogdichhd-procedural-animation-godot`
- **wasm-boids** (example, MIT) Browser flocking simulation in C++ WebAssembly drawn with three.js. _Use when:_ Use as a reference for bird flocks or fish schools. <https://github.com/tokachi269/wasm-boids> `id:tokachi269-wasm-boids`

