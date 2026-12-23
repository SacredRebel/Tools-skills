# Sound-built temples and 3D assets: from a real sound to a building on the map

Written 2026-12-23. For anyone designing temples, buildings and 3D assets, and their agents (any model). This is added knowledge and tools for an existing design workflow, not a replacement for it. Read this whole page before temple or resonance-building work. Nothing here was run end to end; build one small temple first.

## The goal

3D temples, resonance temples and other buildings whose shapes come from **real sound**: frequencies, intervals, vibration patterns and sacred geometry. They are concept designs for real construction on a real property, shown as buildings on a map and used to raise money for building them. The shape must be traceable to a sound ("this tier is this phrase", "this floor pattern is this note on a plate"), not just decorated with geometry.

## Where everything is

Every tool named here is in `catalog/tools.json` of this repository (site: `https://tools-skills.vercel.app`).

Read in this order:

| # | File in the repo | What it gives you |
|---|---|---|
| 1 | `AGENTS.md` | The rules. The catalog is a list of links, not permission to install. Ask the user before any download |
| 2 | `routing/ROUTER.md` | The entry point for picking tools |
| 3 | `workflows/sound-and-visual-sound-pipeline.md` | The seven-stage tool rail: capture, listen, tune, sound, see, pattern, space. Machine form: `pipelines/sound-visual.json` |
| 4 | `workflows/soundwave-sacred-geometry-and-holographic-interfaces.md` | Six reference interfaces with rebuild recipes, plus the sacred geometry maths |
| 5 | `workflows/sacred-geometry-and-spatial-motion-toolkit.md` | Flower of life, Metatron's cube, golden spiral, mandala and tiling recipes |
| 6 | `workflows/world-building-3d-assets-and-characters.md` | Engines, asset generation, maps: where the finished temples go |
| 7 | `workflows/photorealistic-worlds-and-environments.md` | Making the result look real |
| 8 | `routing/topics/sacred-geometry-music-interfaces.md`, `sacred-geometry-and-spatial-motion.md`, `audio-and-music.md`, `world-building-3d-assets-and-characters.md` | Every catalog entry for each topic, with when to use it |
| 9 | `research-briefings/soundwave-youtube/` | The owner's source videos, written up. Open `iphone-7376-kailasa-temple-sonification.html`, `iphone-7138-palmanova-city-bell.html`, `iphone-7375-temple-acoustics-india.html`, `iphone-7279-music-symmetry-circle.html`, `iphone-7570-music-torus-secret-pattern.html` |
| 10 | `research-briefings/geometric-astrology/` | `belur-pillar-sound-unfrozen.html`, `dc-plan-sound-unfrozen.html`, and the sacred geometry briefings (`four-secrets-sacred-geometry-gilbert.html`, `merkaba-black-cube-gilbert.html`) |

For anything not named below, search the catalog in plain words. It prints names and links and installs nothing:

```
python scripts/lookup.py "what you need, in plain words" --n 6
```

Add `--cat audio` to stay in sound, `--open` for open-source only.

## The method: how a sound becomes a building

These are the rules the owner's Soundwave app already uses. They are plain maths, so you can rebuild them in Blender, Python or three.js.

### 1. Measure the sound

From a recording, get these numbers:

| Number | Meaning | Tool (catalog id) |
|---|---|---|
| Loudness over time | How loud, moment by moment | `librosa-librosa` (Python), `meyda` (browser) |
| Onsets | Where each new strike begins | `librosa-librosa` |
| Pitch | The frequency in Hz | `crepe` (most accurate, Python), `pitchy` (live, browser) |
| Notes | Audio turned into notes | `spotify-basic-pitch` |
| Chroma | How much of each of the 12 notes sounds | `librosa-librosa`, `meyda` |
| Phrases | Where the music turns (notes change, or a pause) | from chroma change plus silence |
| Overtone count | Few for a plain tone, many for a rich one | from the spectrum |
| Pure ratios | The nearest simple ratio (3:2, 5:4) and how far off | `sonic-weave`, `scala-scale-archive` |

### 2. Sound to stone (the "Kailasa grammar", run backwards)

The top is the start of the recording, as if carved down from the top of a rock.

- **Time becomes height.** A phrase that lasts longer makes a taller tier.
- **Loudness becomes width.** A louder phrase makes a wider tier.
- **Every strike becomes an edge**: a ring on a column or a step between tiers.
- **The notes you return to set the symmetry**: the number of sides of the plan.

Three structures come from this:

| Structure | Rule |
|---|---|
| **Pillar** | The loudness curve turned on a lathe. One ring per onset. The overtone count sets the number of flutes |
| **Temple** | One star-shaped tier per phrase, first phrase on top. As tall as the phrase lasted, as wide as it was loud. The star's points follow the main chord. Colour each tier by its note |
| **Star fort (mandala)** | Put the 12 notes on a circle in fifths order. Each chord is a polygon through its notes and becomes a wall ring. The most-used notes become bastions. The temple stands in the middle |

### 3. Stone to sound (checking a design, or sounding a real temple)

- A hall of width W rings at **f = c / 2W** (c = 343 m/s). Fold the result by octaves into hearing range. The widest tier is the deepest tone; a tier half as wide is one octave up.
- A closed chamber Lx × Ly × Lz rings at **f = (c/2) · √((nx/Lx)² + (ny/Ly)² + (nz/Lz)²)** for whole numbers nx, ny, nz.
- To read an existing elevation or photo: scan it row by row from the top. Each row gives a width, and each sharp change in the outline is a strike.

Use this both ways: design a chamber so it rings at the note the temple was built from, then state that note on the building's card in the game.

### 4. Vibration patterns for floors, domes, windows and reliefs

A plate driven at one pitch leaves sand on the lines that stay still.

- **Square plate:** z = cos(nπx)·cos(mπy) − cos(mπx)·cos(nπy). The pattern is where z = 0.
- **Round plate:** z = Jₙ(k·r)·cos(nθ), with k a zero of the Bessel function: n diameters, s − 1 rings.
- **Ball of air (3D, for a dome or inner chamber):** ψ = jₗ(k·r)·Yₗᵐ(θ, φ).
- A pattern only rings at its own natural frequency. Bigger, thinner or softer plates ring lower. So pick the plate's size and material, then let the temple's note choose the pattern.

Turn the nodal lines into geometry: inlay lines in a floor, ribs of a dome, the tracery of a window, or a height map for a carved relief.

Tools: `addiebarron-chladni` (formula in code), `chladni-figures-python` (still images you can use as height maps), `cymavis-chladni-plate-simulator` (reference to compare against), `ucl-bug-jwave` (real wave simulation for vibration modes).

### 5. Sacred geometry from intervals

- **Star polygons:** connect every k-th point of 12. k = 7 gives the star of fifths.
- **Chord polygons:** a chord's notes on the circle of fifths make its polygon. Stack them for a mandala.
- **Lissajous curves:** two oscillators at an interval's ratio (2:3 fifth, 3:4 fourth, 4:5 third). Use them as window and screen patterns. Tool: `woscope`.
- **Tonnetz and torus:** a hexagonal lattice where neighbours are fifths and thirds, which wraps into a torus. Good for a dome or a ring building. Tools: `cifkao-tonnetz-viz`, `tonnetz-imaginary`.
- **Solids:** the five Platonic solids and their relatives for crystals, finials and inner sanctums. Tools: `levskaya-polyhedronisme`, `virtualritz-polyhedron-ops`, `dmnsgn-primitive-geometry`.
- **Star tilings (girih):** for walls and floors. Tools: `evoluteur-islamic-patterns`, `thebeachlab-islamic-geometry`, `islamic-star-patterns-craig-s-kaplan` (theory).
- **Flower of life, Metatron's cube, golden spiral, Sri Yantra:** recipes are in file 5 above.

### 6. Hear the temple

Once a temple exists as a model, simulate how it sounds and use that in the game when a player walks in.

| Need | Tool |
|---|---|
| Echoes and impulse response of a plan or room (Python) | `lcav-pyroomacoustics` |
| Sound moving through a 3D hall or temple, compared with recordings | `seicheacoustics-seiche` |
| Spatial sound with reflections in the game engine | `valvesoftware-steam-audio` |
| Spatial sound on a web page | `googlechrome-omnitone` |

## Building the model

| Step | Tool (catalog id) | Note |
|---|---|---|
| Drive Blender from an agent | `ahujasid-blender-mcp` (live Blender), `nirholas-blender-mcp` (headless) | |
| Blender skills for agents | `kajisho5-blender-skill`, `el4cteo-blender-skills`, `arjun988-blender-skills` | Turntable renders and checks |
| Procedural geometry in Blender from Python | `carson-katri-geometry-script` | GPL: fine as a tool |
| Exact parametric solids (lathes, stars, tiers) | `gumyr-build123d`, `cadquery-cadquery`, `openscad-openscad` | Good for the pillar and tier rules above |
| Rule-based buildings | `mxgmn-markovjunior` | |
| AI detail or concept meshes | `tencent-hunyuan-hunyuan3d-2-1`, `trellis` | Check each model's licence |
| Natural surroundings | `infinigen` | |
| Shrink and check the GLB for the game | `donmccurdy-gltf-transform`, `glbforge-glbforge` | |
| Three.js scenes | `cloudai-x-threejs-skills` | |
| Shader patterns | `patriciogonzalezvivo-lygia` | |

Suggested order for one temple:

1. Pick or record a sound (a handpan phrase, a chant, a single bell).
2. Measure it (section 1). Save the numbers as a small JSON file next to the model.
3. Build the massing from the rules in section 2 with `gumyr-build123d` or Blender Python.
4. Add patterns from sections 4 and 5 to floors, domes, windows and walls.
5. Check the main chamber's ringing note with section 3. Adjust a dimension until it matches the source note.
6. Add detail and materials, then export a GLB and shrink it.
7. Deliver with a card: the source sound, the note in Hz, which rule made which part.

## Working code for this method

Soundwave (the owner's private app, not public) contains working code for all of sections 1 to 4, and it exports GLB and STL:

- `client/src/core/geometry/`: `sound-analysis.ts`, `structures.ts`, `stone.ts`, `chladni.ts`, `bessel.ts`, `room-modes.ts`, `raytrace.ts`
- `client/src/components/temple/structures3d.ts`: the pillar, temple and star-fort builders

You do not need this code to follow the method above. If you want it, ask the owner for access.

## Rules

- **Ask the user before every download or install.** Name the tool, source and size.
- **Licences:** MIT, Apache and BSD are safe to build into the game. GPL and AGPL tools are fine to use as desktop tools, but do not build their code into the game without asking the owner.
- **Honesty:** everything in sections 3 and 4 is a simulation, a model of a plate or a room. Say "simulated" on the card. Cymatics is real physics; claims that a frequency heals are not established, so label feeling and chakra words as an artistic lens.
- **Do not copy** other creators' footage, names or branding from the briefings. Build from the open maths.
- **Game budget:** The owner's PC has no graphics card. Keep each temple GLB small, bake colours into vertices or small textures, and deliver a low-detail version for the map view.
- **Nothing floats:** a building sits flat on the ground with the terrain flattened under it.
- **Adding tools to the catalog:** follow the writing protocol in `AGENTS.md` (additive only, validate before pushing). A new sound or cymatics tool also gets its id added to one stage in `pipelines/sound-visual.json`.

## What to keep with each design

For each temple: the GLB, three renders (front, top, eye level on the ground), the measurement JSON, and the card text. State what was measured, what was simulated and what was styled by hand. These are concepts for real buildings: a simulation here is never an engineering result.
