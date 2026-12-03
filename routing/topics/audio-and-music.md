# Topic: Audio, music and sound effects

Music generation, sound effects, audio analysis, DAWs and audio libraries.

- Entries: 37 across 7 categories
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

### Agent skills and collections (1)

- **awesome-ai-voice** (collection, MIT) List of open-source TTS, voice cloning, and music generation models _Use when:_ surveying open-source voice and music generation models. <https://github.com/wildminder/awesome-ai-voice> `id:wildminder-awesome-ai-voice`

### MCP servers and agent tools (1)

- **earshot** (agent-tool, MIT) Sound effects for coding agents: ask in plain words and earshot renders the sound in code. CPU-only, no audio model, open source. _Use when:_ a coding agent should generate sound effects from plain-language requests, for video or UI sound. <https://github.com/Leonxlnx/earshot> `id:leonxlnx-earshot`

### Frameworks, libraries and SDKs (15)

- **audiocraft** (library, MIT) Audiocraft is a library for audio processing and generation with deep learning. It features the state-of-the-art EnCodec audio compressor / tokenizer, along with MusicGen, a simple and controllable music generation LM with textual and melodic conditioning. _Use when:_ generating music or sound from text with open models. <https://github.com/facebookresearch/audiocraft> `id:facebookresearch-audiocraft`
- **librosa** (library) Python library for audio and music analysis, including beat tracking for music-synced motion. _Use when:_ animation must sync to a song's beats. <https://github.com/librosa/librosa> `id:librosa-librosa`
- **pedalboard** (library, GPL-3.0) Spotify's Python library for audio: apply studio effects, load VST plugins and process files fast. _Use when:_ applying studio effects and VST plugins in Python. <https://github.com/spotify/pedalboard> `id:spotify-pedalboard`
- **audio.cpp** (library) An all-in-one, pure C++ inference engine for audio models, powered by ggml. Supports TTS, STT, VAD, voice conversion, music generation, and more, with highly optimized performance. No Python dependency. _Use when:_ running audio models in a single C++ engine. <https://github.com/0xShug0/audio.cpp> `id:0xshug0-audio-cpp`
- **basic-pitch** (library, Apache-2.0) A lightweight yet powerful audio-to-MIDI converter with pitch bend detection _Use when:_ converting audio into MIDI notes. <https://github.com/spotify/basic-pitch> `id:spotify-basic-pitch`
- **fundsp** (library, Apache-2.0) Rust library for audio synthesis and processing using a concise graph notation. _Use when:_ synthesizing or processing audio in Rust. <https://github.com/SamiPerttu/fundsp> `id:samiperttu-fundsp`
- **nnAudio** (library, MIT) Audio processing by using pytorch 1D convolution network _Use when:_ computing spectrograms on the GPU inside PyTorch. <https://github.com/KinWaiCheuk/nnAudio> `id:kinwaicheuk-nnaudio`
- **openFrameworks** (framework) openFrameworks is a community-developed cross platform toolkit for creative coding in C++. _Use when:_ you want a C++ creative-coding toolkit for installations and heavy real-time visuals outside the browser. <https://github.com/openframeworks/openFrameworks> `id:openframeworks-openframeworks`
- **p5.js Sound** (library) Audio playback, synthesis and analysis for p5.js. _Use when:_ a p5.js sketch needs audio playback, synthesis or analysis. <https://github.com/processing/p5.js-sound> `id:p5-js-sound`
- **PixiJS Sound** (library) WebAudio playback library with filters for browser apps. _Use when:_ a PixiJS or browser app needs WebAudio playback with filters. <https://github.com/pixijs/sound> `id:pixijs-sound`
- **SoundJS** (library) Cross-browser JavaScript API for loading and playing sound. _Use when:_ a web app needs a cross-browser JavaScript API to load and play sound. <https://github.com/CreateJS/SoundJS> `id:soundjs`
- **SoundManager 2** (library) Cross-browser JavaScript sound playback and control. _Use when:_ a legacy web page needs a simple sound-playback API that works across older browsers. <https://github.com/scottschiller/SoundManager2> `id:soundmanager-2`
- **supercollider** (framework, GPL-3.0) An audio server, programming language, and IDE for sound synthesis and algorithmic composition. _Use when:_ you need a powerful audio synthesis programming environment. <https://github.com/supercollider/supercollider> `id:supercollider-supercollider`
- **TarsosDSP** (library, GPL-3.0) Java framework for real-time audio analysis such as pitch detection, onset detection and effects. _Use when:_ you need real-time audio analysis in Java. <https://github.com/JorenSix/TarsosDSP> `id:jorensix-tarsosdsp`
- **Tone.js** (library, MIT) A Web Audio framework for making interactive music in the browser. _Use when:_ building interactive music and sound in the browser. <https://github.com/Tonejs/Tone.js> `id:tonejs-tone-js`

### Apps, platforms, APIs and websites (14)

- **Openverse** (platform, MIT) Search engine for openly-licensed media, including images and audio such as sound effects. Check each item's licence. _Use when:_ sourcing free sound effects and images with clear licences. <https://github.com/WordPress/openverse> `id:wordpress-openverse`
- **ace-step-ui** (app) The Ultimate Open Source Suno Alternative - Professional UI for ACE-Step 1.5 AI Music Generation. Free, local, unlimited. Stop paying for Suno! _Use when:_ you want a friendly UI for local ACE-Step music generation. <https://github.com/fspecii/ace-step-ui> `id:fspecii-ace-step-ui`
- **ardour** (app) Full-featured open-source digital audio workstation for recording, editing and mixing. _Use when:_ you need a full open-source digital audio workstation. <https://github.com/Ardour/ardour> `id:ardour-ardour`
- **Clipster** (platform) Clipping platform where brands and music labels pay per verified view on TikTok, Reels and Shorts, with managed campaigns and review of posts. Withdrawal fee and minimum apply. _Use when:_ you want music-label style campaigns with moderated view checks. <https://clipster.com/> `id:clipster`
- **Kling 4.0 prompt guide** (website) Kling's official prompt guide: core sentence, camera, timing, audio and constraints, with asset tagging. _Use when:_ writing structured, timed prompts for Kling. <https://kling.ai/document-api/api/usage-guide/kling-4-0-prompt-guide.md> `id:kling-4-0-prompt-guide`
- **lmms** (app, GPL-2.0) Free cross-platform music production software for making beats, melodies and arrangements. _Use when:_ making beats with a free cross-platform DAW. <https://github.com/LMMS/lmms> `id:lmms-lmms`
- **MuseScore** (app) MuseScore is an open source and free music notation software. For support, contribution, bug reports, visit MuseScore.org. Fork and make pull requests! _Use when:_ writing and exporting sheet music. <https://github.com/musescore/MuseScore> `id:musescore-musescore`
- **Realtime Voice Conversion** (utility) Sidecar that streams audio from the microphone through a voice-conversion model to the speaker. _Use when:_ you want live voice conversion from mic to speaker. <https://github.com/storytold/realtime-voice-conversion> `id:storytold-realtime-voice-conversion`
- **rhubarb-lip-sync** (utility) Rhubarb Lip Sync is a command-line tool that automatically creates 2D mouth animation from voice recordings. You can use it for characters in computer games, in animated cartoons, or in any other project that requires animating mouths based on existing recordings. _Use when:_ a 2D character's mouth should follow recorded speech. <https://github.com/DanielSWolf/rhubarb-lip-sync> `id:danielswolf-rhubarb-lip-sync`
- **sonic-pi** (app) Live-coding music environment: write Ruby-like code to make music, popular for teaching. _Use when:_ making music by writing code. <https://github.com/sonic-pi-net/sonic-pi> `id:sonic-pi-net-sonic-pi`
- **SoundCraft** (app) Open-source Rust digital audio workstation. _Use when:_ you want an open-source digital audio workstation written in Rust. <https://github.com/storytold/soundcraft> `id:soundcraft`
- **SoundThread** (app) Node-based GUI for the Composers Desktop Project. _Use when:_ you want a node-based graphical interface for the Composers Desktop Project sound tools. <https://github.com/j-p-higgins/SoundThread> `id:soundthread`
- **Suno** (platform) AI music generator for songs with vocals from text prompts. Check licensing before commercial use. _Use when:_ you need generated songs. <https://suno.com/> `id:suno`
- **Udio** (platform) AI music generator for full songs from prompts. Check licensing before commercial use. _Use when:_ you need generated music tracks. <https://www.udio.com/> `id:udio`

### Models, research and datasets (5)

- **ACE-Step 1.5** (model) Open music-generation foundation model for fast, controllable song and instrumental creation on consumer hardware. _Use when:_ you need to generate music tracks locally from text prompts. <https://github.com/ace-step/ACE-Step-1.5> `id:ace-step-ace-step-1-5`
- **ACE-Step-1.5** (model, MIT) The most powerful local music generation model that outperforms almost all commercial alternatives, supporting Mac, AMD, Intel, and CUDA devices. _Use when:_ you want a strong local music generation model. <https://github.com/ACE-Music/ACE-Step-1.5> `id:ace-music-ace-step-1-5`
- **bark** (model, MIT) Transformer text-to-audio model that generates speech, music-like audio, laughter and sound effects from text prompts. _Use when:_ generating speech, music-like audio and effects with a transformer model. <https://github.com/suno-ai/bark> `id:suno-ai-bark`
- **Magenta** (research, Apache-2.0) Google research project on machine learning for creating music and art. _Use when:_ exploring ML-based music generation research. <https://github.com/magenta/magenta> `id:magenta-magenta`
- **YuE** (model, Apache-2.0) YuE2: frontier music generation with symbolic planning, zero-shot covers, and agentic music editing. _Use when:_ generating full songs with vocals from lyrics locally. <https://github.com/multimodal-art-projection/YuE> `id:multimodal-art-projection-yue`

### Learning, examples and other (1)

- **Patatap** (repository, unknown) A collection of two dimensional animations that are triggered by sound. _Use when:_ Study the open-source code of a sound-triggered visual animation playground. <https://github.com/jonobr1/Patatap> `id:github-jonobr1-patatap`

