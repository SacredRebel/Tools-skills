# Topic: Sound and visual-sound pipeline: capture, pitch, tuning, synthesis, visuals, cymatics, spatial

The stage-by-stage rail for apps that listen to sound and show it: recording, pitch and feature analysis, just intonation and microtonal tuning maths, Web Audio synthesis, waveforms and spectrograms, audio-reactive visuals, Chladni and cymatics patterns, and spatial audio. Read workflows/sound-and-visual-sound-pipeline.md first.

- Entries: 47 across 3 categories
- Categories to also check: [`Audio & Music`](../categories/audio-and-music.md), [`Creative Coding`](../categories/creative-coding.md)
- Router: [ROUTER.md](../ROUTER.md)

## Start here (editor's picks for this topic)

- **pitchy** (library, 0BSD) Small pitch detection module for the browser and Node using the McLeod method; returns pitch and a clarity value. Actively maintained. _Use when:_ you need a light, accurate live pitch detector for a tuner or note listener in a web app. <https://github.com/ianprime0509/pitchy> `id:pitchy`
- **SonicWeave** (library, MIT) TypeScript language and library for calculating with musical frequencies, ratios and equal temperaments; the engine of Scale Workshop 3. _Use when:_ code must compute exact tuning ratios, cents and scales in JavaScript or TypeScript. <https://github.com/xenharmonic-devs/sonic-weave> `id:sonic-weave`
- **Meyda** (library, MIT) JavaScript audio feature extraction: loudness, spectral centroid, chroma, MFCC and others, live or offline. _Use when:_ visuals or feedback should follow the character of a sound, not only its pitch or volume. <https://github.com/meyda/meyda> `id:meyda`
- **Tone.js** (library, MIT) A Web Audio framework for making interactive music in the browser. _Use when:_ building interactive music and sound in the browser. <https://github.com/Tonejs/Tone.js> `id:tonejs-tone-js`
- **wavesurfer.js** (library, BSD-3-Clause) Audio waveform player _Use when:_ you want an interactive audio waveform with regions, spectrogram and recording plugins. <https://github.com/katspaugh/wavesurfer.js> `id:katspaugh-wavesurfer-js`
- **Spectro** (app, MIT) Real-time spectrogram for the web, drawn with WebGL, from the microphone or a file. _Use when:_ you want a fast scrolling spectrogram as a reference or starting point. <https://github.com/calebj0seph/spectro> `id:spectro`
- **Butterchurn** (library, MIT) WebGL implementation of the MilkDrop music visualiser with thousands of community presets. _Use when:_ you want rich ready-made audio-reactive visuals in a web app with little work. <https://github.com/jberg/butterchurn> `id:butterchurn`
- **chladni (p5.js)** (example, MIT) p5.js demonstration of sand forming Chladni figures, using a closed-form solution of the wave equation. _Use when:_ you need the actual formula for Chladni patterns in readable code. <https://github.com/addiebarron/chladni> `id:addiebarron-chladni`
- **omnitone** (library, Apache-2.0) Spatial Audio Rendering on the web. _Use when:_ you want ambisonic and binaural spatial audio rendering on the web. <https://github.com/GoogleChrome/omnitone> `id:googlechrome-omnitone`
- **Scale Workshop** (app, MIT) Browser app to design, hear and visualise microtonal and just-intonation scales, and export them as tuning files for synths. _Use when:_ you need to build or study a just-intonation or microtonal scale and export it (Scala .scl/.kbm) for an instrument or app. <https://github.com/xenharmonic-devs/scale-workshop> `id:scale-workshop`

Step-by-step guide: [`workflows/sound-and-visual-sound-pipeline.md`](../../workflows/sound-and-visual-sound-pipeline.md)

**Cautions:** Check each licence before building a tool in (GPL and AGPL are marked in the workflow); treat frequency-healing claims as unproven; run analysis in an AudioWorklet; honour prefers-reduced-motion.

## How to use this file (do not skip)

1. Write down the task as 2-6 needs (for example: caption, animate, render, add sound).
2. Read EVERY group heading below and the full list under each group that could touch a need. Do not stop at the first match; popular tools are not always the best fit.
3. Shortlist 1-3 candidates per need. Prefer entries marked featured in the shortlist, then compare licence, kind, maintenance and fit.
4. Answer with a TOOL PLAN table: need | chosen tool (url) | why it fits | how to use it in this workflow | fallback.
5. Add a line `Considered and rejected:` naming relevant tools you did not pick and why. This proves you read the list.
6. If a need is not covered here, say so and check the related files linked at the top before searching elsewhere.
7. Links are not installed tools. Check licence, security and cost upstream and ask the user before installing, paying or running third-party code.

## Everything tagged for this topic

### Agent skills and collections (1)

- **awesome-audio-visualization** (collection) A curated list about Audio Visualization. _Use when:_ you want a curated list of audio-visualization libraries and demos for audio-reactive site visuals. <https://github.com/willianjusten/awesome-audio-visualization> `id:willianjusten-awesome-audio-visualization`

### Frameworks, libraries and SDKs (20)

- **pitchfinder** (library) A compilation of pitch detection algorithms for Javascript. _Use when:_ you want pitch detection algorithms in JavaScript for a live note listener or tuner. <https://github.com/peterkhayes/pitchfinder> `id:peterkhayes-pitchfinder`
- **aubio** (library, GPL-3.0) C library with Python bindings for pitch, onset, beat and tempo detection in audio. _Use when:_ you need onsets, beats and pitch from one mature native library; GPL licence. <https://github.com/aubio/aubio> `id:aubio`
- **audioMotion-analyzer** (library, AGPL-3.0) High-resolution real-time spectrum analyser module with no dependencies: bars, octave bands, radial mode. _Use when:_ you need an accurate, good-looking spectrum display; AGPL licence. <https://github.com/hvianna/audioMotion-analyzer> `id:audiomotion-analyzer`
- **Butterchurn** (library, MIT) WebGL implementation of the MilkDrop music visualiser with thousands of community presets. _Use when:_ you want rich ready-made audio-reactive visuals in a web app with little work. <https://github.com/jberg/butterchurn> `id:butterchurn`
- **freqi** (library, GPL-3.0) Small JavaScript API that generates note frequencies for the Web Audio API in several tuning systems, including just-intonation modes. _Use when:_ you want quick frequency tables for an oscillator in a chosen tuning; GPL licence. <https://github.com/rjbultitude/freqi> `id:freqi`
- **JSAmbisonics** (library, BSD-3-Clause) A JS library for first-order ambisonic (FOA) and higher-order ambisonic (HOA) processing for browsers, using Web Audio. _Use when:_ you want ambisonic processing in JavaScript. <https://github.com/polarch/JSAmbisonics> `id:polarch-jsambisonics`
- **leva** (library, MIT) React-first components GUI _Use when:_ you want a React GUI panel to tune 3D and shader parameters live. <https://github.com/pmndrs/leva> `id:pmndrs-leva`
- **libspatialaudio** (library) Spatial Audio rendering library, with Ambisonic encoding/decoding, binauralization in C++ _Use when:_ you want ambisonic encoding, decoding and binaural rendering in C++. <https://github.com/videolan/libspatialaudio> `id:videolan-libspatialaudio`
- **microtonal-utils** (library) JavaScript library for precise calculation with microtonal intervals and notes, including naming of just-intonation intervals. No licence file. _Use when:_ you need interval names and exact ratio arithmetic for just intonation; check the licence before shipping it. <https://github.com/m-yac/microtonal-utils> `id:microtonal-utils`
- **MTS-ESP** (library, 0BSD) C/C++ library that lets audio plugins share one live microtuning across a whole session. _Use when:_ building a plugin or desktop instrument that must follow a master tuning in a DAW. <https://github.com/ODDSound/MTS-ESP> `id:mts-esp`
- **nnAudio** (library, MIT) Audio processing by using pytorch 1D convolution network _Use when:_ computing spectrograms on the GPU inside PyTorch. <https://github.com/KinWaiCheuk/nnAudio> `id:kinwaicheuk-nnaudio`
- **omnitone** (library, Apache-2.0) Spatial Audio Rendering on the web. _Use when:_ you want ambisonic and binaural spatial audio rendering on the web. <https://github.com/GoogleChrome/omnitone> `id:googlechrome-omnitone`
- **pitchy** (library, 0BSD) Small pitch detection module for the browser and Node using the McLeod method; returns pitch and a clarity value. Actively maintained. _Use when:_ you need a light, accurate live pitch detector for a tuner or note listener in a web app. <https://github.com/ianprime0509/pitchy> `id:pitchy`
- **SonicWeave** (library, MIT) TypeScript language and library for calculating with musical frequencies, ratios and equal temperaments; the engine of Scale Workshop 3. _Use when:_ code must compute exact tuning ratios, cents and scales in JavaScript or TypeScript. <https://github.com/xenharmonic-devs/sonic-weave> `id:sonic-weave`
- **steam-audio** (library, Apache-2.0) Valve's Steam Audio SDK: physics-based spatial audio with HRTF binaural rendering, occlusion, reflections and reverb for 3D scenes, with engine plugins. _Use when:_ you want physics-based spatial audio with occlusion, reflections and reverb in 3D scenes. <https://github.com/ValveSoftware/steam-audio> `id:valvesoftware-steam-audio`
- **Surge tuning-library** (library, MIT) Header-only C++ library that parses Scala .scl and .kbm tuning files and returns the frequency of every key. _Use when:_ a native audio engine or plugin must load standard tuning files. <https://github.com/surge-synthesizer/tuning-library> `id:surge-tuning-library`
- **svelte-tweakpane-ui** (library, MIT) Svelte component library wrapping UI elements from Tweakpane, plus some additional functionality for convenience and flexibility. _Use when:_ you want Tweakpane controls in a Svelte app. <https://github.com/kitschpatrol/svelte-tweakpane-ui> `id:kitschpatrol-svelte-tweakpane-ui`
- **tune.js** (library) Web Audio tuning library holding thousands of historical, microtonal and just-intonation scales from the Scala archive. No licence file. _Use when:_ a web synth should switch between many ready-made tunings without you entering the ratios by hand. <https://github.com/abbernie/tune> `id:tune-js`
- **Tweakpane** (library, MIT) Compact GUI for tuning JavaScript parameters with live sliders and controls, handy for dialing in animations. _Use when:_ you want live sliders to tune motion and visual parameters. <https://github.com/cocopon/tweakpane> `id:cocopon-tweakpane`
- **xen-dev-utils** (library, MIT) Small TypeScript utilities for tuning maths: fractions, primes, cents and interval conversion, used across the Scale Workshop tools. _Use when:_ you only need the low-level ratio and cents maths for a tuner or a just-intonation comparison. <https://github.com/xenharmonic-devs/xen-dev-utils> `id:xen-dev-utils`

### Apps, platforms, APIs and websites (15)

- **allkaraoke** (app) Online Karaoke game with pitch detection in your browser _Use when:_ you want an example of in-browser pitch detection driving a game UI. <https://github.com/Asvarox/allkaraoke> `id:asvarox-allkaraoke`
- **cables** (platform) Node-based visual programming tool for real-time WebGL content, with audio analysis operators; exports to the web. _Use when:_ you want to prototype audio-reactive visuals by patching nodes before writing code. <https://cables.gl/> `id:cables-gl`
- **Chrome Music Lab** (website) Google's set of small browser music experiments: spectrogram, harmonics, oscillators and more, with open-source code. _Use when:_ you want proven, simple interaction patterns for teaching sound and harmony visually. <https://musiclab.chromeexperiments.com/> `id:chrome-music-lab`
- **CymaScope** (website) Reference site for cymatics imagery made with a laboratory instrument that shows sound as patterns on water. _Use when:_ you want real cymatics imagery as a visual reference for what a simulation should resemble. <https://cymascope.com/> `id:cymascope`
- **CymaVis** (website) Set of free browser tools for cymatics: Chladni plate, 3D water surface, frequency pages that discuss the evidence, and sand table patterns. _Use when:_ you want more cymatics interface references; its frequency pages cover what the evidence says. <https://cymavis.com/> `id:cymavis`
- **CymaVis Chladni Plate Simulator** (website) Browser Chladni plate simulator: particles settle on nodal lines from a tone, microphone or audio file, with several pattern modes, PNG export and share links. _Use when:_ you want a reference for sound-driven nodal patterns before building your own shader version. <https://cymavis.com/chladni> `id:cymavis-chladni-plate-simulator`
- **friture** (app, GPL-3.0) Real-time audio visualizations (spectrum, spectrogram, etc.) _Use when:_ you want real-time spectrum and spectrogram views for analysing a mic input. <https://github.com/tlecomte/friture> `id:tlecomte-friture`
- **Leimma** (website) Browser tool for exploring, creating and playing tuning systems from many cultures, with MIDI output. _Use when:_ you want to hear and compare tuning systems in the browser as a design reference. <https://isartum.net/leimma> `id:leimma`
- **Scale Workshop** (app, MIT) Browser app to design, hear and visualise microtonal and just-intonation scales, and export them as tuning files for synths. _Use when:_ you need to build or study a just-intonation or microtonal scale and export it (Scala .scl/.kbm) for an instrument or app. <https://github.com/xenharmonic-devs/scale-workshop> `id:scale-workshop`
- **Sonic Visualiser** (app, GPL-2.0) Desktop application for viewing, analysing and annotating music recordings with spectrograms and analysis plugins. _Use when:_ you need to inspect a recording in depth by hand to check what an algorithm reports. <https://github.com/sonic-visualiser/sonic-visualiser> `id:sonic-visualiser`
- **SPARTA** (app, GPL-3.0) Collection of spatial audio plugins: ambisonic encoders and decoders, binauralisers, panners and room tools. _Use when:_ producing or monitoring ambisonic and binaural audio in a DAW. <https://github.com/leomccormack/SPARTA> `id:sparta-spatial-audio`
- **Spectro** (app, MIT) Real-time spectrogram for the web, drawn with WebGL, from the microphone or a file. _Use when:_ you want a fast scrolling spectrogram as a reference or starting point. <https://github.com/calebj0seph/spectro> `id:spectro`
- **Synesthesia** (app) Paid desktop VJ application that runs audio-reactive shader scenes, including imported Shadertoy and ISF shaders. _Use when:_ you want a finished tool for performing audio-reactive visuals live. <https://synesthesia.live/> `id:synesthesia-live`
- **TouchDesigner** (app) Node-based desktop environment for real-time visuals and installations; free for non-commercial use, paid for commercial. _Use when:_ building live or installation visuals from audio at a professional level on a desktop. <https://derivative.ca/> `id:touchdesigner`
- **Xenharmonic Wiki** (website) Community encyclopedia of tuning theory: just intonation, harmonic series, temperaments, interval names and notation. _Use when:_ an agent must look up a tuning concept or an interval's ratio and name before implementing it. <https://en.xen.wiki/> `id:xenharmonic-wiki`

### Models, research and datasets (3)

- **CREPE** (model, MIT) Pre-trained neural network for monophonic pitch tracking from audio, a long-standing accuracy reference. _Use when:_ you analyse recordings offline in Python and accuracy matters more than speed. <https://github.com/marl/crepe> `id:crepe`
- **PESTO** (model, LGPL-3.0) Very small self-supervised pitch estimation model from Sony CSL that runs in real time. _Use when:_ you want neural pitch tracking that is light enough for live use on a CPU. <https://github.com/SonyCSLParis/pesto> `id:pesto`
- **Scala and the scale archive** (dataset) Home of the Scala tuning software and its archive of over 5,000 scales in the .scl format that most tuning tools read. _Use when:_ you need the reference collection of historical and just-intonation scales, or the .scl file format definition. <https://www.huygens-fokker.org/scala/> `id:scala-scale-archive`

### Learning, examples and other (8)

- **chladni (p5.js)** (example, MIT) p5.js demonstration of sand forming Chladni figures, using a closed-form solution of the wave equation. _Use when:_ you need the actual formula for Chladni patterns in readable code. <https://github.com/addiebarron/chladni> `id:addiebarron-chladni`
- **Chladni_Figures** (example, MIT) Python simulation of Chladni figures with an explanation of the maths behind the nodal patterns. _Use when:_ you want to generate still Chladni pattern images offline or verify the maths. <https://github.com/ratwolfzero/Chladni_Figures> `id:chladni-figures-python`
- **Jintone** (example, AGPL-3.0) Browser keyboard for playing in just intonation on a lattice of pure intervals. Small and not updated since 2021. _Use when:_ you want a reference for laying notes out on a just-intonation lattice; study it, mind the AGPL licence. <https://github.com/mhauru/Jintone> `id:jintone`
- **PitchDetect** (example, MIT) Classic small example of pitch detection in Web Audio using autocorrelation. _Use when:_ you want the simplest readable example of a browser tuner to learn from. <https://github.com/cwilso/PitchDetect> `id:pitchdetect`
- **threejs-audio-reactive-visual** (example, MIT) Compact audio-reactive 3D visual made with three.js and the Web Audio analyser. _Use when:_ you want a clean example of wiring audio analysis to three.js geometry and shaders. <https://github.com/kekkorider/threejs-audio-reactive-visual> `id:threejs-audio-reactive-visual`
- **Wavefield** (example, MIT) WebGL visual instrument that turns sound into wave-field patterns inspired by cymatics and Chladni plates. New and small. _Use when:_ you want a shader-based starting point for cymatics-style visuals driven by live sound. <https://github.com/niko-dellic/wavefield> `id:wavefield`
- **Web Audio Spectrogram** (example, Apache-2.0) Compact live spectrogram built on the Web Audio API. _Use when:_ you want a small, permissively licensed spectrogram example to adapt. <https://github.com/borismus/spectrogram> `id:borismus-spectrogram`
- **woscope** (example, MIT) WebGL oscilloscope that draws stereo audio as XY Lissajous figures with a beam-like glow. Not updated since 2017. _Use when:_ you want to draw harmonic ratios as Lissajous figures, where pure intervals make stable shapes. <https://github.com/m1el/woscope> `id:woscope`

