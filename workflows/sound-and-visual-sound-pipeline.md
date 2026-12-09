# Sound and visual-sound pipeline: capture, listen, tune, sound, see, pattern, space

Written 2026-12-09. Soundwave is a web app (React, TypeScript, Vite, Express), so the first pick in each row is a browser tool.
Every id below is a catalog id. Nothing here has been installed or run. Picks come from each tool's description, licence, activity and stars, not from testing.

**Licence rule:** MIT, Apache, BSD, ISC and 0BSD are safe to build into the app. GPL and AGPL tools (marked ⚠) are fine to *use* as desktop tools or to study, but building them into Soundwave's code would put Soundwave under the same licence. Ask the owner first.

Related: [music studio app](sound-wave-music-studio-app.md) and [sacred geometry and holographic interfaces](soundwave-sacred-geometry-and-holographic-interfaces.md) cover interface and UI choices; this file is the stage-by-stage tool rail. Machine form: `pipelines/sound-visual.json`.

## How to use this card

1. Find the stage your task belongs to.
2. Take the **first pick**, unless the "switch when" column describes your case.
3. For anything not on this card, run the lookup (see the bottom).
4. Before adding any dependency: tell the owner the name, source and size, and wait for a yes.

## Stage 1 — Capture: get sound in

| Need | First pick | Switch when |
|---|---|---|
| Record the microphone in the browser | `recordrtc` | Small Opus files needed → `opus-recorder` |
| One Web Audio API across browsers | `standardized-audio-context` | Already on Tone.js → `tonejs-tone-js` wraps it |
| Edit or clean a recording by hand | `audacity-audacity` | Full multitrack production → Ardour (in catalog) |

## Stage 2 — Listen: turn sound into numbers

| Need | First pick | Switch when |
|---|---|---|
| Live pitch for a tuner | `pitchy` | Want several algorithms to compare → `peterkhayes-pitchfinder`; learning example → `pitchdetect` |
| Timbre, loudness, chroma for feedback or visuals | `meyda` | Need key, tempo, deep analysis → `essentia-js` ⚠ AGPL |
| Most accurate pitch on saved recordings (Python) | `crepe` | Must run live on a CPU → `pesto` |
| Audio to notes (MIDI) | `spotify-basic-pitch` | As a ready app → `damrsn-neuralnote` |
| Split a song into stems | `deezer-spleeter` | Simple desktop app → `stemrollerapp-stemroller` |
| Check an algorithm by eye | `sonic-visualiser` ⚠ GPL (desktop use only) | Live meters → `tlecomte-friture` ⚠ GPL |

## Stage 3 — Tune: ratios, just intonation, scales

| Need | First pick | Switch when |
|---|---|---|
| Ratio, cents and scale maths in TypeScript | `sonic-weave` | Only low-level fractions and cents → `xen-dev-utils` |
| Note names, chords, 12-tone theory | `tonaljs-tonal` | — |
| Ready-made historical and just scales | `scala-scale-archive` (the .scl files) | Want them pre-loaded in JS → `tune-js` (no licence file: ask first) |
| Design and hear a scale | `scale-workshop` | Compare world tuning systems → `leimma` |
| Look up a tuning concept | `xenharmonic-wiki` | — |
| Native plugin tuning | `surge-tuning-library` | Session-wide tuning in a DAW → `mts-esp` |

## Stage 4 — Sound: make and shape audio

| Need | First pick | Switch when |
|---|---|---|
| Synths, scheduling, effects in the browser | `tonejs-tone-js` | Custom signal processing as functions → `elementary-audio` |
| Heavy custom DSP compiled to the web | `grame-cncm-faust` | Live-coding research → `supercollider-supercollider` ⚠ GPL |

## Stage 5 — See: visual sound

| Need | First pick | Switch when |
|---|---|---|
| Waveform with regions | `katspaugh-wavesurfer-js` | Multitrack → `naomiaro-waveform-playlist` |
| Live spectrogram | `spectro` | Smallest example to adapt → `borismus-spectrogram` |
| Spectrum bars and bands | `audiomotion-analyzer` ⚠ AGPL | Need a permissive licence → build on the Web Audio analyser with `meyda` |
| Rich ready-made reactive visuals | `butterchurn` | Live-coded visuals → `hydra-synth-hydra` ⚠ AGPL |
| 3D reactive scenes | `mrdoob-three-js` with `threejs-audio-reactive-visual` as the example | Prototype by patching nodes → `cables-gl` |
| Harmony as a map | `cifkao-tonnetz-viz` | — |

## Stage 6 — Pattern: cymatics and sacred geometry from sound

| Need | First pick | Switch when |
|---|---|---|
| Chladni pattern formula in code | `addiebarron-chladni` | Still images offline → `chladni-figures-python` |
| Shader cymatics driven by live sound | `wavefield` (new, small: treat as a starting point) | Reference of the real thing → `cymascope`, `cymavis-chladni-plate-simulator` |
| Pure intervals as shapes (Lissajous) | `woscope` | — |
| Shader building blocks (shapes, noise, symmetry) | `patriciogonzalezvivo-lygia` | Test ideas fast → `shadertoy` |
| Geometric pattern generators | `evoluteur-islamic-patterns` | Polyhedra → `levskaya-polyhedronisme` |

**Honest gap:** no ready-made library draws sacred geometry (flower of life, Metatron's cube, mandalas) from live sound. Searches on 2026-12-09 found none. This is Soundwave's own build: a ratio from stage 3 → a shape rule → a shader from this stage.

## Stage 7 — Space: spatial audio

| Need | First pick | Switch when |
|---|---|---|
| Binaural / ambisonic playback on the web | `googlechrome-omnitone` | Ambisonic processing → `polarch-jsambisonics` |
| Physics-based 3D rooms | `valvesoftware-steam-audio` | — |
| Producing ambisonic audio in a DAW | `sparta-spatial-audio` ⚠ GPL (desktop use only) | — |

## The chain that makes Soundwave unique

microphone → `pitchy` (frequency) → `sonic-weave` (nearest pure ratio and how far off, in cents) → a shape rule (ratio 3:2 = one figure, 5:4 = another) → shader pattern (`patriciogonzalezvivo-lygia` blocks, Chladni formula) → optional spatial placement (`googlechrome-omnitone`).

## The lookup, for anything not on this card

```
python scripts/lookup.py "what you need, in plain words" --n 6
```

Add `--cat audio` to stay in sound, `--open` for open-source only. It prints names and links; it installs nothing.
