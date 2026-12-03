# Sacred geometry and spatial motion: a toolkit for creative website UI and UX

For the owner and agents building sites with geometric, mandala, fractal and "spatial" visuals. Start from `routing/topics/sacred-geometry-and-spatial-motion.md`. Every tool named here is in `catalog/tools.json`. Nothing was run end to end; build one small scene first. Companion pages: `workflows/motion-design-toolkit.md` and `workflows/website-polish-ui-ux-motion-toolkit.md`.

## Short answer
No catalog tool ships ready-made "sacred geometry" presets. The practical route is to generate the shapes from their maths (golden ratio, polar symmetry, circle packings, tilings) and render them with a shader or canvas library, then add motion and scroll. The catalog covers every layer of that stack.

## The stack by layer
| Layer | Tools | Use for |
|---|---|---|
| Shader backgrounds (fastest win) | `paper-design/shaders`, `paper-design/liquid-logo`, `DavidHDev/canvas-ui`, `DavidHDev/react-bits` | Drop-in animated mesh, swirl and warp backgrounds for hero sections |
| Shader writing | `lygia` (noise, SDF, shapes, patterns), `thebookofshaders` (learn), `gokayfem/shader-skills` (agent skill), `shader-park-core` (shaders in JavaScript), `shader-doodle`, `glslViewer`, `FastNoiseLite` | Flower of life, Metatron's cube, mandalas, kaleidoscope folds, fractal noise |
| Low-level WebGL | `oframe/ogl`, `regl`, `twgl.js`, `PixiJS` | Light custom renderers when three.js is too heavy |
| 3D and spatial | `three.js`, `react-three-fiber`, `pmndrs/drei`, `pmndrs/postprocessing`, `PlayCanvas`, `Spline` skill, `cloudai-x/threejs-skills`, `dioramas`, `immersive-web-sdk` | Depth, camera moves, WebXR, cinematic 3D pages |
| Particles and fields | `tsparticles`, `three.quarks`, `vfx-js` | Ambient particle geometry and cursor effects |
| Scroll and timeline | `GSAP` (+ skills), `Motion`, `Theatre.js`, `r3f-scroll-rig`, `Lenis`, `Locomotive Scroll` | Scroll-scrubbed rotation, zoom and reveal sequences |
| Generative and maths | `p5.js`, `paper.js`, `pts`, `d3-geo-voronoi`, `samila`, `awesome-creative-coding` | Tilings, spirographs, Voronoi, seeded art |
| Audio-reactive | `Tone.js`, `awesome-audio-visualization`, `patatap` | Cymatics-style visuals that follow sound |
| Live coding and installations | `hydra`, `TouchDesigner` MCP and `raytk`, `nannou`, `openFrameworks` | Prototyping looks fast, or non-web pieces |
| Vector motion | `Rive`, `Lottie` and the LottieFiles motion skill, `manim`, `motion-canvas` | Icon and diagram animation, rendered video |

## Recipes (the maths)
- **Flower of life:** circles of equal radius centred on a hex lattice; draw with SVG or a shader using distance to the nearest lattice point.
- **Metatron's cube:** join the 13 circle centres of the fruit of life; animate stroke-dashoffset or a shader line mask.
- **Golden spiral and phyllotaxis:** angle n x 137.5 degrees, radius c x sqrt(n); great for particle layouts.
- **Mandala or kaleidoscope:** fold polar angle into N segments (`mod(angle, 2pi/N)`), mirror alternate segments, then draw anything inside one wedge.
- **Islamic tilings:** build from a grid of stars and polygons; Voronoi and Delaunay tools give organic variants.
- **Fractals:** iterate in a fragment shader with a capped loop count; reuse `FastNoiseLite` or `lygia` fractal Brownian motion for organic depth.

## UI and UX uses
Hero backgrounds, loaders, section dividers, cursor trails, scroll-linked rotation, logo reveals, 404 pages, audio-reactive sections, and 3D product or portfolio stages. Keep the geometry as decoration; content and navigation stay plain HTML.

## Safety, accessibility and performance
- Honour `prefers-reduced-motion`: swap animation for a static frame.
- Avoid flashing (keep under three flashes a second) and strong parallax or spinning that can trigger vestibular symptoms.
- Set a GPU budget: cap pixel ratio at 1.5 to 2, limit shader loop counts, pause when the tab is hidden or the canvas is off screen, and test on a mid-range phone.
- Provide a fallback (static image or CSS gradient) when WebGL is unavailable; keep text contrast over animated backgrounds.
- Do not claim spiritual or medical effects; use geometry as visual design.
- Check licences of each library and of any shader snippets you copy.

## Agent hand-off prompt
```
Read https://tools-skills.vercel.app/ROUTER.md, then routing/topics/sacred-geometry-and-spatial-motion.md, workflows/sacred-geometry-and-spatial-motion-toolkit.md and workflows/motion-design-toolkit.md in https://github.com/SacredRebel/Tools-skills. I am building [page or section] with sacred geometry (flower of life, mandala, golden spiral, Metatron's cube). Give me a TOOL PLAN: a shader or canvas layer (name one library), a motion and scroll layer, a spatial or 3D layer only if it adds value, the maths for each shape, and fallbacks. Include performance budgets, prefers-reduced-motion handling and a "Considered and rejected" line. Build one hero scene first and show me before adding more.
```
