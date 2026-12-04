# Soundwave reference interfaces: sacred geometry, torus, fretboard, cymatics and holographic UI

For the owner and the Soundwave agent. Six screen captures of other creators' interfaces were analysed (a circle-of-fifths chord geometry, a music torus, a guitar transcription visualiser, a city and temple sonification pair, and a temple-acoustics reel). This page maps each one to a rebuild recipe and catalog tools. It reuses the ideas, not their branding, footage or text: build from the open mathematics and credit sources. Start from `routing/topics/sacred-geometry-music-interfaces.md`. Related: `workflows/sound-wave-music-studio-app.md`, `workflows/sacred-geometry-and-spatial-motion-toolkit.md`, `workflows/website-polish-ui-ux-motion-toolkit.md`.

## The six references and how to rebuild each
| Reference | What it shows | Rebuild recipe | Tools |
|---|---|---|---|
| Circle-of-fifths chord geometry (IMG_7279) | A ring of 12 keys; each seventh chord inks a polygon on its chord-tone positions; polygons accumulate into a symmetric mandala; strict audio-visual sync | Pin the 12 pitch classes on a ring (fifths order). For each detected or played chord, draw a polygon through its tones, keep it with additive blending, reset per cycle. Drive it from live chord detection or MIDI | `tonal` (chord tones), `madmom` or `Basic Pitch` (detection), `chromatone/fifths` (UX reference), `react-three-fiber` or SVG, `GSAP`, `paper-design/shaders` for glow |
| Music torus and the 12-note hexagram (IMG_7570) | Chromatic scale woven into a hexagonal lattice, mirror axis, fifths and fourths as reflections, then the lattice closes into a torus | This is the **Tonnetz**: a hex or triangle lattice where neighbours are fifths and thirds, wrapping into a torus. Build the lattice (`react-hexgrid` or thi.ng hex grids), map pitch classes by modular arithmetic, then wrap to a torus mesh in three.js and light notes and triangles as chords play | `tonnetz-viz` (open source reference), `Z-Tonnetz` and IMAGINARY Tonnetz (references), `three.js`, `drei`, `troika` (note labels), `tonal`, `react-hexgrid`, `primitive-geometry` |
| DeepFret-style transcription (IMG_7386) | Player video above, 3D fretboard with glowing active notes, scrolling six-line colour TAB with a fixed playhead | Run pitch detection (`pitchfinder`, `Basic Pitch`), assign string and fret by candidate fingering, draw the same note on a 3D fretboard (three.js) and a scrolling TAB lane; keep the raw audio or video beside the inference so mistakes are visible | `Basic Pitch`, `pitchfinder`, `alphaTab`, `VexFlow`, `PyGuitarPro`, `ruxguitar`, `its-mytabs` and `radzionc/guitar` (references), `three.js` |
| City-as-a-bell and temple sonification (IMG_7138, IMG_7376) | Real places mapped to notes and delays by ray-tracing, heightmap scanned into sound ("height = time, width = loudness, tier = strike"), then a Chladni plate as validation | Heightfield scan sonification: sample a grayscale heightmap row by row, map row to time, width to amplitude, edges to percussive hits; ray-traced delays from a source over a plan; show a nodal-pattern view beside it | `pyroomacoustics`, `gpuRIR`, `Steam Audio`, `I-Simpa`, `Seiche`, `jwave`, `astronify`, `strauss`, `Tone.js`, `deck.gl` and `MapLibre` for plans on real maps (see the globe workflow) |
| Cymatics and Chladni patterns (IMG_7138, IMG_7376) | Sand gathers on nodal lines of a vibrating plate; patterns change with frequency | Fragment shader of a plate mode, `cos(n*pi*x)*cos(m*pi*y) - cos(m*pi*x)*cos(n*pi*y) = 0`; scatter particles that drift toward low-amplitude regions; map the detected pitch to mode numbers | `CymaVis` (simulator reference), `lygia`, `paper-design/shaders`, `regl`, `ogl`, `tsparticles`, `fdtd` for true wave simulation |
| Temple acoustics reel (IMG_7375) | Mystery narration over temples; carved pillars compared with sound waves | Treat as mood and theme reference only. Real parts: musical pillars, lathe-turned stone, stepwell acoustics. The "forgotten technology" leap is speculation; do not present it as fact in the app | `Steam Audio` and `Omnitone` for spatial audio of real spaces |

## More sacred geometry patterns to add (with the maths)
- **Seed, flower and fruit of life, Metatron's cube:** circles on a hex lattice; Metatron joins the 13 fruit-of-life centres. Draw as SVG or distance-field shaders.
- **Vesica piscis and the golden ratio:** intersecting circles; phi spirals and phyllotaxis (angle 137.5 degrees, radius c x sqrt(n)).
- **Platonic and Archimedean solids:** `polyhedronisme`, `polyhedron-ops`, `primitive-geometry` for meshes; wireframe plus glow.
- **Sri Yantra and nested triangles:** layered triangle sets inside concentric circles and lotus petals.
- **Islamic girih and star patterns:** Hankin polygons-in-contact: tilings plus a contact angle. Use `evoluteur/islamic-patterns` (generator), `CodingTrain/StarPatterns` (code), Craig Kaplan's page (theory, including sphere and hyperbolic versions).
- **Hyperbolic tilings and honeycombs:** `Hyperbolic-Honeycombs` for study; Poincare-disc shaders for loaders.
- **Lissajous and harmonograph curves:** two or three oscillators; match their ratios to musical intervals (2:3 fifth, 3:4 fourth).
- **Torus and torus knots:** three.js `TorusGeometry` and `TorusKnotGeometry`; surface-tiled hexagons for the Tonnetz.
- **Circle of fifths star polygons:** connect every k-th point on 12; k=7 gives the fifths star.
- **Chladni figures:** see the cymatics row.

## Spatial and holographic interface layer
- **Spatial UI in 3D:** `pmndrs/uikit` (flexbox panels in 3D), `drei` (Html, Text, Float, Billboard), `troika` (crisp text), `use-gesture`, `react-spring`, `leva` or `tweakpane` for live tuning.
- **Holographic look:** `arwes` (frames and sounds), `pokemon-cards-css` and the holo-card skill (foil and parallax), glass (`liquid-glass-react`, `liquidGL`), scanline and fresnel shaders (see the shader tools), bloom with `pmndrs/postprocessing`.
- **React Bits, Magic UI, motion-primitives, GSAP, Lenis:** the polish stack from the website-polish page; use React Bits for animated backgrounds and text.
- **Immersive and gesture:** `pmndrs/xr`, `A-Frame`, WebXR spec, `AR.js`, `MediaPipe` hand tracking for waving over the torus to rotate it.
- **Spatial audio:** `Steam Audio`, `Omnitone`, `JSAmbisonics`, `libspatialaudio` so notes live at positions in the scene.

## Design rules taken from the references
1. One cyclic axis, events pinned to positions, density carries the story (never erase within a cycle).
2. Always show the raw source beside the inference (the transcription must not hide behind its confidence).
3. A fixed NOW line for time; everything else moves past it.
4. Dual views of the same data: spatial (fretboard, torus) and linear (TAB, timeline).
5. Make loops work muted and in 20 seconds; export shareable clips and images.
6. Colour semantics: fifths one hue family, fourths its mirror; keep a legend.

## Honesty and safety
- The torus and mirror ideas are real music theory (Tonnetz, inversional symmetry, negative harmony). Branding a pattern as a personal "secret" discovery is the creator's claim; credit the Tonnetz research and the sources in the app.
- Cymatics images are real physics, but claims that particular frequencies heal or change emotion are not established; label such features artistic.
- Do not copy the creators' footage, branding, names or text. Build your own visuals from the open maths.
- Honour `prefers-reduced-motion`; avoid flashing and fast large rotation; cap GPU load; test on a phone.

## Agent hand-off prompt
```
Read https://tools-skills.vercel.app/ROUTER.md, then routing/topics/sacred-geometry-music-interfaces.md, workflows/soundwave-sacred-geometry-and-holographic-interfaces.md, workflows/sound-wave-music-studio-app.md and workflows/sacred-geometry-and-spatial-motion-toolkit.md in https://github.com/SacredRebel/Tools-skills. I am rebuilding these reference interfaces inside my existing Soundwave app, as my own implementations (not copies): (1) a circle-of-fifths ring where each played chord inks a polygon that accumulates into a mandala; (2) a Tonnetz torus: hex lattice of the 12 pitch classes that wraps into a 3D torus and lights notes and chord triangles live; (3) a guitar view with a 3D fretboard, a scrolling colour TAB with a fixed playhead, and the raw audio beside it; (4) a cymatics view where the detected pitch drives a Chladni nodal pattern shader; (5) a sonification view (heightmap scan or ray-traced delays) with spatial audio; (6) a library of sacred geometry patterns (flower of life, Metatron, Platonic solids, Islamic girih, Lissajous, Sri Yantra) as backgrounds and loaders; all inside a spatial holographic UI with React Bits, uikit, glass and bloom. Give me a TOOL PLAN: for each view the tools, the math, effort, performance budget and a fallback, plus a "Considered and rejected" line. Build view (1) first with live input and show me before the rest. Treat emotion and frequency claims as perception, credit sources, honour prefers-reduced-motion, and show diffs before changing existing code.
```
