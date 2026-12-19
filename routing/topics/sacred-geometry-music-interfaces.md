# Topic: Sacred geometry and music interfaces: Tonnetz, torus, cymatics, fretboard, spatial holographic UI

References and tools for rebuilding music-geometry interfaces: Tonnetz and circle-of-fifths visualisers, Islamic star pattern and polyhedra generators, Chladni and cymatics simulators, sonification and room acoustics, fretboard and tab views, spatial UI toolkits, holographic styling and spatial audio.

- Entries: 99 across 6 categories
- Categories to also check: [`Audio & Music`](../categories/audio-and-music.md), [`Creative Coding`](../categories/creative-coding.md), [`3D & Immersive`](../categories/3d-and-immersive.md), [`Design & UI`](../categories/design-and-ui.md)
- Router: [ROUTER.md](../ROUTER.md)

## Start here (editor's picks for this topic)

- **tonnetz-viz** (app, MIT) TonnetzViz, an app for visualizing music using the Tonnetz _Use when:_ you want the open-source Tonnetz visualiser that shows live MIDI as chord shapes; the model for a torus and hex-lattice harmony view of what you play. <https://github.com/cifkao/tonnetz-viz> `id:cifkao-tonnetz-viz`
- **fifths** (app) Interactive circle of fifths as composition tool and performance instrument _Use when:_ you want an interactive circle of fifths with major and minor rings, chord scales and a playable instrument, as the model for the chord-polygon ring interface. <https://github.com/chromatone/fifths> `id:chromatone-fifths`
- **islamic-patterns** (app, MIT) Generate Islamic geometric star patterns and interlaced girih strapwork from tilings of polygons, with Hankin's polygons-in-contact method, and save them as SVG or PNG. _Use when:_ you want a girih and star pattern generator (tiling plus contact angle) with SVG and PNG export, to generate many sacred-geometry patterns for backgrounds and loaders. <https://github.com/evoluteur/islamic-patterns> `id:evoluteur-islamic-patterns`
- **uikit** (library) user interfaces for react-three-fiber _Use when:_ you want a flexbox UI toolkit that renders in 3D scenes (panels, buttons, text) for spatial and holographic interfaces. <https://github.com/pmndrs/uikit> `id:pmndrs-uikit`
- **tonal** (library) A music theory library for Javascript _Use when:_ you need a JavaScript music theory engine for notes, intervals, scales, chords, keys and chord-scale relationships in the browser or Node, ideal for recommending notes in a scale. <https://github.com/tonaljs/tonal> `id:tonaljs-tonal`
- **basic-pitch** (library, Apache-2.0) A lightweight yet powerful audio-to-MIDI converter with pitch bend detection _Use when:_ converting audio into MIDI notes. <https://github.com/spotify/basic-pitch> `id:spotify-basic-pitch`
- **shaders** (library, Apache-2.0) Zero-dependency canvas shaders that can be installed from npm or designed in Paper _Use when:_ you want ready-made GPU shader backgrounds (mesh gradients, swirls, warps, grain, dithering, voronoi) as drop-in React or vanilla components for hero sections. <https://github.com/paper-design/shaders> `id:paper-design-shaders`
- **CymaVis Chladni Plate Simulator** (website) Browser Chladni plate simulator: particles settle on nodal lines from a tone, microphone or audio file, with several pattern modes, PNG export and share links. _Use when:_ you want a reference for sound-driven nodal patterns before building your own shader version. <https://cymavis.com/chladni> `id:cymavis-chladni-plate-simulator`
- **react bits** (library) The largest open-source library of animated, interactive, and customizable React & Next.js components for building standout web products and experiences. Built for humans and AI agents. _Use when:_ you want copy-in animated, interactive React and Next.js components for a standout landing page. <https://github.com/DavidHDev/react-bits> `id:davidhdev-react-bits`
- **pyroomacoustics** (library, MIT) Pyroomacoustics is a package for audio signal processing for indoor applications. It was developed as a fast prototyping platform for beamforming algorithms in indoor scenarios. _Use when:_ you want to simulate room and space acoustics (image sources, ray tracing, impulse responses) to model how a place sounds. <https://github.com/LCAV/pyroomacoustics> `id:lcav-pyroomacoustics`
- **three.js** (library, MIT) Lightweight, cross-browser JavaScript 3D library with WebGL and WebGPU renderers plus SVG and CSS3D add-ons. _Use when:_ you need to put interactive 3D graphics on a web page. <https://github.com/mrdoob/three.js> `id:mrdoob-three-js`

Step-by-step guide: [`workflows/soundwave-sacred-geometry-and-holographic-interfaces.md`](../../workflows/soundwave-sacred-geometry-and-holographic-interfaces.md)

**Cautions:** Build from open maths and credit sources; label frequency and emotion claims as perception; honour prefers-reduced-motion; cap GPU load.

## How to use this file (do not skip)

1. Write down the task as 2-6 needs (for example: caption, animate, render, add sound).
2. Read EVERY group heading below and the full list under each group that could touch a need. Do not stop at the first match; popular tools are not always the best fit.
3. Shortlist 1-3 candidates per need. Prefer entries marked featured in the shortlist, then compare licence, kind, maintenance and fit.
4. Answer with a TOOL PLAN table: need | chosen tool (url) | why it fits | how to use it in this workflow | fallback.
5. Add a line `Considered and rejected:` naming relevant tools you did not pick and why. This proves you read the list.
6. If a need is not covered here, say so and check the related files linked at the top before searching elsewhere.
7. Links are not installed tools. Check licence, security and cost upstream and ask the user before installing, paying or running third-party code.

## Everything tagged for this topic

Large list (99 entries): every entry is listed below in brief. Open the group file for full descriptions of any candidate.

### Agent skills and collections (5) - full detail: [sacred-geometry-music-interfaces/agent-skills-and-collections.md](sacred-geometry-music-interfaces/agent-skills-and-collections.md)

- **cloudai-x/threejs-skills** (agent-skill): an agent needs to generate or debug Three.js scenes and animations without trial-and-error on the API. `id:cloudai-x-threejs-skills`
- **awesome-audio-visualization** (collection): you want a curated list of audio-visualization libraries and demos for audio-reactive site visuals. `id:willianjusten-awesome-audio-visualization`
- **holo-card** (agent-skill): you want an agent skill that builds layered holographic cards with parallax and contour glow. `id:lersent001-holo-card`
- **taste skill** (agent-skill): Provide visual design direction and browser verification to coding agents. `id:github-leonxlnx-taste-skill`
- **umbrella** (collection): you want a large set of small TypeScript packages for geometry, colour, hex grids and generative systems. `id:thi-ng-umbrella`

### Frameworks, libraries and SDKs (59) - full detail: [sacred-geometry-music-interfaces/frameworks-libraries-and-sdks.md](sacred-geometry-music-interfaces/frameworks-libraries-and-sdks.md)

- **3d-force-graph** (library): you want a 3D force-directed network of nodes and links to show communities and connections. `id:vasturiano-3d-force-graph`
- **alphaTab** (library): you want to render and play notation and guitar tablature (including Guitar Pro files) in the browser. `id:coderline-alphatab`
- **arwes** (framework): you want a futuristic sci-fi UI framework with animated frames, text effects and UI sounds for a holographic look. `id:arwes-arwes`
- **audio-ui** (component-library): you want React audio controls: knobs, faders, meters, waveforms and timelines for a music-studio interface. `id:ouestlabs-audio-ui`
- **deck.gl** (library): you want WebGL layers for large geospatial and 3D map visualisations. `id:visgl-deck-gl`
- **drei** (library): building React Three Fiber scenes and you want the standard helper kit: orbit and scroll controls, text, environment, shaders, float and camera rigs. `id:pmndrs-drei`
- **lenis** (library): a site needs buttery smooth scrolling; pairs well with GSAP ScrollTrigger; respect reduced-motion preferences. `id:darkroomengineering-lenis`
- **liquid-glass-react** (component-library): you want Apple-style Liquid Glass panels in React. `id:rdev-liquid-glass-react`
- **lygia** (library): you want a granular multi-language shader function library (noise, SDF, shapes, patterns, colour) to build sacred-geometry and procedural patterns. `id:patriciogonzalezvivo-lygia`
- **Magic UI** (component-library): you need ready animated React components for a landing page. `id:magicuidesign-magicui`
- **maplibre-gl-js** (library): you want open-source interactive vector maps in the browser, free of vendor lock-in. `id:maplibre-maplibre-gl-js`
- **motion-primitives** (component-library): you want copy-paste animated React and Tailwind components built on Motion. `id:ibelick-motion-primitives`
- **music21** (library): you want computer-aided musical analysis and composition in Python: keys, chords, harmony, scores. `id:cuthbertlab-music21`
- **ogl** (library): you want a tiny, dependency-free WebGL library for custom shader sites where three.js is too heavy. `id:oframe-ogl`
- **pitchfinder** (library): you want pitch detection algorithms in JavaScript for a live note listener or tuner. `id:peterkhayes-pitchfinder`
- **postprocessing** (library): adding film looks and effects to a three.js render. `id:pmndrs-postprocessing`
- **pyroomacoustics** (library): you want to simulate room and space acoustics (image sources, ray tracing, impulse responses) to model how a place sounds. `id:lcav-pyroomacoustics`
- **React Three Fiber** (library): you want three.js scenes inside a React app, structured as components. `id:pmndrs-react-three-fiber`
- **shaders** (library): you want ready-made GPU shader backgrounds (mesh gradients, swirls, warps, grain, dithering, voronoi) as drop-in React or vanilla components for hero  `id:paper-design-shaders`
- **three.js** (library): you need to put interactive 3D graphics on a web page. `id:mrdoob-three-js`
- **tonal** (library): you need a JavaScript music theory engine for notes, intervals, scales, chords, keys and chord-scale relationships in the browser or Node, ideal for r `id:tonaljs-tonal`
- **tsParticles** (library): a web page needs confetti, fireworks, snow or ambient particle effects with a framework wrapper. `id:tsparticles-tsparticles`
- **ui** (library): you want ready musical UI widgets (dials, sliders, sequencers, piano) for Web Audio apps. `id:nexus-js-ui`
- **uikit** (library): you want a flexbox UI toolkit that renders in 3D scenes (panels, buttons, text) for spatial and holographic interfaces. `id:pmndrs-uikit`
- **aframe** (framework): you want an HTML-based framework for VR and spatial web experiences. `id:aframevr-aframe`
- **AR.js** (library): you want augmented reality on the web with image and marker tracking. `id:ar-js-org-ar-js`
- **astronify** (library): you want data-to-sound sonification tools and ideas for mapping data onto pitch and time. `id:spacetelescope-astronify`
- **basic-pitch** (library): converting audio into MIDI notes. `id:spotify-basic-pitch`
- **canvas-sketch** (framework): you want a framework for generative artwork with export of high-resolution images and video. `id:mattdesl-canvas-sketch`
- **canvas-sketch-util** (library): you want maths and random helpers for generative pattern code. `id:mattdesl-canvas-sketch-util`
- **essentia** (library): extracting music features such as tempo, key and mood. `id:mtg-essentia`
- **fdtd** (library): you want a 3D wave simulation to visualise wave propagation and interference. `id:flaport-fdtd`
- **gpuRIR** (library): you want GPU-accelerated room impulse response simulation. `id:daviddiazguerra-gpurir`
- **hairline** (library): you want isometric line figures that respond to the pointer in React. `id:lucasmarkes-hairline`
- **isobar** (library): you want to create and manipulate musical patterns for algorithmic composition. `id:ideoforms-isobar`
- **JSAmbisonics** (library): you want ambisonic processing in JavaScript. `id:polarch-jsambisonics`
- **jwave** (library): you want differentiable wave and acoustic simulation, for example to compute vibration modes and Chladni-style patterns. `id:ucl-bug-jwave`
- **leva** (library): you want a React GUI panel to tune 3D and shader parameters live. `id:pmndrs-leva`
- **libspatialaudio** (library): you want ambisonic encoding, decoding and binaural rendering in C++. `id:videolan-libspatialaudio`
- **liquidGL** (library): you want GPU-powered Liquid Glass for the web. `id:naughtyduk-liquidgl`
- **lissajous** (library): you want programmatic audio performance and Lissajous patterns in the browser. `id:kylestetz-lissajous`
- **madmom** (library): you want Python audio and music signal processing for beats, onsets and chords. `id:cpjku-madmom`
- **mediapipe** (framework): you want on-device hand, pose and face tracking for gesture control of an interface in the browser or apps. `id:google-ai-edge-mediapipe`
- **omnitone** (library): you want ambisonic and binaural spatial audio rendering on the web. `id:googlechrome-omnitone`
- **polyhedron-ops** (library): you want Conway-Hart polyhedron operations in Rust, for example to export solids to glTF. `id:virtualritz-polyhedron-ops`
- **primitive-geometry** (library): you want ready geometry primitives, including polyhedra and grids, for three.js scenes. `id:dmnsgn-primitive-geometry`
- **projectm** (library): you want the Milkdrop-compatible music visualisation engine and its preset library as inspiration for audio-reactive backgrounds. `id:projectm-visualizer-projectm`
- **PyGuitarPro** (library): you want to read and write Guitar Pro files from Python. `id:perlence-pyguitarpro`
- **react bits** (library): you want copy-in animated, interactive React and Next.js components for a standout landing page. `id:davidhdev-react-bits`
- **react-hexgrid** (library): you want an interactive hexagon grid in React, the base for a note-hexagon lattice. `id:hellenic-react-hexgrid`
- **react-spring** (library): you want spring-physics animation across React and react-three-fiber. `id:pmndrs-react-spring`
- **regl** (library): you want functional, stateless WebGL for fast custom visuals such as fractals, particles and procedural patterns. `id:regl-project-regl`
- **steam-audio** (library): you want physics-based spatial audio with occlusion, reflections and reverb in 3D scenes. `id:valvesoftware-steam-audio`
- **strauss** (library): you want sonification tools that map data onto sound synthesis. `id:james-trayford-strauss`
- **Tone.js** (library): building interactive music and sound in the browser. `id:tonejs-tone-js`
- **troika** (library): you want crisp 3D text (troika-three-text) for note labels in a spatial scene. `id:protectwise-troika`
- **use-gesture** (library): you want drag, pinch and wheel gestures for 3D and UI interaction. `id:pmndrs-use-gesture`
- **vexflow** (library): you want to render music notation and guitar tablature on a page. `id:0xfe-vexflow`
- **xr** (library): you want WebXR VR and AR for react-three-fiber, for immersive and hand-driven music interfaces. `id:pmndrs-xr`

### Apps, platforms, APIs and websites (25) - full detail: [sacred-geometry-music-interfaces/apps-platforms-apis-and-websites.md](sacred-geometry-music-interfaces/apps-platforms-apis-and-websites.md)

- **fifths** (app): you want an interactive circle of fifths with major and minor rings, chord scales and a playable instrument, as the model for the chord-polygon ring i `id:chromatone-fifths`
- **hydra** (utility): you want browser live-coding video-synth visuals (feedback, kaleidoscope, oscillators) for generative backgrounds and motion studies. `id:hydra-synth-hydra`
- **islamic-patterns** (app): you want a girih and star pattern generator (tiling plus contact angle) with SVG and PNG export, to generate many sacred-geometry patterns for backgro `id:evoluteur-islamic-patterns`
- **tonnetz-viz** (app): you want the open-source Tonnetz visualiser that shows live MIDI as chord shapes; the model for a torus and hex-lattice harmony view of what you play. `id:cifkao-tonnetz-viz`
- **Circle of Fifths by Chromatone** (website): you want a design reference for a playable circle-of-fifths interface. `id:circle-of-fifths-by-chromatone`
- **CymaScope** (website): you want real cymatics imagery as a visual reference for what a simulation should resemble. `id:cymascope`
- **CymaVis** (website): you want more cymatics interface references; its frequency pages cover what the evidence says. `id:cymavis`
- **CymaVis Chladni Plate Simulator** (website): you want a reference for sound-driven nodal patterns before building your own shader version. `id:cymavis-chladni-plate-simulator`
- **guitar** (app): you want an interactive fretboard viewer for scales as a reference for fretboard rendering. `id:radzionc-guitar`
- **I-Simpa** (app): you want open-source 3D sound propagation modelling software. `id:universite-gustave-eiffel-i-simpa`
- **Islamic Patterns generator (Evoluteur)** (website): you want to explore and export many star patterns quickly for a sacred-geometry pattern library. `id:islamic-patterns-generator-evoluteur`
- **Islamic Star Patterns (Craig S. Kaplan)** (website): you want the theory behind star pattern construction, including patterns on spheres. `id:islamic-star-patterns-craig-s-kaplan`
- **its-mytabs** (app): you want a web-based self-hostable guitar and bass tab viewer and player to borrow ideas for a scrolling tab with a fixed playhead. `id:louislam-its-mytabs`
- **musializer** (app): you want a simple reference music visualiser. `id:tsoding-musializer`
- **Orfeo** (app): you want a piano-learning and falling-note MIDI visualiser as a UI reference. `id:squarebow-orfeo`
- **polyhedronisme** (app): you want to construct and explore polyhedra from Conway notation for sacred-geometry solids. `id:levskaya-polyhedronisme`
- **ruxguitar** (app): you want a Guitar Pro tablature player. `id:agourlay-ruxguitar`
- **Seiche** (app): you want to model how sound moves through a 3D space such as a hall or temple and compare the result with measured recordings. `id:seicheacoustics-seiche`
- **SPARTA** (app): producing or monitoring ambisonic and binaural audio in a DAW. `id:sparta-spatial-audio`
- **The Coding Train: Islamic Star Patterns** (website): you want a step-by-step tutorial to build star patterns in code. `id:the-coding-train-islamic-star-patterns`
- **The Tonnetz Environment (paper)** (website): you want the maths behind circle-of-fifths, chromatic circle and Tonnetz torus representations. `id:the-tonnetz-environment-paper`
- **Tonnetz (IMAGINARY)** (website): you want a reference for how the Tonnetz places notes by thirds and fifths, with source code you can study. `id:tonnetz-imaginary`
- **TonnetzViz** (website): you want to try a real-time Tonnetz that responds to a MIDI keyboard before building your own. `id:tonnetzviz`
- **tsl-Uniform-UI-Vite-Plugin** (utility): you want automatic Tweakpane controls for your three.js shader uniforms while tuning visuals. `id:bhushan6-tsl-uniform-ui-vite-plugin`
- **Z-Tonnetz** (website): you want a reference for a torus view of harmony with chord detection and decay settings. `id:z-tonnetz`

### Learning, examples and other (10) - full detail: [sacred-geometry-music-interfaces/learning-examples-and-other.md](sacred-geometry-music-interfaces/learning-examples-and-other.md)

- **GSAP** (repository): you need a mature, framework-agnostic JavaScript animation library, including ScrollTrigger scroll animation. `id:greensock-gsap`
- **StarPatterns** (example): you want a clear p5.js implementation of Hankin and Kaplan polygons-in-contact star patterns to port into three.js or shaders. `id:codingtrain-starpatterns`
- **chladni (p5.js)** (example): you need the actual formula for Chladni patterns in readable code. `id:addiebarron-chladni`
- **Chladni_Figures** (example): you want to generate still Chladni pattern images offline or verify the maths. `id:chladni-figures-python`
- **Hyperbolic-Honeycombs** (example): you want to study hyperbolic honeycombs and sphere packings for advanced sacred-geometry forms. `id:neozhaoliang-hyperbolic-honeycombs`
- **islamic-geometry** (example): you want generative computational design code for Islamic geometric patterns. `id:thebeachlab-islamic-geometry`
- **listen-to-wikipedia** (example): you want a famous live-data-to-sound web piece as a design reference. `id:hatnote-listen-to-wikipedia`
- **pokemon-cards-css** (example): you want advanced CSS holographic and foil card effects as a reference for hologram-style panels. `id:simeydotme-pokemon-cards-css`
- **Wavefield** (example): you want a shader-based starting point for cymatics-style visuals driven by live sound. `id:wavefield`
- **webxr** (repository): you need the WebXR Device API specification. `id:immersive-web-webxr`

