# Topic: Sacred geometry, shaders and spatial motion for creative websites

Shader and WebGL libraries, procedural pattern and noise libraries, three.js and React Three Fiber, scroll-driven and spatial motion, particles, audio-reactive visuals and live-coding tools for geometric, mandala and fractal-style site visuals.

- Entries: 118 across 9 categories
- Categories to also check: [`Creative Coding`](../categories/creative-coding.md), [`3D & Immersive`](../categories/3d-and-immersive.md), [`Video & Motion`](../categories/video-and-motion.md)
- Router: [ROUTER.md](../ROUTER.md)

## Start here (editor's picks for this topic)

- **shaders** (library, Apache-2.0) Zero-dependency canvas shaders that can be installed from npm or designed in Paper _Use when:_ you want ready-made GPU shader backgrounds (mesh gradients, swirls, warps, grain, dithering, voronoi) as drop-in React or vanilla components for hero sections. <https://github.com/paper-design/shaders> `id:paper-design-shaders`
- **drei** (library, MIT) useful helpers for react-three-fiber _Use when:_ building React Three Fiber scenes and you want the standard helper kit: orbit and scroll controls, text, environment, shaders, float and camera rigs. <https://github.com/pmndrs/drei> `id:pmndrs-drei`
- **React Three Fiber** (library, MIT) React renderer for three.js: build 3D scenes as declarative React components. _Use when:_ you want three.js scenes inside a React app, structured as components. <https://github.com/pmndrs/react-three-fiber> `id:pmndrs-react-three-fiber`
- **lygia** (library) LYGIA, it's a granular and multi-language (GLSL, HLSL, Metal, WGSL, WEGL and CUDA) shader library designed for performance and flexibility _Use when:_ you want a granular multi-language shader function library (noise, SDF, shapes, patterns, colour) to build sacred-geometry and procedural patterns. <https://github.com/patriciogonzalezvivo/lygia> `id:patriciogonzalezvivo-lygia`
- **shader-skills** (agent-skill, MIT) Procedural GLSL for AI coding agents. Includes 197 distinct function names across 21 modules, 27 interactive Shadertoy/WebGL2 studies, two WebGPU worlds, a shader bundler and a checker. _Use when:_ you want agent skills with 197 procedural GLSL functions across 21 modules and interactive Shadertoy-style examples to generate shaders. <https://github.com/gokayfem/shader-skills> `id:gokayfem-shader-skills`
- **GSAP** (repository, unknown) GSAP (GreenSock Animation Platform), a JavaScript animation library for the modern web _Use when:_ you need a mature, framework-agnostic JavaScript animation library, including ScrollTrigger scroll animation. <https://github.com/greensock/GSAP> `id:greensock-gsap`
- **lenis** (library, MIT) Smooth scroll as it should be _Use when:_ a site needs buttery smooth scrolling; pairs well with GSAP ScrollTrigger; respect reduced-motion preferences. <https://github.com/darkroomengineering/lenis> `id:darkroomengineering-lenis`
- **thebookofshaders** (collection) Step-by-step guide through the abstract and complex universe of Fragment Shaders. _Use when:_ you or an agent need to learn fragment shaders step by step: shapes, patterns, random, noise and fractional Brownian motion. <https://github.com/patriciogonzalezvivo/thebookofshaders> `id:patriciogonzalezvivo-thebookofshaders`
- **cloudai-x/threejs-skills** (agent-skill, MIT) Agent skills for Three.js covering scene setup, materials, lighting, camera work and keyframe, skeletal and morph-target animation in Claude Code or Cursor. _Use when:_ an agent needs to generate or debug Three.js scenes and animations without trial-and-error on the API. <https://github.com/cloudai-x/threejs-skills> `id:cloudai-x-threejs-skills`
- **hydra** (utility, AGPL-3.0) Livecoding networked visuals in the browser _Use when:_ you want browser live-coding video-synth visuals (feedback, kaleidoscope, oscillators) for generative backgrounds and motion studies. <https://github.com/hydra-synth/hydra> `id:hydra-synth-hydra`

Step-by-step guide: [`workflows/sacred-geometry-and-spatial-motion-toolkit.md`](../../workflows/sacred-geometry-and-spatial-motion-toolkit.md)

**Cautions:** Honour prefers-reduced-motion; cap GPU load and test on a mid-range phone; avoid flashing and strong parallax; there are no ready sacred-geometry presets, so build from maths (golden ratio, polar symmetry, tilings) with shader and noise libraries.

## How to use this file (do not skip)

1. Write down the task as 2-6 needs (for example: caption, animate, render, add sound).
2. Read EVERY group heading below and the full list under each group that could touch a need. Do not stop at the first match; popular tools are not always the best fit.
3. Shortlist 1-3 candidates per need. Prefer entries marked featured in the shortlist, then compare licence, kind, maintenance and fit.
4. Answer with a TOOL PLAN table: need | chosen tool (url) | why it fits | how to use it in this workflow | fallback.
5. Add a line `Considered and rejected:` naming relevant tools you did not pick and why. This proves you read the list.
6. If a need is not covered here, say so and check the related files linked at the top before searching elsewhere.
7. Links are not installed tools. Check licence, security and cost upstream and ask the user before installing, paying or running third-party code.

## Everything tagged for this topic

Large list (118 entries): every entry is listed below in brief. Open the group file for full descriptions of any candidate.

### Agent skills and collections (10) - full detail: [sacred-geometry-and-spatial-motion/agent-skills-and-collections.md](sacred-geometry-and-spatial-motion/agent-skills-and-collections.md)

- **cloudai-x/threejs-skills** (agent-skill): an agent needs to generate or debug Three.js scenes and animations without trial-and-error on the API. `id:cloudai-x-threejs-skills`
- **iart-ai/motion-skills** (collection): you want one install that gives an agent motion-design, animation and programmatic-video know-how across Remotion, Manim and WebGL. `id:iart-ai-motion-skills`
- **shader-skills** (agent-skill): you want agent skills with 197 procedural GLSL functions across 21 modules and interactive Shadertoy-style examples to generate shaders. `id:gokayfem-shader-skills`
- **Awesome Code Animation** (collection): Use to find a project that already produces a look you want. `id:syydaniel-awesome-code-animation`
- **awesome-audio-visualization** (collection): you want a curated list of audio-visualization libraries and demos for audio-reactive site visuals. `id:willianjusten-awesome-audio-visualization`
- **awesome-creative-coding** (collection): you want a curated map of creative-coding tools, tutorials and generative-art resources to find more options. `id:terkelg-awesome-creative-coding`
- **Claude Drawing Skill** (agent-skill): you want an agent to paint or illustrate in code, with exact control, no image model and reproducible output. `id:cloveric-claude-drawing-skill`
- **shader-dev (MiniMax skills)** (agent-skill): writing a custom fullscreen or material shader. `id:minimax-ai-skills-shader-dev`
- **Spline Agent Skill (MCP)** (agent-skill): someone else will maintain the 3D result and you want an editable Spline document, not code, such as an interactive 3D hero. `id:spline-agent-skill`
- **WebGPU Three.js TSL skill** (agent-skill): porting GLSL to TSL or writing WebGPU effects. `id:dgreenheck-webgpu-claude-skill`

### MCP servers and agent tools (1) - full detail: [sacred-geometry-and-spatial-motion/mcp-servers-and-agent-tools.md](sacred-geometry-and-spatial-motion/mcp-servers-and-agent-tools.md)

- **touchdesigner-mcp** (agent-tool): you want an agent to build and control TouchDesigner networks through MCP for real-time visuals. `id:8beeeaaat-touchdesigner-mcp`

### Frameworks, libraries and SDKs (68) - full detail: [sacred-geometry-and-spatial-motion/frameworks-libraries-and-sdks.md](sacred-geometry-and-spatial-motion/frameworks-libraries-and-sdks.md)

- **deck.gl** (library): you want WebGL layers for large geospatial and 3D map visualisations. `id:visgl-deck-gl`
- **drei** (library): building React Three Fiber scenes and you want the standard helper kit: orbit and scroll controls, text, environment, shaders, float and camera rigs. `id:pmndrs-drei`
- **globe.gl** (library): you want a ready 3D globe component with points, arcs, polygons, hex bins, labels and custom 3D objects, the fastest start for a community-node globe. `id:vasturiano-globe-gl`
- **lenis** (library): a site needs buttery smooth scrolling; pairs well with GSAP ScrollTrigger; respect reduced-motion preferences. `id:darkroomengineering-lenis`
- **Lottie Web** (library): you need lightweight vector animations from After Effects playing in a web page instead of video files. `id:airbnb-lottie-web`
- **lygia** (library): you want a granular multi-language shader function library (noise, SDF, shapes, patterns, colour) to build sacred-geometry and procedural patterns. `id:patriciogonzalezvivo-lygia`
- **maplibre-gl-js** (library): you want open-source interactive vector maps in the browser, free of vendor lock-in. `id:maplibre-maplibre-gl-js`
- **ogl** (library): you want a tiny, dependency-free WebGL library for custom shader sites where three.js is too heavy. `id:oframe-ogl`
- **p5.js** (library): you want to sketch generative visuals or learn creative coding in the browser. `id:processing-p5-js`
- **postprocessing** (library): adding film looks and effects to a three.js render. `id:pmndrs-postprocessing`
- **React Three Fiber** (library): you want three.js scenes inside a React app, structured as components. `id:pmndrs-react-three-fiber`
- **shaders** (library): you want ready-made GPU shader backgrounds (mesh gradients, swirls, warps, grain, dithering, voronoi) as drop-in React or vanilla components for hero  `id:paper-design-shaders`
- **three-globe** (library): you want the globe as a reusable three.js object to place inside your own scene, camera and effects. `id:vasturiano-three-globe`
- **three.js** (library): you need to put interactive 3D graphics on a web page. `id:mrdoob-three-js`
- **three.quarks** (library): a three.js scene needs particle trails, smoke or sparks. `id:alchemist0823-three-quarks`
- **tsParticles** (library): a web page needs confetti, fireworks, snow or ambient particle effects with a framework wrapper. `id:tsparticles-tsparticles`
- **audioMotion-analyzer** (library): you need an accurate, good-looking spectrum display; AGPL licence. `id:audiomotion-analyzer`
- **Babylon.js** (framework): building interactive 3D motion for the web beyond three.js. `id:babylonjs-babylon-js`
- **breakable.js** (library): a showpiece collapse on a strong GPU; very new. `id:adriisuizo-breakable-js`
- **Butterchurn** (library): you want rich ready-made audio-reactive visuals in a web app with little work. `id:butterchurn`
- **canvas-sketch** (framework): you want a framework for generative artwork with export of high-resolution images and video. `id:mattdesl-canvas-sketch`
- **canvas-sketch-util** (library): you want maths and random helpers for generative pattern code. `id:mattdesl-canvas-sketch-util`
- **canvas-ui** (component-library): you want creative canvas components where WebGL effects run over real HTML in React, Vue, Svelte or vanilla. `id:davidhdev-canvas-ui`
- **cesium** (library): you need a 3D globe or 3D geospatial scene in the browser. `id:cesiumgs-cesium`
- **Checkboxland** (library): you want to render graphics or animation out of HTML checkboxes. `id:checkboxland`
- **cobe** (library): you want a tiny 5KB WebGL globe with markers for hero sections and lightweight community maps. `id:shuding-cobe`
- **d3-geo-voronoi** (library): you want Voronoi and Delaunay tessellations on a sphere for globe-style geometric visuals. `id:fil-d3-geo-voronoi`
- **dioramas** (framework): you want a framework for cinematic interactive 3D websites built with AI-generated assets. `id:blendi-remade-dioramas`
- **encom-globe** (library): you want a sci-fi hologram-style globe look to borrow from. `id:arscan-encom-globe`
- **engine** (library): you want an open-source WebGL and WebGPU 3D engine with an editor for interactive 3D web experiences. `id:playcanvas-engine`
- **FastNoiseLite** (library): you want a fast portable noise library (Perlin, simplex, cellular) in JS, GLSL and other languages for organic motion fields. `id:auburn-fastnoiselite`
- **GL Transitions** (library): you need ready-made shader transitions between clips or scenes instead of writing your own GLSL. `id:github-gl-transitions-gl-transitions`
- **glsl-atmosphere** (library): you want a believable sky without a full atmosphere library. `id:wwwtyro-glsl-atmosphere`
- **immersive-web-sdk** (framework): you want WebXR experiences with spatial UI, hand interactions and locomotion on top of three.js. `id:meta-immersive-web-sdk`
- **L7** (library): you want large-scale WebGL geospatial layers with simple declarative config. `id:antvis-l7`
- **liquid-logo** (library): you want to turn a logo into a flowing liquid-metal effect on a landing page with Paper Shaders. `id:paper-design-liquid-logo`
- **locomotive-scroll** (library): you want viewport detection and parallax with smooth scrolling. `id:locomotivemtl-locomotive-scroll`
- **Manim Community** (framework): you need programmatic, precise animations for math, science or algorithm explainers. `id:manimcommunity-manim`
- **mapbox-gl-js** (library): you want a polished globe-capable vector map; note the v2 and later licence needs a Mapbox token and terms, so MapLibre is the open alternative. `id:mapbox-mapbox-gl-js`
- **nannou** (framework): you want a Rust creative-coding framework for generative art and native visual pieces. `id:nannou-org-nannou`
- **openFrameworks** (framework): you want a C++ creative-coding toolkit for installations and heavy real-time visuals outside the browser. `id:openframeworks-openframeworks`
- **Phaser** (framework): Use for 2D games that must run in the browser or embed in web pages. `id:phaser`
- **pixijs** (library): you want the fastest 2D WebGL and WebGPU renderer for rich animated canvas UI and particle-heavy pages. `id:pixijs-pixijs`
- **psrdnoise** (library): animated water, clouds or lava need good noise. `id:stegu-psrdnoise`
- **pts** (library): you want a compact TypeScript library for geometry, canvas or SVG visuals, particles and pattern studies. `id:williamngan-pts`
- **r3f-scroll-rig** (library): you want 3D meshes synced with DOM elements while scrolling. `id:14islands-r3f-scroll-rig`
- **raytk** (library): you want a raymarching shader toolkit inside TouchDesigner for fractal and geometric forms. `id:t3kt-raytk`
- **react-globe.gl** (library): your app is React and you want globe.gl as a component. `id:vasturiano-react-globe-gl`
- **regl** (library): you want functional, stateless WebGL for fast custom visuals such as fractals, particles and procedural patterns. `id:regl-project-regl`
- **rive-react** (library): using Rive animations in a React app. `id:rive-app-rive-react`
- **samila** (library): you want a Python generator for seeded mathematical art images. `id:sepandhaghighi-samila`
- **screen-space-reflections** (library): reading an older WebGL SSR implementation; prefer three.js SSRNode for new work. `id:0beqz-screen-space-reflections`
- **shader-doodle** (library): you want a web component that renders a Shadertoy-style GLSL shader inside any HTML page. `id:mmmerl-shader-doodle`
- **shader-park-core** (library): you want to write real-time 2D and 3D shaders in plain JavaScript (SDF shapes, raymarching) without writing GLSL. `id:shader-park-shader-park-core`
- **sigma.js** (library): you need to draw very large community graphs (thousands of nodes) fast in 2D. `id:jacomyal-sigma-js`
- **space-3d** (library): a browser 3D scene needs this effect. `id:wwwtyro-space-3d`
- **SwiftUIShaders** (library): you want 41 drop-in SwiftUI Metal shader effects such as kaleidoscope, holographic foil and neon for iOS motion polish. `id:krispuckett-swiftuishaders`
- **Theatre.js** (library): you need detailed, editable keyframe animation for the web or Three.js scenes with a visual timeline. `id:theatre-js-theatre`
- **three-csm** (library): an older WebGL project needs sharp sun shadows over a large area. `id:vhawk-three-csm`
- **THREE-CustomShaderMaterial** (library): a browser 3D scene needs this effect. `id:farazzshaikh-three-custom-shader-material`
- **three-gpu-pathtracer** (library): Use for photo-like stills inside a web 3D scene. `id:gkjohnson-three-gpu-pathtracer`
- **twgl.js** (library): you want a tiny helper layer over raw WebGL for shader experiments without a full engine. `id:greggman-twgl-js`
- **Vanta** (library): a landing page or site needs an animated interactive background quickly; test mobile performance and note the maintenance status before committing. `id:vanta`
- **VFX-JS** (library): adding shader effects to web elements. `id:fand-vfx-js`
- **WebGL Fluid Simulation** (library): a browser 3D scene needs this effect. `id:paveldogreat-webgl-fluid-simulation`
- **webgl-noise** (library): a shader needs noise with no dependency. `id:ashima-webgl-noise`
- **WebWorldWind** (library): you want an open NASA SDK for a 3D globe with terrain and imagery layers. `id:nasaworldwind-webworldwind`
- **xeokit SDK** (sdk): building a browser BIM viewer that must open large IFC or point-cloud files fast without a game engine. `id:xeokit-sdk`

### Apps, platforms, APIs and websites (18) - full detail: [sacred-geometry-and-spatial-motion/apps-platforms-apis-and-websites.md](sacred-geometry-and-spatial-motion/apps-platforms-apis-and-websites.md)

- **hydra** (utility): you want browser live-coding video-synth visuals (feedback, kaleidoscope, oscillators) for generative backgrounds and motion studies. `id:hydra-synth-hydra`
- **Bomomo** (website): Explore playful procedural drawing behaviors and creative web interaction patterns. `id:bomomo-interactive-drawing`
- **cables** (platform): you want to prototype audio-reactive visuals by patching nodes before writing code. `id:cables-gl`
- **GAVETA apartment picker (Daniil Filatov)** (website): Use as a design reference for a property picker; the maker's terms forbid reselling it as a template. `id:filatov-gaveta-web-system`
- **glslViewer** (utility): you want a console GLSL sandbox to live-edit 2D and 3D shaders quickly. `id:patriciogonzalezvivo-glslviewer`
- **Lando Norris official site (OFF+BRAND)** (website): collecting references for high-end interactive site design, especially cursor-driven 3D reveals. `id:lando-norris-site`
- **Patatap** (website): Explore immediate sound-reactive visual patterns and keyboard-driven motion interaction. `id:patatap-sound-animation`
- **Shadertoy** (platform): Use for learning shader techniques, prototyping visual effects and finding proven approaches to rendering problems. `id:shadertoy`
- **Silk — WeaveSilk** (website): Experiment with symmetric light-trail art and study real-time generative visual interactions. `id:weavesilk-generative-art`
- **Spector.js** (app): finding why a frame is expensive or a pass is wrong. `id:babylonjs-spector-js`
- **Spectro** (app): you want a fast scrolling spectrogram as a reference or starting point. `id:spectro`
- **Sverchok** (utility): shapes such as domes, lattices or sacred geometry should be driven by rules. `id:nortikin-sverchok`
- **Synesthesia** (app): you want a finished tool for performing audio-reactive visuals live. `id:synesthesia-live`
- **Thisissand** (website): Experiment with particle-like drawing, layered gradients and soothing interactive visuals. `id:thisissand-digital-sand`
- **TouchDesigner** (app): building live or installation visuals from audio at a professional level on a desktop. `id:touchdesigner`
- **Trevor Noah official site (OFF+BRAND)** (website): collecting references for collage-style interactive art direction rather than conventional grid layouts. `id:trevor-noah-site`
- **tsl-Uniform-UI-Vite-Plugin** (utility): you want automatic Tweakpane controls for your three.js shader uniforms while tuning visuals. `id:bhushan6-tsl-uniform-ui-vite-plugin`
- **xeokit BIM viewer** (app): people must view a model in the browser. `id:xeokit-xeokit-bim-viewer`

### Learning, examples and other (21) - full detail: [sacred-geometry-and-spatial-motion/learning-examples-and-other.md](sacred-geometry-and-spatial-motion/learning-examples-and-other.md)

- **GSAP** (repository): you need a mature, framework-agnostic JavaScript animation library, including ScrollTrigger scroll animation. `id:greensock-gsap`
- **Bending Sandbox** (repository): Use as a starting point for elemental powers. `id:achrefelouafi-avatarcastingabilitiesthreejs`
- **Elemental Sandbox (line casting)** (repository): Use for aimed line and area spells. `id:achrefelouafi-linearabiltycastingthreejs`
- **FluffyGrass** (example): you want good grass that runs on weak hardware. `id:thebenezer-fluffygrass`
- **GetLayers 3D Scenes** (gallery): you want cinematic 3D scene designs and the prompts behind them as inspiration or a starting point. `id:getlayers-3d-scenes`
- **matrix** (example): you want a polished web implementation of the Matrix code-rain effect as a reference for shader and canvas text effects. `id:rezmason-matrix`
- **motion** (repository): you want a modern animation library for React or plain JavaScript (formerly Framer Motion). `id:motiondivision-motion`
- **motion canvas** (repository): you want to build animated explainer visuals as code and preview them in an editor. `id:motion-canvas-motion-canvas`
- **ocean** (example): you want a simple ocean shader to read; unmaintained. `id:jbouny-ocean`
- **Patatap** (repository): Study the open-source code of a sound-triggered visual animation playground. `id:github-jonobr1-patatap`
- **Spark (fork)** (repository): you want Gaussian splats inside a three.js scene; for current releases prefer the upstream repository. `id:storytold-spark`
- **terra** (example): reading how blade grass follows a heightmap. `id:spacejack-terra`
- **three-rc** (example): studying how radiance cascades work in a three.js scene. `id:codyjasonbennett-three-rc`
- **threejs-audio-reactive-visual** (example): you want a clean example of wiring audio analysis to three.js geometry and shaders. `id:threejs-audio-reactive-visual`
- **threejs-water** (example): a pool or small water body needs to look clear and responsive. `id:jeantimex-threejs-water`
- **WaterThreeJS** (repository): Use for water worlds and water powers. `id:achrefelouafi-waterthreejs`
- **Wavefield** (example): you want a shader-based starting point for cymatics-style visuals driven by live sound. `id:wavefield`
- **waves** (example): you want a compact WebGL FFT ocean example. `id:dli-waves`
- **Web Audio Spectrogram** (example): you want a small, permissively licensed spectrogram example to adapt. `id:borismus-spectrogram`
- **webgl-water** (example): learning how heightfield water and caustics are done. `id:evanw-webgl-water`
- **woscope** (example): you want to draw harmonic ratios as Lissajous figures, where pure intervals make stable shapes. `id:woscope`

