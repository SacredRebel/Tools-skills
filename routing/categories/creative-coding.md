# Category: Creative Coding

Animation libraries, generative art, physics and particles for the web.

- Entries: 58 | Featured: 9
- Related topics (cross-category, read these too when they match): [`motion`](../topics/motion.md), [`web-3d-and-creative-coding`](../topics/web-3d-and-creative-coding.md), [`website-polish-ui-ux-and-motion`](../topics/website-polish-ui-ux-and-motion.md), [`sacred-geometry-and-spatial-motion`](../topics/sacred-geometry-and-spatial-motion.md), [`sound-wave-music-studio-app`](../topics/sound-wave-music-studio-app.md)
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
- **lenis** (library, MIT) Smooth scroll as it should be _Use when:_ a site needs buttery smooth scrolling; pairs well with GSAP ScrollTrigger; respect reduced-motion preferences. <https://github.com/darkroomengineering/lenis> `id:darkroomengineering-lenis`
- **lygia** (library) LYGIA, it's a granular and multi-language (GLSL, HLSL, Metal, WGSL, WEGL and CUDA) shader library designed for performance and flexibility _Use when:_ you want a granular multi-language shader function library (noise, SDF, shapes, patterns, colour) to build sacred-geometry and procedural patterns. <https://github.com/patriciogonzalezvivo/lygia> `id:patriciogonzalezvivo-lygia`
- **Motion** (website) Documentation for the Motion animation library for JavaScript, React and Vue, including springs and scroll animation. _Use when:_ animating web UI with a modern library. <https://motion.dev/> `id:motion-dev`
- **ogl** (library) Minimal WebGL Library _Use when:_ you want a tiny, dependency-free WebGL library for custom shader sites where three.js is too heavy. <https://github.com/oframe/ogl> `id:oframe-ogl`
- **p5.js** (library) Free, open-source JavaScript library for accessible creative coding, in the Processing tradition. _Use when:_ you want to sketch generative visuals or learn creative coding in the browser. <https://github.com/processing/p5.js> `id:processing-p5-js`
- **shader-skills** (agent-skill, MIT) Procedural GLSL for AI coding agents. Includes 197 distinct function names across 21 modules, 27 interactive Shadertoy/WebGL2 studies, two WebGPU worlds, a shader bundler and a checker. _Use when:_ you want agent skills with 197 procedural GLSL functions across 21 modules and interactive Shadertoy-style examples to generate shaders. <https://github.com/gokayfem/shader-skills> `id:gokayfem-shader-skills`
- **shaders** (library, Apache-2.0) Zero-dependency canvas shaders that can be installed from npm or designed in Paper _Use when:_ you want ready-made GPU shader backgrounds (mesh gradients, swirls, warps, grain, dithering, voronoi) as drop-in React or vanilla components for hero sections. <https://github.com/paper-design/shaders> `id:paper-design-shaders`
- **tsParticles** (library, MIT) Lightweight, dependency-free TypeScript library for creating particles and emitters, ready for the browser and for React, Vue, Angular, Svelte and more. _Use when:_ a web page needs confetti, fireworks, snow or ambient particle effects with a framework wrapper. <https://github.com/tsparticles/tsparticles> `id:tsparticles-tsparticles`

## Full list by group (every entry in this category)

### Agent skills and collections (6)

- **shader-skills** (agent-skill, MIT) Procedural GLSL for AI coding agents. Includes 197 distinct function names across 21 modules, 27 interactive Shadertoy/WebGL2 studies, two WebGPU worlds, a shader bundler and a checker. _Use when:_ you want agent skills with 197 procedural GLSL functions across 21 modules and interactive Shadertoy-style examples to generate shaders. <https://github.com/gokayfem/shader-skills> `id:gokayfem-shader-skills`
- **awesome-audio-visualization** (collection) A curated list about Audio Visualization. _Use when:_ you want a curated list of audio-visualization libraries and demos for audio-reactive site visuals. <https://github.com/willianjusten/awesome-audio-visualization> `id:willianjusten-awesome-audio-visualization`
- **awesome-creative-coding** (collection) Creative Coding: Generative Art, Data visualization, Interaction Design, Resources. _Use when:_ you want a curated map of creative-coding tools, tutorials and generative-art resources to find more options. <https://github.com/terkelg/awesome-creative-coding> `id:terkelg-awesome-creative-coding`
- **Claude Drawing Skill** (agent-skill, MIT) Claude Code skill plus a small numpy and Pillow painting library with 83 code-drawn styles, from ink wash and oil to stained glass. Runs offline on CPU, is seed-reproducible and can animate stroke by stroke. _Use when:_ you want an agent to paint or illustrate in code, with exact control, no image model and reproducible output. <https://github.com/cloveric/claude-drawing-skill> `id:cloveric-claude-drawing-skill`
- **MotionVariants** (collection) A collection of handmade Framer Motion variants made for your next project. _Use when:_ you want ready-made Framer Motion variants to paste into a project. <https://github.com/ChrisAbdo/MotionVariants> `id:chrisabdo-motionvariants`
- **papercraft** (agent-skill, MIT) Agent skill to build games, interactive scenes, web pages and animations in a handcrafted pop-up papercraft style _Use when:_ an agent should build pop-up paper-style games, scenes, pages or animations. <https://github.com/xikhar/papercraft> `id:xikhar-papercraft`

### MCP servers and agent tools (1)

- **touchdesigner-mcp** (agent-tool, MIT) MCP server for TouchDesigner _Use when:_ you want an agent to build and control TouchDesigner networks through MCP for real-time visuals. <https://github.com/8beeeaaat/touchdesigner-mcp> `id:8beeeaaat-touchdesigner-mcp`

### Frameworks, libraries and SDKs (41)

- **lenis** (library, MIT) Smooth scroll as it should be _Use when:_ a site needs buttery smooth scrolling; pairs well with GSAP ScrollTrigger; respect reduced-motion preferences. <https://github.com/darkroomengineering/lenis> `id:darkroomengineering-lenis`
- **lygia** (library) LYGIA, it's a granular and multi-language (GLSL, HLSL, Metal, WGSL, WEGL and CUDA) shader library designed for performance and flexibility _Use when:_ you want a granular multi-language shader function library (noise, SDF, shapes, patterns, colour) to build sacred-geometry and procedural patterns. <https://github.com/patriciogonzalezvivo/lygia> `id:patriciogonzalezvivo-lygia`
- **ogl** (library) Minimal WebGL Library _Use when:_ you want a tiny, dependency-free WebGL library for custom shader sites where three.js is too heavy. <https://github.com/oframe/ogl> `id:oframe-ogl`
- **p5.js** (library) Free, open-source JavaScript library for accessible creative coding, in the Processing tradition. _Use when:_ you want to sketch generative visuals or learn creative coding in the browser. <https://github.com/processing/p5.js> `id:processing-p5-js`
- **shaders** (library, Apache-2.0) Zero-dependency canvas shaders that can be installed from npm or designed in Paper _Use when:_ you want ready-made GPU shader backgrounds (mesh gradients, swirls, warps, grain, dithering, voronoi) as drop-in React or vanilla components for hero sections. <https://github.com/paper-design/shaders> `id:paper-design-shaders`
- **tsParticles** (library, MIT) Lightweight, dependency-free TypeScript library for creating particles and emitters, ready for the browser and for React, Vue, Angular, Svelte and more. _Use when:_ a web page needs confetti, fireworks, snow or ambient particle effects with a framework wrapper. <https://github.com/tsparticles/tsparticles> `id:tsparticles-tsparticles`
- **Animate.css** (library) Ready-to-use cross-browser CSS animations library. _Use when:_ you need quick CSS animation classes. <https://github.com/animate-css/animate.css> `id:animate-css-animate-css`
- **AnimXYZ** (library, MIT) Composable CSS animation library for Vue, React, SCSS and CSS. _Use when:_ you want composable CSS animations. <https://github.com/ingram-projects/animxyz> `id:ingram-projects-animxyz`
- **AutoAnimate** (library, MIT) One-line drop-in animations for adding and removing elements on the web. _Use when:_ you want instant smooth transitions on list changes. <https://github.com/formkit/auto-animate> `id:formkit-auto-animate`
- **awesome-reveal** (library, MIT) Reveal-on-scroll animations for React, Vue, Astro and plain JavaScript, built on IntersectionObserver and the Web Animations API. _Use when:_ you want reveal-on-scroll animations for React, Vue, Astro or plain JavaScript. <https://github.com/awesome-reveal/awesome-reveal> `id:awesome-reveal-awesome-reveal`
- **canvas-ui** (component-library) A library of creative canvas components. Real HTML with WebGL effects running over it. React, Vue, Svelte, vanilla. _Use when:_ you want creative canvas components where WebGL effects run over real HTML in React, Vue, Svelte or vanilla. <https://github.com/DavidHDev/canvas-ui> `id:davidhdev-canvas-ui`
- **Checkboxland** (library) Render visual content using HTML checkboxes. _Use when:_ you want to render graphics or animation out of HTML checkboxes. <https://github.com/bryanbraun/checkboxland> `id:checkboxland`
- **css-doodle** (library, MIT) Web component for drawing patterns with CSS and generating art. _Use when:_ generating pattern art and loops with CSS. <https://github.com/css-doodle/css-doodle> `id:css-doodle-css-doodle`
- **cursor-effects** (library) Old-school cursor effects for your browser built with modern JavaScript _Use when:_ you want playful cursor effects for a site; use sparingly for accessibility and performance. <https://github.com/tholman/cursor-effects> `id:tholman-cursor-effects`
- **d3-geo-voronoi** (library, ISC) Voronoi / Delaunay tessellations on the sphere _Use when:_ you want Voronoi and Delaunay tessellations on a sphere for globe-style geometric visuals. <https://github.com/Fil/d3-geo-voronoi> `id:fil-d3-geo-voronoi`
- **FastNoiseLite** (library, MIT) Fast Portable Noise Library - C# C++ C Java HLSL GLSL JavaScript Rust Go _Use when:_ you want a fast portable noise library (Perlin, simplex, cellular) in JS, GLSL and other languages for organic motion fields. <https://github.com/Auburn/FastNoiseLite> `id:auburn-fastnoiselite`
- **liquid-logo** (library) Turn your logo into liquid metal with Paper Shaders _Use when:_ you want to turn a logo into a flowing liquid-metal effect on a landing page with Paper Shaders. <https://github.com/paper-design/liquid-logo> `id:paper-design-liquid-logo`
- **locomotive-scroll** (library, MIT) Detection of elements in viewport & smooth scrolling with parallax. _Use when:_ you want viewport detection and parallax with smooth scrolling. <https://github.com/locomotivemtl/locomotive-scroll> `id:locomotivemtl-locomotive-scroll`
- **Material Line Icons (line-md)** (library, MIT) Animated icons in SVG and CSS animation formats. _Use when:_ you need ready animated icons. <https://github.com/cyberalien/line-md> `id:cyberalien-line-md`
- **Matter.js** (library, MIT) JavaScript 2D rigid-body physics engine for the web. _Use when:_ a web animation, game or interactive piece needs believable 2D collisions and gravity. <https://github.com/liabru/matter-js> `id:liabru-matter-js`
- **Motion for Vue** (library, MIT) Motion animation library for Vue. _Use when:_ animating a Vue app. <https://github.com/motiondivision/motion-vue> `id:motiondivision-motion-vue`
- **nannou** (framework) A Creative Coding Framework for Rust. _Use when:_ you want a Rust creative-coding framework for generative art and native visual pieces. <https://github.com/nannou-org/nannou> `id:nannou-org-nannou`
- **next-view-transitions** (library, MIT) Use CSS View Transitions API in Next.js App Router. _Use when:_ you want the CSS View Transitions API in the Next.js App Router. <https://github.com/shuding/next-view-transitions> `id:shuding-next-view-transitions`
- **openFrameworks** (framework) openFrameworks is a community-developed cross platform toolkit for creative coding in C++. _Use when:_ you want a C++ creative-coding toolkit for installations and heavy real-time visuals outside the browser. <https://github.com/openframeworks/openFrameworks> `id:openframeworks-openframeworks`
- **pixijs** (library, MIT) The HTML5 Creation Engine: Create beautiful digital content with the fastest, most flexible 2D WebGL renderer. _Use when:_ you want the fastest 2D WebGL and WebGPU renderer for rich animated canvas UI and particle-heavy pages. <https://github.com/pixijs/pixijs> `id:pixijs-pixijs`
- **Popmotion** (library) Functional JavaScript animation library for springs, keyframes and inertia. _Use when:_ you need low-level spring and inertia animation. <https://github.com/Popmotion/popmotion> `id:popmotion-popmotion`
- **pts** (library, Apache-2.0) A library for visualization and creative-coding _Use when:_ you want a compact TypeScript library for geometry, canvas or SVG visuals, particles and pattern studies. <https://github.com/williamngan/pts> `id:williamngan-pts`
- **r3f-scroll-rig** (library, MIT) A react-three-fiber scroll-rig for syncing 3D meshes and DOM elements. _Use when:_ you want 3D meshes synced with DOM elements while scrolling. <https://github.com/14islands/r3f-scroll-rig> `id:14islands-r3f-scroll-rig`
- **Rapier** (library, Apache-2.0) Free open-source 2D and 3D physics engines in Rust for games, animation and robotics, with f32 and f64 variants. _Use when:_ you need a fast physics engine for Rust or WebAssembly projects in games, animation or robotics. <https://github.com/dimforge/rapier> `id:dimforge-rapier`
- **raytk** (library) Raymarching shader toolkit for TouchDesigner _Use when:_ you want a raymarching shader toolkit inside TouchDesigner for fractal and geometric forms. <https://github.com/t3kt/raytk> `id:t3kt-raytk`
- **regl** (library, MIT) Functional WebGL _Use when:_ you want functional, stateless WebGL for fast custom visuals such as fractals, particles and procedural patterns. <https://github.com/regl-project/regl> `id:regl-project-regl`
- **samila** (library, MIT) A Generative Art Generator _Use when:_ you want a Python generator for seeded mathematical art images. <https://github.com/sepandhaghighi/samila> `id:sepandhaghighi-samila`
- **shader-doodle** (library, MIT) A friendly web-component for writing and rendering shaders. _Use when:_ you want a web component that renders a Shadertoy-style GLSL shader inside any HTML page. <https://github.com/mmmerl/shader-doodle> `id:mmmerl-shader-doodle`
- **shader-park-core** (library, MIT) A JavaScript library for creating real-time 2D and 3D shaders. JS -> Shader. https://shaderpark.com/ https://twitter.com/shaderpark _Use when:_ you want to write real-time 2D and 3D shaders in plain JavaScript (SDF shapes, raymarching) without writing GLSL. <https://github.com/shader-park/shader-park-core> `id:shader-park-shader-park-core`
- **ssgoi** (library, MIT) animated page transition for major ssr frameworks and browsers, including Safari _Use when:_ you need animated page transitions that also work in Safari across SSR frameworks. <https://github.com/meursyphus/ssgoi> `id:meursyphus-ssgoi`
- **SwiftUIShaders** (library, MIT) 41 hand-curated drop-in SwiftUI Metal shader effects — holographic foil, kaleidoscope, magnetic fields, glitch, neon edges and more. Typed View modifiers, agent-friendly docs. _Use when:_ you want 41 drop-in SwiftUI Metal shader effects such as kaleidoscope, holographic foil and neon for iOS motion polish. <https://github.com/krispuckett/SwiftUIShaders> `id:krispuckett-swiftuishaders`
- **swup** (library, MIT) Versatile and extensible page transition library for server-rendered websites 🎉 _Use when:_ a server-rendered site needs animated page transitions. <https://github.com/swup/swup> `id:swup-swup`
- **theme-toggle-effect** (library) theme toggle effect using view transitions api _Use when:_ you want a smooth animated dark and light mode toggle using view transitions. <https://github.com/rudrodip/theme-toggle-effect> `id:rudrodip-theme-toggle-effect`
- **Tweakpane** (library, MIT) Compact GUI for tuning JavaScript parameters with live sliders and controls, handy for dialing in animations. _Use when:_ you want live sliders to tune motion and visual parameters. <https://github.com/cocopon/tweakpane> `id:cocopon-tweakpane`
- **twgl.js** (library, MIT) A Tiny WebGL helper Library _Use when:_ you want a tiny helper layer over raw WebGL for shader experiments without a full engine. <https://github.com/greggman/twgl.js> `id:greggman-twgl-js`
- **VFX-JS** (library, MIT) WebGL effects for DOM elements, images and videos. _Use when:_ adding shader effects to web elements. <https://github.com/fand/vfx-js> `id:fand-vfx-js`

### Apps, platforms, APIs and websites (7)

- **hydra** (utility, AGPL-3.0) Livecoding networked visuals in the browser _Use when:_ you want browser live-coding video-synth visuals (feedback, kaleidoscope, oscillators) for generative backgrounds and motion studies. <https://github.com/hydra-synth/hydra> `id:hydra-synth-hydra`
- **Motion** (website) Documentation for the Motion animation library for JavaScript, React and Vue, including springs and scroll animation. _Use when:_ animating web UI with a modern library. <https://motion.dev/> `id:motion-dev`
- **Bomomo** (website) Playful browser-based drawing toy featuring expressive procedural brushes and interactive generative marks. _Use when:_ Explore playful procedural drawing behaviors and creative web interaction patterns. <https://bomomo.com/> `id:bomomo-interactive-drawing`
- **glslViewer** (utility, BSD-3-Clause) Console-based GLSL Sandbox for 2D/3D shaders _Use when:_ you want a console GLSL sandbox to live-edit 2D and 3D shaders quickly. <https://github.com/patriciogonzalezvivo/glslViewer> `id:patriciogonzalezvivo-glslviewer`
- **Patatap** (website) Interactive keyboard-triggered sound and animation kit combining colorful motion graphics with musical samples. _Use when:_ Explore immediate sound-reactive visual patterns and keyboard-driven motion interaction. <https://patatap.com/> `id:patatap-sound-animation`
- **Silk — WeaveSilk** (website) Interactive generative art canvas for drawing symmetrical flowing light and silk-like patterns. _Use when:_ Experiment with symmetric light-trail art and study real-time generative visual interactions. <https://weavesilk.com/> `id:weavesilk-generative-art`
- **Thisissand** (website) Interactive digital sand-art maker for composing layered colorful landscapes and gradients from falling grains. _Use when:_ Experiment with particle-like drawing, layered gradients and soothing interactive visuals. <https://thisissand.com/> `id:thisissand-digital-sand`

### Learning, examples and other (3)

- **ClaudeAnimationBase** (example, MIT) Base project for generating animations with Claude. _Use when:_ you want a starter for Claude-made animations. <https://github.com/JohnHeibel/ClaudeAnimationBase> `id:johnheibel-claudeanimationbase`
- **matrix** (example, MIT) matrix (web-based green code rain, made with love) _Use when:_ you want a polished web implementation of the Matrix code-rain effect as a reference for shader and canvas text effects. <https://github.com/Rezmason/matrix> `id:rezmason-matrix`
- **Patatap** (repository, unknown) A collection of two dimensional animations that are triggered by sound. _Use when:_ Study the open-source code of a sound-triggered visual animation playground. <https://github.com/jonobr1/Patatap> `id:github-jonobr1-patatap`

