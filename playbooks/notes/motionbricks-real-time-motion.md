---
name: motionbricks-real-time-motion
title: MotionBricks: generate character motion from target poses
description: NVIDIA's MotionBricks fills in movement between a character's last four poses and up to four target poses in real time; this page explains what it is, what it needs and how to put it to work.
status: documented
captured: 2026-12-28
---
# MotionBricks: generate character motion from target poses

## Summary
MotionBricks (NVIDIA, SIGGRAPH 2026) is a neural motion generator. You give it the last four poses of a character and one to four poses it should reach, and it produces the frames in between at 30 per second. Reusable groups of target poses, called Smart Primitives, turn that into actions such as vaulting, ducking and sitting without retraining. It ships as a Python runtime with editors and demos; it is not a game engine plugin, and the official runtime needs an NVIDIA GPU.

## When to use
- A game needs smooth movement and hand-wiring animation transitions is the bottleneck
- You want new interactions (vault, duck, sit) from a few posed frames instead of new clips
- You need in-between motion to build a movement library
- Do not use it for: a browser-only game running it live, a robot controller, or a character you cannot retarget from its skeleton

## The working system
1. **Keep four context poses**: the last four poses at 30 Hz describe where the character is and how fast it is moving.
2. **Place targets**: one target says where to stop and in what posture; a second adds arrival speed; a third and fourth add momentum so it carries through.
3. **Generate**: the model picks a length and returns up to 58 usable frames of root motion, joint positions, rotations, velocities and foot contacts.
4. **Play and repeat**: play the frames, record them, and use the newest four poses as context for the next call.
5. **Package as a primitive**: fix target poses around an object with a pivot and an interaction box so the same action works from different approaches.
6. **Assemble a scene**: place primitives with obstacles, then preview and tune.

## Words to know
| Word | Meaning |
|---|---|
| Context pose | One of the four most recent poses fed in |
| Target pose | A pose the character must reach |
| Token | Four frames; a generation is 6 to 16 tokens |
| SOMA | The 30 joint human skeleton the human model uses (root joint Hips, Y up, metres) |
| Unitree G1 | The humanoid robot skeleton of the second model |
| Smart Primitive | Saved target poses, pivot and interaction box for one action |
| Pivot | The part that rotates and slides to suit the direction of approach |
| Interaction box | The volume that triggers the action when the character's probe box overlaps it |

## Strategies
| Route | Needs | Do this | Choose it when |
|---|---|---|---|
| A. Try it | NVIDIA GPU, Windows or Linux | Run the demos below | You want to judge quality first |
| B. Author actions | Route A | Build Smart Primitives and a scene | You want vaults, ducks, sits for your level |
| C. Bake clips | Route A once | Generate offline, save the poses, retarget, import as ordinary clips | Your game is on the web or on players' machines without NVIDIA GPUs |
| D. Run it live | NVIDIA GPU on the machine that generates | Call the runtime or the ONNX models from your own code | A desktop game or tool where you control the hardware |
| E. No NVIDIA GPU | A community port | motion-bricks.cpp for G1 on CPU or Vulkan; motionbricks-mlx on a Mac | Experiments only until you have tested them |

For a web game, route C is the practical one. No clip export command appeared in the pages read, so budget for writing a small exporter from the generated pose buffer.

## Set up and run
Official repo, from its root, with Git LFS and uv installed:

```
git clone https://github.com/NVlabs/motionbricks
cd motionbricks
git lfs pull
uv sync
uv run python -m app.inbetweener_demo --model soma
uv run python -m app.scene_preview --scene assets/scenes/soma_gym.scene.json
uv run python -m app.smart_primitive_editor
uv run python -m app.scene_editor
```

The first launch of each model builds a TensorRT plan and takes a few minutes. The ONNX models come in the repo. The separate weights are only needed to export your own:

```
hf download nvidia/MotionBricks --local-dir checkpoints/MotionBricks
uv run --locked --project tools/onnx motionbricks-onnx --model soma --checkpoints checkpoints/MotionBricks/soma
```

Scene Preview controls: move with WASD or arrows, hold Space to run, I to interact or stand up, O for strafing, P for crouching, [ for style modes such as zombie and skipping, middle-drag to orbit.

## Build your first action
Condensed from the official guided tutorial (`docs/guided_tutorial.md` in the repo), which has the exact values.

1. In the Inbetweener, place a Start and an End, then add Entry and Duck-under between them. Take poses from a bundled BVH clip and press Generate.
2. In the Smart Primitive Editor, build Root, Interaction box, Pivot, then the two poses under the pivot.
3. Give the box a size (the tutorial uses 1 by 1 by 2 m) and the pivot a motion direction, a sliding range and a rotation rule.
4. Add the two poses to a sequence on that pivot and save it under `assets/smart_primitives/soma/`.
5. In the Scene Editor, add the primitive, set its behavior, put a cube over the duck pose and save the scene.
6. Preview. If feet slide or timing is off, change the distance between the poses or the "Transition Early By" setting.

## Call it from code
The engine for humans is named `MotionBricksSOMAEngine` (`docs/runtime_api.md` in the repo; that page was not read). The loop below is shaped on the MLX port, which says it keeps upstream names, and it has not been run:

```
context, target, output = engine.create_input(), engine.create_input(), engine.create_output()
context.update_from_poses(last_four_poses)
target.update_from_poses(one_to_four_target_poses)
engine.generate_animation(context, target, output)   # check the signature in runtime_api.md
```

For your own runtime, the SOMA ONNX model (opset 17, FP32 or mixed FP16) takes eight slots: four context, then four target.

| Input | Shape | Holds |
|---|---|---|
| global_root_values, has_global_root_values | N,8,5 and N,8 | Root position, heading cosine and sine, and a mask |
| local_root_values, has_local_root_values | N,8,4 and N,8 | Turn rate, ground velocity, root height, and a mask |
| local_poses, has_local_poses | N,8,267 and N,8 | 29 joint positions and 30 six-number rotations, and a mask |
| allowed_pred_num_tokens | N,11 | Which lengths from 6 to 16 tokens are allowed |

Outputs are `pred_global_motions` (N,64,366) and `pred_num_tokens`. Frames past four times the token count are padding, and the engine also drops three frames at each end.

## Limits to design around
- The model never sees your level. Your code places targets and handles collisions.
- Poses unlike its training data can come out worse, contacts can show artifacts, and errors can build up when output is fed back in.
- Only the SOMA and G1 skeletons work; any other character needs retargeting.
- Official speed figures are for an RTX 4090. One outside write-up reports about 62 ms per call on an M1 Max CPU.
- There is no training pipeline or training data, so you cannot retrain it on your own moves with what was released.

## Licences
| Part | Terms | Shipping in a game |
|---|---|---|
| Code | Apache 2.0 | Allowed with notices |
| SOMA and G1 weights | NVIDIA Open Model Agreement | Commercial use permitted, subject to its terms |
| Bundled sample motions | NVIDIA Sample Data Evaluation License | Evaluation and testing only; make your own target poses |

Read the licence texts before shipping. This table is a summary, not legal advice.

## Tools
- `nvlabs-motionbricks` for the model, runtime, editors and demos
- `localai-org-motion-bricks-cpp` for the G1 model on CPU or Vulkan
- `natchster-motionbricks-mlx` for trying it on a Mac
- `nv-tlabs-kimodo` for kinematic motion generation as a companion source of poses
- `quaternius-universal-animation-library` for free base clips if you skip generation

## Claims
| Claim | Verdict | Why |
|---|---|---|
| Trained on more than 350,000 motion clips | sound | NVIDIA's project page says so; the data is not released |
| NVIDIA open sourced it | partly | Code is Apache 2.0 and weights are downloadable, but there is no training pipeline or data, and sample motions are evaluation only |
| Zero mocap | misleading | The model was trained on captured motion, and the tutorial takes its target poses from BVH clips |
| No keyframes, blend trees or state machines | partly | Transitions are generated, but you still author target poses, and the demo still switches between locomotion and interaction states |
| No foot locking or hand-made transitions needed | partly | The model cards warn that contact artifacts can occur |
| Drives real Unitree G1 robots | misleading | It produces reference motion; a physical robot needs a separate controller and safety checks |
| No Unreal plugin yet and an NVIDIA GPU is needed | sound | No plugin appears in the repo pages read, and the official runtime uses TensorRT |

## Not seen
- The GitHub link behind the comment word "BRICKS"; nothing was commented, and the official repo was found by search
- `docs/runtime_api.md`, the editor guides and the paper's full text
- Nothing was installed or run, so setup steps come from the docs and are untested here
- The route table, the web game advice and the reading order were added by the reader

## Agent instructions
1. Ask the owner for the game engine, the character skeleton, the target platform and whether an NVIDIA GPU is available. Pick a route from Strategies.
2. Re-read the repo README and model cards first; this is a young release and commands can change.
3. Ask the owner before cloning, downloading weights, installing or paying for a GPU machine.
4. Run the Inbetweener, then Scene Preview, before writing any integration code.
5. For route C: generate one move, export it, retarget to the game character, and compare with the current clip before doing more.
6. Do not ship the bundled sample motions.

## Check
One generated action plays on the owner's own character, started from two different approach angles, with no visible foot slide, and its licence line is recorded.

## Sources
- https://www.instagram.com/reel/Dg75xZph-op/ (seen 2026-12-28; frames and caption viewed, audio transcribed with Deepgram Nova-3, summarised in our words; video and audio not kept)
- https://github.com/NVlabs/motionbricks (README, read 2026-12-28)
- https://github.com/NVlabs/motionbricks/blob/main/docs/guided_tutorial.md (tutorial)
- https://github.com/NVlabs/motionbricks/blob/main/docs/soma_model.md (inputs, outputs, limits)
- https://huggingface.co/nvidia/MotionBricks (weights and licences)
- https://nvlabs.github.io/motionbricks/ (project page)
- https://github.com/localai-org/motion-bricks.cpp and https://github.com/natchster/motionbricks-mlx (community ports)
- https://note.com/toreshin/n/na259e87324df?hl=en (outside speed report)
