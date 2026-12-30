# Topic: Music studio app: compose, record, analyse and recommend

Web Audio and DSP libraries, pitch, chord and key detection, music theory engines, MIDI and piano-roll editors, notation and guitar tab, waveform editing, recording and USB mic tools, stem separation, audio-to-MIDI, AI music models and MCP, plus React audio UI, holographic and glass design.

- Entries: 194 across 8 categories
- Categories to also check: [`Audio & Music`](../categories/audio-and-music.md), [`Design & UI`](../categories/design-and-ui.md), [`Creative Coding`](../categories/creative-coding.md)
- Router: [ROUTER.md](../ROUTER.md)

## Start here (editor's picks for this topic)

- **tonal** (library) A music theory library for Javascript _Use when:_ you need a JavaScript music theory engine for notes, intervals, scales, chords, keys and chord-scale relationships in the browser or Node, ideal for recommending notes in a scale. <https://github.com/tonaljs/tonal> `id:tonaljs-tonal`
- **pitchfinder** (library) A compilation of pitch detection algorithms for Javascript. _Use when:_ you want pitch detection algorithms in JavaScript for a live note listener or tuner. <https://github.com/peterkhayes/pitchfinder> `id:peterkhayes-pitchfinder`
- **basic-pitch** (library, Apache-2.0) A lightweight yet powerful audio-to-MIDI converter with pitch bend detection _Use when:_ converting audio into MIDI notes. <https://github.com/spotify/basic-pitch> `id:spotify-basic-pitch`
- **wavesurfer.js** (library, BSD-3-Clause) Audio waveform player _Use when:_ you want an interactive audio waveform with regions, spectrogram and recording plugins. <https://github.com/katspaugh/wavesurfer.js> `id:katspaugh-wavesurfer-js`
- **alphaTab** (library) alphaTab is a cross platform music notation and guitar tablature rendering library. _Use when:_ you want to render and play notation and guitar tablature (including Guitar Pro files) in the browser. <https://github.com/CoderLine/alphaTab> `id:coderline-alphatab`
- **vexflow** (library) A JavaScript library for rendering music notation and guitar tablature. _Use when:_ you want to render music notation and guitar tablature on a page. <https://github.com/0xfe/vexflow> `id:0xfe-vexflow`
- **Tone.js** (library, MIT) A Web Audio framework for making interactive music in the browser. _Use when:_ building interactive music and sound in the browser. <https://github.com/Tonejs/Tone.js> `id:tonejs-tone-js`
- **react bits** (library) The largest open-source library of animated, interactive, and customizable React & Next.js components for building standout web products and experiences. Built for humans and AI agents. _Use when:_ you want copy-in animated, interactive React and Next.js components for a standout landing page. <https://github.com/DavidHDev/react-bits> `id:davidhdev-react-bits`
- **audio-ui** (component-library, MIT) Audio controls for React: knobs, faders, meters, waveforms, timelines, sequencers and piano rolls, as headless primitives on npm or shadcn/ui components. _Use when:_ you want React audio controls: knobs, faders, meters, waveforms and timelines for a music-studio interface. <https://github.com/ouestlabs/audio-ui> `id:ouestlabs-audio-ui`
- **arwes** (framework, MIT) Futuristic Sci-Fi UI Web Framework. _Use when:_ you want a futuristic sci-fi UI framework with animated frames, text effects and UI sounds for a holographic look. <https://github.com/arwes/arwes> `id:arwes-arwes`
- **ableton-mcp** (agent-tool, MIT) Control Ableton Live with any LLM: create tracks, arrange clips & compose music via MCP _Use when:_ you want an LLM to control Ableton Live: create tracks, clips and arrangements. <https://github.com/ahujasid/ableton-mcp> `id:ahujasid-ableton-mcp`
- **music21** (library, BSD-3-Clause) music21: a Toolkit for Computer-Aided Musical Analysis and Computational Musicology _Use when:_ you want computer-aided musical analysis and composition in Python: keys, chords, harmony, scores. <https://github.com/cuthbertLab/music21> `id:cuthbertlab-music21`

Step-by-step guide: [`workflows/sound-wave-music-studio-app.md`](../../workflows/sound-wave-music-studio-app.md)

**Cautions:** Run audio analysis in an AudioWorklet; request mic permission and show levels; check licences of AI music models; treat claims about emotional or healing effects of frequencies as unproven; honour prefers-reduced-motion.

## How to use this file (do not skip)

1. Write down the task as 2-6 needs (for example: caption, animate, render, add sound).
2. Read EVERY group heading below and the full list under each group that could touch a need. Do not stop at the first match; popular tools are not always the best fit.
3. Shortlist 1-3 candidates per need. Prefer entries marked featured in the shortlist, then compare licence, kind, maintenance and fit.
4. Answer with a TOOL PLAN table: need | chosen tool (url) | why it fits | how to use it in this workflow | fallback.
5. Add a line `Considered and rejected:` naming relevant tools you did not pick and why. This proves you read the list.
6. If a need is not covered here, say so and check the related files linked at the top before searching elsewhere.
7. Links are not installed tools. Check licence, security and cost upstream and ask the user before installing, paying or running third-party code.

## Everything tagged for this topic

Large list (194 entries): every entry is listed below in brief. Open the group file for full descriptions of any candidate.

### Agent skills and collections (14) - full detail: [sound-wave-music-studio-app/agent-skills-and-collections.md](sound-wave-music-studio-app/agent-skills-and-collections.md)

- **cloudai-x/threejs-skills** (agent-skill): an agent needs to generate or debug Three.js scenes and animations without trial-and-error on the API. `id:cloudai-x-threejs-skills`
- **gsap skills** (agent-skill): an AI coding agent should write correct GSAP code, with the official best practices and plugin patterns. `id:greensock-gsap-skills`
- **motion-design-skill (LottieFiles)** (agent-skill): an agent animates UI or video and needs good timing, easing and entry and exit sequences. `id:lottiefiles-motion-design-skill`
- **awesome-ai-voice** (collection): surveying open-source voice and music generation models. `id:wildminder-awesome-ai-voice`
- **awesome-audio-dsp** (collection): you want curated audio DSP and plugin development resources. `id:billydm-awesome-audio-dsp`
- **awesome-audio-visualization** (collection): you want a curated list of audio-visualization libraries and demos for audio-reactive site visuals. `id:willianjusten-awesome-audio-visualization`
- **awesome-juce** (collection): you want curated JUCE modules, templates and plugins. `id:sudara-awesome-juce`
- **claude-ai-music-skills** (agent-skill): you want a human plus AI music production workflow with skills and templates for Suno. `id:bitwize-music-studio-claude-ai-music-skills`
- **holo-card** (agent-skill): you want an agent skill that builds layered holographic cards with parallax and contour glow. `id:lersent001-holo-card`
- **Impeccable** (agent-skill): your agent's UI output looks generic and you want design commands and automatic design checks. `id:pbakaus-impeccable`
- **musicinformationretrieval.com** (collection): you want instructional notebooks for music information retrieval with librosa. `id:musicinformationretrieval-musicinformationretrieval-com`
- **study-music** (collection): you want a curated music theory wiki of books and resources for an agent or learner. `id:vpavlenko-study-music`
- **taste skill** (agent-skill): Provide visual design direction and browser verification to coding agents. `id:github-leonxlnx-taste-skill`
- **webaudio-examples** (collection): you want runnable examples of Web Audio API features. `id:mdn-webaudio-examples`

### MCP servers and agent tools (2) - full detail: [sound-wave-music-studio-app/mcp-servers-and-agent-tools.md](sound-wave-music-studio-app/mcp-servers-and-agent-tools.md)

- **ableton-mcp** (agent-tool): you want an LLM to control Ableton Live: create tracks, clips and arrangements. `id:ahujasid-ableton-mcp`
- **mcp** (agent-tool): you want an agent to search and install Magic UI components from the editor through MCP. `id:magicuidesign-mcp`

### Frameworks, libraries and SDKs (98) - full detail: [sound-wave-music-studio-app/frameworks-libraries-and-sdks.md](sound-wave-music-studio-app/frameworks-libraries-and-sdks.md)

- **alphaTab** (library): you want to render and play notation and guitar tablature (including Guitar Pro files) in the browser. `id:coderline-alphatab`
- **arwes** (framework): you want a futuristic sci-fi UI framework with animated frames, text effects and UI sounds for a holographic look. `id:arwes-arwes`
- **audio-ui** (component-library): you want React audio controls: knobs, faders, meters, waveforms and timelines for a music-studio interface. `id:ouestlabs-audio-ui`
- **audiocraft** (library): generating music or sound from text with open models. `id:facebookresearch-audiocraft`
- **JUCE** (framework): you want the main C++ framework for audio apps and plugins. `id:juce-framework-juce`
- **lenis** (library): a site needs buttery smooth scrolling; pairs well with GSAP ScrollTrigger; respect reduced-motion preferences. `id:darkroomengineering-lenis`
- **librosa** (library): animation must sync to a song's beats. `id:librosa-librosa`
- **liquid-glass-react** (component-library): you want Apple-style Liquid Glass panels in React. `id:rdev-liquid-glass-react`
- **lygia** (library): you want a granular multi-language shader function library (noise, SDF, shapes, patterns, colour) to build sacred-geometry and procedural patterns. `id:patriciogonzalezvivo-lygia`
- **Magic UI** (component-library): you need ready animated React components for a landing page. `id:magicuidesign-magicui`
- **music21** (library): you want computer-aided musical analysis and composition in Python: keys, chords, harmony, scores. `id:cuthbertlab-music21`
- **pedalboard** (library): applying studio effects and VST plugins in Python. `id:spotify-pedalboard`
- **pitchfinder** (library): you want pitch detection algorithms in JavaScript for a live note listener or tuner. `id:peterkhayes-pitchfinder`
- **postprocessing** (library): adding film looks and effects to a three.js render. `id:pmndrs-postprocessing`
- **React Three Fiber** (library): you want three.js scenes inside a React app, structured as components. `id:pmndrs-react-three-fiber`
- **shaders** (library): you want ready-made GPU shader backgrounds (mesh gradients, swirls, warps, grain, dithering, voronoi) as drop-in React or vanilla components for hero  `id:paper-design-shaders`
- **three.js** (library): you need to put interactive 3D graphics on a web page. `id:mrdoob-three-js`
- **tonal** (library): you need a JavaScript music theory engine for notes, intervals, scales, chords, keys and chord-scale relationships in the browser or Node, ideal for r `id:tonaljs-tonal`
- **tsParticles** (library): a web page needs confetti, fireworks, snow or ambient particle effects with a framework wrapper. `id:tsparticles-tsparticles`
- **ui** (library): you want ready musical UI widgets (dials, sliders, sequencers, piano) for Web Audio apps. `id:nexus-js-ui`
- **wavesurfer.js** (library): you want an interactive audio waveform with regions, spectrogram and recording plugins. `id:katspaugh-wavesurfer-js`
- **@webgamedevkit/audio-engine** (library): Use as a reference for organising game sound events. `id:webgamedevkit-audio-engine`
- **abcjs** (library): you want to render and play ABC notation in a web app. `id:paulrosen-abcjs`
- **amplitudejs** (library): you want a design-it-yourself HTML5 audio player library. `id:serversideup-amplitudejs`
- **aubio** (library): you need onsets, beats and pitch from one mature native library; GPL licence. `id:aubio`
- **audioFlux** (library): you want fast audio and music analysis and feature extraction. `id:libaudioflux-audioflux`
- **AudioKit** (library): your app is Swift and you want audio synthesis, processing and analysis. `id:audiokit-audiokit`
- **audioMotion-analyzer** (library): you need an accurate, good-looking spectrum display; AGPL licence. `id:audiomotion-analyzer`
- **axe-core** (library): automating accessibility checks. `id:dequelabs-axe-core`
- **band.js** (library): you want a music composer interface for the Web Audio API. `id:meenie-band-js`
- **basic-pitch** (library): converting audio into MIDI notes. `id:spotify-basic-pitch`
- **BTrack** (library): you need real-time beat tracking in C++. `id:adamstark-btrack`
- **Butterchurn** (library): you want rich ready-made audio-reactive visuals in a web app with little work. `id:butterchurn`
- **csound** (framework): you want a classic sound and music computing system. `id:csound-csound`
- **DawDreamer** (library): you want to script a DAW with VST instruments and effects from Python. `id:dbraun-dawdreamer`
- **Elementary Audio** (library): you need custom synthesis or effects in JavaScript with sample-accurate control. `id:elementary-audio`
- **essentia** (library): extracting music features such as tempo, key and mood. `id:mtg-essentia`
- **essentia.js** (library): a web app needs deep music analysis beyond pitch; AGPL licence, so check before using it in a closed product. `id:essentia-js`
- **faust** (framework): you want a functional language that compiles DSP to plugins, web audio and more. `id:grame-cncm-faust`
- **freqi** (library): you want quick frequency tables for an oscillator in a chosen tuning; GPL licence. `id:freqi`
- **glicol** (library): you want a graph-oriented live-coding music language and DSP library that runs in the browser. `id:chaosprint-glicol`
- **iPlug2** (framework): you want a C++ audio plugin framework that also targets web and mobile. `id:iplug2-iplug2`
- **isobar** (library): you want to create and manipulate musical patterns for algorithmic composition. `id:ideoforms-isobar`
- **JSAmbisonics** (library): you want ambisonic processing in JavaScript. `id:polarch-jsambisonics`
- **JZZ** (library): you want a MIDI library that works with Web MIDI and Node, including virtual ports. `id:jazz-soft-jzz`
- **libpd** (library): you want to embed Pure Data synthesis inside an app. `id:libpd-libpd`
- **liquid-dom** (library): you want Liquid Glass effects applied to ordinary DOM elements. `id:andrewprifer-liquid-dom`
- **liquid-glass-js** (library): you want a vanilla JS Liquid Glass effect library. `id:dashersw-liquid-glass-js`
- **liquidGL** (library): you want GPU-powered Liquid Glass for the web. `id:naughtyduk-liquidgl`
- **liquidglass** (library): you want a library that adds realistic glass refraction to web elements. `id:ybouane-liquidglass`
- **madmom** (library): you want Python audio and music signal processing for beats, onsets and chords. `id:cpjku-madmom`
- **matchering** (library): you want to master a track by matching it to a reference. `id:sergree-matchering`
- **Meyda** (library): visuals or feedback should follow the character of a sound, not only its pitch or volume. `id:meyda`
- **MidiPlayerJS** (library): you want to parse and play MIDI files in the browser. `id:grimmdude-midiplayerjs`
- **MidiWriterJS** (library): you want to write MIDI files programmatically from JavaScript. `id:grimmdude-midiwriterjs`
- **miniaudio** (library): you want a single-file C library to capture and play audio from microphones and USB interfaces. `id:mackron-miniaudio`
- **mirdata** (library): you want to load standard music information retrieval datasets. `id:mir-dataset-loaders-mirdata`
- **MTS-ESP** (library): building a plugin or desktop instrument that must follow a master tuning in a DAW. `id:mts-esp`
- **music-fns** (library): you want small JavaScript helpers for music maths such as note names and frequencies. `id:madewithlove-music-fns`
- **musicpy** (library): you want to write music as code in Python with chords, scales and MIDI. `id:rainbow-dreamer-musicpy`
- **NAudio** (library): your app is .NET and you want audio and MIDI input, output and recording. `id:naudio-naudio`
- **nnAudio** (library): computing spectrograms on the GPU inside PyTorch. `id:kinwaicheuk-nnaudio`
- **notation** (library): you want a modern colourful visual music notation style as design inspiration. `id:notation-fun-notation`
- **omnitone** (library): you want ambisonic and binaural spatial audio rendering on the web. `id:googlechrome-omnitone`
- **opensheetmusicdisplay** (library): you want to display MusicXML sheet music in the browser. `id:opensheetmusicdisplay-opensheetmusicdisplay`
- **opus-recorder** (library): recordings must be small, good-quality Opus files made in the browser. `id:opus-recorder`
- **peaks.js** (library): you want a waveform UI component for zooming, scrolling and marking segments. `id:bbc-peaks-js`
- **pitchy** (library): you need a light, accurate live pitch detector for a tuner or note listener in a web app. `id:pitchy`
- **PixiJS Sound** (library): a PixiJS or browser app needs WebAudio playback with filters. `id:pixijs-sound`
- **pizzicato** (library): you want a simple library to create and process sounds with the Web Audio API. `id:alemangui-pizzicato`
- **pure-data** (framework): you want a visual real-time computer music system. `id:pure-data-pure-data`
- **pytheory** (library): you want music theory in Python with a friendly API. `id:kennethreitz-pytheory`
- **react bits** (library): you want copy-in animated, interactive React and Next.js components for a standout landing page. `id:davidhdev-react-bits`
- **reactronica** (library): you want React components for making music in the browser on top of Tone.js. `id:unkleho-reactronica`
- **RecordRTC** (library): you need dependable in-browser audio recording with broad browser support. `id:recordrtc`
- **rust-music-theory** (library): you want a Rust music theory crate. `id:ozankasikci-rust-music-theory`
- **scribbletune** (library): you want to generate MIDI clips and patterns from scales and chords in JavaScript. `id:scribbletune-scribbletune`
- **ShaderKit** (library): your app is SwiftUI and you want composable Metal shaders and holographic UI effects. `id:jamesrochabrun-shaderkit`
- **SoundJS** (library): a web app needs a cross-browser JavaScript API to load and play sound. `id:soundjs`
- **standardized-audio-context** (library): a web audio app misbehaves in Safari or Firefox and you want one consistent API. `id:standardized-audio-context`
- **Sticker** (library): your app is SwiftUI and you want holographic sticker effects. `id:bpisano-sticker`
- **supercollider** (framework): you need a powerful audio synthesis programming environment. `id:supercollider-supercollider`
- **syngen** (library): Use to study synthesised, positioned game sound. `id:nicross-syngen`
- **TarsosDSP** (library): you need real-time audio analysis in Java. `id:jorensix-tarsosdsp`
- **Tone.js** (library): building interactive music and sound in the browser. `id:tonejs-tone-js`
- **tracktion_engine** (library): you want an engine for building a DAW with recording and editing. `id:tracktion-tracktion-engine`
- **tuna** (library): you want ready audio effects such as reverb, delay and chorus for the Web Audio API. `id:theodeus-tuna`
- **tune.js** (library): a web synth should switch between many ready-made tunings without you entering the ratios by hand. `id:tune-js`
- **ui** (component-library): you are building a React music or podcast interface and want shadcn-style audio players and controls you own and can restyle. `id:audiocn-ui`
- **verovio** (library): you want high-quality music notation engraving from MEI or MusicXML. `id:rism-digital-verovio`
- **vexflow** (library): you want to render music notation and guitar tablature on a page. `id:0xfe-vexflow`
- **videojs-record** (library): you want a browser recording plugin for audio and video. `id:collab-project-videojs-record`
- **vue-audio-visual** (library): your app is Vue and you want audio visualisation components. `id:staskobzar-vue-audio-visual`
- **wad** (library): you want a small Web Audio library for synthesis, effects and sample playback. `id:rserota-wad`
- **waveform-playlist** (library): you want a multitrack Web Audio editor and player with canvas waveforms. `id:naomiaro-waveform-playlist`
- **web-audio-api** (library): you want the Web Audio API in Node for tests and offline rendering. `id:audiojs-web-audio-api`
- **webmidi** (library): you want an easy API to talk to MIDI devices from the browser. `id:djipco-webmidi`
- **WebPd** (library): you want to run Pure Data patches in the browser. `id:sebpiq-webpd`

### Apps, platforms, APIs and websites (54) - full detail: [sound-wave-music-studio-app/apps-platforms-apis-and-websites.md](sound-wave-music-studio-app/apps-platforms-apis-and-websites.md)

- **fifths** (app): you want an interactive circle of fifths with major and minor rings, chord scales and a playable instrument, as the model for the chord-polygon ring i `id:chromatone-fifths`
- **hydra** (utility): you want browser live-coding video-synth visuals (feedback, kaleidoscope, oscillators) for generative backgrounds and motion studies. `id:hydra-synth-hydra`
- **openDAW** (app): you want a next-generation web digital audio workstation to study or build on. `id:andremichelle-opendaw`
- **tonnetz-viz** (app): you want the open-source Tonnetz visualiser that shows live MIDI as chord shapes; the model for a torus and hex-lattice harmony view of what you play. `id:cifkao-tonnetz-viz`
- **allkaraoke** (app): you want an example of in-browser pitch detection driving a game UI. `id:asvarox-allkaraoke`
- **ardour** (app): you need a full open-source digital audio workstation. `id:ardour-ardour`
- **audacity** (app): editing and cleaning audio recordings. `id:audacity-audacity`
- **AudioMass** (app): you want a full-featured web audio and waveform editor as a model for editing features. `id:pkalogiros-audiomass`
- **audiowaveform** (utility): you want to pre-compute waveform data from audio files for fast long-track display. `id:bbc-audiowaveform`
- **cables** (platform): you want to prototype audio-reactive visuals by patching nodes before writing code. `id:cables-gl`
- **Carla** (app): you want a plugin host to run VST and LV2 effects. `id:falktx-carla`
- **cava** (utility): you want a cross-platform audio visualiser as an inspiration for spectrum displays. `id:karlstav-cava`
- **chord-seq-ai-app** (app): you want an AI chord progression suggester as a reference for a recommendation engine. `id:petrivan-chord-seq-ai-app`
- **ChordMiniApp** (app): you want an example of chord recognition, beat tracking and guitar diagrams from audio in a web app. `id:ptnghia-j-chordminiapp`
- **ChordNova** (app): you want chord progression analysis and generation ideas and code. `id:chen-and-sim-chordnova`
- **Circle of Fifths by Chromatone** (website): you want a design reference for a playable circle-of-fifths interface. `id:circle-of-fifths-by-chromatone`
- **css.glass** (utility): you want a quick glassmorphism CSS generator. `id:miketromba-css-glass`
- **daw** (app): you want a browser DAW for ideas on a web music studio interface. `id:gridsound-daw`
- **dexed** (app): you want an open-source DX7-style FM synth plugin. `id:asb2m10-dexed`
- **easyeffects** (app): you want mic and output effects (EQ, compressor, noise reduction) on Linux. `id:wwmm-easyeffects`
- **efflux-tracker** (app): you want a browser tracker-style music making app. `id:igorski-efflux-tracker`
- **friture** (app): you want real-time spectrum and spectrogram views for analysing a mic input. `id:tlecomte-friture`
- **gtr-cof** (app): you want a design reference for showing keys, circle of fifths and fretboard relationships together for guitar practice. `id:mikehadlow-gtr-cof`
- **guitar** (app): you want an online guitar toy and tablature recorder and player as a small reference. `id:1j01-guitar`
- **guitar** (app): you want an interactive fretboard viewer for scales as a reference for fretboard rendering. `id:radzionc-guitar`
- **helio-sequencer** (app): you want a libre music sequencer for desktop and mobile. `id:helio-fm-helio-sequencer`
- **hydrogen** (app): you want an advanced open-source drum machine. `id:hydrogen-music-hydrogen`
- **io-808** (app): you want a web-based TR-808 drum machine as an interface and sequencing reference. `id:vincentriemer-io-808`
- **Leimma** (website): you want to hear and compare tuning systems in the browser as a design reference. `id:leimma`
- **lmms** (app): making beats with a free cross-platform DAW. `id:lmms-lmms`
- **mixxx** (app): you want free DJ software with MIDI controller support. `id:mixxxdj-mixxx`
- **MuseScore** (app): writing and exporting sheet music. `id:musescore-musescore`
- **NeuralNote** (app): you want an audio-to-MIDI plugin built on Basic Pitch, to record a guitar and get notes. `id:damrsn-neuralnote`
- **nightingale** (app): you want an example of karaoke with live pitch scoring. `id:rzru-nightingale`
- **noisecraft** (app): you want a visual node-based synth and music platform in the browser. `id:maximecb-noisecraft`
- **oh-sheet** (app): you want an example of turning audio into playable sheet music. `id:oh-sheet-team-oh-sheet`
- **pamplejuce** (utility): you want a JUCE plugin project template with CI. `id:sudara-pamplejuce`
- **pipewire** (utility): you want to understand and route low-latency audio devices on Linux. `id:pipewire-pipewire`
- **plugdata** (app): you want Pure Data as a plugin with a modern GUI. `id:plugdata-team-plugdata`
- **remiqora** (app): you want a local AI music studio built on ACE-Step. `id:inikolax-remiqora`
- **Scale Workshop** (app): you need to build or study a just-intonation or microtonal scale and export it (Scala .scl/.kbm) for an instrument or app. `id:scale-workshop`
- **signal** (app): you want an online MIDI editor and piano roll as a reference or base for a note-editing view. `id:ryohey-signal`
- **sonic-pi** (app): making music by writing code. `id:sonic-pi-net-sonic-pi`
- **sonobus** (app): you want real-time network audio streaming to jam or record remotely. `id:sonosaurus-sonobus`
- **Spectro** (app): you want a fast scrolling spectrogram as a reference or starting point. `id:spectro`
- **stemdeck** (app): you want a modern stem extraction platform for practice. `id:stemdeckapp-stemdeck`
- **stemroller** (app): you want a simple app to isolate vocals, drums, bass and other stems. `id:stemrollerapp-stemroller`
- **Synesthesia** (app): you want a finished tool for performing audio-reactive visuals live. `id:synesthesia-live`
- **TonnetzViz** (website): you want to try a real-time Tonnetz that responds to a MIDI keyboard before building your own. `id:tonnetzviz`
- **TouchDesigner** (app): building live or installation visuals from audio at a professional level on a desktop. `id:touchdesigner`
- **tuxguitar** (app): you want an open-source guitar tablature editor. `id:helge17-tuxguitar`
- **ultimatevocalremovergui** (app): you want a GUI to remove or isolate vocals and instruments. `id:anjok07-ultimatevocalremovergui`
- **web-synth** (app): you want a browser DAW and modular synth with many modules as a design and engine reference. `id:ameobea-web-synth`
- **zrythm** (app): you want a highly automated open-source DAW as a UI reference. `id:zrythm-zrythm`

### Models, research and datasets (17) - full detail: [sound-wave-music-studio-app/models-research-and-datasets.md](sound-wave-music-studio-app/models-research-and-datasets.md)

- **spleeter** (model): you want to split a recording into vocals, drums, bass and other stems. `id:deezer-spleeter`
- **ACE-Step** (model): you want an open music generation foundation model; check the licence before commercial use. `id:ace-music-ace-step`
- **ACE-Step 1.5** (model): you need to generate music tracks locally from text prompts. `id:ace-step-ace-step-1-5`
- **ACE-Step-1.5** (model): you want a strong local music generation model. `id:ace-music-ace-step-1-5`
- **beat_this** (model): you want an accurate beat and downbeat tracker. `id:cpjku-beat-this`
- **clamp3** (model): you want music embeddings for similarity and retrieval across formats. `id:sanderwood-clamp3`
- **CREPE** (model): you analyse recordings offline in Python and accuracy matters more than speed. `id:crepe`
- **dettato** (model): you want multi-instrument audio-to-MIDI transcription. `id:kobimusic-dettato`
- **DiffSinger** (model): you want singing voice synthesis research code. `id:moonintheriver-diffsinger`
- **Embeat** (model): you want an item-to-item music recommendation system approach. `id:gdstudio-org-embeat`
- **free-midi-chords** (dataset): you want free ready MIDI chords and progressions as a starter library. `id:ldrolez-free-midi-chords`
- **Magenta** (research): exploring ML-based music generation research. `id:magenta-magenta`
- **mt3** (model): you want multitrack music transcription research code. `id:magenta-mt3`
- **neural-amp-modeler** (model): you want neural network guitar amp modelling for realistic guitar tone. `id:sdatkinson-neural-amp-modeler`
- **PESTO** (model): you want neural pitch tracking that is light enough for live use on a CPU. `id:pesto`
- **Scala and the scale archive** (dataset): you need the reference collection of historical and just-intonation scales, or the .scl file format definition. `id:scala-scale-archive`
- **YuE** (model): generating full songs with vocals from lyrics locally. `id:multimodal-art-projection-yue`

### Learning, examples and other (9) - full detail: [sound-wave-music-studio-app/learning-examples-and-other.md](sound-wave-music-studio-app/learning-examples-and-other.md)

- **GSAP** (repository): you need a mature, framework-agnostic JavaScript animation library, including ScrollTrigger scroll animation. `id:greensock-gsap`
- **motion** (repository): you want a modern animation library for React or plain JavaScript (formerly Framer Motion). `id:motiondivision-motion`
- **Music-Source-Separation-Training** (repository): you want to train or run state-of-the-art source separation models. `id:zfturbo-music-source-separation-training`
- **PitchDetect** (example): you want the simplest readable example of a browser tuner to learn from. `id:pitchdetect`
- **threejs-audio-reactive-visual** (example): you want a clean example of wiring audio analysis to three.js geometry and shaders. `id:threejs-audio-reactive-visual`
- **Wavefield** (example): you want a shader-based starting point for cymatics-style visuals driven by live sound. `id:wavefield`
- **Web Audio Spectrogram** (example): you want a small, permissively licensed spectrogram example to adapt. `id:borismus-spectrogram`
- **web-audio-api** (repository): you need the Web Audio API specification, including AudioWorklet details. `id:webaudio-web-audio-api`
- **woscope** (example): you want to draw harmonic ratios as Lissajous figures, where pure intervals make stable shapes. `id:woscope`

