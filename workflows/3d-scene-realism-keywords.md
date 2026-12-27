# Words that make a generated 3D scene look real

"Make it look real" or "make it epic" does not tell an agent what is missing. Name the technique instead, add one at a time, and compare before and after. These words come from four Instagram reels showing three.js games and scenes (seen 2026-12-27); the grouping and notes here are ours. The reels' own prompts were not collected.

## Surfaces and shape
- Procedural noise: breaks up flat colour (snow, rock, ground).
- Procedural textures: wood grain, bark, moss made in code.
- PBR materials, roughness and normal maps: how a surface catches light and how bumpy it looks.
- Displacement mapping: moves the geometry itself (cliffs, asteroids).
- Greebles: small panels and vents that give machines scale.
- Alpha masking: leaves and ferns cut out of flat cards.
- Subsurface scattering: light passing into snow, skin, leaves.

## Light and shadow
- HDRI sky, soft shadows (PCSS), ambient occlusion, planar reflection, volumetric light, emissive with bloom, colour grade.

## Air, water and sky
- Gerstner waves, Jacobian foam, flow maps, particles, atmosphere, raymarched clouds, volumetric nebula, fractal lightning.

## Motion and structure
- Inverse kinematics (grabbing limbs), buoyancy, Voronoi fracture (breaking apart), motion blur.
- Fractal trees (branching), GPU instancing (many copies cheaply).

## Prompt to try
Build [scene] in three.js with a switch for each of these techniques: [list]. Turn them on one at a time, keep the same camera, and show me a screenshot after each. Keep it running smoothly on a laptop and say which switches cost the most.

## Sources
- https://www.instagram.com/reel/DhbFapateJF/ (snow rally)
- https://www.instagram.com/reel/DhW7PdXTx3u/ (pirate chase)
- https://www.instagram.com/reel/DhcADdhgt-P/ (space race)
- https://www.instagram.com/reel/DhPKVtHNrFF/ (jungle cabin)
