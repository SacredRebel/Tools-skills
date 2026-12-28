---
name: cherry-blossom-valley-ladder
title: Cherry blossom valley: nine words from plain blobs to a film look
description: Nine named techniques that turn a blob-and-box Japanese valley into a lit scene with blossoms, temple, pond and mist, all made in code with Three.js.
status: documented
captured: 2026-12-27
---
# Cherry blossom valley: nine words from plain blobs to a film look

## Summary
A reel starts from pink balls and plain boxes and switches on nine techniques in the same valley: real branching trees, a temple built by rules, textures, lantern light, soft shadows, a clear pond with koi, and mist with falling petals. The creator says everything was made in code.

## When to use
- A calm scene for a website, retreat or game world looks like a toy.
- You need trees, buildings or ponds without buying models.

## The working system
1. **Space colonization + instanced blossoms**: trees with real branches and flowers
2. **Shape grammar**: plain boxes become a Japanese temple
3. **Instancing + procedural PBR textures**: real roof tiles, wood and stone
4. **Translucency + lantern light**: light glows through the paper
5. **Soft shadows + ambient occlusion**: the scene stops looking flat
6. **Refractive water**: you can see into the pond
7. **Caustics + koi animation**: wavy light on the bottom and fish that swim
8. **Volumetric light + petals**: sunbeams, mist and falling petals
9. **Cinematic finish**: looks like a film

### How to build each word
| Word | How it is built | What to tell the agent |
|---|---|---|
| Space colonization + instanced blossoms | grow branches toward scattered points, then instance thousands of blossom cards; EZ-Tree does the trees | grow the cherry trees with space colonization and instance the blossoms |
| Shape grammar | rules that split a box into base, columns, screens and curved roof tiers | build the temple from a shape grammar: base, columns, shoji screens, tiered roofs |
| Instancing + procedural PBR textures | one tile mesh drawn many times; textures from noise in shaders | tile the roofs with instancing and make wood and stone textures in code |
| Translucency + lantern light | MeshPhysicalMaterial transmission or an emissive map, warm point lights | make the paper walls and lanterns glow warm from inside |
| Soft shadows + ambient occlusion | PCSS or VSM shadows plus N8AO | add soft shadows and ambient occlusion |
| Refractive water | render the bed, bend it with a normal map, tint by depth | make the pond clear with refraction and depth colour |
| Caustics + koi animation | animated caustic texture or shader; koi follow simple flocking with a swaying body | add caustics on the pond floor and swimming koi |
| Volumetric light + petals | godrays, height fog and an instanced petal field moved in the shader | add morning sunbeams, mist over the water and falling petals |
| Cinematic finish | bloom, tone mapping, colour grade, depth of field, slow camera path | finish with film tone mapping, gentle bloom, colour grade and a slow camera |

## Copy-paste prompt
```
Build <the scene> in Three.js, plain shapes first, fixed camera, frame-rate readout.
Then add these one at a time, each with its own on/off switch. Screenshot before and after each one.
1. Space colonization + instanced blossoms: grow the cherry trees with space colonization and instance the blossoms
2. Shape grammar: build the temple from a shape grammar: base, columns, shoji screens, tiered roofs
3. Instancing + procedural PBR textures: tile the roofs with instancing and make wood and stone textures in code
4. Translucency + lantern light: make the paper walls and lanterns glow warm from inside
5. Soft shadows + ambient occlusion: add soft shadows and ambient occlusion
6. Refractive water: make the pond clear with refraction and depth colour
7. Caustics + koi animation: add caustics on the pond floor and swimming koi
8. Volumetric light + petals: add morning sunbeams, mist over the water and falling petals
9. Cinematic finish: finish with film tone mapping, gentle bloom, colour grade and a slow camera
Keep only what is visible and stays smooth on <target device>.
```

## Tools
- `dgreenheck-ez-tree` procedural trees.
- `n8python-n8ao` ambient occlusion.
- `martinrenou-threejs-water` pond refraction and caustics.
- `farazzshaikh-three-custom-shader-material` glow, petals and fish sway on normal materials.
- `tokachi269-wasm-boids` flocking for the koi.
- `ameobea-three-good-godrays` sunbeams.
- `pmndrs-postprocessing` bloom, grade and depth of field.
- `pmndrs-drei` soft shadows, sky and glass helpers when using React.
- `cloudai-x-threejs-skills` agent skill: Three.js scenes, materials, lighting and post-processing.
- `gokayfem-shader-skills` agent skill: writing the shaders.
- `impertio-studio-threejs-claude-skill-package` agent skill: more Three.js guidance.
- `dmitriygolub-threejs-devtools-mcp` to let the agent inspect the running scene.
- `mrdoob-three-js` the engine all of this runs on; its examples cover shadows, bloom, water and motion.

## Claims
| Claim | Verdict | Why |
|---|---|---|
| Everything is made in code | unverifiable | The caption says so; the code is not shown. |
| Each word visibly changes the scene | sound | The reel shows a before-and-after wipe for the steps. |

## Not seen
- The creator's prompts and code. The prompt lines and build methods here are mine.
- No library for shape grammar or caustics alone was checked; these are written as code.

## Agent instructions
1. Build the plain version first with a fixed camera, a frame-rate readout and one on/off switch per word.
2. Add one word at a time, screenshot before and after, and report the frame-rate cost.
3. Drop a word that cannot be seen at the camera distance or that breaks the frame rate on the target device.
4. Ask the owner before installing, paying, publishing or contacting anyone.

## Check
Each word can be switched on and off, the difference is visible in a screenshot, and the target device stays smooth. This PC has no graphics card, so measure there before promising anything.

## Sources
- https://www.instagram.com/reel/DhSCD86tbrs/ (twentyai.xyz, 55 s; caption and on-screen text read from still frames on 2026-12-27; audio not heard)
