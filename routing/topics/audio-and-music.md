# Topic: Audio, music and sound effects

Music generation, sound effects, audio analysis, DAWs and audio libraries.

- Entries: 104 across 13 categories
- Categories to also check: [`Audio & Music`](../categories/audio-and-music.md), [`Voice & Speech`](../categories/voice-and-speech.md)
- Router: [ROUTER.md](../ROUTER.md)

## Start here (editor's picks for this topic)

- **librosa** (library) Python library for audio and music analysis, including beat tracking for music-synced motion. _Use when:_ animation must sync to a song's beats. <https://github.com/librosa/librosa> `id:librosa-librosa`
- **audiocraft** (library, MIT) Audiocraft is a library for audio processing and generation with deep learning. It features the state-of-the-art EnCodec audio compressor / tokenizer, along with MusicGen, a simple and controllable music generation LM with textual and melodic conditioning. _Use when:_ generating music or sound from text with open models. <https://github.com/facebookresearch/audiocraft> `id:facebookresearch-audiocraft`
- **earshot** (agent-tool, MIT) Sound effects for coding agents: ask in plain words and earshot renders the sound in code. CPU-only, no audio model, open source. _Use when:_ a coding agent should generate sound effects from plain-language requests, for video or UI sound. <https://github.com/Leonxlnx/earshot> `id:leonxlnx-earshot`
- **pedalboard** (library, GPL-3.0) Spotify's Python library for audio: apply studio effects, load VST plugins and process files fast. _Use when:_ applying studio effects and VST plugins in Python. <https://github.com/spotify/pedalboard> `id:spotify-pedalboard`
- **Openverse** (platform, MIT) Search engine for openly-licensed media, including images and audio such as sound effects. Check each item's licence. _Use when:_ sourcing free sound effects and images with clear licences. <https://github.com/WordPress/openverse> `id:wordpress-openverse`

**Cautions:** Check licences before commercial use of generated music and sounds.

## How to use this file (do not skip)

1. Write down the task as 2-6 needs (for example: caption, animate, render, add sound).
2. Read EVERY group heading below and the full list under each group that could touch a need. Do not stop at the first match; popular tools are not always the best fit.
3. Shortlist 1-3 candidates per need. Prefer entries marked featured in the shortlist, then compare licence, kind, maintenance and fit.
4. Answer with a TOOL PLAN table: need | chosen tool (url) | why it fits | how to use it in this workflow | fallback.
5. Add a line `Considered and rejected:` naming relevant tools you did not pick and why. This proves you read the list.
6. If a need is not covered here, say so and check the related files linked at the top before searching elsewhere.
7. Links are not installed tools. Check licence, security and cost upstream and ask the user before installing, paying or running third-party code.

## Everything tagged for this topic

Large list (104 entries): every entry is listed below in brief. Open the group file for full descriptions of any candidate.

### Agent skills and collections (5) - full detail: [audio-and-music/agent-skills-and-collections.md](audio-and-music/agent-skills-and-collections.md)

- **Kenney Assets** (collection): Use for prototypes, jams and even shipped games needing legally clean placeholder or final art fast. `id:kenney-assets`
- **awesome-ai-voice** (collection): surveying open-source voice and music generation models. `id:wildminder-awesome-ai-voice`
- **Generative Media Skills** (agent-skill): Use for media generation when a paid muapi account is acceptable. `id:samuraigpt-generative-media-skills`
- **juice** (agent-skill): you need concrete numbers for hitstop, shake and flash in a canvas or DOM game. `id:ch3aly-jpg-juice`
- **musicinformationretrieval.com** (collection): you want instructional notebooks for music information retrieval with librosa. `id:musicinformationretrieval-musicinformationretrieval-com`

### MCP servers and agent tools (2) - full detail: [audio-and-music/mcp-servers-and-agent-tools.md](audio-and-music/mcp-servers-and-agent-tools.md)

- **ableton-mcp** (agent-tool): you want an LLM to control Ableton Live: create tracks, clips and arrangements. `id:ahujasid-ableton-mcp`
- **earshot** (agent-tool): a coding agent should generate sound effects from plain-language requests, for video or UI sound. `id:leonxlnx-earshot`

### Frameworks, libraries and SDKs (53) - full detail: [audio-and-music/frameworks-libraries-and-sdks.md](audio-and-music/frameworks-libraries-and-sdks.md)

- **audio-ui** (component-library): you want React audio controls: knobs, faders, meters, waveforms and timelines for a music-studio interface. `id:ouestlabs-audio-ui`
- **audiocraft** (library): generating music or sound from text with open models. `id:facebookresearch-audiocraft`
- **librosa** (library): animation must sync to a song's beats. `id:librosa-librosa`
- **pedalboard** (library): applying studio effects and VST plugins in Python. `id:spotify-pedalboard`
- **@webgamedevkit/audio-engine** (library): Use as a reference for organising game sound events. `id:webgamedevkit-audio-engine`
- **AllWeatherJS** (library): you want one weather system with sky and sound; find the repo first. `id:allweatherjs`
- **audio.cpp** (library): running audio models in a single C++ engine. `id:0xshug0-audio-cpp`
- **audioFlux** (library): you want fast audio and music analysis and feature extraction. `id:libaudioflux-audioflux`
- **band.js** (library): you want a music composer interface for the Web Audio API. `id:meenie-band-js`
- **basic-pitch** (library): converting audio into MIDI notes. `id:spotify-basic-pitch`
- **BTrack** (library): you need real-time beat tracking in C++. `id:adamstark-btrack`
- **DawDreamer** (library): you want to script a DAW with VST instruments and effects from Python. `id:dbraun-dawdreamer`
- **Elementary Audio** (library): you need custom synthesis or effects in JavaScript with sample-accurate control. `id:elementary-audio`
- **fundsp** (library): synthesizing or processing audio in Rust. `id:samiperttu-fundsp`
- **glicol** (library): you want a graph-oriented live-coding music language and DSP library that runs in the browser. `id:chaosprint-glicol`
- **HeadTTS** (library): characters need to speak with matching mouths. `id:met4citizen-headtts`
- **howler.js** (library): Use for hoofbeats, wind, footsteps and music. `id:goldfire-howler-js`
- **isobar** (library): you want to create and manipulate musical patterns for algorithmic composition. `id:ideoforms-isobar`
- **JZZ** (library): you want a MIDI library that works with Web MIDI and Node, including virtual ports. `id:jazz-soft-jzz`
- **lamejs** (library): audio must be encoded to MP3 in the browser without ffmpeg. `id:zhuker-lamejs`
- **libpd** (library): you want to embed Pure Data synthesis inside an app. `id:libpd-libpd`
- **lissajous** (library): you want programmatic audio performance and Lissajous patterns in the browser. `id:kylestetz-lissajous`
- **madmom** (library): you want Python audio and music signal processing for beats, onsets and chords. `id:cpjku-madmom`
- **matchering** (library): you want to master a track by matching it to a reference. `id:sergree-matchering`
- **MidiPlayerJS** (library): you want to parse and play MIDI files in the browser. `id:grimmdude-midiplayerjs`
- **MidiWriterJS** (library): you want to write MIDI files programmatically from JavaScript. `id:grimmdude-midiwriterjs`
- **MTS-ESP** (library): building a plugin or desktop instrument that must follow a master tuning in a DAW. `id:mts-esp`
- **music-fns** (library): you want small JavaScript helpers for music maths such as note names and frequencies. `id:madewithlove-music-fns`
- **musicpy** (library): you want to write music as code in Python with chords, scales and MIDI. `id:rainbow-dreamer-musicpy`
- **NAudio** (library): your app is .NET and you want audio and MIDI input, output and recording. `id:naudio-naudio`
- **nnAudio** (library): computing spectrograms on the GPU inside PyTorch. `id:kinwaicheuk-nnaudio`
- **OpenAL Soft** (library): Use for positional/spatial audio in custom engines or games without built-in 3D sound. `id:openal-soft`
- **openFrameworks** (framework): you want a C++ creative-coding toolkit for installations and heavy real-time visuals outside the browser. `id:openframeworks-openframeworks`
- **p5.js Sound** (library): a p5.js sketch needs audio playback, synthesis or analysis. `id:p5-js-sound`
- **peaks.js** (library): you want a waveform UI component for zooming, scrolling and marking segments. `id:bbc-peaks-js`
- **PixiJS Sound** (library): a PixiJS or browser app needs WebAudio playback with filters. `id:pixijs-sound`
- **pure-data** (framework): you want a visual real-time computer music system. `id:pure-data-pure-data`
- **reactronica** (library): you want React components for making music in the browser on top of Tone.js. `id:unkleho-reactronica`
- **scribbletune** (library): you want to generate MIDI clips and patterns from scales and chords in JavaScript. `id:scribbletune-scribbletune`
- **SoundJS** (library): a web app needs a cross-browser JavaScript API to load and play sound. `id:soundjs`
- **SoundManager 2** (library): a legacy web page needs a simple sound-playback API that works across older browsers. `id:soundmanager-2`
- **strauss** (library): you want sonification tools that map data onto sound synthesis. `id:james-trayford-strauss`
- **supercollider** (framework): you need a powerful audio synthesis programming environment. `id:supercollider-supercollider`
- **syngen** (library): Use to study synthesised, positioned game sound. `id:nicross-syngen`
- **TarsosDSP** (library): you need real-time audio analysis in Java. `id:jorensix-tarsosdsp`
- **Tone.js** (library): building interactive music and sound in the browser. `id:tonejs-tone-js`
- **ui** (component-library): you are building a React music or podcast interface and want shadcn-style audio players and controls you own and can restyle. `id:audiocn-ui`
- **videojs-record** (library): you want a browser recording plugin for audio and video. `id:collab-project-videojs-record`
- **vue-audio-visual** (library): your app is Vue and you want audio visualisation components. `id:staskobzar-vue-audio-visual`
- **wad** (library): you want a small Web Audio library for synthesis, effects and sample playback. `id:rserota-wad`
- **Wawa Lipsync** (library): Use to make a 3D or 2D character's mouth follow recorded or live speech in a web app. `id:wass08-wawa-lipsync`
- **web-audio-api** (library): you want the Web Audio API in Node for tests and offline rendering. `id:audiojs-web-audio-api`
- **WebPd** (library): you want to run Pure Data patches in the browser. `id:sebpiq-webpd`

### Apps, platforms, APIs and websites (32) - full detail: [audio-and-music/apps-platforms-apis-and-websites.md](audio-and-music/apps-platforms-apis-and-websites.md)

- **openDAW** (app): you want a next-generation web digital audio workstation to study or build on. `id:andremichelle-opendaw`
- **Openverse** (platform): sourcing free sound effects and images with clear licences. `id:wordpress-openverse`
- **tonnetz-viz** (app): you want the open-source Tonnetz visualiser that shows live MIDI as chord shapes; the model for a torus and hex-lattice harmony view of what you play. `id:cifkao-tonnetz-viz`
- **ace-step-ui** (app): you want a friendly UI for local ACE-Step music generation. `id:fspecii-ace-step-ui`
- **ardour** (app): you need a full open-source digital audio workstation. `id:ardour-ardour`
- **binary-synth** (app): you want audio synthesised from the bytes of any file as an experimental reference. `id:maxalyokhin-binary-synth`
- **Carla** (app): you want a plugin host to run VST and LV2 effects. `id:falktx-carla`
- **Chrome Music Lab** (website): you want proven, simple interaction patterns for teaching sound and harmony visually. `id:chrome-music-lab`
- **Clipster** (platform): you want music-label style campaigns with moderated view checks. `id:clipster`
- **daw** (app): you want a browser DAW for ideas on a web music studio interface. `id:gridsound-daw`
- **Epidemic Sound** (platform): a project needs licensed sound and a subscription is acceptable. `id:epidemic-sound`
- **FMOD** (platform): audio ambition exceeds engine basics — adaptive scores, bus mixing, audio-engineer workflows. `id:fmod`
- **helio-sequencer** (app): you want a libre music sequencer for desktop and mobile. `id:helio-fm-helio-sequencer`
- **Kling 4.0 prompt guide** (website): writing structured, timed prompts for Kling. `id:kling-4-0-prompt-guide`
- **Leimma** (website): you want to hear and compare tuning systems in the browser as a design reference. `id:leimma`
- **lmms** (app): making beats with a free cross-platform DAW. `id:lmms-lmms`
- **mixxx** (app): you want free DJ software with MIDI controller support. `id:mixxxdj-mixxx`
- **MuseScore** (app): writing and exporting sheet music. `id:musescore-musescore`
- **noisecraft** (app): you want a visual node-based synth and music platform in the browser. `id:maximecb-noisecraft`
- **Parrot AI** (app): Use only for clearly labelled personal novelty clips; using a real person's voice commercially or deceptively carries likeness-rights and deepfake ris `id:parrot-ai`
- **pipewire** (utility): you want to understand and route low-latency audio devices on Linux. `id:pipewire-pipewire`
- **plugdata** (app): you want Pure Data as a plugin with a modern GUI. `id:plugdata-team-plugdata`
- **Realtime Voice Conversion** (utility): you want live voice conversion from mic to speaker. `id:storytold-realtime-voice-conversion`
- **rhubarb-lip-sync** (utility): a 2D character's mouth should follow recorded speech. `id:danielswolf-rhubarb-lip-sync`
- **sonic-pi** (app): making music by writing code. `id:sonic-pi-net-sonic-pi`
- **SoundCraft** (app): you want an open-source digital audio workstation written in Rust. `id:soundcraft`
- **SoundThread** (app): you want a node-based graphical interface for the Composers Desktop Project sound tools. `id:soundthread`
- **Suno** (platform): you need generated songs. `id:suno`
- **TonnetzViz** (website): you want to try a real-time Tonnetz that responds to a MIDI keyboard before building your own. `id:tonnetzviz`
- **Udio** (platform): you need generated music tracks. `id:udio`
- **web-synth** (app): you want a browser DAW and modular synth with many modules as a design and engine reference. `id:ameobea-web-synth`
- **zrythm** (app): you want a highly automated open-source DAW as a UI reference. `id:zrythm-zrythm`

### Models, research and datasets (11) - full detail: [audio-and-music/models-research-and-datasets.md](audio-and-music/models-research-and-datasets.md)

- **ACE Music v1 Flash** (model): Use to make background music on a machine with about 8 GB of graphics memory. `id:ace-music-v1-flash`
- **ACE-Step** (model): you want an open music generation foundation model; check the licence before commercial use. `id:ace-music-ace-step`
- **ACE-Step 1.5** (model): you need to generate music tracks locally from text prompts. `id:ace-step-ace-step-1-5`
- **ACE-Step-1.5** (model): you want a strong local music generation model. `id:ace-music-ace-step-1-5`
- **bark** (model): generating speech, music-like audio and effects with a transformer model. `id:suno-ai-bark`
- **DiffSinger** (model): you want singing voice synthesis research code. `id:moonintheriver-diffsinger`
- **free-midi-chords** (dataset): you want free ready MIDI chords and progressions as a starter library. `id:ldrolez-free-midi-chords`
- **Magenta** (research): exploring ML-based music generation research. `id:magenta-magenta`
- **MMAudio** (model): a silent generated or animated clip needs matching rain, footsteps or impacts. `id:hkchengrex-mmaudio`
- **mt3** (model): you want multitrack music transcription research code. `id:magenta-mt3`
- **YuE** (model): generating full songs with vocals from lyrics locally. `id:multimodal-art-projection-yue`

### Learning, examples and other (1) - full detail: [audio-and-music/learning-examples-and-other.md](audio-and-music/learning-examples-and-other.md)

- **Patatap** (repository): Study the open-source code of a sound-triggered visual animation playground. `id:github-jonobr1-patatap`

