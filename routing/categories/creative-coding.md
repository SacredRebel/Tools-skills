# Category: Creative Coding

Animation libraries, generative art, physics and particles for the web.

- Entries: 98 | Featured: 12
- Related topics (cross-category, read these too when they match): [`motion`](../topics/motion.md), [`web-3d-and-creative-coding`](../topics/web-3d-and-creative-coding.md), [`website-polish-ui-ux-and-motion`](../topics/website-polish-ui-ux-and-motion.md), [`sacred-geometry-and-spatial-motion`](../topics/sacred-geometry-and-spatial-motion.md), [`sound-wave-music-studio-app`](../topics/sound-wave-music-studio-app.md), [`sacred-geometry-music-interfaces`](../topics/sacred-geometry-music-interfaces.md), [`whiteboards-canvases-and-dashboards`](../topics/whiteboards-canvases-and-dashboards.md), [`sound-and-visual-sound-pipeline`](../topics/sound-and-visual-sound-pipeline.md)
- Router: [ROUTER.md](../ROUTER.md)

## How to use this file (do not skip)

1. Write down the task as 2-6 needs (for example: caption, animate, render, add sound).
2. Read EVERY group heading below and the full list under each group that could touch a need. Do not stop at the first match; popular tools are not always the best fit.
3. Shortlist 1-3 candidates per need. Prefer entries marked featured in the shortlist, then compare licence, kind, maintenance and fit.
4. Answer with a TOOL PLAN table: need | chosen tool (url) | why it fits | how to use it in this workflow | fallback.
5. Add a line `Considered and rejected:` naming relevant tools you did not pick and why. This proves you read the list.
6. If a need is not covered here, say so and check the related files linked at the top before searching elsewhere.
7. Links are not installed tools. Check licence, security and cost upstream and ask the user before installing, paying or running third-party code.

## Shortlist: featured picks (read first)

- **hydra** (utility, AGPL-3.0) Livecoding networked visuals in the browser _Use when:_ you want browser live-coding video-synth visuals (feedback, kaleidoscope, oscillators) for generative backgrounds and motion studies. <https://github.com/hydra-synth/hydra> `id:hydra-synth-hydra`
- **islamic-patterns** (app, MIT) Generate Islamic geometric star patterns and interlaced girih strapwork from tilings of polygons, with Hankin's polygons-in-contact method, and save them as SVG or PNG. _Use when:_ you want a girih and star pattern generator (tiling plus contact angle) with SVG and PNG export, to generate many sacred-geometry patterns for backgrounds and loaders. <https://github.com/evoluteur/islamic-patterns> `id:evoluteur-islamic-patterns`
- **Konva** (library, MIT) HTML5 canvas 2D framework with a scene graph, events, drag behavior, transforms, animation, serialization and export for custom editors and whiteboards. _Use when:_ you need full control over high-performance 2D rendering, hit testing, shapes, layers and custom whiteboard interactions. <https://github.com/konvajs/konva> `id:konvajs-konva`
- **lenis** (library, MIT) Smooth scroll as it should be _Use when:_ a site needs buttery smooth scrolling; pairs well with GSAP ScrollTrigger; respect reduced-motion preferences. <https://github.com/darkroomengineering/lenis> `id:darkroomengineering-lenis`
- **lygia** (library) LYGIA, it's a granular and multi-language (GLSL, HLSL, Metal, WGSL, WEGL and CUDA) shader library designed for performance and flexibility _Use when:_ you want a granular multi-language shader function library (noise, SDF, shapes, patterns, colour) to build sacred-geometry and procedural patterns. <https://github.com/patriciogonzalezvivo/lygia> `id:patriciogonzalezvivo-lygia`
- **Motion** (website) Documentation for the Motion animation library for JavaScript, React and Vue, including springs and scroll animation. _Use when:_ animating web UI with a modern library. <https://motion.dev/> `id:motion-dev`
- **ogl** (library) Minimal WebGL Library _Use when:_ you want a tiny, dependency-free WebGL library for custom shader sites where three.js is too heavy. <https://github.com/oframe/ogl> `id:oframe-ogl`
- **p5.js** (library) Free, open-source JavaScript library for accessible creative coding, in the Processing tradition. _Use when:_ you want to sketch generative visuals or learn creative coding in the browser. <https://github.com/processing/p5.js> `id:processing-p5-js`
- **shader-skills** (agent-skill, MIT) Procedural GLSL for AI coding agents. Includes 197 distinct function names across 21 modules, 27 interactive Shadertoy/WebGL2 studies, two WebGPU worlds, a shader bundler and a checker. _Use when:_ you want agent skills with 197 procedural GLSL functions across 21 modules and interactive Shadertoy-style examples to generate shaders. <https://github.com/gokayfem/shader-skills> `id:gokayfem-shader-skills`
- **shaders** (library, Apache-2.0) Zero-dependency canvas shaders that can be installed from npm or designed in Paper _Use when:_ you want ready-made GPU shader backgrounds (mesh gradients, swirls, warps, grain, dithering, voronoi) as drop-in React or vanilla components for hero sections. <https://github.com/paper-design/shaders> `id:paper-design-shaders`
- **StarPatterns** (example) Islamic Star Patterns Code from http://www.cgl.uwaterloo.ca/csk/projects/starpatterns/ _Use when:_ you want a clear p5.js implementation of Hankin and Kaplan polygons-in-contact star patterns to port into three.js or shaders. <https://github.com/CodingTrain/StarPatterns> `id:codingtrain-starpatterns`
- **tsParticles** (library, MIT) Lightweight, dependency-free TypeScript library for creating particles and emitters, ready for the browser and for React, Vue, Angular, Svelte and more. _Use when:_ a web page needs confetti, fireworks, snow or ambient particle effects with a framework wrapper. <https://github.com/tsparticles/tsparticles> `id:tsparticles-tsparticles`

## Full list by group (every entry in this category)

Large list (98 entries): every entry is listed below in brief. Open the group file for full descriptions of any candidate.

### Agent skills and collections (7) - full detail: [creative-coding/agent-skills-and-collections.md](creative-coding/agent-skills-and-collections.md)

- **shader-skills** (agent-skill): you want agent skills with 197 procedural GLSL functions across 21 modules and interactive Shadertoy-style examples to generate shaders. `id:gokayfem-shader-skills`
- **awesome-audio-visualization** (collection): you want a curated list of audio-visualization libraries and demos for audio-reactive site visuals. `id:willianjusten-awesome-audio-visualization`
- **awesome-creative-coding** (collection): you want a curated map of creative-coding tools, tutorials and generative-art resources to find more options. `id:terkelg-awesome-creative-coding`
- **Claude Drawing Skill** (agent-skill): you want an agent to paint or illustrate in code, with exact control, no image model and reproducible output. `id:cloveric-claude-drawing-skill`
- **MotionVariants** (collection): you want ready-made Framer Motion variants to paste into a project. `id:chrisabdo-motionvariants`
- **papercraft** (agent-skill): an agent should build pop-up paper-style games, scenes, pages or animations. `id:xikhar-papercraft`
- **umbrella** (collection): you want a large set of small TypeScript packages for geometry, colour, hex grids and generative systems. `id:thi-ng-umbrella`

### MCP servers and agent tools (1) - full detail: [creative-coding/mcp-servers-and-agent-tools.md](creative-coding/mcp-servers-and-agent-tools.md)

- **touchdesigner-mcp** (agent-tool): you want an agent to build and control TouchDesigner networks through MCP for real-time visuals. `id:8beeeaaat-touchdesigner-mcp`

### Frameworks, libraries and SDKs (57) - full detail: [creative-coding/frameworks-libraries-and-sdks.md](creative-coding/frameworks-libraries-and-sdks.md)

- **Konva** (library): you need full control over high-performance 2D rendering, hit testing, shapes, layers and custom whiteboard interactions. `id:konvajs-konva`
- **lenis** (library): a site needs buttery smooth scrolling; pairs well with GSAP ScrollTrigger; respect reduced-motion preferences. `id:darkroomengineering-lenis`
- **lygia** (library): you want a granular multi-language shader function library (noise, SDF, shapes, patterns, colour) to build sacred-geometry and procedural patterns. `id:patriciogonzalezvivo-lygia`
- **ogl** (library): you want a tiny, dependency-free WebGL library for custom shader sites where three.js is too heavy. `id:oframe-ogl`
- **p5.js** (library): you want to sketch generative visuals or learn creative coding in the browser. `id:processing-p5-js`
- **shaders** (library): you want ready-made GPU shader backgrounds (mesh gradients, swirls, warps, grain, dithering, voronoi) as drop-in React or vanilla components for hero  `id:paper-design-shaders`
- **tsParticles** (library): a web page needs confetti, fireworks, snow or ambient particle effects with a framework wrapper. `id:tsparticles-tsparticles`
- **Animate.css** (library): you need quick CSS animation classes. `id:animate-css-animate-css`
- **AnimXYZ** (library): you want composable CSS animations. `id:ingram-projects-animxyz`
- **audioMotion-analyzer** (library): you need an accurate, good-looking spectrum display; AGPL licence. `id:audiomotion-analyzer`
- **AutoAnimate** (library): you want instant smooth transitions on list changes. `id:formkit-auto-animate`
- **awesome-reveal** (library): you want reveal-on-scroll animations for React, Vue, Astro or plain JavaScript. `id:awesome-reveal-awesome-reveal`
- **Butterchurn** (library): you want rich ready-made audio-reactive visuals in a web app with little work. `id:butterchurn`
- **canvas-sketch** (framework): you want a framework for generative artwork with export of high-resolution images and video. `id:mattdesl-canvas-sketch`
- **canvas-sketch-util** (library): you want maths and random helpers for generative pattern code. `id:mattdesl-canvas-sketch-util`
- **canvas-ui** (component-library): you want creative canvas components where WebGL effects run over real HTML in React, Vue, Svelte or vanilla. `id:davidhdev-canvas-ui`
- **Checkboxland** (library): you want to render graphics or animation out of HTML checkboxes. `id:checkboxland`
- **css-doodle** (library): generating pattern art and loops with CSS. `id:css-doodle-css-doodle`
- **cursor-effects** (library): you want playful cursor effects for a site; use sparingly for accessibility and performance. `id:tholman-cursor-effects`
- **d3-geo-voronoi** (library): you want Voronoi and Delaunay tessellations on a sphere for globe-style geometric visuals. `id:fil-d3-geo-voronoi`
- **FastNoiseLite** (library): you want a fast portable noise library (Perlin, simplex, cellular) in JS, GLSL and other languages for organic motion fields. `id:auburn-fastnoiselite`
- **hairline** (library): you want isometric line figures that respond to the pointer in React. `id:lucasmarkes-hairline`
- **liquid-logo** (library): you want to turn a logo into a flowing liquid-metal effect on a landing page with Paper Shaders. `id:paper-design-liquid-logo`
- **lissajous** (library): you want programmatic audio performance and Lissajous patterns in the browser. `id:kylestetz-lissajous`
- **locomotive-scroll** (library): you want viewport detection and parallax with smooth scrolling. `id:locomotivemtl-locomotive-scroll`
- **Material Line Icons (line-md)** (library): you need ready animated icons. `id:cyberalien-line-md`
- **Matter.js** (library): a web animation, game or interactive piece needs believable 2D collisions and gravity. `id:liabru-matter-js`
- **Motion for Vue** (library): animating a Vue app. `id:motiondivision-motion-vue`
- **nannou** (framework): you want a Rust creative-coding framework for generative art and native visual pieces. `id:nannou-org-nannou`
- **next-view-transitions** (library): you want the CSS View Transitions API in the Next.js App Router. `id:shuding-next-view-transitions`
- **openFrameworks** (framework): you want a C++ creative-coding toolkit for installations and heavy real-time visuals outside the browser. `id:openframeworks-openframeworks`
- **perfect-freehand** (library): implementing pen input in a custom whiteboard and you want polished pressure-sensitive strokes without designing stroke smoothing geometry yourself. `id:steveruizok-perfect-freehand`
- **pixijs** (library): you want the fastest 2D WebGL and WebGPU renderer for rich animated canvas UI and particle-heavy pages. `id:pixijs-pixijs`
- **polyhedron-ops** (library): you want Conway-Hart polyhedron operations in Rust, for example to export solids to glTF. `id:virtualritz-polyhedron-ops`
- **Popmotion** (library): you need low-level spring and inertia animation. `id:popmotion-popmotion`
- **primitive-geometry** (library): you want ready geometry primitives, including polyhedra and grids, for three.js scenes. `id:dmnsgn-primitive-geometry`
- **projectm** (library): you want the Milkdrop-compatible music visualisation engine and its preset library as inspiration for audio-reactive backgrounds. `id:projectm-visualizer-projectm`
- **pts** (library): you want a compact TypeScript library for geometry, canvas or SVG visuals, particles and pattern studies. `id:williamngan-pts`
- **r3f-scroll-rig** (library): you want 3D meshes synced with DOM elements while scrolling. `id:14islands-r3f-scroll-rig`
- **Rapier** (library): you need a fast physics engine for Rust or WebAssembly projects in games, animation or robotics. `id:dimforge-rapier`
- **raytk** (library): you want a raymarching shader toolkit inside TouchDesigner for fractal and geometric forms. `id:t3kt-raytk`
- **react-hexgrid** (library): you want an interactive hexagon grid in React, the base for a note-hexagon lattice. `id:hellenic-react-hexgrid`
- **regl** (library): you want functional, stateless WebGL for fast custom visuals such as fractals, particles and procedural patterns. `id:regl-project-regl`
- **rough.js** (library): custom canvas or SVG output should look hand-drawn, but you are providing your own editor, object model and interaction layer. `id:rough-stuff-rough`
- **samila** (library): you want a Python generator for seeded mathematical art images. `id:sepandhaghighi-samila`
- **shader-doodle** (library): you want a web component that renders a Shadertoy-style GLSL shader inside any HTML page. `id:mmmerl-shader-doodle`
- **shader-park-core** (library): you want to write real-time 2D and 3D shaders in plain JavaScript (SDF shapes, raymarching) without writing GLSL. `id:shader-park-shader-park-core`
- **ssgoi** (library): you need animated page transitions that also work in Safari across SSR frameworks. `id:meursyphus-ssgoi`
- **svelte-tweakpane-ui** (library): you want Tweakpane controls in a Svelte app. `id:kitschpatrol-svelte-tweakpane-ui`
- **SwiftUIShaders** (library): you want 41 drop-in SwiftUI Metal shader effects such as kaleidoscope, holographic foil and neon for iOS motion polish. `id:krispuckett-swiftuishaders`
- **swup** (library): a server-rendered site needs animated page transitions. `id:swup-swup`
- **theme-toggle-effect** (library): you want a smooth animated dark and light mode toggle using view transitions. `id:rudrodip-theme-toggle-effect`
- **troika** (library): you want crisp 3D text (troika-three-text) for note labels in a spatial scene. `id:protectwise-troika`
- **Tweakpane** (library): you want live sliders to tune motion and visual parameters. `id:cocopon-tweakpane`
- **twgl.js** (library): you want a tiny helper layer over raw WebGL for shader experiments without a full engine. `id:greggman-twgl-js`
- **Vanta** (library): a landing page or site needs an animated interactive background quickly; test mobile performance and note the maintenance status before committing. `id:vanta`
- **VFX-JS** (library): adding shader effects to web elements. `id:fand-vfx-js`

### Apps, platforms, APIs and websites (21) - full detail: [creative-coding/apps-platforms-apis-and-websites.md](creative-coding/apps-platforms-apis-and-websites.md)

- **hydra** (utility): you want browser live-coding video-synth visuals (feedback, kaleidoscope, oscillators) for generative backgrounds and motion studies. `id:hydra-synth-hydra`
- **islamic-patterns** (app): you want a girih and star pattern generator (tiling plus contact angle) with SVG and PNG export, to generate many sacred-geometry patterns for backgro `id:evoluteur-islamic-patterns`
- **Motion** (website): animating web UI with a modern library. `id:motion-dev`
- **Bomomo** (website): Explore playful procedural drawing behaviors and creative web interaction patterns. `id:bomomo-interactive-drawing`
- **cables** (platform): you want to prototype audio-reactive visuals by patching nodes before writing code. `id:cables-gl`
- **CymaScope** (website): you want real cymatics imagery as a visual reference for what a simulation should resemble. `id:cymascope`
- **CymaVis** (website): you want more cymatics interface references; its frequency pages cover what the evidence says. `id:cymavis`
- **CymaVis Chladni Plate Simulator** (website): you want a reference for sound-driven nodal patterns before building your own shader version. `id:cymavis-chladni-plate-simulator`
- **glslViewer** (utility): you want a console GLSL sandbox to live-edit 2D and 3D shaders quickly. `id:patriciogonzalezvivo-glslviewer`
- **Islamic Patterns generator (Evoluteur)** (website): you want to explore and export many star patterns quickly for a sacred-geometry pattern library. `id:islamic-patterns-generator-evoluteur`
- **Islamic Star Patterns (Craig S. Kaplan)** (website): you want the theory behind star pattern construction, including patterns on spheres. `id:islamic-star-patterns-craig-s-kaplan`
- **musializer** (app): you want a simple reference music visualiser. `id:tsoding-musializer`
- **Patatap** (website): Explore immediate sound-reactive visual patterns and keyboard-driven motion interaction. `id:patatap-sound-animation`
- **polyhedronisme** (app): you want to construct and explore polyhedra from Conway notation for sacred-geometry solids. `id:levskaya-polyhedronisme`
- **Silk — WeaveSilk** (website): Experiment with symmetric light-trail art and study real-time generative visual interactions. `id:weavesilk-generative-art`
- **Spectro** (app): you want a fast scrolling spectrogram as a reference or starting point. `id:spectro`
- **Synesthesia** (app): you want a finished tool for performing audio-reactive visuals live. `id:synesthesia-live`
- **The Coding Train: Islamic Star Patterns** (website): you want a step-by-step tutorial to build star patterns in code. `id:the-coding-train-islamic-star-patterns`
- **Thisissand** (website): Experiment with particle-like drawing, layered gradients and soothing interactive visuals. `id:thisissand-digital-sand`
- **TouchDesigner** (app): building live or installation visuals from audio at a professional level on a desktop. `id:touchdesigner`
- **tsl-Uniform-UI-Vite-Plugin** (utility): you want automatic Tweakpane controls for your three.js shader uniforms while tuning visuals. `id:bhushan6-tsl-uniform-ui-vite-plugin`

### Learning, examples and other (12) - full detail: [creative-coding/learning-examples-and-other.md](creative-coding/learning-examples-and-other.md)

- **StarPatterns** (example): you want a clear p5.js implementation of Hankin and Kaplan polygons-in-contact star patterns to port into three.js or shaders. `id:codingtrain-starpatterns`
- **chladni (p5.js)** (example): you need the actual formula for Chladni patterns in readable code. `id:addiebarron-chladni`
- **Chladni_Figures** (example): you want to generate still Chladni pattern images offline or verify the maths. `id:chladni-figures-python`
- **ClaudeAnimationBase** (example): you want a starter for Claude-made animations. `id:johnheibel-claudeanimationbase`
- **Hyperbolic-Honeycombs** (example): you want to study hyperbolic honeycombs and sphere packings for advanced sacred-geometry forms. `id:neozhaoliang-hyperbolic-honeycombs`
- **islamic-geometry** (example): you want generative computational design code for Islamic geometric patterns. `id:thebeachlab-islamic-geometry`
- **matrix** (example): you want a polished web implementation of the Matrix code-rain effect as a reference for shader and canvas text effects. `id:rezmason-matrix`
- **Patatap** (repository): Study the open-source code of a sound-triggered visual animation playground. `id:github-jonobr1-patatap`
- **threejs-audio-reactive-visual** (example): you want a clean example of wiring audio analysis to three.js geometry and shaders. `id:threejs-audio-reactive-visual`
- **Wavefield** (example): you want a shader-based starting point for cymatics-style visuals driven by live sound. `id:wavefield`
- **Web Audio Spectrogram** (example): you want a small, permissively licensed spectrogram example to adapt. `id:borismus-spectrogram`
- **woscope** (example): you want to draw harmonic ratios as Lissajous figures, where pure intervals make stable shapes. `id:woscope`

