# Character movement standard (Lemuria)

Added 2026-12-27. Goal: one character that moves the same, smoothly and believably, in every world and on the map, including worlds not built yet.
Research first. Change no game code until the owner has approved a plan.

## What the code shows today (read on 2026-12-27, nothing was run)
- `SacredRebel/lemuria-worlds` (main `cbe6fa8`): React 18, three 0.176, `ecctrl` 1.0.92, Rapier 1.
- Walk keys are read separately in nine worlds (Future Earth, Infinite Dream, Living Earth, Lyra, Masterworks, Residences, Sanctuary, Seven Worlds, Sky Sea). Some share a walker. `ecctrl` drives Living Earth only.
- `SacredRebel/black-mountain-spatial` has its own walker in `twin/` (`walk-motion.mjs`, `walk-clips.mjs`) and loads its clips from the Lemuria Worlds site.
- The clip kit (`app/src/avatar-pack/data/motion-kit.v1.json`) has 43 moves: Microsoft Rocketbox mocap plus Quaternius.
- Rocketbox ships 496 animation files. It includes `walk_start`, `run_start`, `run_to_walk` and `turn_..._to_walk` clips. The kit has no start-walking or start-running move.
- The same folder already has `stride.ts`, `gait.ts` (foot-slide work) and `MovementCourse.tsx` (a ready test course).

**Likely causes of the stiff, different-everywhere feel (guesses from the code, to be proven by the audit):** several walkers with different numbers; missing start and turn clips; one gait clip at a time with little layering; no foot planting on slopes.

## The design to prove
One shared **character kit** that every world and the map load:

| Layer | Job | Rule |
|---|---|---|
| Input | keys, mouse, touch, gamepad | one mapping |
| Mover | speed, acceleration, turning, jump, slopes, stairs | plain three.js, so the map can use it; each world only supplies ground and walls |
| Animation | which clip, blending, foot planting, lean, head look | one clip set, one state machine |
| Camera | follow, zoom, walls, first person | one behaviour |
| Modes | walk, swim, ride, fly, climb | added as modes of the same mover |

A new world plugs in by giving ground and walls. It never writes its own walker.

## Try these first
The short list after a second search on 2026-12-27. Popularity is low for several movement tools, so judge them by the demo, not the name.

| Job | First pick | Second |
|---|---|---|
| Mover | `hh-hang-three-player-controller` | `doppl3r-kinematic-character-controller-example` |
| Clips | `microsoft-rocketbox` | `quaternius-universal-animation-library-2` |
| Blending | `threejs-official-animation-examples` | `jango-git-animouse` |
| Foot planting | `mulualem-tekle-ik-test` | `threejs-official-animation-examples` |
| Retargeting | `upf-gti-retargeting-threejs` | `eyrid-animviewer` |
| Catching broken animation | `gourav2609-rigcheck` | `kajisho5-blender-skill` |
| Camera | `yomotsu-camera-controls` | `2600th-kinema` (feel reference) |
| New characters | `makehumancommunity-mpfb2` | `directed-games-charbaby` |

Extras for later: `josephmorris7-charm` (webcam motion), `kirakun0328-text-to-vrma`, `jtydhr88-comfyui-hy-motion1` (needs a strong GPU), `icurtis1-third-person-controller-splat`.
The `readyplayerme/animation-library` repository still answered on 2026-12-27, although the Ready Player Me service is closed.

## Candidates to test against each other
| Base | Why | Catch |
|---|---|---|
| Improve the current kit (`motion-kit`, `gait`, `stride`) | already on this skeleton and in two apps | walkers still need merging |
| [three-player-controller](https://github.com/hh-hang/three-player-controller) | plain three.js, so worlds and map can share it; foot placement on slopes; updated Oct 2026 | must be fitted to the current bodies and saves |
| [ecctrl 2](https://github.com/pmndrs/ecctrl) | maintained physics controller | needs React 19, fiber 9, drei 10, three 0.184; React only, so the map cannot use it |
| [BVHEcctrl](https://github.com/pmndrs/BVHEcctrl) | light, mesh collision, no physics engine | React only; last change Aug 2025 |

Blending: [Animouse](https://github.com/jango-git/animouse) (2D blend trees). Foot planting: [IK-test](https://github.com/MULUALEM-TEKLE/IK-test). Camera: `yomotsu-camera-controls`. Feel reference: `2600th-kinema`. Later only: [ai4anim-webgpu](https://github.com/sweriko/ai4anim-webgpu) (AI movement, needs WebGPU).

## Clips, in this order
1. The unused Rocketbox clips (same skeleton, no new source).
2. Quaternius Universal Animation Library 1 and 2 (8-direction movement, swim, parkour).
3. Mixamo, then Anderson Rohr and CMU captures, for gaps.
4. Make or fix a missing move: Cascadeur (check export on the free plan), NVIDIA Kimodo or HY-Motion (need a strong GPU).

## Characters
Ready Player Me closed on 31 January 2026; only already exported files still work. Options: Rocketbox avatars, Quaternius base characters, MPFB2 in Blender, VRoid with `pixiv-three-vrm`, Avaturn, MetaPerson. Auto-rig a custom body with `cinevva-auto-rigger`, `mesh2motion` or AccuRIG.

## Agent skills to load
Catalog ids; look each up for its link. Read before installing, and ask the owner first.

| Skill id | For |
|---|---|
| `cloudai-x-threejs-skills` | Three.js scenes and animation code |
| `impertio-studio-threejs-claude-skill-package` | correct Three.js animation APIs |
| `gamedev-skills-awesome-gamedev-agent-skills` | camera, input and game-feel guidance |
| `donchitos-claude-code-game-studios` | review passes and roles for a game |
| `gokayfem-conceptual-smooth-rigging` | fixing pinching, volume loss and sliding feet in Blender |
| `ifbars-blender-agent-studio` | Blender work with render evidence |
| `kajisho5-blender-skill` | checking and optimising GLB character files |
| `niazmorshed2007-reanimate` | proving a rebuilt motion matches a reference |

## Order of work
1. **Audit:** walk every world and the map, record idle, start, walk, run, stop, turn, jump, stairs, slope; list what is wrong in each.
2. **Test course:** extend `MovementCourse.tsx` with slopes, stairs, a narrow door, water and a horse.
3. **Bake-off:** the candidates above on that course, same body and clips.
4. **Owner picks** by playing them.
5. **Build the kit**, then move one world at a time onto it, the map included. Delete each old walker only after the owner approves that world.

## Done means (check each in every world)
- Feet do not visibly slide at any speed, on flat ground or slopes.
- Starting, stopping and turning have their own motion; no snapping or popping between clips.
- Jump has take-off, air and landing; landing flows into running.
- Keys, gamepad and touch give the same movement.
- The camera never enters walls or ground.
- Same speeds, controls and animations in every world.
- Smooth on the owner's PC without a graphics card; frame time written down.
- The owner plays it and says yes.

All tools here are unverified: read the upstream code and license first. Catalog ids are in [catalog/tools.json](../catalog/tools.json). Older list: [game-movement-controls-and-animation.md](game-movement-controls-and-animation.md).
