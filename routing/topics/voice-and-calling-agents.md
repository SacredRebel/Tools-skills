# Topic: Voice, speech and AI calling agents

Speech-to-text, text-to-speech, voice cloning, real-time voice agent frameworks and AI phone agents.

- Entries: 61 across 8 categories
- Categories to also check: [`Voice & Speech`](../categories/voice-and-speech.md), [`Business Operations`](../categories/business-operations.md), [`Audio & Music`](../categories/audio-and-music.md)
- Router: [ROUTER.md](../ROUTER.md)

## Start here (editor's picks for this topic)

- **LiveKit Agents** (framework, Apache-2.0) Framework for building realtime voice, video and multimodal AI agents that join LiveKit rooms, with STT, LLM and TTS pipelines, turn detection and telephony/SIP support. _Use when:_ you want to build your own phone-capable voice agent with full control of the models. <https://github.com/livekit/agents> `id:livekit-agents`
- **Pipecat** (framework, BSD-2-Clause) Open-source Python framework for voice agents, multimodal apps and realtime AI, with pluggable STT, LLM and TTS services and telephony transports. _Use when:_ you want a flexible open-source pipeline for a calling agent, with your choice of speech and language models. <https://github.com/pipecat-ai/pipecat> `id:pipecat-ai-pipecat`
- **faster-whisper** (library, MIT) Local Whisper transcription on the CTranslate2 runtime — transcribes video, podcast or phone-recorded audio offline on CPU with word timestamps; no API key or cloud call. _Use when:_ Turn local audio/video into a timestamped transcript on your own machine; the fallback when a video has no captions and zero-download policy applies. <https://github.com/SYSTRAN/faster-whisper> `id:github-systran-faster-whisper`
- **whisper.cpp** (library, MIT) C/C++ port of OpenAI Whisper for fast local speech-to-text on CPU and many devices without Python. _Use when:_ you want fast local speech-to-text without Python. <https://github.com/ggml-org/whisper.cpp> `id:ggml-org-whisper-cpp`
- **ElevenLabs** (platform) Leading AI voice platform for text-to-speech, voice agents and dubbing with an API. Clone voices only with consent. _Use when:_ you need high-quality synthetic voices or voice agents. <https://elevenlabs.io/> `id:elevenlabs`

Step-by-step guide: [`workflows/ai-calling-agents.md`](../workflows/ai-calling-agents.md)

**Cautions:** Never cold-call, record or text without consent; check TCPA and local law; clone voices only with consent.

## How to use this file (do not skip)

1. Write down the task as 2-6 needs (for example: caption, animate, render, add sound).
2. Read EVERY group heading below and the full list under each group that could touch a need. Do not stop at the first match; popular tools are not always the best fit.
3. Shortlist 1-3 candidates per need. Prefer entries marked featured in the shortlist, then compare licence, kind, maintenance and fit.
4. Answer with a TOOL PLAN table: need | chosen tool (url) | why it fits | how to use it in this workflow | fallback.
5. Add a line `Considered and rejected:` naming relevant tools you did not pick and why. This proves you read the list.
6. If a need is not covered here, say so and check the related files linked at the top before searching elsewhere.
7. Links are not installed tools. Check licence, security and cost upstream and ask the user before installing, paying or running third-party code.

## Everything tagged for this topic

### Agent skills and collections (3)

- **Auto Captions Skill** (agent-skill, MIT) Free skill for Claude Code, Codex and Cursor that transcribes, proofreads, burns in creator-style captions, writes SRT and translates, with optional scheduling through WoopSocial. _Use when:_ an agent should caption a batch of videos locally. <https://github.com/social-media-skills/auto-captions-skill> `id:social-media-skills-auto-captions-skill`
- **awesome-ai-voice** (collection, MIT) List of open-source TTS, voice cloning, and music generation models _Use when:_ surveying open-source voice and music generation models. <https://github.com/wildminder/awesome-ai-voice> `id:wildminder-awesome-ai-voice`
- **clipper-skill** (agent-skill, MIT) Claude Code skill that turns podcasts, interviews and X broadcasts into post-ready short clips with local MLX Whisper. _Use when:_ Claude Code should clip podcasts or broadcasts into short posts. <https://github.com/RealAdii/clipper-skill> `id:realadii-clipper-skill`

### MCP servers and agent tools (4)

- **ElevenLabs MCP** (agent-tool) Official ElevenLabs MCP server for text to speech, voice cloning and conversational agents from MCP clients such as Claude. _Use when:_ Claude should manage ElevenLabs voices and conversational agents. <https://github.com/elevenlabs/elevenlabs-mcp> `id:elevenlabs-elevenlabs-mcp`
- **Retell AI MCP server** (agent-tool) Community MCP server for Retell AI to manage agents and calls from MCP clients. _Use when:_ Claude should create Retell agents and calls; check against Retell's own hosted MCP. <https://github.com/abhaybabbar/retellai-mcp-server> `id:abhaybabbar-retellai-mcp-server`
- **Vapi MCP server** (agent-tool, MIT) Vapi's MCP server for managing assistants, phone numbers and calls, including create_call for outbound calls now or scheduled, from Claude and other MCP clients. _Use when:_ Claude should create assistants and place or schedule real outbound calls through Vapi. <https://github.com/VapiAI/mcp-server> `id:vapiai-mcp-server`
- **YouTube Automation Agent** (agent-tool, MIT) Self-hosted AI agent that runs a faceless YouTube channel end to end: topic research, scripts, AI narration, visuals, uploads. _Use when:_ Faceless AI-generated channels only. Not for real gameplay channels: mass AI content risks YouTube monetization (inauthentic content) rules. <https://github.com/darkzOGx/youtube-automation-agent> `id:github-darkzogx-youtube-automation-agent`

### Frameworks, libraries and SDKs (16)

- **edge-tts** (library) Python library and CLI for Microsoft Edge's online text-to-speech: neural voices, MP3 output, SRT subtitles. No Edge or API key needed. _Use when:_ you want free neural text-to-speech from Python or CLI. <https://github.com/rany2/edge-tts> `id:rany2-edge-tts`
- **faster-whisper** (library, MIT) Local Whisper transcription on the CTranslate2 runtime — transcribes video, podcast or phone-recorded audio offline on CPU with word timestamps; no API key or cloud call. _Use when:_ Turn local audio/video into a timestamped transcript on your own machine; the fallback when a video has no captions and zero-download policy applies. <https://github.com/SYSTRAN/faster-whisper> `id:github-systran-faster-whisper`
- **Kokoro** (library, Apache-2.0) Inference library for Kokoro-82M, an open-weight text-to-speech model with 82 million parameters, installable with pip install kokoro. _Use when:_ you need small, fast, local text-to-speech for voice-overs or apps without a paid TTS service. <https://github.com/hexgrad/kokoro> `id:hexgrad-kokoro`
- **LiveKit Agents** (framework, Apache-2.0) Framework for building realtime voice, video and multimodal AI agents that join LiveKit rooms, with STT, LLM and TTS pipelines, turn detection and telephony/SIP support. _Use when:_ you want to build your own phone-capable voice agent with full control of the models. <https://github.com/livekit/agents> `id:livekit-agents`
- **Pipecat** (framework, BSD-2-Clause) Open-source Python framework for voice agents, multimodal apps and realtime AI, with pluggable STT, LLM and TTS services and telephony transports. _Use when:_ you want a flexible open-source pipeline for a calling agent, with your choice of speech and language models. <https://github.com/pipecat-ai/pipecat> `id:pipecat-ai-pipecat`
- **Vocode** (framework, MIT) Open-source library for building voice-based LLM agents, modular, with telephony integrations for inbound and outbound calls. _Use when:_ you want a modular Python library for phone agents. <https://github.com/vocodedev/vocode-core> `id:vocodedev-vocode-core`
- **whisper.cpp** (library, MIT) C/C++ port of OpenAI Whisper for fast local speech-to-text on CPU and many devices without Python. _Use when:_ you want fast local speech-to-text without Python. <https://github.com/ggml-org/whisper.cpp> `id:ggml-org-whisper-cpp`
- **WhisperX** (library, BSD-2-Clause) Whisper-based speech recognition with word-level timestamps and speaker diarization, widely used to time captions and find clip boundaries. _Use when:_ you need accurate word timing for captions or speaker-based clipping. <https://github.com/m-bain/whisperX> `id:m-bain-whisperx`
- **basic-pitch** (library, Apache-2.0) A lightweight yet powerful audio-to-MIDI converter with pitch bend detection _Use when:_ converting audio into MIDI notes. <https://github.com/spotify/basic-pitch> `id:spotify-basic-pitch`
- **Bolna** (framework, MIT) Conversational voice AI agents framework with telephony integrations for outbound and inbound calls. _Use when:_ you want an open-source agent framework aimed at phone call campaigns. <https://github.com/bolna-ai/bolna> `id:bolna-ai-bolna`
- **ElevenLabs Python SDK** (sdk, MIT) Official Python SDK for ElevenLabs text to speech, voices and conversational AI agents. _Use when:_ scripting ElevenLabs agents and voices from Python. <https://github.com/elevenlabs/elevenlabs-python> `id:elevenlabs-elevenlabs-python`
- **Faceless Video Pipeline** (framework, MIT) Open-source toolkit for producing faceless YouTube videos at scale: script to TTS patches, HTML slides, video assembly, intros, thumbnails, subtitles and metadata, all by command line. _Use when:_ an agent should produce repeatable faceless videos from scripts. <https://github.com/Deady456/faceless-video-pipeline> `id:deady456-faceless-video-pipeline`
- **FunASR** (library, MIT) Open-source speech recognition toolkit for training, inference, streaming ASR, VAD, punctuation, speaker diarization pipelines, and OpenAI-compatible/MCP serving. _Use when:_ you need a full speech recognition toolkit including streaming. <https://github.com/modelscope/FunASR> `id:modelscope-funasr`
- **sherpa-onnx** (library, Apache-2.0) Speech-to-text, text-to-speech, speaker diarization, speech enhancement, source separation, and VAD using next-gen Kaldi with onnxruntime without Internet connection. Support embedded systems, Android, iOS, HarmonyOS, Raspberry Pi, RISC-V, RK NPU, Axera NPU, Ascend NPU, x86_64 servers, websocket server/client, support 12 programming languages _Use when:_ you need offline speech recognition, synthesis and diarization on many platforms. <https://github.com/k2-fsa/sherpa-onnx> `id:k2-fsa-sherpa-onnx`
- **storyteller-ml** (library) Tacotron core from the Storyteller (FakeYou) team, intended to host more models later. _Use when:_ you want the team's early Tacotron training code. <https://github.com/storytold/storyteller-ml> `id:storytold-storyteller-ml`
- **VITS Finetuning** (library, MIT) Efficiently finetunable version of a heavily modified VITS speech-synthesis model that can be trained on Colab. _Use when:_ you want to fine-tune a VITS text-to-speech voice on modest hardware. <https://github.com/storytold/vits-finetuning> `id:storytold-vits-finetuning`

### Apps, platforms, APIs and websites (27)

- **AI YouTube Shorts Generator** (app, MIT) Open-source Opus Clip alternative: YouTube URL in, ranked 9:16 shorts out via LLM highlight scoring, Whisper and auto-crop. Local mode uses yt-dlp, faster-whisper and ffmpeg; API mode uses MuAPI. Includes a Claude skill and batch URL lists. _Use when:_ an agent should turn many long YouTube videos into ranked vertical shorts in bulk. <https://github.com/Anil-matcha/AI-Youtube-Shorts-Generator> `id:anil-matcha-ai-youtube-shorts-generator`
- **Dograh** (platform, BSD-2-Clause) Open-source voice AI platform: self-hosted alternative to Vapi and Retell for building and running phone agents. _Use when:_ you want a self-hosted calling-agent platform instead of paying per minute to a hosted one. <https://github.com/dograh-hq/dograh> `id:dograh-hq-dograh`
- **ElevenLabs** (platform) Leading AI voice platform for text-to-speech, voice agents and dubbing with an API. Clone voices only with consent. _Use when:_ you need high-quality synthetic voices or voice agents. <https://elevenlabs.io/> `id:elevenlabs`
- **Kokoro-FastAPI** (utility, Apache-2.0) Dockerized OpenAI-compatible wrapper for Kokoro-82M text-to-speech w/multiplatform CPU, AMD, NVIDIA GPU PyTorch; multi-speaker, clone-tuning, caption timestamps, SSML, websockets, optional readalong web UI _Use when:_ you want a local OpenAI-compatible text-to-speech server. <https://github.com/remsky/Kokoro-FastAPI> `id:remsky-kokoro-fastapi`
- **Aplisay** (platform, MIT) Open infrastructure for voice AI agents: one API over LiveKit, Pipecat, jambonz and other stacks. _Use when:_ you want one API in front of several open voice-agent stacks. <https://github.com/aplisay/aplisay> `id:aplisay-aplisay`
- **AssemblyAI** (platform) Speech-to-text API with speaker labels and audio intelligence features. _Use when:_ you need a hosted transcription API. <https://www.assemblyai.com/> `id:assemblyai`
- **Deepgram** (platform) Speech-to-text and voice AI API with real-time streaming. _Use when:_ building real-time voice agents and transcription. <https://deepgram.com/> `id:deepgram`
- **discord-vocodes** (app) Rust Discord bot for the vo.codes voice-synthesis service, now FakeYou. _Use when:_ you want a historical example of a Discord bot calling a TTS service. <https://github.com/storytold/discord-vocodes> `id:storytold-discord-vocodes`
- **fakeyou-recast** (app) Rust project for FakeYou that needs libtorch 1.13.0. _Use when:_ studying how FakeYou served voice models from Rust with libtorch. <https://github.com/storytold/fakeyou-recast> `id:storytold-fakeyou-recast`
- **Fireflies** (platform) AI meeting notetaker that records, transcribes and pushes notes to other tools. _Use when:_ meeting notes should flow into CRM and task tools. <https://fireflies.ai/> `id:fireflies`
- **Fonoster** (platform, MIT) Open-source programmable telecom and AI voice agents platform described as the AI that answers the phone, built on its Routr SIP server. _Use when:_ you want an open-source stack that handles real phone numbers and SIP for AI agents. <https://github.com/fonoster/fonoster> `id:fonoster-fonoster`
- **LobbyStack** (app, MIT) Open-source AI receptionist for phone calls, texts and appointments. _Use when:_ you want a ready receptionist agent for calls and texts. <https://github.com/lobbystack/lobbystack> `id:lobbystack-lobbystack`
- **MacWhisper** (platform) Mac app for transcribing audio and video locally with Whisper models. _Use when:_ you want private on-device transcription on a Mac. <https://goodsnooze.gumroad.com/l/macwhisper> `id:macwhisper`
- **MoneyPrinterTurbo Extended** (app, MIT) Fork of MoneyPrinterTurbo that adds word-by-word subtitle highlighting synchronised to TTS word boundaries and improved text-to-speech for auto-generated videos. _Use when:_ you want automated short videos with karaoke-style word highlighting. <https://github.com/Asad-Ismail/MoneyPrinterTurbo-Extended> `id:asad-ismail-moneyprinterturbo-extended`
- **Murf** (platform) AI voiceover and text-to-speech studio. _Use when:_ you want studio-style voiceovers from text. <https://murf.ai/> `id:murf`
- **OpenWhispr** (app, MIT) Privacy-first cross-platform voice dictation and transcription with local Whisper/Parakeet models or user-provided cloud keys; alternative to Wispr Flow. _Use when:_ Dictate into desktop applications and transcribe audio with local models or optional cloud services. <https://github.com/OpenWhispr/openwhispr> `id:openwhispr-openwhispr`
- **Otter** (platform) AI meeting assistant with live transcription and summaries. _Use when:_ you need searchable meeting transcripts. <https://otter.ai/> `id:otter`
- **Phosphene** (app, MIT) Phosphene is a free, open-source Mac app for making AI videos, pictures, speech and songs offline. Run LTX-2.5 and MiniMax H3 (Hailuo) locally on Apple Silicon: text-to-video and image-to-video with sound, lip-sync, character LoRA training. Mac app or Pinokio. No cloud, no API key, no NVIDIA GPU. Works with Claude Code, Codex and any MCP agent. _Use when:_ you want a free local Mac app for AI video, images, speech and music. <https://github.com/mrbizarro/Phosphene> `id:mrbizarro-phosphene`
- **Speechify** (platform) Text-to-speech reader app with natural voices. _Use when:_ you want documents read aloud. <https://speechify.com/> `id:speechify`
- **Tactiq** (platform) Chrome extension that transcribes video meetings and summarizes them. _Use when:_ you want meeting transcripts without a bot joining. <https://tactiq.io/> `id:tactiq`
- **Unpod** (platform, MIT) Open-source CPaaS for contact center teams, with AI agents for voice and messaging. _Use when:_ you want an open-source contact-center layer to run AI callers beside humans. <https://github.com/unpod-ai/unpod> `id:unpod-ai-unpod`
- **VideoGraphAI** (app) AI-powered YouTube Shorts automation tool using LLMs, real-time search, and text-to-speech. Create engaging short-form videos with automated research, voiceovers, and subtitles. _Use when:_ exploring an LLM-driven YouTube Shorts generator with research and voiceover. <https://github.com/mikeoller82/VideoGraphAI> `id:mikeoller82-videographai`
- **voder-proxy** (utility) Rust proxy in front of the backend voder and TTS service. _Use when:_ studying how a TTS backend was fronted by a proxy. <https://github.com/storytold/voder-proxy> `id:storytold-voder-proxy`
- **voice-pro** (app, GPL-3.0) Gradio WebUI for creators and developers, featuring key TTS (Edge-TTS, kokoro) and zero-shot Voice Cloning (E2 & F5-TTS, CosyVoice), with Whisper audio processing, YouTube download, Demucs vocal isolation, and multilingual translation. _Use when:_ creators want a local web UI for TTS and voice cloning. Clone only with consent. <https://github.com/abus-aikorea/voice-pro> `id:abus-aikorea-voice-pro`
- **VoiceStudio** (app, AGPL-3.0) Locally run open-source voice studio for speech synthesis, voice design or cloning, transcription, dubbing and audiobooks; a proposed ElevenLabs alternative. _Use when:_ Create synthetic voiceovers, transcribe speech or dub videos on local hardware; check model requirements and consent. <https://github.com/debpalash/VoiceStudio> `id:debpalash-voicestudio`
- **voicesummary** (utility, MIT) Open-source database for voice agent transcripts with call analysis and insights. _Use when:_ you want to score and analyze what your calling agents said. <https://github.com/DrDroidLab/voicesummary> `id:drdroidlab-voicesummary`
- **Wispr Flow** (platform) Voice dictation tool that turns speech into polished text in any app. _Use when:_ you want to write by voice everywhere. <https://wisprflow.ai/> `id:wispr-flow`

### Models, research and datasets (7)

- **CosyVoice** (model, Apache-2.0) Multi-lingual large voice generation model, providing inference, training and deployment full-stack ability. _Use when:_ generating multilingual speech with an open model. <https://github.com/QwenAudio/CosyVoice> `id:qwenaudio-cosyvoice`
- **dia** (model, Apache-2.0) A TTS model capable of generating ultra-realistic dialogue in one pass. _Use when:_ generating realistic multi-speaker dialogue audio. <https://github.com/nari-labs/dia> `id:nari-labs-dia`
- **Whisper (OpenAI)** (model, MIT) OpenAI's reference speech-recognition model family (tiny to large); base.en transcribes comfortably on CPU — the model faster-whisper accelerates. _Use when:_ When you need the reference Whisper model itself — research, fine-tuning, or an environment where faster-whisper isn't installed. <https://github.com/openai/whisper> `id:github-openai-whisper`
- **bark** (model, MIT) Transformer text-to-audio model that generates speech, music-like audio, laughter and sound effects from text prompts. _Use when:_ generating speech, music-like audio and effects with a transformer model. <https://github.com/suno-ai/bark> `id:suno-ai-bark`
- **Kokoro-82M model** (model, Apache-2.0) Open-weight Apache-2.0 text-to-speech model with 82 million parameters, small enough to run on a laptop, hosted on Hugging Face. _Use when:_ you want the Kokoro model weights and samples, rather than the Python inference library. <https://huggingface.co/hexgrad/Kokoro-82M> `id:hexgrad-kokoro-82m`
- **Orpheus TTS** (model) Open speech-synthesis research for natural-sounding TTS. _Use when:_ you want to follow or reproduce open speech-synthesis research for natural-sounding text-to-speech. <https://github.com/canopyai/Orpheus-TTS> `id:orpheus-tts`
- **Ultravox** (model, MIT) Fast multimodal LLM for real-time voice that takes speech input directly, used for low-latency voice agents. _Use when:_ you want a speech-native model so a phone agent responds with less delay. <https://github.com/fixie-ai/ultravox> `id:fixie-ai-ultravox`

### Learning, examples and other (4)

- **LiveKit agent starter (Node.js)** (example, MIT) Complete voice AI starter app for LiveKit Agents with Node.js. _Use when:_ your team works in Node and wants a voice agent starter. <https://github.com/livekit-examples/agent-starter-node> `id:livekit-examples-agent-starter-node`
- **LiveKit agent starter (Python)** (example, MIT) Complete voice AI starter for LiveKit Agents in Python, ready to extend with your own prompt and tools. _Use when:_ you want a working Python voice agent to modify into a caller. <https://github.com/livekit-examples/agent-starter-python> `id:livekit-examples-agent-starter-python`
- **Pipecat examples** (example, BSD-2-Clause) Example applications for Pipecat including phone-call patterns, to copy as starting points. _Use when:_ you want a working Pipecat phone agent pattern to start from. <https://github.com/pipecat-ai/pipecat-examples> `id:pipecat-ai-pipecat-examples`
- **Voice agent starter kit (multilingual)** (example, MIT) Self-hosted multilingual phone voice agent template for English and Indic languages. _Use when:_ your callers speak Indic languages. <https://github.com/DINAKAR-S/voice-agent-starter-kit> `id:dinakar-s-voice-agent-starter-kit`

