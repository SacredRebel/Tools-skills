---
name: lookdev-numbers-for-agents
title: Technique words and checkable numbers for realistic scenes
description: A vocabulary and number table that turns "make it realistic" into instructions an agent can check, drawn from Blender and Three.js sources.
status: documented
captured: 2026-12-27
---
# Technique words and checkable numbers for realistic scenes

## Summary
Agents follow named techniques and numbers far better than the word realistic. These come mainly from the OpenEyes Blender skill and the Mint Three.js guide; the Blender values transfer to assets and baked scenes, and roughly to Three.js materials.

## When to use
- Writing a prompt or a review checklist for scene lighting, materials or camera.

## The working system
1. **Name the technique**: tone mapping, image-based lighting, contact shadows, ambient occlusion, roughness variation, bevels, aerial haze, depth of field, restraint in bloom.
2. **Attach a number**: take it from the table below.
3. **Ask for proof**: a screenshot and the value actually set in code.

### How to build it
| Item | How | What to tell the agent |
|---|---|---|
| Base colour | linear value 0.03 to 0.85 | no pure black or white surfaces |
| Roughness | 0.2 to 0.9, varied 5 to 15%; glass 0.02 to 0.08 | add a roughness map or noise |
| Glass IOR | 1.45 to 1.52 | use real glass values |
| Key to fill | day 2:1 to 3:1, night 4:1 to 8:1 | never light flat from all sides |
| Colour temperature | warm lamp 2200 to 2700 K, midday sun 5000 to 5800 K, sky 7000 to 10000 K | warm sun, cool shadows |
| Camera | interior height 1.2 to 1.6 m; 24 to 28 mm overview, 35 to 50 mm hero (36 mm sensor) | convert to vertical FOV for Three.js |
| Bevels | 0.5 to 1 mm small props, 2 to 5 mm furniture | no razor edges |
| Saturation | large surfaces under about 30% | keep big areas muted |
| Three.js start | exposure 1.0, environment intensity about 0.85, sun 2 to 3.5 with environment light | tune from these, not from zero |
| Bloom | threshold 1.0, only true emitters above it | bloom lights, not the whole frame |

## Tools
- `openeyesai-claude-blender-skills` the number list and critic loop.
- `bartindigital-blender-hyperrealism-skill` photoreal Blender rules.
- `mint-threejs-lighting-guide` Three.js values.
- `askalice-threejs-photoreal-issue` Blender setting to Three.js feature map.
- `ryanfitzpatrickio-ai-prompts-takeaways` how to phrase constraints.
- `ambientcg` PBR textures.
- `poly-haven` HDRIs and models.

## Claims
| Claim | Verdict | Why |
|---|---|---|
| Numbers give better results than adjectives | partly | Reasonable and used by several skills, but not measured here. |
| These values are physically right everywhere | partly | They are art-direction defaults for rooms; outdoor and stylised scenes differ. |

## Not seen
- The hyperrealism skill's reference files with its own values.
- Applying Blender numbers to Three.js is my inference; light units differ (a glTF sun exported from Blender needs dividing by 683).

## Agent instructions
1. Quote the value you set and where.
2. Change one group at a time and screenshot.
3. A stylised art direction from the owner overrides this table.

## Check
A reviewer can read each row's value out of the code or material and see no clipped or crushed areas in the screenshot.

## Sources
- https://github.com/OpenEyesAI/claude-blender-skills/blob/main/skills/asset-brain-taste/SKILL.md (numbers, read on 2026-12-27)
- https://docs.mint.gg/guides/threejs-lighting-shadows-pbr-environment-maps-and-postprocessing-guide (Three.js values, read on 2026-12-27)
- https://paprika3d.com/docs/guides/threejs-looks-different-from-blender (light units, read on 2026-12-27)
