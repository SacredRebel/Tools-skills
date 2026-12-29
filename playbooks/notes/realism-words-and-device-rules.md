---
name: realism-words-and-device-rules
title: Realism words, real textures and the rules of each device
description: A vocabulary of named graphics techniques with what to tell an agent, how to use real textures, and the limits to respect on phones and computers.
status: documented
captured: 2026-12-28
---
# Realism words, real textures and the rules of each device

## Summary
An agent improves a game when it is given a named technique, a place to use it, a device budget and a check. This page is that list. Start with the order of work, pick words from the tables, and obey the device rules before keeping anything.

## When to use
- Someone says make the game look real or make it stand out.
- A new scene, biome or character is about to be built.
- A game runs well on a computer and badly on a phone.

## The working system
1. **Detect the device**: pick a quality tier before loading heavy files.
2. **Freeze a shot**: fixed camera and time, with a screenshot and frame time.
3. **Find the biggest fake**: whatever fills most of the screen gets fixed first.
4. **Work in order**: light, large surfaces, shapes, small detail, air, camera, motion, sound.
5. **One word at a time**: add a switch, compare, measure.
6. **Ship by tier**: low, medium and high presets plus a player setting.

### Light
| Word | What you see | Say to the agent | Runs on |
|---|---|---|---|
| Key light | one clear sun direction and shaped forms | one low warm sun, delete the flat fill lights | phone |
| HDRI image-based lighting | surfaces pick up sky colour | light the scene from one HDRI and match the sun to it | phone |
| Contact shadow | objects stop floating | darken where things touch the ground | phone |
| Ambient occlusion | depth in corners and creases | add baked AO, screen-space AO only on high | mid |
| Cascaded shadows | sharp near shadows, soft coverage far | split the sun shadow into cascades | mid |
| Soft shadows | edges soften with distance | penumbra grows away from the caster | mid |
| Rim light | bright edge separates the hero | back light or fresnel edge on the hero only | phone |
| Bounce light | shadow sides carry colour | bake lightmaps or light probes | phone once baked |
| Emissive with bloom | lamps and magic glow | bloom only real light sources | mid |
| Volumetric light | visible sun shafts | cheap light-shaft cards first | desktop for real volumes |

### Surfaces
| Word | What you see | Say to the agent | Runs on |
|---|---|---|---|
| PBR set | metal, wood, cloth and stone read differently | colour, normal, roughness, metalness on every surface | phone |
| Roughness variation | highlights break up | vary roughness with a map or noise | phone |
| Normal map | small relief without triangles | use normals for grain, mortar and weave | phone |
| Displacement or parallax | real depth in cobbles and bricks | use only on surfaces near the camera | mid |
| Triplanar mapping | no stretched rock on cliffs | project textures from three axes | mid |
| Detail map | stays sharp up close | add a second tiling texture at small scale | phone |
| Anti-tiling | no visible repeat | rotate tiles by noise, add decals | phone |
| Decals | cracks, stains, tracks | project marks where hands, feet and water go | phone |
| Edge wear | used, not new | brighten edges, dirt in crevices | phone if baked |
| Wetness | darker, shinier ground | lower roughness and darken colour where wet | phone |
| Clearcoat | lacquer and car paint | physical material only on hero paint | mid |
| Subsurface or translucency | skin, leaves and snow feel soft | let light pass through from behind | mid |

### Shape and scale
| Word | What you see | Say to the agent | Runs on |
|---|---|---|---|
| Real-world scale | nothing feels like a toy | one unit is one metre, check every model | phone |
| Silhouette pass | shapes read at a glance | fix the outline before adding texture | phone |
| Bevel | edges catch light | bevel every hard edge or fake it in the normal map | phone |
| Greebles | machines gain size | small panels, pipes and bolts | mid |
| Instancing | thousands of objects at once | instance anything repeated | phone |
| Scatter | lived-in ground | stones, litter and tufts along edges and walls | phone, fewer |
| Level of detail | far things stay cheap | swap simpler models and billboards with distance | phone |
| Procedural generation | variety without downloads | seeded code for trees, rocks and buildings | phone |

### Nature, water and weather
| Word | What you see | Say to the agent | Runs on |
|---|---|---|---|
| Procedural grass | ground grows blades | instanced blades, density falls with distance | phone at low density |
| Wind field | the world moves together | one wind function for all foliage and flags | phone |
| Height fog or aerial haze | distance and scale | thicker and bluer with distance, pooled low | phone |
| Gerstner waves | rolling water | several summed waves | phone |
| FFT ocean | real open sea | spectral waves with quality setting | desktop |
| Depth absorption | clear shallows, dark deep | colour water by depth | mid |
| Foam and caustics | water meets land | foam at shallow edges, moving light on the bed | mid |
| Screen space or planar reflection | mirrors on wet ground | planar on flat water, SSR as an option | desktop, planar on mid |
| Atmospheric sky | believable horizon | physical or photographed sky matched to the sun | phone |
| Volumetric clouds | clouds with depth | raymarch at half resolution, billboards on phones | desktop |

### Movement and effects
| Word | What you see | Say to the agent | Runs on |
|---|---|---|---|
| Inverse kinematics | feet and hands meet the world | plant feet on slopes, reach for objects | mid |
| Animation blending | no snapping between moves | cross-fade and layer upper body | phone |
| Cloth or spring bones | capes, tails and manes lag | spring chains before full cloth | phone for chains |
| Anticipation and follow-through | actions have weight | wind up, strike, settle | phone |
| Hit-stop and screen shake | impacts land | freeze a few frames, shake briefly, allow off | phone |
| GPU particles | dust, sparks, petals, spells | pool them, cap the count | mid |
| Soft particles | smoke without hard lines | fade near surfaces using depth | mid |

### Camera and film finish
| Word | What you see | Say to the agent | Runs on |
|---|---|---|---|
| Lens choice (FOV) | less distortion, more presence | pick a field of view on purpose | phone |
| Camera spring | the view feels held | follow with damping and a look-ahead | phone |
| Filmic tone mapping | highlights roll off | AgX or ACES with exposure tuned | phone |
| Colour grade | one mood | choose two colour families and grade last | phone |
| Anti-aliasing (MSAA or TAA) | edges stop crawling | turn on the cheapest that looks clean | phone for MSAA |
| Temporal upscaling | sharp picture from fewer pixels | render low, rebuild full size | WebGPU only |
| Motion blur | speed | blur by velocity, keep the hero sharp | desktop |
| Depth of field | focus and miniature control | menus and cutscenes first | mid |

### Real textures, step by step
| Step | How | What to tell the agent |
|---|---|---|
| Pick a source | Poly Haven and ambientCG first; both are CC0 | list the asset, its link and size |
| Size it in metres | set repeats from the real size of the scan | a brick must be brick sized |
| Colour space | colour maps sRGB; normal, roughness, AO linear | tag every map correctly |
| Compress | KTX2 with Basis: ETC1S for colour, UASTC for normals | report texture memory before and after |
| Resolution | 1K on phones, 2K for hero surfaces on computers | never ship 8K to a browser |
| Make missing ones | procedural recipe, or maps from your own photo | test that it tiles with no seam |

### Device rules
| Rule | Phones | Computers |
|---|---|---|
| Pixels | cap device pixel ratio, render a smaller buffer under load | cap at 2 |
| Textures | 2048 or less, compressed | 4096 only after checking the limit |
| Shadows | blob or one 1024 map | up to 2048, cascades for big worlds |
| Post effects | tone mapping, light bloom | AO, reflections, blur by setting |
| Graphics API | WebGL 2 as the base, WebGPU when present | same, with a fallback |
| Lost context | handle it and reload gently | handle it |
| Motion | follow the reduce-motion setting | same |
| Flashes | no more than three in any second | same |
| Screen | keep controls clear of notches, large touch targets | keyboard and gamepad |

### Prompt to copy
```
Upgrade one scene of my game. Device to satisfy first: <phone or laptop model>.
Keep rules, controls, camera and speed unchanged.
1. Screenshot the scene and print frame time.
2. Name the three things that look most fake.
3. Fix them with these words only: <words from the tables>.
4. One switch per word, screenshot pair and frame time for each.
5. Add low, medium and high presets. Respect reduce motion and the flash limit.
Stop and ask before installing anything or spending money.
```

## Tools
- `pmndrs-detect-gpu` sorts a device into a quality tier.
- `pmndrs-drei` environment light, contact shadows, performance monitor.
- `pmndrs-postprocessing` merged effects.
- `pmndrs-upscaler` temporal upscaling on WebGPU.
- `poly-haven` and `ambientcg` for real textures and skies.
- `donmccurdy-gltf-transform` and `khronosgroup-ktx-software` for compression.
- `vinicortez-vibetexturedesigner`, `kim2091-patina-toolset`, `donaldtuttle-artifexia3d`, `cbevss-procedural-texture-generation`, `kim2091-pbrify-remix` for making textures.
- `junaedkhandakar-game-dev-skill` 100 described upgrades; no licence file, so read it for ideas.
- `scottstts-threejs-awesome-graphics-agent-skills` and `majidmanzarpour-threejs-game-skills` graphics skills for agents.
- `maxliebscher-allweatherjs`, `ck42bb-procedural-clouds-threejs` sky and weather.
- `2600th-web-ocean-3d`, `reed-soul-seedocean`, `baditaflorin-threejs-water-free` oceans.
- `syydaniel-awesome-code-animation` more styles to study.

## Claims
| Claim | Verdict | Why |
|---|---|---|
| Named techniques work better than the word realistic | partly | They can be checked one by one; the gain in model quality was not measured here. |
| Phones have a fixed browser memory limit you can rely on | misleading | No documented cap was found, and developer reports range from about 100 to 500 MB. |
| Every WebGL device handles 4096 textures | partly | MDN gives it as the practical minimum, but memory can still run out. |
| WebGPU is available everywhere | misleading | Firefox support on Linux and Android was still in progress in the pages read. |

## Not seen
- None of the new libraries or skills were installed, run or measured.
- The Runs on column is my own estimate; measure on the real device.
- Touch target and notch advice is general practice, not from a page read for this note.
- Native app and console store rules are not covered.

## Agent instructions
1. Ask for the weakest device before choosing effects.
2. Offer a cheap version for every expensive word.
3. Quote the frame time with every change.
4. Check a repository's licence before copying code or assets.

## Check
On the weakest target device the game holds its frame time on the low preset, loads without a context loss, and each upgrade can be switched off and seen.

## Sources
- https://developer.mozilla.org/docs/Web/API/WebGL_API/WebGL_best_practices (limits, memory, compressed formats, read on 2026-12-28)
- https://web.dev/blog/webgpu-supported-major-browsers (browser support, search result seen on 2026-12-28)
- https://web.dev/learn/accessibility/motion (reduced motion and flashes, search result seen on 2026-12-28)
- https://www.donmccurdy.com/2024/02/11/web-texture-formats/ (texture formats, search result seen on 2026-12-28)
- https://github.com/pmndrs/detect-gpu (tiers, readme read on 2026-12-28)
- https://blog.solaya.ai/blog/webgl-memory-limits-mobile (memory reports, search result seen on 2026-12-28)
